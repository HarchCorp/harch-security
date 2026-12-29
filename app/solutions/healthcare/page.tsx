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
import { PhotoFrame } from "@/components/fx/photo";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { BeforeAfter } from "@/components/fx/before-after";
import { Ticker } from "@/components/fx/ticker";
import { CopyChip } from "@/components/fx/copy";
import { Scramble } from "@/components/fx/scramble";
import { breadcrumbJsonLd } from "@/lib/seo";

export const metadata: Metadata = {
  title: { absolute: "Healthcare Cloud & Application Security | Harch" },
  description:
    "For healthcare teams: Harch is being built to map portal to database, prove which hop actually reaches patient data, and show the one fix that severs the path — read-only, without copying records.",
  alternates: { canonical: "/solutions/healthcare" },
};

/* ------------------------------------------------------------------ data -- */

const SCENARIO = [
  {
    n: "01",
    title: "The portal is the front door, not the story",
    text: "Patients sign in, sessions issue, the portal calls a session service. All fine. The route that matters starts after the door opens.",
  },
  {
    n: "02",
    title: "The internal hop nobody segmented",
    text: "The session service talks to an internal API on a service token — long-lived, broadly trusted, shared across environments. From that token's viewpoint, the analytics store is one call away.",
  },
  {
    n: "03",
    title: "The copy everyone forgot",
    text: "The analytics store holds a replication of records for reporting. It inherits the internal network's trust and none of the portal's controls. When the run walks portal to database, this is the hop that answers.",
  },
];

const REPORT = [
  {
    n: "01",
    title: "The route map",
    text: "Every traced route to patient data, ranked by what each one reaches — the choke point marked, the cheapest cut identified.",
  },
  {
    n: "02",
    title: "The proof per hop",
    text: "Each edge verified by replay: the request, the response, the token that carried it. Nothing on the map is assumed from a diagram.",
  },
  {
    n: "03",
    title: "The severance test",
    text: "The proposed fix, drafted and retested — after the cut, the route that reached records returns nothing. The map redraws on every change.",
  },
];

const PATTERNS = [
  {
    n: "01",
    title: "Patient ID enumeration",
    text: "Sequential record IDs on a portal or API, checked for login but not shaped or randomized. The run walks the sequence the way a scraper would and records how far it gets.",
  },
  {
    n: "02",
    title: "Delegated access gone wide",
    text: "Care-team delegation built for one clinician's panel, granted org-wide by a default nobody revisited. Access meant to be the exception becomes the ambient permission.",
  },
  {
    n: "03",
    title: "Backup exports",
    text: "Nightly exports to a bucket whose policy predates the compliance program. The system of record is locked down; its nightly copy is one misconfiguration from public.",
  },
  {
    n: "04",
    title: "Analytics pipelines",
    text: "The replication that feeds reporting inherits service trust across environments. It is the four-hop story in miniature — and usually the hop with the fewest eyes on it.",
  },
];

const FAQ = [
  {
    q: "Does the run ever touch real patient data?",
    a: "It proves reachability without extraction. When a route reaches records, the run records that the hop landed — the response's existence and shape, never the data inside it. The finding is the reachable path; a copy of the records would be a breach, and the engagement is built never to produce one.",
  },
  {
    q: "We're a vendor, not a provider — does this apply to us?",
    a: "If your platform stores or moves PHI on customers' behalf, the routes are yours: portal to datastore is still your code, your cloud, your copies. The patterns below run the same in B2B healthcare software.",
  },
  {
    q: "How does this relate to our HIPAA program?",
    a: "Harch produces technical evidence — verified routes, reproduced findings — that can feed the program's risk analysis. It is not an assessment, and Harch is not an assessment firm. The HIPAA page in this section draws the line precisely.",
  },
];

const RELATED = [
  { href: "/products/cloud-security", label: "Cloud attack paths" },
  { href: "/products/white-box-pentest", label: "White-box analysis" },
  { href: "/solutions/hipaa", label: "For HIPAA programs" },
];

const HOPS = [
  { name: "patient portal", note: "the front door", phi: false },
  { name: "session service", note: "service token, long-lived", phi: false },
  { name: "internal API", note: "broadly trusted", phi: false },
  { name: "analytics store", note: "the PHI copy", phi: true },
];

/* -------------------------------------------------- page-local components -- */

/* The hero card — the four-hop route as a walk: which hop actually holds
   patient data is the question the whole engagement answers. */
function RouteCard() {
  return (
    <div className="rounded-[6px] border border-hairline-2 bg-white overflow-hidden text-ink shadow-[var(--sh-card)]">
      <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-hairline">
        <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink">Portal to record</p>
        <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">four hops, one question</p>
      </div>
      <div className="px-4 py-4 flex flex-col gap-1.5">
        {HOPS.map((h, i) => (
          <div key={h.name} className="flex items-center gap-2.5 min-w-0">
            <span className="font-mono text-[0.5625rem] text-ink-3 w-4 shrink-0" aria-hidden="true">
              {String(i + 1).padStart(2, "0")}
            </span>
            <span
              className={`font-mono text-[0.6875rem] px-2 py-1 rounded-[2px] border shrink-0 ${
                h.phi ? "text-err border-err/40" : "text-ink-2 border-hairline-2"
              }`}
            >
              {h.name}
            </span>
            <span className="font-mono text-[0.5625rem] text-ink-3 truncate">{h.note}</span>
          </div>
        ))}
        <p className="mt-3 pt-3 border-t border-hairline text-[0.75rem] leading-relaxed text-ink-2">
          The fourth hop holds the copy — and it answers to the internal network, not the portal&apos;s controls.
        </p>
      </div>
      <p className="px-4 py-2.5 border-t border-hairline bg-paper-2/60 font-mono text-[0.5625rem] tracking-[0.06em] text-ink-3">
        Illustrative — which hop actually reaches patient data. Reachability is proven, records are never copied.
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
            <Scramble text={r.label} trigger="hover" duration={420} />
            <ArrowRight className="transition-transform group-hover:translate-x-1" />
          </Link>
        ))}
      </div>
    </Reveal>
  );
}

/* Chantier 186-B — the diagram versus the route: the four clean boxes every
   architecture diagram shows, against the route a request can actually walk,
   as two typographic plates and one seam you drag. Every word is copy this
   page carries (the hop names are the RouteCard's own). */
function DiagramPlate() {
  return (
    <div className="absolute inset-0 bg-paper-3 p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">every architecture diagram</span>
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-err-n/70 shrink-0">four clean boxes</span>
      </div>
      <div className="mt-3 grid grid-cols-2 gap-2.5 flex-none">
        {["patient portal", "session service", "internal API", "analytics store"].map((t) => (
          <div key={t} className="h-12 md:h-14 rounded-md border border-dashed border-ink/25 bg-paper-2 flex items-center justify-center px-3">
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-3 truncate">{t}</span>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        the copy everyone forgot
      </p>
    </div>
  );
}

function RoutePlate() {
  return (
    <div className="absolute inset-0 bg-paper p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2">the route a request can actually walk</span>
        <span className="inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ok shrink-0">
          <span className="inline-block h-1.5 w-1.5 rounded-full bg-ok" /> proven hop by hop
        </span>
      </div>
      <div className="mt-2 space-y-2">
        {HOPS.map((h, i) => (
          <div key={h.name} className="flex items-center gap-3 min-w-0">
            <span className={`font-mono text-[0.5625rem] ${h.phi ? "text-err" : "text-ink-3"}`}>0{i + 1}</span>
            <div className={`h-2.5 rounded-sm shrink-0 ${h.phi ? "bg-err" : "bg-ink"}`} style={{ width: `${[34, 52, 70, 88][i]}%` }} />
            <span className={`font-mono text-[0.5625rem] tracking-[0.06em] truncate ${h.phi ? "text-err" : "text-ink-2"}`}>
              {h.name} · {h.note}
            </span>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        the fourth hop holds the copy — and it answers to the internal network, not the portal&apos;s controls
      </p>
    </div>
  );
}

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Solutions", href: "/solutions" },
  { name: "For healthcare", href: "/solutions/healthcare" },
]);

/* ------------------------------------------------------------------ page -- */

export default function HealthcarePage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <SolutionsHero
        id="sec-hero"
        railLabel="the fold"
        kicker="Solutions — for healthcare"
        title="PHI sits four hops"
        titleAccent="from your portal."
        sub="Harch maps portal to database, proves which hop actually reaches patient data, and shows the one fix that severs it."
        status={{
          label: "Pre-pilot — cohort 01",
          note: "reachability proven without copying records",
        }}
        primary={{ label: "Request access", href: "/demo" }}
        truth={{
          prefix: "the run —",
          items: ["maps portal to database", "proves which hop actually reaches patient data", "shows the one fix that severs it"],
        }}
        tiltMax={3}
        tiltGlare={false}
        visual={<RouteCard />}
      />

      {/* A — the scenario: which route actually arrives */}
      <section id="sec-scenario" data-rail-section="the scenario" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The scenario"
            title="Which route actually arrives."
            accent="Portal, session service, internal API, analytics store."
            sub="Every architecture diagram shows four clean boxes. The question that matters is which route a request can actually walk — and whether the analytics copy of patient data sits behind the same controls as the system of record."
          />
          <div className="hairline-t">
            {SCENARIO.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
          {/* the diagram versus the route — one seam you drag (chantier 186-B).
              The hop names are the RouteCard's own; nothing invented. */}
          <Reveal delay={140} className="mt-12 min-w-0">
            <p className="max-w-2xl font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-ink-3 leading-relaxed">
              Every architecture diagram shows four clean boxes. Drag the seam to the route a request can actually walk:
            </p>
            <div className="relative max-w-[54rem] mt-6">
              <BeforeAfter
                before={<DiagramPlate />}
                after={<RoutePlate />}
                labelBefore="the diagram"
                labelAfter="the route"
                initial={50}
                className="aspect-[16/10] md:aspect-[16/8]"
              />
              <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
                typographic plates — illustrative; reachability proven, records never copied
              </p>
            </div>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* B — the route, mapped and proven */}
      <section id="sec-walked" data-rail-section="mapped & proven" className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Which route actually arrives — mapped"
            title="Drawn from what is deployed."
            accent="Proven hop by hop."
            sub="The engagement walks the estate as it is actually deployed — portal, services, stores — and proves the route read-only, hop by hop. On your estate the labels change; the grammar doesn't."
          />
          <Reveal delay={140} className="min-w-0">
            <PhotoFrame
              src="/media/img/ind-healthcare.jpg"
              alt="Operating room photograph"
              tint="soft"
              scrim
              className="aspect-[16/10] max-w-5xl mx-auto"
            >
              <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(14,13,11,0.8)]">
                healthcare, on the ground · walked read-only
              </p>
            </PhotoFrame>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — reachability proven without copying records · photography, credited in the media ledger
            </p>
          </Reveal>
          {/* the boundary rule, carried as a live copy chip (chantier 186-B) */}
          <Reveal delay={260}>
            <div className="mt-5 flex flex-wrap items-center justify-center gap-2.5">
              <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-cream-3">
                the rule — <span className="text-cream">reachability proven without copying records</span>
              </p>
              <CopyChip value="reachability proven without copying records" label="copy the rule" />
            </div>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* C — how the engagement runs */}
      <PathSection
        id="sec-sequence"
        railLabel="the engagement"
        eyebrow="The sequence — how the engagement runs"
        title="How the engagement runs,"
        accent="mapped, traced, proven, severed."
        steps={[
          { label: "Map", sub: "portal to datastore" },
          { label: "Trace", sub: "every route to records" },
          { label: "Prove", sub: "which hop reaches PHI" },
          { label: "Sever", sub: "the cheapest cut" },
          { label: "Retest", sub: "the path stays dead" },
        ]}
        foot="Illustrative — the engagement sequence. Read-only; reachability is proven without copying records."
      />

      {/* D — the report is the deliverable */}
      <section id="sec-report" data-rail-section="the report" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The report is the deliverable"
            title="A map your engineers can act on,"
            accent="and your security review can file."
            sub="Not a scorecard — a route map with proof at every hop: what was walked, what reproduced, what was dropped, and the one cut that severs the most paths."
          />
          {/* the report's three objects, rotating (chantier 186-B) */}
          <Reveal delay={80}>
            <p className="-mt-6 mb-10 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              the report —{" "}
              <span className="text-ink">
                <Ticker items={["the route map", "the proof per hop", "the severance test"]} interval={2200} />
              </span>
            </p>
          </Reveal>
          <SpotlightGrid className="grid md:grid-cols-3 gap-x-8 gap-y-10 min-w-0">
            {REPORT.map((it, i) => (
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

      {/* E — where PHI actually becomes reachable */}
      <section id="sec-patterns" data-rail-section="where PHI becomes reachable" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Where PHI actually becomes reachable"
            title="Not the breach you imagined."
            accent="The pattern you normalized."
            sub="Patient data rarely leaks through one bug. It leaks through patterns that felt reasonable at the time — and became reachability the day someone walked them."
          />
          <div className="hairline-t">
            {PATTERNS.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
          <RelatedRow />
        </div>
      </section>

      <HonestyNote text="Harch is pre-launch — pilot cohort 01 opens early 2027. Runs prove reachability; they never copy, store, or exfiltrate real patient records." />

      <SolutionsFaq id="sec-faq" railLabel="the honest answers" items={FAQ} />

      <section id="sec-close" data-rail-section="the door" className="bg-paper">
        <ClosingCta
          title="Know which paths reach patient records."
          sub="Tell us about the portal, the services behind it, and the analytics copy. Cohort 01 opens early 2027 — the first maps are drawn with founding-team attention."
          secondary={{ label: "Read the sample report", href: "/products/pentest" }}
        />
      </section>
    </>
  );
}
