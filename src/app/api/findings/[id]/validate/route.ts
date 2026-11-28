import { requireCtx, serviceErrorResponse, readJson } from "@/server/http"
import { validateFinding } from "@/server/services/workflow"
import { findingValidateSchema } from "@/lib/validation"

export async function POST(req: Request, { params }: { params: Promise<{ id: string }> }) {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  const { id } = await params
  try {
    const parsed = findingValidateSchema.safeParse(await readJson(req))
    if (!parsed.success) {
      return Response.json({ error: "Invalid validation payload" }, { status: 400 })
    }
    const finding = await validateFinding(
      { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
      id,
      parsed.data.decision,
      parsed.data.note,
    )
    return Response.json({ finding })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
