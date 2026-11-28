import { requireCtx, serviceErrorResponse, readJson } from "@/server/http"
import { transitionMission } from "@/server/services/workflow"
import { missionTransitionSchema } from "@/lib/validation"

export async function POST(req: Request, { params }: { params: Promise<{ id: string }> }) {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  const { id } = await params
  try {
    const parsed = missionTransitionSchema.safeParse(await readJson(req))
    if (!parsed.success) {
      return Response.json({ error: "Invalid transition payload" }, { status: 400 })
    }
    const mission = await transitionMission(
      { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
      id,
      parsed.data.status,
    )
    return Response.json({ mission })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
