import { requireCtx, serviceErrorResponse } from "@/server/http"
import { getMission } from "@/server/services/workflow"

export async function GET(_req: Request, { params }: { params: Promise<{ id: string }> }) {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  const { id } = await params
  try {
    const mission = await getMission(
      { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
      id,
    )
    return Response.json({ mission })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
