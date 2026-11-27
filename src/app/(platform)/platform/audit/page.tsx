import { redirect } from "next/navigation"
import { db } from "@/lib/db"
import { getAuthContext } from "@/lib/auth"

export const dynamic = "force-dynamic"

export default async function AuditPage() {
  const ctx = await getAuthContext()
  if (!ctx) redirect("/login")
  const entries = await db.auditLog.findMany({
    where: { orgId: ctx.orgId },
    orderBy: { createdAt: "desc" },
    take: 100,
    include: { user: { select: { email: true, name: true } } },
  })

  return (
    <div className="mx-auto max-w-6xl">
      <p className="font-mono text-[10px] uppercase tracking-widest text-sky-600">Audit</p>
      <h1 className="mt-1 text-2xl font-bold tracking-tight text-neutral-950">Audit trail</h1>
      <p className="mt-2 max-w-2xl text-sm text-neutral-600">
        Every state change recorded with actor, action and entity — latest 100
        entries for this organization.
      </p>

      <div className="mt-6 overflow-hidden rounded-xl border border-neutral-200 bg-white">
        <table className="w-full text-sm">
          <thead>
            <tr className="border-b border-neutral-200 text-left font-mono text-[10px] uppercase tracking-widest text-neutral-400">
              <th className="px-4 py-3">When</th>
              <th className="px-4 py-3">Actor</th>
              <th className="px-4 py-3">Action</th>
              <th className="px-4 py-3">Entity</th>
              <th className="px-4 py-3">Detail</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-neutral-100">
            {entries.length === 0 && (
              <tr>
                <td colSpan={5} className="px-4 py-5 text-center text-neutral-500">
                  No audit entries yet.
                </td>
              </tr>
            )}
            {entries.map((e) => (
              <tr key={e.id}>
                <td className="whitespace-nowrap px-4 py-3 font-mono text-[10px] text-neutral-400">
                  {new Date(e.createdAt).toLocaleString("en-GB")}
                </td>
                <td className="px-4 py-3 font-mono text-[10px] text-neutral-600">
                  {e.actorKind}
                  {e.user ? ` · ${e.user.email}` : ""}
                </td>
                <td className="px-4 py-3 font-mono text-[10px] uppercase tracking-wider text-sky-700">{e.action}</td>
                <td className="px-4 py-3 font-mono text-[10px] text-neutral-500">{e.entity}</td>
                <td className="max-w-sm truncate px-4 py-3 font-mono text-[10px] text-neutral-400" title={e.detail}>
                  {e.detail}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
