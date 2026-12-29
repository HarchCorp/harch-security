import type { Metadata } from "next";
import Link from "next/link";
import {
  SectionHead,
  CrossLinker,
  ClosingCta,
} from "@/components/page";
import { Tour, type TourItem } from "@/components/products/tour";
import { Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { PathScene, MergeScene } from "@/components/fx/atlas-scenes";
import { PhotoFrame } from "@/components/fx/photo";
import { PixelBand } from "@/components/fx/pixel-band";
import { DrawIn } from "@/components/fx/draw-in";
import { Parallax } from "@/components/fx/parallax";
import { HoverVideo } from "@/components/fx/hover-video";
import { FlipCard } from "@/components/fx/flip";
import { Marquee } from "@/components/fx/marquee";
import { CopyChip } from "@/components/fx/copy";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { Scramble } from "@/components/fx/scramble";
import { HoverRail } from "@/components/products/hover-rail";
import { CloudHero, EstateCompare } from "@/components/products/cloud-interactive";
import { ProductsFaq } from "@/components/products/products-faq";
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
   Chantier 186 — the page the owner called boring gets the richest treatment:
   the living split hero (word-rise, magnetic CTAs, ticking stops, drawn
   routes, floating server-room loop), the estate seam you drag between the
   alert dump and the ranked route, the feeds as a marquee, the run as a
   hover rail, the coverage cards as flips, the disposal rule as a copy chip,
   and the FAQ as the accordion. Copy untouched.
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
   ranked list (chantier 185: the convergence drawing replaces the window;
   chantier 186: the feeds ride the marquee). */
const FEEDS = [
  "exposure",
  "iam",
  "network",
  "workloads",
  "identities",
  "data stores",
] as const;

/* the copy payload is the disposal rule itself — the chip copies the exact
   sentence the design runs on. Nothing invented. */
const RULE_TEXT = "Harch proposes; you dispose.";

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
      <div className="relative media-frame aspect-[16/10] bg-paper">
        <DrawIn dur={1600}>
          <PathScene className="absolute inset-0 w-full h-full" />
        </DrawIn>
        <span aria-hidden="true" className="tick tick-tl" />
        <span aria-hidden="true" className="tick tick-br" />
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
        {/* the live chip — the datacenter floor, waking on hover, floating
            INSIDE the plate on the scroll (chantier 186) */}
        <Parallax speed={16} className="hidden sm:block absolute top-4 right-4 z-[4] w-[130px] lg:w-[150px]">
          <HoverVideo
            src="/media/video/loop-datacenter.mp4"
            poster="/media/video/loop-datacenter-poster.webp"
            caption="live · the estate"
            className="!rounded-[10px] aspect-[4/3] w-full !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]"
          />
        </Parallax>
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
      <div className="relative media-frame aspect-[16/10] bg-paper">
        <DrawIn dur={1600}>
          <MergeScene className="absolute inset-0 w-full h-full" />
        </DrawIn>
        <span aria-hidden="true" className="tick tick-tl" />
        <span aria-hidden="true" className="tick tick-br" />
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
      <section id="sec-fold" data-rail-section="the fold">
        <CloudHero />
      </section>

      {/* the tour — three stops across the estate */}
      <section id="sec-graph" data-rail-section="the graph" className="bg-paper-2 hairline-b">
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
      <section id="sec-why" data-rail-section="why paths" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Why paths"
            title="Scanners dump alerts."
            accent="Attackers walk routes."
            sub="Thousands of standalone misconfigurations can't tell you what to fix first. A verified path can: cut at the choke point and the whole route dies."
          />

          {/* the estate seam — the convergence you drag: the counters on one
              side, the route on the other (chantier 186 — the seam replaces
              the third PathScene; the route already lives in the fold and the
              tour, the story needed the comparison) */}
          <Reveal delay={140} className="min-w-0">
            <EstateCompare />
          </Reveal>

          {/* the feeds converge — the alert sources ride the marquee into the
              one ranked list */}
          <Reveal delay={200} className="min-w-0">
            <div className="mt-8">
              <Marquee speed={40} gap={20} className="max-w-3xl mx-auto">
                {FEEDS.map((f) => (
                  <span key={f} className="chip chip-neutral flex-none">{f}</span>
                ))}
              </Marquee>
              <p className="mt-4 flex flex-wrap items-center justify-center gap-2 min-w-0">
                <span className="font-mono text-[0.75rem] text-ink-3 shrink-0" aria-hidden="true">→</span>
                <span className="chip chip-proof">one list — ranked by reach</span>
              </p>
            </div>
          </Reveal>

          {/* the disposal rule + its live copy chip */}
          <Reveal delay={260}>
            <div className="mt-8 flex flex-wrap items-center justify-center gap-2.5">
              <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-ink-2">
                the rule — <span className="text-ink">Harch proposes; you dispose</span>
              </p>
              <CopyChip value={RULE_TEXT} label="copy the rule" />
            </div>
          </Reveal>

          <Reveal delay={300}>
            <p className="mt-6 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — the alert feeds converge; the paths, not the counters, set the order
            </p>
          </Reveal>
        </div>
      </section>

      {/* B — how a run works */}
      <section id="sec-run" data-rail-section="the run" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How a run works"
            title="From a read-only role"
            accent="to a merged fix."
          />
          <HoverRail items={STEPS} className="max-w-3xl hairline-t" />
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — coverage — the guarantees up front, the proof on the back */}
      <section id="sec-coverage" data-rail-section="coverage" className="night bg-night bg-grid-night hairline-b-0">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Coverage — planned scope"
            title="AWS, Azure, GCP and Kubernetes."
            accent="One graph."
            sub="Designed to map all four into a single graph, so paths that cross providers stop at your border, not at a vendor's."
          />
          <div className="grid md:grid-cols-3 gap-4 min-w-0">
            {COVERAGE.map((c, i) => (
              <Reveal key={c.n} delay={i * 90} className="min-w-0">
                <div className="h-[210px] min-w-0">
                  <FlipCard
                    front={
                      <div className="h-full rounded-[16px] border border-nline bg-night-2 p-5 md:p-6 flex flex-col gap-3">
                        <p className="font-mono text-[0.75rem] text-cream-3">{c.n}</p>
                        <p className="font-display text-[1.0625rem] text-cream leading-snug">{c.title}</p>
                        <p className="mt-auto self-end font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
                          flip
                        </p>
                      </div>
                    }
                    back={
                      <div className="h-full rounded-[16px] border border-nline p-5 md:p-6">
                        <p className="font-mono text-[0.75rem] text-cream-3">{c.n}</p>
                        <p className="mt-2 font-display text-[1.0625rem] text-cream leading-snug">{c.title}</p>
                        <p className="mt-2 text-small text-cream-2/85 leading-relaxed">{c.text}</p>
                      </div>
                    }
                  />
                </div>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" />

      <section id="sec-cross" data-rail-section="one platform">
        <CrossLinker current="/products/cloud-security" />
      </section>

      {/* field guides */}
      <section id="sec-library" data-rail-section="the library" className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <Reveal className="mb-10 max-w-3xl">
            <p className="kicker mb-4">The library</p>
            <h2 className="display-3">
              Read the field guides.
              <br />
              <span className="muted">The routes, in depth.</span>
            </h2>
          </Reveal>
          <SpotlightGrid className="grid md:grid-cols-3 gap-4 min-w-0">
            {TEASERS.map((t, i) => (
              <Reveal key={t.href} delay={i * 80} className="min-w-0">
                <SpotCard className="h-full min-w-0">
                  <Link
                    href={t.href}
                    className="group panel p-6 h-full flex flex-col justify-between gap-8 hover:border-hairline-2 transition-colors"
                  >
                    <div>
                      <p className="kicker mb-3">{t.article.category}</p>
                      <p className="font-display text-[1.0625rem] text-ink leading-snug">
                        <Scramble text={t.article.title} trigger="hover" duration={520} />
                      </p>
                      <p className="text-small muted-2 mt-2.5 leading-relaxed">{t.article.dek}</p>
                    </div>
                    <p className="kicker text-ink-3 group-hover:text-ink transition-colors flex items-center gap-2">
                      {t.article.kind === "guide" ? "Read the guide" : "Read the note"}
                      <ArrowRight className="transition-transform group-hover:translate-x-1" />
                    </p>
                  </Link>
                </SpotCard>
              </Reveal>
            ))}
          </SpotlightGrid>
        </div>
      </section>

      <ProductsFaq items={FAQ} id="sec-questions" railLabel="the questions" />

      <ClosingCta
        title="Draw the estate again."
        accent="Read-only. No agents deployed."
        sub="The cloud graph is planned — it ships after the core attack loop proves out with the pilot cohort."
      />
    </>
  );
}
