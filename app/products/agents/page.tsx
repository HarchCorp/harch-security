import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  CrossLinker,
  ClosingCta,
} from "@/components/page";
import { ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { OrbitScene, MergeScene, VerifyScene } from "@/components/fx/atlas-scenes";
import { Logo } from "@/components/fx/logos";
import { McpOrbit } from "@/components/mocks/mcp-orbit";
import { PixelBand } from "@/components/fx/pixel-band";
import { DrawIn } from "@/components/fx/draw-in";
import { Parallax } from "@/components/fx/parallax";
import { HoverVideo } from "@/components/fx/hover-video";
import { Marquee } from "@/components/fx/marquee";
import { Ticker } from "@/components/fx/ticker";
import { CopyChip } from "@/components/fx/copy";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { Scramble } from "@/components/fx/scramble";
import { Magnetic } from "@/components/fx/magnetic";
import { HoverRail } from "@/components/products/hover-rail";
import { HeroCtas } from "@/components/products/hero-ctas";
import { ProductsFaq } from "@/components/products/products-faq";
import choosingAnAiPentestVendor from "@/lib/content/articles/choosing-an-ai-pentesting-platform";
import continuousPentesting from "@/lib/content/articles/continuous-penetration-testing";
import theOffensiveTurn from "@/lib/content/articles/the-offensive-turn";
import type { ArticleData } from "@/lib/types";
import { breadcrumbJsonLd } from "@/lib/seo";

/* ============================================================================
   /products/agents — findings land where you fix code.
   Chantier 186 — the page joins the living layer: the fold scene draws
   itself, the delivery surfaces ride the marquee, the loop becomes a hover
   rail with a magnetic desk hook, the surfaces tick through the three
   destinations and carry the cursor field, the promise rule becomes a copy
   chip, and the FAQ becomes the accordion. Copy untouched.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Agents & integrations",
  description:
    "Planned last mile: proven findings delivered to your editor, your coding agents and your ticket queue — with the proof attached.",
  alternates: { canonical: "/products/agents" },
};

/* ------------------------------------------------------------- content -- */

/* the surfaces — the tools the delivery layer is designed to reach. The marks
   are the surfaces themselves (simple-icons, CC0), not clients and not a
   claim of live integrations: delivery is planned, honestly labeled. */
const SURFACE_TOOLS: { name: "github" | "vscode" | "gitlab" | "jira" | "slack" | "linear"; label: string }[] = [
  { name: "github", label: "GitHub" },
  { name: "vscode", label: "VS Code" },
  { name: "gitlab", label: "GitLab" },
  { name: "jira", label: "Jira" },
  { name: "slack", label: "Slack" },
  { name: "linear", label: "Linear" },
];

const LOOP = [
  {
    n: "01",
    title: "The finding arrives",
    text: "Proof, path, origin line, suggested diff — one object, complete.",
  },
  {
    n: "02",
    title: "Your coding agent reads it",
    text: "Over MCP, the agent that wrote the code reads the finding and drafts the patch in its own context.",
  },
  {
    n: "03",
    title: "The patch is retested",
    text: "The draft PR opens only when the replayed proof fails. The same standard, applied to the fix.",
  },
];

const SURFACES = [
  {
    n: "01",
    title: "In the editor",
    text: "Findings and suggested diffs inside the tools you code in.",
  },
  {
    n: "02",
    title: "In the terminal",
    text: "A CLI that lists, explains and retests findings without leaving the shell.",
  },
  {
    n: "03",
    title: "In the queue",
    text: "Filed as tickets with the proof attached, routed to the owning team — status synced both ways.",
  },
];

/* the copy payload is the promise itself — the chip copies the exact
   sentence the build order runs on. Nothing invented. */
const RULE_TEXT = "a delivered finding is a promise";

const TEASERS: { href: string; article: ArticleData }[] = [
  { href: "/resources/choosing-an-ai-pentesting-platform", article: choosingAnAiPentestVendor },
  { href: "/resources/continuous-penetration-testing", article: continuousPentesting },
  { href: "/blog/the-offensive-turn", article: theOffensiveTurn },
];

const FAQ = [
  {
    q: "Does Harch support MCP?",
    a: "Yes — planned. Findings are exposed over MCP so the coding agent that wrote the code can read the finding and draft the patch in its own context. The design targets the agents you already use; we make no claims about named vendors until the integration is real and tested against them.",
  },
  {
    q: "Why build this last?",
    a: "Because a delivered finding is a promise. Integrations demo well; proof is what makes them worth having. The core loop comes first — findings that reproduce, with evidence attached — then the surfaces that act on them. Integrations for unproven findings would be theater with better tooling.",
  },
  {
    q: "Which ticket trackers?",
    a: "Designed generic first — a ticket is a title, a body, a severity and an owner, and the proof attaches the same way wherever it lands. Named trackers come as the pilot cohort asks for them, and the platform status page will say so when they do.",
  },
];

/* ----------------------------------------------------------------- page -- */

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Platform", href: "/products" },
  { name: "Agents & integrations", href: "/products/agents" },
]);

export default function AgentsPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <section id="sec-fold" data-rail-section="the fold">
        <PageHero
          heroTone="light"
          title="Findings land"
          titleAccent="where you fix code."
          sub="A finding proven and pasted into a ticket is a finding half-served. The delivery layer — the pipeline's planned last mile — hands findings to the tools that act on them."
          status={{
            tone: "neutral",
            label: "Planned",
            note: "findings first, delivery next",
          }}
          ctas={<HeroCtas />}
          visual={
            /* the fold plate — the agents drawn: the specialist orbit around
               the signal mark, on paper; under it the surfaces the findings are
               designed to land in (tools, not clients — the honesty rule).
               chantier 182 — the delivery surfaces replace the IDE mock;
               chantier 186 — the orbit draws itself and the surfaces ride the
               marquee */
            <div>
              <div className="relative media-frame aspect-[16/10] bg-paper-2">
                <DrawIn dur={1700}>
                  <OrbitScene className="absolute inset-0 w-full h-full" />
                </DrawIn>
                <span aria-hidden="true" className="tick tick-tl" />
                <span aria-hidden="true" className="tick tick-br" />
                <Parallax speed={16} className="hidden sm:block absolute bottom-4 right-4 z-[4] w-[136px] lg:w-[156px]">
                  <HoverVideo
                    src="/media/video/loop-keyboard.mp4"
                    poster="/media/video/loop-keyboard-poster.webp"
                    caption="live · where you fix code"
                    className="!rounded-[10px] aspect-[4/3] w-full !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]"
                  />
                </Parallax>
              </div>
              <div
                className="relative mt-3 lg:mt-4"
                aria-label="The surfaces findings are designed to land in"
              >
                <Marquee speed={34} gap={28}>
                  {SURFACE_TOOLS.map((s) => (
                    <span key={s.name} className="logo-item flex items-center gap-2 flex-none">
                      <Logo name={s.name} size={15} />
                      <span className="font-mono text-[0.6875rem] tracking-[0.06em]">{s.label}</span>
                    </span>
                  ))}
                </Marquee>
              </div>
              <p className="mt-2.5 text-center font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">
                the surfaces — findings land where you fix code
              </p>
            </div>
          }
        />
      </section>

      {/* A — the loop — MCP for your agents (footer anchor #agents-yours) */}
      <section id="agents-yours" data-rail-section="the loop" className="bg-paper hairline-b scroll-mt-[90px]">
        <div className="container-h py-section">
          <SectionHead
            kicker="MCP for your agents — the loop"
            title="From a finding"
            accent="to a draft PR."
          />
          {/* the loop, drawn — the patch waits at the gate until the retest
              passes (chantier 185: the IDE window is retired; the loop stays,
              in ink; chantier 186 — the gate draws itself) */}
          <Reveal delay={140} className="min-w-0">
            <div className="relative media-frame aspect-[16/10] bg-paper-2 max-w-4xl min-h-[260px]">
              <DrawIn dur={1600}>
                <MergeScene className="absolute inset-0 w-full h-full" />
              </DrawIn>
              <span aria-hidden="true" className="tick tick-tl" />
              <span aria-hidden="true" className="tick tick-br" />
            </div>
          </Reveal>
          <HoverRail items={LOOP} className="mt-12 max-w-3xl hairline-t" />

          {/* the desk hook — the instruments behind the loop, operable today */}
          <div className="mt-8 border border-hairline bg-paper-2 rounded-[3px] px-5 py-4 flex flex-wrap items-center gap-x-6 gap-y-2">
            <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
              Before the loop ships — the findings it will carry are operable today
            </p>
            <Magnetic strength={3}>
              <Link
                href="/demo#desk"
                className="group inline-flex items-center gap-2 font-mono text-[0.75rem] text-ink hover:text-ink-2 transition-colors"
              >
                <span className="border-b border-hairline-2 group-hover:border-ink-3 transition-colors">
                  sit at the agent&apos;s desk — interrogate the corpus, verify the chain, argue the severity
                </span>
                <ArrowRight className="text-ink-3 transition-transform group-hover:translate-x-1 shrink-0" />
              </Link>
            </Magnetic>
          </div>
        </div>
      </section>

      {/* B — surfaces — @Harch for Slack (footer anchor #agents-slack) */}
      <section id="agents-slack" data-rail-section="the surfaces" className="bg-paper-2 hairline-b scroll-mt-[90px]">
        <div className="container-h py-section">
          <SectionHead
            kicker="@Harch for Slack — the surfaces"
            title="Wherever your team"
            accent="already looks."
          />
          {/* the truth line — the three destinations, ticking */}
          <Reveal className="-mt-6 mb-10">
            <p className="flex flex-wrap items-center gap-x-2 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              <span className="text-ink-2">findings land —</span>
              <span className="text-ink">
                <Ticker items={["in the editor", "in the terminal", "in the queue"]} interval={2100} />
              </span>
            </p>
          </Reveal>
          <McpOrbit className="mb-14" />
          <SpotlightGrid className="grid md:grid-cols-3 gap-x-8 gap-y-10 min-w-0">
            {SURFACES.map((it, i) => (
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

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — why last */}
      <section id="sec-why-last" data-rail-section="why last" className="night bg-night bg-grid-night hairline-b-0">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Why last"
            title="Delivery is a promise."
            accent="We don't ship it before it's real."
            sub="Most vendors lead with integrations because integrations demo well. We build the standard of proof first, so that whatever we deliver to your tools is worth delivering."
          />

          {/* the standard of proof, drawn (chantier 185 — the illustrative
              findings terminal is retired; the proof format stays, in ink;
              chantier 186 — it draws itself) */}
          <Reveal delay={120} className="max-w-2xl min-w-0">
            <div className="relative media-frame aspect-[16/10] bg-paper">
              <DrawIn dur={1600}>
                <VerifyScene className="absolute inset-0 w-full h-full" />
              </DrawIn>
              <span aria-hidden="true" className="tick tick-tl" />
              <span aria-hidden="true" className="tick tick-br" />
            </div>
            <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — what delivery will carry: the pair, sealed and replayable
            </p>
          </Reveal>

          {/* the promise rule + its live copy chip */}
          <Reveal delay={200}>
            <div className="mt-8 flex flex-wrap items-center gap-2.5">
              <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-cream-2">
                the rule — <span className="text-cream">a delivered finding is a promise</span>
              </p>
              <CopyChip value={RULE_TEXT} label="copy the rule" />
            </div>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" />

      <section id="sec-cross" data-rail-section="one platform">
        <CrossLinker current="/products/agents" />
      </section>

      {/* field guides */}
      <section id="sec-library" data-rail-section="the library" className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <Reveal className="mb-10 max-w-3xl">
            <p className="kicker mb-4">The library</p>
            <h2 className="display-3">
              Read the field guides.
              <br />
              <span className="muted">Written for skeptics.</span>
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
        title="Fix it where you write code."
        accent="The last mile, earned."
        sub="Delivery ships after the core loop does. When it lands, findings arrive where your team already works — with the proof attached."
      />
    </>
  );
}
