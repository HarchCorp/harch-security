import { requireCtx, serviceErrorResponse } from "@/server/http"
import { listAudit } from "@/server/services/workflow"

export async function GET() {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  try {
    const entries = await listAudit(
      { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
      150,
    )
    return Response.json({ entries })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
