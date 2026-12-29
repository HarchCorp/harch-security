import type { Metadata } from "next";
import Link from "next/link";
import { SectionHead, FeatureRow, HonestyNote } from "@/components/page";
import { Btn, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { OrbitScene, VerifyScene } from "@/components/fx/atlas-scenes";
import { PathSection } from "@/components/solutions/path-section";
import { SolutionsHero } from "@/components/solutions/hero";
import { SolutionsFaq } from "@/components/solutions/faq";
import { PixelBand } from "@/components/fx/pixel-band";
import { ScatterField } from "@/components/fx/scatter-field";
import { DrawIn } from "@/components/fx/draw-in";
import { Ticker } from "@/components/fx/ticker";
import { CopyChip } from "@/components/fx/copy";
import { Scramble } from "@/components/fx/scramble";
import { BeforeAfter } from "@/components/fx/before-after";
import { HoverVideo } from "@/components/fx/hover-video";
import { Parallax } from "@/components/fx/parallax";
import { Magnetic } from "@/components/fx/magnetic";
import { breadcrumbJsonLd } from "@/lib/seo";

/* ============================================================================
   /solutions/soc-2 — security evidence your SOC 2 work can trace.
   The honesty is the page: Harch does not perform SOC 2 audits and is not a
   CPA firm. What is being built is technical evidence — findings, paths,
   retests, dates — that supports the auditor's work instead of replacing it.
   Chantier 183: the fold carries the drawn agents scene, the proof band the
   drawn seal — no ledger mock, no chain mini-screen.
   ========================================================================== */

export const metadata: Metadata = {
  title: "SOC 2 Security Evidence & Pentesting | Harch",
  description:
    "Pentest findings and cloud attack-path evidence, tied to your systems, controls and examination period — technical evidence your SOC 2 work can trace. Harch does not perform audits.",
  alternates: { canonical: "/solutions/soc-2" },
};

/* A — the evidence pipeline, boundary to retest */
const SEQUENCE = [
  {
    n: "01",
    title: "Define the boundary",
    text: "The systems in your system description, drawn from what is actually deployed — endpoints, repos, accounts. A boundary maintained by hand is a boundary an auditor will question.",
  },
  {
    n: "02",
    title: "Collect current evidence",
    text: "Pentest runs and cloud attack-path records, timestamped inside the examination period, each artifact tied to the named system it speaks about.",
  },
  {
    n: "03",
    title: "Map and review",
    text: "Every artifact carries the control question it answers; open gaps are tied to reachable risk — an exception you can explain, not a count you have to defend.",
  },
  {
    n: "04",
    title: "Fix and retest",
    text: "Remediation is verified by replay, and the evidence history shows when each gap opened, every fix attempt, and the retest that closed it. Dates included.",
  },
];

/* B — what a reviewer holds */
const PROOF = [
  {
    n: "01",
    title: "Evidence tied to a control",
    text: "Each artifact answers the question a reviewer actually asks: which system, which control question, which period. No orphan PDFs in a shared drive.",
  },
  {
    n: "02",
    title: "Gaps tied to reachable risk",
    text: "An open finding ranked by what it reaches is an exception with a story. A bare count of open items is a story you have to invent under deadline.",
  },
  {
    n: "03",
    title: "Reproducible findings",
    text: "Request and response, recorded — anyone reviewing can replay the proof without booking time with the engineer who wrote it.",
  },
  {
    n: "04",
    title: "Evidence history",
    text: "The full ledger: when the finding appeared, every fix attempt, the retest that closed it, the commit that reopened it. Nothing closes on a human's word.",
  },
];

/* C — the honest fit: what the audit asks, where technical evidence belongs,
   and where it deliberately stops */
const TABLE = [
  {
    ask: "Penetration testing of the system",
    fit: "Reproduced findings and closed retests across the examination period — request/response pairs, retest ledgers, dates.",
    stops: "Sufficiency is the auditor's judgment. Harch does not opine.",
  },
  {
    ask: "The system boundary and scope",
    fit: "The boundary drawn from live assets — endpoints, repos, accounts — the same picture the testing runs against.",
    stops: "The system description is yours to write and attest.",
  },
  {
    ask: "Detecting and remediating vulnerabilities",
    fit: "Findings with fix and retest history — opened, attempted, closed, reopened — every state dated and replayable.",
    stops: "Sampling and materiality are never our call.",
  },
  {
    ask: "Logical access to systems and data",
    fit: "Cloud attack-path evidence — who can reach what, verified hop by hop, collected read-only.",
    stops: "The controls you operate — process, people, physical — live outside this evidence.",
  },
];

const FAQ = [
  {
    q: "Can Harch certify us SOC 2?",
    a: "No. Harch does not perform SOC 2 audits, does not issue reports, and is not a CPA firm. What Harch is being built to produce is the technical evidence your auditor samples and traces — findings, paths, retests, dates — so the technical half of the review is the easy half.",
  },
  {
    q: "Will our auditor accept this evidence?",
    a: "It is built to be traceable — named systems, dated runs, reproducible findings — but acceptance is always the auditor's call, and practices differ. We would rather you forward the artifacts and ask than promise acceptance no one can guarantee. If your auditor needs something the format does not carry, we want to hear about it.",
  },
  {
    q: "When can we start collecting evidence?",
    a: "Pilot cohort 01 opens early 2027. The evidence pipeline is being built alongside the core attack loop — the boundary, the artifacts and the history are part of the first runs, not a module bolted on later.",
  },
];

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Solutions", href: "/solutions" },
  { name: "SOC 2 evidence", href: "/solutions/soc-2" },
]);

/* Chantier 186-B — a count versus an exception: the bare open-item count you
   have to defend, against the finding ranked by what it reaches, as two
   typographic plates and one seam you drag. Every word is copy this page
   carries. */
function CountPlate() {
  return (
    <div className="absolute inset-0 bg-paper-3 p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">a count you have to defend</span>
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-err-n/70 shrink-0">open items</span>
      </div>
      <div className="mt-3 space-y-2.5">
        {["opened", "attempted", "closed", "reopened"].map((w, i) => (
          <div key={w} className="flex items-center gap-3 min-w-0">
            <div className="h-2.5 rounded-sm bg-ink/15 shrink-0" style={{ width: `${[86, 64, 72, 52][i]}%` }} />
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-3">{w}</span>
          </div>
        ))}
      </div>
      <div className="mt-4 grid grid-cols-2 gap-2.5">
        {Array.from({ length: 4 }).map((_, i) => (
          <div key={i} className="h-10 rounded-md border border-hairline bg-paper-2" />
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        a story you have to invent under deadline
      </p>
    </div>
  );
}

function ExceptionPlate() {
  return (
    <div className="absolute inset-0 bg-paper p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2">an exception you can explain</span>
        <span className="inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ok shrink-0">
          <span className="inline-block h-1.5 w-1.5 rounded-full bg-ok" /> tied to reachable risk
        </span>
      </div>
      <div className="mt-2 space-y-2.5">
        {[
          "an open finding ranked by what it reaches",
          "which system, which control question, which period",
          "every state dated and replayable",
        ].map((line, i) => (
          <div key={i} className="flex items-center gap-3 min-w-0">
            <span className="font-mono text-[0.5625rem] text-ink-3">0{i + 1}</span>
            <div className="h-2.5 rounded-sm bg-ink shrink-0" style={{ width: `${[68, 54, 42][i]}%` }} />
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-2 truncate">{line}</span>
          </div>
        ))}
      </div>
      <div className="mt-4 grid grid-cols-3 gap-2.5">
        {["named systems", "dated runs", "reproducible findings"].map((t) => (
          <div key={t} className="rounded-md border border-hairline bg-paper-2 px-3 py-2.5 flex items-center gap-2">
            <svg width="11" height="11" viewBox="0 0 16 16" fill="none" aria-hidden="true">
              <path d="M3 8.4 6.2 11.6 13 4.8" stroke="var(--color-ink)" strokeWidth="2" strokeLinecap="round" />
            </svg>
            <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-2 truncate">{t}</span>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        findings, paths, retests, dates — nothing closes on a human&apos;s word
      </p>
    </div>
  );
}

/* Closing — the money band, with the walkthrough as the door: the primary
   CTA is "Book a call" → /demo (the session page), per this page's brief. */
function CloseBand({
  title,
  accent,
  sub,
  secondary,
}: {
  title: string;
  accent?: string;
  sub: string;
  secondary: { label: string; href: string };
}) {
  return (
    <>
      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />
      <section id="sec-close" data-rail-section="the door" className="night bg-night relative overflow-hidden">
        <ScatterField tone="night" />
        <div className="container-h py-20 lg:py-28 text-center relative">
          <h2 className="display-2 text-cream max-w-3xl mx-auto">
            {title}
            {accent && (
              <>
                <br />
                <span className="text-cream-3">{accent}</span>
              </>
            )}
          </h2>
          <p className="mt-5 text-body muted-2 max-w-xl mx-auto">{sub}</p>
          <div className="mt-10 flex flex-wrap justify-center gap-4">
            <Magnetic strength={5} scale>
              <Btn href="/demo" dots>Book a call</Btn>
            </Magnetic>
            <Magnetic strength={4}>
              <Btn href={secondary.href} variant="ghost">{secondary.label}</Btn>
            </Magnetic>
          </div>
          <p className="mt-8 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">
            Pilot cohort 01 — early 2027 · read-only by design
          </p>
        </div>
      </section>
    </>
  );
}

export default function SocTwoSolutionPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <SolutionsHero
        id="sec-hero"
        railLabel="the fold"
        kicker="Solutions — SOC 2 evidence"
        title="Security evidence"
        titleAccent="your SOC 2 work can trace."
        sub="Pentest findings and cloud attack-path evidence, tied to your systems, controls and examination period."
        status={{
          label: "Pre-pilot — cohort 01, early 2027",
          note: "technical evidence, not audits — Harch is not a CPA firm",
        }}
        primary={{ label: "Book a call", href: "/demo" }}
        truth={{
          prefix: "traceable to —",
          items: ["a system", "a control question", "a date"],
        }}
        tiltMax={3}
        tiltGlare={false}
        visual={
          /* the fold plate — the runs that collect the evidence, drawn stroke
             by stroke: specialist agents around the signal, read-only */
          <div className="media-frame aspect-[16/10] bg-paper-2">
            <DrawIn dur={1600} className="absolute inset-0">
              <OrbitScene className="absolute inset-0 w-full h-full" />
            </DrawIn>
          </div>
        }
      />

      {/* THE PATH — from system boundary to retested evidence */}
      <PathSection
        id="sec-path"
        railLabel="the path"
        eyebrow="The path — from system boundary to retested evidence"
        title="Evidence that starts at the boundary"
        accent="and ends at a retest, dated."
        steps={[
          { label: "The boundary", sub: "systems in scope" },
          { label: "The evidence", sub: "current, collected" },
          { label: "The mapping", sub: "control by control" },
          { label: "The retest", sub: "verified, dated" },
        ]}
        foot="Illustrative — the evidence sequence. Every artifact stays traceable to a system, a control question and a date."
      />

      {/* A — from system boundary to retested evidence */}
      <section id="sec-pipeline" data-rail-section="the evidence pipeline" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How the evidence pipeline runs"
            title="From system boundary"
            accent="to retested evidence."
            sub="Four steps, on the audit's own clock — the examination period. Evidence collected inside the window, tied to the systems it describes, closed by replay rather than by assertion."
          />
          {/* the pipeline's four beats, rotating (chantier 186-B) */}
          <Reveal delay={80}>
            <p className="-mt-6 mb-4 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              the pipeline —{" "}
              <span className="text-ink">
                <Ticker
                  items={["define the boundary", "collect current evidence", "map and review", "fix and retest"]}
                  interval={2100}
                />
              </span>
            </p>
          </Reveal>
          <div className="max-w-3xl hairline-t">
            {SEQUENCE.map((s) => (
              <div key={s.n} className="hairline-b">
                <FeatureRow n={s.n} title={s.title} text={s.text} />
              </div>
            ))}
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* B — proof a reviewer can follow */}
      <section id="sec-reviewer" data-rail-section="proof a reviewer can follow" className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="What a reviewer holds"
            title="Proof a reviewer can follow."
            sub="Not a binder of screenshots — artifacts a reviewer can open, replay and date-check without a call. Four properties the evidence is being built to keep:"
          />
          <div className="grid md:grid-cols-2 gap-5">
            {PROOF.map((p, i) => (
              <Reveal key={p.n} delay={i * 80}>
                <div className="panel p-6 h-full" data-fx-host="">
                  <p className="font-mono text-[0.75rem] text-cream-3">{p.n}</p>
                  <p className="mt-3 font-display text-[1.0625rem] text-cream">
                    <Scramble text={p.title} trigger="hover" duration={480} />
                  </p>
                  <p className="mt-2 text-small muted-2 leading-relaxed">{p.text}</p>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={200}>
            <p className="mt-12 max-w-2xl font-mono text-[0.75rem] tracking-[0.08em] uppercase text-cream-3">
              One finding, traced end to end — the request, the retest that closes it,
              and the hash that ties the pair:
            </p>
          </Reveal>
          <Reveal delay={260} className="min-w-0">
            <div className="relative mt-5 max-w-5xl mx-auto">
              <div className="media-frame aspect-[16/10] bg-paper">
                <DrawIn dur={1600} className="absolute inset-0">
                  <VerifyScene className="absolute inset-0 w-full h-full" />
                </DrawIn>
              </div>
              {/* the live chip — the evidence being collected read-only,
                  drifting INSIDE the plate on its own parallax (chantier 186-B) */}
              <Parallax speed={14} className="hidden sm:block absolute bottom-5 right-5 z-[4] w-[124px] lg:w-[140px]">
                <HoverVideo
                  src="/media/video/loop-datacenter.mp4"
                  poster="/media/video/loop-datacenter-poster.webp"
                  caption="live · collected read-only"
                  className="aspect-[4/3] !rounded-[10px] !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]"
                />
              </Parallax>
            </div>
          </Reveal>
          <Reveal delay={300}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the pair, sealed and replayable
            </p>
          </Reveal>
          {/* the ledger rule, carried as a live copy chip (chantier 186-B) */}
          <Reveal delay={340}>
            <div className="mt-5 flex flex-wrap items-center justify-center gap-2.5">
              <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-cream-3">
                the rule — <span className="text-cream">nothing closes on a human&apos;s word</span>
              </p>
              <CopyChip value="Nothing closes on a human's word." label="copy the rule" />
            </div>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* C — what auditors ask for, and where this fits */}
      <section id="sec-fit" data-rail-section="the honest fit" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The honest fit"
            title="What auditors ask for,"
            accent="and where this fits."
            sub="A pentest is one input among many. This is where technical evidence fits into SOC 2 work — and, just as deliberately, where it stops."
          />
          <Reveal delay={140}>
            <div className="overflow-x-auto border border-hairline">
              <table className="w-full min-w-[780px] text-left border-collapse">
                <thead>
                  <tr>
                    <th scope="col" className="px-5 py-4 border-b border-hairline font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3 font-normal">
                      What the audit asks
                    </th>
                    <th scope="col" className="px-5 py-4 border-b border-hairline font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink font-normal">
                      Where technical evidence fits
                    </th>
                    <th scope="col" className="px-5 py-4 border-b border-hairline font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3 font-normal">
                      Where it stops
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {TABLE.map((r) => (
                    <tr key={r.ask}>
                      <th scope="row" className="px-5 py-4 border-b border-hairline align-top font-display text-[0.9375rem] text-ink font-normal">
                        {r.ask}
                      </th>
                      <td className="px-5 py-4 border-b border-hairline align-top text-small muted-2 leading-relaxed">
                        {r.fit}
                      </td>
                      <td className="px-5 py-4 border-b border-hairline align-top text-small muted-2 leading-relaxed">
                        {r.stops}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </Reveal>
          {/* a count versus an exception — one seam you drag (chantier 186-B) */}
          <Reveal delay={160} className="mt-12 min-w-0">
            <p className="max-w-2xl font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-ink-3 leading-relaxed">
              An open finding ranked by what it reaches is an exception with a story. Drag the seam:
            </p>
            <div className="relative max-w-[54rem] mt-6">
              <BeforeAfter
                before={<CountPlate />}
                after={<ExceptionPlate />}
                labelBefore="a count"
                labelAfter="an exception"
                initial={50}
                className="aspect-[16/10] md:aspect-[16/8]"
              />
              <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
                typographic plates — illustrative; sufficiency is the auditor&apos;s judgment
              </p>
            </div>
          </Reveal>
          <Reveal delay={200}>
            <p className="mt-6 max-w-3xl text-small muted-2 leading-relaxed">
              Harch does not perform SOC 2 audits, does not issue reports, and is not a CPA firm —
              and no audit-firm partnership is implied anywhere on this site, because none exists.
              The technical evidence supports your auditor&rsquo;s work; it does not replace it.
            </p>
          </Reveal>
          <Reveal delay={240}>
            <p className="mt-8 flex flex-wrap items-center gap-x-3 gap-y-2 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              Where the evidence comes from:
              <Link
                href="/products/web-app-pentesting"
                className="group inline-flex items-center gap-2 text-ink hover:underline underline-offset-4"
              >
                <Scramble text="Web app & API pentesting" trigger="hover" duration={420} />
                <ArrowRight className="transition-transform group-hover:translate-x-1" />
              </Link>
              <span aria-hidden="true">·</span>
              <Link
                href="/products/cloud-security"
                className="group inline-flex items-center gap-2 text-ink hover:underline underline-offset-4"
              >
                <Scramble text="Cloud attack paths" trigger="hover" duration={420} />
                <ArrowRight className="transition-transform group-hover:translate-x-1" />
              </Link>
            </p>
          </Reveal>
        </div>
      </section>

      <HonestyNote text="Harch does not perform SOC 2 audits and is not a CPA firm — this page is about the technical evidence that supports your auditor's work. Pilot cohort 01 opens early 2027." />

      <SolutionsFaq id="sec-faq" railLabel="the honest answers" items={FAQ} />

      <CloseBand
        title="Make the technical evidence"
        accent="easier to review."
        sub="Tell us about the system description you are defending. If the fit is right, cohort 01 starts collecting traceable evidence with your first runs."
        secondary={{ label: "How it works", href: "/how-it-works" }}
      />
    </>
  );
}
