import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureRow,
  CrossLinker,
  ClosingCta,
} from "@/components/page";
import { Tour, type TourItem } from "@/components/products/tour";
import { Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { MergeScene, VerifyScene } from "@/components/fx/atlas-scenes";
import { PhotoFrame } from "@/components/fx/photo";
import { PixelBand } from "@/components/fx/pixel-band";
import { DrawIn } from "@/components/fx/draw-in";
import { Parallax } from "@/components/fx/parallax";
import { HoverVideo } from "@/components/fx/hover-video";
import { FlipCard } from "@/components/fx/flip";
import { CopyChip } from "@/components/fx/copy";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { Scramble } from "@/components/fx/scramble";
import { HoverRail } from "@/components/products/hover-rail";
import { HeroCtas } from "@/components/products/hero-ctas";
import { DiffCompare } from "@/components/products/pr-interactive";
import { ProductsFaq } from "@/components/products/products-faq";
import continuousPentesting from "@/lib/content/articles/continuous-penetration-testing";
import aiPenetrationTesting from "@/lib/content/articles/ai-penetration-testing";
import dependencyConfusion from "@/lib/content/articles/dependency-confusion";
import type { ArticleData } from "@/lib/types";
import { breadcrumbJsonLd } from "@/lib/seo";

/* ============================================================================
   /products/pr-review — every pull request, read like an attacker.
   Hero: the merge gate, drawn — two branch lines, three commits, one checked
   gate the merge waits behind. Then the tour: three stops from the diff to
   the gate — drawn scenes and one real photograph, no simulated windows,
   no demo data (chantier 185).
   Chantier 186 — the page joins the living layer: the fold gate draws
   itself, the illustrative PR diff becomes the seam you drag between the
   finding and the suggested fix, the review beats become a hover rail, the
   dependency threats flip for their examples, the waiver rule becomes a
   copy chip, and the FAQ becomes the accordion. Copy untouched.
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

/* the copy payload is the waiver rule itself — the chip copies the exact
   sentence the gate runs on. Nothing invented. */
const RULE_TEXT = "Waivers need a written reason and are visible forever.";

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
/* Chantier 182 — the fold's drawn scene: the branch and the trunk converge
   into one checked merge gate; a packet rides the branch into the gate.
   Chantier 184 — the SVG moved to components/fx/atlas-scenes.tsx
   (MergeScene) so the how-it-works journey can share it. */

/* ------------------------------------------------- the tour — three stops -- */

const TOUR: TourItem[] = [
  {
    id: "review-pr",
    label: "Every merge, checked",
    h3: "Every merge, checked.",
    blurb:
      "The review is designed to run on open and on every push — the same offensive rules that drive the pentests, pointed at the diff. Findings don't survive stale reviews.",
    explore: "/resources/continuous-penetration-testing",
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
  {
    id: "review-comment",
    label: "The comment on the line",
    h3: "The comment on the line.",
    blurb:
      "Not at the file, not at the repo — at the line that opens the door, with the why in plain words and the fix drafted beside it. Your engineer reviews the suggestion in seconds.",
    explore: "/products/white-box-pentest",
    plate: (
      <PhotoFrame
        src="/media/img/cat-endpoint.jpg"
        alt="An office desk — a user at her laptop, the line under review"
        tint="soft"
        scrim
        className="aspect-[16/10]"
      >
        <p className="absolute left-4 bottom-3.5 z-[3] font-mono text-[0.625rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_8px_rgba(14,13,11,0.8)]">
          the line — held at the merge
        </p>
        {/* the live chip — the keys, waking on hover, floating INSIDE the
            plate on the scroll (chantier 186) */}
        <Parallax speed={16} className="hidden sm:block absolute top-4 right-4 z-[4] w-[130px] lg:w-[150px]">
          <HoverVideo
            src="/media/video/loop-keyboard.mp4"
            poster="/media/video/loop-keyboard-poster.webp"
            caption="live · the line"
            className="!rounded-[10px] aspect-[4/3] w-full !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]"
          />
        </Parallax>
      </PhotoFrame>
    ),
  },
  {
    id: "review-gate",
    label: "Held until fixed",
    h3: "Held until fixed.",
    blurb:
      "The gate re-runs the finding against the staged build. It passes when the wrong tenant gets a 403 — not when someone clicks resolved. Waivers need a written reason and stay visible forever.",
    explore: "/demo",
    plate: (
      <div className="min-w-0">
        <div className="relative media-frame aspect-[16/10] bg-paper">
          <DrawIn dur={1600}>
            <VerifyScene className="absolute inset-0 w-full h-full" />
          </DrawIn>
          <span aria-hidden="true" className="tick tick-tl" />
          <span aria-hidden="true" className="tick tick-br" />
        </div>
        <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
          Illustrative — the replay decides: the owner reads 200, the stranger reads 403
        </p>
      </div>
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
      <section id="sec-fold" data-rail-section="the fold">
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
          ctas={<HeroCtas />}
          visual={
            /* the fold plate — the merge gate drawn on paper: the drawn scene
               replaces the PR mock at the fold (chantier 182); chantier 186 —
               the gate draws itself, stroke by stroke */
            <div className="relative media-frame aspect-[16/10] bg-paper-2">
              <DrawIn dur={1700}>
                <MergeScene className="absolute inset-0 w-full h-full" />
              </DrawIn>
              <span aria-hidden="true" className="tick tick-tl" />
              <span aria-hidden="true" className="tick tick-br" />
            </div>
          }
        />
      </section>

      {/* the tour — three stops from diff to gate */}
      <section id="sec-review" data-rail-section="the review" className="bg-paper-2 hairline-b">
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
                every plate below illustrates the design
              </span>
            </p>
          </Reveal>
          <Tour items={TOUR} />
        </div>
      </section>

      {/* A — how review works */}
      <section id="sec-how" data-rail-section="how it works" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How review works"
            title="On open. On every push."
            accent="On the exact line."
          />
          <HoverRail items={HOW} className="max-w-3xl hairline-t" />
        </div>
      </section>

      {/* B — comment to closure */}
      <section id="sec-closure" data-rail-section="comment to closure" className="bg-paper-2 hairline-b">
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

            {/* illustrative PR diff — the seam you drag between the finding
                and the suggested fix (chantier 186) */}
            <Reveal delay={120} className="min-w-0">
              <DiffCompare />
              <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                Illustrative — the suggested fix, drafted beside the finding
              </p>
              {/* the waiver rule + its live copy chip */}
              <div className="mt-4 flex flex-wrap items-center gap-2.5">
                <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-ink-2">
                  the gate — <span className="text-ink">waivers need a written reason and are visible forever</span>
                </p>
                <CopyChip value={RULE_TEXT} label="copy the rule" />
              </div>
            </Reveal>
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — dependencies, planned — the threats up front, the examples on
          the back */}
      <section id="sec-deps" data-rail-section="dependencies" className="night bg-night bg-grid-night hairline-b-0">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Dependencies, planned"
            title="Your coding agents write code too."
            accent="The same rules, applied to what they install."
            sub="Coding agents now install what an LLM suggests. Harch's dependency guard — planned, after merge review — is designed to flag packages that look like near-misses of known names before they ever reach your build."
          />
          <div className="grid md:grid-cols-3 gap-4 min-w-0">
            {DEPS.map((d, i) => (
              <Reveal key={d.n} delay={i * 90} className="min-w-0">
                <div className="h-[210px] min-w-0">
                  <FlipCard
                    front={
                      <div className="h-full rounded-[16px] border border-nline bg-night-2 p-6 flex flex-col">
                        <p className="font-mono text-[0.75rem] text-cream-3 mb-3">{d.n}</p>
                        <p className="font-display text-[1.0625rem] text-cream">{d.title}</p>
                        <p className="mt-auto self-end font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
                          flip
                        </p>
                      </div>
                    }
                    back={
                      <div className="h-full rounded-[16px] border border-nline p-6">
                        <p className="font-mono text-[0.75rem] text-cream-3 mb-3">{d.n}</p>
                        <p className="font-display text-[1.0625rem] text-cream">{d.title}</p>
                        <p className="text-small text-cream-2/85 leading-relaxed mt-2">{d.text}</p>
                      </div>
                    }
                  />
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

      <section id="sec-cross" data-rail-section="one platform">
        <CrossLinker current="/products/pr-review" />
      </section>

      {/* field guides */}
      <section id="sec-library" data-rail-section="the library" className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <Reveal className="mb-10 max-w-3xl">
            <p className="kicker mb-4">The library</p>
            <h2 className="display-3">
              Read the field guides.
              <br />
              <span className="muted">The method behind the rules.</span>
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
        title="Hold the merge until it's fixed."
        accent="Not in next quarter's audit."
        sub="Pilot cohort 01 opens early 2027 — merge review ships once the attack engine and white-box correlation prove out."
      />
    </>
  );
}
