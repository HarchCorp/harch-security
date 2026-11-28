import { requireCtx, serviceErrorResponse } from "@/server/http"
import { planMission } from "@/server/services/workflow"

export async function POST(_req: Request, { params }: { params: Promise<{ id: string }> }) {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  const { id } = await params
  try {
    const result = await planMission(
      { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
      id,
    )
    return Response.json(result, { status: 201 })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
