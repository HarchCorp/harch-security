import Link from "next/link"
import { redirect } from "next/navigation"
import { getAuthContext } from "@/lib/auth"
import { listMissions } from "@/server/services/workflow"
import { listEngagements } from "@/server/services/catalog"
import { CreateForm } from "@/components/platform/create-form"
import { hasPermission } from "@/lib/rbac"

export const dynamic = "force-dynamic"

const STATUS_STYLES: Record<string, string> = {
  PLANNING: "border-neutral-300 bg-neutral-50 text-neutral-600",
  EXECUTING: "border-sky-500/40 bg-sky-50 text-sky-700",
  VALIDATION: "border-amber-500/40 bg-amber-50 text-amber-700",
  REPORTING: "border-violet-500/40 bg-violet-50 text-violet-700",
  COMPLETED: "border-emerald-500/40 bg-emerald-50 text-emerald-700",
  PAUSED: "border-red-300 bg-red-50 text-red-600",
}

export default async function MissionsPage() {
  const ctx = await getAuthContext()
  if (!ctx) redirect("/login")
  const svcCtx = { orgId: ctx.orgId, userId: ctx.userId, role: ctx.role }
  const missions = await listMissions(svcCtx).catch(() => [])
  const engagements = await listEngagements(svcCtx).catch(() => [])
  const activeEngagements = engagements.filter((e) => e.status === "ACTIVE")
  const canWrite = hasPermission(ctx.role, "mission:write")

  return (
    <div className="mx-auto max-w-6xl">
      <p className="font-mono text-[10px] uppercase tracking-widest text-sky-600">Missions</p>
      <h1 className="mt-1 text-2xl font-bold tracking-tight text-neutral-950">Mission pipeline</h1>
      <p className="mt-2 max-w-2xl text-sm text-neutral-600">
        Open a mission to plan it, execute tasks through the Model Gateway, validate findings and finalize the report.
      </p>

      <div className="mt-6 space-y-3">
        {missions.length === 0 && (
          <div className="rounded-xl border border-neutral-200 bg-white p-6 text-sm text-neutral-500">
            No missions yet — create one on an ACTIVE engagement.
          </div>
        )}
        {missions.map((m) => (
          <Link
            key={m.id}
            href={`/platform/missions/${m.id}`}
            className="flex flex-wrap items-center justify-between gap-4 rounded-xl border border-neutral-200 bg-white p-5 transition-colors hover:border-neutral-400"
          >
            <div className="min-w-0">
              <p className="font-mono text-[10px] uppercase tracking-widest text-neutral-400">
                {m.code} · {m.engagement.client.code} · {m.engagement.client.name}
              </p>
              <h2 className="mt-1 truncate text-base font-bold text-neutral-950">{m.title}</h2>
              <p className="mt-1 font-mono text-[10px] text-neutral-400">
                tasks {m._count.tasks} · findings {m._count.findings}
              </p>
            </div>
            <span className={`rounded-full border px-3 py-1 font-mono text-[10px] uppercase tracking-wider ${STATUS_STYLES[m.status] ?? "border-neutral-300"}`}>
              {m.status}
            </span>
          </Link>
        ))}
      </div>

      {canWrite && activeEngagements.length > 0 && (
        <div className="mt-8">
          <CreateForm
            endpoint="/api/missions"
            title="Create a mission"
            submitLabel="Create mission"
            fields={[
              {
                name: "engagementId",
                label: "Engagement",
                type: "select",
                required: true,
                options: activeEngagements.map((e) => ({
                  value: e.id,
                  label: `${e.client.code} — ${e.title}`,
                })),
              },
              { name: "title", label: "Mission title", placeholder: "Baseline review — atlas-demo (SYNTHETIC)", required: true },
              { name: "objective", label: "Objective", type: "textarea", placeholder: "Review the synthetic fixture environment against the authorized scope", required: true },
            ]}
          />
        </div>
      )}
    </div>
  )
}
