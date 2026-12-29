import type { Metadata } from "next";
import {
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
import { GovModes } from "@/components/mocks/gov-modes";
import { PixelBand } from "@/components/fx/pixel-band";
import { PixelField } from "@/components/fx/pixel-field";
import { PixelWall } from "@/components/fx/pixel-wall";
import { breadcrumbJsonLd, faqJsonLd } from "@/lib/seo";

/* ============================================================================
   /government — for government, military IT and public agencies. The portals
   service members, families and citizens use, tested by agents that prove
   every finding and retest every fix. No government customers, no FedRAMP —
   stated plainly, never implied. The hero carries the page's argument drawn:
   a wall with one gate; the Defend preview makes the same argument operable,
   mode by mode.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Harch for Government and Military IT | Public Service Security",
  description:
    "Harch's AI agents are being built to test the portals service members, families and citizens use — every finding reproduced step by step, every fix closed by a retest. No FedRAMP today; pilot cohort 01 opens early 2027.",
  alternates: { canonical: "/government" },
};

/* --------------------------------------------------------------- data -- */

/* the hero's three facts — the honesty line, on the record from the fold */
const HERO_FACTS = [
  "Public-facing, unclassified services only — nothing behind an authorization boundary",
  "No government customers, no FedRAMP today — stated below, never implied",
  "Pilot cohort 01 opens early 2027 — scoped directly with the founder",
];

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

/* the NIST SP 800-53 controls the engagement's artifacts speak to — the
   evidence, not a compliance claim */
const NIST_CONTROLS = [
  {
    code: "CA-8",
    name: "Penetration testing",
    text: "The engagement is the control operating: written scope, executed test, findings with evidence, a readout, a retest — one package your assessor can page through.",
  },
  {
    code: "RA-5",
    name: "Vulnerability monitoring",
    text: "Continuous runs between scheduled assessments keep the record a state, not a snapshot — the same portal, watched as it changes.",
  },
  {
    code: "SA-11",
    name: "Developer testing",
    text: "Findings traced to the line, scoped fixes, retests replayed at the merge — the developer-side loop your engineers actually close.",
  },
  {
    code: "SI-2",
    name: "Flaw remediation",
    text: "A flaw closes by replayed proof and the ledger names the attempt that closed it — remediation you can show, not assert.",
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
  {
    q: "Do you test anything behind the authorization boundary?",
    a: "No. The scope is public-facing, unclassified services — the portals your users can already reach from the open internet. Nothing inside an authorization boundary is touched, requested or implied by a Harch scope; if a target would cross that line, the answer is the same as above: we say so, in writing, before anything fires.",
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

/* the public record behind the page's three factual claims — cited by name
   and domain, no invented deep links */
const SOURCES = [
  {
    n: "01",
    text: "The scale of military household movement: the U.S. Government Accountability Office's September 2025 report on defense household-goods shipments (gao.gov) counts roughly 300,000 moves a year — each one someone's claim in someone's portal.",
  },
  {
    n: "02",
    text: "Testing public-facing military services under authorization has precedent: the U.S. Army's public Hack the Army bug bounty with HackerOne, first run in 2016 (hackerone.com).",
  },
  {
    n: "03",
    text: "Base networks are shared networks: Boingo provides Wi-Fi across more than 100 U.S. military installations (boingo.com) — many households, few addresses.",
  },
  {
    n: "04",
    text: "Why address-based blocking misfires on shared networks: Cloudflare's October 2025 writing on rate-limiting behind carrier-grade NAT (blog.cloudflare.com).",
  },
  {
    n: "05",
    text: "Deception has a federal rulebook: NIST SP 800-53 Rev 5, control SC-26 (Honeypot) — the guidance the maze is being designed inside (nist.gov).",
  },
];

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Home", href: "/" },
  { name: "Government", href: "/government" },
]);

/* ------------------------------------------------- the FAQ, in context -- */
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
              {items.map((f, i) => (
                <details key={f.q} className="hairline-b group">
                  <summary className="flex items-start justify-between gap-4 cursor-pointer py-5 font-display text-[1.0625rem] text-ink list-none">
                    <span className="flex gap-4">
                      <span className="font-mono text-[0.75rem] text-ink-3 pt-1" aria-hidden="true">
                        {String(i + 1).padStart(2, "0")}
                      </span>
                      {f.q}
                    </span>
                    <span className="text-ink-3 transition-transform duration-200 group-open:rotate-45 shrink-0 mt-1" aria-hidden="true">
                      <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                        <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.4" />
                      </svg>
                    </span>
                  </summary>
                  <p className="pb-6 pl-9 text-small muted-2 leading-relaxed max-w-2xl">{f.a}</p>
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

      {/* the hero — night, the facts on the fold, and the argument drawn:
          the wall with one gate, framed in the living field */}
      <section className="night bg-night relative overflow-hidden hairline-b">
        <PixelField variant="hero" beamDeg={24} />
        <div className="container-h relative pt-8 lg:pt-12 pb-section">
          <Reveal delay={40}>
            <p className="kicker kicker-acid mb-5">[ Government &amp; defense ]</p>
            <h1 className="display-xl text-cream text-balance">
              Pentest your
              <br />
              <span className="text-[#c5c7cd]">public portals.</span>
            </h1>
          </Reveal>
          <Reveal delay={140}>
            <p className="mt-5 text-[1.0625rem] leading-[1.6] text-cream-2 max-w-[40rem]">
              AI agents test the portals service members, families and citizens
              use. They show how to reproduce each finding and retest the fix —
              between the assessments your calendar already holds.
            </p>
          </Reveal>
          <Reveal delay={200}>
            <div className="mt-6 flex flex-wrap gap-3">
              <HeroPair primary="Request access" primaryHref="/demo" secondary="How it works" secondaryHref="/how-it-works" />
            </div>
          </Reveal>
          <Reveal delay={260}>
            <ul className="mt-8 grid gap-2 max-w-2xl">
              {HERO_FACTS.map((f) => (
                <li key={f} className="flex gap-3 font-mono text-[0.625rem] tracking-[0.08em] uppercase leading-relaxed text-cream-3">
                  <span className="text-acid-night shrink-0" aria-hidden="true">▸</span>
                  {f}
                </li>
              ))}
            </ul>
          </Reveal>
          {/* the wall — sessions from the public pass through one gate, one
              at a time; the field is the house's framed living canvas */}
          <Reveal delay={320}>
            <div className="relative mt-10 h-[220px] sm:h-[260px] border border-nline bg-paper overflow-hidden">
              <PixelWall />
              {["tl", "tr", "bl", "br"].map((pos) => {
                const posCls =
                  pos === "tl" ? "top-2 left-2 border-t border-l"
                  : pos === "tr" ? "top-2 right-2 border-t border-r"
                  : pos === "bl" ? "bottom-2 left-2 border-b border-l"
                  : "bottom-2 right-2 border-b border-r";
                return (
                  <span key={pos} aria-hidden="true" className={`pointer-events-none absolute w-[14px] h-[14px] border-ink-2/60 ${posCls}`} />
                );
              })}
            </div>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              The precise cut, drawn: a wall with one gate — sessions pass one at a time
            </p>
          </Reveal>
        </div>
      </section>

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

      {/* C — the NIST controls the artifacts speak to (evidence, not claims) */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The framework language"
            title="Evidence your assessor"
            accent="can file."
            sub="The engagement's artifacts map onto controls your assessors already work from. Harch produces the evidence — the assessment, the authorization and the decision stay yours."
          />
          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
            {NIST_CONTROLS.map((c, i) => (
              <Reveal key={c.code} delay={i * 70}>
                <div className="group panel bg-paper p-5 h-full flex flex-col gap-4 hover:border-hairline-2 transition-colors">
                  <span className="flex items-center justify-between">
                    <span className="font-mono text-[0.8125rem] tracking-[0.1em] text-ink">{c.code}</span>
                    <span className="w-1.5 h-1.5 bg-hairline-2 transition-colors duration-150 group-hover:bg-ink" aria-hidden="true" />
                  </span>
                  <span>
                    <span className="block font-display text-[1rem] text-ink">{c.name}</span>
                    <span className="mt-2 block text-small muted-2 leading-relaxed">{c.text}</span>
                  </span>
                  <span className="mt-auto font-mono text-[0.5rem] tracking-[0.12em] uppercase text-ink-3">
                    NIST SP 800-53 · evidence only
                  </span>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={220}>
            <p className="mt-6 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Control identifiers are NIST SP 800-53 Rev 5 public references — Harch claims no authorization, no ATO package, no assessment outcome.
            </p>
          </Reveal>
        </div>
      </section>

      {/* D — the containment model */}
      <section className="bg-paper hairline-b">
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

      {/* E — the Defend preview: the same argument, operable. Four modes,
          one shared address — the last button is what the page argues
          against, and the diagram says why */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Defend · preview — in design"
            title="What the gateway"
            accent="would do here."
            sub="On a base, many households share a few addresses — block one and you block them all. Defend is being designed to act on one session instead. Switch the modes: the last one is the blunt instrument this whole page argues against."
          />
          <Reveal delay={140}>
            <GovModes />
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-6 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Defend does not ship today — the modes above are the design, run on a fictional base
            </p>
          </Reveal>
        </div>
      </section>

      <HonestyNote text="No government customers and no FedRAMP or StateRAMP authorization today — the roadmap position is stated in the answers below, not implied anywhere above." />

      <GovFaq items={FAQ} />

      {/* the sources — the public record behind the page's factual claims,
          in a <details> the reader can open and check */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-14 lg:py-16">
          <details className="group border border-hairline bg-paper">
            <summary className="flex cursor-pointer items-center justify-between gap-4 px-5 py-4 font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-ink list-none">
              Sources — the public record behind this page
              <span className="text-ink-3 transition-transform duration-200 group-open:rotate-45" aria-hidden="true">
                <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                  <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.4" />
                </svg>
              </span>
            </summary>
            <ol className="border-t border-hairline px-5 py-4 space-y-3.5">
              {SOURCES.map((s) => (
                <li key={s.n} id={`src-${s.n}`} className="flex gap-4 scroll-mt-24">
                  <span className="font-mono text-[0.625rem] text-ink-3 shrink-0 pt-0.5">{s.n}</span>
                  <p className="text-small leading-relaxed text-ink-2 max-w-3xl">{s.text}</p>
                </li>
              ))}
            </ol>
          </details>
        </div>
      </section>

      <ClosingCta
        title="Bring us one service."
        accent="We'll walk through it."
        sub="One portal, one written scope, one run your security team can watch end to end. Pilot cohort 01 opens early 2027 — engagements are scoped directly with the founder."
        secondary={{ label: "Read the sample report", href: "/products/pentest" }}
      />
    </>
  );
}
