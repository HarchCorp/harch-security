import { requireCtx, serviceErrorResponse } from "@/server/http"
import { finalizeReport } from "@/server/services/workflow"

export async function POST(_req: Request, { params }: { params: Promise<{ id: string }> }) {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  const { id } = await params
  try {
    const report = await finalizeReport(
      { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
      id,
    )
    return Response.json({ report })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
