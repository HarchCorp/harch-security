import { db } from "@/lib/db"
import { getAuthContext } from "@/lib/auth"
import { redirect } from "next/navigation"
import Link from "next/link"

export const dynamic = "force-dynamic"

export default async function PlatformOverview() {
  const ctx = await getAuthContext()
  if (!ctx) redirect("/login")
  const orgId = ctx.orgId

  const [clients, engagements, missions, findings, invocations, auditCount] = await Promise.all([
    db.client.count({ where: { orgId } }),
    db.engagement.count({ where: { orgId } }),
    db.mission.count({ where: { orgId } }),
    db.finding.count({ where: { mission: { orgId } } }),
    db.modelInvocation.count({ where: { orgId } }),
    db.auditLog.count({ where: { orgId } }),
  ])
  const missionsByStatus = await db.mission.groupBy({
    by: ["status"],
    where: { orgId },
    _count: { _all: true },
  })
  const findingsByStatus = await db.finding.groupBy({
    by: ["status"],
    where: { mission: { orgId } },
    _count: { _all: true },
  })
  const usage = await db.modelInvocation.aggregate({
    where: { orgId },
    _sum: { totalTokens: true },
  })
  const providers = await db.modelProvider.findMany({ orderBy: { key: "asc" } })

  return (
    <div className="mx-auto max-w-6xl">
      <div className="flex items-baseline justify-between">
        <div>
          <p className="font-mono text-[10px] uppercase tracking-widest text-sky-600">Overview</p>
          <h1 className="mt-1 text-2xl font-bold tracking-tight text-neutral-950">Operating state</h1>
        </div>
        <p className="text-xs text-neutral-500">
          Organization: <span className="font-mono">{ctx.orgId.slice(0, 8)}…</span>
        </p>
      </div>

      <div className="mt-6 grid grid-cols-2 gap-4 md:grid-cols-3 lg:grid-cols-6">
        {[
          { label: "Clients", value: clients },
          { label: "Engagements", value: engagements },
          { label: "Missions", value: missions },
          { label: "Findings", value: findings },
          { label: "Model calls", value: invocations },
          { label: "Audit entries", value: auditCount },
        ].map((s) => (
          <div key={s.label} className="rounded-xl border border-neutral-200 bg-white p-4">
            <p className="font-mono text-[10px] uppercase tracking-widest text-neutral-400">{s.label}</p>
            <p className="mt-1 text-2xl font-bold text-neutral-950">{s.value}</p>
          </div>
        ))}
      </div>

      <div className="mt-8 grid gap-6 lg:grid-cols-2">
        <div className="rounded-xl border border-neutral-200 bg-white p-6">
          <h2 className="text-sm font-bold text-neutral-950">Missions by status</h2>
          <ul className="mt-4 space-y-2">
            {missionsByStatus.length === 0 && <li className="text-sm text-neutral-500">No missions yet — create an engagement first.</li>}
            {missionsByStatus.map((g) => (
              <li key={g.status} className="flex items-center justify-between text-sm">
                <span className="font-mono text-xs uppercase tracking-wider text-neutral-600">{g.status}</span>
                <span className="font-bold text-neutral-950">{g._count._all}</span>
              </li>
            ))}
          </ul>
        </div>
        <div className="rounded-xl border border-neutral-200 bg-white p-6">
          <h2 className="text-sm font-bold text-neutral-950">Findings by status</h2>
          <ul className="mt-4 space-y-2">
            {findingsByStatus.length === 0 && <li className="text-sm text-neutral-500">No findings recorded yet.</li>}
            {findingsByStatus.map((g) => (
              <li key={g.status} className="flex items-center justify-between text-sm">
                <span className="font-mono text-xs uppercase tracking-wider text-neutral-600">{g.status}</span>
                <span className="font-bold text-neutral-950">{g._count._all}</span>
              </li>
            ))}
          </ul>
        </div>
      </div>

      <div className="mt-6 rounded-xl border border-neutral-200 bg-white p-6">
        <h2 className="text-sm font-bold text-neutral-950">Model provider registry</h2>
        <ul className="mt-4 divide-y divide-neutral-100">
          {providers.map((p) => (
            <li key={p.id} className="flex items-center justify-between py-3">
              <div>
                <p className="text-sm font-medium text-neutral-950">{p.name}</p>
                <p className="font-mono text-[10px] uppercase tracking-wider text-neutral-400">
                  {p.key} · {p.kind}
                </p>
              </div>
              <span
                className={
                  p.enabled
                    ? "rounded-full border border-emerald-500/40 bg-emerald-50 px-3 py-1 font-mono text-[10px] uppercase tracking-wider text-emerald-700"
                    : "rounded-full border border-neutral-300 bg-neutral-50 px-3 py-1 font-mono text-[10px] uppercase tracking-wider text-neutral-500"
                }
              >
                {p.enabled ? "enabled" : "disabled"}
              </span>
            </li>
          ))}
        </ul>
        <p className="mt-4 text-xs leading-relaxed text-neutral-500">
          GLM remains disabled by default pending Z.ai contractual clearance.
          Total tokens accounted: <span className="font-mono">{usage._sum.totalTokens ?? 0}</span> (synthetic).
        </p>
      </div>

      <div className="mt-6 flex flex-wrap gap-3">
        <Link
          href="/platform/missions"
          className="bg-emerald-500 px-6 py-3 text-xs font-semibold uppercase tracking-wider text-white transition-colors hover:bg-emerald-400"
        >
          Open missions
        </Link>
        <Link
          href="/platform/engagements"
          className="border border-neutral-300 px-6 py-3 text-xs font-semibold uppercase tracking-wider text-neutral-950 transition-colors hover:bg-neutral-100"
        >
          Manage engagements
        </Link>
      </div>
    </div>
  )
}
