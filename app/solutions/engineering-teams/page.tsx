import type { Metadata } from "next";
import { PageHero, SectionHead, FeatureRow, FeatureGrid, HonestyNote, FaqBlock, ClosingCta } from "@/components/page";
import { HeroPair } from "@/components/ui";
import { LineCommentCard } from "@/components/mocks/hero-cards";
import { Reveal } from "@/components/reveal";
import { ScopeCard } from "@/components/scope-card";
import { PathSection } from "@/components/solutions/path-section";
import { DeliverySurfaces } from "@/components/mocks/delivery-surfaces";
import { PixelBand } from "@/components/fx/pixel-band";
import { breadcrumbJsonLd } from "@/lib/seo";

export const metadata: Metadata = {
  title: "For engineering teams",
  description:
    "Findings that arrive as code: file:line origins, suggested diffs, retests that close — security that speaks your review process.",
  alternates: { canonical: "/solutions/engineering-teams" },
};

const SITUATION = [
  {
    n: "01",
    title: "The vague ticket",
    text: "“Something in auth” — three hours of grep later you still aren't sure. The archaeology tax gets paid again every time.",
  },
  {
    n: "02",
    title: "The scanner flood",
    text: "Four hundred alerts, no ordering, no proof any of them matter. Your engineers stop reading the queue — rationally.",
  },
  {
    n: "03",
    title: "The fix that reopened",
    text: "Closed by a human's word, reopened by reality twenty-five days later. “Resolved” should be a property of the code, not of the ticket.",
  },
];

const ARRIVAL = [
  {
    n: "01",
    title: "file:line, with the change that wrote it",
    text: "PR #482, 71 days ago — the origin is part of the finding. Triage without archaeology: the right engineer, the exact line, first try.",
  },
  {
    n: "02",
    title: "A scoped diff to review",
    text: "where: { id, orgId } — a suggestion reviewable in seconds, not a rewrite. The fix arrives the way your team already accepts work.",
  },
  {
    n: "03",
    title: "A retest that closes it",
    text: "The finding closes when the replayed proof fails — your word and ours both. No sync meetings to agree a door is shut.",
  },
];

const FAQ = [
  {
    q: "Do findings become PR comments?",
    a: "That is the plan, stated plainly: merge-review delivery — findings posted on the exact line of the pull request — ships after the core loop is proven with cohort 01. Until then the honest answer is that findings, proofs and retests live in the report and the run history, not in your review flow.",
  },
  {
    q: "Which languages come first?",
    a: "TypeScript and JavaScript web apps, then Python web frameworks. We start where the attack surface is most common and origin lines can be most precise — depth first, breadth later. A language lands when its findings are worth a senior engineer's attention, not before.",
  },
  {
    q: "Can we self-host it?",
    a: "Not initially — and we won't pretend a date. Pilot deployments run in Harch-controlled infrastructure with read-only, scoped access to your systems. Self-hosting is on the roadmap as the platform matures; when it exists, you will read it here.",
  },
];

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Solutions", href: "/solutions" },
  { name: "For engineering teams", href: "/solutions/engineering-teams" },
]);

export default function EngineeringTeamsPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <PageHero
        paired
        kicker="Solutions — for engineering teams"
        title="Findings that arrive as code."
        titleAccent="Security that speaks your review process."
        sub="A ticket that says “possible vulnerability in auth” costs an afternoon of archaeology. Findings should arrive the way engineers accept work: the line, the why, the diff, the test."
        status={{
          tone: "neutral",
          label: "Pre-pilot — cohort 01",
          note: "findings are objects, not prose",
        }}
        ctas={<HeroPair />}
        visual={<LineCommentCard />}
      />

      {/* THE PATH — commit to retest */}
      <PathSection
        eyebrow="The path — from the commit to the retest"
        title="A finding rides the same rail"
        accent="as every other change: the diff."
        steps={[
          { label: "The commit", sub: "your cadence" },
          { label: "The finding", sub: "the line" },
          { label: "The diff", sub: "in your repo" },
          { label: "The retest", sub: "holds" },
        ]}
        foot="Illustrative — the review sequence. Findings are objects, not prose."
      />

      {/* A — the situation */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The situation"
            title="The archaeology tax."
            accent="Paid by your best engineers, every sprint."
          />
          <div className="hairline-t">
            {SITUATION.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
        </div>
      </section>

      {/* B — how findings arrive */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How findings arrive"
            title="The line. The why. The diff. The test."
            sub="Every finding is an object with a reproduction, an origin, a suggested fix and a retest — complete enough to act on without a single sync call."
          />
          <FeatureGrid items={ARRIVAL} />
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — where it lands (planned) — the delivery surfaces, operable */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Where it lands — planned"
            title="In the review. In the shell. In the editor."
            sub="One finding object, three delivery surfaces — switch between them. The core loop ships first; these surfaces are how findings arrive once it is proven, designed for the tools your team already lives in."
          />
          <Reveal delay={140}>
            <DeliverySurfaces />
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Planned delivery surfaces — illustrative · Meridian is a fictional target
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      <HonestyNote text="Honest about sequencing: the core loop — findings, proofs, retests — ships first. Merge review and editor delivery are planned, not live." />

      <FaqBlock items={FAQ} />

      <ClosingCta
        title="Security your engineers won't hate."
        sub="If your team reviews code, they can review findings. Tell us what you build — cohort 01 starts where the loop gets exercised hardest."
      />
    </>
  );
}
