import { redirect } from "next/navigation"
import { getAuthContext } from "@/lib/auth"
import { listClients } from "@/server/services/catalog"
import { CreateForm } from "@/components/platform/create-form"
import { hasPermission } from "@/lib/rbac"

export const dynamic = "force-dynamic"

export default async function ClientsPage() {
  const ctx = await getAuthContext()
  if (!ctx) redirect("/login")
  const svcCtx = { orgId: ctx.orgId, userId: ctx.userId, role: ctx.role }
  const clients = await listClients(svcCtx).catch(() => [])
  const canWrite = hasPermission(ctx.role, "client:write")

  return (
    <div className="mx-auto max-w-6xl">
      <p className="font-mono text-[10px] uppercase tracking-widest text-sky-600">Clients</p>
      <h1 className="mt-1 text-2xl font-bold tracking-tight text-neutral-950">Client registry</h1>
      <p className="mt-2 max-w-2xl text-sm text-neutral-600">
        Synthetic client fixtures only. Every record is scoped to your organization and invisible to other tenants.
      </p>

      <div className="mt-6 overflow-hidden rounded-xl border border-neutral-200 bg-white">
        <table className="w-full text-sm">
          <thead>
            <tr className="border-b border-neutral-200 text-left font-mono text-[10px] uppercase tracking-widest text-neutral-400">
              <th className="px-4 py-3">Code</th>
              <th className="px-4 py-3">Name</th>
              <th className="px-4 py-3">Sector</th>
              <th className="px-4 py-3">Classification</th>
              <th className="px-4 py-3">Engagements</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-neutral-100">
            {clients.length === 0 && (
              <tr>
                <td colSpan={5} className="px-4 py-6 text-center text-neutral-500">
                  No clients recorded yet.
                </td>
              </tr>
            )}
            {clients.map((c) => (
              <tr key={c.id}>
                <td className="px-4 py-3 font-mono text-xs text-sky-700">{c.code}</td>
                <td className="px-4 py-3 font-medium text-neutral-950">{c.name}</td>
                <td className="px-4 py-3 text-neutral-600">{c.sector}</td>
                <td className="px-4 py-3">
                  <span className="rounded-full border border-neutral-200 bg-neutral-50 px-2 py-0.5 font-mono text-[10px] uppercase tracking-wider text-neutral-500">
                    {c.dataClassification}
                  </span>
                </td>
                <td className="px-4 py-3 font-mono text-neutral-700">{c._count.engagements}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {canWrite && (
        <div className="mt-8">
          <CreateForm
            endpoint="/api/clients"
            title="Register a synthetic client"
            submitLabel="Register client"
            fields={[
              { name: "name", label: "Client name", placeholder: "Fictional company SARL (SYNTHETIC)", required: true },
              { name: "code", label: "Client code", placeholder: "ATLAS", required: true },
              { name: "sector", label: "Sector", placeholder: "technology", required: true },
              { name: "notes", label: "Notes", type: "textarea", placeholder: "Optional fixture notes" },
            ]}
          />
        </div>
      )}
    </div>
  )
}
