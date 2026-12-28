import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureRow,
  FeatureGrid,
  HonestyNote,
  FaqBlock,
  ClosingCta,
} from "@/components/page";
import { HeroPair, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { PathSection } from "@/components/solutions/path-section";
import { PixelBand } from "@/components/fx/pixel-band";
import { PhotoFrame } from "@/components/fx/photo";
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

/* The hero card — the replay pair that decides everything: one endpoint,
   two sessions, and the ownership check that never ran. */
function TransferCard() {
  return (
    <div className="rounded-[6px] border border-hairline-2 bg-white overflow-hidden text-ink shadow-[var(--sh-card)]">
      <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-hairline">
        <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink">The request that moves money</p>
        <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">one endpoint, two sessions</p>
      </div>
      <div className="px-4 py-4 font-mono text-[0.6875rem] leading-[1.9]">
        <p className="text-ink-2">POST /api/v1/transfers</p>
        <div className="mt-2.5 border border-hairline rounded-[3px] overflow-hidden">
          <p className="px-3 py-2 bg-paper-2/70 text-ink-2">from: acct_8841 — owned by this session</p>
          <p className="px-3 py-2 border-t border-hairline text-ok">← 200 OK · transfer queued</p>
        </div>
        <div className="mt-2.5 border border-hairline rounded-[3px] overflow-hidden">
          <p className="px-3 py-2 bg-paper-2/70 text-ink-2">from: acct_2207 — owned by someone else</p>
          <p className="px-3 py-2 border-t border-hairline text-err">← 200 OK · ownership never consulted</p>
        </div>
        <p className="mt-3 text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">
          authentication passed twice — authorization ran zero times
        </p>
      </div>
      <p className="px-4 py-2.5 border-t border-hairline bg-paper-2/60 font-mono text-[0.5625rem] tracking-[0.06em] text-ink-3">
        Illustrative — the replay pair Harch is being built to record. No real transfer is ever initiated.
      </p>
    </div>
  );
}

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
            {r.label}
            <ArrowRight className="transition-transform group-hover:translate-x-1" />
          </Link>
        ))}
      </div>
    </Reveal>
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
      <PageHero
        paired
        kicker="Solutions — for fintech"
        title="Prove a transfer can't move"
        titleAccent="someone else's money."
        sub="Harch replays the request that moves money between accounts and proves whether ownership is ever checked."
        status={{
          tone: "neutral",
          label: "Pre-pilot — cohort 01",
          note: "read-only by design; no real transfer is ever initiated",
        }}
        ctas={<HeroPair primary="Request access" primaryHref="/demo" />}
        visual={<TransferCard />}
      />

      {/* A — the scenario: the path behind a transfer */}
      <section className="bg-paper hairline-b">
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
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Two checks, one of them missing"
            title="The session is real."
            accent="The ownership check is not."
            sub="Authentication and authorization are different checks, and only one of them is running. The case file Harch is being built to hand your engineers: the object, the two sessions, the responses, the fix, the retest — recorded, replayable, forwardable."
          />
          <Reveal delay={140} className="min-w-0">
            <PhotoFrame
              src="/media/img/ind-financial-services.jpg"
              alt="Financial district skyline photograph"
              tint="soft"
              scrim
              className="aspect-[16/10] max-w-5xl mx-auto"
            >
              <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(11,16,36,0.8)]">
                two sessions · one transfer
              </p>
            </PhotoFrame>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the replay pair Harch is being built to record · no real transfer is ever initiated
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* C — the engagement, step by step */}
      <PathSection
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
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="What your team receives"
            title="Findings as objects,"
            accent="not a PDF of adjectives."
            sub="Every finding lands with the request pair, the response pair, the line, the draft fix and the retest — things an engineer can verify alone and a diligence call can read."
          />
          <FeatureGrid items={DELIVERABLES} />
        </div>
      </section>

      {/* E — where money and account data can go wrong */}
      <section className="bg-paper hairline-b">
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

      <FaqBlock items={FAQ} />

      <ClosingCta
        title="Know a transfer only moves its owner's money."
        sub="Point the run at the flows that move money. Cohort 01 opens early 2027 — the replay pair is ready before your next diligence call asks for it."
        secondary={{ label: "Read the sample report", href: "/products/pentest" }}
      />
    </>
  );
}
