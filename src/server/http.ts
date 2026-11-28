// Harch Platform — HTTP handler helpers shared by all API routes.

import { getAuthContext } from "@/lib/auth"
import type { AuthContext } from "@/lib/auth"
import { ServiceError } from "@/server/services/catalog"

export async function requireCtx(): Promise<{ ctx: AuthContext } | { error: Response }> {
  const ctx = await getAuthContext()
  if (!ctx) {
    return { error: Response.json({ error: "Authentication required" }, { status: 401 }) }
  }
  return { ctx }
}

export function serviceErrorResponse(err: unknown): Response {
  if (err instanceof ServiceError) {
    return Response.json({ error: err.message }, { status: err.status })
  }
  console.error("[harch] unhandled service error:", err)
  return Response.json({ error: "Internal server error" }, { status: 500 })
}

export async function readJson<T>(req: Request): Promise<T> {
  try {
    return (await req.json()) as T
  } catch {
    throw new ServiceError("Invalid JSON body", 400)
  }
}
