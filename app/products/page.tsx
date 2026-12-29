import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  CrossLinker,
  ClosingCta,
} from "@/components/page";
import { FourWays } from "@/components/products/four-ways";
import { PixelBand } from "@/components/fx/pixel-band";
import { Btn, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { Scramble } from "@/components/fx/scramble";
import { Magnetic } from "@/components/fx/magnetic";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { CopyChip } from "@/components/fx/copy";
import { ProductsFaq } from "@/components/products/products-faq";
import { softwareAppJsonLd } from "@/lib/seo";

/* ============================================================================
   /products — overview. One platform, four ways in.
   Every simulated interface on this page is illustrative; Meridian is a fictional target.
   Chantier 186 — the hub joins the living layer: the fold's four doors resolve
   from glyphs on hover, the ways-in centerpiece draws and leans, the rules and
   the delivery cards carry the cursor field, the first rule is a copy chip,
   and the FAQ becomes the accordion. Copy untouched.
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
   product page. chantier 182 — daylight: the strip's night cells were
   the fold's last black boxes; they read as paper doors now.
   chantier 186 — each door's title resolves from glyphs on hover. */
const WAY_INDEX = [
  { n: "01", title: "Black-box pentest", clause: "the running app", href: "/products/black-box-pentest" },
  { n: "02", title: "White-box analysis", clause: "the source", href: "/products/white-box-pentest" },
  { n: "03", title: "Continuous code review", clause: "each merge", href: "/products/pr-review" },
  { n: "04", title: "Cloud attack paths", clause: "the cloud underneath", href: "/products/cloud-security" },
];

function WaysIndex() {
  return (
    <div className="mx-auto w-full max-w-4xl grid grid-cols-2 lg:grid-cols-4 gap-px border border-hairline bg-hairline">
      {WAY_INDEX.map((w) => (
        <Link
          key={w.n}
          href={w.href}
          className="group flex min-h-[96px] flex-col justify-between gap-2 bg-paper-2 p-4 transition-colors hover:bg-paper-3"
        >
          <span className="flex items-center justify-between">
            <span className="font-mono text-[0.625rem] tracking-[0.14em] text-ink-3 transition-colors group-hover:text-ink">
              {w.n}
            </span>
            {/* v2 — the arrow rests at 40% so the cell reads as a door even
                in a static frame (the audit: "are they links? nothing
                signals it"), full on hover */}
            <ArrowRight className="h-3.5 w-3.5 text-ink-3 opacity-40 transition-all group-hover:translate-x-0.5 group-hover:text-ink group-hover:opacity-100" />
          </span>
          <span>
            <span className="block font-display text-[0.9375rem] leading-snug text-ink">
              <Scramble text={w.title} trigger="hover" duration={460} />
            </span>
            <span className="mt-1 block font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">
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
    <section id="sec-guides" data-rail-section="field guides" className="bg-paper-2 hairline-b">
      <div className="container-h py-16 lg:py-20">
        <Reveal className="mb-10 max-w-2xl">
          <p className="kicker mb-4">Field guides</p>
          <h2 className="display-3">
            Read the field guides. <span className="muted">Written for skeptics, not believers.</span>
          </h2>
        </Reveal>
        <SpotlightGrid className="grid md:grid-cols-3 gap-4 min-w-0">
          {GUIDES.map((g, i) => (
            <Reveal key={g.href} delay={i * 80} className="min-w-0">
              <SpotCard className="h-full min-w-0">
                <Link
                  href={g.href}
                  className="group panel p-6 h-full flex flex-col hover:border-hairline-2 transition-colors"
                >
                  <p className="kicker mb-3">{g.kicker}</p>
                  <p className="font-display text-[1.0625rem] text-ink leading-snug">
                    <Scramble text={g.title} trigger="hover" duration={520} />
                  </p>
                  <p className="text-small muted-2 mt-2.5 leading-relaxed">{g.note}</p>
                  <p className="mt-auto pt-5 kicker kicker-acid flex items-center gap-2">
                    Read the guide
                    <ArrowRight className="transition-transform group-hover:translate-x-1" />
                  </p>
                </Link>
              </SpotCard>
            </Reveal>
          ))}
        </SpotlightGrid>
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

/* ------------------------------------------- the standard — three rules -- */

const RULES = [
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
];

/* the copy payload is the first rule itself — the chip copies the exact
   sentence the standard runs on. Nothing invented. */
const RULE_TEXT = "What doesn't reproduce is dropped, not reported.";

/* ---------------------------------------------- delivery — planned cards -- */

const DELIVERY = [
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
];

/* --------------------------------------------------------------- page -- */

/* FAQPage schema comes from the ProductsFaq this page renders — no second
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
      <section id="sec-fold" data-rail-section="the fold">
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
              <Magnetic strength={5} scale>
                <Btn href="/demo" dots>Request access</Btn>
              </Magnetic>
              <Magnetic strength={4}>
                <Btn href="/security" variant="ghost">Platform status</Btn>
              </Magnetic>
            </>
          }
        />
      </section>

      {/* A — every surface, one queue */}
      <section id="sec-ways" data-rail-section="four ways in" className="bg-paper hairline-b">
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
              {["Reproduced", "Traced through source", "Held at the merge", "Ranked by reach"].map((t) => (
                <span key={t} data-fx-host className="cursor-default">
                  <Scramble text={t} trigger="hover" duration={380} />
                </span>
              ))}
            </p>
          </Reveal>
        </div>
      </section>

      {/* B — the standard */}
      <section id="sec-standard" data-rail-section="the standard" className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The standard"
            title="Three rules. No exceptions."
            sub="The bar every way in is held to — before anything is allowed to reach your queue."
          />
          <SpotlightGrid className="grid md:grid-cols-3 gap-x-8 gap-y-10 min-w-0">
            {RULES.map((it, i) => (
              <Reveal key={it.n} delay={i * 90} className="min-w-0">
                <SpotCard className="h-full min-w-0">
                  <p className="font-mono text-[0.75rem] mb-3 text-ink-3">{it.n}</p>
                  <p className="font-display text-[1.0625rem] mb-2 text-ink">{it.title}</p>
                  <p className="text-small leading-relaxed muted-2">{it.text}</p>
                </SpotCard>
              </Reveal>
            ))}
          </SpotlightGrid>
          <Reveal delay={140}>
            <div className="mt-8 flex flex-wrap items-center gap-x-6 gap-y-3">
              <p className="font-mono text-[0.75rem]">
                <a
                  href="/products/pentest#sample-report"
                  className="text-acid-2 underline decoration-acid-2/40 underline-offset-4 hover:decoration-acid-2 transition-colors"
                >
                  See the standard held, finding by finding, in the sample report →
                </a>
              </p>
              <span className="inline-flex items-center gap-2.5">
                <span className="font-mono text-[0.6875rem] tracking-[0.08em] text-ink-2">
                  the rule — <span className="text-ink">what doesn't reproduce is dropped, not reported</span>
                </span>
                <CopyChip value={RULE_TEXT} label="copy the rule" />
              </span>
            </div>
          </Reveal>
        </div>
      </section>

      {/* the light body breaks into the night delivery band */}
      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — delivery (planned) */}
      <section id="sec-delivery" data-rail-section="delivery" className="night bg-night bg-grid-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Delivery — planned"
            title="Findings land where you work."
            accent="Tickets, chat, editors — the last mile."
            sub="Delivery ships after the core loop proves out. Planned surfaces: ticket trackers, chat, and coding agents over MCP — the same proof, wherever your team already looks."
          />
          <SpotlightGrid className="grid md:grid-cols-3 gap-x-8 gap-y-10 min-w-0">
            {DELIVERY.map((it, i) => (
              <Reveal key={it.n} delay={i * 90} className="min-w-0">
                <SpotCard className="h-full min-w-0">
                  <p className="font-mono text-[0.75rem] mb-3 text-cream-3">{it.n}</p>
                  <p className="font-display text-[1.0625rem] mb-2 text-cream">{it.title}</p>
                  <p className="text-small leading-relaxed text-cream-2/85">{it.text}</p>
                </SpotCard>
              </Reveal>
            ))}
          </SpotlightGrid>
        </div>
      </section>

      {/* the night band hands back to the light page */}
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper-2)" />

      <section id="sec-cross" data-rail-section="one platform">
        <CrossLinker />
      </section>
      <GuidesStrip />
      <ProductsFaq items={FAQ} id="sec-questions" railLabel="the questions" />
      <ClosingCta
        title="Point it at something you own."
        accent="See what an attacker would reach."
        sub="Tell us about your application. If you're a fit for cohort 01, we'll show you the doors — before anyone else tries them."
      />
    </>
  );
}
