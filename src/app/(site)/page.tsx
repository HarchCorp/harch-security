import Link from "next/link"
import { ShieldCheck, Lock, FileSearch, GitBranch, Eye, ServerCog } from "lucide-react"
import {
  SiteBadge,
  DarkBadge,
  SectionLabel,
  SectionTitle,
  PrimaryCta,
  SecondaryCta,
  LightCard,
  DarkCard,
  CrosshairGrid,
  StatusChip,
} from "@/components/site/brand"
import { PipelineDemo } from "@/components/site/pipeline-demo"

export default function HomePage() {
  return (
    <>
      {/* Hero ---------------------------------------------------------------- */}
      <section className="relative overflow-hidden bg-neutral-950 py-20 md:py-32">
        <CrosshairGrid className="pointer-events-none absolute right-0 top-0 h-full w-1/2 opacity-60" />
        <div className="relative mx-auto max-w-6xl px-6">
          <DarkBadge>Harch Security</DarkBadge>
          <h1 className="mt-6 max-w-3xl text-4xl font-bold tracking-tight text-white sm:text-6xl lg:text-7xl">
            Cybersecurity outcomes, produced by an AI-native operating platform.
          </h1>
          <p className="mt-6 max-w-2xl text-base leading-relaxed text-neutral-400 md:text-lg">
            Harch Security is an AI-native cybersecurity company built by
            HarchCorp in Morocco. Our production system — mission orchestration,
            a controlled AI workforce, evidence handling and independent
            validation — is engineered in-house. Customers buy security
            outcomes, not access to models.
          </p>
          <div className="mt-10 flex flex-col gap-4 sm:flex-row">
            <PrimaryCta href="/capabilities">Capabilities</PrimaryCta>
            <SecondaryCta href="/technology" dark>
              The Platform
            </SecondaryCta>
          </div>
          <div className="mt-12 grid grid-cols-2 gap-6 border-t border-neutral-800 pt-8 sm:grid-cols-4">
            {[
              { k: "PHASE", v: "Engineering" },
              { k: "LOCATION", v: "Morocco" },
              { k: "DATA MODE", v: "Synthetic" },
              { k: "PRODUCTION", v: "Not started" },
            ].map((s) => (
              <div key={s.k}>
                <p className="font-mono text-[10px] uppercase tracking-widest text-neutral-600">{s.k}</p>
                <p className="mt-1 text-sm font-medium text-neutral-300">{s.v}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Principles ------------------------------------------------------------ */}
      <section className="bg-white py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Principles</SectionLabel>
          <SectionTitle>Non-negotiables of the operating system</SectionTitle>
          <div className="mt-12 grid gap-6 md:grid-cols-3">
            {[
              {
                icon: Lock,
                title: "Harch-owned infrastructure",
                body: "Mission orchestration, evidence management, validation and reporting are proprietary platform code — the company is never a thin interface around a model API.",
              },
              {
                icon: ShieldCheck,
                title: "Controlled model access",
                body: "Every model call passes a Harch Model Gateway: provider registry, policy evaluation, budgets and audit. Agents never hold credentials. No silent failover.",
              },
              {
                icon: Eye,
                title: "Evidence and independent validation",
                body: "Findings carry hash-verified evidence and remain drafts until a human validator decides. Machine output never becomes a professional determination by itself.",
              },
            ].map((item) => (
              <LightCard key={item.title}>
                <item.icon className="mb-5 h-6 w-6 text-sky-500" aria-hidden="true" />
                <h3 className="text-lg font-bold text-neutral-950">{item.title}</h3>
                <p className="mt-3 text-sm leading-relaxed text-neutral-600">{item.body}</p>
              </LightCard>
            ))}
          </div>
        </div>
      </section>

      {/* Interactive pipeline ---------------------------------------------------- */}
      <section className="bg-neutral-950 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Operating pipeline</SectionLabel>
          <SectionTitle dark>From intake to delivery, one controlled pipeline</SectionTitle>
          <p className="mt-4 max-w-2xl text-base leading-relaxed text-neutral-400">
            The first end-to-end workflow is implemented and tested in the
            platform foundation. Select a stage to see what it enforces.
          </p>
          <div className="mt-12">
            <PipelineDemo />
          </div>
        </div>
      </section>

      {/* Capability preview ------------------------------------------------------ */}
      <section className="bg-white py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Service direction</SectionLabel>
          <SectionTitle>Where the platform is aimed</SectionTitle>
          <p className="mt-4 max-w-2xl text-base leading-relaxed text-neutral-600">
            These are the service areas the company intends to operate once the
            engineering phase and required qualifications are complete. None is
            offered commercially today.
          </p>
          <div className="mt-12 grid gap-6 md:grid-cols-2 lg:grid-cols-4">
            {[
              { icon: FileSearch, title: "Security assessments", status: "planned" as const },
              { icon: ServerCog, title: "Vulnerability management", status: "planned" as const },
              { icon: Eye, title: "Security posture monitoring", status: "planned" as const },
              { icon: GitBranch, title: "Application & infrastructure security", status: "planned" as const },
            ].map((cap) => (
              <LightCard key={cap.title}>
                <cap.icon className="mb-5 h-6 w-6 text-sky-500" aria-hidden="true" />
                <h3 className="text-lg font-bold text-neutral-950">{cap.title}</h3>
                <div className="mt-4">
                  <StatusChip state={cap.status}>planned capability</StatusChip>
                </div>
              </LightCard>
            ))}
          </div>
        </div>
      </section>

      {/* Honest status ----------------------------------------------------------- */}
      <section className="bg-neutral-50 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Engineering status</SectionLabel>
          <SectionTitle>What exists today — stated plainly</SectionTitle>
          <div className="mt-12 grid gap-6 md:grid-cols-2">
            <DarkCard>
              <h3 className="text-lg font-bold text-white">Built and tested</h3>
              <ul className="mt-4 space-y-3 text-sm leading-relaxed text-neutral-400">
                <li>· Proprietary platform foundation: mission workflow, evidence records, validation and reporting with persistent storage.</li>
                <li>· Model Gateway with a mock inference provider, policy enforcement, budgets and usage accounting.</li>
                <li>· Tenant isolation, role-based access control and audit trails — verified by automated tests.</li>
                <li>· A disabled GLM connector interface: production model use requires contractual clearance first.</li>
              </ul>
            </DarkCard>
            <LightCard>
              <h3 className="text-lg font-bold text-neutral-950">Not yet real</h3>
              <ul className="mt-4 space-y-3 text-sm leading-relaxed text-neutral-600">
                <li>· No commercial cybersecurity service is operating.</li>
                <li>· No production AI provider is activated; no customer data has ever entered the platform.</li>
                <li>· No certifications, no PASSI qualification, no customer references, no operational history.</li>
                <li>· Commercial launch terms, pricing and legal structure remain open decisions.</li>
              </ul>
            </LightCard>
          </div>
        </div>
      </section>

      {/* CTA ------------------------------------------------------------------------ */}
      <section className="bg-neutral-950 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6 text-center">
          <SectionLabel>Contact</SectionLabel>
          <h2 className="mx-auto max-w-2xl text-2xl font-bold tracking-tight text-white md:text-4xl">
            If you engineer software and care about how it is secured, we
            would like to hear from you.
          </h2>
          <div className="mt-10 flex flex-col items-center justify-center gap-4 sm:flex-row">
            <PrimaryCta href="/contact">Get in touch</PrimaryCta>
            <SecondaryCta href="/company" dark>
              About the company
            </SecondaryCta>
          </div>
          <p className="mt-8 text-xs text-neutral-600">
            Harch Security is a development-stage project of HarchCorp.
          </p>
        </div>
      </section>
    </>
  )
}
