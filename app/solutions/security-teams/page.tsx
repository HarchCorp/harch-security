import type { Metadata } from "next";
import Link from "next/link";
import { PageHero, SectionHead, FeatureRow, FeatureGrid, HonestyNote, FaqBlock, ClosingCta } from "@/components/page";
import { Btn, Chip } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { ScopeCard } from "@/components/scope-card";

export const metadata: Metadata = {
  title: "For security teams",
  description:
    "Continuous offensive coverage with evidence that survives review — built to complement your human pentests, not replace them.",
  alternates: { canonical: "/solutions/security-teams" },
};

const SITUATION = [
  {
    n: "01",
    title: "The queue lies",
    text: "Raw open-finding counts punish teams that test more and reward teams that look less. Reproduction rate, time-to-proof and reopen rate tell the truth — Harch is being built around those.",
  },
  {
    n: "02",
    title: "The annual test forgets",
    text: "Twelve months of deploys between reports is a blind spot, not a control. The estate you tested in January is not the estate an attacker meets in June.",
  },
  {
    n: "03",
    title: "The board asks one question",
    text: "Could someone actually get in? Paths and proofs answer it. Dashboards count things; they don't answer it.",
  },
];

const FIT = [
  {
    n: "01",
    title: "With your human pentests",
    text: "Continuous coverage between engagements — and your accredited testers get a cleaner estate and focused depth instead of rediscovering the same doors every year.",
  },
  {
    n: "02",
    title: "With your ASVM pipeline",
    text: "Findings arrive deduplicated, chained into paths and proven — the noise floor drops before triage, not after. What doesn't reproduce never enters the queue.",
  },
  {
    n: "03",
    title: "With your auditors",
    text: "Every finding keeps a verifiable history: raised, proven, fixed, retested, closed. When the review asks for evidence, the history is the answer.",
  },
];

const METRICS = [
  {
    label: "time-to-proof · median",
    value: "6h 40m",
    note: "run start → replayable proof attached",
  },
  {
    label: "reproduction rate",
    value: "100% by construction",
    note: "what doesn't reproduce is dropped, never reported",
  },
  {
    label: "reopen rate · 90 days",
    value: "0 of 24",
    note: "closed when the replayed proof fails — and stays closed",
  },
];

const FAQ = [
  {
    q: "Will this replace our pentest vendor?",
    a: "No — and anyone who tells you otherwise is selling comfort. Accredited humans stay for compliance-mandated assessments. Harch is being built to cover the 364 days between them: continuous offensive runs, findings proven before they reach your queue, and a cleaner estate your testers can go deep on.",
  },
  {
    q: "How does it feed our ASVM pipeline?",
    a: "Findings are being designed as objects with stable identities — raised, proven, fixed, retested — so deduplication and chaining happen before triage. In the pilot, findings and their histories export for your pipeline to ingest; native connectors are planned once the core loop is proven with cohort 01.",
  },
  {
    q: "How should we evaluate this against our current program?",
    a: "The way we would want to be evaluated: run it against a target you control, count only findings you can reproduce, and measure time-to-proof and reopen rate on what it reports. We published a vendor-evaluation guide with seven questions — we wrote it to be used against us, and we will answer all seven.",
  },
];

export default function SecurityTeamsPage() {
  return (
    <>
      <PageHero
        kicker="Solutions — for security teams"
        title="An always-on red team,"
        titleAccent="not a longer queue."
        sub="You already know the open-finding count is a bad metric. Harch is being built to give security teams continuous offensive coverage where every finding survives the question: prove it."
        status={{
          tone: "neutral",
          label: "Pre-pilot — cohort 01",
          note: "Built to be auditable: every finding, proof and retest keeps its history.",
        }}
        ctas={
          <>
            <Btn href="/contact" dots>Request access</Btn>
            <Btn href="/how-it-works" variant="ghost">How it works</Btn>
          </>
        }
        aside={<ScopeCard label="The engagement, in four lines" />}
      />

      {/* A — the situation */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The situation"
            title="Coverage you can defend in the review."
            accent="Not dashboards — answers."
          />
          <div className="hairline-t">
            {SITUATION.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
        </div>
      </section>

      {/* B — how it fits */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How Harch fits your program"
            title="Complement, not replacement."
            sub="Harch slots into the program you already run — around your human pentests, into your pipeline, under your auditors' eyes."
          />
          <FeatureGrid items={FIT} />
        </div>
      </section>

      {/* C — metrics */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Metrics that matter"
            title="Time-to-proof. Reproduction rate. Reopen rate."
            accent="The numbers that don't lie."
          />
          <Reveal delay={140} className="max-w-4xl">
            <div className="panel rounded-[4px] overflow-hidden">
              {/* header */}
              <div className="px-5 sm:px-7 py-4 border-b border-nline flex flex-wrap items-center justify-between gap-3">
                <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-cream-3">
                  Program dashboard — metric design
                </p>
                <Chip tone="neutral">dashboard mock — illustrative only</Chip>
              </div>
              {/* rows */}
              <div className="grid md:grid-cols-3">
                {METRICS.map((m, i) => (
                  <div
                    key={m.label}
                    className={`px-5 sm:px-7 py-7 ${i > 0 ? "border-t md:border-t-0 border-nline md:border-l" : ""}`}
                  >
                    <p className="font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-cream-3">
                      {m.label}
                    </p>
                    <p className="font-display text-[1.375rem] sm:text-[1.5rem] text-cream mt-3">
                      {m.value}
                    </p>
                    <p className="font-mono text-[0.6875rem] text-cream-2 mt-2.5 leading-relaxed">
                      {m.note}
                    </p>
                  </div>
                ))}
              </div>
              <div className="px-5 sm:px-7 py-4 border-t border-nline">
                <p className="font-mono text-[0.6875rem] text-cream-3 leading-relaxed">
                  Dashboard mock — illustrative only. These are the metrics the dashboard is being
                  designed around, not measured results. Harch has no production numbers yet — and
                  will not invent any.
                </p>
              </div>
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-8 font-mono text-[0.75rem] text-cream-2 max-w-2xl leading-relaxed">
              We published the questions we would ask any AI pentesting vendor — including
              ourselves.{" "}
              <Link
                href="/guides/choosing-an-ai-pentest-vendor"
                className="text-acid-night underline underline-offset-4 decoration-nline-2 hover:decoration-acid-night"
              >
                Read the evaluation guide →
              </Link>
            </p>
          </Reveal>
        </div>
      </section>

      <HonestyNote text="No certifications to lean on yet — we say so, and we built the evaluation guide to be used against us." />

      <FaqBlock items={FAQ} />

      <ClosingCta
        title="Put the standard to the test."
        accent="Ask it of us first."
        sub="Bring the hardest question your board has asked about coverage. If Harch is a fit for your program, cohort 01 is where it gets proven."
      />
    </>
  );
}
