// Harch Model Gateway — the facade every model call must pass through.
//
// Guarantees enforced OUTSIDE any agent:
//   1. Provider registry: only registered, ENABLED providers may serve calls.
//   2. GLM connector disabled by default; enabling requires explicit founder
//      action (OWNER permission + contractual-clearance env flag).
//   3. Policy evaluation: allowed models, data classification, budgets.
//   4. Usage accounting: every call (completed, denied or paused) is recorded.
//   5. NO FAILOVER: if the required provider is unavailable/disabled the
//      operation PAUSES; nothing is silently rerouted to another provider.
//   6. Structured-output validation for machine-readable outputs.

import { z } from "zod"
import { db } from "@/lib/db"
import { audit } from "@/lib/audit"
import { mockProvider } from "./mock-provider"
import { glmProvider, GLM_CONNECTOR_DISABLED_REASON } from "./glm-connector"
import type { GatewayResult, NormalizedRequest, ProviderAdapter } from "./types"
import type { GatewayPurpose } from "./types"

// --- Adapter registry (code-level) ----------------------------------------
const ADAPTERS: Record<string, ProviderAdapter> = {
  mock: mockProvider,
  glm: glmProvider,
}

// --- Structured-output schemas ---------------------------------------------
const planningSchema = z.object({
  kind: z.literal("planning"),
  missionTitle: z.string(),
  steps: z
    .array(
      z.object({
        seq: z.number().int().min(1),
        title: z.string().min(3),
        description: z.string().min(3),
        agentRole: z.enum(["coordinator", "analyst", "validator", "reporter"]),
        purpose: z.enum(["PLANNING", "ANALYSIS", "VALIDATION_SUPPORT", "REPORT_DRAFT"]),
        requiresGateway: z.boolean(),
      }),
    )
    .min(3),
})

const analysisSchema = z.object({
  kind: z.literal("analysis"),
  findingDrafts: z
    .array(
      z.object({
        kind: z.literal("finding-draft"),
        identifier: z.string(),
        title: z.string().min(3),
        severity: z.enum(["INFO", "LOW", "MEDIUM", "HIGH", "CRITICAL"]),
        description: z.string().min(3),
        evidenceKind: z.enum([
          "SYNTHETIC_LOG",
          "SYNTHETIC_CONFIG",
          "SYNTHETIC_CODE_REVIEW",
        ]),
        evidenceDescription: z.string(),
        recommendation: z.string(),
      }),
    )
    .min(1),
  note: z.string(),
})

const validationSupportSchema = z.object({
  kind: z.literal("validation-support"),
  checks: z
    .array(
      z.object({
        kind: z.literal("validation-check"),
        check: z.string(),
        expected: z.string(),
        appliesTo: z.string(),
      }),
    )
    .min(1),
})

const reportDraftSchema = z.object({
  kind: z.literal("report-draft"),
  markdown: z.string().min(50),
})

function schemaFor(purpose: GatewayPurpose) {
  switch (purpose) {
    case "PLANNING":
      return planningSchema
    case "ANALYSIS":
      return analysisSchema
    case "VALIDATION_SUPPORT":
      return validationSupportSchema
    case "REPORT_DRAFT":
      return reportDraftSchema
    default:
      return null
  }
}

// --- Public call shape -------------------------------------------------------
export interface GatewayCall {
  orgId: string
  engagementId?: string
  missionId?: string
  agentRole: "coordinator" | "analyst" | "validator" | "reporter"
  purpose: GatewayPurpose
  modelKey?: string // default "mock/general"
  prompt: string
  dataClassification: "SYNTHETIC" | "INTERNAL" | "RESTRICTED"
}

interface PolicyResolution {
  allowedModels: string[]
  maxTokensPerMission: number
  maxCostUnitsPerMission: number
  allowedDataClassifications: string[]
  allowFailover: boolean
  policyId: string
}

async function resolvePolicy(orgId: string, engagementId?: string): Promise<PolicyResolution> {
  // Engagement-specific policy takes precedence, else the org default.
  let policy = engagementId
    ? await db.modelPolicy.findFirst({
        where: { orgId, engagementId, active: true },
        orderBy: { createdAt: "desc" },
      })
    : null
  if (!policy) {
    policy = await db.modelPolicy.findFirst({
      where: { orgId, engagementId: null, active: true },
      orderBy: { createdAt: "desc" },
    })
  }
  if (!policy) {
    // Hard-coded safe default — the platform must deny rather than guess.
    return {
      allowedModels: ["mock/general"],
      maxTokensPerMission: 50000,
      maxCostUnitsPerMission: 1000,
      allowedDataClassifications: ["SYNTHETIC"],
      allowFailover: false,
      policyId: "builtin-default",
    }
  }
  return {
    allowedModels: JSON.parse(policy.allowedModels) as string[],
    maxTokensPerMission: policy.maxTokensPerMission,
    maxCostUnitsPerMission: policy.maxCostUnitsPerMission,
    allowedDataClassifications: JSON.parse(policy.allowedDataClassifications) as string[],
    allowFailover: policy.allowFailover,
    policyId: policy.id,
  }
}

async function recordInvocation(
  data: {
    orgId: string
    engagementId?: string
    missionId?: string
    providerKey: string
    modelKey: string
    agentRole: string
    purpose: string
    status: string
    denyReason?: string
    inputTokens?: number
    outputTokens?: number
    totalTokens?: number
    costUnits?: number
    latencyMs?: number
    requestSummary?: string
    responseExcerpt?: string
  },
): Promise<string> {
  const inv = await db.modelInvocation.create({
    data: {
      orgId: data.orgId,
      engagementId: data.engagementId ?? null,
      missionId: data.missionId ?? null,
      providerKey: data.providerKey,
      modelKey: data.modelKey,
      agentRole: data.agentRole,
      purpose: data.purpose,
      status: data.status,
      denyReason: data.denyReason ?? null,
      inputTokens: data.inputTokens ?? 0,
      outputTokens: data.outputTokens ?? 0,
      totalTokens: data.totalTokens ?? 0,
      costUnits: data.costUnits ?? 0,
      latencyMs: data.latencyMs ?? 0,
      requestSummary: data.requestSummary?.slice(0, 200) ?? null,
      responseExcerpt: data.responseExcerpt?.slice(0, 200) ?? null,
    },
  })
  return inv.id
}

const RATE_LIMIT_PER_ORG_PER_HOUR = 120

/** Main entry point for every model call in the platform. */
export async function invoke(call: GatewayCall): Promise<GatewayResult> {
  const modelKey = call.modelKey ?? "mock/general"
  const [providerKey] = modelKey.split("/")

  const requestSummary = call.prompt.slice(0, 120)

  // (1) Provider registry check ------------------------------------------------
  const adapter = ADAPTERS[providerKey]
  if (!adapter) {
    const invocationId = await recordInvocation({
      orgId: call.orgId,
      engagementId: call.engagementId,
      missionId: call.missionId,
      providerKey,
      modelKey,
      agentRole: call.agentRole,
      purpose: call.purpose,
      status: "DENIED",
      denyReason: `Unknown provider "${providerKey}" — not present in the Harch provider registry.`,
      requestSummary,
    })
    return { status: "DENIED", reason: `Unknown provider: ${providerKey}`, invocationId }
  }

  const dbProvider = await db.modelProvider.findUnique({ where: { key: providerKey } })
  const enabled = adapter.kind === "INTERNAL" ? true : (dbProvider?.enabled ?? false)

  if (!enabled) {
    // NO FAILOVER — the operation pauses safely with a recorded reason.
    const invocationId = await recordInvocation({
      orgId: call.orgId,
      engagementId: call.engagementId,
      missionId: call.missionId,
      providerKey,
      modelKey,
      agentRole: call.agentRole,
      purpose: call.purpose,
      status: "PAUSED",
      denyReason: GLM_CONNECTOR_DISABLED_REASON,
      requestSummary,
    })
    await audit(call.orgId, { kind: "SYSTEM" }, "GATEWAY_PAUSED_PROVIDER_DISABLED", "ModelInvocation", invocationId, {
      providerKey,
      modelKey,
    })
    return { status: "PAUSED", reason: GLM_CONNECTOR_DISABLED_REASON, invocationId }
  }

  // (2) Policy evaluation -------------------------------------------------------
  const policy = await resolvePolicy(call.orgId, call.engagementId)
  if (!policy.allowedModels.includes(modelKey)) {
    const reason = `Model "${modelKey}" is not allowed by active model policy (${policy.policyId}).`
    const invocationId = await recordInvocation({
      orgId: call.orgId,
      engagementId: call.engagementId,
      missionId: call.missionId,
      providerKey,
      modelKey,
      agentRole: call.agentRole,
      purpose: call.purpose,
      status: "DENIED",
      denyReason: reason,
      requestSummary,
    })
    return { status: "DENIED", reason, invocationId }
  }
  if (!policy.allowedDataClassifications.includes(call.dataClassification)) {
    const reason = `Data classification "${call.dataClassification}" is not permitted to leave the platform under the active model policy.`
    const invocationId = await recordInvocation({
      orgId: call.orgId,
      engagementId: call.engagementId,
      missionId: call.missionId,
      providerKey,
      modelKey,
      agentRole: call.agentRole,
      purpose: call.purpose,
      status: "DENIED",
      denyReason: reason,
      requestSummary,
    })
    return { status: "DENIED", reason, invocationId }
  }

  // (3) Budget enforcement ------------------------------------------------------
  let usedTokens = 0
  let usedCost = 0
  if (call.missionId) {
    const agg = await db.modelInvocation.aggregate({
      where: { missionId: call.missionId, status: "COMPLETED" },
      _sum: { totalTokens: true, costUnits: true },
    })
    usedTokens = agg._sum.totalTokens ?? 0
    usedCost = agg._sum.costUnits ?? 0
  }
  const estInputTokens = Math.ceil(call.prompt.length / 4)
  if (usedTokens + estInputTokens > policy.maxTokensPerMission) {
    const reason = `Mission token budget exhausted (${usedTokens}/${policy.maxTokensPerMission} used). No further calls permitted for this mission.`
    const invocationId = await recordInvocation({
      orgId: call.orgId,
      engagementId: call.engagementId,
      missionId: call.missionId,
      providerKey,
      modelKey,
      agentRole: call.agentRole,
      purpose: call.purpose,
      status: "DENIED",
      denyReason: reason,
      requestSummary,
    })
    return { status: "DENIED", reason, invocationId }
  }
  if (usedCost > policy.maxCostUnitsPerMission) {
    const reason = "Mission cost budget exceeded."
    const invocationId = await recordInvocation({
      orgId: call.orgId,
      engagementId: call.engagementId,
      missionId: call.missionId,
      providerKey,
      modelKey,
      agentRole: call.agentRole,
      purpose: call.purpose,
      status: "DENIED",
      denyReason: reason,
      requestSummary,
    })
    return { status: "DENIED", reason, invocationId }
  }

  // (4) Org-level rate limit (runaway protection) -------------------------------
  const oneHourAgo = new Date(Date.now() - 3600 * 1000)
  const recent = await db.modelInvocation.count({
    where: { orgId: call.orgId, createdAt: { gt: oneHourAgo } },
  })
  if (recent >= RATE_LIMIT_PER_ORG_PER_HOUR) {
    const reason = `Org-level hourly rate limit reached (${RATE_LIMIT_PER_ORG_PER_HOUR} invocations).`
    const invocationId = await recordInvocation({
      orgId: call.orgId,
      engagementId: call.engagementId,
      missionId: call.missionId,
      providerKey,
      modelKey,
      agentRole: call.agentRole,
      purpose: call.purpose,
      status: "DENIED",
      denyReason: reason,
      requestSummary,
    })
    return { status: "DENIED", reason, invocationId }
  }

  // (5) Invoke the adapter ------------------------------------------------------
  const normalized: NormalizedRequest = {
    modelKey,
    purpose: call.purpose,
    agentRole: call.agentRole,
    prompt: call.prompt,
    dataClassification: call.dataClassification,
    maxOutputTokens: 2048,
    timeoutMs: 30000,
  }
  let response
  try {
    response = await adapter.invoke(normalized)
  } catch (err) {
    const reason = err instanceof Error ? err.message : "Provider invocation failed"
    const invocationId = await recordInvocation({
      orgId: call.orgId,
      engagementId: call.engagementId,
      missionId: call.missionId,
      providerKey,
      modelKey,
      agentRole: call.agentRole,
      purpose: call.purpose,
      status: "FAILED",
      denyReason: reason,
      requestSummary,
    })
    return { status: "FAILED", reason, invocationId }
  }

  // (6) Structured-output validation --------------------------------------------
  const schema = schemaFor(call.purpose)
  if (schema) {
    const parsed = schema.safeParse(response.structured)
    if (!parsed.success) {
      const reason = "Model output failed structured-output validation."
      const invocationId = await recordInvocation({
        orgId: call.orgId,
        engagementId: call.engagementId,
        missionId: call.missionId,
        providerKey,
        modelKey,
        agentRole: call.agentRole,
        purpose: call.purpose,
        status: "FAILED",
        denyReason: reason,
        requestSummary,
        responseExcerpt: response.text,
      })
      return { status: "FAILED", reason, invocationId }
    }
    response.structured = parsed.data
  }

  // Mock provider usage carries zero real cost — units are bookkeeping only.
  const costUnits = providerKey === "mock" ? 0 : 1

  // (7) Usage accounting ---------------------------------------------------------
  const invocationId = await recordInvocation({
    orgId: call.orgId,
    engagementId: call.engagementId,
    missionId: call.missionId,
    providerKey,
    modelKey,
    agentRole: call.agentRole,
    purpose: call.purpose,
    status: "COMPLETED",
    inputTokens: response.inputTokens,
    outputTokens: response.outputTokens,
    totalTokens: response.inputTokens + response.outputTokens,
    costUnits,
    latencyMs: response.latencyMs,
    requestSummary,
    responseExcerpt: response.text.slice(0, 200),
  })

  await audit(call.orgId, { kind: "AGENT", role: call.agentRole }, "GATEWAY_INVOCATION_COMPLETED", "ModelInvocation", invocationId, {
    providerKey,
    modelKey,
    purpose: call.purpose,
    totalTokens: response.inputTokens + response.outputTokens,
  })

  return { status: "COMPLETED", response, invocationId }
}

/** Registry status for the UI and tests. */
export async function getRegistryStatus() {
  const providers = await db.modelProvider.findMany({
    include: { models: true },
    orderBy: { key: "asc" },
  })
  return providers
}

/**
 * Enable/disable a provider. GLM cannot be enabled unless the founder-level
 * contractual clearance flag is set in the server environment.
 */
export async function setProviderEnabled(
  providerKey: string,
  enabled: boolean,
  actor: { orgId: string; userId: string },
): Promise<{ ok: boolean; error?: string }> {
  const provider = await db.modelProvider.findUnique({ where: { key: providerKey } })
  if (!provider) return { ok: false, error: `Unknown provider: ${providerKey}` }
  if (enabled && provider.key === "glm") {
    const cleared = process.env.HARCH_GLM_CONTRACTUAL_CLEARANCE === "true"
    if (!cleared) {
      await audit(actor.orgId, { kind: "USER", userId: actor.userId }, "GATEWAY_GLM_ENABLE_REFUSED", "ModelProvider", provider.id, { requested: true })
      return {
        ok: false,
        error:
          "GLM connector cannot be enabled: HARCH_GLM_CONTRACTUAL_CLEARANCE is not set. " +
          "Enable only after written contractual compatibility is established.",
      }
    }
  }
  await db.modelProvider.update({ where: { key: providerKey }, data: { enabled } })
  await audit(actor.orgId, { kind: "USER", userId: actor.userId }, "GATEWAY_PROVIDER_TOGGLED", "ModelProvider", provider.id, { providerKey, enabled })
  return { ok: true }
}
