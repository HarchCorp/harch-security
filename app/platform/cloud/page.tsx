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
import { Tour, type TourItem } from "@/components/platform/tour";
import { Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { CloudGraph } from "@/components/mocks/cloud-graph";
import { Terminal } from "@/components/mocks/terminal";
import cloudAttackPaths from "@/lib/content/articles/cloud-attack-paths";
import choosingAnAiPentestVendor from "@/lib/content/articles/choosing-an-ai-pentest-vendor";
import ssrfTheDoorToYourCloud from "@/lib/content/articles/ssrf-the-door-to-your-cloud";
import type { ArticleData } from "@/lib/types";

/* ============================================================================
   /platform/cloud — the paths that reach your data.
   Hero: the attack-path graph. Then the tour: three stops — the graph, the
   ranking, the cut. Every mock below is illustrative; Meridian is a fictional
   target.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Cloud attack paths",
  description:
    "Cloud accounts connect read-only. Harch joins exposure, identities and permissions into multi-hop attack paths — ranked by what they reach.",
  alternates: { canonical: "/platform/cloud" },
};

/* ------------------------------------------------------------- content -- */

const STEPS = [
  {
    n: "01",
    title: "Attach a read-only role",
    text: "One scoped role per account. No agents, no write access, ever.",
  },
  {
    n: "02",
    title: "Build the graph",
    text: "Exposure, identities, permissions and trusts — drawn from live policy, not interviews.",
  },
  {
    n: "03",
    title: "Correlate with live findings",
    text: "Paths that pass through a proven finding move to the top.",
  },
  {
    n: "04",
    title: "Cut at the choke point",
    text: "The cheapest cut that kills the route — that's the fix you're handed.",
  },
  {
    n: "05",
    title: "Retest",
    text: "The path is redrawn after every change. Reach decides priority, always.",
  },
];

const COVERAGE = [
  {
    n: "01",
    title: "Proven, not theoretical",
    text: "A path only counts when the hops are verified against live policy.",
  },
  {
    n: "02",
    title: "Choke-point remediation",
    text: "Fix the one hop that kills the route — not fifty alerts.",
  },
  {
    n: "03",
    title: "Fixes engineers can merge",
    text: "IAM and IaC changes as reviewable diffs, tied to the terraform file that declared them.",
  },
];

const TEASERS: { href: string; article: ArticleData }[] = [
  { href: "/guides/cloud-attack-paths", article: cloudAttackPaths },
  { href: "/guides/choosing-an-ai-pentest-vendor", article: choosingAnAiPentestVendor },
  { href: "/writing/ssrf-the-door-to-your-cloud", article: ssrfTheDoorToYourCloud },
];

const FAQ = [
  {
    q: "What access do you need?",
    a: "One read-only role per cloud account — the kind your provider issues for auditors. No agents, no daemons, no write actions, ever. If a run ever wants more than read, that's a bug in Harch, not a requirement of yours.",
  },
  {
    q: "Can Harch make changes to my cloud?",
    a: "Never. The graph is built from live policy; the fixes come back to you as reviewable diffs — IAM statements, terraform — that your engineers merge. Harch proposes; you dispose.",
  },
  {
    q: "When does cloud coverage ship?",
    a: "Planned, not shipping. The cloud graph is designed and comes after the core attack loop proves out with the pilot cohort. The platform status page tracks it honestly — it moves when it's real.",
  },
];

/* ------------------------------------------------------- illustrative svg -- */

const NODES = [
  { x: 0, label: "internet", sub: "unauthenticated", tone: "base" },
  { x: 175, label: "public endpoint", sub: "checkout.meridian.shop", tone: "base" },
  { x: 350, label: "SSRF", sub: "open fetch · checkout-web", tone: "base" },
  { x: 525, label: "instance role", sub: "deploy role", tone: "acid" },
  { x: 700, label: "customer exports", sub: "s3://meridian-exports", tone: "err" },
] as const;

const NODE_W = 140;
const NODE_H = 62;
const NODE_Y = 56;
const MID_Y = NODE_Y + NODE_H / 2;

/* ------------------------------------------------- the tour — three stops -- */

const TOUR: TourItem[] = [
  {
    id: "graph-map",
    label: "One graph",
    h3: "One graph.",
    blurb:
      "Attach one read-only role per account and the estate draws itself: exposure, identities, permissions and trusts, joined from live policy — not interviews. No agents deployed, no write access, ever.",
    explore: "/guides/cloud-attack-paths",
    chip: "CLOUD — ATTACK PATH",
    mock: <CloudGraph />,
  },
  {
    id: "graph-rank",
    label: "Ranked by reach",
    h3: "Ranked by reach.",
    blurb:
      "Alert counts change no decisions. Paths are ranked by what they actually reach — and the ones that pass through a proven finding from a live run move to the top of the queue.",
    explore: "/platform/black-box",
    chip: "CLOUD — RANKED PATHS",
    mock: (
      <Terminal
        title="harch cloud — paths · meridian-prod"
        lines={[
          { t: "cmd", text: "harch cloud paths --rank --account meridian-prod" },
          { t: "out", text: "03 paths reach sensitive data · drawn from live policy" },
          { t: "err", text: "01 · internet → checkout-web → orders-api → deploy-role → exports bucket" },
          { t: "dim", text: "     4 hops · crosses prod and ci · choke point: deploy-role" },
          { t: "out", text: "02 · ci-runner → deploy-role → exports bucket · 3 hops" },
          { t: "dim", text: "03 · internet → api.meridian.shop → orders-db · 3 hops" },
          { t: "ok", text: "ranked by reach — one cut at deploy-role kills 02 of 03" },
        ]}
      />
    ),
  },
  {
    id: "graph-cut",
    label: "Cut at the choke point",
    h3: "Cut at the choke point.",
    blurb:
      "The cheapest cut that kills the route — that's the fix you're handed: an IAM or terraform diff your engineers merge. Harch proposes; you dispose. Nothing is ever applied to your cloud.",
    explore: "/contact",
    chip: "CLOUD — PROPOSED CUT",
    mock: (
      <Terminal
        title="harch cloud — proposed cut · read-only"
        lines={[
          { t: "cmd", text: "harch cloud cut --path 01 --propose" },
          { t: "out", text: "cheapest cut: deploy-role — one hop, kills 02 of 03 paths" },
          { t: "out", text: "propose: scope the role to the ci account · drop the prod trust" },
          { t: "out", text: "terraform/iam_roles.tf · +2 −6 — a diff your engineers merge" },
          { t: "ok", text: "fix drafted, nothing applied — harch never writes to your cloud" },
        ]}
      />
    ),
  },
];

/* ----------------------------------------------------------------- page -- */

export default function CloudPage() {
  return (
    <>
      <PageHero
        kicker="Platform — cloud"
        title="The paths that reach your data."
        titleAccent="Routes, not counters."
        sub="A public bucket means nothing until you know what can reach it. Harch's cloud graph — planned — joins exposure, identities and permissions into ordered, multi-hop routes, ranked by what they actually reach."
        status={{
          tone: "neutral",
          label: "Planned",
          note: "The cloud graph is designed; it ships after the core attack loop proves out.",
        }}
        visual={<CloudGraph />}
      />

      {/* the window — the graph as the console holds it */}

      {/* the tour — three stops across the estate */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The graph — three stops"
            title="The estate, drawn as routes —"
            accent="read-only, ranked, cut."
            sub="Planned after the core attack loop proves out. Three stops through the design: the graph, the ranking, the cut."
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

      {/* A — why paths */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Why paths"
            title="Scanners dump alerts."
            accent="Attackers walk routes."
            sub="Thousands of standalone misconfigurations can't tell you what to fix first. A verified path can: cut at the choke point and the whole route dies."
          />

          {/* illustrative attack path */}
          <Reveal delay={120}>
            <div className="night border border-nline bg-night rounded-[3px] overflow-hidden">
              <div className="flex flex-wrap items-center justify-between gap-3 px-4 py-2.5 border-b border-nline font-mono">
                <p className="text-[0.6875rem] text-cream-3">
                  attack path — internet → customer exports · 4 hops
                </p>
                <Chip tone="proof" dot={false}>✓ verified against live policy</Chip>
              </div>
              <div className="overflow-x-auto">
                <svg
                  viewBox="-16 0 872 148"
                  className="w-full min-w-[720px]"
                  role="img"
                  aria-label="Attack path from internet to customer exports, with the instance role as choke point"
                >
                  {/* connectors */}
                  {NODES.slice(0, -1).map((n) => (
                    <g key={n.x}>
                      <line
                        x1={n.x + NODE_W + 7}
                        y1={MID_Y}
                        x2={n.x + NODE_W + 28}
                        y2={MID_Y}
                        stroke="#4a453d"
                        strokeWidth="1.2"
                      />
                      <path
                        d={`M ${n.x + NODE_W + 23} ${MID_Y - 3.5} L ${n.x + NODE_W + 29} ${MID_Y} L ${n.x + NODE_W + 23} ${MID_Y + 3.5}`}
                        fill="none"
                        stroke="#4a453d"
                        strokeWidth="1.2"
                      />
                    </g>
                  ))}
                  {/* choke point callout */}
                  <line x1={595} y1={34} x2={595} y2={NODE_Y - 3} stroke="#d4f34a" strokeWidth="1" strokeDasharray="3 3" />
                  <text
                    x={595}
                    y={26}
                    textAnchor="middle"
                    fontSize="10"
                    fill="#d4f34a"
                    fontFamily="var(--font-mono)"
                    letterSpacing="0.5"
                  >
                    choke point: instance role
                  </text>
                  {/* nodes */}
                  {NODES.map((n) => (
                    <g key={n.label}>
                      <rect
                        x={n.x}
                        y={NODE_Y}
                        width={NODE_W}
                        height={NODE_H}
                        rx="3"
                        fill="#1b1917"
                        stroke={n.tone === "acid" ? "#d4f34a" : n.tone === "err" ? "#e08585" : "#333028"}
                        strokeWidth={n.tone === "base" ? 1 : 1.4}
                      />
                      <text
                        x={n.x + NODE_W / 2}
                        y={NODE_Y + 28}
                        textAnchor="middle"
                        fontSize="12"
                        fill="#f3f1ec"
                        fontFamily="var(--font-mono)"
                      >
                        {n.label}
                      </text>
                      <text
                        x={n.x + NODE_W / 2}
                        y={NODE_Y + 46}
                        textAnchor="middle"
                        fontSize="8.5"
                        fill="#948e83"
                        fontFamily="var(--font-mono)"
                      >
                        {n.sub}
                      </text>
                    </g>
                  ))}
                </svg>
              </div>
            </div>
            <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — Meridian is a fictional target
            </p>
          </Reveal>
        </div>
      </section>

      {/* B — how a run works */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How a run works"
            title="From a read-only role"
            accent="to a merged fix."
          />
          <div className="max-w-3xl hairline-t">
            {STEPS.map((s) => (
              <div key={s.n} className="hairline-b">
                <FeatureRow n={s.n} title={s.title} text={s.text} />
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* C — coverage */}
      <section className="night bg-night bg-grid-night hairline-b-0">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Coverage — planned scope"
            title="AWS, Azure, GCP and Kubernetes."
            accent="One graph."
            sub="Designed to map all four into a single graph, so paths that cross providers stop at your border, not at a vendor's."
          />
          <FeatureGrid night items={COVERAGE} />
        </div>
      </section>

      <CrossLinker current="/platform/cloud" />

      {/* field guides */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <Reveal className="mb-10 max-w-3xl">
            <p className="kicker mb-4">The library</p>
            <h2 className="display-3">
              Read the field guides.
              <br />
              <span className="muted">The routes, in depth.</span>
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
        title="Draw the estate again."
        accent="Read-only. No agents deployed."
        sub="The cloud graph is planned — it ships after the core attack loop proves out with the pilot cohort."
      />
    </>
  );
}
