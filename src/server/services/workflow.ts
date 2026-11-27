// Harch Platform — mission workflow services.
// The vertical slice: Client → Engagement → Authorization → Mission →
// Tasks (via Model Gateway) → Findings → Evidence → Validation → Report → Costs.
// Every state change is validated, permission-checked, tenant-scoped and audited.

import { db } from "@/lib/db"
import { audit } from "@/lib/audit"
import { sha256 } from "@/lib/password"
import { canTransitionMission } from "@/lib/domain"
import type { MissionStatus } from "@/lib/domain"
import { invoke as gatewayInvoke } from "@/server/gateway"
import type { GatewayPurpose } from "@/server/gateway/types"
import {
  ServiceError,
  NotFound,
  Forbidden,
  type SvcCtx,
  requirePermission,
} from "./catalog"
import { canValidateFinding } from "@/lib/rbac"
import type { PlanningOutput, AnalysisOutput } from "@/server/gateway/fixtures"
import type { ReportDraftOutput } from "@/server/gateway/fixtures"

import type { MissionTask } from "@prisma/client"

// --- Missions ----------------------------------------------------------------

export interface CreateMissionInput {
  engagementId: string
  title: string
  objective: string
}

export async function createMission(ctx: SvcCtx, input: CreateMissionInput) {
  requirePermission(ctx, "mission:write")
  const engagement = await db.engagement.findFirst({
    where: { id: input.engagementId, orgId: ctx.orgId },
    include: { client: true },
  })
  if (!engagement) throw new NotFound("Engagement not found in your organization")
  if (engagement.status !== "ACTIVE") {
    throw new ServiceError("Missions can only be created on ACTIVE engagements")
  }
  const count = await db.mission.count({ where: { engagementId: engagement.id } })
  const code = `M-${engagement.client.code}-${String(count + 1).padStart(3, "0")}`

  const mission = await db.mission.create({
    data: {
      orgId: ctx.orgId,
      engagementId: engagement.id,
      code,
      title: input.title,
      objective: input.objective,
      status: "PLANNING",
    },
  })
  await audit(ctx.orgId, { kind: "USER", userId: ctx.userId }, "MISSION_CREATED", "Mission", mission.id, {
    code,
    title: mission.title,
  })
  return mission
}

export async function listMissions(ctx: SvcCtx) {
  requirePermission(ctx, "mission:read")
  return db.mission.findMany({
    where: { orgId: ctx.orgId },
    orderBy: { createdAt: "desc" },
    include: {
      engagement: { include: { client: true } },
      _count: { select: { tasks: true, findings: true } },
    },
  })
}

export async function getMission(ctx: SvcCtx, id: string) {
  requirePermission(ctx, "mission:read")
  const mission = await db.mission.findFirst({
    where: { id, orgId: ctx.orgId },
    include: {
      engagement: { include: { client: true, authorizations: true } },
      tasks: { orderBy: { seq: "asc" } },
      findings: { orderBy: { createdAt: "asc" }, include: { evidence: true } },
      reports: { orderBy: { version: "desc" } },
      costs: { orderBy: { createdAt: "asc" } },
      invocations: { orderBy: { createdAt: "desc" }, take: 20 },
    },
  })
  if (!mission) throw new NotFound()
  return mission
}

export async function transitionMission(ctx: SvcCtx, id: string, to: MissionStatus) {
  requirePermission(ctx, "mission:write")
  const mission = await db.mission.findFirst({ where: { id, orgId: ctx.orgId } })
  if (!mission) throw new NotFound()
  if (!canTransitionMission(mission.status as MissionStatus, to)) {
    throw new ServiceError(`Illegal mission transition ${mission.status} → ${to}`)
  }
  if (to === "COMPLETED") {
    const finalReport = await db.report.findFirst({ where: { missionId: id, status: "FINAL" } })
    if (!finalReport) {
      throw new ServiceError("A mission can only be completed after a FINAL report exists")
    }
  }
  const updated = await db.mission.update({ where: { id }, data: { status: to } })
  await audit(ctx.orgId, { kind: "USER", userId: ctx.userId }, "MISSION_STATUS_CHANGED", "Mission", id, {
    from: mission.status,
    to,
  })
  return updated
}

// --- Task planning (Mission Coordinator via the Model Gateway) ----------------

/** Generate a task plan for a mission through the gateway (coordinator role). */
export async function planMission(ctx: SvcCtx, missionId: string) {
  requirePermission(ctx, "mission:write")
  const mission = await db.mission.findFirst({
    where: { id: missionId, orgId: ctx.orgId },
    include: { engagement: { include: { client: true, authorizations: { where: { status: "ACTIVE" } } } } },
  })
  if (!mission) throw new NotFound()
  if (mission.status !== "PLANNING") {
    throw new ServiceError("Planning is only permitted while the mission is in PLANNING state")
  }
  const existingTasks = await db.missionTask.count({ where: { missionId } })
  if (existingTasks > 0) {
    throw new ServiceError("Mission already has a task plan")
  }
  const authorization = mission.engagement.authorizations[0]
  if (!authorization) {
    throw new ServiceError("No ACTIVE authorization record on the engagement — refusing to plan")
  }

  const result = await gatewayInvoke({
    orgId: ctx.orgId,
    engagementId: mission.engagementId,
    missionId: mission.id,
    agentRole: "coordinator",
    purpose: "PLANNING",
    prompt: `Mission: ${mission.title}. Objective: ${mission.objective}. Authorized scope: ${authorization.scope}`,
    dataClassification: "SYNTHETIC",
  })

  if (result.status !== "COMPLETED" || !result.response) {
    await db.mission.update({ where: { id: missionId }, data: { status: "PAUSED" } }).catch(() => undefined)
    throw new ServiceError(
      `Planning failed at the Model Gateway (${result.status}${result.reason ? `: ${result.reason}` : ""}). Mission paused safely — no failover.`,
      result.status === "DENIED" ? 403 : 503,
    )
  }

  const plan = result.response.structured as PlanningOutput
  const created: MissionTask[] = []
  for (const step of plan.steps) {
    const task = await db.missionTask.create({
      data: {
        missionId,
        seq: step.seq,
        title: step.title,
        description: step.description,
        agentRole: step.agentRole,
        purpose: step.purpose,
        status: "PENDING",
      },
    })
    created.push(task)
  }
  await audit(ctx.orgId, { kind: "USER", userId: ctx.userId }, "MISSION_PLANNED", "Mission", missionId, {
    tasks: created.length,
    invocationId: result.invocationId,
  })
  // A planned mission enters the executable pipeline.
  if (canTransitionMission("PLANNING", "EXECUTING")) {
    await db.mission.update({ where: { id: missionId }, data: { status: "EXECUTING" } })
  }
  return { tasks: created, invocationId: result.invocationId }
}

// --- Task execution ------------------------------------------------------------

export async function runTask(ctx: SvcCtx, taskId: string) {
  requirePermission(ctx, "task:run")
  const task = await db.missionTask.findFirst({
    where: { id: taskId },
    include: { mission: { include: { engagement: true } } },
  })
  if (!task || task.mission.orgId !== ctx.orgId) throw new NotFound()
  const mission = task.mission
  if (mission.status === "PAUSED" || mission.status === "COMPLETED") {
    throw new ServiceError("Mission is not in an executable state")
  }
  if (task.status !== "PENDING" && task.status !== "FAILED") {
    throw new ServiceError(`Task is ${task.status} — only PENDING or FAILED tasks can run`)
  }

  await db.missionTask.update({
    where: { id: taskId },
    data: { status: "RUNNING", startedAt: new Date(), executedBy: ctx.userId },
  })

  const prompt = buildTaskPrompt(mission, task.title, task.description)

  const result = await gatewayInvoke({
    orgId: ctx.orgId,
    engagementId: mission.engagementId,
    missionId: mission.id,
    agentRole: task.agentRole as "coordinator" | "analyst" | "validator" | "reporter",
    purpose: task.purpose as GatewayPurpose,
    prompt,
    dataClassification: "SYNTHETIC",
  })

  if (result.status !== "COMPLETED" || !result.response) {
    await db.missionTask.update({
      where: { id: taskId },
      data: { status: "FAILED", finishedAt: new Date() },
    })
    throw new ServiceError(
      `Task execution failed at the Model Gateway (${result.status}${result.reason ? `: ${result.reason}` : ""}). No failover attempted.`,
      result.status === "DENIED" ? 403 : 503,
    )
  }

  // Persist purpose-specific outcomes ---------------------------------------
  if (task.purpose === "ANALYSIS") {
    const analysis = result.response.structured as AnalysisOutput
    await persistFindingDrafts(mission.id, analysis, task.id)
  }
  if (task.purpose === "REPORT_DRAFT") {
    const draft = result.response.structured as ReportDraftOutput
    await persistReportDraft(mission.id, draft, task.id)
  }

  const updatedTask = await db.missionTask.update({
    where: { id: taskId },
    data: {
      status: "DONE",
      finishedAt: new Date(),
      output: result.response.text.slice(0, 4000),
      invocationId: result.invocationId,
    },
  })

  // Move the mission forward as its pipeline advances.
  await advanceMissionStatus(mission.id)

  await audit(ctx.orgId, { kind: "USER", userId: ctx.userId }, "TASK_EXECUTED", "MissionTask", taskId, {
    missionId: mission.id,
    purpose: task.purpose,
    invocationId: result.invocationId,
  })

  return { task: updatedTask, output: result.response.structured, invocationId: result.invocationId }
}

function buildTaskPrompt(mission: { title: string; objective: string; code: string }, title: string, description: string) {
  return [
    `Mission ${mission.code}: ${mission.title}`,
    `Objective: ${mission.objective}`,
    `Task: ${title}`,
    `Task description: ${description}`,
    "All inputs and outputs are SYNTHETIC development fixtures.",
  ].join("\n")
}

async function persistFindingDrafts(missionId: string, analysis: AnalysisOutput, taskId: string) {
  for (const draft of analysis.findingDrafts) {
    const existing = await db.finding.count({ where: { missionId } })
    const finding = await db.finding.create({
      data: {
        missionId,
        identifier: `F-${String(existing + 1).padStart(3, "0")}`,
        title: draft.title,
        severity: draft.severity,
        description: draft.description,
        status: "PROPOSED",
        proposedByTaskId: taskId,
      },
    })
    // Evidence record with integrity hash (synthetic content).
    const evidenceContent = `${finding.id}:${draft.evidenceDescription}`
    await db.evidence.create({
      data: {
        findingId: finding.id,
        kind: draft.evidenceKind,
        description: draft.evidenceDescription,
        contentHash: sha256(evidenceContent),
      },
    })
  }
}

async function persistReportDraft(missionId: string, draft: ReportDraftOutput, taskId: string) {
  const version = (await db.report.count({ where: { missionId } })) + 1
  await db.report.create({
    data: {
      missionId,
      version,
      title: `Mission report draft v${version}`,
      contentMarkdown: draft.markdown,
      status: "DRAFT",
      createdByTaskId: taskId,
    },
  })
}

async function advanceMissionStatus(missionId: string) {
  const mission = await db.mission.findUnique({ where: { id: missionId } })
  if (!mission) return
  const tasks = await db.missionTask.findMany({ where: { missionId } })
  if (tasks.length === 0) return
  const analysisTasks = tasks.filter((t) => t.purpose === "ANALYSIS")
  const analysisAllDone =
    analysisTasks.length > 0 && analysisTasks.every((t) => t.status === "DONE")
  const validationDone = tasks.some(
    (t) => t.purpose === "VALIDATION_SUPPORT" && t.status === "DONE",
  )
  const reportDone = tasks.some((t) => t.purpose === "REPORT_DRAFT" && t.status === "DONE")

  const current = mission.status as MissionStatus
  let to: MissionStatus | null = null
  if (reportDone || validationDone) to = "REPORTING"
  else if (analysisAllDone) to = "VALIDATION"

  if (to && current !== "COMPLETED" && current !== "PAUSED" && current !== to) {
    // Walk the ladder one legal step at a time:
    // EXECUTING → VALIDATION → REPORTING. Multi-step targets pass through
    // the intermediate states so the recorded history stays valid.
    let cursor = current
    while (cursor !== to) {
      const next: MissionStatus | null =
        cursor === "PLANNING"
          ? "EXECUTING"
          : cursor === "EXECUTING"
            ? "VALIDATION"
            : cursor === "VALIDATION"
              ? "REPORTING"
              : null
      if (!next || !canTransitionMission(cursor, next)) break
      await db.mission.update({ where: { id: missionId }, data: { status: next } })
      cursor = next
    }
  }
}

// --- Findings and validation ---------------------------------------------------

export async function listFindings(ctx: SvcCtx) {
  requirePermission(ctx, "finding:read")
  return db.finding.findMany({
    where: { mission: { orgId: ctx.orgId } },
    orderBy: { createdAt: "desc" },
    include: { mission: true, evidence: true },
  })
}

export async function validateFinding(
  ctx: SvcCtx,
  findingId: string,
  decision: "VALIDATED" | "REJECTED",
  note?: string,
) {
  requirePermission(ctx, "finding:validate")
  const finding = await db.finding.findFirst({
    where: { id: findingId, mission: { orgId: ctx.orgId } },
  })
  if (!finding) throw new NotFound()
  if (finding.status !== "PROPOSED" && finding.status !== "DRAFT") {
    throw new ServiceError(`Finding is ${finding.status} — only PROPOSED/DRAFT findings can be validated`)
  }
  // Separation of duties: the user who executed the proposing ANALYSIS task
  // may not validate the findings it produced.
  const proposingTask = finding.proposedByTaskId
    ? await db.missionTask.findUnique({ where: { id: finding.proposedByTaskId } })
    : null
  const proposedByUserId = proposingTask?.executedBy ?? null
  if (!canValidateFinding(ctx.role, proposedByUserId, ctx.userId)) {
    throw new Forbidden(
      "Validation not permitted: validators must not validate findings they proposed themselves",
    )
  }

  const updated = await db.finding.update({
    where: { id: findingId },
    data: {
      status: decision,
      validatorUserId: ctx.userId,
      validationNote: note ?? null,
      validatedAt: new Date(),
    },
  })

  // Human validation effort is measurable → record a synthetic cost entry.
  await db.costRecord.create({
    data: {
      missionId: updated.missionId,
      category: "HUMAN_VALIDATION",
      description: `Human validation of finding ${updated.identifier} (${decision})`,
      amount: 0, // synthetic bookkeeping in this phase
      currency: "MAD",
      source: "ESTIMATE",
    },
  })

  await audit(ctx.orgId, { kind: "USER", userId: ctx.userId }, "FINDING_VALIDATED", "Finding", findingId, {
    decision,
    identifier: updated.identifier,
  })
  return updated
}

// --- Reports --------------------------------------------------------------------

export async function finalizeReport(ctx: SvcCtx, reportId: string) {
  requirePermission(ctx, "report:write")
  const report = await db.report.findFirst({
    where: { id: reportId, mission: { orgId: ctx.orgId } },
    include: { mission: true },
  })
  if (!report) throw new NotFound()
  if (report.status === "FINAL") throw new ServiceError("Report is already FINAL")
  const unvalidated = await db.finding.count({
    where: { missionId: report.missionId, status: { in: ["PROPOSED", "DRAFT"] } },
  })
  if (unvalidated > 0) {
    throw new ServiceError(
      `${unvalidated} findings still lack human validation — a report cannot be finalized`,
    )
  }
  const updated = await db.report.update({ where: { id: reportId }, data: { status: "FINAL" } })
  await audit(ctx.orgId, { kind: "USER", userId: ctx.userId }, "REPORT_FINALIZED", "Report", reportId, {
    version: report.version,
    missionId: report.missionId,
  })
  return updated
}

// --- Costs ----------------------------------------------------------------------

export async function listCosts(ctx: SvcCtx) {
  requirePermission(ctx, "cost:read")
  return db.costRecord.findMany({
    where: { mission: { orgId: ctx.orgId } },
    orderBy: { createdAt: "desc" },
    include: { mission: true },
  })
}

export async function recordModelUsageCost(ctx: SvcCtx, missionId: string, invocationId: string) {
  requirePermission(ctx, "cost:write")
  const invocation = await db.modelInvocation.findFirst({
    where: { id: invocationId, orgId: ctx.orgId },
  })
  if (!invocation) throw new NotFound()
  const entry = await db.costRecord.create({
    data: {
      missionId,
      category: "MODEL_USAGE",
      description: `${invocation.providerKey}/${invocation.modelKey} — ${invocation.purpose}`,
      amount: invocation.costUnits,
      currency: "MAD",
      source: "MEASURED",
    },
  })
  await audit(ctx.orgId, { kind: "SYSTEM" }, "COST_RECORDED", "CostRecord", entry.id, {
    missionId,
    invocationId,
  })
  return entry
}

// --- Audit reading ----------------------------------------------------------------

export async function listAudit(ctx: SvcCtx, take = 100) {
  requirePermission(ctx, "audit:read")
  return db.auditLog.findMany({
    where: { orgId: ctx.orgId },
    orderBy: { createdAt: "desc" },
    take,
    include: { user: { select: { email: true, name: true } } },
  })
}
