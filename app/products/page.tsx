import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureGrid,
  CrossLinker,
  ClosingCta,
  FaqBlock,
} from "@/components/page";
import { Tour } from "@/components/products/tour";
import { IntegrationsGrid } from "@/components/products/integrations";
import { PixelBand } from "@/components/fx/pixel-band";
import { Btn, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { FindingDetail } from "@/components/mocks/finding-detail";
import { ScanReport } from "@/components/mocks/scan-report";
import { PrReview } from "@/components/mocks/pr-review";
import { CloudGraph } from "@/components/mocks/cloud-graph";
import { softwareAppJsonLd } from "@/lib/seo";

/* ============================================================================
   /products — overview. One platform, four ways in — and now the tour shows
   the machine itself: a scroll-spy rail walking the four surfaces, each one
   carrying its illustrative mock. Every simulated interface is illustrative;
   Meridian is a fictional target.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Platform",
  description:
    "One platform, four ways in: black-box pentest, white-box analysis, continuous code review and cloud attack paths — every finding with the proof behind it.",
  alternates: { canonical: "/products" },
};

/* ------------------------------------------------------ ways index -- */

/* the platform surface AT the fold (chantier 180): the four ways stand in
   the hero itself — numbered, hairline-divided, each door opening the
   product page. The tour below then shows each door's room. */
const WAY_INDEX = [
  { n: "01", title: "Black-box pentest", clause: "the running app", href: "/products/black-box-pentest" },
  { n: "02", title: "White-box analysis", clause: "the source", href: "/products/white-box-pentest" },
  { n: "03", title: "Continuous code review", clause: "each merge", href: "/products/pr-review" },
  { n: "04", title: "Cloud attack paths", clause: "the cloud underneath", href: "/products/cloud-security" },
];

function WaysIndex() {
  return (
    <div className="mx-auto w-full max-w-4xl grid grid-cols-2 lg:grid-cols-4 gap-px border border-nline bg-nline">
      {WAY_INDEX.map((w) => (
        <Link
          key={w.n}
          href={w.href}
          className="group flex min-h-[96px] flex-col justify-between gap-2 bg-night p-4 transition-colors hover:bg-night-2"
        >
          <span className="flex items-center justify-between">
            <span className="font-mono text-[0.625rem] tracking-[0.14em] text-cream-3 transition-colors group-hover:text-cream">
              {w.n}
            </span>
            <ArrowRight className="h-3.5 w-3.5 text-cream-3 opacity-40 transition-all group-hover:translate-x-0.5 group-hover:text-cream group-hover:opacity-100" />
          </span>
          <span>
            <span className="block font-display text-[0.9375rem] leading-snug text-cream">
              {w.title}
            </span>
            <span className="mt-1 block font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">
              {w.clause}
            </span>
          </span>
        </Link>
      ))}
    </div>
  );
}

/* ------------------------------------------------------------- guides -- */

const GUIDES = [
  {
    href: "/resources/ai-penetration-testing",
    kicker: "Field guide · methodology",
    title: "AI penetration testing, without the magic tricks.",
    note: "What the term should mean — what a machine can do to your web app today, and where a human has to start.",
  },
  {
    href: "/resources/continuous-penetration-testing",
    kicker: "Field guide · operating model",
    title: "Continuous security, proven by retesting.",
    note: "The annual pentest assumed change once a year. This is the operating model that replaces a snapshot with a state.",
  },
  {
    href: "/resources/cloud-attack-path-analysis",
    kicker: "Field guide · cloud",
    title: "Cloud attack paths: map the route, not the alert count.",
    note: "Alert counts change no decisions. Routes an attacker can actually walk tell you what to fix first.",
  },
];

function GuidesStrip() {
  return (
    <section className="bg-paper-2 hairline-b">
      <div className="container-h py-16 lg:py-20">
        <Reveal className="mb-10 max-w-2xl">
          <p className="kicker mb-4">Field guides</p>
          <h2 className="display-3">
            Read the field guides. <span className="muted">Written for skeptics, not believers.</span>
          </h2>
        </Reveal>
        <div className="grid md:grid-cols-3 gap-4">
          {GUIDES.map((g, i) => (
            <Reveal key={g.href} delay={i * 80}>
              <Link
                href={g.href}
                className="group panel p-6 h-full flex flex-col hover:border-hairline-2 transition-colors"
              >
                <p className="kicker mb-3">{g.kicker}</p>
                <p className="font-display text-[1.0625rem] text-ink leading-snug">{g.title}</p>
                <p className="text-small muted-2 mt-2.5 leading-relaxed">{g.note}</p>
                <p className="mt-auto pt-5 kicker kicker-acid flex items-center gap-2">
                  Read the guide
                  <ArrowRight className="transition-transform group-hover:translate-x-1" />
                </p>
              </Link>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
}

/* ---------------------------------------------------------------- faq -- */

const FAQ = [
  {
    q: "Does this replace my current pentests?",
    a: "No — it sits between them. Continuous offensive testing catches what changes between human engagements, and compliance-mandated assessments still need accredited humans. They inherit a cleaner estate; nobody gets replaced.",
  },
  {
    q: "What do you need to get started?",
    a: "A target you own and written authorization. A URL for black-box runs, a repository for white-box analysis, a cloud account connected through a read-only role. Scope is confirmed in writing before the first probe fires.",
  },
  {
    q: "What actually exists today?",
    a: "The attack engine and the proof format — the first capability, in active development. The pilot cohort opens early 2027. Everything else on this page is being built to; the status page separates what exists from what's planned.",
  },
  {
    q: "How do the four ways relate to each other?",
    a: "They are four doors into the same estate, not four products bolted together. A black-box finding gets deeper with the source; a code finding is validated against the running app; both feed the same queue, ranked by what an attacker can actually reach.",
  },
  {
    q: "Can we start with one way and add the rest later?",
    a: "That is the expected path, not a workaround. Most engagements start where the exposure is loudest — usually the running app — and add layers as the first findings get closed. The scope grows only when the first scope is quiet.",
  },
  {
    q: "Where do findings land?",
    a: "In one queue with the proof attached — and, once delivery ships, in the tracker, channel or editor your team already works in. The delivery surfaces are marked planned on this page on purpose: no roadmap item will ever be shown as shipped.",
  },
];

/* --------------------------------------------------------------- page -- */

const appLd = softwareAppJsonLd({
  name: "Harch Security",
  description:
    "Autonomous offensive security platform: agents that attack applications, code and cloud like a real adversary, chain findings into attack paths, and prove every result with replayable evidence.",
  pagePath: "/products",
  featureList: [
    "Black-box pentest of live applications",
    "White-box analysis of source code",
    "Continuous code review on every pull request",
    "Cloud attack-path mapping",
    "Evidence-backed findings with CVSS severity",
    "Automated retesting of fixes",
  ],
});

export default function PlatformPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(appLd) }} />
      <PageHero
        title="One platform."
        titleAccent="Four ways in."
        sub="Connect a URL, a repository or a cloud account. Harch is being built to attack what you ship, chain findings into paths, and land every result in one queue — proof attached."
        status={{
          tone: "neutral",
          label: "Pre-pilot — cohort 01 opens early 2027",
          note: "Being built — the status page tracks what exists today.",
        }}
        bottom="tight"
        below={<WaysIndex />}
        ctas={
          <>
            <Btn href="/demo" dots>Request access</Btn>
            <Btn href="/security" variant="ghost">Platform status</Btn>
          </>
        }
      />

      {/* the night hero exits through the page divider (the reference's
          64px brick dither) into the light page body */}
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* A — the manifesto: one display paragraph, the way the reference
          states its thesis between the hero and the tour */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <Reveal>
            <p className="max-w-5xl font-display text-[clamp(1.375rem,3.2vw,2.375rem)] leading-[1.28] tracking-[-0.01em] text-ink text-balance">
              An attacker does not read your audit summary. They walk in through whichever
              door is unlocked — the app, the repo, the merge, the role nobody reviewed —{" "}
              <span className="text-acid-2">and they keep walking until something stops them.</span>{" "}
              Harch is being built to walk first, write down every step, and hand you the map.
            </p>
          </Reveal>
          <Reveal delay={160}>
            <p className="mt-8 font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3">
              Four ways in · one queue · proof attached to every finding
            </p>
          </Reveal>
        </div>
      </section>

      {/* B — the tour: sticky scroll-spy rail walking the four surfaces,
          each block carrying its illustrative mock (the reference's "Every
          surface, one dashboard" pattern, in our grammar) */}
      <section id="tour" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The tour"
            title="Every way in,"
            accent="one queue."
            sub="Walk the four surfaces the way an operator would. The rail follows you; the interfaces are illustrative — Meridian is a fictional target."
          />
          <Tour
            items={[
              {
                id: "way-black-box",
                label: "Black-box",
                h3: "Attack the running app, from the outside.",
                blurb:
                  "No credentials, no source, no favors. The agents map the live surface like an operator reconnoitering it, then probe what they found — every reported finding carries a replay.",
                explore: "/products/black-box-pentest",
                chip: "Findings — Meridian shop",
                mock: <ScanReport />,
              },
              {
                id: "way-white-box",
                label: "White-box",
                h3: "Read the source like the attacker who has it.",
                blurb:
                  "The repository, read end to end: the missing check traced from route to line, then validated against the running app — a code finding that never stays theoretical.",
                explore: "/products/white-box-pentest",
                chip: "Finding detail — traced to the line",
                mock: <FindingDetail />,
              },
              {
                id: "way-pr-review",
                label: "Code review",
                h3: "Hold the door at every merge.",
                blurb:
                  "The same offensive rules, applied to each pull request on the exact line. What the engagement fixed stays fixed — because the merge that reopens it gets stopped, with the proof in the comment.",
                explore: "/products/pr-review",
                chip: "Pull request — held at the merge",
                mock: <PrReview />,
              },
              {
                id: "way-cloud",
                label: "Cloud paths",
                h3: "Rank the cloud by what it reaches.",
                blurb:
                  "Roles, policies and exposure joined into multi-hop attack paths. Not an alert count — the route an attacker can actually walk, cut at the choke point.",
                explore: "/products/cloud-security",
                chip: "Attack paths — ranked by reach",
                mock: <CloudGraph />,
              },
            ]}
          />
        </div>
      </section>

      {/* C — the standard (the reference's proof grid role: the bar every
          way is held to) */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The standard"
            title="Three rules."
            accent="No exceptions."
            sub="The bar every way in is held to — before anything is allowed to reach your queue."
          />
          <FeatureGrid
            items={[
              {
                n: "01",
                title: "Prove before prioritizing",
                text: "A finding counts only when the agent reproduces it end to end. What doesn't reproduce is dropped, not reported.",
              },
              {
                n: "02",
                title: "Preserve the path",
                text: "Single flaws are noise. Harch keeps the chain — how it got in, what it reached — because the chain is what you actually have to cut.",
              },
              {
                n: "03",
                title: "Retest the fix",
                text: "A finding closes when the replayed proof fails — never because someone clicked resolved.",
              },
            ]}
          />
          <Reveal delay={140}>
            <p className="mt-8 font-mono text-[0.75rem]">
              <a
                href="/products/pentest#sample-report"
                className="text-acid-2 underline decoration-acid-2/40 underline-offset-4 hover:decoration-acid-2 transition-colors"
              >
                See the standard held, finding by finding, in the sample report →
              </a>
            </p>
          </Reveal>
        </div>
      </section>

      {/* D — delivery surfaces (planned): the reference's integrations
          grid, kept honest — every tile says "planned" */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Delivery — planned"
            title="Findings land where"
            accent="your team already works."
            sub="Once the core loop proves out, the queue stops being a destination: findings file themselves into your tracker, answer questions in your channel, and close in your editor — the same proof, wherever your team looks."
          />
          <IntegrationsGrid />
        </div>
      </section>

      <CrossLinker current="/products" />
      <GuidesStrip />
      <FaqBlock items={FAQ} />
      <ClosingCta
        title="Point it at something you own."
        accent="See what an attacker would reach."
        sub="Tell us about your application. If you're a fit for cohort 01, we'll show you the doors — before anyone else tries them."
      />
    </>
  );
}
