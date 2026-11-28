import { requireCtx, serviceErrorResponse, readJson } from "@/server/http"
import { listEngagements, createEngagement } from "@/server/services/catalog"
import { engagementSchema } from "@/lib/validation"

export async function GET() {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  try {
    const engagements = await listEngagements({
      orgId: auth.ctx.orgId,
      userId: auth.ctx.userId,
      role: auth.ctx.role,
    })
    return Response.json({ engagements })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}

export async function POST(req: Request) {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  try {
    const parsed = engagementSchema.safeParse(await readJson(req))
    if (!parsed.success) {
      return Response.json({ error: "Invalid engagement payload", issues: parsed.error.issues }, { status: 400 })
    }
    const engagement = await createEngagement(
      { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
      parsed.data,
    )
    return Response.json({ engagement }, { status: 201 })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
