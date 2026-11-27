import type { Metadata } from "next"
import { SectionLabel, SectionTitle, LightCard, DarkCard, StatusChip } from "@/components/site/brand"

export const metadata: Metadata = {
  title: "Technology",
  description:
    "The Harch Security Platform: a modular monolith with mission orchestration, tenant isolation, a Model Gateway with mock inference, and a disabled GLM connector pending contractual clearance.",
}

export default function TechnologyPage() {
  return (
    <>
      <section className="bg-neutral-950 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <p className="mb-4 text-xs font-semibold uppercase tracking-[0.2em] text-sky-500">Technology</p>
          <h1 className="max-w-3xl text-4xl font-bold tracking-tight text-white sm:text-6xl lg:text-7xl">
            One platform. One gateway. Full traceability.
          </h1>
          <p className="mt-6 max-w-2xl text-base leading-relaxed text-neutral-400 md:text-lg">
            The Harch Security Platform is the company&apos;s core software
            asset: a modular monolith that operates missions, enforces
            permissions, accounts for every model call, and keeps a complete
            audit trail.
          </p>
        </div>
      </section>

      {/* Architecture diagram (text-diagram, deliberately restrained) */}
      <section className="bg-white py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Architecture</SectionLabel>
          <SectionTitle>The first foundation, as built</SectionTitle>
          <div className="mt-12 grid gap-4">
            {[
              {
                layer: "PUBLIC WEBSITE",
                body: "Corporate site (this site) — honest capability statements, no production deployment.",
                tone: "light",
              },
              {
                layer: "OPERATOR APPLICATION",
                body: "Authenticated operator interface: clients, engagements, authorizations, missions, findings, validation, reports, costs, audit.",
                tone: "light",
              },
              {
                layer: "MISSION WORKFLOW ENGINE",
                body: "State-machine-driven pipeline: planning → execution → validation → reporting → completed, with persistent records and explicit transitions.",
                tone: "light",
              },
              {
                layer: "HARCH MODEL GATEWAY",
                body: "Provider registry · policy evaluation · data-classification checks · budgets · rate limits · usage accounting · audit events · structured-output validation.",
                tone: "dark",
              },
              {
                layer: "PROVIDERS",
                body: "Mock inference provider (ENABLED, deterministic, synthetic) · GLM connector (DISABLED by default — awaits contractual clearance). No alternative providers. No silent failover.",
                tone: "dark",
              },
              {
                layer: "PERSISTENCE & AUDIT",
                body: "Tenant-scoped relational store (SQLite in development, PostgreSQL-ready schema) · append-only audit log · session auth with scrypt password hashing.",
                tone: "light",
              },
            ].map((row) =>
              row.tone === "dark" ? (
                <DarkCard key={row.layer} className="!p-6">
                  <p className="font-mono text-xs uppercase tracking-widest text-sky-400">{row.layer}</p>
                  <p className="mt-2 text-sm leading-relaxed text-neutral-400">{row.body}</p>
                </DarkCard>
              ) : (
                <LightCard key={row.layer} className="!p-6">
                  <p className="font-mono text-xs uppercase tracking-widest text-neutral-400">{row.layer}</p>
                  <p className="mt-2 text-sm leading-relaxed text-neutral-600">{row.body}</p>
                </LightCard>
              ),
            )}
          </div>
        </div>
      </section>

      {/* Model gateway detail */}
      <section className="bg-neutral-950 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Model Gateway</SectionLabel>
          <SectionTitle dark>Model access under platform control</SectionTitle>
          <p className="mt-4 max-w-2xl text-base leading-relaxed text-neutral-400">
            Agents never own provider credentials and never decide which model
            to call. The gateway is the only path to inference, and it refuses
            calls that violate policy.
          </p>
          <div className="mt-12 grid gap-6 md:grid-cols-2">
            <DarkCard>
              <h3 className="text-lg font-bold text-white">Enforced before every call</h3>
              <ul className="mt-4 space-y-3 text-sm leading-relaxed text-neutral-400">
                <li>· Provider must be registered and explicitly enabled.</li>
                <li>· Model must be allowed by the active policy.</li>
                <li>· Data classification must be permitted to leave the platform (SYNTHETIC only in this phase).</li>
                <li>· Mission token budget and cost budget must not be exhausted.</li>
                <li>· Org-level hourly rate limit must not be exceeded.</li>
              </ul>
            </DarkCard>
            <DarkCard>
              <h3 className="text-lg font-bold text-white">Recorded after every call</h3>
              <ul className="mt-4 space-y-3 text-sm leading-relaxed text-neutral-400">
                <li>· Input/output token counts and estimated cost units.</li>
                <li>· Latency, purpose, agent role and mission reference.</li>
                <li>· Truncated request summary and response excerpt — never full payloads.</li>
                <li>· Structured-output validation results for machine-readable outputs.</li>
                <li>· Every refusal is recorded too: denied, paused or failed, with its reason.</li>
              </ul>
            </DarkCard>
          </div>
          <div className="mt-10">
            <StatusChip state="external">GLM connector — disabled by default, pending Z.ai contractual clarification</StatusChip>
          </div>
        </div>
      </section>

      {/* AI workforce */}
      <section className="bg-white py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>AI workforce</SectionLabel>
          <SectionTitle>Four logical roles, zero privileged actors</SectionTitle>
          <div className="mt-12 grid gap-6 md:grid-cols-2 lg:grid-cols-4">
            {[
              { role: "Mission Coordinator", body: "Organizes missions and drafts task plans from the authorized scope." },
              { role: "Security Analyst", body: "Analyzes synthetic fixtures and proposes findings as drafts." },
              { role: "Independent Validator", body: "Checks consistency of findings and evidence — never validates its own proposals." },
              { role: "Reporting Specialist", body: "Assembles structured draft reports from validated findings." },
            ].map((r) => (
              <LightCard key={r.role}>
                <p className="font-mono text-[10px] uppercase tracking-widest text-sky-500">Logical role</p>
                <h3 className="mt-2 text-lg font-bold text-neutral-950">{r.role}</h3>
                <p className="mt-3 text-sm leading-relaxed text-neutral-600">{r.body}</p>
              </LightCard>
            ))}
          </div>
          <p className="mt-10 max-w-2xl text-sm leading-relaxed text-neutral-500">
            These are roles inside the platform, not independent privileged
            agents: permissions are enforced by Harch infrastructure, and every
            model-generated output remains a draft until human validation.
          </p>
        </div>
      </section>

      {/* Stack */}
      <section className="bg-neutral-50 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Engineering stack</SectionLabel>
          <SectionTitle>Deliberate, boring, auditable</SectionTitle>
          <div className="mt-8 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
            {[
              { k: "TypeScript + Next.js", v: "One language, one deployable modular monolith" },
              { k: "Prisma + relational store", v: "SQLite in development, PostgreSQL-ready schema" },
              { k: "Zod validation", v: "Every mutation validated at the boundary" },
              { k: "Automated tests", v: "Unit, workflow integration and tenant-isolation suites" },
            ].map((t) => (
              <div key={t.k} className="rounded-2xl border border-neutral-200 bg-white p-6">
                <p className="text-sm font-bold text-neutral-950">{t.k}</p>
                <p className="mt-2 text-sm leading-relaxed text-neutral-600">{t.v}</p>
              </div>
            ))}
          </div>
          <p className="mt-10 max-w-2xl text-sm leading-relaxed text-neutral-500">
            No microservices, no GPU infrastructure, no unnecessary managed
            dependencies — until scale justifies them. Architecture decisions
            are recorded as ADRs in the repository.
          </p>
        </div>
      </section>
    </>
  )
}
