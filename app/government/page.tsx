import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureRow,
  FeatureGrid,
  HonestyNote,
  ClosingCta,
} from "@/components/page";
import { Reveal } from "@/components/reveal";
import { PhotoFrame } from "@/components/fx/photo";
import { VerifyScene } from "@/components/fx/atlas-scenes";
import { PixelBand } from "@/components/fx/pixel-band";
import { breadcrumbJsonLd, faqJsonLd } from "@/lib/seo";
/* chantier 186 — the living layer: the hero pair leans toward the cursor,
   the seal scene draws itself in over the interactive lattice, the
   deliverables rotate as a truth line, the one-line fix becomes a seam
   you can drag, and the FAQ carries the measured Accordion. The hero
   CTA pair keeps HeroPair's exact classes and copy — only the Magnetic
   wrappers are new. */
import { Magnetic } from "@/components/fx/magnetic";
import { Ticker } from "@/components/fx/ticker";
import { DrawIn } from "@/components/fx/draw-in";
import { Constellation } from "@/components/fx/constellation";
import { BeforeAfter } from "@/components/fx/before-after";
import { Accordion } from "@/components/fx/accordion";
import { CopyChip } from "@/components/fx/copy";
import { TextSplit } from "@/components/fx/text-split";

/* ============================================================================
   /government — for government, military IT and public agencies. The portals
   service members, families and citizens use, tested by agents that prove
   every finding and retest every fix. No government customers, no FedRAMP —
   stated plainly, never implied.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Harch for Government and Military IT | Public Service Security",
  description:
    "Harch's AI agents are being built to test the portals service members, families and citizens use — every finding reproduced step by step, every fix closed by a retest. No FedRAMP today; pilot cohort 01 opens early 2027.",
  alternates: { canonical: "/government" },
};

/* --------------------------------------------------------------- data -- */

/* A — the scenario, walked like a user then past the user */
const WALK = [
  {
    n: "01",
    title: "Signs in like a family member",
    text: "Registers, files a claim, sits exactly where your users sit. No synthetic mirror, no staging shortcut — the portal as it runs tonight, inside the window you authorized in writing.",
  },
  {
    n: "02",
    title: "Asks for the neighbor's claim",
    text: "Claim IDs run sequential; the endpoint never checks who is asking. The agent swaps the identifier and requests a claim it does not own — broken access control, the class behind most publicized portal breaches.",
  },
  {
    n: "03",
    title: "Replays it clean, or drops it",
    text: "A candidate only counts when it reproduces from a fresh session with nothing carried over. What doesn't replay is dropped — the run log keeps the reason, your queue keeps nothing.",
  },
];

/* B — what lands on the assessor's desk, per finding */
const DELIVERABLES = [
  {
    n: "01",
    title: "Reproduction steps",
    text: "Numbered, followable, run from a clean session. Your engineer replays it in a terminal; your assessor reads it without one.",
  },
  {
    n: "02",
    title: "The scoped fix",
    text: "The endpoint, the missing check, the line to change — scoped to the one broken session boundary, never a portal-wide lockdown.",
  },
  {
    n: "03",
    title: "The retest ledger",
    text: "Fixed, still open, or came back — the state as of the last run, on the record. Nothing is marked resolved by a human hand.",
  },
];

/* C — the containment model: precise cuts, zero operational drama */
const CONTAINMENT = [
  {
    n: "01",
    title: "Read-only by design",
    text: "The agents look, walk and replay. Nothing destructive leaves the harness, write access is never requested, and citizen data is never moved for the sake of a report.",
  },
  {
    n: "02",
    title: "Rate-limited, in writing",
    text: "Run windows and rate ceilings are agreed before the first probe — off-peak where the portal must stay up. Scope names the systems, the owners and the stop conditions.",
  },
  {
    n: "03",
    title: "The fix is a line",
    text: "The draft fix scopes the claim lookup to the caller's household. The portal stays up, the session check closes, and the retest replays the neighbor's ID into a 403.",
  },
];

/* the questions security and contracting ask — answered before the RFP */
const FAQ = [
  {
    q: "Are you authorized to test government systems today?",
    a: "No. Harch holds no government authorizations, has no government customers, and will not imply otherwise. Every engagement begins from written authorization — named systems, named owners, signed scope — before the first probe fires. Where your program requires an accredited vendor, we will say so and stay out of the way rather than dress up a roadmap as a credential.",
  },
  {
    q: "Do your findings speak our risk framework's language (RMF, ATO)?",
    a: "The vocabulary is compatible; the artifacts are not a substitute. Findings state class, reach, impact, reproduction, scoped fix and retest state — the raw material your assessors and authorizing officials already work from. Harch does not produce ATO packages and does not claim framework alignment it has not been assessed against.",
  },
  {
    q: "Where does our data live during an engagement?",
    a: "Pilot engagements run read-only against systems you name in writing, on Harch-controlled infrastructure scoped to the engagement. Proofs carry the minimum traffic needed to reproduce a finding — not a corpus of your citizens' records. If your data-residency or sovereignty rules require something we cannot meet today, you will hear that plainly, in writing, before any scope is signed.",
  },
  {
    q: "Are you FedRAMP or StateRAMP authorized?",
    a: "No — and this page will not pretend toward it. Harch holds no FedRAMP, StateRAMP or equivalent authorization today. Certification is on the roadmap once the platform matures past the pilot; until it is earned and audited, the honest answer stays no. Pilot cohort 01 opens early 2027, and engagements are scoped directly with the founder.",
  },
];

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Home", href: "/" },
  { name: "Government", href: "/government" },
]);

/* ------------------------------------------------- the FAQ, in context -- */
/* The section title is the page's own ("What security and contracting will
   ask"), so the block is page-local — the DOM mirrors FaqBlock and the
   FAQPage schema comes from lib/seo. Chantier 186: the rows ride the
   measured Accordion, the heading rises word by word, and the written-
   authorization rule is a live copy chip. */
function GovFaq({ items }: { items: { q: string; a: string }[] }) {
  const ld = faqJsonLd("/government", items);
  return (
    <section id="sec-gov-answers" data-rail-section="the answers" className="bg-paper hairline-b">
      {ld ? (
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
      ) : null}
      <div className="container-h py-16 lg:py-20">
        <div className="grid lg:grid-cols-[1fr_1.6fr] gap-10">
          <Reveal>
            <p className="kicker mb-5">What security and contracting will ask</p>
            <h2 className="display-3">
              <TextSplit text="The answers, before the RFP." step={50} as="span" />
            </h2>
            <p className="mt-5 text-small muted-2 leading-relaxed max-w-sm">
              Authorization, framework language, data handling, certification — the questions that
              decide whether a conversation continues, answered the way we would want them answered.
            </p>
            <div className="mt-6">
              <CopyChip
                value="Every engagement begins from written authorization — named systems, named owners, signed scope — before the first probe fires."
                label="copy the rule"
              />
            </div>
          </Reveal>
          <Reveal delay={100}>
            <Accordion items={items} tone="paper" />
          </Reveal>
        </div>
      </div>
    </section>
  );
}

/* ------------------------------------ the one-line fix, as a draggable seam -- */
/* Chantier 186 — typographic plates, the report-compare grammar: every
   phrase below is drawn from the page's own copy (the walk, the fix, the
   403). No invented claim IDs, no fake screens — the sentence-level story
   of the broken access control and the scoped fix that closes it. */

function BrokenAccessPlate() {
  return (
    <div className="absolute inset-0 bg-paper-3 p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">the walk — as it runs tonight</span>
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-err-n/70">never checks who is asking</span>
      </div>
      <div className="mt-2 space-y-2.5">
        {[
          "a family member — signed in",
          "claim ids — sequential",
          "the identifier — swapped",
          "a claim it does not own — requested",
        ].map((line, i) => (
          <div key={i} className="flex items-center gap-3 min-w-0">
            <span className="font-mono text-[0.5625rem] text-ink-3">0{i + 1}</span>
            <div className="h-2.5 rounded-sm bg-ink/15" style={{ width: `${[52, 66, 58, 46][i]}%` }} />
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-2 truncate">{line}</span>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        the neighbor&apos;s claim — asked for
      </p>
    </div>
  );
}

function ScopedFixPlate() {
  return (
    <div className="absolute inset-0 bg-paper p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2">the fix — a line</span>
        <span className="inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ok">
          <span className="inline-block h-1.5 w-1.5 rounded-full bg-ok" /> scoped to the household
        </span>
      </div>
      <div className="mt-2 space-y-2.5">
        {[
          "the claim lookup — scoped to the caller's household",
          "the portal — stays up",
          "the session check — closes",
        ].map((line, i) => (
          <div key={i} className="flex items-center gap-3 min-w-0">
            <span className="font-mono text-[0.5625rem] text-ink-3">0{i + 1}</span>
            <div className="h-2.5 rounded-sm bg-ink" style={{ width: `${[60, 48, 54][i]}%` }} />
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-2 truncate">{line}</span>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-2">
        the retest replays the neighbor&apos;s id into a 403
      </p>
    </div>
  );
}

/* --------------------------------------------------------------- page -- */

export default function GovernmentPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <PageHero
        kicker="For government, military IT and public agencies"
        title="Pentest your public portals."
        sub="AI agents test the portals service members, families and citizens use. They show how to reproduce each finding and retest the fix."
        status={{
          tone: "neutral",
          label: "Pre-pilot — cohort 01 opens early 2027",
          note: "no government customers and no FedRAMP today — stated plainly below",
        }}
        ctas={
          /* chantier 186 — HeroPair's exact classes and copy, each CTA now
              magnetic (the shared pair stays untouched for other pages) */
          <>
            <Magnetic strength={5} scale>
              <Link href="/demo" className="btn-hero btn-hero-fill">Request access</Link>
            </Magnetic>
            <Magnetic strength={4}>
              <Link href="/how-it-works" className="btn-hero btn-hero-line">How it works</Link>
            </Magnetic>
          </>
        }
      />

      {/* the night hero exits through the page divider into the light body */}
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* A — the scenario */}
      <section id="sec-gov-scenario" data-rail-section="the scenario" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The scenario that ends briefings"
            title="Can one family open"
            accent="another family's claim?"
            sub="Broken access control on citizen portals — a sequential claim ID and an endpoint that never checks ownership. Harch's agents are being built to find it the way an attacker would, and prove it the way an assessor needs."
          />
          <div className="grid lg:grid-cols-[1fr_1.25fr] gap-10 items-start">
            <div className="hairline-t">
              {WALK.map((s) => (
                <div key={s.n} className="hairline-b">
                  <FeatureRow n={s.n} title={s.title} text={s.text} />
                </div>
              ))}
              <p className="pt-6 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3 max-w-sm leading-relaxed">
                The walk runs on the real portal — the one your citizens already use — inside the window you authorize in writing.
              </p>
            </div>
            <Reveal delay={140} className="lg:sticky lg:top-24 min-w-0">
              {/* the plate — public service, photographed: the surface the
                  run walks, real and credited (chantier 183 — the fake
                  terminal died with the rest of the mini-screens) */}
              <PhotoFrame
                src="/media/img/ind-public-sector.jpg"
                alt="Federal building photograph"
                tint="soft"
                scrim
                className="aspect-[16/10]"
              >
                <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(14,13,11,0.8)]">
                  public service, online · tested like a user
                </p>
              </PhotoFrame>
              <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                Illustrative — real photography, credited in the media ledger
              </p>
            </Reveal>
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* B — the evidence, on the record */}
      <section id="sec-gov-evidence" data-rail-section="the evidence" className="night bg-night bg-dots-night relative overflow-hidden">
        {/* chantier 186 — the estate lattice over the night field: the
            nodes lean away from the cursor (the home's final-cta grammar) */}
        <div aria-hidden="true" className="absolute inset-0">
          <Constellation tone="night" density={18} className="h-full" linkDist={140} />
        </div>
        <div className="container-h py-section relative">
          <SectionHead
            night
            kicker="What the assessor receives"
            title="Evidence your assessor"
            accent="can read."
            sub="No adjectives, no dashboard screenshots — a case file per finding. The reproduction a human can follow, the scoped fix at the line, and the ledger of what happened run over run. The format is the deliverable."
          />
          <Reveal delay={140} className="min-w-0">
            <div className="media-frame aspect-[16/10] bg-paper max-w-5xl mx-auto">
              <DrawIn dur={1600}>
                <VerifyScene className="absolute inset-0 w-full h-full" />
              </DrawIn>
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the pair, sealed: request, response, retest, hash
            </p>
          </Reveal>
          {/* chantier 186 — the case file's three exhibits, rotating */}
          <Reveal delay={240}>
            <p className="mt-6 inline-flex flex-wrap items-center gap-x-2 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-cream-3">
              <span className="text-cream-2">a case file per finding —</span>{" "}
              <span className="text-cream">
                <Ticker items={DELIVERABLES.map((d) => d.title)} interval={2200} />
              </span>
            </p>
          </Reveal>
          <div className="mt-14">
            <FeatureGrid night items={DELIVERABLES} />
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" />

      {/* C — the containment model */}
      <section id="sec-gov-containment" data-rail-section="the containment" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Remediation that stays scoped"
            title="Stop one session,"
            accent="not the whole base."
            sub="The instinct under pressure is the blanket lockdown — take the portal offline, freeze every account, brief the commander. The finding above needs one ownership check on one endpoint. Harch is being built for the precise cut: enough proof to act narrowly, enough discipline to never become the outage yourself."
          />
          <FeatureGrid items={CONTAINMENT} />
          {/* chantier 186 — the one-line fix as a seam you drag: the broken
              access control against the scoped fix, typographic plates on
              the report-compare grammar (every phrase from this page) */}
          <Reveal delay={160} className="mt-12 min-w-0">
            <div className="relative max-w-[52rem] mx-auto">
              <BeforeAfter
                before={<BrokenAccessPlate />}
                after={<ScopedFixPlate />}
                labelBefore="broken access control"
                labelAfter="the scoped fix"
                initial={46}
                className="aspect-[16/9] md:aspect-[16/8]"
              />
              <p className="mt-3 text-center font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
                illustrative — one ownership check, one endpoint, before and after
              </p>
            </div>
          </Reveal>
          <Reveal delay={200}>
            <p className="mt-10 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              Operational disruption would be a finding of our own — the harness is built so it never becomes one
            </p>
          </Reveal>
        </div>
      </section>

      <HonestyNote text="No government customers and no FedRAMP or StateRAMP authorization today — the roadmap position is stated in the answers below, not implied anywhere above." />

      <GovFaq items={FAQ} />

      <ClosingCta
        title="Bring us one service."
        accent="We'll walk through it."
        sub="One portal, one written scope, one run your security team can watch end to end. Pilot cohort 01 opens early 2027 — engagements are scoped directly with the founder."
        secondary={{ label: "Read the sample report", href: "/products/pentest" }}
      />
    </>
  );
}
