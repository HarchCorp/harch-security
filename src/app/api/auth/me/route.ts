import { getAuthContext } from "@/lib/auth"

export async function GET() {
  const ctx = await getAuthContext()
  if (!ctx) return Response.json({ user: null }, { status: 401 })
  return Response.json({ user: ctx })
}
