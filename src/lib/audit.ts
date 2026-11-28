// Harch Platform — audit trail writer.
// Every meaningful state change is recorded with actor, entity and metadata.

import { db } from "@/lib/db"

export type AuditActor =
  | { kind: "USER"; userId: string | null }
  | { kind: "SYSTEM" }
  | { kind: "AGENT"; role: string }

export async function audit(
  orgId: string,
  actor: AuditActor,
  action: string,
  entity: string,
  entityId?: string,
  detail: Record<string, unknown> = {},
): Promise<void> {
  const actorKind =
    actor.kind === "AGENT" ? `AGENT:${actor.role}` : actor.kind === "USER" ? "USER" : "SYSTEM"
  const actorUserId = actor.kind === "USER" ? actor.userId : null
  await db.auditLog.create({
    data: {
      orgId,
      actorUserId,
      actorKind,
      action,
      entity,
      entityId: entityId ?? null,
      detail: JSON.stringify(detail),
    },
  })
}
