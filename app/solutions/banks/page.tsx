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
import { PathScene } from "@/components/fx/atlas-scenes";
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
  { name: "For banks", href: "/solutions/banks" },
]);

/* ------------------------------------------------------------------ page -- */
export default function BanksPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <PageHero
        paired
        kicker="Solutions — for banks"
        title="The examiner's evidence list arrived."
        titleAccent="Answer it with findings, not adjectives."
        sub="Harch finds the control gap, proves it, and files the evidence the way your examiner reads it."
        status={{
          tone: "neutral",
          label: "Pre-pilot — cohort 01",
          note: "read-only by design; evidence, not assurances",
        }}
        ctas={<HeroPair primary="Request access" primaryHref="/demo" />}
        visual={<EvidenceCard />}
      />

      {/* A — the scenario: an over-permissioned console role chained to a payment path */}
      <section className="bg-paper hairline-b">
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
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="From console to cleared wire — the proof"
            title="The chain, drawn hop by hop."
            accent="And cut at the choke point."
            sub="The scenario as the run draws it: the proven path carried end to end, the weak link and the choke point marked, and the retest that replays the whole route after the fix merges."
          />
          <Reveal delay={140} className="min-w-0">
            <div className="media-frame aspect-[16/10] bg-paper max-w-5xl mx-auto">
              <PathScene className="absolute inset-0 w-full h-full" />
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the route, drawn: a packet rides it end to end, and only the hops that reproduce count
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* C — the finding, in control language */}
      <section className="bg-paper-2 hairline-b">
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
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Report and methodology, one bundle"
            title="What was tested, how, and what changed."
            accent="One bundle for two audiences."
            sub="The report your engineers read and the methodology an evidence request asks about ship as one object — the findings, the sequence, the retests, and the candidates that were dropped and why."
          />
          <FeatureGrid items={BUNDLE} />
        </div>
      </section>

      {/* F — controls tested against the estate, not the policy document */}
      <section className="bg-paper hairline-b">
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
          <RelatedRow />
        </div>
      </section>

      <HonestyNote text="Harch is pre-launch — pilot cohort 01 opens early 2027. No certifications held yet; nothing on this page is a compliance guarantee." />

      <FaqBlock items={FAQ} />

      <ClosingCta
        title="Meet the examiner with evidence in hand."
        sub="Tell us about the estate behind the evidence list — accounts, clouds, and the payment path that matters most. The conversation starts now; cohort 01 opens early 2027."
        secondary={{ label: "Read the sample report", href: "/products/pentest" }}
      />
    </>
  );
}
