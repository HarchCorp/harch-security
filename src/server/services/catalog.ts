// Harch Platform — catalog services (clients, engagements, authorizations).
// Every query is tenant-scoped: results are filtered by the caller's orgId and
// cross-tenant access returns null / throws NotFound.

import { db } from "@/lib/db"
import { audit } from "@/lib/audit"
import { hasPermission } from "@/lib/rbac"
import type { Permission } from "@/lib/rbac"

export class ServiceError extends Error {
  status: number
  constructor(message: string, status = 400) {
    super(message)
    this.status = status
  }
}

export class NotFound extends ServiceError {
  constructor(message = "Resource not found in your organization") {
    super(message, 404)
  }
}

export class Forbidden extends ServiceError {
  constructor(message = "Insufficient permissions") {
    super(message, 403)
  }
}

export interface SvcCtx {
  orgId: string
  userId: string
  role: string
}

export function requirePermission(ctx: SvcCtx, permission: Permission) {
  if (!hasPermission(ctx.role, permission)) {
    throw new Forbidden(`Role ${ctx.role} lacks permission ${permission}`)
  }
}

// --- Clients ---------------------------------------------------------------

export interface CreateClientInput {
  name: string
  code: string
  sector: string
  notes?: string
}

export async function createClient(ctx: SvcCtx, input: CreateClientInput) {
  requirePermission(ctx, "client:write")
  const existing = await db.client.findFirst({ where: { orgId: ctx.orgId, code: input.code } })
  if (existing) throw new ServiceError(`Client code "${input.code}" already exists in this organization`)
  const client = await db.client.create({
    data: {
      orgId: ctx.orgId,
      name: input.name,
      code: input.code,
      sector: input.sector,
      dataClassification: "SYNTHETIC", // this phase is synthetic-only
      notes: input.notes ?? null,
    },
  })
  await audit(ctx.orgId, { kind: "USER", userId: ctx.userId }, "CLIENT_CREATED", "Client", client.id, {
    code: client.code,
    name: client.name,
  })
  return client
}

export async function listClients(ctx: SvcCtx) {
  requirePermission(ctx, "client:read")
  return db.client.findMany({
    where: { orgId: ctx.orgId },
    orderBy: { createdAt: "desc" },
    include: { _count: { select: { engagements: true } } },
  })
}

export async function getClient(ctx: SvcCtx, id: string) {
  requirePermission(ctx, "client:read")
  const client = await db.client.findFirst({ where: { id, orgId: ctx.orgId } })
  if (!client) throw new NotFound()
  return client
}

// --- Engagements ------------------------------------------------------------

export interface CreateEngagementInput {
  clientId: string
  title: string
  scopeSummary: string
}

export async function createEngagement(ctx: SvcCtx, input: CreateEngagementInput) {
  requirePermission(ctx, "engagement:write")
  const client = await db.client.findFirst({ where: { id: input.clientId, orgId: ctx.orgId } })
  if (!client) throw new NotFound("Client not found in your organization")
  const engagement = await db.engagement.create({
    data: {
      orgId: ctx.orgId,
      clientId: client.id,
      title: input.title,
      scopeSummary: input.scopeSummary,
      status: "DRAFT",
    },
  })
  await audit(ctx.orgId, { kind: "USER", userId: ctx.userId }, "ENGAGEMENT_CREATED", "Engagement", engagement.id, {
    title: engagement.title,
    clientId: client.id,
  })
  return engagement
}

export async function listEngagements(ctx: SvcCtx) {
  requirePermission(ctx, "engagement:read")
  return db.engagement.findMany({
    where: { orgId: ctx.orgId },
    orderBy: { createdAt: "desc" },
    include: { client: true, _count: { select: { missions: true } } },
  })
}

export async function getEngagement(ctx: SvcCtx, id: string) {
  requirePermission(ctx, "engagement:read")
  const engagement = await db.engagement.findFirst({
    where: { id, orgId: ctx.orgId },
    include: { client: true, authorizations: true },
  })
  if (!engagement) throw new NotFound()
  return engagement
}

export async function activateEngagement(ctx: SvcCtx, id: string) {
  requirePermission(ctx, "engagement:write")
  const engagement = await db.engagement.findFirst({ where: { id, orgId: ctx.orgId } })
  if (!engagement) throw new NotFound()
  if (engagement.status !== "DRAFT") throw new ServiceError("Only DRAFT engagements can be activated")
  const auth = await db.authorizationRecord.findFirst({
    where: { engagementId: engagement.id, status: "ACTIVE" },
  })
  if (!auth) {
    throw new ServiceError(
      "An engagement must have an ACTIVE authorization record before it can be activated",
    )
  }
  const updated = await db.engagement.update({ where: { id }, data: { status: "ACTIVE" } })
  await audit(ctx.orgId, { kind: "USER", userId: ctx.userId }, "ENGAGEMENT_ACTIVATED", "Engagement", id, {})
  return updated
}

// --- Authorization records --------------------------------------------------

export interface CreateAuthorizationInput {
  engagementId: string
  scope: string
  constraints?: string
  dataClassification: "SYNTHETIC" | "INTERNAL" | "RESTRICTED"
}

export async function createAuthorization(ctx: SvcCtx, input: CreateAuthorizationInput) {
  requirePermission(ctx, "authorization:write")
  const engagement = await db.engagement.findFirst({
    where: { id: input.engagementId, orgId: ctx.orgId },
  })
  if (!engagement) throw new NotFound("Engagement not found in your organization")
  if (input.dataClassification !== "SYNTHETIC") {
    throw new ServiceError(
      "This development phase only permits SYNTHETIC data classifications — real customer data must never enter the platform",
    )
  }
  const record = await db.authorizationRecord.create({
    data: {
      engagementId: engagement.id,
      scope: input.scope,
      constraints: input.constraints ?? null,
      dataClassification: input.dataClassification,
      status: "ACTIVE",
      grantedBy: ctx.userId,
    },
  })
  await audit(ctx.orgId, { kind: "USER", userId: ctx.userId }, "AUTHORIZATION_REGISTERED", "AuthorizationRecord", record.id, {
    engagementId: engagement.id,
    classification: input.dataClassification,
  })
  return record
}
