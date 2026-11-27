import { db } from "@/lib/db"
import { requireCtx, serviceErrorResponse } from "@/server/http"
import { getRegistryStatus } from "@/server/gateway"

export async function GET() {
  const auth = await requireCtx()
  if ("error" in auth) return auth.error
  try {
    const providers = await getRegistryStatus()
    const invocations = await db.modelInvocation.findMany({
      where: { orgId: auth.ctx.orgId },
      orderBy: { createdAt: "desc" },
      take: 50,
    })
    const policies = await db.modelPolicy.findMany({
      where: { orgId: auth.ctx.orgId },
      orderBy: { createdAt: "desc" },
    })
    return Response.json({ providers, invocations, policies })
  } catch (err) {
    return serviceErrorResponse(err)
  }
}
