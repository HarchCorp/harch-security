import { requireCtx, serviceErrorResponse, readJson } from "@/server/http"
import { setProviderEnabled } from "@/server/gateway"
import { hasPermission } from "@/lib/rbac"
import { ServiceError } from "@/server/services/catalog"

export async function POST(req: Request, { params }: { params: Promise<{ key: string }> }) {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  const { key } = await params
  try {
    if (!hasPermission(auth.ctx.role, "gateway:configure")) {
      throw new ServiceError("Only the OWNER role may reconfigure the provider registry", 403)
    }
    const body = await readJson<{ enabled?: boolean }>(req)
    if (typeof body.enabled !== "boolean") {
      return Response.json({ error: "`enabled` (boolean) is required" }, { status: 400 })
    }
    const result = await setProviderEnabled(key, body.enabled, {
      orgId: auth.ctx.orgId,
      userId: auth.ctx.userId,
    })
    if (!result.ok) {
      return Response.json({ error: result.error }, { status: 403 })
    }
    return Response.json({ ok: true })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
