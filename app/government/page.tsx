import type { Metadata } from "next";
import {
  PageHero,
  SectionHead,
  FeatureRow,
  FeatureGrid,
  HonestyNote,
  ClosingCta,
} from "@/components/page";
import { HeroPair } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { Terminal, type TermLine } from "@/components/mocks/terminal";
import { FindingDetail } from "@/components/mocks/finding-detail";
import { PixelBand } from "@/components/fx/pixel-band";
import { breadcrumbJsonLd, faqJsonLd } from "@/lib/seo";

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

/* the scenario, as the harness records it (illustrative) */
const CLAIM_RUN: TermLine[] = [
  { t: "cmd", text: "harch walk --portal claims.meridian.example --flow file-a-claim" },
  { t: "out", text: "scope resolved · 01 portal, authorized in writing · window 02:00–04:00" },
  { t: "out", text: "signed up like a family member · claim filed · id CLM-2027-0417" },
  { t: "cmd", text: "harch probe --class broken-access-control --neighbors" },
  { t: "out", text: "GET /claims/CLM-2027-0417 → 200 — the owner's session" },
  { t: "err", text: "GET /claims/CLM-2027-0418 → 200 — sequential id, no ownership check" },
  { t: "err", text: "another family's claim returns in full — names, dependents, payments" },
  { t: "ok", text: "replayed from a clean session · finding opened — proof attached" },
];

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Home", href: "/" },
  { name: "Government", href: "/government" },
]);

/* ------------------------------------------------- the FAQ, in context -- */
/* The section title is the page's own ("What security and contracting will
   ask"), so the block is page-local — the DOM mirrors FaqBlock and the
   FAQPage schema comes from lib/seo. */
function GovFaq({ items }: { items: { q: string; a: string }[] }) {
  const ld = faqJsonLd("/government", items);
  return (
    <section className="bg-paper hairline-b">
      {ld ? (
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
      ) : null}
      <div className="container-h py-16 lg:py-20">
        <div className="grid lg:grid-cols-[1fr_1.6fr] gap-10">
          <Reveal>
            <p className="kicker mb-5">What security and contracting will ask</p>
            <h2 className="display-3">The answers, before the RFP.</h2>
            <p className="mt-5 text-small muted-2 leading-relaxed max-w-sm">
              Authorization, framework language, data handling, certification — the questions that
              decide whether a conversation continues, answered the way we would want them answered.
            </p>
          </Reveal>
          <Reveal delay={100}>
            <div className="hairline-t">
              {items.map((f) => (
                <details key={f.q} className="hairline-b group">
                  <summary className="flex items-start justify-between gap-4 cursor-pointer py-5 font-display text-[1.0625rem] text-ink list-none">
                    {f.q}
                    <span className="text-ink-3 transition-transform duration-200 group-open:rotate-45 shrink-0 mt-1" aria-hidden="true">
                      <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                        <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.4" />
                      </svg>
                    </span>
                  </summary>
                  <p className="pb-6 text-small muted-2 leading-relaxed max-w-2xl">{f.a}</p>
                </details>
              ))}
            </div>
          </Reveal>
        </div>
      </div>
    </section>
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
          <HeroPair primary="Request access" primaryHref="/demo" secondary="How it works" secondaryHref="/how-it-works" />
        }
      />

      {/* the night hero exits through the page divider into the light body */}
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* A — the scenario */}
      <section className="bg-paper hairline-b">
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
                The walk on the right is the harness record — every line it printed, nothing it didn&apos;t.
              </p>
            </div>
            <Reveal delay={140} className="lg:sticky lg:top-24">
              <Terminal title="harch run — meridian · family-claims portal" lines={CLAIM_RUN} />
              <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                Illustrative — Meridian is a fictional target
              </p>
            </Reveal>
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* B — the evidence, on the record */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="What the assessor receives"
            title="Evidence your assessor"
            accent="can read."
            sub="No adjectives, no dashboard screenshots — a case file per finding. The reproduction a human can follow, the scoped fix at the line, and the ledger of what happened run over run. Shown on Meridian, our fictional target: the format is the deliverable."
          />
          <Reveal delay={140}>
            <FindingDetail />
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — Meridian is a fictional target · tabs and ledger are operable
            </p>
          </Reveal>
          <div className="mt-14">
            <FeatureGrid night items={DELIVERABLES} />
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" />

      {/* C — the containment model */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Remediation that stays scoped"
            title="Stop one session,"
            accent="not the whole base."
            sub="The instinct under pressure is the blanket lockdown — take the portal offline, freeze every account, brief the commander. The finding above needs one ownership check on one endpoint. Harch is being built for the precise cut: enough proof to act narrowly, enough discipline to never become the outage yourself."
          />
          <FeatureGrid items={CONTAINMENT} />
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
