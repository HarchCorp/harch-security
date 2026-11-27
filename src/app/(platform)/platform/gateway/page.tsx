import { redirect } from "next/navigation"
import { db } from "@/lib/db"
import { getAuthContext } from "@/lib/auth"
import { hasPermission } from "@/lib/rbac"
import { ApiButton } from "@/components/platform/api-button"

export const dynamic = "force-dynamic"

export default async function GatewayPage() {
  const ctx = await getAuthContext()
  if (!ctx) redirect("/login")
  const orgId = ctx.orgId
  const providers = await db.modelProvider.findMany({
    include: { models: true },
    orderBy: { key: "asc" },
  })
  const policies = await db.modelPolicy.findMany({
    where: { orgId },
    orderBy: [{ engagementId: "desc" }, { createdAt: "desc" }],
  })
  const invocations = await db.modelInvocation.findMany({
    where: { orgId },
    orderBy: { createdAt: "desc" },
    take: 30,
  })
  const canConfigure = hasPermission(ctx.role, "gateway:configure")

  return (
    <div className="mx-auto max-w-6xl">
      <p className="font-mono text-[10px] uppercase tracking-widest text-sky-600">Model Gateway</p>
      <h1 className="mt-1 text-2xl font-bold tracking-tight text-neutral-950">Gateway control</h1>
      <p className="mt-2 max-w-2xl text-sm text-neutral-600">
        The only path to inference. Provider registry, active policies and the
        recorded invocations for this organization.
      </p>

      {/* Providers */}
      <section className="mt-6 space-y-4">
        {providers.map((p) => (
          <div key={p.id} className="rounded-xl border border-neutral-200 bg-white p-5">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <h2 className="text-sm font-bold text-neutral-950">{p.name}</h2>
                <p className="mt-1 font-mono text-[10px] uppercase tracking-wider text-neutral-400">
                  {p.key} · {p.kind} · models: {p.models.map((m) => m.key).join(", ") || "—"}
                </p>
                {p.notes && <p className="mt-2 max-w-xl text-xs leading-relaxed text-neutral-500">{p.notes}</p>}
              </div>
              <div className="flex items-center gap-3">
                <span
                  className={
                    p.enabled
                      ? "rounded-full border border-emerald-500/40 bg-emerald-50 px-3 py-1 font-mono text-[10px] uppercase tracking-wider text-emerald-700"
                      : "rounded-full border border-neutral-300 bg-neutral-50 px-3 py-1 font-mono text-[10px] uppercase tracking-wider text-neutral-500"
                  }
                >
                  {p.enabled ? "enabled" : "disabled"}
                </span>
                {canConfigure && (
                  <ApiButton
                    endpoint={`/api/gateway/providers/${p.key}/toggle`}
                    body={{ enabled: !p.enabled }}
                    label={p.enabled ? "Disable" : "Enable"}
                    successLabel="Updated"
                    className="border border-neutral-300 px-4 py-2 text-xs font-semibold uppercase tracking-wider text-neutral-700 transition-colors hover:bg-neutral-100 disabled:opacity-50"
                  />
                )}
              </div>
            </div>
          </div>
        ))}
      </section>

      {/* Policies */}
      <section className="mt-8">
        <h2 className="text-sm font-bold text-neutral-950">Active model policies</h2>
        <div className="mt-3 space-y-3">
          {policies.map((p) => {
            const allowed = JSON.parse(p.allowedModels) as string[]
            const classifications = JSON.parse(p.allowedDataClassifications) as string[]
            return (
              <div key={p.id} className="rounded-xl border border-neutral-200 bg-white p-5">
                <p className="font-mono text-[10px] uppercase tracking-wider text-neutral-400">
                  {p.name} {p.engagementId ? "· engagement-scoped" : "· organization default"}
                </p>
                <ul className="mt-2 grid gap-1 text-sm text-neutral-700 sm:grid-cols-2">
                  <li>Allowed models: <span className="font-mono text-xs text-sky-700">{allowed.join(", ")}</span></li>
                  <li>Allowed classifications: <span className="font-mono text-xs text-sky-700">{classifications.join(", ")}</span></li>
                  <li>Token budget per mission: <span className="font-mono">{p.maxTokensPerMission}</span></li>
                  <li>Cost budget per mission: <span className="font-mono">{p.maxCostUnitsPerMission}</span></li>
                  <li>Failover: <span className="font-mono">{p.allowFailover ? "ALLOWED (must be false)" : "disabled"}</span></li>
                </ul>
              </div>
            )
          })}
        </div>
      </section>

      {/* Invocations */}
      <section className="mt-8 overflow-hidden rounded-xl border border-neutral-200 bg-white">
        <div className="px-5 py-4">
          <h2 className="text-sm font-bold text-neutral-950">Invocation log (latest 30)</h2>
          <p className="mt-1 text-xs text-neutral-500">
            Denied and paused calls are recorded with their reasons — refusals are first-class records.
          </p>
        </div>
        <table className="w-full text-sm">
          <thead>
            <tr className="border-b border-neutral-200 text-left font-mono text-[10px] uppercase tracking-widest text-neutral-400">
              <th className="px-4 py-3">When</th>
              <th className="px-4 py-3">Purpose</th>
              <th className="px-4 py-3">Model</th>
              <th className="px-4 py-3">Role</th>
              <th className="px-4 py-3">Tokens</th>
              <th className="px-4 py-3">Status</th>
              <th className="px-4 py-3">Reason</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-neutral-100">
            {invocations.length === 0 && (
              <tr>
                <td colSpan={7} className="px-4 py-5 text-center text-neutral-500">
                  No invocations recorded yet.
                </td>
              </tr>
            )}
            {invocations.map((inv) => (
              <tr key={inv.id}>
                <td className="px-4 py-3 font-mono text-[10px] text-neutral-400">
                  {new Date(inv.createdAt).toLocaleString("en-GB")}
                </td>
                <td className="px-4 py-3 font-mono text-[10px] uppercase tracking-wider text-neutral-500">{inv.purpose}</td>
                <td className="px-4 py-3 font-mono text-xs text-sky-700">{inv.modelKey}</td>
                <td className="px-4 py-3 font-mono text-[10px] text-neutral-500">{inv.agentRole}</td>
                <td className="px-4 py-3 font-mono text-xs text-neutral-600">{inv.totalTokens}</td>
                <td className="px-4 py-3">
                  <span
                    className={
                      inv.status === "COMPLETED"
                        ? "text-emerald-600"
                        : inv.status === "DENIED"
                          ? "text-red-600"
                          : "text-amber-600"
                    }
                  >
                    {inv.status}
                  </span>
                </td>
                <td className="px-4 py-3 max-w-sm truncate font-mono text-[10px] text-neutral-400" title={inv.denyReason ?? ""}>
                  {inv.denyReason ?? "—"}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </div>
  )
}
