import type { Metadata } from "next"
import { SectionLabel, SectionTitle, LightCard, DarkCard, StatusChip } from "@/components/site/brand"

export const metadata: Metadata = {
  title: "Company",
  description:
    "Harch Security — an AI-native cybersecurity company built by HarchCorp, initially operating from Morocco with international ambitions. Engineering phase.",
}

export default function CompanyPage() {
  return (
    <>
      <section className="bg-neutral-950 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <p className="mb-4 text-xs font-semibold uppercase tracking-[0.2em] text-sky-500">Company</p>
          <h1 className="max-w-3xl text-4xl font-bold tracking-tight text-white sm:text-6xl lg:text-7xl">
            A cybersecurity company built around its own operating platform.
          </h1>
          <p className="mt-6 max-w-2xl text-base leading-relaxed text-neutral-400 md:text-lg">
            Harch Security is the first business of HarchCorp. The company is
            designed as an AI-native security organization: a specialized AI
            workforce operates inside a proprietary platform, under permissions
            enforced by Harch-owned infrastructure — never by trusting model
            behavior alone.
          </p>
        </div>
      </section>

      <section className="bg-white py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>The thesis</SectionLabel>
          <SectionTitle>AI-native, not AI-assisted</SectionTitle>
          <div className="mt-8 grid gap-6 md:grid-cols-2">
            <LightCard>
              <h3 className="text-lg font-bold text-neutral-950">The conventional model</h3>
              <p className="mt-3 text-sm leading-relaxed text-neutral-600">
                A consultancy buys AI tooling to accelerate human consultants.
                The intellectual property stays in the tools; the firm remains
                a labor arbitrage on billable hours.
              </p>
            </LightCard>
            <LightCard>
              <h3 className="text-lg font-bold text-neutral-950">The Harch model</h3>
              <p className="mt-3 text-sm leading-relaxed text-neutral-600">
                The operational workforce — mission coordination, analysis,
                validation support and reporting — runs inside Harch-owned
                software with controlled model access. The organization keeps
                the process, the evidence, the validation and the economics.
              </p>
            </LightCard>
          </div>
        </div>
      </section>

      <section className="bg-neutral-950 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Facts as they stand</SectionLabel>
          <SectionTitle dark>The company today, without decoration</SectionTitle>
          <div className="mt-12 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
            {[
              { k: "Parent organization", v: "HarchCorp" },
              { k: "Founding market", v: "Morocco" },
              { k: "International ambition", v: "Europe, Middle East, North America (long-term)" },
              { k: "Company status", v: "Engineering phase — no commercial operations" },
              { k: "Team", v: "Not published" },
              { k: "Incorporation", v: "Open decision — legal structure not finalized" },
            ].map((f) => (
              <DarkCard key={f.k}>
                <p className="font-mono text-[10px] uppercase tracking-widest text-neutral-600">{f.k}</p>
                <p className="mt-2 text-sm font-medium text-neutral-200">{f.v}</p>
              </DarkCard>
            ))}
          </div>
          <div className="mt-12 flex flex-wrap gap-3">
            <StatusChip state="built">Platform foundation under active development</StatusChip>
            <StatusChip state="planned">Enterprise services, PASSI strategy, launch date — all open</StatusChip>
          </div>
        </div>
      </section>

      <section className="bg-white py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Market direction</SectionLabel>
          <SectionTitle>Where we intend to compete</SectionTitle>
          <p className="mt-4 max-w-2xl text-base leading-relaxed text-neutral-600">
            Market entry is planned in two simultaneous trajectories, executed
            progressively as capabilities and qualifications are established.
          </p>
          <div className="mt-12 grid gap-6 md:grid-cols-2">
            <LightCard>
              <h3 className="text-lg font-bold text-neutral-950">Commercial entry</h3>
              <p className="mt-3 text-sm leading-relaxed text-neutral-600">
                Technology companies, software businesses, SaaS platforms, IT
                integrators and accessible mid-sized organizations. We are not
                building an agency that stays small — the entry segment is
                where a new operator can prove outcomes quickly.
              </p>
            </LightCard>
            <LightCard>
              <h3 className="text-lg font-bold text-neutral-950">Enterprise development</h3>
              <p className="mt-3 text-sm leading-relaxed text-neutral-600">
                Banking, insurance, telecommunications, healthcare, industrial
                groups and public-sector institutions. These engagements demand
                qualifications, contractual depth and regulated processes — the
                company is designed for them from day one.
              </p>
            </LightCard>
          </div>
        </div>
      </section>
    </>
  )
}
