import type { Metadata } from "next";
import { PageHero, SectionHead, FeatureRow, FeatureGrid, HonestyNote, FaqBlock, ClosingCta } from "@/components/page";
import { HeroPair } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { PhotoFrame } from "@/components/fx/photo";
import { PathSection } from "@/components/solutions/path-section";
import { PixelBand } from "@/components/fx/pixel-band";
import { breadcrumbJsonLd } from "@/lib/seo";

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

/* C — the buyer's security questionnaire, quoted in their words: every
   question a startup actually fields mid-deal, paired with the artifact
   Harch is being built to answer it with. No invented client, no fake
   review — the questions are the pain, the artifacts are the design. */
const QUESTIONS = [
  {
    q: "“Do you pentest?”",
    a: "The answer a team of ten wants to give: continuously — runs triggered by deploys, the report reflecting the current build.",
  },
  {
    q: "“How often?”",
    a: "Monday deploy, Wednesday run, Friday retest — the cadence the questionnaire is really asking about, and the one your repo already lives at.",
  },
  {
    q: "“Show me the last report.”",
    a: "The last run, forwardable: findings with their reproductions and the retests that closed them — not a summary, not a badge.",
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

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Solutions", href: "/solutions" },
  { name: "For startups", href: "/solutions/startups" },
]);

export default function StartupsPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <PageHero
        paired
        kicker="Solutions — for startups"
        title="Your first enterprise deal wants a pentest."
        titleAccent="Answer with evidence, not a panic audit."
        sub="The security questionnaire arrives with the deal attached. A team of ten answers it with continuous, reproduced findings — not a rushed annual audit and a prayer."
        status={{
          tone: "neutral",
          label: "Pre-pilot — cohort 01",
          note: "one URL, one repo, no security staff required",
        }}
        ctas={<HeroPair />}
        visual={
          /* the fold plate — the cadence as real photography: a team at
             work, the week's rhythm riding as pill-tags under the plate */
          <>
            <PhotoFrame
              src="/media/img/ind-small-medium-business.jpg"
              alt="Small team working on-site photograph"
              tint="soft"
              scrim
              priority
              className="aspect-[16/10]"
            >
              <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(11,16,36,0.8)]">
                the cadence — deploys trigger the runs
              </p>
            </PhotoFrame>
            <div className="mt-3 flex flex-wrap gap-2">
              {["monday · deploy", "wednesday · run", "friday · retest"].map((d) => (
                <span key={d} className="pill-tag !text-[0.625rem]">{d}</span>
              ))}
            </div>
          </>
        }
      />

      {/* THE PATH — from the deal thread to the closed retest */}
      <PathSection
        eyebrow="The path — from the deal thread to the closed retest"
        title="One sequence,"
        accent="from the thread to the retest."
        steps={[
          { label: "The deal", sub: "the thread" },
          { label: "The run", sub: "on the pilot scope" },
          { label: "The finding", sub: "proof attached" },
          { label: "The retest", sub: "the fix holds" },
        ]}
        foot="Illustrative — the pilot sequence. Cohort 01 opens early 2027."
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

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — what you hold at the end — the review, answered by artifacts */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="What you hold at the end"
            title="A questionnaire answered by objects."
            accent="Attached to the deal thread, not framed on a wall."
            sub="The buyer's security questionnaire, quoted in their words. Every answer Harch is being built to give is an artifact from the engagement — a run, a proof, a retest — not an adjective you have to take on faith."
          />
          <div className="grid lg:grid-cols-2 gap-5 items-start min-w-0">
            {/* the questions — three atlas-cards, the buyer's own words */}
            <div className="grid gap-4 min-w-0">
              {QUESTIONS.map((q, i) => (
                <Reveal key={q.q} delay={140 + i * 90} className="min-w-0">
                  <div className="atlas-card p-5 md:p-6 min-w-0">
                    <span className="compliance-chip">the buyer's questionnaire</span>
                    <p className="mt-4 font-display text-[1.125rem] text-ink leading-snug">{q.q}</p>
                    <p className="mt-2 text-small text-ink-2 leading-relaxed">{q.a}</p>
                  </div>
                </Reveal>
              ))}
            </div>
            {/* the answer's shape — the engagement, photographed */}
            <Reveal delay={260} className="min-w-0">
              <PhotoFrame
                src="/media/img/company-about.jpg"
                alt="Modern office workspace photograph"
                tint="soft"
                scrim
                className="aspect-[4/3] lg:aspect-[16/10]"
              >
                <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(11,16,36,0.8)]">
                  the deal thread, answered with artifacts
                </p>
              </PhotoFrame>
            </Reveal>
          </div>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the questions are the buyer's; the artifacts are what cohort 01 is being built to produce
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      <HonestyNote text="Harch is pre-launch — pilot terms are scoped directly with the founder. No self-serve pricing yet." />

      <FaqBlock items={FAQ} />

      <ClosingCta
        title="Close the deal with evidence in hand."
        sub="Tell us about the application behind the questionnaire. If it is a fit for cohort 01, the first runs happen before the deal thread goes cold."
      />
    </>
  );
}
