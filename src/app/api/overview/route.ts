import { db } from "@/lib/db"
import { requireCtx } from "@/server/http"

export async function GET() {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  const orgId = auth.ctx.orgId
  const [clients, engagements, missions, findings, invocations] = await Promise.all([
    db.client.count({ where: { orgId } }),
    db.engagement.count({ where: { orgId } }),
    db.mission.count({ where: { orgId } }),
    db.finding.count({ where: { mission: { orgId } } }),
    db.modelInvocation.count({ where: { orgId } }),
  ])
  const findingsByStatus = await db.finding.groupBy({
    by: ["status"],
    where: { mission: { orgId } },
    _count: { _all: true },
  })
  const missionByStatus = await db.mission.groupBy({
    by: ["status"],
    where: { orgId },
    _count: { _all: true },
  })
  return Response.json({
    counts: { clients, engagements, missions, findings, invocations },
    findingsByStatus: findingsByStatus.map((g) => ({ status: g.status, count: g._count._all })),
    missionByStatus: missionByStatus.map((g) => ({ status: g.status, count: g._count._all })),
  })
}
