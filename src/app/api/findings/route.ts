import { requireCtx, serviceErrorResponse } from "@/server/http"
import { listFindings } from "@/server/services/workflow"

export async function GET() {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  try {
    const findings = await listFindings({
      orgId: auth.ctx.orgId,
      userId: auth.ctx.userId,
      role: auth.ctx.role,
    })
    return Response.json({ findings })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
