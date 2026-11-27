import { requireCtx, serviceErrorResponse } from "@/server/http"
import { runTask, recordModelUsageCost } from "@/server/services/workflow"

export async function POST(_req: Request, { params }: { params: Promise<{ id: string }> }) {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  const { id } = await params
  try {
    const result = await runTask(
      { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
      id,
    )
    // Cost visibility: attach the measured usage record for this invocation.
    if (result.invocationId) {
      const cost = await recordModelUsageCost(
        { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
        result.task.missionId,
        result.invocationId,
      )
      return Response.json({ ...result, cost })
    }
    return Response.json(result)
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
