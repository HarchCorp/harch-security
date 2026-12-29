import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureGrid,
  HonestyNote,
} from "@/components/page";
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { PixelBand } from "@/components/fx/pixel-band";
import { ScatterField } from "@/components/fx/scatter-field";
import { HoverRows } from "@/components/partner/rows-interactive";
import { StickyStack } from "@/components/fx/stack";
import { Magnetic } from "@/components/fx/magnetic";
import { TextSplit } from "@/components/fx/text-split";
import { Ticker } from "@/components/fx/ticker";
import { Scramble } from "@/components/fx/scramble";
import { CopyChip } from "@/components/fx/copy";
import { Constellation } from "@/components/fx/constellation";
import { Accordion } from "@/components/fx/accordion";
import { breadcrumbJsonLd, faqJsonLd } from "@/lib/seo";

/* ============================================================================
   /partner — the program for MSPs, MSSPs and resellers. Opens with the pilot
   cohort (early 2027); early partners get founder-level attention. No invented
   revenue shares, commission percentages or partner counts — the economics are
   scoped directly with the founder, and the page says so.
   ========================================================================== */

export const metadata: Metadata = {
  title: { absolute: "Partner Program for MSPs, MSSPs and Resellers | Harch" },
  description:
    "Resell Harch, sell it together with our team, or run it yourself as a managed service. A partner program for MSPs, MSSPs and resellers — every issue Harch reports comes with the steps to reproduce it. The program opens with pilot cohort 01, early 2027.",
  alternates: { canonical: "/partner" },
};

/* ---------------------------------------------------------------- content -- */

const WAYS = [
  { n: "01", title: "Resell",
    text: "You bring Harch to your clients and own the relationship; we stay behind the curtain. What you hand over is the same as ours: findings that reproduce, fixes that hold, retests that close." },
  { n: "02", title: "Co-sell",
    text: "You bring the client, we bring the engineering. Our team joins the calls, scopes the runs with yours, and the client meets the people behind the machine — not a ticket queue." },
  { n: "03", title: "Managed service",
    text: "You run Harch as your own service line: your team operates the runs, reads the findings and closes the retests. Your delivery, our engine — the standard of proof stays ours." },
];

const USES = [
  { n: "01", title: "A client needs a SOC 2 pentest",
    text: "The auditor wants evidence, not assurances. Runs, proofs and closed retests the client can hand over — continuous, not a once-a-year scramble." },
  { n: "02", title: "Their customer asks for a report",
    text: "A downstream buyer demands a pentest report. Coverage that follows the code means the report reflects this week's build, not last year's photograph." },
  { n: "03", title: "They ship new code every day",
    text: "Annual audits photograph last year. Harch is being built to test at the client's cadence — triggered by deploys and merges, not a calendar." },
  { n: "04", title: "They run on AWS, GCP or Azure",
    text: "Read-only roles per account, joined into one graph. Attack paths that cross providers stop at the client's border, not at a vendor's console." },
  { n: "05", title: "They want issues traced to code",
    text: "Findings carry the origin line and a suggested fix, in the client's stack — not a PDF page number and a severity nobody can act on." },
  { n: "06", title: "They want testing more than once a year",
    text: "The estate drifts every week. Continuous runs with a retest for every fix turn security from an event into a state the client can point at." },
];

const RESULTS = [
  { n: "01", title: "Issues they can check",
    text: "Every finding carries its reproduction — the exact requests, two sessions, one order. Their engineers replay it in a terminal before they believe it, and so can their auditors." },
  { n: "02", title: "Clear steps to fix",
    text: "Impact in plain words, the origin line in code, a suggested diff. A backend engineer on the client's side can act alone — triage, fix, merge." },
  { n: "03", title: "A retest for every fix",
    text: "Closure is a failed replay of the original proof. A finding doesn't close on anybody's word — not the client's, and not ours." },
];

const SPACES = [
  { n: "01", title: "One login, every client",
    text: "Your engineers move between client spaces with one seat. Roles and the audit trail stay per space — who ran what, where, stays answerable." },
  { n: "02", title: "A space per client",
    text: "Scope, runs, findings and retests live inside the client's space. Nothing crosses between engagements, and nothing leaks between clients." },
  { n: "03", title: "Invite the client in",
    text: "Their space can be opened to their team, read-only: they watch their own findings close without ever seeing another client's name." },
];

const SEQUENCE = [
  { n: "01", title: "The intro call",
    text: "Thirty minutes, with the founder — not a sales layer. What your clients run, what they get asked for, whether Harch fits. If it doesn't, we say so on that call." },
  { n: "02", title: "The pilot scope",
    text: "One client, one target, in writing: read-only, rate ceilings, stop conditions. The same gates every engagement runs — with your client's name on them." },
  { n: "03", title: "The first client run",
    text: "We run it with you: your team in the console, ours behind it. The findings land in your client's space with the proof attached, and your engineers see the loop end to end." },
  { n: "04", title: "Steady state",
    text: "The cadence holds — runs triggered by deploys, every fix closed by a retest. Whichever model you picked, resell, co-sell or managed, it runs without our hand-holding." },
];

const FAQ = [
  { q: "What does it cost?",
    a: "There is no self-serve pricing yet, and we won't invent a number for the sake of a partner page. Pilot terms — yours and your clients' — are scoped directly with the founder: your feedback and your clients' runs, our attention, no lock-in. When there is a rate card worth publishing, it will be published." },
  { q: "When does the program open?",
    a: "With the pilot cohort, early 2027. Until then there is no partner portal and no self-serve sign-up. Early partners get founder-level attention — a small cohort means your first client run gets engineering time, not a ticket number." },
  { q: "Do we need security engineers on staff?",
    a: "No — but someone has to read the output. Findings arrive with reproduction steps, plain-words impact and a suggested fix, so a client's backend engineer can act alone; judgment about what to fix first still belongs to a person. If you sell security today, you already have that person." },
  { q: "What can't Harch do yet?",
    a: "Plenty, said plainly. The core attack loop is in the lab; the delivery surfaces — editors, trackers, the MCP server — are designed and tracked, not live. Accredited audits stay with accredited firms. And we will not turn a partner's client into a logo, a testimonial or a number on this or any other page." },
];

/* ------------------------------------------------------ page-local pieces -- */

/* the evidence card — one finding as the client's engineer receives it:
   what it is, how it reproduces, how to fix it, what closes it. Chantier
   186: the fix line is one click from the clipboard. */
function EvidenceCard() {
  return (
    <Reveal delay={140} className="max-w-2xl">
      <div className="border border-nline bg-night rounded-[3px] overflow-hidden font-mono">
        <div className="flex items-center gap-1.5 px-3 py-2 border-b border-nline">
          <i className="w-2 h-2 rounded-full bg-nline-2" aria-hidden="true" />
          <i className="w-2 h-2 rounded-full bg-nline-2" aria-hidden="true" />
          <i className="w-2 h-2 rounded-full bg-nline-2" aria-hidden="true" />
          <span className="ml-2 text-[0.625rem] text-cream-3">
            finding <span className="text-cream">F-001</span> — as the client&apos;s engineer receives it
          </span>
          <span className="ml-auto shrink-0">
            <CopyChip value="scope the lookup by orgId — src/api/orders.ts:41, one line" label="copy the fix" />
          </span>
        </div>
        <div className="px-4 py-4 text-[0.75rem] sm:text-[0.8125rem] leading-[2.2]">
          <p className="flex flex-wrap items-baseline gap-x-3">
            <span className="text-cream-3 w-14 shrink-0 uppercase text-[0.625rem] tracking-[0.1em]">what</span>
            <span className="text-cream">IDOR /api/v1/orders/:id</span>
            <span className="text-cream-2">any tenant reads any tenant&apos;s order</span>
          </p>
          <p className="flex flex-wrap items-baseline gap-x-3">
            <span className="text-cream-3 w-14 shrink-0 uppercase text-[0.625rem] tracking-[0.1em]">proof</span>
            <span className="text-cream-2">
              GET /api/v1/orders/1043 → <span className="text-err-n">200 OK</span> (session B, not the owner)
            </span>
          </p>
          <p className="flex flex-wrap items-baseline gap-x-3">
            <span className="text-cream-3 w-14 shrink-0 uppercase text-[0.625rem] tracking-[0.1em]">fix</span>
            <span className="text-cream-2">scope the lookup by orgId — src/api/orders.ts:41, one line</span>
          </p>
          <p className="flex flex-wrap items-baseline gap-x-3">
            <span className="text-cream-3 w-14 shrink-0 uppercase text-[0.625rem] tracking-[0.1em]">retest</span>
            <span className="text-cream-2">
              replayed after the fix — owner <span className="text-ok-n">200</span>, stranger{" "}
              <span className="text-ok-n">403</span> → <span className="text-cream">closed</span>
            </span>
          </p>
        </div>
      </div>
      <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
        Illustrative — Meridian is a fictional target
      </p>
    </Reveal>
  );
}

/* the spaces panel — one partner login, three client spaces, nothing crossing */
function SpacesPanel() {
  const rows = [
    { client: "meridian", scope: "web-app pentest", note: "05 findings · 02 closed by retest", state: "retests closing", tone: "ok" as const },
    { client: "harbor-health", scope: "cloud map — read-only", note: "12 paths · ranked by reach", state: "paths open", tone: "high" as const },
    { client: "northbeam", scope: "continuous pr review", note: "03 findings · 1 merge held", state: "merge held", tone: "critical" as const },
  ];
  return (
    <Reveal delay={120}>
      <div className="panel overflow-hidden">
        <div className="flex flex-wrap items-center justify-between gap-x-4 gap-y-1 px-5 py-3.5 border-b border-hairline bg-paper-2/60">
          <p className="font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-2">
            your team — one login <span className="text-ink-3">· ops@yourfirm</span>
          </p>
          <span className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">03 client spaces</span>
        </div>
        {rows.map((r, i) => (
          <div
            key={r.client}
            data-fx-host
            className={`relative flex flex-wrap items-center justify-between gap-x-4 gap-y-2 px-5 py-4 cursor-default ${i > 0 ? "border-t border-hairline" : ""}`}
          >
            <div className="min-w-0">
              {/* chantier 186 — the client names resolve from glyphs under
                  the pointer; the fictional names stay fictional */}
              <p className="font-mono text-[0.8125rem] text-ink truncate">
                <Scramble text={r.client} trigger="hover" duration={420} />
              </p>
              <p className="font-mono text-[0.625rem] tracking-[0.08em] uppercase text-ink-3 mt-1">{r.scope}</p>
            </div>
            <div className="flex flex-wrap items-center gap-3">
              <span className="font-mono text-[0.625rem] text-ink-2">{r.note}</span>
              <Chip tone={r.tone} className="shrink-0">{r.state}</Chip>
            </div>
          </div>
        ))}
        <div className="px-5 py-3.5 border-t border-hairline bg-paper-2/60">
          <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
            scope, runs, findings and retests live inside each space — nothing crosses
          </p>
        </div>
      </div>
      <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
        Illustrative — the client names are fictional
      </p>
    </Reveal>
  );
}

/* the FAQ — the FaqBlock's grammar and JSON-LD, with this page's own
   heading ("Questions partners ask. Answered plainly.") and the faqJsonLd
   helper from lib/seo for the structured data; chantier 186 swaps the
   static details list for the measured Accordion, copy untouched */
function FaqSection() {
  const ld = faqJsonLd("/partner", FAQ);
  return (
    <section id="sec-questions" data-rail-section="the questions" className="bg-paper hairline-b">
      {ld && (
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
      )}
      <div className="container-h py-16 lg:py-20">
        <div className="grid lg:grid-cols-[1fr_1.6fr] gap-10">
          <Reveal>
            <p className="kicker mb-5">Questions partners ask</p>
            <h2 className="display-3">
              Answered plainly.
            </h2>
          </Reveal>
          {/* chantier 186 — the measured Accordion in place of the static
              details list; the copy and the schema are untouched */}
          <Reveal delay={100}>
            <Accordion items={FAQ} tone="paper" />
          </Reveal>
        </div>
      </div>
    </section>
  );
}

/* The closing band — the shared ClosingCta's grammar (pixel band, scatter
   field, centered display, mono pilot line), page-local because this page's
   closing CTA is pointed at the walkthrough (/demo), not /demo. */
function ClosingCta() {
  return (
    <>
      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />
      <section className="night bg-night relative overflow-hidden">
        <ScatterField tone="night" />
        <div className="container-h py-20 lg:py-28 text-center relative">
          <h2 className="display-2 text-cream max-w-3xl mx-auto">
            <TextSplit text="Talk to our partnerships team." step={70} as="span" className="block" />
            <span className="text-cream-3 block">
              <TextSplit text="The program opens with cohort 01." step={55} delay={280} as="span" />
            </span>
          </h2>
          <p className="mt-5 text-body muted-2 max-w-xl mx-auto">
            Resell it, sell it together, or run it as your service line — tell us which one fits, and we&apos;ll scope the first client together. The conversation starts with the founder, not a form.
          </p>
          <div className="mt-10 flex flex-wrap justify-center gap-4">
            <Magnetic strength={5} scale>
              <Btn href="/demo" dots>Book the walkthrough</Btn>
            </Magnetic>
            <Magnetic strength={4}>
              <Btn href="/products" variant="ghost">See the products</Btn>
            </Magnetic>
          </div>
          {/* chantier 186 — the closing line rotates through its own honest
              clauses; every item is copy this page already states */}
          <p className="mt-8 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">
            Pilot cohort 01 — <Ticker items={["early 2027", "founder-level attention for early partners", "no invented margins", "the capacity is real"]} interval={2400} />
          </p>
        </div>
      </section>
    </>
  );
}

/* ------------------------------------------------------------------ page -- */

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Home", href: "/" },
  { name: "Partner program", href: "/partner" },
]);

export default function PartnerPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      {/* chantier 186 — the fold: the rail id wraps the hero; both CTAs pull
          to the cursor */}
      <section id="sec-fold" data-rail-section="the fold">
        <PageHero
          heroTone="light"
          kicker="Partner program — for MSPs, MSSPs and resellers"
          title="Bring Harch"
          titleAccent="to your clients."
          sub="Resell Harch, sell it together with our team, or run it yourself as a managed service. Every issue Harch reports comes with the steps to reproduce it."
          status={{
            tone: "neutral",
            label: "Opens with cohort 01 — early 2027",
            note: "early partners work directly with the founder",
          }}
          ctas={
            <>
              <Magnetic strength={5} scale>
                <Link href="/demo" className="btn-hero btn-hero-fill">
                  Talk to partnerships
                </Link>
              </Magnetic>
              <Magnetic strength={4}>
                <Link href="/how-it-works" className="btn-hero btn-hero-line">
                  See how it works
                </Link>
              </Magnetic>
            </>
          }
        />
      </section>

      {/* A — three ways to work with us */}
      <section id="sec-ways" data-rail-section="three ways" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Three ways to partner"
            title="Three ways to work with us."
            accent="Pick the one that fits you."
            sub="Resell it, sell it together, or run it yourself — the same engine underneath, and the same standard of proof in every finding your client receives."
          />
          <FeatureGrid items={WAYS} />
          <Reveal delay={140} className="mt-10">
            <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3 max-w-2xl leading-relaxed">
              Partner economics are scoped directly with the founder, per partnership — no rate card, no invented margins, no numbers on this page we can&apos;t defend
            </p>
          </Reveal>
        </div>
      </section>

      {/* B — what partners use Harch for */}
      <section id="sec-demand" data-rail-section="the demand" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The demand you already have"
            title="What partners use Harch for."
            sub="Six client situations MSPs, MSSPs and resellers already carry — and what Harch is being built to hand each one."
          />
          <FeatureGrid items={USES} />
          <Reveal delay={120} className="mt-10">
            <Magnetic strength={4}>
              <Link
                href="/solutions/soc-2"
                className="group inline-flex items-center gap-3 border border-hairline-2 bg-paper-2 rounded-[3px] px-5 py-4 transition-colors hover:border-ink"
              >
                <span className="text-small text-ink-2">
                  <span className="text-ink">The SOC 2 evidence path</span> — how a run becomes auditor-ready evidence
                </span>
                <ArrowRight className="text-ink-3 transition-transform group-hover:translate-x-1 shrink-0" />
              </Link>
            </Magnetic>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* C — security results their team can act on — chantier 186: the
          night band breathes with the estate lattice under the dots */}
      <section id="sec-results" data-rail-section="the results" className="night bg-night bg-dots-night relative overflow-hidden">
        <div aria-hidden="true" className="absolute inset-0">
          <Constellation tone="night" density={14} className="h-full" linkDist={120} />
        </div>
        <div className="container-h py-section relative">
          <SectionHead
            night
            kicker="What you hand their team"
            title="Security results"
            accent="their team can act on."
            sub="Every issue Harch reports comes with the steps to reproduce it. That sentence is the whole pitch — the rows below are what it means in practice."
          />
          {/* chantier 186 — the result rows pin a cream rail under the
              pointer, same station grammar as the method band */}
          <div className="max-w-3xl hairline-t">
            <HoverRows rows={RESULTS} night separated />
          </div>
          <div className="mt-10 relative">
            <EvidenceCard />
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* D — one login, a space per client */}
      <section id="sec-spaces" data-rail-section="the working model" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The working model"
            title="One login for your team,"
            accent="a separate space for each client."
            sub="Your engineers work across every engagement with one seat. Each client gets a space of their own — and nothing crosses."
          />
          <div className="grid lg:grid-cols-[1.05fr_1fr] gap-10 lg:gap-14 items-start">
            <SpacesPanel />
            {/* chantier 186 — the working-model rows read as live stations */}
            <div className="min-w-0">
              <HoverRows rows={SPACES} />
            </div>
          </div>
        </div>
      </section>

      {/* E — from the first call to a signed client */}
      <section id="sec-sequence" data-rail-section="the sequence" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The partnership sequence"
            title="From the first call"
            accent="to a signed client."
            sub="Four stages, no shortcuts — the same gates your clients' engagements run, with your name on the scope."
          />
          {/* chantier 186 — the four stages deal as a pinned plate deck:
              each card sticks below the previous one's tail as you scroll.
              The copy is the rows' own, word for word. */}
          <StickyStack gapClass="space-y-5" className="max-w-3xl">
            {SEQUENCE.map((s) => (
              <div key={s.n} className="atlas-card p-6 md:p-7 flex gap-5 items-start">
                <span className="num-badge flex-none">{s.n}</span>
                <div className="min-w-0">
                  <p className="font-display text-[1.0625rem] text-ink mb-2">{s.title}</p>
                  <p className="text-small muted-2 leading-relaxed max-w-xl">{s.text}</p>
                </div>
              </div>
            ))}
          </StickyStack>
        </div>
      </section>

      <HonestyNote text="The partner program opens with the pilot cohort — early 2027. No partner portal yet, no self-serve sign-up: early partners get founder-level attention, and the capacity is real." />

      <FaqSection />

      <ClosingCta />
    </>
  );
}
