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
import { PathScene } from "@/components/fx/atlas-scenes";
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
  title: { absolute: "Banking Cloud Security & Pentesting | Harch" },
  description:
    "For bank security teams answering an examiner's evidence list: Harch is being built to find the control gap, prove it end to end, and file the finding in the control language your examiner reads.",
  alternates: { canonical: "/solutions/banks" },
};

/* ------------------------------------------------------------------ data -- */

const SCENARIO = [
  {
    n: "01",
    title: "The role that trusts too much",
    text: "A deployment role in the cloud console, assumable by a workload that also faces the internet. Nobody granted it on purpose — it accreted, sprint by sprint. The access register says least privilege; the live policy says otherwise.",
  },
  {
    n: "02",
    title: "The chain, not the hop",
    text: "No single misconfiguration clears a wire. The finding is the chain: console trust into a service token into a payment path — each hop unremarkable alone, together a route from the open web to the money.",
  },
  {
    n: "03",
    title: "The gap an evidence list reads",
    text: "The control says access is reviewed and restricted. The estate says a role nobody owns still chains to a payment service. That distance — the control as written versus the control as deployed — is the gap, and it is provable.",
  },
];

const CONTROL_MAP = [
  {
    proven: "A console role assumable from an internet-facing workload, chained to a payment path — replayed hop by hop",
    control: "Privileged access is limited to what each role requires — as deployed, not as documented",
  },
  {
    proven: "A request pair reading another owner's object — both responses recorded, both accepted",
    control: "Access to payment data is restricted to authorized users and verified per request",
  },
  {
    proven: "The retest replays the path after the fix merges — the chain returns nothing",
    control: "Remediation is verified before findings close — evidence of re-review on file",
  },
];

const BUNDLE = [
  {
    n: "01",
    title: "The report",
    text: "Findings with their reproductions, the ranked paths, and the severity reasoning on record — written once, readable by both audiences.",
  },
  {
    n: "02",
    title: "The methodology",
    text: "Scope and sequence in writing: what was tested, in what order, with what access — agreed before the run and unchanged after it.",
  },
  {
    n: "03",
    title: "The retest trail",
    text: "A finding closes when the fix holds on replay. Fixed, came back, dropped — the history stays, walkable without a meeting.",
  },
];

const ESTATE = [
  {
    n: "01",
    title: "The policy says least privilege",
    text: "The run reads the live IAM policy, enumerates who can assume what, and follows the trust relationships — the estate's version of the control, not the PDF's.",
  },
  {
    n: "02",
    title: "The review says recertified",
    text: "Recertified on paper; on the estate, a role nobody owns still reaches a payment path. Ownership gaps surface as paths, evidence attached.",
  },
  {
    n: "03",
    title: "The diagram says segmented",
    text: "The run tries the boundary instead of trusting it: east-west routes, shared trust, the path that crosses the segment without asking. Segmentation is a claim until it is walked.",
  },
];

const FAQ = [
  {
    q: "Will this satisfy our examiner?",
    a: "Not by itself, and we will not claim otherwise. Harch is being built to produce technical evidence — reproduced findings, ranked paths, retest history. Whether that evidence satisfies a given examination is your compliance program's determination, made with the people who read it. What evidence does that adjectives cannot: it survives the follow-up question.",
  },
  {
    q: "Does the run touch payment systems?",
    a: "Read-only, by construction. The run walks paths and replays requests inside a written scope — it never initiates or settles a real transaction. Anything that would move money is validated to the point of proof and stopped; the finding is the reachable wire, not a cleared one.",
  },
  {
    q: "When can a bank actually start?",
    a: "Cohort 01 opens early 2027 and is deliberately small. The sequence does not change for a regulated estate — scope in writing, read-only roles, proof or drop — but bank environments are the most demanding place to prove the engine, so they follow the first cohort rather than lead it. If your timeline cannot wait, we will say so.",
  },
];

const RELATED = [
  { href: "/products/cloud-security", label: "Cloud attack paths" },
  { href: "/products/pentest", label: "The pentest" },
  { href: "/solutions/enterprise", label: "For enterprise" },
];

const EVIDENCE_ROWS = [
  { ask: "Access to payment systems is restricted and reviewed", artifact: "the ranked path report + the role's live policy" },
  { ask: "Findings are remediated and the fix is verified", artifact: "each finding + its closed retest" },
  { ask: "Changes to payment paths follow approval", artifact: "the draft PR + the retest that proves it" },
];

/* -------------------------------------------------- page-local components -- */

/* The hero card — the evidence list as Harch is being built to answer it:
   every request on the letter points at an artifact, not an adjective. */
function EvidenceCard() {
  return (
    <div className="rounded-[6px] border border-hairline-2 bg-white overflow-hidden text-ink shadow-[var(--sh-card)]">
      <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-hairline">
        <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink">The evidence list</p>
        <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">illustrative</p>
      </div>
      <div className="px-4 py-4 flex flex-col">
        {EVIDENCE_ROWS.map((r, i) => (
          <div key={r.ask} className={i > 0 ? "pt-3.5 mt-3.5 border-t border-hairline" : ""}>
            <p className="text-[0.8125rem] leading-snug text-ink">{r.ask}</p>
            <p className="mt-1.5 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">
              <span className="text-ink-2">→</span> answered by {r.artifact}
            </p>
          </div>
        ))}
        <p className="mt-4 pt-3.5 border-t border-hairline text-[0.75rem] leading-relaxed text-ink-2">
          Every line an artifact — none an adjective.
        </p>
      </div>
      <p className="px-4 py-2.5 border-t border-hairline bg-paper-2/60 font-mono text-[0.5625rem] tracking-[0.06em] text-ink-3">
        Illustrative — the evidence grammar Harch is being built to file. Cohort 01 opens early 2027.
      </p>
    </div>
  );
}

/* One finding, two translations: the proof an engineer reads, the control
   row a control owner files. */
function ControlMap() {
  return (
    <Reveal delay={120}>
      <div className="border border-hairline-2 rounded-[4px] bg-white overflow-hidden">
        {CONTROL_MAP.map((r, i) => (
          <div
            key={r.proven}
            className={`grid sm:grid-cols-2 gap-4 sm:gap-0 px-4 sm:px-6 py-5 ${i > 0 ? "border-t border-hairline" : ""}`}
          >
            <div className="sm:pr-8">
              <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3 mb-1.5">
                What the run proved
              </p>
              <p className="text-[0.8125rem] leading-relaxed text-ink-2">{r.proven}</p>
            </div>
            <div className="sm:border-l border-hairline sm:pl-8">
              <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3 mb-1.5">
                The control row it answers
              </p>
              <p className="text-[0.8125rem] leading-relaxed text-ink">{r.control}</p>
            </div>
          </div>
        ))}
      </div>
      <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        Illustrative — one finding, two translations. The same object your engineer reads and your examiner files.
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

/* Chantier 186-B — the gap, side by side: the control as written versus the
   control as deployed, as two typographic plates and one seam you drag. Every
   word is copy this page already carries. */
function WrittenPlate() {
  return (
    <div className="absolute inset-0 bg-paper-3 p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">the control as written</span>
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-err-n/70 shrink-0">the gap</span>
      </div>
      <div className="mt-3 space-y-2.5">
        {["the policy says least privilege", "the review says recertified", "the diagram says segmented"].map((line) => (
          <div key={line} className="flex items-center gap-3 min-w-0">
            <span className="flex-none h-3.5 w-3.5 rounded-[2px] border border-ink/30" aria-hidden="true" />
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-3 truncate">{line}</span>
          </div>
        ))}
      </div>
      <div className="mt-4 space-y-2">
        {[80, 64].map((w, i) => (
          <div key={i} className="h-2 rounded-sm bg-ink/10" style={{ width: `${w}%` }} />
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        reviewed and restricted — as documented
      </p>
    </div>
  );
}

function DeployedPlate() {
  return (
    <div className="absolute inset-0 bg-paper p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2">the control as deployed</span>
        <span className="inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ok shrink-0">
          <span className="inline-block h-1.5 w-1.5 rounded-full bg-ok" /> provable
        </span>
      </div>
      <div className="mt-2 space-y-2.5">
        {[
          "the run reads the live IAM policy",
          "a role nobody owns still reaches a payment path",
          "the path that crosses the segment without asking",
        ].map((line, i) => (
          <div key={i} className="flex items-center gap-3 min-w-0">
            <span className="font-mono text-[0.5625rem] text-ink-3">0{i + 1}</span>
            <div className="h-2.5 rounded-sm bg-ink shrink-0" style={{ width: `${[58, 74, 46][i]}%` }} />
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-2 truncate">{line}</span>
          </div>
        ))}
      </div>
      <div className="mt-4 grid grid-cols-3 gap-2.5">
        {["recon", "path mapping", "retest"].map((t) => (
          <div key={t} className="rounded-md border border-hairline bg-paper-2 px-3 py-2.5 flex items-center gap-2">
            <svg width="11" height="11" viewBox="0 0 16 16" fill="none" aria-hidden="true">
              <path d="M3 8.4 6.2 11.6 13 4.8" stroke="var(--color-ink)" strokeWidth="2" strokeLinecap="round" />
            </svg>
            <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-2 truncate">{t}</span>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        live policy, running roles, the path that exists this week
      </p>
    </div>
  );
}

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Solutions", href: "/solutions" },
  { name: "For banks", href: "/solutions/banks" },
]);

/* ------------------------------------------------------------------ page -- */
export default function BanksPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <SolutionsHero
        id="sec-hero"
        railLabel="the fold"
        kicker="Solutions — for banks"
        title="The examiner's evidence list arrived."
        titleAccent="Answer it with findings, not adjectives."
        sub="Harch finds the control gap, proves it, and files the evidence the way your examiner reads it."
        status={{
          label: "Pre-pilot — cohort 01",
          note: "read-only by design; evidence, not assurances",
        }}
        primary={{ label: "Request access", href: "/demo" }}
        truth={{
          prefix: "the run —",
          items: ["finds the control gap", "proves it", "files the evidence the way your examiner reads it"],
        }}
        tiltMax={3}
        tiltGlare={false}
        visual={<EvidenceCard />}
      />

      {/* A — the scenario: an over-permissioned console role chained to a payment path */}
      <section id="sec-scenario" data-rail-section="the scenario" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The scenario"
            title="From console to cleared wire."
            accent="One over-permissioned role is all it takes."
            sub="A console role nobody remembers requesting, a trust relationship nobody documented, and a payment path that has to stay open. Harch is being built to chain them the way an attacker would — then prove the chain."
          />
          <div className="hairline-t">
            {SCENARIO.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* B — the scenario, proven: the path drawn, the choke point, the draft PR */}
      <section id="sec-proof" data-rail-section="the chain, drawn" className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="From console to cleared wire — the proof"
            title="The chain, drawn hop by hop."
            accent="And cut at the choke point."
            sub="The scenario as the run draws it: the proven path carried end to end, the weak link and the choke point marked, and the retest that replays the whole route after the fix merges."
          />
          <Reveal delay={140} className="min-w-0">
            <div className="relative max-w-5xl mx-auto">
              <div className="media-frame aspect-[16/10] bg-paper">
                <DrawIn dur={1800} className="absolute inset-0">
                  <PathScene className="absolute inset-0 w-full h-full" />
                </DrawIn>
              </div>
              {/* the live chip — the estate the run walks, drifting INSIDE the
                  plate on its own parallax (chantier 186-B) */}
              <Parallax speed={14} className="hidden sm:block absolute bottom-5 right-5 z-[4] w-[124px] lg:w-[140px]">
                <HoverVideo
                  src="/media/video/loop-serverroom.mp4"
                  poster="/media/video/loop-serverroom-poster.webp"
                  caption="live · the estate as deployed"
                  className="aspect-[4/3] !rounded-[10px] !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]"
                />
              </Parallax>
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the route, drawn: a packet rides it end to end, and only the hops that reproduce count
            </p>
          </Reveal>
          {/* the rule, carried as a live copy chip (chantier 186-B) */}
          <Reveal delay={260}>
            <div className="mt-5 flex flex-wrap items-center justify-center gap-2.5">
              <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-cream-3">
                the rule — <span className="text-cream">read-only, by construction</span>
              </p>
              <CopyChip value="Read-only, by construction." label="copy the rule" />
            </div>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* C — the finding, in control language */}
      <section id="sec-control" data-rail-section="two translations" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The finding, in control language"
            title="One finding, two translations."
            accent="Your engineer reads the left. Your control owner files the right."
            sub="Harch is being built to land every finding twice: the exploit evidence an engineer needs to verify and fix it, and the control row it undermines — the same object, translated, with no paraphrasing by hand."
          />
          <ControlMap />
        </div>
      </section>

      {/* D — how the assessment runs */}
      <PathSection
        id="sec-sequence"
        railLabel="the assessment"
        eyebrow="The sequence — how the assessment runs"
        title="How the assessment runs,"
        accent="from recon to filed evidence."
        steps={[
          { label: "Recon", sub: "the estate as deployed" },
          { label: "Path mapping", sub: "ranked, multi-hop" },
          { label: "Exploit validation", sub: "reproduce or drop" },
          { label: "Draft PR + report", sub: "the fix, the file" },
        ]}
        foot="Illustrative — the assessment sequence. Read-only by construction; every step authorized in writing."
      />

      {/* E — report and methodology, one bundle */}
      <section id="sec-bundle" data-rail-section="one bundle" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Report and methodology, one bundle"
            title="What was tested, how, and what changed."
            accent="One bundle for two audiences."
            sub="The report your engineers read and the methodology an evidence request asks about ship as one object — the findings, the sequence, the retests, and the candidates that were dropped and why."
          />
          <SpotlightGrid className="grid md:grid-cols-3 gap-x-8 gap-y-10 min-w-0">
            {BUNDLE.map((it, i) => (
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

      {/* F — controls tested against the estate, not the policy document */}
      <section id="sec-estate" data-rail-section="controls vs the estate" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Controls tested against the estate"
            title="The control as deployed,"
            accent="not the control as documented."
            sub="A control that reads well and deploys badly is the standard finding in a bank environment. Harch is being built to test the deployed version — live policy, running roles, the path that exists this week."
          />
          <div className="hairline-t">
            {ESTATE.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
          {/* the estate, answering — the three sentences the rows prove,
              rotating (chantier 186-B) */}
          <Reveal delay={160}>
            <p className="mt-8 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              the estate answers —{" "}
              <span className="text-ink">
                <Ticker
                  items={["the policy says least privilege", "the review says recertified", "the diagram says segmented"]}
                  interval={2300}
                />
              </span>
            </p>
          </Reveal>
          {/* the gap, side by side — the control as written versus the control
              as deployed, one seam you drag (chantier 186-B) */}
          <Reveal delay={140} className="mt-12 min-w-0">
            <p className="max-w-2xl font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-ink-3 leading-relaxed">
              That distance — the control as written versus the control as deployed — is the gap, and it is provable. Drag the seam:
            </p>
            <div className="relative max-w-[54rem] mt-6">
              <BeforeAfter
                before={<WrittenPlate />}
                after={<DeployedPlate />}
                labelBefore="as written"
                labelAfter="as deployed"
                initial={50}
                className="aspect-[16/10] md:aspect-[16/8]"
              />
              <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
                typographic plates — illustrative; the evidence grammar Harch is being built to file
              </p>
            </div>
          </Reveal>
          <RelatedRow />
        </div>
      </section>

      <HonestyNote text="Harch is pre-launch — pilot cohort 01 opens early 2027. No certifications held yet; nothing on this page is a compliance guarantee." />

      <SolutionsFaq id="sec-faq" railLabel="the honest answers" items={FAQ} />

      <section id="sec-close" data-rail-section="the door" className="bg-paper">
        <ClosingCta
          title="Meet the examiner with evidence in hand."
          sub="Tell us about the estate behind the evidence list — accounts, clouds, and the payment path that matters most. The conversation starts now; cohort 01 opens early 2027."
          secondary={{ label: "Read the sample report", href: "/products/pentest" }}
        />
      </section>
    </>
  );
}
