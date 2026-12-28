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
import { PhotoFrame } from "@/components/fx/photo";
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
  { name: "For healthcare", href: "/solutions/healthcare" },
]);

/* ------------------------------------------------------------------ page -- */

export default function HealthcarePage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <PageHero
        paired
        kicker="Solutions — for healthcare"
        title="PHI sits four hops"
        titleAccent="from your portal."
        sub="Harch maps portal to database, proves which hop actually reaches patient data, and shows the one fix that severs it."
        status={{
          tone: "neutral",
          label: "Pre-pilot — cohort 01",
          note: "reachability proven without copying records",
        }}
        ctas={<HeroPair primary="Request access" primaryHref="/demo" />}
        visual={<RouteCard />}
      />

      {/* A — the scenario: which route actually arrives */}
      <section className="bg-paper hairline-b">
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
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* B — the route, mapped and proven */}
      <section className="night bg-night bg-dots-night">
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
              <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(11,16,36,0.8)]">
                healthcare, on the ground · walked read-only
              </p>
            </PhotoFrame>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — reachability proven without copying records · photography, credited in the media ledger
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* C — how the engagement runs */}
      <PathSection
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
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The report is the deliverable"
            title="A map your engineers can act on,"
            accent="and your security review can file."
            sub="Not a scorecard — a route map with proof at every hop: what was walked, what reproduced, what was dropped, and the one cut that severs the most paths."
          />
          <FeatureGrid items={REPORT} />
        </div>
      </section>

      {/* E — where PHI actually becomes reachable */}
      <section className="bg-paper hairline-b">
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

      <FaqBlock items={FAQ} />

      <ClosingCta
        title="Know which paths reach patient records."
        sub="Tell us about the portal, the services behind it, and the analytics copy. Cohort 01 opens early 2027 — the first maps are drawn with founding-team attention."
        secondary={{ label: "Read the sample report", href: "/products/pentest" }}
      />
    </>
  );
}
