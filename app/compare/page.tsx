import type { Metadata } from "next";
import Link from "next/link";
import { PageHero, SectionHead, FeatureRow, CrossLinker, ClosingCta } from "@/components/page";
import { HeroPair, ArrowRight, Chip } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { PixelBand } from "@/components/fx/pixel-band";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";

export const metadata: Metadata = {
  title: "Four ways to test your security",
  description:
    "The scheduled pentest, the bug bounty, the scanner, the continuous machine — each buys a different kind of truth. The honest grammar for choosing between them, with the seven questions to ask of any security test, ours included.",
  alternates: { canonical: "/compare" },
};

/* --------------------------------------------------------------- content -- */

type Way = {
  n: string;
  glyph: GlyphName;
  name: string;
  essence: string;
  how: string;
  best: string;
  stop: string;
  spec: { k: string; v: string }[];
  ours?: boolean;
};

const WAYS: Way[] = [
  {
    n: "01",
    glyph: "scope",
    name: "The scheduled pentest",
    essence: "A team comes, once or twice a year.",
    how: "Experts attack your estate for a few weeks inside a written scope, then write it up. The craft is real and the report is human — the depth comes from a person who does this for a living, thinking about your app.",
    best: "Depth, judgment, the strange chains — the ones no rulebook finds.",
    stop: "A point in time. The estate drifts the week after the report lands, and the next look is months away.",
    spec: [
      { k: "cadence", v: "once or twice a year" },
      { k: "evidence", v: "the report's word" },
      { k: "the fix loop", v: "retest, often an extra" },
      { k: "cost shape", v: "per engagement" },
    ],
  },
  {
    n: "02",
    glyph: "users",
    name: "The bug bounty",
    essence: "The crowd is invited, findings are bought.",
    how: "Researchers report what they find; you pay for what turns out real. The best hunters are genuinely creative — and the coverage is whatever the crowd happened to look at.",
    best: "Many eyes, real creativity — the hunter who cares about your app does exist.",
    stop: "Coverage is luck. What nobody looked for stays unfound, and the triage queue is yours to run.",
    spec: [
      { k: "cadence", v: "continuous, luck-dependent" },
      { k: "evidence", v: "reporter-supplied" },
      { k: "the fix loop", v: "the reporter is gone" },
      { k: "cost shape", v: "per finding + program" },
    ],
  },
  {
    n: "03",
    glyph: "hex",
    name: "The scanner",
    essence: "A scheduled sweep for known classes.",
    how: "Automated checks for known CVEs and common misconfigurations — the classes that have a signature. Cheap, wide, and honest about what it is: the baseline layer every estate should run.",
    best: "Width and price — nobody argues with a scanner about the CVE count.",
    stop: "Business logic, tenant boundaries, chained paths — the classes that actually hurt have no signature to match.",
    spec: [
      { k: "cadence", v: "scheduled sweeps" },
      { k: "evidence", v: "a signature match" },
      { k: "the fix loop", v: "you re-run the scan" },
      { k: "cost shape", v: "per seat, per domain" },
    ],
  },
  {
    n: "04",
    glyph: "retest",
    name: "The continuous machine",
    essence: "An autonomous attacker, on a written scope.",
    how: "The machine maps the estate once, then keeps attacking within written scope — every candidate reproduced from a clean session before it is reported, every fix closed only when the replayed proof fails.",
    best: "Cadence and depth together: the run re-walks the map as the estate drifts, and the proof standard holds on every finding.",
    stop: "Ours — said plainly: pilot cohort 01 opens early 2027, capacity is scoped with the founder; delivery to editors and trackers is planned, not shipped; a machine does not replace judgment — the human still reads the output.",
    spec: [
      { k: "cadence", v: "continuous, in written scope" },
      { k: "evidence", v: "recorded, replayable" },
      { k: "the fix loop", v: "the replay is the closure rule" },
      { k: "cost shape", v: "scoped engagement" },
    ],
    ours: true,
  },
];

/* the matrix — the same grammar, one line per question */
const MATRIX_ROWS: { label: string; cells: string[] }[] = [
  {
    label: "Cadence",
    cells: ["once or twice a year", "continuous, luck-dependent", "scheduled sweeps", "continuous, in written scope"],
  },
  {
    label: "Coverage drift",
    cells: ["unseen between tests", "unfound if unlooked", "new knowns only", "the map persists, the run re-walks it"],
  },
  {
    label: "Business-logic depth",
    cells: ["expert — when the expert looks", "creative — when a hunter cares", "out of reach", "the attack path is the deliverable"],
  },
  {
    label: "Evidence received",
    cells: ["screenshots, when attached", "reporter-supplied", "a signature match", "recorded, replayable from a clean session"],
  },
  {
    label: "The fix loop",
    cells: ["retest, often an extra", "the reporter is gone", "you re-run the scan", "the replay is the closure rule"],
  },
  {
    label: "Cost shape",
    cells: ["per engagement", "per finding + program", "per seat, per domain", "scoped engagement"],
  },
];

const COL_HEADS = ["The pentest", "The bounty", "The scanner", "The machine"];

/* the seven questions — ours, in the site's voice */
const QUESTIONS = [
  {
    n: "01",
    title: "“Show me one finding, complete.”",
    text: "Request, response, the path it reached, the origin line, the retest plan. A finding that shows less is a lead, not a finding — this one question filters most of the market.",
  },
  {
    n: "02",
    title: "“What did you drop?”",
    text: "A tester with no dropped-candidates list is a tester with no discipline. The drop list — what never reproduced — is the honesty receipt.",
  },
  {
    n: "03",
    title: "“Who retests the fix?”",
    text: "If closure isn't a failed replay, the finding is closed on somebody's word. Ask whose — then ask what happens when the fix comes back.",
  },
  {
    n: "04",
    title: "“What happens between tests?”",
    text: "The estate drifts every week — deploys, refactors, new buckets. Coverage that doesn't move with it is a photograph of last year.",
  },
  {
    n: "05",
    title: "“Where was the scope written?”",
    text: "Before anything touched the estate, or after? Read-only by design is a contract, not a setting — and it should be in writing.",
  },
  {
    n: "06",
    title: "“What does a fixed finding cost?”",
    text: "Not the report — the closed one, priced end to end: the test, the fix, the retest. That is the only unit a security budget actually buys.",
  },
  {
    n: "07",
    title: "“What can't you do yet?”",
    text: "Every vendor has the list; ask for it in writing. Ours is public — it is the platform status page, kept current, including the parts that are planned.",
  },
];

const LIMITS = [
  {
    n: "01",
    title: "Pre-pilot, on purpose",
    text: "Pilot cohort 01 opens early 2027. Until then engagements are scoped directly with the founder — read-only, one target at a time, the capacity real.",
  },
  {
    n: "02",
    title: "Delivery is planned, not shipped",
    text: "Findings first, delivery next: the editor, CLI and tracker surfaces are designed and on the public track — not yet live. We say so where we would otherwise be tempted not to.",
  },
  {
    n: "03",
    title: "The machine doesn't repeal anything",
    text: "Scanners still belong in the stack; judgment still belongs to a person. The machine widens what gets covered between human looks — it does not replace the looks.",
  },
];

/* ------------------------------------------------------------------ page -- */

/* one way — a spec-sheet panel: the essence, the craft, the stop, the mono spec rows */
function WayPanel({ way, i }: { way: Way; i: number }) {
  return (
    <Reveal delay={i * 90}>
      <article
        className={`panel h-full flex flex-col p-6 lg:p-8 ${
          way.ours ? "!border-ink shadow-[0_1px_0_var(--color-ink)]" : ""
        }`}
      >
        <div className="flex items-start justify-between gap-4 pb-5 hairline-b">
          <div className="flex items-start gap-4 min-w-0">
            <Glyph name={way.glyph} size={20} className="shrink-0 mt-1 text-ink" />
            <div className="min-w-0">
              <p className="font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink-3">
                {way.n} · {way.essence}
              </p>
              <h3 className="mt-1.5 font-display text-[1.3125rem] text-ink">{way.name}</h3>
            </div>
          </div>
          {way.ours && <Chip tone="proof" className="shrink-0">our way</Chip>}
        </div>

        <p className="pt-5 text-small leading-relaxed text-ink-2">{way.how}</p>

        <div className="mt-5 grid gap-3">
          <p className="text-small leading-relaxed">
            <span className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">best at — </span>
            <span className="text-ink-2">{way.best}</span>
          </p>
          <p className="text-small leading-relaxed">
            <span className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">where it stops — </span>
            <span className="text-ink-2">{way.stop}</span>
          </p>
        </div>

        <dl className="mt-auto pt-5 border-t border-hairline grid grid-cols-2 gap-x-6 gap-y-3">
          {way.spec.map((s) => (
            <div key={s.k} className="min-w-0">
              <dt className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">{s.k}</dt>
              <dd className={`mt-0.5 font-mono text-[0.6875rem] leading-snug ${way.ours ? "text-ink" : "text-ink-2"}`}>
                {s.v}
              </dd>
            </div>
          ))}
        </dl>
      </article>
    </Reveal>
  );
}

/* the matrix — a real table at md+, a per-way stack below (the five-column
   grid cannot fit 390px; the content survives, the grid doesn't) */
function Matrix() {
  return (
    <div className="panel overflow-hidden">
      {/* md+ — the table */}
      <div className="hidden md:block">
        <table className="w-full text-left border-collapse">
          <thead>
            <tr className="border-b border-hairline-2">
              <th scope="col" className="w-[16%] px-4 py-4 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3 font-normal">
                the question
              </th>
              {COL_HEADS.map((h) => (
                <th
                  key={h}
                  scope="col"
                  className={`px-4 py-4 font-mono text-[0.6875rem] uppercase tracking-[0.08em] ${h === "The machine" ? "bg-paper-3/60" : ""}`}
                >
                  {h}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {MATRIX_ROWS.map((row) => (
              <tr key={row.label} className="border-b border-hairline last:border-b-0">
                <th scope="row" className="px-4 py-4 align-top font-mono text-[0.6875rem] tracking-[0.06em] uppercase text-ink-3 font-normal">
                  {row.label}
                </th>
                {row.cells.map((c, i) => (
                  <td
                    key={i}
                    className={`px-4 py-4 align-top text-[0.8125rem] leading-snug ${i === 3 ? "bg-paper-3/60 text-ink" : "text-ink-2"}`}
                  >
                    {c}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* below md — one column per card, the criterion as the row label */}
      <div className="md:hidden divide-y divide-hairline">
        {COL_HEADS.map((h, ci) => (
          <div key={h} className={`px-4 py-4 ${ci === 3 ? "bg-paper-3/60" : ""}`}>
            <p className={`font-mono text-[0.6875rem] uppercase tracking-[0.08em] ${ci === 3 ? "text-ink" : "text-ink-2"}`}>
              {h}
              {ci === 3 && <span className="ml-2 text-ink-3">— ours</span>}
            </p>
            <dl className="mt-3 grid gap-2">
              {MATRIX_ROWS.map((row) => (
                <div key={row.label} className="grid grid-cols-[9rem_1fr] gap-2">
                  <dt className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3 pt-px">{row.label}</dt>
                  <dd className="text-[0.75rem] leading-snug text-ink-2">{row.cells[ci]}</dd>
                </div>
              ))}
            </dl>
          </div>
        ))}
      </div>
    </div>
  );
}

export default function ComparePage() {
  return (
    <>
      <PageHero
        heroTone="light"
        kicker="The choice"
        title="Four ways to test"
        titleAccent="your security."
        sub="The scheduled pentest, the bug bounty, the scanner, the continuous machine — each buys a different kind of truth. This page is the honest grammar for choosing between them. Ask it of us, too."
        ctas={<HeroPair primary="Request access" secondary="See the comparison" secondaryHref="#table" />}
        status={{ tone: "neutral", label: "No invented numbers", note: "structures and tendencies, not market statistics" }}
      />

      {/* A — the four ways */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The four ways"
            title="Same goal,"
            accent="four different truths."
            sub="Every option below is a real way to buy security testing — the honest version, including ours. The panels carry the craft, the stop, and the cost shape of each."
          />
          <div className="grid gap-5 md:grid-cols-2">
            {WAYS.map((w, i) => (
              <WayPanel key={w.n} way={w} i={i} />
            ))}
          </div>
        </div>
      </section>

      {/* B — the matrix (chantier 193-f: the #table anchor, the same CTA
          target the reference's hero names) */}
      <section id="table" className="bg-paper-2 hairline-b scroll-mt-[90px]">
        <div className="container-h py-section">
          <SectionHead
            kicker="Side by side"
            title="The matrix,"
            accent="six questions wide."
            sub="The same grammar as the panels, compressed: what each way is, does, and costs — one line per question."
          />
          <Reveal delay={100}>
            <Matrix />
          </Reveal>
          <p className="mt-5 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
            Tendencies of each model, not absolutes — every engagement is negotiable, including ours
          </p>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — the seven questions */}
      <section className="night bg-night bg-grid-night hairline-b-0">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="The interrogation"
            title="Seven questions"
            accent="for any security test."
            sub="Ask them of every option — the pentest, the bounty, the scanner, and us. A vendor that flinches at one of these was going to flinch at it later, on your invoice."
          />
          <div className="max-w-3xl hairline-t">
            {QUESTIONS.map((q) => (
              <div key={q.n} className="hairline-b">
                <FeatureRow n={q.n} title={q.title} text={q.text} night />
              </div>
            ))}
          </div>
          <Reveal delay={120} className="mt-10">
            <Link
              href="/resources/choosing-an-ai-pentesting-platform"
              className="group inline-flex items-center gap-3 border border-nline-2 bg-night-2 rounded-[3px] px-5 py-4 transition-colors hover:border-cream-3"
            >
              <Glyph name="key" size={16} className="text-cream-3 shrink-0" />
              <span className="text-small text-cream-2">The full choosing guide — the questions, the traps, the honest answer sheet</span>
              <ArrowRight className="text-cream-3 transition-transform group-hover:translate-x-1 shrink-0" />
            </Link>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* D — where we are not the answer yet */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Said plainly"
            title="Where Harch is not"
            accent="the answer yet."
            sub="A comparison page that hides its own limits is a brochure. The three we carry today — the same list the platform status page tracks:"
          />
          <div className="max-w-3xl hairline-t">
            {LIMITS.map((l) => (
              <div key={l.n} className="hairline-b">
                <FeatureRow n={l.n} title={l.title} text={l.text} />
              </div>
            ))}
          </div>
          <Reveal delay={100} className="mt-8">
            <Link
              href="/security"
              className="group inline-flex items-center gap-3 border border-hairline-2 bg-paper-2 rounded-[3px] px-5 py-4 transition-colors hover:border-ink"
            >
              <Glyph name="probe" size={16} className="text-ink-3 shrink-0" />
              <span className="text-small text-ink-2">Platform status — the public list, kept current</span>
              <ArrowRight className="text-ink-3 transition-transform group-hover:translate-x-1 shrink-0" />
            </Link>
          </Reveal>
        </div>
      </section>

      <CrossLinker current="/compare" />

      <ClosingCta
        title="Run us against the app"
        accent="your last pentest signed off."
        sub="Point the machine at the scope your last engagement covered — and see what it finds that the photograph missed. Read-only, scope in writing, proof in every finding."
        secondary={{ label: "Read a sample report", href: "/products/pentest#sample-report" }}
      />
    </>
  );
}
