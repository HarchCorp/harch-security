import type { Metadata } from "next";
import { PageHero, SectionHead, FeatureRow, FeatureGrid, HonestyNote, FaqBlock, ClosingCta } from "@/components/page";
import { Btn, Chip } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { ScopeCard } from "@/components/scope-card";

export const metadata: Metadata = {
  title: "For startups",
  description:
    "Your first enterprise deal wants a pentest. Harch is being built so a small team can answer with continuous, proven evidence instead of a once-a-year PDF.",
  alternates: { canonical: "/solutions/startups" },
};

const SITUATION = [
  {
    n: "01",
    title: "The questionnaire",
    text: "It arrives with the deal attached: 180 questions, a deadline, and nobody on the team whose job it is. Every answer is a promise your code has to keep.",
  },
  {
    n: "02",
    title: "The annual audit trap",
    text: "You buy a pentest, you get a PDF — and the day it lands it starts aging like milk. The buyer wants to know what is true this week, not what was true last year.",
  },
  {
    n: "03",
    title: "What the buyer actually wants",
    text: "Not a badge on your wall. Reproduced findings and closed retests they can forward to their own security team — evidence, not assurances.",
  },
];

const GATE = [
  {
    n: "01",
    title: "Continuous, not quarterly",
    text: "Runs triggered by deploys and merges — the cadence your startup already lives at. The report your buyer reads reflects last Friday's build, not last year's.",
  },
  {
    n: "02",
    title: "Proof you can forward",
    text: "Every finding carries its reproduction. Send the buyer the finding and the closed retest, not a summary — their security team can verify it themselves.",
  },
  {
    n: "03",
    title: "No security team required",
    text: "The agent explains impact in plain words and points at the line. A backend engineer can act alone — triage, fix, retest, close.",
  },
];

const FAQ = [
  {
    q: "Do we still need a human pentest for the deal?",
    a: "Maybe — and we will not pretend otherwise. If the buyer's process requires an accredited third party, a human assessment stays in the picture. Harch is built to complement it: continuous coverage between engagements, and a cleaner estate for the auditors when they arrive. Skipping a mandated assessment would be a comfortable lie, and comfortable lies get found in due diligence.",
  },
  {
    q: "How long until it works?",
    a: "The pilot cohort opens in early 2027, and startups are deliberately first in line — one URL, one repo, no security staff required. When your slot arrives, the first runs start within days, and every finding that lands in your queue already carries its proof.",
  },
  {
    q: "What does it cost?",
    a: "There is no self-serve pricing yet, and we will not invent a number for the sake of a pricing page. Pilot terms are scoped directly with the founder: your feedback, our attention, no lock-in.",
  },
];

export default function StartupsPage() {
  return (
    <>
      <PageHero
        kicker="Solutions — for startups"
        title="Your first enterprise deal wants a pentest."
        titleAccent="Answer with evidence, not a panic audit."
        sub="The security questionnaire arrives with the deal attached. Harch is being built so a team of ten answers it with continuous, reproduced findings — not a rushed annual audit and a prayer."
        status={{
          tone: "neutral",
          label: "Pre-pilot — cohort 01",
          note: "Designed for small teams first: one URL, one repo, no security staff required.",
        }}
        ctas={
          <>
            <Btn href="/contact" dots>Request access</Btn>
            <Btn href="/how-it-works" variant="ghost">How it works</Btn>
          </>
        }
        aside={<ScopeCard label="What a pilot looks like" />}
      />

      {/* A — the situation */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The situation"
            title="The deal waits on evidence."
            accent="The vendor questionnaire never does."
          />
          <div className="hairline-t">
            {SITUATION.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
        </div>
      </section>

      {/* B — the gate */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The gate every release runs"
            title="Security that ships when you ship."
            sub="Harch is being built to run at your cadence — triggered by deploys and merges, not by a calendar. What your buyer reads is what your code does today."
          />
          <FeatureGrid items={GATE} />
        </div>
      </section>

      {/* C — what you hold at the end */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="What you hold at the end"
            title="A story your buyer can verify."
            accent="Attached to the deal thread, not framed on a wall."
          />
          <Reveal delay={140} className="max-w-3xl">
            <div className="panel rounded-[4px] overflow-hidden">
              {/* attachment header */}
              <div className="px-5 sm:px-7 py-5 border-b border-nline flex flex-wrap items-center justify-between gap-3">
                <div>
                  <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-cream-3">
                    Attachment — harch-report
                  </p>
                  <p className="font-display text-[1.0625rem] text-cream mt-1">
                    checkout.meridian.shop — week 12
                  </p>
                </div>
                <Chip tone="neutral">generated from run history</Chip>
              </div>

              {/* row 1 — fixed and verified */}
              <div className="px-5 sm:px-7 py-5 border-t border-nline flex flex-wrap items-center justify-between gap-x-8 gap-y-3">
                <div className="min-w-0">
                  <p className="font-mono text-[0.8125rem] text-cream truncate">
                    IDOR on /api/v1/orders/:id
                  </p>
                  <p className="font-mono text-[0.6875rem] text-cream-3 mt-1">
                    src/api/orders.ts:41 · PR #482
                  </p>
                </div>
                <div className="flex flex-wrap gap-2">
                  <Chip tone="proof">proof attached</Chip>
                  <Chip tone="ok">fixed — retest verified</Chip>
                </div>
              </div>

              {/* row 2 — open, being fixed */}
              <div className="px-5 sm:px-7 py-5 border-t border-nline flex flex-wrap items-center justify-between gap-x-8 gap-y-3">
                <div className="min-w-0">
                  <p className="font-mono text-[0.8125rem] text-cream truncate">
                    Exports bucket public by policy
                  </p>
                  <p className="font-mono text-[0.6875rem] text-cream-3 mt-1">
                    fix drafted · retest scheduled
                  </p>
                </div>
                <div className="flex flex-wrap gap-2">
                  <Chip tone="proof">proof attached</Chip>
                </div>
              </div>

              {/* row 3 — dropped */}
              <div className="px-5 sm:px-7 py-5 border-t border-nline flex flex-wrap items-center justify-between gap-x-8 gap-y-3">
                <p className="font-mono text-[0.8125rem] text-cream-3 line-through decoration-cream-3/50">
                  coupon applied twice at checkout
                </p>
                <Chip tone="dropped" dot={false}>dropped — didn&apos;t reproduce</Chip>
              </div>

              <div className="px-5 sm:px-7 py-4 border-t border-nline flex flex-wrap items-center justify-between gap-3">
                <p className="font-mono text-[0.6875rem] text-cream-2">
                  02 findings with proof · 01 closed by verified retest
                </p>
                <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
                  Illustrative — Meridian is a fictional target
                </p>
              </div>
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-8 font-mono text-[0.75rem] text-cream-2 max-w-2xl leading-relaxed">
              The report is generated from the run history — findings, proofs, retests — not
              written by hand. Every claim in it traces back to a request you can replay.
            </p>
          </Reveal>
        </div>
      </section>

      <HonestyNote text="Harch is pre-launch — pilot terms are scoped directly with the founder. No self-serve pricing yet." />

      <FaqBlock items={FAQ} />

      <ClosingCta
        title="Close the deal with evidence in hand."
        sub="Tell us about the application behind the questionnaire. If it is a fit for cohort 01, the first runs happen before the deal thread goes cold."
      />
    </>
  );
}
