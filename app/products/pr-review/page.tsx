import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureRow,
  FeatureGrid,
  CrossLinker,
  ClosingCta,
  FaqBlock,
} from "@/components/page";
import { Tour, type TourItem } from "@/components/products/tour";
import { HeroPair, Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { PrReview } from "@/components/mocks/pr-review";
import { Terminal } from "@/components/mocks/terminal";
import { PixelBand } from "@/components/fx/pixel-band";
import continuousPentesting from "@/lib/content/articles/continuous-penetration-testing";
import aiPenetrationTesting from "@/lib/content/articles/ai-penetration-testing";
import dependencyConfusion from "@/lib/content/articles/dependency-confusion";
import type { ArticleData } from "@/lib/types";
import { breadcrumbJsonLd } from "@/lib/seo";

/* ============================================================================
   /products/pr-review — every pull request, read like an attacker.
   Hero: the merge gate, drawn — two branch lines, three commits, one checked
   gate the merge waits behind. Then the tour: three stops from the diff to
   the gate. Every mock below is illustrative; Meridian is a fictional target.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Continuous code review",
  description:
    "The same offensive rules that drive Harch's pentests read every pull request — on the exact line, before it merges.",
  alternates: { canonical: "/products/pr-review" },
};

/* ------------------------------------------------------------- content -- */

const HOW = [
  {
    n: "01",
    title: "On open and every push",
    text: "The review re-runs as the branch evolves — findings don't survive stale reviews.",
  },
  {
    n: "02",
    title: "On the exact line",
    text: "Comments point at the line that opens the door, with the why in plain words — not at the file, not at the repo.",
  },
  {
    n: "03",
    title: "Holds the merge",
    text: "Block mode and a required check hold the merge until the finding is fixed or waived with a written reason.",
  },
];

const STEPS = [
  {
    n: "01",
    title: "The comment",
    text: "PR #488, line 41: the invoice lookup is scoped by id alone — any tenant could read any order.",
  },
  {
    n: "02",
    title: "The suggested fix",
    text: "A scoped diff — where: { id, orgId } — your engineer reviews it in seconds.",
  },
  {
    n: "03",
    title: "The gate",
    text: "The check re-runs on the fix. Waivers need a written reason and are visible forever.",
  },
  {
    n: "04",
    title: "The closure",
    text: "When the merge lands, the pentest side re-verifies the same path on the live app.",
  },
];

const DEPS = [
  { n: "01", title: "Typosquats", text: "pdfkitt vs pdfkit — one character between your build and a stranger's code." },
  { n: "02", title: "Install-time scripts", text: "Code that runs before you read it — flagged before the install resolves." },
  { n: "03", title: "Name collisions", text: "Private names nobody claimed publicly — the empty seat a stranger can take." },
];

const TEASERS: { href: string; article: ArticleData }[] = [
  { href: "/resources/continuous-penetration-testing", article: continuousPentesting },
  { href: "/resources/ai-penetration-testing", article: aiPenetrationTesting },
  { href: "/blog/dependency-confusion", article: dependencyConfusion },
];

const FAQ = [
  {
    q: "Which code hosts does review support?",
    a: "The review is designed for GitHub first — pull requests, required checks, the workflow your engineers already live in. Other hosts come as the pilot cohort matures and asks for them. We would rather go deep on one host than shallow on five.",
  },
  {
    q: "Can developers override the gate?",
    a: "Yes — with a written reason, attached to the finding and visible forever. A gate that can't be waived honestly gets disabled quietly; a waiver that leaves a permanent record makes the next person think first.",
  },
  {
    q: "Does it run SAST too?",
    a: "No. Signature SAST compares your code against a library of known patterns and hands you a list of maybes. Harch's rules are offensive — they reason about what a change lets an attacker do, and point at the exact line that opens the door. The two can coexist; they answer different questions.",
  },
];

/* ------------------------------------------ the fold scene — merge gate -- */
/* Chantier 182 — the fold's drawn scene, local to this page: the branch and
   the trunk converge into one checked merge gate; a packet rides the branch
   into the gate. Blue ink on paper (.atlas-svg wires + nodes); the packet
   disappears under prefers-reduced-motion. */
function MergeGateScene() {
  return (
    <svg
      viewBox="0 0 480 300"
      className="atlas-svg absolute inset-0 w-full h-full"
      role="img"
      aria-label="Merge gate illustration: two branch lines converging into a checked merge"
      fill="none"
    >
      {/* main — carries what lands */}
      <path d="M40 220 H 180 C 260 220, 310 204, 348 162" className="wire" />
      {/* the branch — the pull request under review */}
      <path id="merge-gate-branch" d="M40 84 H 180 C 260 84, 310 100, 348 138" className="wire-active" strokeDasharray="5 6" />
      {/* what clears the gate merges */}
      <path d="M374 150 H 440" className="wire-active" strokeDasharray="5 6" />
      {/* the commits — two on the branch, one on main */}
      <circle cx="110" cy="84" r="7" className="node" />
      <circle cx="158" cy="84" r="7" className="node" />
      <circle cx="110" cy="220" r="7" className="node" />
      {/* the gate — checked, holding the merge */}
      <circle cx="360" cy="150" r="13" className="node-active" />
      <path d="M353.5 150 l4.5 4.5 l9 -9" stroke="#fff" strokeWidth="2.2" strokeLinecap="round" fill="none" />
      {/* the packet — the review riding the branch into the gate */}
      <circle r="3" className="packet">
        <animateMotion dur="5s" repeatCount="indefinite">
          <mpath href="#merge-gate-branch" />
        </animateMotion>
      </circle>
      {/* labels */}
      <text x="40" y="60" className="label">the branch — pr #491</text>
      <text x="40" y="248" className="label">main</text>
      <text x="292" y="196" className="label" style={{ fill: "#2244ee" }}>the gate — holds the merge</text>
    </svg>
  );
}

/* ------------------------------------------------- the tour — three stops -- */

const TOUR: TourItem[] = [
  {
    id: "review-pr",
    label: "Every merge, checked",
    h3: "Every merge, checked.",
    blurb:
      "The review is designed to run on open and on every push — the same offensive rules that drive the pentests, pointed at the diff. Findings don't survive stale reviews.",
    explore: "/resources/continuous-penetration-testing",
    chip: "REVIEW — PR #491",
    mock: <PrReview />,
  },
  {
    id: "review-comment",
    label: "The comment on the line",
    h3: "The comment on the line.",
    blurb:
      "Not at the file, not at the repo — at the line that opens the door, with the why in plain words and the fix drafted beside it. Your engineer reviews the suggestion in seconds.",
    explore: "/products/white-box-pentest",
    chip: "REVIEW — LINE COMMENT",
    mock: (
      <Terminal
        title="harch review — meridian/billing #491"
        lines={[
          { t: "cmd", text: "harch review --pr meridian/billing#491" },
          { t: "out", text: "diff parsed — src/routes/invoices.ts · +12 −4" },
          { t: "out", text: "new route traced: getInvoicePdf(req, res) → db.invoice.findUnique" },
          { t: "err", text: "line 42 — invoice fetched by id alone · orgId never checked" },
          { t: "dim", text: "any signed-in tenant can download another tenant's invoice" },
          { t: "ok", text: "comment placed on line 42 · fix drafted · merge held" },
        ]}
      />
    ),
  },
  {
    id: "review-gate",
    label: "Held until fixed",
    h3: "Held until fixed.",
    blurb:
      "The gate re-runs the finding against the staged build. It passes when the wrong tenant gets a 403 — not when someone clicks resolved. Waivers need a written reason and stay visible forever.",
    explore: "/demo",
    chip: "REVIEW — GATE REPLAY",
    mock: (
      <Terminal
        title="harch gate — meridian/billing #491"
        lines={[
          { t: "cmd", text: "harch gate status --pr meridian/billing#491" },
          { t: "err", text: "gate: HOLD — 01 finding open on src/routes/invoices.ts:42" },
          { t: "dim", text: "fix pushed — where: { id: req.params.id, orgId: req.org.id }" },
          { t: "cmd", text: "harch gate replay --pr meridian/billing#491" },
          { t: "out", text: "replaying the finding against the staged build…" },
          { t: "ok", text: "wrong tenant now gets 403 — the check holds" },
          { t: "ok", text: "gate: PASS · merge allowed · waiver: none" },
        ]}
      />
    ),
  },
];

/* ----------------------------------------------------------------- page -- */

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Platform", href: "/products" },
  { name: "Continuous code review", href: "/products/pr-review" },
]);

export default function CodeReviewPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <PageHero
        heroTone="light"
        title="Caught before"
        titleAccent="it merges."
        accentInline
        sub="Every pull request, read as it opens and on each push. Findings land on the line — and the check can hold the merge."
        status={{
          tone: "neutral",
          label: "Planned",
          note: "merge review ships after the attack engine",
        }}
        ctas={<HeroPair />}
        visual={
          /* the fold plate — the merge gate drawn on paper: the drawn scene
             replaces the PR mock at the fold (chantier 182) */
          <div className="media-frame aspect-[16/10] bg-paper-2">
            <MergeGateScene />
          </div>
        }
      />

      {/* the tour — three stops from diff to gate */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The review — diff to gate"
            title="One pull request,"
            accent="held stop by stop."
            sub="Planned once the core loop proves out — the review as it is designed: the diff read like an attacker, the comment on the line, the gate that waits."
          />
          <Reveal className="mb-10 -mt-4">
            <p className="flex flex-wrap items-center gap-3">
              <Chip tone="neutral">Planned — cohort 01</Chip>
              <span className="font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
                every window below illustrates the design — Meridian is a fictional target
              </span>
            </p>
          </Reveal>
          <Tour items={TOUR} />
        </div>
      </section>

      {/* A — how review works */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How review works"
            title="On open. On every push."
            accent="On the exact line."
          />
          <FeatureGrid items={HOW} />
        </div>
      </section>

      {/* B — comment to closure */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="From comment to closure"
            title="A finding,"
            accent="not just a comment."
          />
          <div className="grid lg:grid-cols-[1fr_1.1fr] gap-10 lg:gap-14 items-start">
            <div className="hairline-t">
              {STEPS.map((s) => (
                <div key={s.n} className="hairline-b">
                  <FeatureRow n={s.n} title={s.title} text={s.text} />
                </div>
              ))}
            </div>

            {/* illustrative PR diff */}
            <Reveal delay={120}>
              <div className="night border border-nline bg-night rounded-[3px] overflow-hidden font-mono">
                <div className="flex items-center justify-between gap-4 px-4 py-2.5 border-b border-nline">
                  <p className="text-[0.6875rem] text-cream-3">PR #488 — fix order lookup</p>
                  <p className="text-[0.625rem] text-cream-3">src/api/orders.ts:41</p>
                </div>
                <div className="py-3 text-[0.8125rem] leading-[2]">
                  <p className="px-4 text-cream-3">{"const order = await db.findFirst({"}</p>
                  <p className="px-4 text-err-n bg-err-n/10">- where: {"{ id: req.params.id }"}</p>
                  <p className="px-4 text-ok-n bg-ok-n/10">+ where: {"{ id, orgId: req.org.id }"}</p>
                  <p className="px-4 text-cream-3">{"});"}</p>
                </div>
                <div className="flex flex-wrap items-center gap-3 px-4 py-2.5 border-t border-nline">
                  <Chip tone="proof" dot={false}>✓ harch: re-verified on live app</Chip>
                  <span className="text-[0.625rem] text-cream-3">waiver: none</span>
                </div>
              </div>
              <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                Illustrative — Meridian is a fictional target
              </p>
            </Reveal>
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — dependencies, planned */}
      <section className="night bg-night bg-grid-night hairline-b-0">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Dependencies, planned"
            title="Your coding agents write code too."
            accent="The same rules, applied to what they install."
            sub="Coding agents now install what an LLM suggests. Harch's dependency guard — planned, after merge review — is designed to flag packages that look like near-misses of known names before they ever reach your build."
          />
          <div className="grid md:grid-cols-3 gap-4">
            {DEPS.map((d, i) => (
              <Reveal key={d.n} delay={i * 90}>
                <div className="panel p-6 h-full">
                  <p className="font-mono text-[0.75rem] text-cream-3 mb-3">{d.n}</p>
                  <p className="font-display text-[1.0625rem] text-cream">{d.title}</p>
                  <p className="text-small text-cream-2/85 leading-relaxed mt-2">{d.text}</p>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={280}>
            <p className="mt-8 font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-cream-3">
              Planned, not shipped — the dependency guard is designed; merge review comes first.
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" />

      <CrossLinker current="/products/pr-review" />

      {/* field guides */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <Reveal className="mb-10 max-w-3xl">
            <p className="kicker mb-4">The library</p>
            <h2 className="display-3">
              Read the field guides.
              <br />
              <span className="muted">The method behind the rules.</span>
            </h2>
          </Reveal>
          <div className="grid md:grid-cols-3 gap-4">
            {TEASERS.map((t, i) => (
              <Reveal key={t.href} delay={i * 80}>
                <Link
                  href={t.href}
                  className="group panel p-6 h-full flex flex-col justify-between gap-8 hover:border-hairline-2 transition-colors"
                >
                  <div>
                    <p className="kicker mb-3">{t.article.category}</p>
                    <p className="font-display text-[1.0625rem] text-ink leading-snug">
                      {t.article.title}
                    </p>
                    <p className="text-small muted-2 mt-2.5 leading-relaxed">{t.article.dek}</p>
                  </div>
                  <p className="kicker text-ink-3 group-hover:text-ink transition-colors flex items-center gap-2">
                    {t.article.kind === "guide" ? "Read the guide" : "Read the note"}
                    <ArrowRight className="transition-transform group-hover:translate-x-1" />
                  </p>
                </Link>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <FaqBlock items={FAQ} />

      <ClosingCta
        title="Hold the merge until it's fixed."
        accent="Not in next quarter's audit."
        sub="Pilot cohort 01 opens early 2027 — merge review ships once the attack engine and white-box correlation prove out."
      />
    </>
  );
}
