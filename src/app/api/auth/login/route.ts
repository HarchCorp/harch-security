import { db } from "@/lib/db"
import { verifyPassword, createSession } from "@/lib/auth"
import { loginSchema } from "@/lib/validation"
import { readJson } from "@/server/http"
import { ServiceError } from "@/server/services/catalog"

export async function POST(req: Request) {
  try {
    const body = await readJson(req)
    const parsed = loginSchema.safeParse(body)
    if (!parsed.success) {
      return Response.json({ error: "Invalid credentials payload" }, { status: 400 })
    }
    const user = await db.user.findUnique({ where: { email: parsed.data.email } })
    if (!user || !user.active || !verifyPassword(parsed.data.password, user.passwordHash)) {
      return Response.json({ error: "Invalid email or password" }, { status: 401 })
    }
    await createSession(user.id, user.orgId)
    return Response.json({
      user: { id: user.id, email: user.email, name: user.name, role: user.role },
    })
  } catch (err) {
    if (err instanceof ServiceError) {
      return Response.json({ error: err.message }, { status: err.status })
    }
    console.error("[harch] login error", err)
    return Response.json({ error: "Login failed" }, { status: 500 })
  }
}
