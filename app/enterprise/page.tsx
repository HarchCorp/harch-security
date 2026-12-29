import type { Metadata } from "next";
import {
  PageHero,
  SectionHead,
  FeatureRow,
  FeatureGrid,
  HonestyNote,
  ClosingCta,
} from "@/components/page";
import { HeroPair, Chip } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { EstateMap } from "@/components/mocks/estate-map";
import { AttackPath } from "@/components/mocks/attack-path";
import { SessionForm } from "@/components/demo/session-form";
import { Corners } from "@/components/fx/corners";
import { PixelBand } from "@/components/fx/pixel-band";
import { breadcrumbJsonLd, faqJsonLd } from "@/lib/seo";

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

/* ---------------------------------------------------- the pack, as a window -- */

type DocRow = { n: string; name: string; note: string; text: string };

/* The procurement pack rendered as a window: five documents, one glance —
   the same night-panel grammar as the estate map and the retest ledger. */
function DocPack({ docs }: { docs: DocRow[] }) {
  return (
    <div className="night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_40px_90px_-40px_rgba(21,20,18,0.7)]">
      <Corners />
      {/* window header */}
      <div className="flex flex-wrap items-center justify-between gap-3 px-4 sm:px-5 py-3 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-3 truncate">
          <span className="text-cream">meridian</span> — engagement pack{" "}
          <span className="hidden sm:inline">· five documents, produced by the run</span>
        </p>
        <Chip tone="neutral" className="!text-[0.5625rem] !py-0.5 !px-1.5 shrink-0">
          illustrative demo
        </Chip>
      </div>
      {/* the rows — one per document */}
      <div>
        {docs.map((d, i) => (
          <div
            key={d.n}
            className={`grid lg:grid-cols-[3.5rem_13rem_1fr] gap-x-4 gap-y-2 px-4 sm:px-5 py-4 ${i > 0 ? "border-t border-nline" : ""}`}
          >
            <p className="font-mono text-[0.6875rem] text-cream-3 pt-0.5">{d.n}</p>
            <div>
              <p className="font-display text-[1rem] text-cream leading-snug">{d.name}</p>
              <p className="mt-1 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">
                {d.note}
              </p>
            </div>
            <p className="text-[0.8125rem] text-cream-2/85 leading-relaxed">{d.text}</p>
          </div>
        ))}
      </div>
      {/* window footer */}
      <div className="border-t border-nline bg-night px-4 sm:px-5 py-3">
        <p className="font-mono text-[0.5625rem] text-cream-3">
          the pack attests to work performed — it is not a certification, and never claims to be one
        </p>
      </div>
    </div>
  );
}

/* ------------------------------------------------- the FAQ, in context -- */
/* Page-local for the same reason as /government: the section title is the
   page's own. DOM mirrors FaqBlock; the FAQPage schema comes from lib/seo. */
function EntFaq({ items }: { items: { q: string; a: string }[] }) {
  const ld = faqJsonLd("/enterprise", items);
  return (
    <section className="bg-paper hairline-b">
      {ld ? (
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
      ) : null}
      <div className="container-h py-16 lg:py-20">
        <div className="grid lg:grid-cols-[1fr_1.6fr] gap-10">
          <Reveal>
            <p className="kicker mb-5">Questions from teams running many accounts</p>
            <h2 className="display-3">Before you attach the first role.</h2>
            <p className="mt-5 text-small muted-2 leading-relaxed max-w-sm">
              Access, multi-cloud reality, who reads what, and what it costs — answered plainly.
              Where the answer is not yet, it says not yet.
            </p>
          </Reveal>
          <Reveal delay={100}>
            <div className="hairline-t">
              {items.map((f) => (
                <details key={f.q} className="hairline-b group">
                  <summary className="flex items-start justify-between gap-4 cursor-pointer py-5 font-display text-[1.0625rem] text-ink list-none">
                    {f.q}
                    <span className="text-ink-3 transition-transform duration-200 group-open:rotate-45 shrink-0 mt-1" aria-hidden="true">
                      <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                        <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.4" />
                      </svg>
                    </span>
                  </summary>
                  <p className="pb-6 text-small muted-2 leading-relaxed max-w-2xl">{f.a}</p>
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
          <HeroPair primary="Request access" primaryHref="/demo" secondary="Compare the ways" secondaryHref="/compare" />
        }
        visual={<EstateMap />}
      />

      {/* the night hero exits through the page divider into the light body */}
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* A — the path that crosses the boundary */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Multi-account attack paths"
            title="The path crosses"
            accent="the cloud boundary."
            sub="The finding that matters is rarely inside any one account. It is the route that hops them: a build account trusted by production, a role that trusts too much, a customer data store in a third account on another cloud. No per-account dashboard shows it whole — the graph does."
          />
          <Reveal delay={140}>
            <AttackPath />
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — Meridian is a fictional target · the path draws as it scrolls into view
            </p>
          </Reveal>
          <div className="mt-14">
            <FeatureGrid items={PATH_TRUTH} />
          </div>
        </div>
      </section>

      {/* B — the engagement sequence */}
      <section className="bg-paper-2 hairline-b">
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
            <p className="mt-6 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              One scoped read-only role per account · every hop verified · the sequence does not change for scale
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — the pack procurement asks for */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="The paper trail"
            title="The pack procurement"
            accent="asks for."
            sub="An estate engagement lands as documents procurement can file and an auditor can follow. Harch is being built to produce the whole pack from the run itself — never from a writer's memory of it."
          />
          <Reveal delay={140}>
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
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Coverage requirements"
            title="What multi-cloud, multi-team"
            accent="coverage requires."
            sub="Four commitments the architecture is built around — the difference between an estate map and five dashboards stapled together."
          />
          <div className="grid md:grid-cols-2 gap-5">
            {REQUIREMENTS.map((r, i) => (
              <Reveal key={r.n} delay={i * 80}>
                <div className="panel p-6 h-full flex flex-col gap-3">
                  <p className="font-mono text-[0.75rem] text-ink-3">{r.n}</p>
                  <p className="font-display text-[1.0625rem] text-ink">{r.title}</p>
                  <p className="text-small muted-2 leading-relaxed">{r.text}</p>
                </div>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <HonestyNote text="No certifications appendix and no named-logo wall today — when Harch holds either, you will read it here the same day." />

      {/* E — talk to the founder (chantier 193-b). The reference's "Talk to
          the team" grammar — centered display, the four subject chips, the
          form card — in Harch's voice: the person writing the harness answers
          the questions about it. Same SessionForm as /demo, topic "pilot". */}
      <section id="talk" className="bg-dots-paper-dense hairline-b scroll-mt-[90px] relative overflow-hidden">
        <div className="container-h py-section relative">
          <Reveal className="max-w-3xl mx-auto text-center mb-10">
            <p className="kicker mb-5">No sales layer</p>
            <h2 className="display-2">
              Talk to the founder
              <br />
              <span className="muted">that builds Harch.</span>
            </h2>
            <p className="mt-5 text-body muted-2 max-w-2xl mx-auto">
              Estate engagements are scoped by the person writing the harness — the
              conversation is with him, not a qualification gauntlet. Tell us where the
              estate hurts; the reply maps what a pilot would look at first.
            </p>
          </Reveal>
          <Reveal delay={100} className="max-w-2xl mx-auto">
            <SessionForm
              topic="pilot"
              interestAreas={["Cloud exposure", "Web & API pentest", "Identity paths", "Sensitive data"]}
              submitLabel="Send it to the founder"
              targetLabel="The account, app or cloud the pilot should look at first"
            />
          </Reveal>
          <Reveal delay={160}>
            <p className="mt-5 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3 text-center">
              Read-only connection · scope in writing before the first probe · the founder replies himself
            </p>
          </Reveal>
        </div>
      </section>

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
