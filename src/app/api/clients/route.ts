import { requireCtx, serviceErrorResponse, readJson } from "@/server/http"
import { listClients, createClient } from "@/server/services/catalog"
import { clientSchema } from "@/lib/validation"

export async function GET() {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  try {
    const clients = await listClients({ orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role })
    return Response.json({ clients })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}

export async function POST(req: Request) {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  try {
    const parsed = clientSchema.safeParse(await readJson(req))
    if (!parsed.success) {
      return Response.json({ error: "Invalid client payload", issues: parsed.error.issues }, { status: 400 })
    }
    const client = await createClient(
      { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
      parsed.data,
    )
    return Response.json({ client }, { status: 201 })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
