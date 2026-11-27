import type { Metadata } from "next"
import { FileSearch, ServerCog, Eye, GitBranch, Wrench, Radar } from "lucide-react"
import { SectionLabel, SectionTitle, LightCard, StatusChip } from "@/components/site/brand"

export const metadata: Metadata = {
  title: "Capabilities",
  description:
    "The service areas Harch Security intends to operate: security assessments, vulnerability management, posture monitoring, application and infrastructure security, remediation assistance. Planned capabilities — none offered commercially yet.",
}

const CAPABILITIES = [
  {
    icon: FileSearch,
    title: "Security assessments",
    body: "Structured reviews of applications, configurations and processes with evidence-backed findings, severity classification and remediation direction. Assessment workflow — intake, authorization, execution, validation, reporting — is implemented in the platform foundation.",
  },
  {
    icon: ServerCog,
    title: "Vulnerability management",
    body: "Continuous identification, triage and tracking of exposures with per-finding lifecycle records: proposed, validated, rejected — every state change audited.",
  },
  {
    icon: Eye,
    title: "Security posture monitoring",
    body: "Recurring evaluation of an environment's control state, producing comparable snapshots over time. The mission-based pipeline is designed for repeatable execution.",
  },
  {
    icon: GitBranch,
    title: "Application & infrastructure security",
    body: "Review of code-level and configuration-level security properties in controlled, authorized environments — engineered around fixture-based analysis first.",
  },
  {
    icon: Wrench,
    title: "Remediation assistance",
    body: "Guidance derived from validated findings only: sequenced, prioritized recommendations with the evidence that produced them attached.",
  },
  {
    icon: Radar,
    title: "Further specialist services",
    body: "Additional areas will be considered only after the core pipeline is proven and required qualifications are obtained.",
  },
]

export default function CapabilitiesPage() {
  return (
    <>
      <section className="bg-neutral-950 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <p className="mb-4 text-xs font-semibold uppercase tracking-[0.2em] text-sky-500">Capabilities</p>
          <h1 className="max-w-3xl text-4xl font-bold tracking-tight text-white sm:text-6xl lg:text-7xl">
            Security outcomes, delivered through one pipeline.
          </h1>
          <p className="mt-6 max-w-2xl text-base leading-relaxed text-neutral-400 md:text-lg">
            Customers should buy concrete outcomes — verified findings,
            managed exposures, improved posture — not access to AI agents. The
            capability set below is where the platform is aimed. These are{" "}
            <span className="text-neutral-200">planned services</span>, stated
            honestly: no commercial service is operating yet.
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <StatusChip state="planned">Service areas — engineering phase</StatusChip>
            <StatusChip state="built">Underlying workflow — implemented &amp; tested</StatusChip>
          </div>
        </div>
      </section>

      <section className="bg-white py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Service areas</SectionLabel>
          <SectionTitle>Planned capabilities and their current footing</SectionTitle>
          <div className="mt-12 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
            {CAPABILITIES.map((cap) => (
              <LightCard key={cap.title}>
                <cap.icon className="mb-5 h-6 w-6 text-sky-500" aria-hidden="true" />
                <h3 className="text-lg font-bold text-neutral-950">{cap.title}</h3>
                <p className="mt-3 text-sm leading-relaxed text-neutral-600">{cap.body}</p>
              </LightCard>
            ))}
          </div>
        </div>
      </section>

      <section className="bg-neutral-50 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Boundaries</SectionLabel>
          <SectionTitle>What we will not claim</SectionTitle>
          <div className="mt-8 max-w-2xl text-base leading-relaxed text-neutral-600">
            <p>
              Harch Security holds no customer references, certifications,
              PASSI qualification, partnerships or operational history —
              because none exist yet. Capabilities on this page are objectives
              anchored to an engineering program, not a service catalog. When
              a capability becomes operational, this page will say so with the
              evidence to match.
            </p>
          </div>
        </div>
      </section>
    </>
  )
}
