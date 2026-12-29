import type { Metadata } from "next";
import { SectionHead, FeatureRow, HonestyNote, ClosingCta } from "@/components/page";
import { Chip } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { OrbitScene, PathScene } from "@/components/fx/atlas-scenes";
import { PathSection } from "@/components/solutions/path-section";
import { SolutionsHero } from "@/components/solutions/hero";
import { SolutionsFaq } from "@/components/solutions/faq";
import { PixelBand } from "@/components/fx/pixel-band";
import { DrawIn } from "@/components/fx/draw-in";
import { Ticker } from "@/components/fx/ticker";
import { CopyChip } from "@/components/fx/copy";
import { HoverVideo } from "@/components/fx/hover-video";
import { Parallax } from "@/components/fx/parallax";
import { breadcrumbJsonLd } from "@/lib/seo";

export const metadata: Metadata = {
  title: "For enterprise",
  description:
    "Nobody can draw the estate anymore. Harch is being built to redraw it — read-only, verified attack paths across web, code and cloud.",
  alternates: { canonical: "/solutions/enterprise" },
};

const SITUATION = [
  {
    n: "01",
    title: "The forgotten account",
    text: "A production role assumable by a workload nobody remembers owning. It appears in no architecture diagram — which is exactly why it appears in attack paths.",
  },
  {
    n: "02",
    title: "The trust edge",
    text: "The path that matters crosses an org boundary — the one place no single dashboard watches. Acquisitions multiply the edges faster than anyone documents them.",
  },
  {
    n: "03",
    title: "The evidence gap",
    text: "When the board asks what an attacker would reach, “aligned to framework” is not an answer. Verified paths are.",
  },
];

const STEPS = [
  {
    n: "01",
    title: "Scope and authorize",
    text: "Written scope, legal sign-off, named systems and owners — before the first probe fires.",
  },
  {
    n: "02",
    title: "Attach read-only roles",
    text: "One scoped role per account, nothing shared, least privilege by construction. Write access is never requested, never implied.",
  },
  {
    n: "03",
    title: "Draw the graph",
    text: "Live policy and configuration, not interviews and stale Visio. The map comes from what the estate says, not what someone remembers.",
  },
  {
    n: "04",
    title: "Walk the paths",
    text: "Verified hops with proofs attached — every edge walked, none assumed. A path only counts when it reproduces.",
  },
  {
    n: "05",
    title: "Cut and retest",
    text: "Choke-point fixes first — the cheapest cut that breaks the most paths. Then the map is redrawn after every change.",
  },
];

const NOT_YET = [
  {
    n: "01",
    chip: "Not yet — earned",
    title: "No SOC 2 today",
    text: "Earned, then announced. When the audit holds, you read it here the same day — not a day before.",
  },
  {
    n: "02",
    chip: "Not yet — planned",
    title: "No on-prem or air-gapped deployment",
    text: "Pilot deployments are read-only and scoped to Harch-controlled infrastructure. Air-gapped options are planned as the platform matures.",
  },
  {
    n: "03",
    chip: "Not yet — with permission",
    title: "No named-logo wall",
    text: "Our first enterprise references come from cohort 01, with their permission. Until then, a logo wall would be a wall of promises.",
  },
];

const FAQ = [
  {
    q: "Can you support our procurement process?",
    a: "We can walk procurement through what Harch touches, stores and never does — in writing, on this site, with the security & trust page as the reference. What we cannot offer yet is a certifications appendix. When that changes, this page changes with it, the same day.",
  },
  {
    q: "What about regulated and air-gapped environments?",
    a: "Not yet — and we will not sell a deployment model that does not exist. Pilot engagements run read-only against scoped accounts. On-prem and air-gapped deployment is planned as the platform matures; if your environment cannot wait for that, we will tell you honestly and point you elsewhere.",
  },
  {
    q: "When can enterprise engagements actually start?",
    a: "After cohort 01 proves the core loop in early 2027. A hundred-account estate is the most demanding environment Harch will run in — the engine gets proven against smaller scopes first, then enterprise engagements follow. We would rather lose a quarter than fake a capability.",
  },
];

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Solutions", href: "/solutions" },
  { name: "For enterprise", href: "/solutions/enterprise" },
]);

export default function EnterprisePage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      <SolutionsHero
        id="sec-hero"
        railLabel="the fold"
        kicker="Solutions — for enterprise"
        title="Nobody can draw the estate anymore."
        titleAccent="Paths across a hundred accounts, drawn by proof."
        sub="After the fifth acquisition, the map of who-can-reach-what lives in nobody's head. The estate, redrawn continuously — read-only, cross-cloud, verified hop by hop."
        status={{
          label: "Pre-pilot — enterprise follows cohort 01",
          note: "no certifications yet — stated plainly, not hidden",
        }}
        truth={{
          prefix: "the situation —",
          items: ["the forgotten account", "the trust edge", "the evidence gap"],
        }}
        tiltMax={3}
        tiltGlare={false}
        visual={
          /* the fold plate — the estate as the agents see it, drawn stroke by
             stroke: specialist roles orbiting the signal, read-only */
          <div className="media-frame aspect-[16/10] bg-paper-2">
            <DrawIn dur={1600} className="absolute inset-0">
              <OrbitScene className="absolute inset-0 w-full h-full" />
            </DrawIn>
          </div>
        }
      />

      {/* THE PATH — scope to cut */}
      <PathSection
        id="sec-path"
        railLabel="the path"
        eyebrow="The path — from scope to the cut"
        title="The estate re-enters the map one hop at a time,"
        accent="and exits it one path at a time."
        steps={[
          { label: "The scope", sub: "in writing" },
          { label: "The attach", sub: "read-only" },
          { label: "The graph", sub: "live policy" },
          { label: "The paths", sub: "ranked, multi-hop" },
          { label: "The cut", sub: "verified hop by hop" },
        ]}
        foot="Illustrative — the estate sequence. Read-only by construction, verified hop by hop."
      />

      {/* A — the situation */}
      <section id="sec-situation" data-rail-section="the situation" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The situation"
            title="The map died; the risk didn't."
            accent="The acquisitions kept the accounts. The headcount that knew them didn't."
          />
          <div className="hairline-t">
            {SITUATION.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
        </div>
      </section>

      {/* B — the engagement */}
      <section id="sec-engagement" data-rail-section="the engagement" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="How an engagement runs"
            title="Read-only. Authorized in writing. Verified hop by hop."
            sub="The engagement model as it is being designed — enterprise deployments follow cohort 01, and the sequence does not change for scale."
          />
          <div className="hairline-t">
            {STEPS.map((s) => (
              <FeatureRow key={s.n} n={s.n} title={s.title} text={s.text} />
            ))}
          </div>
          <Reveal delay={160}>
            <p className="mt-6 font-mono text-[0.6875rem] tracking-[0.08em] uppercase text-ink-3">
              Every hop verified · every account read-only · every step before it happens, in writing
            </p>
          </Reveal>
          {/* the rule, carried as a live copy chip (chantier 186-B) */}
          <Reveal delay={200}>
            <div className="mt-5 flex flex-wrap items-center gap-2.5">
              <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-ink-2">
                the rule — <span className="text-ink">write access is never requested, never implied</span>
              </p>
              <CopyChip value="Write access is never requested, never implied." label="copy the rule" />
            </div>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* B2 — the estate, drawn from reality — the map, drawn */}
      <section id="sec-drawn" data-rail-section="the estate, drawn" className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="The estate, drawn from reality"
            title="Nobody can draw it anymore."
            accent="So the run draws it, every night."
            sub="Walked from what is actually deployed — endpoints, repos, accounts and trusts joined into paths, drift caught when it happens. A path only counts when every hop reproduces; the rollup is what your security council would ask for, without a single meeting to produce it."
          />
          <Reveal delay={140} className="min-w-0">
            <div className="relative max-w-5xl mx-auto">
              <div className="media-frame aspect-[16/10] bg-paper">
                <DrawIn dur={1800} className="absolute inset-0">
                  <PathScene className="absolute inset-0 w-full h-full" />
                </DrawIn>
              </div>
              {/* the live chip — the hall the map is drawn from, drifting
                  INSIDE the plate on its own parallax (chantier 186-B) */}
              <Parallax speed={14} className="hidden sm:block absolute bottom-5 right-5 z-[4] w-[124px] lg:w-[140px]">
                <HoverVideo
                  src="/media/video/loop-datacenter.mp4"
                  poster="/media/video/loop-datacenter-poster.webp"
                  caption="live · drawn, every night"
                  className="aspect-[4/3] !rounded-[10px] !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]"
                />
              </Parallax>
            </div>
          </Reveal>
          <Reveal delay={220}>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — the estate as the run draws it: the route lit, a packet riding it end to end
            </p>
          </Reveal>
          {/* drawn from what is deployed — the four nouns the graph joins,
              rotating (chantier 186-B) */}
          <Reveal delay={260}>
            <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              drawn from what is deployed —{" "}
              <span className="text-cream">
                <Ticker items={["endpoints", "repos", "accounts", "trusts"]} interval={1900} />
              </span>
            </p>
          </Reveal>
        </div>
      </section>

      {/* C — honesty, enterprise-sized */}
      <section id="sec-honesty" data-rail-section="what we are not — yet" className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Honesty, enterprise-sized"
            title="What we are not — yet."
            accent="Said here first, said in writing."
          />
          <div className="grid md:grid-cols-3 gap-5">
            {NOT_YET.map((c, i) => (
              <Reveal key={c.n} delay={i * 90}>
                <div className="panel p-6 h-full flex flex-col gap-4">
                  <div className="flex items-center justify-between gap-3">
                    <p className="font-mono text-[0.75rem] text-cream-3">{c.n}</p>
                    <Chip tone="dropped" dot={false}>{c.chip}</Chip>
                  </div>
                  <p className="font-display text-[1.0625rem] text-cream">{c.title}</p>
                  <p className="text-small muted-2 leading-relaxed mt-auto">{c.text}</p>
                </div>
              </Reveal>
            ))}
          </div>
          <Reveal delay={240}>
            <p className="mt-8 font-mono text-[0.75rem] text-cream-2 max-w-2xl leading-relaxed">
              Enterprise buyers are sold the most polished fiction in this market. We chose the
              opposite trade: an incomplete map of what exists, signed — over a complete map of
              what doesn&apos;t.
            </p>
          </Reveal>
          {/* the three not-yets, rotating (chantier 186-B) */}
          <Reveal delay={280}>
            <p className="mt-5 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              not yet —{" "}
              <span className="text-cream">
                <Ticker
                  items={["no SOC 2 today", "no on-prem or air-gapped deployment", "no named-logo wall"]}
                  interval={2300}
                />
              </span>
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      <HonestyNote text="When we hold a certification, you will read it here the same day." />

      <SolutionsFaq id="sec-faq" railLabel="the honest answers" items={FAQ} />

      <section id="sec-close" data-rail-section="the door" className="bg-paper">
        <ClosingCta
          title="Redraw the estate."
          accent="Then defend it with proof."
          sub="Tell us how many accounts, clouds and acquisitions deep you are. Enterprise engagements follow cohort 01 — the conversation can start now."
        />
      </section>
    </>
  );
}
