import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureRow,
  FeatureGrid,
  HonestyNote,
  ClosingCta,
} from "@/components/page";
import { Reveal } from "@/components/reveal";
import { OrbitScene, PathScene } from "@/components/fx/atlas-scenes";
import { PixelBand } from "@/components/fx/pixel-band";
import { breadcrumbJsonLd, faqJsonLd } from "@/lib/seo";
/* chantier 186 — the living layer: both atlas scenes draw themselves in,
   the hero pair leans toward the cursor, the engagement's three truths
   rotate, the pack's note chips resolve from glyphs, the coverage cards
   carry the cursor's warm field, and the FAQ rides the Accordion. The
   hero CTA pair keeps HeroPair's exact classes and copy. */
import { Magnetic } from "@/components/fx/magnetic";
import { Ticker } from "@/components/fx/ticker";
import { DrawIn } from "@/components/fx/draw-in";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { Scramble } from "@/components/fx/scramble";
import { Accordion } from "@/components/fx/accordion";
import { CopyChip } from "@/components/fx/copy";
import { TextSplit } from "@/components/fx/text-split";

/* ============================================================================
   /enterprise — the flagship estate page. Every account and cloud mapped into
   one graph, the paths that cross them validated hop by hop, and the fix
   opened as a draft PR. /solutions/enterprise carries the solutions-frame
   version; this page carries the estate itself.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Harch for Enterprise | One Graph Across Every Account",
  description:
    "Harch is being built to map every account and cloud into one graph, validate the attack paths that cross them, and open the fix. Read-only roles per account, live policy, findings that name the principal — pilot cohort 01 opens early 2027.",
  alternates: { canonical: "/enterprise" },
};

/* --------------------------------------------------------------- data -- */

/* A — what the path window proves */
const PATH_TRUTH = [
  {
    n: "01",
    title: "No dashboard sees it whole",
    text: "Each account renders its own slice; the route lives in the trust between them. The attack path is the one object that spans the boundary — drawn once, end to end.",
  },
  {
    n: "02",
    title: "Proven, not presumed",
    text: "Every hop is walked with the policy that admits it. Reachable-but-unproven stays dashed — visible, ranked lower, never reported as fact.",
  },
  {
    n: "03",
    title: "The cheapest cut",
    text: "The fix names the principal and the one policy line to change. Cut there and the path dies — the retest replays the whole route after the merge.",
  },
];

/* B — the engagement sequence */
const STEPS = [
  {
    n: "01",
    title: "Recon",
    text: "Read-only roles attach — one scoped role per account, nothing shared. The inventory is drawn from what is deployed and what policy says, not from interviews or diagrams that aged out two acquisitions ago.",
  },
  {
    n: "02",
    title: "Path mapping",
    text: "The trust map assembles: role assumptions, trust relationships, network edges — ranked by what they reach. The choke points surface here, before anything is exploited.",
  },
  {
    n: "03",
    title: "Exploit validation",
    text: "Candidate paths are walked hop by hop. A path only counts when every edge reproduces; what is merely reachable stays dashed, on the record and unforgotten.",
  },
  {
    n: "04",
    title: "Draft PR + report",
    text: "The cheapest cut opens as a draft pull request beside the report — the one policy line that breaks the most paths. The retest replays the route after your team merges it.",
  },
];

/* C — the document pack, produced by the run */
const DOCS = [
  {
    n: "01",
    name: "Scope document",
    note: "signed before the first probe",
    text: "Named accounts, named systems, named owners — what is in, what is out, and the stop conditions. The run cannot exceed it; scope drift is a stop condition.",
  },
  {
    n: "02",
    name: "Methodology document",
    note: "ships beside the report",
    text: "How the agents enumerate, walk and validate — the same document the report cites, so an auditor can check the work instead of trusting the summary.",
  },
  {
    n: "03",
    name: "The report",
    note: "ranked by verified reach",
    text: "Each finding with its reproduction, the account and principal it crosses, the policy that admits it, and the scoped fix — written to be read, not filed.",
  },
  {
    n: "04",
    name: "Attestation letter",
    note: "signed, dated, scoped",
    text: "What was tested, over what window, with what result. It attests to the work performed — never to a certification Harch does not hold.",
  },
  {
    n: "05",
    name: "Retest status",
    note: "live, as of the last run",
    text: "The ledger behind every finding: fixed, still open, came back. The state of the estate as of the last run — not a claim about it.",
  },
];

/* D — the four commitments multi-cloud coverage is built around */
const REQUIREMENTS = [
  {
    n: "01",
    title: "One scoped role per account",
    text: "Read-only, least privilege, nothing shared across accounts or teams. The graph is drawn without a skeleton key — if a role could change the estate, Harch does not hold it.",
  },
  {
    n: "02",
    title: "Live policy, not interviews",
    text: "The trust map is read from the policy engines as they run today. What someone remembers about the 2021 migration is not evidence; what the account admits is.",
  },
  {
    n: "03",
    title: "Findings that name names",
    text: "Every finding carries the account, the principal and the policy statement that admits it. No \u201creview your IAM posture\u201d — the sentence to change, quoted.",
  },
  {
    n: "04",
    title: "Methodology beside the report",
    text: "The report never travels alone. The methodology document ships with it, so an auditor — or a competing vendor — can check the work instead of trusting the logo.",
  },
];

/* the questions teams running many accounts ask first */
const FAQ = [
  {
    q: "Do you need write access to any of our accounts?",
    a: "No — and the architecture has no place to put it. Each account gets one scoped read-only role, and nothing is shared between them. Fixes land as draft pull requests in your repositories; your teams review and merge. The graph is drawn by reading policy, not by changing it.",
  },
  {
    q: "We run AWS, GCP and Azure. Does one graph really span all three?",
    a: "That is the design — paths validated across provider boundaries, not three per-cloud reports stapled together. The honest status: the estate graph is being built, and multi-account depth is the most demanding thing Harch will do. It is proven on smaller scopes first; cohort 01 opens early 2027, and estate-scale engagements follow the core loop proven there.",
  },
  {
    q: "Who in our organization sees the findings?",
    a: "The same report reads for the platform team and the CISO: findings name the account, the principal and the policy that admits them, each with its reproduction and scoped fix. A team can act on its own slice without a translator — and the retest ledger keeps everyone honest about what actually closed.",
  },
  {
    q: "What does an estate engagement cost?",
    a: "There is no public price list, and we will not invent a number for a procurement template. Pilot terms are scoped directly with the founder — your estate's shape sets the scope, the scope sets the terms, and nothing is signed before you have seen the document pack.",
  },
];

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Home", href: "/" },
  { name: "Enterprise", href: "/enterprise" },
]);

/* --------------------------------------------- the pack, as clean cards -- */

type DocRow = { n: string; name: string; note: string; text: string };

/* The procurement pack as a plain atlas-card list — five documents, one
   glance, no window chrome (chantier 185: the night window is retired; the
   deliverables stay, honestly labeled). */
function DocPack({ docs }: { docs: DocRow[] }) {
  return (
    <div className="grid gap-4 min-w-0">
      {docs.map((d) => (
        /* chantier 186 — the card is the scramble host: the note chip
            resolves from glyphs when the pointer visits the document */
        <div key={d.n} data-fx-host className="atlas-card flex flex-col sm:flex-row sm:items-start gap-4 p-5 md:p-6 min-w-0">
          <span className="num-badge shrink-0">{d.n}</span>
          <div className="min-w-0 flex-1">
            <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1 min-w-0">
              <p className="font-display text-[1.0625rem] text-cream">{d.name}</p>
              <span className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
                <Scramble text={d.note} trigger="hover" duration={420} />
              </span>
            </div>
            <p className="mt-1.5 text-small text-cream-2/85 leading-relaxed">{d.text}</p>
          </div>
        </div>
      ))}
      <p className="pt-1 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3/70">
        the pack attests to work performed — it is not a certification, and never claims to be one
      </p>
    </div>
  );
}

/* ------------------------------------------------- the FAQ, in context -- */
/* Page-local for the same reason as /government: the section title is the
   page's own. DOM mirrors FaqBlock; the FAQPage schema comes from lib/seo.
   Chantier 186: the rows ride the measured Accordion, the heading rises
   word by word, and the read-only rule is a live copy chip. */
function EntFaq({ items }: { items: { q: string; a: string }[] }) {
  const ld = faqJsonLd("/enterprise", items);
  return (
    <section id="sec-ent-answers" data-rail-section="the answers" className="bg-paper hairline-b">
      {ld ? (
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
      ) : null}
      <div className="container-h py-16 lg:py-20">
        <div className="grid lg:grid-cols-[1fr_1.6fr] gap-10">
          <Reveal>
            <p className="kicker mb-5">Questions from teams running many accounts</p>
            <h2 className="display-3">
              <TextSplit text="Before you attach the first role." step={50} as="span" />
            </h2>
            <p className="mt-5 text-small muted-2 leading-relaxed max-w-sm">
              Access, multi-cloud reality, who reads what, and what it costs — answered plainly.
              Where the answer is not yet, it says not yet.
            </p>
            <div className="mt-6">
              <CopyChip
                value="Each account gets one scoped read-only role, and nothing is shared between them."
                label="copy the rule"
              />
            </div>
          </Reveal>
          <Reveal delay={100}>
            <Accordion items={items} tone="paper" />
          </Reveal>
        </div>
      </div>
    </section>
  );
}

/* --------------------------------------------------------------- page -- */

export default function EnterprisePage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <PageHero
        title="Nobody can draw"
        titleAccent="the estate anymore."
        sub="Harch maps every account and cloud into one graph, validates the paths that cross them, and opens the fix."
        status={{
          tone: "neutral",
          label: "Pre-pilot — the estate graph is being built",
          note: "multi-account engagements follow cohort 01, opening early 2027",
        }}
        ctas={
          /* chantier 186 — HeroPair's exact classes and copy, each CTA now
              magnetic (the shared pair stays untouched for other pages) */
          <>
            <Magnetic strength={5} scale>
              <Link href="/demo" className="btn-hero btn-hero-fill">Request access</Link>
            </Magnetic>
            <Magnetic strength={4}>
              <Link href="/compare" className="btn-hero btn-hero-line">Compare the ways</Link>
            </Magnetic>
          </>
        }
        visual={
          /* the fold plate — the estate as the agents see it, drawn:
             specialist roles orbiting the signal, read-only (chantier 183 —
             the estate window died with the rest of the fake product UI);
             chantier 186: the orbit draws itself in, stroke by stroke */
          <div className="media-frame aspect-[16/10] bg-paper-2">
            <DrawIn dur={1600}>
              <OrbitScene className="absolute inset-0 w-full h-full" />
            </DrawIn>
          </div>
        }
      />

      {/* the night hero exits through the page divider into the light body */}
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* A — the path that crosses the boundary */}
      <section id="sec-ent-path" data-rail-section="the path" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Multi-account attack paths"
            title="The path crosses"
            accent="the cloud boundary."
            sub="The finding that matters is rarely inside any one account. It is the route that hops them: a build account trusted by production, a role that trusts too much, a customer data store in a third account on another cloud. No per-account dashboard shows it whole — the graph does."
          />
          <Reveal delay={140} className="min-w-0">
            <div className="media-frame aspect-[16/10] bg-paper-2 max-w-5xl mx-auto">
              <DrawIn dur={1600}>
                <PathScene className="absolute inset-0 w-full h-full" />
              </DrawIn>
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — the route an attacker would take, drawn: a packet rides it end to end
            </p>
          </Reveal>
          <div className="mt-14">
            <FeatureGrid items={PATH_TRUTH} />
          </div>
        </div>
      </section>

      {/* B — the engagement sequence */}
      <section id="sec-ent-sequence" data-rail-section="the sequence" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The engagement"
            title="How an estate engagement runs."
            accent="From the read-only attach to the draft PR."
            sub="The sequence as it is being designed — four movements, no shortcuts between them. Enterprise scale changes the size of the graph, never the order of the steps."
          />
          <div className="hairline-t">
            {STEPS.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
          <Reveal delay={160}>
            {/* chantier 186 — the three truths the sequence holds, rotating
                (each item is the line's own verbatim clause) */}
            <p className="mt-6 inline-flex flex-wrap items-center gap-x-2 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              <span className="text-ink-2">the engagement —</span>{" "}
              <span className="text-ink">
                <Ticker
                  items={[
                    "one scoped read-only role per account",
                    "every hop verified",
                    "the sequence does not change for scale",
                  ]}
                  interval={2300}
                />
              </span>
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — the pack procurement asks for */}
      <section id="sec-ent-pack" data-rail-section="the pack" className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="The paper trail"
            title="The pack procurement"
            accent="asks for."
            sub="An estate engagement lands as documents procurement can file and an auditor can follow. Harch is being built to produce the whole pack from the run itself — never from a writer's memory of it."
          />
          <Reveal delay={140} className="min-w-0">
            <DocPack docs={DOCS} />
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the pack as cohort-01 engagements will produce it
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* D — what coverage requires */}
      <section id="sec-ent-coverage" data-rail-section="coverage" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Coverage requirements"
            title="What multi-cloud, multi-team"
            accent="coverage requires."
            sub="Four commitments the architecture is built around — the difference between an estate map and five dashboards stapled together."
          />
          <SpotlightGrid className="grid md:grid-cols-2 gap-5 items-stretch">
            {REQUIREMENTS.map((r, i) => (
              <Reveal key={r.n} delay={i * 80} className="h-full">
                <SpotCard className="panel p-6 h-full flex flex-col gap-3">
                  <p className="font-mono text-[0.75rem] text-ink-3">{r.n}</p>
                  <p className="font-display text-[1.0625rem] text-ink">{r.title}</p>
                  <p className="text-small muted-2 leading-relaxed">{r.text}</p>
                </SpotCard>
              </Reveal>
            ))}
          </SpotlightGrid>
        </div>
      </section>

      <HonestyNote text="No certifications appendix and no named-logo wall today — when Harch holds either, you will read it here the same day." />

      <EntFaq items={FAQ} />

      <ClosingCta
        title="Draw the estate again."
        accent="One graph. Every account. Proof attached."
        sub="Tell us how many accounts, clouds and acquisitions deep you are. The conversation starts with one account, one written scope — and a map you can argue with."
        secondary={{ label: "Read the sample report", href: "/products/pentest" }}
      />
    </>
  );
}
