import { db } from "@/lib/db"
import { requireCtx, serviceErrorResponse } from "@/server/http"
import { listCosts } from "@/server/services/workflow"

export async function GET() {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  try {
    const costs = await listCosts({
      orgId: auth.ctx.orgId,
      userId: auth.ctx.userId,
      role: auth.ctx.role,
    })
    // Aggregated usage summary (explicitly labeled as synthetic bookkeeping).
    const agg = await db.modelInvocation.aggregate({
      where: { orgId: auth.ctx.orgId },
      _count: { id: true },
      _sum: { totalTokens: true, costUnits: true },
    })
    return Response.json({
      costs,
      usage: {
        invocations: agg._count.id,
        totalTokens: agg._sum.totalTokens ?? 0,
        costUnits: agg._sum.costUnits ?? 0,
        note: "Synthetic development fixtures — no real provider spend exists in this phase.",
      },
    })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
