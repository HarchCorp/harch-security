// Harch Platform — session authentication.
// Credentials + scrypt password hashing (node:crypto, no external dependency)
// + opaque session tokens stored in the database, transported in an HttpOnly cookie.

import { randomBytes } from "node:crypto"
import { cookies } from "next/headers"
import { db } from "@/lib/db"

export const SESSION_COOKIE = "harch_session"
const SESSION_TTL_HOURS = 12

export { hashPassword, verifyPassword, sha256 } from "@/lib/password"

export interface AuthContext {
  userId: string
  orgId: string
  email: string
  name: string
  role: string
}

export async function createSession(userId: string, orgId: string): Promise<string> {
  const token = randomBytes(32).toString("hex")
  const expiresAt = new Date(Date.now() + SESSION_TTL_HOURS * 3600 * 1000)
  await db.session.create({ data: { token, userId, orgId, expiresAt } })
  const jar = await cookies()
  jar.set(SESSION_COOKIE, token, {
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
    path: "/",
    maxAge: SESSION_TTL_HOURS * 3600,
  })
  return token
}

export async function destroySession(): Promise<void> {
  const jar = await cookies()
  const token = jar.get(SESSION_COOKIE)?.value
  if (token) {
    await db.session.deleteMany({ where: { token } })
  }
  jar.delete(SESSION_COOKIE)
}

export async function getAuthContext(): Promise<AuthContext | null> {
  const jar = await cookies()
  const token = jar.get(SESSION_COOKIE)?.value
  if (!token) return null
  const session = await db.session.findUnique({
    where: { token },
    include: { user: true },
  })
  if (!session) return null
  if (session.expiresAt < new Date()) {
    await db.session.delete({ where: { id: session.id } }).catch(() => undefined)
    return null
  }
  if (!session.user.active) return null
  return {
    userId: session.user.id,
    orgId: session.user.orgId,
    email: session.user.email,
    name: session.user.name,
    role: session.user.role,
  }
}
