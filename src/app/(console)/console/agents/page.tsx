import { redirect } from "next/navigation"
import { db } from "@/lib/db"
import { getAuthContext } from "@/lib/auth"
import { AGENT_ROLE_LABELS, type AgentRoleKey } from "@/lib/domain"

export const dynamic = "force-dynamic"

export default async function AgentsPage() {
  const ctx = await getAuthContext()
  if (!ctx) redirect("/login")
  const roles = await db.agentRole.findMany({
    where: { orgId: ctx.orgId },
    orderBy: { key: "asc" },
  })

  return (
    <div className="mx-auto max-w-6xl">
      <p className="font-mono text-[10px] uppercase tracking-widest text-sky-600">Agents</p>
      <h1 className="mt-1 text-2xl font-bold tracking-tight text-neutral-950">AI workforce registry</h1>
      <p className="mt-2 max-w-2xl text-sm text-neutral-600">
        Four logical roles inside the platform. These are not privileged
        independent actors: permissions are enforced by Harch infrastructure,
        and the permission keys below are informational mirrors of what the
        code enforces per role.
      </p>

      <div className="mt-6 grid gap-4 md:grid-cols-2">
        {roles.map((r) => (
          <div key={r.id} className="rounded-xl border border-neutral-200 bg-white p-6">
            <p className="font-mono text-[10px] uppercase tracking-widest text-sky-600">
              {r.key}
            </p>
            <h2 className="mt-1 text-base font-bold text-neutral-950">
              {r.name}
            </h2>
            <p className="mt-2 text-sm leading-relaxed text-neutral-600">{r.description}</p>
            <div className="mt-4 flex flex-wrap gap-2">
              {(JSON.parse(r.permissions) as string[]).map((perm) => (
                <span
                  key={perm}
                  className="rounded-full border border-neutral-200 bg-neutral-50 px-2.5 py-0.5 font-mono text-[10px] text-neutral-500"
                >
                  {perm}
                </span>
              ))}
            </div>
            <p className="mt-4 font-mono text-[10px] uppercase tracking-wider text-neutral-400">
              {r.active ? "active" : "inactive"}
            </p>
          </div>
        ))}
      </div>

      <div className="mt-8 rounded-xl border border-neutral-200 bg-white p-6">
        <h2 className="text-sm font-bold text-neutral-950">Enforcement model</h2>
        <ul className="mt-3 space-y-2 text-sm leading-relaxed text-neutral-600">
          <li>· Agents never hold provider credentials — every call passes the Model Gateway.</li>
          <li>· Agent permission keys are mirrored from code-enforced RBAC, not from prompts.</li>
          <li>· Model outputs are drafts until a human validator decides; the proposing executor cannot validate their own findings.</li>
          <li>· A complete execution history (task → invocation → finding → validation) is retained per mission.</li>
        </ul>
      </div>
    </div>
  )
}
