import type { Metadata } from "next";
import Link from "next/link";
import { PageHero, SectionHead, FeatureRow, FeatureGrid, HonestyNote, FaqBlock, ClosingCta } from "@/components/page";
import { HeroPair } from "@/components/ui";
import { LedgerCard } from "@/components/mocks/hero-cards";
import { Reveal } from "@/components/reveal";
import { ScopeCard } from "@/components/scope-card";
import { RedTeamOps } from "@/components/mocks/redteam-ops";
import { PathSection } from "@/components/solutions/path-section";
import { PixelBand } from "@/components/fx/pixel-band";
import { breadcrumbJsonLd } from "@/lib/seo";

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

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Solutions", href: "/solutions" },
  { name: "For security teams", href: "/solutions/security-teams" },
]);

export default function SecurityTeamsPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <PageHero
        paired
        kicker="Solutions — for security teams"
        title="An always-on red team,"
        titleAccent="not a longer queue."
        sub="The open-finding count is a bad metric. Continuous offensive coverage where every finding survives the question: prove it."
        status={{
          tone: "neutral",
          label: "Pre-pilot — cohort 01",
          note: "every finding, proof and retest keeps its history",
        }}
        ctas={<HeroPair />}
        visual={<LedgerCard />}
      />

      {/* THE PATH — runs to retest */}
      <PathSection
        eyebrow="The path — runs, triage, case, retest"
        title="Every run leaves a case,"
        accent="every case closes on a retest."
        steps={[
          { label: "Runs", sub: "continuous" },
          { label: "Triage", sub: "with proof" },
          { label: "The case", sub: "history kept" },
          { label: "The retest", sub: "closes it" },
        ]}
        foot="Illustrative — the operating sequence. Every finding keeps its history."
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

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — metrics */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Metrics that matter"
            title="Time-to-proof. Reproduction rate. Reopen rate."
            accent="The numbers that don't lie."
          />
          <Reveal delay={140}>
            <RedTeamOps />
          </Reveal>
          <Reveal delay={200}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — Meridian is a fictional target · the triage surface is a design target for cohort 01, not a measured result
            </p>
          </Reveal>
          <Reveal delay={260}>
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

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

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
