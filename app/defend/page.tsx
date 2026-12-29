import type { Metadata } from "next";
import Link from "next/link";
import {
  PageHero,
  SectionHead,
  FeatureRow,
  FeatureGrid,
  ClosingCta,
} from "@/components/page";
import { Reveal } from "@/components/reveal";
import { PhotoFrame } from "@/components/fx/photo";
import { PixelBand } from "@/components/fx/pixel-band";
import { HoverRows } from "@/components/defend/rows-interactive";
import { Magnetic } from "@/components/fx/magnetic";
import { Parallax } from "@/components/fx/parallax";
import { HoverVideo } from "@/components/fx/hover-video";
import { Tilt } from "@/components/fx/tilt";
import { Scramble } from "@/components/fx/scramble";
import { CopyChip } from "@/components/fx/copy";
import { Constellation } from "@/components/fx/constellation";
import { Accordion } from "@/components/fx/accordion";
import { breadcrumbJsonLd } from "@/lib/seo";

/* ============================================================================
   /defend — a PREVIEW product page. Defend is in design, ahead of the pilot
   cohort: nothing here ships today, and the copy says so. The page is the
   design written down — one gateway in front of the app, five defences, a
   decoy company six levels deep. Noindex: a preview is not a promise a
   search engine should index. Meridian is a fictional target throughout.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Harch Defend: Trap AI Pentest Agents, Keep Your Users | Harch",
  description:
    "Harch Defend sits in front of your app, tells people from AI pentest agents in milliseconds, and answers the agents with a fake company. Preview — Defend is in design, ahead of cohort 01.",
  alternates: { canonical: "/defend" },
  robots: { index: false, follow: false },
};

/* --------------------------------------------------------------- data -- */

/* the five defences — everything happens at one seam in front of the app */
const DEFENCES = [
  {
    n: "01",
    title: "Tells people from agents",
    text: "Every request is classified in milliseconds: a person on a phone, a script, or an AI pentest agent working through your app. The verdict decides what answers.",
  },
  {
    n: "02",
    title: "Answers agents with a fake company",
    text: "Anything classified as an agent is served the decoy: a coherent company — logins, dashboards, files, exports — six levels deep, with no real data behind any of it.",
  },
  {
    n: "03",
    title: "Refuses scanners on request one",
    text: "Exploit scanners announce themselves in their first requests. Defend refuses them right there, instead of letting them enumerate your app at their own pace.",
  },
  {
    n: "04",
    title: "Never touches real users",
    text: "People get the real application, unslowed and unchanged. The maze is served only to machines that asked for it.",
  },
  {
    n: "05",
    title: "Keeps the transcript",
    text: "Every probe, every fake answer, every dead end lands in one timeline: what asked, what it saw, how far it got — evidence you can read, not a counter.",
  },
];

/* the deception sequence — probe, fake company, maze */
const SEQUENCE = [
  {
    n: "01",
    title: "The probe lands",
    text: "The first requests read like a scout's: version files, admin paths, backup extensions. The classifier names the visitor in milliseconds — before the second request fires.",
  },
  {
    n: "02",
    title: "The fake company answers",
    text: "The decoy holds together six levels deep: a login that accepts the agent, dashboards that render, records that reference themselves. Every click confirms the fiction.",
  },
  {
    n: "03",
    title: "The maze has no way out",
    text: "Every route leads deeper in, never through. The agent spends its run budget mapping synthetic ground, and files its findings about a company that does not exist.",
  },
];

const SCANNERS = [
  {
    n: "01",
    title: "The signature is the tell",
    text: "/.env, /wp-admin, /actuator/heapdump — paths no human ever typed. The first request names the tool, often down to its version.",
  },
  {
    n: "02",
    title: "Refused, not tarpitted",
    text: "A tarpit teaches the operator to come back slower. A refusal on request one says the door is watched — without spending your bandwidth pretending otherwise.",
  },
  {
    n: "03",
    title: "The enumeration never starts",
    text: "Every request a scanner does not get answered is budget it cannot spend on you. The map it wanted to build never gets its first coordinate.",
  },
];

const MAZE = [
  {
    n: "01",
    title: "Coherent at every depth",
    text: "Consistent naming, working flows, records that reference themselves. An agent that cross-checks its findings finds no seam — the fiction is built to be cross-checked.",
  },
  {
    n: "02",
    title: "Six levels, all of them working",
    text: "Login, dashboard, records, exports, admin, audit log — the levels exist and connect. The agent goes deeper because deeper keeps working.",
  },
  {
    n: "03",
    title: "The real app never answers",
    text: "While the agent explores the decoy, your application serves your users and never sees the request. The attack lands in a copy of the world.",
  },
];

const DEPLOY = [
  {
    n: "01",
    title: "A route, not a re-architecture",
    text: "Point your domain at the Defend gateway; it forwards to your origin. Your application keeps running exactly as it is — the seam is in front, not inside.",
  },
  {
    n: "02",
    title: "Nothing installed",
    text: "No agents on your hosts, no SDK in your code, no changes to your builds. The gateway is the only new thing, and it can be routed around in one DNS change.",
  },
  {
    n: "03",
    title: "Sits at your edge",
    text: "Classification happens where your TLS already terminates — before a request reaches your origin — so the verdict costs your servers nothing.",
  },
];

const PEOPLE = [
  {
    n: "01",
    title: "No hacking back",
    text: "The gateway answers requests; it never originates attacks. Nothing is sent toward the operator — no exploits, no unmasking, no countermeasures. The attack wastes itself; nobody gets punished.",
  },
  {
    n: "02",
    title: "No real data in the fake",
    text: "The decoy is synthetic end to end. No user records, no credentials, no production excerpts — a full breach of the decoy is a breach of nothing.",
  },
  {
    n: "03",
    title: "Honesty for people",
    text: "Any human who reaches the gateway — a lost visitor, a researcher, your own engineer — can be told plainly that they reached a decoy. The deception is for machines; the truth is for people.",
  },
];

const MONITOR = [
  {
    n: "01",
    title: "Watch",
    text: "Monitor mode classifies everything and changes nothing. You see the verdicts land — people, scripts, agents — and the probes already knocking at your door.",
  },
  {
    n: "02",
    title: "Tune",
    text: "Name the machines you trust, review the verdicts you disagree with. The classifier earns confidence on your traffic — not on a benchmark we could cherry-pick.",
  },
  {
    n: "03",
    title: "Arm",
    text: "When you trust the verdicts, the decoy starts answering agents. From that moment, an attacker's map of your application is a map of a place that does not exist.",
  },
];

const FAQ = [
  {
    q: "Does Defend exist today?",
    a: "No. Defend is in design — this page is the design, written down. The attack side of Harch is further along: the attack engine for live web applications is in the lab now, and the pilot cohort opens early 2027. When Defend reaches the pilot, this page and the demo will say so in the same plain words — no quiet rewrites.",
  },
  {
    q: "What happens to my real users while it runs?",
    a: "That is the first constraint of the design, not an afterthought: people get the real application, served at full speed, and the decoy is only ever served to traffic classified as machine. The classifier is designed to decide in milliseconds at the gateway — but until Defend ships and is measured on real traffic, milliseconds is a design target, not a benchmark, and we will not pretend otherwise.",
  },
  {
    q: "Isn't serving a fake app to attackers risky?",
    a: "The decoy is synthetic from end to end — no user records, no credentials, no production data — so a breach of the decoy is a breach of nothing. The real risk is your own team mistaking decoy traffic for real, and monitor mode plus the transcript exist to keep the two separated at all times.",
  },
  {
    q: "Could it be used against Harch's own attack agents?",
    a: "That is the acceptance test we intend to hold it to: the same lab builds the attack agents and the gateway, so the deception has to survive an attacker that knows exactly how it works. If it does not, we would rather find that out ourselves — and say so — than let a customer find it in production.",
  },
];

/* FAQPage schema — the same one the visible Accordion carries (one
   emission, the machines' grammar) */
const faqLd = {
  "@context": "https://schema.org",
  "@type": "FAQPage",
  mainEntity: FAQ.map((f) => ({
    "@type": "Question",
    name: f.q,
    acceptedAnswer: { "@type": "Answer", text: f.a },
  })),
};

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Home", href: "/" },
  { name: "Defend", href: "/defend" },
]);

/* ---------------------------------------------------- page-local pieces -- */

/* the deploy card — the one command, as designed (illustrative). Chantier
   186: the card leans into the pointer, the title resolves from glyphs on
   hover, and the command itself is one click from the clipboard. */
function DeployCard() {
  return (
    <Tilt max={3} className="h-full">
      <div className="night rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)]">
        <div className="flex items-center gap-3 px-3.5 py-2 border-b border-nline bg-night-2/60">
          <span className="flex gap-1.5 shrink-0" aria-hidden="true">
            <i className="w-2 h-2 rounded-full bg-err-n/70" />
            <i className="w-2 h-2 rounded-full bg-warn-n/70" />
            <i className="w-2 h-2 rounded-full bg-ok-n/70" />
          </span>
          <span
            data-fx-host
            className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3 truncate cursor-default"
          >
            <Scramble text="harch defend — deploy" trigger="hover" duration={420} />
          </span>
          <span className="ml-auto shrink-0">
            <CopyChip value="harch defend deploy --front checkout.meridian.shop" label="copy" />
          </span>
        </div>
        <div className="px-3.5 sm:px-4 py-3.5 font-mono text-[0.6875rem] sm:text-[0.75rem] leading-[1.9]">
          <p className="text-cream">
            <span className="text-acid-night">▸ </span>
            harch defend deploy --front checkout.meridian.shop
          </p>
          <p className="text-cream-2">gateway live · monitor mode · zero requests answered by the decoy yet</p>
          <p className="text-cream-3">next: harch defend arm --when-you-trust-it</p>
          <p className="text-cream-3" aria-hidden="true">
            <span className="text-acid-night">▸</span> <span className="caret" />
          </p>
        </div>
      </div>
    </Tilt>
  );
}

/* --------------------------------------------------------------- page -- */

export default function DefendPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      {/* chantier 186 — the fold: the rail id wraps the hero; both CTAs pull
          to the cursor */}
      <section id="sec-fold" data-rail-section="the fold">
        <PageHero
          kicker="Defend — preview"
          title="Trap agents."
          titleAccent="Keep users."
          sub="Harch Defend sits in front of your app, tells people from AI pentest agents in milliseconds, and answers the agents with a fake company."
          status={{
            tone: "neutral",
            label: "Preview — in design, before cohort 01",
            note: "Defend does not ship today — this page is the design, written down",
          }}
          ctas={
            <>
              <Magnetic strength={5} scale>
                <Link href="/demo" className="btn-hero btn-hero-fill">
                  Request access
                </Link>
              </Magnetic>
              <Magnetic strength={4}>
                <Link href="/attack" className="btn-hero btn-hero-line">
                  See the attack side
                </Link>
              </Magnetic>
            </>
          }
        />
      </section>

      {/* A — one gateway, five defences */}
      <section id="sec-gateway" data-rail-section="the gateway" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The gateway"
            title="One gateway."
            accent="Five defences."
            sub="Defend is being built as a single seam in front of your application. Everything it does — the classification, the deception, the refusal — happens there, with no agents to install and no changes to your app."
          />
          {/* chantier 186 — the defences read as live stations: an ink rail
              pins the row under the pointer */}
          <div className="hairline-t">
            <HoverRows rows={DEFENCES} />
          </div>
        </div>
      </section>

      {/* the light body breaks into the night deception band */}
      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* B — the deception sequence */}
      <section id="sec-deception" data-rail-section="the sequence" className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="The deception sequence"
            title="From first probe"
            accent="to fake finding."
            sub="The sequence Defend is being built to run: an agent arrives, the gateway answers with the fake company, and the agent files its report about a place that does not exist."
          />
          <div className="grid lg:grid-cols-[1fr_1.25fr] gap-10 items-start">
            {/* chantier 186 — the sequence stations pin a cream rail at
                night, same grammar as the gateway rows */}
            <div className="hairline-t">
              <HoverRows rows={SEQUENCE} night />
            </div>
            <Reveal delay={140} className="lg:sticky lg:top-24 min-w-0">
              {/* the endpoint plate — the real ground the gateway watches:
                your users&apos; devices, served the real app while the agents
                wander the decoy (chantier 184: the plate replaces the
                simulated transcript) */}
              <PhotoFrame
                src="/media/img/cat-endpoint.jpg"
                alt="An office desk — a user at her laptop, the endpoint watched"
                tint="soft"
                scrim
                className="aspect-[16/10]"
              >
                <p className="absolute left-3.5 bottom-3 z-[3] font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-white/95 drop-shadow-[0_1px_6px_rgba(14,13,11,0.85)]">
                  your users&apos; devices — the endpoint, watched
                </p>
                {/* chantier 186 — the keyboard loop rides a parallax chip
                    inside the plate: people keep typing, the real app keeps
                    answering */}
                <Parallax speed={14} className="hidden sm:block absolute bottom-3 right-3 z-[4] w-[128px] lg:w-[140px]">
                  <HoverVideo
                    src="/media/video/loop-keyboard.mp4"
                    poster="/media/video/loop-keyboard-poster.webp"
                    caption="the real app"
                    className="aspect-[4/3] !rounded-[10px]"
                  />
                </Parallax>
              </PhotoFrame>
              <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
                Illustrative — Defend is in design · Meridian is a fictional target
              </p>
            </Reveal>
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* C — scanners */}
      <section id="sec-scanners" data-rail-section="scanners" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The opening moves"
            title="Exploit scanners."
            accent="Refused on request one."
            sub="Scanners cannot hide their opening moves: well-known paths, version files, admin panels nothing ever linked. Defend is being built to refuse at the first request — no tarpit, no slow drip of 404s, no letting the tool set the pace."
          />
          <FeatureGrid items={SCANNERS} />
        </div>
      </section>

      {/* D — agents lost in the fake app */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The maze"
            title="AI pentest agents."
            accent="Lost in a fake app."
            sub="An agent's pentest is only as good as the ground it stands on. Defend's decoy is being built to be indistinguishable from your app at every depth the agent checks — and empty of anything real."
          />
          <FeatureGrid items={MAZE} />
        </div>
      </section>

      {/* E — deployment */}
      <section id="sec-deploy" data-rail-section="deployment" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Deployment"
            title="One command."
            accent="Live in a minute."
            sub="Defend is being built to deploy as a gateway in front of what you already run — a route change, not a re-architecture. Nothing to install on your hosts, nothing to weave into your code."
          />
          <div className="grid lg:grid-cols-[1fr_1.25fr] gap-10 items-start">
            <div className="hairline-t">
              {DEPLOY.map((d) => (
                <FeatureRow key={d.n} n={d.n} title={d.title} text={d.text} />
              ))}
            </div>
            <Reveal delay={140} className="lg:sticky lg:top-24">
              <DeployCard />
              <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                Illustrative — the deploy flow as designed · Defend is in design, before cohort 01
              </p>
            </Reveal>
          </div>
        </div>
      </section>

      {/* the light body breaks into the night ethics band */}
      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* F — the line we hold — chantier 186: the ethics band breathes with
          the estate lattice, the nodes leaning away from the cursor */}
      <section id="sec-line" data-rail-section="the line we hold" className="night bg-night bg-dots-night relative overflow-hidden">
        <div aria-hidden="true" className="absolute inset-0">
          <Constellation tone="night" density={16} className="h-full" linkDist={130} />
        </div>
        <div className="container-h py-section relative">
          <SectionHead
            night
            kicker="The line we hold"
            title="Built to protect people."
            accent="Not to punish them."
            sub="A deception gateway could be built cruel: unmask the operator, poison their model, retaliate down the wire. Defend is not being built that way — and this section is the line we intend to be held to."
          />
          <FeatureGrid night items={PEOPLE} />
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* G — start in monitor mode */}
      <section id="sec-rollout" data-rail-section="rollout" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Rollout"
            title="Start in monitor mode."
            accent="Arm when you trust it."
            sub="Deception with an untested classifier is a risk to your own users. Defend is being built to earn its way in: watch first, tune, then arm — and only while the transcript says it is working."
          />
          {/* chantier 186 — watch, tune, arm: the rollout reads as live
              stations under the pointer */}
          <div className="hairline-t">
            <HoverRows rows={MONITOR} />
          </div>
        </div>
      </section>

      {/* chantier 186 — the FAQ keeps its exact copy and schema, and gains
          the measured Accordion in place of the static details list */}
      <section id="sec-questions" data-rail-section="the questions" className="bg-paper hairline-b">
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faqLd) }} />
        <div className="container-h py-16 lg:py-20">
          <div className="grid lg:grid-cols-[1fr_1.6fr] gap-10">
            <Reveal>
              <p className="kicker mb-5">Questions, answered</p>
              <h2 className="display-3">
                The honest answers.
              </h2>
            </Reveal>
            <Reveal delay={100}>
              <Accordion items={FAQ} tone="paper" />
            </Reveal>
          </div>
        </div>
      </section>

      <ClosingCta
        title="Watch the agents arrive."
        accent="Then decide what they see."
        sub="Defend is in design, ahead of cohort 01. Request access and we will walk you through both sides of the house — the attack agents in the lab, and the gateway on the drawing board."
        secondary={{ label: "See the attack side", href: "/attack" }}
      />
    </>
  );
}
