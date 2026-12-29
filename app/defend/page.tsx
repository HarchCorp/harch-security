import type { Metadata } from "next";
import Link from "next/link";
import {
  SectionHead,
  FeatureRow,
  FeatureGrid,
  FaqBlock,
  ClosingCta,
} from "@/components/page";
import { HeroPair, Btn, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { Terminal } from "@/components/mocks/terminal";
import { DefendConsole } from "@/components/mocks/defend-console";
import { PixelBand } from "@/components/fx/pixel-band";
import { PixelField } from "@/components/fx/pixel-field";
import { CountUp } from "@/components/fx/count-up";
import { breadcrumbJsonLd } from "@/lib/seo";

/* ============================================================================
   /defend — a PREVIEW product page. Defend is in design, ahead of the pilot
   cohort: nothing here ships today, and the copy says so. The page is the
   design written down — one gateway in front of the app, five defences, a
   decoy company six levels deep — and now the machine is operable: the
   console at the fold runs the illustrative night, filter by filter.
   Noindex: a preview is not a promise a search engine should index.
   Meridian is a fictional target throughout.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Harch Defend: Trap AI Pentest Agents, Keep Your Users | Harch",
  description:
    "Harch Defend sits in front of your app, tells people from AI pentest agents in milliseconds, and answers the agents with a fake company. Preview — Defend is in design, ahead of cohort 01.",
  alternates: { canonical: "/defend" },
  robots: { index: false, follow: false },
};

/* --------------------------------------------------------------- data -- */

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

/* the lab band — the same scanners, two doors. Every number is the
   illustrative Meridian lab run; the caption says so in plain words. */
const LAB_STATS = [
  { to: 1940, label: "scanner requests refused on request one", note: "of 1,940 fired at the gateway" },
  { to: 1712, label: "requests answered by the decoy", note: "six levels deep, none real" },
  { to: 34, label: "fake findings filed about the decoy", note: "about a company that does not exist" },
  { to: 6, label: "agent hours absorbed by the maze", note: "run budget spent on synthetic ground" },
  { to: 0, label: "real findings behind the gateway", note: "the app never answered an agent" },
  { to: 11, label: "findings in the control run", note: "the same scanners, the origin direct" },
];

/* the cross-sell — the attack side of the house */
const CROSS_SELL = [
  { n: "01", title: "Black-box pentest", clause: "the running app", href: "/products/black-box-pentest" },
  { n: "02", title: "White-box analysis", clause: "the source", href: "/products/white-box-pentest" },
  { n: "03", title: "Continuous code review", clause: "each merge", href: "/products/pr-review" },
  { n: "04", title: "Cloud attack paths", clause: "the cloud underneath", href: "/products/cloud-security" },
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
  {
    q: "What does monitor mode actually change?",
    a: "Nothing about your traffic — and everything about what you can see. In monitor the gateway classifies, logs and reports, but every request still reaches your app untouched. You watch the verdicts land for as long as it takes to trust them; only then does arming the decoy become a decision instead of a leap.",
  },
  {
    q: "Where would the gateway run?",
    a: "The design target is the edge you already have: a worker or WAF rule where TLS terminates, a container beside your load balancer, or DNS — the seam is a route, not an architecture. Planned surfaces will be named on the status page as they land, not before.",
  },
];

/* the trail — one crumb pair for the machines (SERP + answer engines) */
const crumbLd = breadcrumbJsonLd([
  { name: "Home", href: "/" },
  { name: "Defend", href: "/defend" },
]);

/* ---------------------------------------------------- page-local pieces -- */

/* the deploy card — the one command, as designed (illustrative) */
function DeployCard() {
  return (
    <div className="night rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)]">
      <div className="flex items-center gap-3 px-3.5 py-2 border-b border-nline bg-night-2/60">
        <span className="flex gap-1.5 shrink-0" aria-hidden="true">
          <i className="w-2 h-2 rounded-full bg-err-n/70" />
          <i className="w-2 h-2 rounded-full bg-warn-n/70" />
          <i className="w-2 h-2 rounded-full bg-ok-n/70" />
        </span>
        <span className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3 truncate">
          harch defend — deploy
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
  );
}

/* the rollout card — the console's own posture, as a timeline */
function RolloutCard() {
  return (
    <div className="night rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)]">
      <div className="flex items-center justify-between gap-3 px-3.5 py-2 border-b border-nline bg-night-2/60">
        <span className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">
          harch defend — posture
        </span>
        <span className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ok-n">
          monitor
        </span>
      </div>
      <div className="p-4 space-y-2.5 font-mono text-[0.6875rem] leading-[1.9]">
        {[
          { t: "00:00", line: "gateway answers nothing yet · verdicts land in the transcript", tone: "text-cream-2" },
          { t: "day 3", line: "verdicts reviewed · 0 disagreements on your traffic", tone: "text-cream-2" },
          { t: "day 9", line: "decoy armed for scanners only · agents still pass", tone: "text-cream-2" },
          { t: "day 14", line: "decoy armed for agents · the maze takes its first visitor", tone: "text-acid-night" },
        ].map((r) => (
          <p key={r.t} className="flex gap-3">
            <span className="w-12 shrink-0 text-cream-3">{r.t}</span>
            <span className={r.tone}>{r.line}</span>
          </p>
        ))}
        <p className="pt-1 text-cream-3 text-[0.5625rem] uppercase tracking-[0.1em]">
          illustrative — the rollout as designed
        </p>
      </div>
    </div>
  );
}

/* --------------------------------------------------------------- page -- */

export default function DefendPage() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbLd) }} />
      {/* the hero — text at the measured scale, then the machine itself:
          the console runs the illustrative night in full, never cropped */}
      <section className="night bg-night relative overflow-hidden">
        <PixelField variant="hero" beamDeg={24} />
        <div
          aria-hidden="true"
          className="pointer-events-none absolute inset-0"
          style={{
            background:
              "radial-gradient(880px 460px at 50% 78%, rgba(255,255,255,0.075), transparent 60%), radial-gradient(640px 380px at 12% 24%, rgba(255,255,255,0.045), transparent 58%)",
          }}
        />
        <div className="container-h relative pt-8 lg:pt-12 pb-section">
          <Reveal delay={40}>
            <p className="kicker kicker-acid mb-5">Defend — preview</p>
            <h1 className="display-xl text-cream text-balance">
              Trap agents.
              <br />
              <span className="text-[#c5c7cd]">Keep users.</span>
            </h1>
          </Reveal>
          <Reveal delay={140}>
            <p className="mt-5 text-[1.0625rem] leading-[1.6] text-cream-2 max-w-[40rem]">
              Harch Defend sits in front of your app, tells people from AI
              pentest agents in milliseconds, and answers the agents with a
              fake company.
            </p>
          </Reveal>
          <Reveal delay={200}>
            <div className="mt-6 flex flex-wrap gap-3">
              <HeroPair
                primary="Request access"
                primaryHref="/demo"
                secondary="See the attack side"
                secondaryHref="/attack"
              />
            </div>
          </Reveal>
          <Reveal delay={260}>
            <p className="mt-6 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Preview — in design, before cohort 01 · this page is the design, written down
            </p>
          </Reveal>
          <Reveal delay={320} className="mt-10">
            <DefendConsole />
          </Reveal>
        </div>
      </section>

      {/* the night hero exits through the page divider into the light body */}
      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* A — one gateway, five defences */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The gateway"
            title="One gateway."
            accent="Five defences."
            sub="Defend is being built as a single seam in front of your application. Everything it does — the classification, the deception, the refusal — happens there, with no agents to install and no changes to your app."
          />
          <div className="hairline-t">
            {DEFENCES.map((d) => (
              <FeatureRow key={d.n} n={d.n} title={d.title} text={d.text} />
            ))}
          </div>
        </div>
      </section>

      {/* the light body breaks into the night deception band */}
      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* B — the deception sequence */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <SectionHead
            night
            kicker="The deception sequence"
            title="From first probe"
            accent="to fake finding."
            sub="The sequence Defend is being built to run: an agent arrives, the gateway answers with the fake company, and the agent files its report about a place that does not exist."
          />
          <div className="grid lg:grid-cols-[1fr_1.25fr] gap-10 items-start">
            <div className="hairline-t">
              {SEQUENCE.map((s) => (
                <FeatureRow key={s.n} night n={s.n} title={s.title} text={s.text} />
              ))}
            </div>
            <Reveal delay={140} className="lg:sticky lg:top-24">
              <Terminal
                title="harch defend — transcript · agent 0x2f"
                lines={[
                  { t: "cmd", text: "harch defend tail --agent 0x2f" },
                  { t: "dim", text: "# the transcript the gateway kept — probe to fake finding" },
                  { t: "out", text: "GET /.env → classified: agent, not a person · decoy engaged" },
                  { t: "out", text: "serve  decoy level 1 — login accepts the offered credentials" },
                  { t: "out", text: "agent  walks dashboard → records → exports · every link resolves" },
                  { t: "out", text: "serve  decoy level 6 — export queue · every job hangs by design" },
                  { t: "ok", text: "agent 0x2f filed 03 findings — all about the fake company" },
                  { t: "ok", text: "real app: zero agent requests answered · users unaffected" },
                ]}
              />
              <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
                Illustrative — Defend is in design · Meridian is a fictional target
              </p>
            </Reveal>
          </div>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* C — scanners */}
      <section className="bg-paper hairline-b">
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

      {/* E — deployment: two rows, the command and the rollout */}
      <section className="bg-paper hairline-b">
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
            <div className="space-y-6 lg:pt-2">
              <Reveal delay={140}>
                <DeployCard />
              </Reveal>
              <Reveal delay={220}>
                <RolloutCard />
              </Reveal>
              <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                Illustrative — the deploy and rollout as designed · Defend is in design, before cohort 01
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* the light body breaks into the night lab band — the same scanners,
          two doors: the origin direct, then the gateway in front */}
      <PixelBand size="page" brick="var(--color-paper)" ground="var(--color-night)" />

      {/* F — the lab band */}
      <section className="night bg-night bg-dots-night">
        <div className="container-h py-section">
          <div className="grid lg:grid-cols-[0.9fr_1.1fr] gap-12 items-start">
            <SectionHead
              night
              kicker="The lab run"
              title="Make every attack"
              accent="cost them, not you."
              sub="One illustrative Meridian lab run: the same scanner fleet pointed at the unprotected origin, then at the gateway. The numbers are the run's, not a benchmark — and the caption says so."
            />
            <div className="grid grid-cols-2 sm:grid-cols-3 gap-x-8 gap-y-10">
              {LAB_STATS.map((s, i) => (
                <Reveal key={s.label} delay={i * 70}>
                  <p className="font-display text-[clamp(2.25rem,4.5vw,3.5rem)] leading-none text-cream">
                    <CountUp to={s.to} />
                  </p>
                  <p className="mt-2.5 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-acid-night">
                    {s.label}
                  </p>
                  <p className="mt-1 font-mono text-[0.5rem] tracking-[0.08em] uppercase text-cream-3">
                    {s.note}
                  </p>
                </Reveal>
              ))}
            </div>
          </div>
          <Reveal delay={200}>
            <p className="mt-12 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
              Lab run · Meridian decoy · illustrative — Defend is in design; these are design targets, not shipped results
            </p>
          </Reveal>
        </div>
      </section>

      <PixelBand size="page" brick="var(--color-night)" ground="var(--color-paper)" />

      {/* G — the line we hold */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="The line we hold"
            title="Built to protect people."
            accent="Not to punish them."
            sub="A deception gateway could be built cruel: unmask the operator, poison their model, retaliate down the wire. Defend is not being built that way — and this section is the line we intend to be held to."
          />
          <FeatureGrid items={PEOPLE} />
        </div>
      </section>

      {/* H — start in monitor mode */}
      <section className="bg-paper-2 hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Rollout"
            title="Start in monitor mode."
            accent="Arm when you trust it."
            sub="Deception with an untested classifier is a risk to your own users. Defend is being built to earn its way in: watch first, tune, then arm — and only while the transcript says it is working."
          />
          <div className="hairline-t">
            {MONITOR.map((m) => (
              <FeatureRow key={m.n} n={m.n} title={m.title} text={m.text} />
            ))}
          </div>
        </div>
      </section>

      {/* I — the rest of the house: the attack side */}
      <section className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="One house"
            title="The attack side"
            accent="is the other half."
            sub="Defend exists because the same lab builds the attackers. The four ways in below are that side of the house — each one finding what the gateway will one day have to survive."
          />
          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
            {CROSS_SELL.map((w, i) => (
              <Reveal key={w.n} delay={i * 70}>
                <Link
                  href={w.href}
                  className="group panel p-5 h-full flex flex-col justify-between gap-8 hover:border-hairline-2 transition-colors"
                >
                  <span className="flex items-center justify-between">
                    <span className="font-mono text-[0.625rem] tracking-[0.14em] text-ink-3 transition-colors group-hover:text-ink">
                      {w.n}
                    </span>
                    <ArrowRight className="h-3.5 w-3.5 text-ink-3 opacity-40 transition-all group-hover:translate-x-0.5 group-hover:text-ink group-hover:opacity-100" />
                  </span>
                  <span>
                    <span className="block font-display text-[0.9375rem] leading-snug text-ink">
                      {w.title}
                    </span>
                    <span className="mt-1 block font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">
                      {w.clause}
                    </span>
                  </span>
                </Link>
              </Reveal>
            ))}
          </div>
          <Reveal delay={280}>
            <p className="mt-8">
              <Btn href="/products" variant="ghost">See the whole platform</Btn>
            </p>
          </Reveal>
        </div>
      </section>

      <FaqBlock items={FAQ} />

      <ClosingCta
        title="Watch the agents arrive."
        accent="Then decide what they see."
        sub="Defend is in design, ahead of cohort 01. Request access and we will walk you through both sides of the house — the attack agents in the lab, and the gateway on the drawing board."
        secondary={{ label: "See the attack side", href: "/attack" }}
      />
    </>
  );
}
