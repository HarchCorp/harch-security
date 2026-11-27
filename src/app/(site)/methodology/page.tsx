import type { Metadata } from "next"
import { SectionLabel, SectionTitle, LightCard, DarkCard } from "@/components/site/brand"

export const metadata: Metadata = {
  title: "Methodology",
  description:
    "How Harch Security operates: authorized scope, coordinated execution, evidence-backed findings, independent validation, human-approved reporting and full audit.",
}

const STEPS = [
  {
    n: "01",
    title: "Authorize",
    body: "An engagement only exists with a recorded authorization: explicit scope, constraints and data classification. Missions inherit that authorization — nothing runs outside a written scope.",
  },
  {
    n: "02",
    title: "Plan",
    body: "The mission coordinator role drafts a task plan from the objective and the authorized scope. Plans are reviewable records, not hidden prompts.",
  },
  {
    n: "03",
    title: "Execute",
    body: "Tasks are assigned to logical roles and run through the Model Gateway — policy, budgets and rate limits enforced externally to any agent.",
  },
  {
    n: "04",
    title: "Propose",
    body: "Analysis produces finding drafts with attached evidence records and content hashes. A draft is a candidate observation, never a determination.",
  },
  {
    n: "05",
    title: "Validate",
    body: "A human validator — structurally barred from validating their own proposals — approves or rejects each finding with a recorded decision.",
  },
  {
    n: "06",
    title: "Report",
    body: "A draft report is assembled from validated findings only. Finalization is blocked while any finding remains unvalidated.",
  },
  {
    n: "07",
    title: "Measure",
    body: "Token usage, cost units and validation effort are recorded per mission — building real operational economics instead of assumptions.",
  },
  {
    n: "08",
    title: "Audit",
    body: "Every state change leaves an audit entry: actor, action, entity and metadata. The platform can answer what happened, when, and on whose instruction.",
  },
]

export default function MethodologyPage() {
  return (
    <>
      <section className="bg-neutral-950 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <p className="mb-4 text-xs font-semibold uppercase tracking-[0.2em] text-sky-500">Methodology</p>
          <h1 className="max-w-3xl text-4xl font-bold tracking-tight text-white sm:text-6xl lg:text-7xl">
            Machine speed, human judgment, written evidence.
          </h1>
          <p className="mt-6 max-w-2xl text-base leading-relaxed text-neutral-400 md:text-lg">
            The operating methodology is encoded in the platform itself: state
            machines, permission checks and audit entries — not in guidelines
            hoping to be followed.
          </p>
        </div>
      </section>

      <section className="bg-white py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>The pipeline</SectionLabel>
          <SectionTitle>Eight stages, every one recorded</SectionTitle>
          <div className="mt-12 grid gap-6 md:grid-cols-2 lg:grid-cols-4">
            {STEPS.map((step) => (
              <LightCard key={step.n}>
                <p className="font-mono text-xs text-sky-500">{step.n}</p>
                <h3 className="mt-2 text-lg font-bold text-neutral-950">{step.title}</h3>
                <p className="mt-3 text-sm leading-relaxed text-neutral-600">{step.body}</p>
              </LightCard>
            ))}
          </div>
        </div>
      </section>

      <section className="bg-neutral-950 py-20 md:py-32">
        <div className="mx-auto max-w-6xl px-6">
          <SectionLabel>Assurance principles</SectionLabel>
          <SectionTitle dark>Why the output can be trusted</SectionTitle>
          <div className="mt-12 grid gap-6 md:grid-cols-2">
            <DarkCard>
              <h3 className="text-lg font-bold text-white">Separation of duties</h3>
              <p className="mt-3 text-sm leading-relaxed text-neutral-400">
                The one who proposes a finding cannot be the one who validates
                it. The constraint is enforced in code, by comparing the task
                executor to the validating user — not by instructions.
              </p>
            </DarkCard>
            <DarkCard>
              <h3 className="text-lg font-bold text-white">Evidence integrity</h3>
              <p className="mt-3 text-sm leading-relaxed text-neutral-400">
                Every finding carries evidence records with content hashes, so
                reports can reference verifiable artifacts rather than
                assertions.
              </p>
            </DarkCard>
            <DarkCard>
              <h3 className="text-lg font-bold text-white">No unsupervised impact</h3>
              <p className="mt-3 text-sm leading-relaxed text-neutral-400">
                Model outputs are drafts. No production changes, no autonomous
                decisions, no active testing against third-party systems —
                authorized, controlled environments only.
              </p>
            </DarkCard>
            <DarkCard>
              <h3 className="text-lg font-bold text-white">Cost visibility</h3>
              <p className="mt-3 text-sm leading-relaxed text-neutral-400">
                Usage accounting per mission builds the real economics of every
                engagement — measured, not guessed. Synthetic fixtures carry
                zero real cost in this phase, and the records say so.
              </p>
            </DarkCard>
          </div>
        </div>
      </section>
    </>
  )
}
