import { redirect } from "next/navigation"
import { getAuthContext } from "@/lib/auth"
import { listEngagements } from "@/server/services/catalog"
import { listClients } from "@/server/services/catalog"
import { CreateForm } from "@/components/platform/create-form"
import { ApiButton } from "@/components/platform/api-button"
import { hasPermission } from "@/lib/rbac"

export const dynamic = "force-dynamic"

export default async function EngagementsPage() {
  const ctx = await getAuthContext()
  if (!ctx) redirect("/login")
  const svcCtx = { orgId: ctx.orgId, userId: ctx.userId, role: ctx.role }
  const engagements = await listEngagements(svcCtx).catch(() => [])
  const clients = await listClients(svcCtx).catch(() => [])
  const canWrite = hasPermission(ctx.role, "engagement:write")
  const canAuthorize = hasPermission(ctx.role, "authorization:write")

  return (
    <div className="mx-auto max-w-6xl">
      <p className="font-mono text-[10px] uppercase tracking-widest text-sky-600">Engagements</p>
      <h1 className="mt-1 text-2xl font-bold tracking-tight text-neutral-950">Engagement records</h1>
      <p className="mt-2 max-w-2xl text-sm text-neutral-600">
        An engagement activates only after an authorization record exists.
        Missions inherit the authorized scope.
      </p>

      <div className="mt-6 space-y-4">
        {engagements.length === 0 && (
          <div className="rounded-xl border border-neutral-200 bg-white p-6 text-sm text-neutral-500">
            No engagements yet — register a client first.
          </div>
        )}
        {engagements.map((e) => (
          <div key={e.id} className="rounded-xl border border-neutral-200 bg-white p-6">
            <div className="flex flex-wrap items-start justify-between gap-4">
              <div className="min-w-0">
                <p className="font-mono text-[10px] uppercase tracking-widest text-neutral-400">
                  {e.client.code} · {e.status}
                </p>
                <h2 className="mt-1 text-base font-bold text-neutral-950">{e.title}</h2>
                <p className="mt-2 max-w-xl text-sm leading-relaxed text-neutral-600">{e.scopeSummary}</p>
                <p className="mt-3 font-mono text-[10px] text-neutral-400">
                  missions: {e._count.missions}
                </p>
              </div>
              <div className="flex flex-col gap-2">
                {e.status === "DRAFT" && canAuthorize && (
                  <CreateAuthorizationInline engagementId={e.id} />
                )}
                {e.status === "DRAFT" && canWrite && (
                  <ApiButton
                    endpoint={`/api/engagements/${e.id}/activate`}
                    label="Activate engagement"
                    successLabel="Activated"
                    className="bg-emerald-500 px-4 py-2 text-xs font-semibold uppercase tracking-wider text-white transition-colors hover:bg-emerald-400 disabled:opacity-50"
                  />
                )}
              </div>
            </div>
          </div>
        ))}
      </div>

      {canWrite && clients.length > 0 && (
        <div className="mt-8">
          <CreateForm
            endpoint="/api/engagements"
            title="Open a new engagement"
            submitLabel="Create engagement"
            fields={[
              {
                name: "clientId",
                label: "Client",
                type: "select",
                required: true,
                options: clients.map((c) => ({ value: c.id, label: `${c.code} — ${c.name}` })),
              },
              { name: "title", label: "Engagement title", placeholder: "Application security baseline review (SYNTHETIC)", required: true },
              { name: "scopeSummary", label: "Scope summary", type: "textarea", placeholder: "What is in scope (synthetic fixtures only)", required: true },
            ]}
          />
        </div>
      )}
    </div>
  )
}

function CreateAuthorizationInline({ engagementId }: { engagementId: string }) {
  return (
    <CreateForm
      endpoint="/api/authorizations"
      title="Register authorization record"
      submitLabel="Register authorization"
      fields={[
        { name: "engagementId", label: "Engagement", type: "select", required: true, defaultValue: engagementId, options: [{ value: engagementId, label: "This engagement" }] },
        { name: "scope", label: "Authorized scope", type: "textarea", placeholder: "Synthetic review of the fixture environment…", required: true },
        { name: "constraints", label: "Constraints", type: "textarea", placeholder: "SYNTHETIC data only. No production systems. No active testing." },
        { name: "dataClassification", label: "Data classification", type: "select", required: true, defaultValue: "SYNTHETIC", options: [{ value: "SYNTHETIC", label: "SYNTHETIC (only permitted in this phase)" }] },
      ]}
    />
  )
}
