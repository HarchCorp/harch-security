import { requireCtx, serviceErrorResponse, readJson } from "@/server/http"
import { createAuthorization } from "@/server/services/catalog"
import { authorizationSchema } from "@/lib/validation"

export async function POST(req: Request) {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  try {
    const parsed = authorizationSchema.safeParse(await readJson(req))
    if (!parsed.success) {
      return Response.json({ error: "Invalid authorization payload", issues: parsed.error.issues }, { status: 400 })
    }
    const record = await createAuthorization(
      { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
      parsed.data,
    )
    return Response.json({ record }, { status: 201 })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
