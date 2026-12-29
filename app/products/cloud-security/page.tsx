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
import { PathScene, MergeScene } from "@/components/fx/atlas-scenes";
import { PhotoFrame } from "@/components/fx/photo";
import { PixelBand } from "@/components/fx/pixel-band";
import cloudAttackPaths from "@/lib/content/articles/cloud-attack-path-analysis";
import choosingAnAiPentestVendor from "@/lib/content/articles/choosing-an-ai-pentesting-platform";
import ssrfTheDoorToYourCloud from "@/lib/content/articles/ssrf-the-door-to-your-cloud";
import type { ArticleData } from "@/lib/types";
import { breadcrumbJsonLd } from "@/lib/seo";

/* ============================================================================
   /products/cloud-security — the paths that reach your data.
   Hero: the estate drawn as routes — the attack-path scene on a paper plate,
   the real sky riding as a small chip. Then the tour: three stops — the
   graph, the ranking, the cut — each carried by a drawn scene or a real
   photograph. No simulated windows, no demo data (chantier 185).
   ========================================================================== */

export const metadata: Metadata = {
  title: "Cloud attack paths",
  description:
    "Cloud accounts connect read-only. Harch joins exposure, identities and permissions into multi-hop attack paths — ranked by what they reach.",
  alternates: { canonical: "/products/cloud-security" },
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

/* the six feeds that converge — the alert sources the graph joins into one
   ranked list (chantier 185: the convergence drawing replaces the window). */
const FEEDS = [
  "exposure",
  "iam",
  "network",
  "workloads",
  "identities",
  "data stores",
] as const;

const TEASERS: { href: string; article: ArticleData }[] = [
  { href: "/resources/cloud-attack-path-analysis", article: cloudAttackPaths },
  { href: "/resources/choosing-an-ai-pentesting-platform", article: choosingAnAiPentestVendor },
  { href: "/blog/ssrf-the-door-to-your-cloud", article: ssrfTheDoorToYourCloud },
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

/* ------------------------------------------------- the tour — three stops -- */

const TOUR: TourItem[] = [
  {
    id: "graph-map",
    label: "One graph",
    h3: "One graph.",
    blurb:
      "Attach one read-only role per account and the estate draws itself: exposure, identities, permissions and trusts, joined from live policy — not interviews. No agents deployed, no write access, ever.",
    explore: "/resources/cloud-attack-path-analysis",
    plate: (
      <div className="media-frame aspect-[16/10] bg-paper">
        <PathScene className="absolute inset-0 w-full h-full" />
      </div>
    ),
  },
  {
    id: "graph-rank",
    label: "Ranked by reach",
    h3: "Ranked by reach.",
    blurb:
      "Alert counts change no decisions. Paths are ranked by what they actually reach — and the ones that pass through a proven finding from a live run move to the top of the queue.",
    explore: "/products/black-box-pentest",
    plate: (
      <PhotoFrame
        src="/media/img/cat-data.jpg"
        alt="Data center roof photograph"
        tint="soft"
        scrim
        className="aspect-[16/10]"
      >
        <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(14,13,11,0.8)]">
          the estate — mapped read-only, ranked by reach
        </p>
      </PhotoFrame>
    ),
  },
  {
    id: "graph-cut",
    label: "Cut at the choke point",
    h3: "Cut at the choke point.",
    blurb:
      "The cheapest cut that kills the route — that's the fix you're handed: an IAM or terraform diff your engineers merge. Harch proposes; you dispose. Nothing is ever applied to your cloud.",
    explore: "/demo",
    plate: (
      <div className="media-frame aspect-[16/10] bg-paper">
        <MergeScene className="absolute inset-0 w-full h-full" />
      </div>
    ),
  },
];

/* ----------------------------------------------------------------- page -- */

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Platform", href: "/products" },
  { name: "Cloud attack paths", href: "/products/cloud-security" },
]);

export default function CloudPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <PageHero
        layout="split"
        title="The paths that reach"
        titleAccent="your data."
        sub="A public bucket means nothing until you know what can reach it. The cloud graph — planned — joins exposure, identities and permissions into ranked, multi-hop routes."
        status={{
          tone: "neutral",
          label: "Planned",
          note: "ships after the core attack loop proves out",
        }}
        ctas={<HeroPair />}
        visual={
          /* the fold plate — the estate as routes, drawn: the ranked path
             lighting up on a paper plate, with the real sky riding as a small
             photographic chip (chantier 182 — the graph mock retired from
             the fold for good; the tour below draws the same estate) */
          <div className="media-frame aspect-[16/10] bg-paper-2">
            <PathScene className="absolute inset-0 w-full h-full" />
          </div>
        }
      />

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
                every plate below illustrates the design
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

          {/* the feeds converge — the graph drawn as routes, the alert sources
              joined into one ranked list (chantier 185: the night window with
              its bar feeds is retired; the convergence stays, in ink) */}
          <Reveal delay={140} className="min-w-0">
            <div className="media-frame aspect-[16/10] bg-paper-2 max-w-5xl mx-auto min-h-[260px]">
              <PathScene className="absolute inset-0 w-full h-full" />
            </div>
            <div className="mt-5 flex flex-wrap items-center justify-center gap-2 min-w-0">
              {FEEDS.map((f) => (
                <span key={f} className="chip chip-neutral">{f}</span>
              ))}
              <span className="font-mono text-[0.75rem] text-ink-3 shrink-0" aria-hidden="true">→</span>
              <span className="chip chip-proof">one list — ranked by reach</span>
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — the alert feeds converge; the paths, not the counters, set the order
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

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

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

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" />

      <CrossLinker current="/products/cloud-security" />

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
