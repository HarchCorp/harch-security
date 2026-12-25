import type { Metadata } from "next";
import { PageHero, SectionHead, FeatureRow, FeatureGrid, HonestyNote, FaqBlock, ClosingCta } from "@/components/page";
import { Btn, Chip } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { ScopeCard } from "@/components/scope-card";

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
    text: "Closed by a human's word, reopened by reality six weeks later. “Resolved” should be a property of the code, not of the ticket.",
  },
];

const ARRIVAL = [
  {
    n: "01",
    title: "file:line, with the change that wrote it",
    text: "PR #482, 11 days ago — the origin is part of the finding. Triage without archaeology: the right engineer, the exact line, first try.",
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

export default function EngineeringTeamsPage() {
  return (
    <>
      <PageHero
        kicker="Solutions — for engineering teams"
        title="Findings that arrive as code."
        titleAccent="Security that speaks your review process."
        sub="A ticket that says “possible vulnerability in auth” costs an afternoon of archaeology. Harch is being built so findings arrive the way engineers accept work: the line, the why, the diff, the test."
        status={{
          tone: "neutral",
          label: "Pre-pilot — cohort 01",
          note: "Designed by and for engineers — findings are objects, not prose.",
        }}
        ctas={
          <>
            <Btn href="/contact" dots>Request access</Btn>
            <Btn href="/how-it-works" variant="ghost">How it works</Btn>
          </>
        }
        aside={<ScopeCard label="What lands in your repo" />}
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

      {/* C — where it lands (planned) */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Where it lands — planned"
            title="In the review. In the editor. In the shell."
            sub="Delivery surfaces ship after the core loop — designed for the tools your team already lives in."
          />
          <div className="grid md:grid-cols-3 gap-5">
            {/* 01 — PR review comment */}
            <Reveal>
              <div className="panel p-5 h-full flex flex-col gap-4">
                <div className="flex items-center justify-between gap-3">
                  <p className="kicker">01 — In the review</p>
                  <Chip tone="neutral">planned</Chip>
                </div>
                <div className="border border-nline rounded-[3px] bg-night font-mono text-[0.6875rem] leading-[1.9] text-cream-2 px-3.5 py-3">
                  <p className="text-cream-3 border-b border-nline pb-1.5 mb-2">
                    PR #488 · src/api/orders.ts · line 41
                  </p>
                  <p>
                    <span className="text-acid-night">harch:</span> object-level authz missing —
                    any session reads any tenant&apos;s order.
                  </p>
                  <p className="text-cream-3">proof attached · suggested diff ↓</p>
                </div>
                <p className="text-small muted-2 leading-relaxed mt-auto">
                  The finding lands on the exact line it was written, before the merge — with the
                  reproduction one click away.
                </p>
              </div>
            </Reveal>

            {/* 02 — CLI */}
            <Reveal delay={90}>
              <div className="panel p-5 h-full flex flex-col gap-4">
                <div className="flex items-center justify-between gap-3">
                  <p className="kicker">02 — In the shell</p>
                  <Chip tone="neutral">planned</Chip>
                </div>
                <div className="border border-nline rounded-[3px] bg-night font-mono text-[0.6875rem] leading-[1.9] text-cream-2 px-3.5 py-3">
                  <p className="text-cream-3">$ harch findings list</p>
                  <p className="flex items-center justify-between gap-3">
                    <span className="truncate">F-001  IDOR /api/v1/orders/:id</span>
                    <span className="shrink-0 flex gap-3">
                      <span className="text-warn-n">open</span>
                      <span className="text-cream-3">proof attached</span>
                    </span>
                  </p>
                  <p className="flex items-center justify-between gap-3">
                    <span className="truncate">F-002  exports bucket policy</span>
                    <span className="shrink-0 flex gap-3">
                      <span className="text-ok-n">closed</span>
                      <span className="text-cream-3">retest passed</span>
                    </span>
                  </p>
                  <p className="text-cream-3">02 findings · 01 dropped in last run</p>
                </div>
                <p className="text-small muted-2 leading-relaxed mt-auto">
                  The same objects your CI sees — listable, scriptable, greppable from wherever you
                  already work.
                </p>
              </div>
            </Reveal>

            {/* 03 — editor inline hint */}
            <Reveal delay={180}>
              <div className="panel p-5 h-full flex flex-col gap-4">
                <div className="flex items-center justify-between gap-3">
                  <p className="kicker">03 — In the editor</p>
                  <Chip tone="neutral">planned</Chip>
                </div>
                <div className="border border-nline rounded-[3px] bg-night font-mono text-[0.6875rem] leading-[1.9] text-cream-2 px-3.5 py-3 whitespace-pre">
                  <p className="text-cream-3">{"41  const order = await db.order.findUnique({\"}"}</p>
                  <p>{"42    where: { id: req.params.id },"}</p>
                  <p className="text-warn-n">{"      ~~~~~ scope by orgId — finding F-001"}</p>
                  <p className="text-cream-3">{"43  })"}</p>
                </div>
                <p className="text-small muted-2 leading-relaxed mt-auto">
                  The hint appears where the flaw was written — while the change is still cheap to
                  fix.
                </p>
              </div>
            </Reveal>
          </div>
          <Reveal delay={240}>
            <p className="mt-8 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Planned delivery surfaces — illustrative only · Meridian is a fictional target
            </p>
          </Reveal>
        </div>
      </section>

      <HonestyNote text="Honest about sequencing: the core loop — findings, proofs, retests — ships first. Merge review and editor delivery are planned, not live." />

      <FaqBlock items={FAQ} />

      <ClosingCta
        title="Security your engineers won't hate."
        sub="If your team reviews code, they can review findings. Tell us what you build — cohort 01 starts where the loop gets exercised hardest."
      />
    </>
  );
}
