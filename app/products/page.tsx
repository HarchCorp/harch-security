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
import { FourWays } from "@/components/products/four-ways";
import { PixelBand } from "@/components/fx/pixel-band";
import { Btn, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { softwareAppJsonLd } from "@/lib/seo";

/* ============================================================================
   /products — overview. One platform, four ways in.
   Every simulated interface on this page is illustrative; Meridian is a fictional target.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Platform",
  description:
    "One platform, four ways in: black-box pentest, white-box analysis, continuous code review and cloud attack paths — every finding with the proof behind it.",
  alternates: { canonical: "/products" },
};

/* ------------------------------------------------------ ways index -- */

/* chantier 180 (C1) — the platform surface AT the fold: the audit's
   verdict on the hub was "promises four modules, shows none" with a
   300px dead texture zone below the CTAs. The four ways now stand in
   the hero itself — numbered, hairline-divided, each door opening the
   product page. */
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
            {/* v2 — the arrow rests at 40% so the cell reads as a door even
                in a static frame (the audit: "are they links? nothing
                signals it"), full on hover */}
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
];

/* --------------------------------------------------------------- page -- */

/* FAQPage schema comes from the FaqBlock this page renders — no second
   emission here; one FAQPage per page, the machines' grammar */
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

      {/* A — every surface, one queue */}
      <section id="surfaces" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Four ways in"
            title="Every way in, one queue —"
            accent="each finding with the proof behind it."
            sub="From the outside in: the running app, its source, each pull request and the cloud underneath. One standard of proof for all four."
          />
          <Reveal delay={100}>
            <FourWays />
          </Reveal>
          <Reveal delay={260}>
            <p className="mt-8 flex flex-wrap gap-x-6 gap-y-2 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              <span>Reproduced</span>
              <span>Traced through source</span>
              <span>Held at the merge</span>
              <span>Ranked by reach</span>
            </p>
          </Reveal>
        </div>
      </section>

      {/* B — the standard */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The standard"
            title="Three rules. No exceptions."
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

      {/* the light body breaks into the night delivery band */}
      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — delivery (planned) */}
      <section className="night bg-night bg-grid-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Delivery — planned"
            title="Findings land where you work."
            accent="Tickets, chat, editors — the last mile."
            sub="Delivery ships after the core loop proves out. Planned surfaces: ticket trackers, chat, and coding agents over MCP — the same proof, wherever your team already looks."
          />
          <FeatureGrid
            night
            items={[
              {
                n: "01",
                title: "Filed as a ticket",
                text: "Planned: findings file themselves into your tracker with the proof attached, routed to the team that owns the line — not triaged by whoever sees it first.",
              },
              {
                n: "02",
                title: "Answered in chat",
                text: "Planned: ask about a finding in the channel you already work in — what it reaches, what the fix touches — and get the evidence back, not a link to a portal.",
              },
              {
                n: "03",
                title: "Fixed in the editor",
                text: "Planned: coding agents read findings over MCP — scoped diff, retest plan — so the door closes where the code is written.",
              },
            ]}
          />
        </div>
      </section>

      {/* the night band hands back to the light page */}
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" />

      <CrossLinker />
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
