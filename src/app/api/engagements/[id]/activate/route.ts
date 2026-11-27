import { requireCtx, serviceErrorResponse } from "@/server/http"
import { activateEngagement } from "@/server/services/catalog"

export async function POST(_req: Request, { params }: { params: Promise<{ id: string }> }) {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  const { id } = await params
  try {
    const engagement = await activateEngagement(
      { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
      id,
    )
    return Response.json({ engagement })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
