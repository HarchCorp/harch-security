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
import { HeroPair, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { McpOrbit } from "@/components/mocks/mcp-orbit";
import { AgentIde } from "@/components/mocks/agent-ide";
import { SlackMention } from "@/components/mocks/slack-mention";
import { ThreeCommands } from "@/components/mocks/three-commands";
import { PixelBand } from "@/components/fx/pixel-band";
import choosingAnAiPentestVendor from "@/lib/content/articles/choosing-an-ai-pentesting-platform";
import continuousPentesting from "@/lib/content/articles/continuous-penetration-testing";
import theOffensiveTurn from "@/lib/content/articles/the-offensive-turn";
import type { ArticleData } from "@/lib/types";
import { breadcrumbJsonLd } from "@/lib/seo";

export const metadata: Metadata = {
  title: "Agents & integrations",
  description:
    "Planned last mile: proven findings delivered to your editor, your coding agents and your ticket queue — with the proof attached.",
  alternates: { canonical: "/products/agents" },
};

/* ------------------------------------------------------------- content -- */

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

/* the ticket row — the reference's "or file it as a ticket", our honest take:
   the same finding object lands wherever your team already triages */
const TICKET = {
  title: "Or file it as a ticket.",
  text: "The same object, landed where your team already triages: the ticket carries the finding, the severity, the replay and the suggested diff — and the status syncs both ways. No one has to learn a new surface to act on a finding.",
};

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
        ctas={<HeroPair />}
        visual={<AgentIde />}
      />

      {/* A — the loop — MCP for your agents (footer anchor #agents-yours) */}
      <section id="agents-yours" className="bg-paper hairline-b scroll-mt-[90px]">
        <div className="container-h py-section">
          <SectionHead
            kicker="MCP for your agents — the loop"
            title="From a finding"
            accent="to a draft PR."
          />
          <AgentIde className="max-w-4xl" />
          <div className="mt-12 max-w-3xl hairline-t">
            {LOOP.map((s) => (
              <div key={s.n} className="hairline-b">
                <FeatureRow n={s.n} title={s.title} text={s.text} />
              </div>
            ))}
          </div>

          {/* the desk hook — the instruments behind the loop, operable today */}
          <div className="mt-8 border border-hairline bg-paper-2 rounded-[3px] px-5 py-4 flex flex-wrap items-center gap-x-6 gap-y-2">
            <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
              Before the loop ships — the findings it will carry are operable today
            </p>
            <Link
              href="/demo#desk"
              className="group inline-flex items-center gap-2 font-mono text-[0.75rem] text-ink hover:text-ink-2 transition-colors"
            >
              <span className="border-b border-hairline-2 group-hover:border-ink-3 transition-colors">
                sit at the agent&apos;s desk — interrogate the corpus, verify the chain, argue the severity
              </span>
              <ArrowRight className="text-ink-3 transition-transform group-hover:translate-x-1 shrink-0" />
            </Link>
          </div>
        </div>
      </section>

      {/* B — surfaces — @Harch for Slack (footer anchor #agents-slack) */}
      <section id="agents-slack" className="bg-paper-2 hairline-b scroll-mt-[90px]">
        <div className="container-h py-section">
          <SectionHead
            kicker="@Harch for Slack — the surfaces"
            title="Wherever your team"
            accent="already looks."
          />
          <McpOrbit className="mb-14" />
          <FeatureGrid items={SURFACES} />

          {/* one mention, a straight answer — the reference's Slack band,
              our honest voice (chantier 190) */}
          <div className="mt-16 grid lg:grid-cols-[1fr_1.1fr] gap-10 items-center">
            <Reveal>
              <h3 className="font-display font-medium text-[1.5rem] leading-tight text-ink">
                One mention,
                <br />
                a straight answer.
              </h3>
              <p className="mt-3 text-body muted-2 max-w-md">
                In the channel where your team already asks questions, the answer arrives as the finding
                itself — severity, proof, origin line — not a link to a dashboard you have to log into.
                Ask it to explain a finding and it answers with the replay.
              </p>
            </Reveal>
            <Reveal delay={140}>
              <SlackMention />
            </Reveal>
          </div>

          {/* or file it as a ticket */}
          <Reveal delay={180} className="mt-16">
            <div className="border border-hairline bg-paper rounded-[3px] px-5 py-4 flex flex-wrap items-center gap-x-6 gap-y-2">
              <p className="font-display text-[1.0625rem] text-ink">{TICKET.title}</p>
              <p className="text-small muted-2 max-w-2xl flex-1 min-w-[16rem]">{TICKET.text}</p>
            </div>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-paper-2)" ground="var(--color-night)" />

      {/* C — why last */}
      <section className="night bg-night bg-grid-night hairline-b-0">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="Why last"
            title="Delivery is a promise."
            accent="We don't ship it before it's real."
            sub="Most vendors lead with integrations because integrations demo well. We build the standard of proof first, so that whatever we deliver to your tools is worth delivering."
          />

          {/* illustrative terminal */}
          <Reveal delay={120} className="max-w-2xl">
            <div className="border border-nline bg-night rounded-[3px] overflow-hidden font-mono">
              <div className="flex items-center gap-1.5 px-3 py-2 border-b border-nline">
                <i className="w-2 h-2 rounded-full bg-nline-2" />
                <i className="w-2 h-2 rounded-full bg-nline-2" />
                <i className="w-2 h-2 rounded-full bg-nline-2" />
                <span className="ml-2 text-[0.625rem] text-cream-3">harch — findings</span>
              </div>
              <div className="px-4 py-4 text-[0.75rem] sm:text-[0.8125rem] leading-[2.1]">
                <p>
                  <span className="text-acid-night">$</span>{" "}
                  <span className="text-cream">harch findings list</span>
                </p>
                <p className="mt-2 flex flex-wrap items-center gap-x-3 gap-y-1">
                  <span className="text-cream-3 shrink-0">001</span>
                  <span className="text-cream">IDOR /api/v1/orders/:id</span>
                  <span className="text-warn-n">high</span>
                  <span className="text-ok-n">proof ✓</span>
                  <span>
                    <span className="text-cream-3">retest: </span>
                    <span className="text-err-n">failing</span>
                  </span>
                </p>
                <p className="flex flex-wrap items-center gap-x-3 gap-y-1">
                  <span className="text-cream-3 shrink-0">002</span>
                  <span className="text-cream">exports bucket policy</span>
                  <span className="text-err-n">critical</span>
                  <span className="text-ok-n">proof ✓</span>
                  <span>
                    <span className="text-cream-3">fix: </span>
                    <span className="text-ok-n">terraform draft ready</span>
                  </span>
                </p>
                <p className="mt-2 text-cream-3">
                  {"→ harch explain 001 — proof · path · src/api/orders.ts:41 · suggested diff"}
                </p>
              </div>
            </div>
            <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Illustrative — Meridian is a fictional target
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* D — how it starts: three commands, then ask your agent (the
           reference's shortest onboarding, ours marked as designed) */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <div className="grid lg:grid-cols-[1fr_1.2fr] gap-10 items-start">
            <SectionHead
              kicker="How it starts"
              title="Three commands,"
              accent="then ask your agent."
              sub="The last mile is designed to be the smallest step on the platform: one binary, one connection, one line in the agent you already use. When the delivery layer ships, this is the whole ceremony — no dashboard to configure first."
            />
            <Reveal delay={140}>
              <ThreeCommands />
            </Reveal>
          </div>
        </div>
      </section>

      <CrossLinker current="/products/agents" />

      {/* field guides */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-16 lg:py-20">
          <Reveal className="mb-10 max-w-3xl">
            <p className="kicker mb-4">The library</p>
            <h2 className="display-3">
              Read the field guides.
              <br />
              <span className="muted">Written for skeptics.</span>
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
        title="Fix it where you write code."
        accent="The last mile, earned."
        sub="Delivery ships after the core loop does. When it lands, findings arrive where your team already works — with the proof attached."
      />
    </>
  );
}
