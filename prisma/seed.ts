// Harch Platform — development seed (SYNTHETIC DATA ONLY).
// Run with: bun run prisma/seed.ts
// This seed never contains real customer data, real credentials or real secrets.

import { PrismaClient } from "@prisma/client"
import { hashPassword } from "../src/lib/password"

const db = new PrismaClient()

// Synthetic development credential: a reusable default is never hardcoded.
// The password is either provided via HARCH_DEV_SEED_PASSWORD or generated
// per run and printed once below.
const DEV_PASSWORD =
  process.env.HARCH_DEV_SEED_PASSWORD ?? `dev-${crypto.randomUUID()}`

async function ensureOrg(prm: {
  name: string
  slug: string
  kind: string
}) {
  const existing = await db.organization.findUnique({ where: { slug: prm.slug } })
  if (existing) return existing
  return db.organization.create({ data: prm })
}

async function ensureUser(prm: {
  orgId: string
  email: string
  name: string
  role: string
}) {
  const existing = await db.user.findUnique({ where: { email: prm.email } })
  if (existing) return existing
  return db.user.create({
    data: { ...prm, passwordHash: hashPassword(DEV_PASSWORD) },
  })
}

async function main() {
  // --- Tenant 1: Harch Security internal -------------------------------
  const harch = await ensureOrg({ name: "Harch Security (Internal)", slug: "harch-internal", kind: "internal" })

  await ensureUser({ orgId: harch.id, email: "owner@harch.dev", name: "Amine Harch", role: "OWNER" })
  await ensureUser({ orgId: harch.id, email: "admin@harch.dev", name: "Harch Administrator", role: "ADMIN" })
  await ensureUser({ orgId: harch.id, email: "analyst@harch.dev", name: "Harch Analyst", role: "ANALYST" })
  await ensureUser({ orgId: harch.id, email: "validator@harch.dev", name: "Harch Validator", role: "VALIDATOR" })
  await ensureUser({ orgId: harch.id, email: "viewer@harch.dev", name: "Harch Viewer", role: "VIEWER" })

  // Agent roles (logical roles — permissions enforced in code)
  const agentDefs = [
    { key: "coordinator", name: "Mission Coordinator", description: "Organizes missions, drafts plans and tracks workflow state.", permissions: ["mission:plan", "task:assign"] },
    { key: "analyst", name: "Security Analyst", description: "Analyzes synthetic technical fixtures and drafts findings.", permissions: ["finding:propose"] },
    { key: "validator", name: "Independent Validator", description: "Checks consistency of findings and evidence. Never validates its own proposals.", permissions: ["finding:check"] },
    { key: "reporter", name: "Reporting Specialist", description: "Produces structured draft reports from validated findings.", permissions: ["report:draft"] },
  ]
  for (const def of agentDefs) {
    const existing = await db.agentRole.findFirst({ where: { orgId: harch.id, key: def.key } })
    if (!existing) {
      await db.agentRole.create({
        data: { orgId: harch.id, ...def, permissions: JSON.stringify(def.permissions) },
      })
    }
  }

  // Model providers: mock enabled, GLM disabled by default.
  let mockProvider = await db.modelProvider.findUnique({ where: { key: "mock" } })
  if (!mockProvider) {
    mockProvider = await db.modelProvider.create({
      data: {
        key: "mock",
        name: "Harch Mock Inference (development fixture)",
        kind: "INTERNAL",
        enabled: true,
        notes: "Deterministic in-process provider — the only enabled provider in this phase.",
      },
    })
    await db.modelDefinition.create({
      data: {
        providerId: mockProvider.id,
        key: "mock/general",
        name: "mock/general",
        capabilities: JSON.stringify({
          planning: true,
          analysis: true,
          validationSupport: true,
          reportDraft: true,
        }),
        contextWindow: 32768,
        active: true,
      },
    })
  }
  let glmProvider = await db.modelProvider.findUnique({ where: { key: "glm" } })
  if (!glmProvider) {
    glmProvider = await db.modelProvider.create({
      data: {
        key: "glm",
        name: "GLM (Z.ai) — external intelligence layer",
        kind: "EXTERNAL",
        enabled: false,
        notes:
          "DISABLED BY DEFAULT. Must stay disabled until Z.ai contractual compatibility is established (docs/06_ZAI_DEPENDENCY_REGISTER.md).",
      },
    })
    await db.modelDefinition.createMany({
      data: [
        {
          providerId: glmProvider.id,
          key: "glm/5.3",
          name: "GLM 5.3",
          capabilities: JSON.stringify({ reserved: true, contractPending: true }),
          contextWindow: 0,
          active: false,
        },
        {
          providerId: glmProvider.id,
          key: "glm/5.4",
          name: "GLM 5.4",
          capabilities: JSON.stringify({ reserved: true, contractPending: true }),
          contextWindow: 0,
          active: false,
        },
      ],
    })
  }

  // Org-default model policy (synthetic classification only, mock model only).
  let policy = await db.modelPolicy.findFirst({ where: { orgId: harch.id, engagementId: null } })
  if (!policy) {
    policy = await db.modelPolicy.create({
      data: {
        orgId: harch.id,
        name: "Harch default model policy",
        allowedModels: JSON.stringify(["mock/general"]),
        maxTokensPerMission: 50000,
        maxCostUnitsPerMission: 1000,
        allowedDataClassifications: JSON.stringify(["SYNTHETIC"]),
        allowFailover: false,
      },
    })
  }

  // Synthetic clients and an ACTIVE engagement with authorization.
  let atlas = await db.client.findFirst({ where: { orgId: harch.id, code: "ATLAS" } })
  if (!atlas) {
    atlas = await db.client.create({
      data: {
        orgId: harch.id,
        name: "Atlas Digital SARL (SYNTHETIC)",
        code: "ATLAS",
        sector: "technology",
        dataClassification: "SYNTHETIC",
        notes: "Fictional technology company used for development fixtures.",
      },
    })
  }
  let zenith = await db.client.findFirst({ where: { orgId: harch.id, code: "ZEN" } })
  if (!zenith) {
    zenith = await db.client.create({
      data: {
        orgId: harch.id,
        name: "Zenith Cloud (SYNTHETIC)",
        code: "ZEN",
        sector: "cloud-services",
        dataClassification: "SYNTHETIC",
        notes: "Fictional cloud services company used for development fixtures.",
      },
    })
  }

  const owner = await db.user.findUniqueOrThrow({ where: { email: "owner@harch.dev" } })
  let engagement = await db.engagement.findFirst({ where: { orgId: harch.id, title: "Application security baseline review (SYNTHETIC)" } })
  if (!engagement) {
    engagement = await db.engagement.create({
      data: {
        orgId: harch.id,
        clientId: atlas.id,
        title: "Application security baseline review (SYNTHETIC)",
        scopeSummary:
          "Configuration and dependency review of the fictional atlas-demo application environment. Development fixture only.",
        status: "ACTIVE",
      },
    })
    await db.authorizationRecord.create({
      data: {
        engagementId: engagement.id,
        scope: "Synthetic review of the atlas-demo fixture environment: configuration files, dependency manifest and mock logs.",
        constraints: "SYNTHETIC data only. No production systems are in scope. No active testing against any real system.",
        dataClassification: "SYNTHETIC",
        status: "ACTIVE",
        grantedBy: owner.id,
      },
    })
  }

  // --- Tenant 2: Northwind Systems (SYNTHETIC) — isolation test fixture ---
  const northwind = await ensureOrg({ name: "Northwind Systems (SYNTHETIC)", slug: "northwind-synth", kind: "customer" })
  await ensureUser({ orgId: northwind.id, email: "nw-admin@northwind.test", name: "Northwind Admin", role: "OWNER" })
  let nwClient = await db.client.findFirst({ where: { orgId: northwind.id, code: "NW" } })
  if (!nwClient) {
    nwClient = await db.client.create({
      data: { orgId: northwind.id, name: "Northwind Internal Systems (SYNTHETIC)", code: "NW", sector: "technology" },
    })
    await db.engagement.create({
      data: {
        orgId: northwind.id,
        clientId: nwClient.id,
        title: "Northwind fixture engagement (SYNTHETIC)",
        scopeSummary: "Fixture engagement belonging to a different tenant — used to prove isolation.",
        status: "DRAFT",
      },
    })
  }

  console.log("Seed complete (synthetic data only).")
  console.log(`Demo logins (password: ${DEV_PASSWORD}): owner@harch.dev, admin@harch.dev, analyst@harch.dev, validator@harch.dev, viewer@harch.dev`)
}

main()
  .catch((e) => {
    console.error(e)
    process.exit(1)
  })
  .finally(() => db.$disconnect())
