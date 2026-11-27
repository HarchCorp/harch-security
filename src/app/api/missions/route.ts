import { requireCtx, serviceErrorResponse, readJson } from "@/server/http"
import { listMissions, createMission, getMission } from "@/server/services/workflow"
import { missionSchema } from "@/lib/validation"

export async function GET() {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  try {
    const missions = await listMissions({
      orgId: auth.ctx.orgId,
      userId: auth.ctx.userId,
      role: auth.ctx.role,
    })
    return Response.json({ missions })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}

export async function POST(req: Request) {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  try {
    const parsed = missionSchema.safeParse(await readJson(req))
    if (!parsed.success) {
      return Response.json({ error: "Invalid mission payload", issues: parsed.error.issues }, { status: 400 })
    }
    const mission = await createMission(
      { orgId: auth.ctx.orgId, userId: auth.ctx.userId, role: auth.ctx.role },
      parsed.data,
    )
    return Response.json({ mission }, { status: 201 })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
