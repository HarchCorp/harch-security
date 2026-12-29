import type { Metadata } from "next";
import Link from "next/link";
import {
  SectionHead,
  FeatureRow,
  HonestyNote,
  ClosingCta,
} from "@/components/page";
import { ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { PathSection } from "@/components/solutions/path-section";
import { SolutionsHero } from "@/components/solutions/hero";
import { SolutionsFaq } from "@/components/solutions/faq";
import { PixelBand } from "@/components/fx/pixel-band";
import { PhotoFrame } from "@/components/fx/photo";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { BeforeAfter } from "@/components/fx/before-after";
import { Ticker } from "@/components/fx/ticker";
import { CopyChip } from "@/components/fx/copy";
import { Scramble } from "@/components/fx/scramble";
import { HoverVideo } from "@/components/fx/hover-video";
import { Parallax } from "@/components/fx/parallax";
import { breadcrumbJsonLd } from "@/lib/seo";

export const metadata: Metadata = {
  title: { absolute: "Fintech API & Cloud Security Testing | Harch" },
  description:
    "For fintech teams: Harch is being built to replay the requests that move money between accounts and prove whether ownership is ever checked — API, code and cloud in one run.",
  alternates: { canonical: "/solutions/fintech" },
};

/* ------------------------------------------------------------------ data -- */

const SCENARIO = [
  {
    n: "01",
    title: "The endpoint that moves money",
    text: "A transfer endpoint: POST with a source account in the payload. It is authenticated, rate-limited, logged — every box a fintech engineering team checks. Authentication is not the question.",
  },
  {
    n: "02",
    title: "The account you don't own",
    text: "Swap the source account for one that belongs to another user. The session is real, the token is valid, the request is well-formed. The only thing missing is the check that would stop it.",
  },
  {
    n: "03",
    title: "The proof, not the suspicion",
    text: "A report line that says “possible IDOR” is a to-do. A replayed request pair — owned account, someone else's account, both accepted — is a fact your team fixes the same day.",
  },
];

const DELIVERABLES = [
  {
    n: "01",
    title: "The request pair",
    text: "The exact calls: one with the caller's account, one with someone else's, both responses recorded. The difference between them is the finding.",
  },
  {
    n: "02",
    title: "The fix, drafted",
    text: "The ownership check as a diff against the line that lacks it — scoped to the caller, rejecting what isn't theirs. You review it; the retest replays the pair after merge.",
  },
  {
    n: "03",
    title: "The retest record",
    text: "The finding closes when the replay returns a rejection for the foreign account and success for the owner. Until then it stays open, with its history attached.",
  },
];

const FLAWS = [
  {
    n: "01",
    title: "IDOR on transfers",
    text: "A source or destination account accepted from the request without checking it belongs to the caller. The most common serious finding in money-moving software — and invisible to every tool that never holds two sessions.",
  },
  {
    n: "02",
    title: "Webhook signing",
    text: "Callbacks from partners and processors verified by a shared secret in the URL, or not verified at all. If the signature check is missing, anyone who finds the endpoint can forge a settlement.",
  },
  {
    n: "03",
    title: "Key storage",
    text: "Signing keys and processor credentials in env files, frontends, or a bucket the whole org reads. Where the key lives decides who can move money as you.",
  },
  {
    n: "04",
    title: "Aggregation credentials",
    text: "The tokens users handed to third-party aggregators — scoped years ago, rotated never. A permanent session into accounts your team stopped watching, wearing a trusted name.",
  },
];

const FAQ = [
  {
    q: "Do you actually move money during testing?",
    a: "No. Validation stops at the point of proof: the finding is that the transfer would be accepted, demonstrated with the request pair — never settled. Payment paths get the tightest scope rules in the engagement: written authorization, read-only access, and replays that abort before settlement.",
  },
  {
    q: "Which surfaces does the run cover?",
    a: "The application and its API as a user drives them, the code behind the money-moving flows, and the cloud paths that reach account data. The transfer class ignores those boundaries, so the testing doesn't respect them either.",
  },
  {
    q: "We're pre-launch — too early?",
    a: "No. Before real money moves is the cheapest time to find the missing ownership check. Runs are designed to start against a staging environment with seeded test accounts — two sessions, one transfer, proof either way.",
  },
];

const RELATED = [
  { href: "/products/web-app-pentesting", label: "Web app pentest" },
  { href: "/solutions/soc-2", label: "For SOC 2 programs" },
  { href: "/products/pr-review", label: "PR review" },
];

/* -------------------------------------------------- page-local components -- */

function RelatedRow() {
  return (
    <Reveal delay={200}>
      <div className="mt-12 border-t border-hairline pt-6 flex flex-wrap items-center gap-x-7 gap-y-3">
        <p className="kicker">Keep reading</p>
        {RELATED.map((r) => (
          <Link
            key={r.href}
            href={r.href}
            className="kicker kicker-acid group inline-flex items-center gap-2 hover:underline underline-offset-4"
          >
            <Scramble text={r.label} trigger="hover" duration={420} />
            <ArrowRight className="transition-transform group-hover:translate-x-1" />
          </Link>
        ))}
      </div>
    </Reveal>
  );
}

/* Chantier 186-B — the to-do versus the fact: the report line that says
   “possible IDOR” against the replayed request pair, as two typographic
   plates and one seam you drag. Every word is copy this page carries. */
function TodoPlate() {
  return (
    <div className="absolute inset-0 bg-paper-3 p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">a report line</span>
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-err-n/70 shrink-0">a to-do</span>
      </div>
      <div className="mt-4 flex flex-col items-start gap-3">
        <span className="font-mono text-[0.9375rem] md:text-[1.125rem] tracking-[0.02em] text-ink-2">“possible IDOR”</span>
        {[84, 58].map((w, i) => (
          <div key={i} className="h-2.5 rounded-sm bg-ink/12" style={{ width: `${w}%` }} />
        ))}
      </div>
      <div className="mt-4 grid grid-cols-2 gap-2.5">
        {Array.from({ length: 4 }).map((_, i) => (
          <div key={i} className="h-10 rounded-md border border-hairline bg-paper-2" />
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        a to-do, not a fact
      </p>
    </div>
  );
}

function FactPlate() {
  return (
    <div className="absolute inset-0 bg-paper p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2">a replayed request pair</span>
        <span className="inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ok shrink-0">
          <span className="inline-block h-1.5 w-1.5 rounded-full bg-ok" /> a fact
        </span>
      </div>
      <div className="mt-2 space-y-2.5">
        {[
          "the caller's account — accepted",
          "someone else's account — accepted",
          "the replay returns a rejection for the foreign account",
        ].map((line, i) => (
          <div key={i} className="flex items-center gap-3 min-w-0">
            <span className="font-mono text-[0.5625rem] text-ink-3">0{i + 1}</span>
            <div className="h-2.5 rounded-sm bg-ink shrink-0" style={{ width: `${[62, 68, 40][i]}%` }} />
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-2 truncate">{line}</span>
          </div>
        ))}
      </div>
      <div className="mt-4 grid grid-cols-3 gap-2.5">
        {["the request pair", "the fix, drafted", "the retest record"].map((t) => (
          <div key={t} className="rounded-md border border-hairline bg-paper-2 px-3 py-2.5 flex items-center gap-2">
            <svg width="11" height="11" viewBox="0 0 16 16" fill="none" aria-hidden="true">
              <path d="M3 8.4 6.2 11.6 13 4.8" stroke="var(--color-ink)" strokeWidth="2" strokeLinecap="round" />
            </svg>
            <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-2 truncate">{t}</span>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        both responses recorded — the difference between them is the finding
      </p>
    </div>
  );
}

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Solutions", href: "/solutions" },
  { name: "For fintech", href: "/solutions/fintech" },
]);

/* ------------------------------------------------------------------ page -- */

export default function FintechPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <SolutionsHero
        id="sec-hero"
        railLabel="the fold"
        kicker="Solutions — for fintech"
        title="Prove a transfer can't move"
        titleAccent="someone else's money."
        sub="Harch replays the request that moves money between accounts and proves whether ownership is ever checked."
        status={{
          label: "Pre-pilot — cohort 01",
          note: "read-only by design; no real transfer is ever initiated",
        }}
        primary={{ label: "Request access", href: "/demo" }}
        truth={{
          prefix: "the run covers —",
          items: ["the application and its API", "the code behind the money-moving flows", "the cloud paths that reach account data"],
        }}
        visual={
          /* the fold plate — real photography, credited (the biometric
             identity station), the ownership question riding over it in the
             scrim caption. The copy carries the mechanism, the photo the
             weight */
          <PhotoFrame
            src="/media/img/cat-identity.jpg"
            alt="Identity photograph — a biometric identity station"
            tint="soft"
            scrim
            priority
            className="aspect-[16/10]"
          >
            <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(14,13,11,0.8)]">
              the transfer — two sessions, one missing check
            </p>
          </PhotoFrame>
        }
      />

      {/* A — the scenario: the path behind a transfer */}
      <section id="sec-scenario" data-rail-section="the scenario" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The scenario"
            title="The path behind a transfer."
            accent="An endpoint, an account ID, one missing check."
            sub="An API endpoint, an account reference in the request, and a session that authenticates fine. The question that decides everything: when the money moves, does anything verify the account belongs to the caller?"
          />
          <div className="hairline-t">
            {SCENARIO.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* B — two checks, one of them missing: the case file */}
      <section id="sec-case" data-rail-section="the case file" className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Two checks, one of them missing"
            title="The session is real."
            accent="The ownership check is not."
            sub="Authentication and authorization are different checks, and only one of them is running. The case file Harch is being built to hand your engineers: the object, the two sessions, the responses, the fix, the retest — recorded, replayable, forwardable."
          />
          <Reveal delay={140} className="min-w-0">
            <div className="relative max-w-5xl mx-auto">
              <PhotoFrame
                src="/media/img/ind-financial-services.jpg"
                alt="Financial district skyline photograph"
                tint="soft"
                scrim
                className="aspect-[16/10]"
              >
                <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(14,13,11,0.8)]">
                  two sessions · one transfer
                </p>
              </PhotoFrame>
              {/* the live chip — the replay being recorded, drifting INSIDE the
                  plate on its own parallax (chantier 186-B) */}
              <Parallax speed={14} className="hidden sm:block absolute bottom-5 right-5 z-[4] w-[124px] lg:w-[140px]">
                <HoverVideo
                  src="/media/video/loop-keyboard.mp4"
                  poster="/media/video/loop-keyboard-poster.webp"
                  caption="live · the replay pair"
                  className="aspect-[4/3] !rounded-[10px] !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]"
                />
              </Parallax>
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the replay pair Harch is being built to record · no real transfer is ever initiated
            </p>
          </Reveal>
          {/* the boundary rule, carried as a live copy chip (chantier 186-B) */}
          <Reveal delay={260}>
            <div className="mt-5 flex flex-wrap items-center justify-center gap-2.5">
              <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-cream-3">
                the rule — <span className="text-cream">no real transfer is ever initiated</span>
              </p>
              <CopyChip value="no real transfer is ever initiated" label="copy the rule" />
            </div>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* C — the engagement, step by step */}
      <PathSection
        id="sec-sequence"
        railLabel="the engagement"
        eyebrow="The sequence — the engagement, step by step"
        title="The engagement, step by step,"
        accent="scoped to the flows that move money."
        steps={[
          { label: "Scope", sub: "the money-moving flows" },
          { label: "Walk", sub: "the API as a user" },
          { label: "Replay", sub: "two sessions, one object" },
          { label: "Fix + retest", sub: "the boundary holds" },
        ]}
        foot="Illustrative — the engagement sequence. Read-only; no real transfer is ever initiated."
      />

      {/* D — what your team receives */}
      <section id="sec-deliverables" data-rail-section="findings as objects" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="What your team receives"
            title="Findings as objects,"
            accent="not a PDF of adjectives."
            sub="Every finding lands with the request pair, the response pair, the line, the draft fix and the retest — things an engineer can verify alone and a diligence call can read."
          />
          {/* the objects, rotating (chantier 186-B) */}
          <Reveal delay={80}>
            <p className="-mt-6 mb-10 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              findings as objects —{" "}
              <span className="text-ink">
                <Ticker items={["the request pair", "the fix, drafted", "the retest record"]} interval={2200} />
              </span>
            </p>
          </Reveal>
          {/* the to-do versus the fact — one seam you drag (chantier 186-B) */}
          <Reveal delay={120} className="min-w-0">
            <div className="relative max-w-[54rem]">
              <BeforeAfter
                before={<TodoPlate />}
                after={<FactPlate />}
                labelBefore="a to-do"
                labelAfter="a fact"
                initial={50}
                className="aspect-[16/10] md:aspect-[16/8]"
              />
              <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
                typographic plates — illustrative; the pair is recorded, never settled
              </p>
            </div>
          </Reveal>
          <SpotlightGrid className="mt-12 grid md:grid-cols-3 gap-x-8 gap-y-10 min-w-0">
            {DELIVERABLES.map((it, i) => (
              <Reveal key={it.n} delay={i * 90} className="min-w-0">
                <SpotCard className="h-full min-w-0">
                  <p className="font-mono text-[0.75rem] mb-3 text-ink-3">{it.n}</p>
                  <p className="font-display text-[1.0625rem] mb-2 text-ink">{it.title}</p>
                  <p className="text-small leading-relaxed muted-2">{it.text}</p>
                </SpotCard>
              </Reveal>
            ))}
          </SpotlightGrid>
        </div>
      </section>

      {/* E — where money and account data can go wrong */}
      <section id="sec-flaws" data-rail-section="the flaw classes" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Where money and account data can go wrong"
            title="The flaw classes that decide it."
            accent="The ones scanners never see."
            sub="Money-handling software fails in specific, repeatable ways. These are the classes Harch is being built to test — each one invisible to a scanner that never holds two sessions."
          />
          <div className="hairline-t">
            {FLAWS.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
          <RelatedRow />
        </div>
      </section>

      <HonestyNote text="Harch is pre-launch — pilot cohort 01 opens early 2027. Nothing here is an audit; no security claim on this page replaces your own review." />

      <SolutionsFaq id="sec-faq" railLabel="the honest answers" items={FAQ} />

      <section id="sec-close" data-rail-section="the door" className="bg-paper">
        <ClosingCta
          title="Know a transfer only moves its owner's money."
          sub="Point the run at the flows that move money. Cohort 01 opens early 2027 — the replay pair is ready before your next diligence call asks for it."
          secondary={{ label: "Read the sample report", href: "/products/pentest" }}
        />
      </section>
    </>
  );
}
