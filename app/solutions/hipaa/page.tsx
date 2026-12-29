import type { Metadata } from "next";
import Link from "next/link";
import {
  SectionHead,
  FeatureRow,
  HonestyNote,
  ClosingCta,
} from "@/components/page";
import { Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { PathSection } from "@/components/solutions/path-section";
import { SolutionsHero } from "@/components/solutions/hero";
import { SolutionsFaq } from "@/components/solutions/faq";
import { PixelBand } from "@/components/fx/pixel-band";
import { VerifyScene } from "@/components/fx/atlas-scenes";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { DrawIn } from "@/components/fx/draw-in";
import { BeforeAfter } from "@/components/fx/before-after";
import { Ticker } from "@/components/fx/ticker";
import { CopyChip } from "@/components/fx/copy";
import { Scramble } from "@/components/fx/scramble";
import { HoverVideo } from "@/components/fx/hover-video";
import { Parallax } from "@/components/fx/parallax";
import { breadcrumbJsonLd } from "@/lib/seo";

export const metadata: Metadata = {
  title: { absolute: "Cloud & App Security for HIPAA Programs | Harch" },
  description:
    "Harch is being built to test each technical safeguard of the HIPAA Security Rule against the live estate, tie every gap to a verified finding, and assemble technical evidence you can hand the assessor.",
  alternates: { canonical: "/solutions/hipaa" },
};

/* ------------------------------------------------------------------ data -- */

const SAFEGUARDS = [
  {
    safeguard: "Unique user identification",
    test: "Every console role, service identity and shared login that can reach systems holding ePHI — enumerated from live policy, not the access register.",
    note: "one shared role still authenticates workloads with no individual identity",
    fail: true,
  },
  {
    safeguard: "Audit controls",
    test: "The actions the run took — sign-in, reads, path walks — checked against the log stream the estate actually keeps.",
    note: "every action found its log line; citations attached",
    fail: false,
  },
  {
    safeguard: "Integrity",
    test: "The mechanisms that would detect improper modification of ePHI in motion and at rest — on and enforced, or decorative.",
    note: "mechanisms verified present and enforced",
    fail: false,
  },
  {
    safeguard: "Transmission security",
    test: "The routes ePHI actually takes between systems, walked endpoint to endpoint — which hops are guarded and which degrade.",
    note: "guarded end to end on every walked route",
    fail: false,
  },
];

const PACKAGE = [
  {
    n: "01",
    title: "The safeguard inventory",
    text: "Each technical safeguard in scope, the test that addresses it, and the result — mapped before the run, so nothing is reverse-engineered to pass.",
  },
  {
    n: "02",
    title: "The findings, with proof",
    text: "Every gap carries its reproduction: the request, the response, the path. A safeguard row that fails points at the finding that failed it.",
  },
  {
    n: "03",
    title: "The retest trail",
    text: "Fixed findings stay in the record with their retests; a safeguard that passed and later fails surfaces as a regression, not a surprise.",
  },
];

const IN_SCOPE = [
  {
    n: "01",
    title: "Access control",
    text: "Unique user identification, emergency access, automatic logoff, encryption and decryption — tested as deployed: who can actually reach ePHI, and as whom.",
  },
  {
    n: "02",
    title: "Audit controls",
    text: "The mechanisms that record and examine activity in systems holding ePHI — tested by acting, then checking what the log caught.",
  },
  {
    n: "03",
    title: "Integrity",
    text: "The controls meant to detect improper modification of ePHI in motion and at rest — proven present and enforced, not assumed from a settings page.",
  },
  {
    n: "04",
    title: "Transmission security",
    text: "The routes ePHI takes between systems, guarded end to end — the hop-by-hop walk that finds where the guard drops.",
  },
];

const FAQ = [
  {
    q: "Is this a risk analysis?",
    a: "No. A risk analysis is a defined process your program owns, and Harch is not an assessment firm. What Harch is being built to produce is technical evidence — safeguards tested against the estate, gaps tied to reproduced findings — that feeds one. If a vendor offers you the analysis as a side effect of a scan, read the fine print twice.",
  },
  {
    q: "Which safeguards does the evaluation cover?",
    a: "The technical ones: access control, audit controls, integrity, and transmission security — the ones enforced in code, configuration and cloud policy. Administrative and physical safeguards stay with your program. The line is drawn on this page precisely because blurring it is how security marketing works.",
  },
  {
    q: "Will this make us compliant?",
    a: "No, and a tool that promises that is lying to you. Compliance is a determination your program makes with your assessor. What this evaluation gives you is evidence with reproduction attached — the difference between asserting a control works and showing the test that proves it.",
  },
];

const RELATED = [
  { href: "/solutions/healthcare", label: "For healthcare" },
  { href: "/solutions/soc-2", label: "For SOC 2 programs" },
  { href: "/products/pentest", label: "The pentest" },
];

/* -------------------------------------------------- page-local components -- */

/* The hero card — the safeguard strip: four technical safeguards, one
   failing row. The hook the whole page unpacks. */
function SafeguardStrip() {
  return (
    <div className="rounded-[6px] border border-hairline-2 bg-white overflow-hidden text-ink shadow-[var(--sh-card)]">
      <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-hairline">
        <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink">Technical safeguards</p>
        <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">tested, not attested</p>
      </div>
      <div className="px-4 py-4 flex flex-col gap-2">
        {SAFEGUARDS.map((s) => (
          <div
            key={s.safeguard}
            className={`flex items-center justify-between gap-3 border rounded-[3px] px-3 py-2.5 ${
              s.fail ? "border-err/40 bg-err/[0.04]" : "border-hairline bg-paper/50"
            }`}
          >
            <p className={`font-mono text-[0.6875rem] ${s.fail ? "text-ink" : "text-ink-2"}`}>{s.safeguard}</p>
            {s.fail ? <Chip tone="critical">failed</Chip> : <Chip tone="ok">tested</Chip>}
          </div>
        ))}
      </div>
      <p className="px-4 py-2.5 border-t border-hairline bg-paper-2/60 font-mono text-[0.5625rem] tracking-[0.06em] text-ink-3">
        Illustrative — one row failed; the finding that failed it is attached below.
      </p>
    </div>
  );
}

/* The scenario's exhibit — the safeguard table the run fills in: each row
   a technical safeguard, each test run against the estate, one row failing. */
function SafeguardTable() {
  return (
    <Reveal delay={120}>
      <div className="border border-hairline-2 rounded-[4px] bg-white overflow-hidden">
        {SAFEGUARDS.map((s, i) => (
          <div
            key={s.safeguard}
            className={`grid gap-2 sm:gap-5 sm:grid-cols-[1.1fr_2fr_auto] sm:items-start px-4 sm:px-6 py-4 ${
              i > 0 ? "border-t border-hairline" : ""
            } ${s.fail ? "bg-err/[0.04]" : ""}`}
          >
            <p className="font-display text-[0.9375rem] text-ink leading-snug">{s.safeguard}</p>
            <div>
              <p className="text-[0.8125rem] leading-relaxed text-ink-2">{s.test}</p>
              <p className="mt-1.5 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">{s.note}</p>
            </div>
            <div className="sm:justify-self-end">
              {s.fail ? <Chip tone="critical">failed</Chip> : <Chip tone="ok">tested</Chip>}
            </div>
          </div>
        ))}
      </div>
      <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        Illustrative — the safeguard grammar Harch is being built to produce. The failing row carries its finding; the passing rows carry their evidence too.
      </p>
    </Reveal>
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
            <Scramble text={r.label} trigger="hover" duration={420} />
            <ArrowRight className="transition-transform group-hover:translate-x-1" />
          </Link>
        ))}
      </div>
    </Reveal>
  );
}

/* Chantier 186-B — attested versus tested: the settings page a control is
   assumed from, against the estate the safeguards actually run against, as
   two typographic plates and one seam you drag. Every word is copy this page
   carries. */
function AttestedPlate() {
  return (
    <div className="absolute inset-0 bg-paper-3 p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">a settings page</span>
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-err-n/70 shrink-0">assumed</span>
      </div>
      <div className="mt-3 space-y-2.5">
        {["unique user identification", "audit controls", "integrity", "transmission security"].map((line) => (
          <div key={line} className="flex items-center gap-3 min-w-0">
            <span className="flex-none h-3.5 w-3.5 rounded-[2px] border border-ink/30 flex items-center justify-center" aria-hidden="true">
              <svg width="9" height="9" viewBox="0 0 16 16" fill="none">
                <path d="M3 8.4 6.2 11.6 13 4.8" stroke="var(--color-ink-3)" strokeWidth="2.2" strokeLinecap="round" />
              </svg>
            </span>
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-3 truncate">{line}</span>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        on and enforced, or decorative
      </p>
    </div>
  );
}

function TestedPlate() {
  return (
    <div className="absolute inset-0 bg-paper p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2">the estate</span>
        <span className="inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ok shrink-0">
          <span className="inline-block h-1.5 w-1.5 rounded-full bg-ok" /> tested
        </span>
      </div>
      <div className="mt-2 space-y-2">
        {[
          "one shared role still authenticates workloads with no individual identity",
          "every action found its log line; citations attached",
          "mechanisms verified present and enforced",
          "guarded end to end on every walked route",
        ].map((line, i) => (
          <div key={i} className="flex items-center gap-3 min-w-0">
            <span className={`font-mono text-[0.5625rem] ${i === 0 ? "text-err" : "text-ink-3"}`}>0{i + 1}</span>
            <div className={`h-2.5 rounded-sm shrink-0 ${i === 0 ? "bg-err" : "bg-ink"}`} style={{ width: `${[76, 52, 60, 68][i]}%` }} />
            <span className={`font-mono text-[0.5625rem] tracking-[0.06em] truncate ${i === 0 ? "text-err" : "text-ink-2"}`}>{line}</span>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        a safeguard row that fails points at the finding that failed it
      </p>
    </div>
  );
}

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Solutions", href: "/solutions" },
  { name: "For HIPAA programs", href: "/solutions/hipaa" },
]);

/* ------------------------------------------------------------------ page -- */

export default function HipaaPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <SolutionsHero
        id="sec-hero"
        railLabel="the fold"
        kicker="Solutions — for HIPAA programs"
        title="Your auditor asked"
        titleAccent="for a technical evaluation."
        sub="Harch tests each technical safeguard, ties every gap to a verified finding, and assembles evidence you can hand the assessor."
        status={{
          label: "Pre-pilot — cohort 01",
          note: "technical evidence, not an assessment — the line is drawn below",
        }}
        primary={{ label: "Request access", href: "/demo" }}
        truth={{
          prefix: "the technical safeguards —",
          items: ["access control", "audit controls", "integrity", "transmission security"],
        }}
        tiltMax={3}
        tiltGlare={false}
        visual={<SafeguardStrip />}
      />

      {/* A — the scenario: one row failed its test */}
      <section id="sec-scenario" data-rail-section="the scenario" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The scenario"
            title="One row failed its test."
            accent="The safeguard table, run against the estate."
            sub="The Security Rule's technical safeguards read as a table: unique user identification, audit controls, integrity, transmission security. Harch is being built to run each row against the live estate — and to attach a reproduced finding to every row that fails."
          />
          <SafeguardTable />
          {/* attested versus tested — one seam you drag (chantier 186-B) */}
          <Reveal delay={180} className="mt-12 min-w-0">
            <p className="max-w-2xl font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-ink-3 leading-relaxed">
              Tested, not attested — drag the seam between the settings page and the estate:
            </p>
            <div className="relative max-w-[54rem] mt-6">
              <BeforeAfter
                before={<AttestedPlate />}
                after={<TestedPlate />}
                labelBefore="attested"
                labelAfter="tested"
                initial={52}
                className="aspect-[16/10] md:aspect-[16/8]"
              />
              <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
                typographic plates — illustrative; the failing row carries its finding
              </p>
            </div>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* B — every gap, tied to a verified finding */}
      <section id="sec-evidence" data-rail-section="every gap, tied to a finding" className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Every gap, tied to a verified finding"
            title="A failed row without proof is an opinion."
            accent="These carry the request."
            sub="The classes that break technical safeguards — object-level authorization, tenant isolation, privilege escalation and the rest — each tested with the request that reaches it and the verdict the harness recorded. What doesn't reproduce is dropped, not reported."
          />
          <Reveal delay={140} className="min-w-0">
            <div className="relative max-w-5xl mx-auto">
              <div className="media-frame aspect-[16/10] bg-paper">
                <DrawIn dur={1600} className="absolute inset-0">
                  <VerifyScene className="absolute inset-0 w-full h-full" />
                </DrawIn>
              </div>
              {/* the live chip — the pair being sealed, drifting INSIDE the
                  plate on its own parallax (chantier 186-B) */}
              <Parallax speed={14} className="hidden sm:block absolute bottom-5 right-5 z-[4] w-[124px] lg:w-[140px]">
                <HoverVideo
                  src="/media/video/loop-keyboard.mp4"
                  poster="/media/video/loop-keyboard-poster.webp"
                  caption="live · the pair, sealed"
                  className="aspect-[4/3] !rounded-[10px] !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]"
                />
              </Parallax>
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the pair, sealed: request, response, retest, hash · what doesn&apos;t reproduce is dropped, not reported
            </p>
          </Reveal>
          {/* the rule, carried as a live copy chip (chantier 186-B) */}
          <Reveal delay={260}>
            <div className="mt-5 flex flex-wrap items-center justify-center gap-2.5">
              <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-cream-3">
                the rule — <span className="text-cream">what doesn&apos;t reproduce is dropped, not reported</span>
              </p>
              <CopyChip value="What doesn't reproduce is dropped, not reported." label="copy the rule" />
            </div>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* C — how the evaluation runs */}
      <PathSection
        id="sec-sequence"
        railLabel="the evaluation"
        eyebrow="The sequence — how the evaluation runs"
        title="How the evaluation runs,"
        accent="from the rule to the evidence package."
        steps={[
          { label: "The inventory", sub: "safeguards, from the rule" },
          { label: "The tests", sub: "one per safeguard, on the estate" },
          { label: "The findings", sub: "proof attached to every gap" },
          { label: "The package", sub: "assembled for the assessor" },
        ]}
        foot="Illustrative — the evaluation sequence. Technical safeguards only; the scope line is drawn below."
      />

      {/* D — the evidence package, assembled */}
      <section id="sec-package" data-rail-section="the evidence package" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The evidence package, assembled"
            title="What the assessor receives,"
            accent="and what it never claims to be."
            sub="A bundle with a precise shape: the safeguards in scope, the test for each, the findings with their reproductions, the retest history. Technical evidence that feeds a risk analysis — never a stamp on one."
          />
          {/* the package's three objects, rotating (chantier 186-B) */}
          <Reveal delay={80}>
            <p className="-mt-6 mb-10 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              the package —{" "}
              <span className="text-ink">
                <Ticker items={["the safeguard inventory", "the findings, with proof", "the retest trail"]} interval={2200} />
              </span>
            </p>
          </Reveal>
          <SpotlightGrid className="grid md:grid-cols-3 gap-x-8 gap-y-10 min-w-0">
            {PACKAGE.map((it, i) => (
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

      {/* E — safeguards this evidence supports */}
      <section id="sec-scope" data-rail-section="the line, drawn" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Safeguards this evidence supports"
            title="Technical safeguards — and only those."
            accent="The line, drawn on purpose."
            sub="The evidence speaks to the Security Rule's technical safeguards — the ones that live in code, configuration and cloud policy. Administrative and physical safeguards are out of scope, and we won't blur the boundary to make the list look longer."
          />
          <div className="hairline-t">
            {IN_SCOPE.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
          <Reveal delay={200}>
            <p className="mt-8 border border-hairline bg-paper-2 rounded-[3px] px-4 py-3.5 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3 leading-relaxed">
              Out of scope, on purpose — administrative and physical safeguards (workforce policy, facility access,
              device and media controls) belong to your compliance program, not to this run. Harch is not an
              assessment firm, and this page is not legal advice.
            </p>
          </Reveal>
          <RelatedRow />
        </div>
      </section>

      <HonestyNote text="Harch is pre-launch — pilot cohort 01 opens early 2027. Technical evidence only; no compliance outcome is promised or implied." />

      <SolutionsFaq id="sec-faq" railLabel="the honest answers" items={FAQ} />

      <section id="sec-close" data-rail-section="the door" className="bg-paper">
        <ClosingCta
          title="Walk into the evaluation with evidence."
          sub="Tell us which systems hold ePHI and where they run. Cohort 01 opens early 2027 — the first evidence packages are assembled with founding-team attention."
          secondary={{ label: "Read the sample report", href: "/products/pentest" }}
        />
      </section>
    </>
  );
}
