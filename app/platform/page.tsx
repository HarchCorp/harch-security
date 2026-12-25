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
import { Btn, Chip, ArrowRight } from "@/components/ui";
import { Reveal } from "@/components/reveal";

/* ============================================================================
   /platform — overview. One platform, four ways in.
   Every mock below is illustrative; Meridian is a fictional target.
   ========================================================================== */

export const metadata: Metadata = {
  title: "Platform",
  description:
    "One platform, four ways in: black-box pentest, white-box analysis, continuous code review and cloud attack paths — every finding with the proof behind it.",
  alternates: { canonical: "/platform" },
};

/* ------------------------------------------------- mock: findings queue -- */

function QueueMock() {
  return (
    <div className="night rounded-[3px] border border-nline bg-night overflow-hidden font-mono text-[0.6875rem]">
      <div className="px-3.5 py-2 border-b border-nline flex items-center justify-between gap-3 text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">
        <span>queue · checkout.meridian.shop</span>
        <span className="text-acid-night">run #12 live</span>
      </div>
      <div className="px-3.5 py-3.5 flex flex-col gap-3">
        <div className="flex flex-wrap items-center justify-between gap-x-3 gap-y-1.5">
          <span className="text-cream">IDOR on /api/v1/orders/:id</span>
          <Chip tone="proof" className="!text-[0.625rem] !px-1.5 !py-0.5">reproduced with proof</Chip>
        </div>
        <div className="flex flex-wrap items-center justify-between gap-x-3 gap-y-1.5 border-t border-nline pt-3">
          <span className="text-cream-3 line-through decoration-cream-3/50">
            coupon applied twice at checkout
          </span>
          <Chip tone="dropped" dot={false} className="!text-[0.625rem] !px-1.5 !py-0.5">
            dropped — didn&apos;t reproduce
          </Chip>
        </div>
      </div>
    </div>
  );
}

/* --------------------------------------------------- mock: cloud path -- */

function PathMock() {
  return (
    <div className="rounded-[3px] border border-nline bg-night overflow-hidden">
      <div className="px-3 py-1.5 border-b border-nline font-mono text-[0.5625rem] text-cream-3">
        internet → data · 3 hops
      </div>
      <svg
        viewBox="0 0 240 64"
        className="w-full block"
        role="img"
        aria-label="Cloud attack path from the internet, through a workload and a role, to data — with a choke point on the role"
      >
        <path
          d="M 24 38 C 52 38 64 20 92 20 C 120 20 132 38 160 38 C 176 38 188 20 216 20"
          stroke="#333028"
          strokeWidth="1.5"
          fill="none"
        />
        <circle cx="24" cy="38" r="5" fill="#1b1917" stroke="#d4f34a" strokeWidth="1.2" />
        <circle cx="92" cy="20" r="5" fill="#1b1917" stroke="#4a453d" strokeWidth="1.2" />
        <circle cx="160" cy="38" r="5" fill="#1b1917" stroke="#e0a35c" strokeWidth="1.4" />
        <circle cx="216" cy="20" r="5" fill="#1b1917" stroke="#e08585" strokeWidth="1.2" />
        <line x1="160" y1="18" x2="160" y2="29" stroke="#e0a35c" strokeWidth="1" strokeDasharray="2 3" opacity=".6" />
        <text x="160" y="12" textAnchor="middle" fontSize="8.5" fill="#e0a35c" fontFamily="var(--font-mono)">
          choke point
        </text>
        <text x="24" y="57" textAnchor="middle" fontSize="9" fill="#948e83" fontFamily="var(--font-mono)">
          internet
        </text>
        <text x="92" y="9" textAnchor="middle" fontSize="9" fill="#948e83" fontFamily="var(--font-mono)">
          workload
        </text>
        <text x="160" y="57" textAnchor="middle" fontSize="9" fill="#948e83" fontFamily="var(--font-mono)">
          role
        </text>
        <text x="216" y="9" textAnchor="middle" fontSize="9" fill="#948e83" fontFamily="var(--font-mono)">
          data
        </text>
      </svg>
    </div>
  );
}

/* ---------------------------------------------------- mock: PR review -- */

function DiffMock() {
  return (
    <div className="rounded-[3px] border border-nline bg-night overflow-hidden font-mono text-[0.625rem] leading-[1.9]">
      <div className="px-3 py-1.5 border-b border-nline text-cream-3">PR #488 — fix order lookup</div>
      <p className="px-3 text-err-n bg-err-n/10">- where: {"{ id: req.params.id }"}</p>
      <p className="px-3 text-ok-n bg-ok-n/10">+ where: {"{ id, orgId: req.org.id }"}</p>
      <p className="px-3 py-1.5 text-acid-night border-t border-nline">✓ gate: proof replayed</p>
    </div>
  );
}

/* ------------------------------------------------------- surfaces data -- */

const SURFACES = [
  {
    href: "/platform/black-box",
    label: "Web app — pentest",
    mock: <QueueMock />,
    text: "The agent walks the live app like a user. Only what reproduces reaches your queue — the rest is dropped on the floor.",
  },
  {
    href: "/platform/cloud",
    label: "Cloud — attack path",
    mock: <PathMock />,
    text: "Misconfigurations stop being alert counts. Exposure, identities and permissions join into the routes that reach your data.",
  },
  {
    href: "/platform/code-review",
    label: "Code — PR review",
    mock: <DiffMock />,
    text: "The same offensive rules, applied to every pull request before it merges — with the retest built in.",
  },
];

/* ------------------------------------------------------------- guides -- */

const GUIDES = [
  {
    href: "/guides/ai-penetration-testing",
    kicker: "Field guide · methodology",
    title: "AI penetration testing, without the magic tricks.",
    note: "What the term should mean — what a machine can do to your web app today, and where a human has to start.",
  },
  {
    href: "/guides/continuous-pentesting",
    kicker: "Field guide · operating model",
    title: "Continuous security, proven by retesting.",
    note: "The annual pentest assumed change once a year. This is the operating model that replaces a snapshot with a state.",
  },
  {
    href: "/guides/cloud-attack-paths",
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

export default function PlatformPage() {
  return (
    <>
      <PageHero
        kicker="Platform — overview"
        title="One platform. Four ways in."
        titleAccent="Outside, inside, at every merge — and across the estate."
        sub="Connect a URL, a repository or a cloud account. Harch is being built to attack what you ship, chain what it finds into paths, and land every result in one queue — proof attached."
        status={{
          tone: "neutral",
          label: "Pre-pilot — cohort 01 opens early 2027",
          note: "This page describes the platform being built; the status page tracks what exists today.",
        }}
        ctas={
          <>
            <Btn href="/contact" dots>Request access</Btn>
            <Btn href="/status" variant="ghost">Platform status</Btn>
          </>
        }
      />

      {/* A — every surface, one queue */}
      <section id="surfaces" className="bg-paper hairline-b">
        <div className="container-h py-section">
          <SectionHead
            kicker="Every surface, one queue"
            title="Findings from every way in,"
            accent="ranked by what they reach."
            sub="One queue instead of four tools: each finding carries its proof, its origin and its retest status."
          />
          <div className="grid lg:grid-cols-3 gap-5">
            {SURFACES.map((s, i) => (
              <Reveal key={s.href} delay={i * 90}>
                <Link
                  href={s.href}
                  className="group panel p-5 h-full flex flex-col gap-5 hover:border-hairline-2 transition-colors"
                >
                  <p className="kicker">{s.label}</p>
                  {s.mock}
                  <div className="mt-auto">
                    <p className="text-small muted-2 leading-relaxed">{s.text}</p>
                    <p className="kicker kicker-acid mt-4 flex items-center gap-2">
                      Explore
                      <ArrowRight className="transition-transform group-hover:translate-x-1" />
                    </p>
                  </div>
                </Link>
              </Reveal>
            ))}
          </div>
          <Reveal delay={260}>
            <p className="mt-6 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — Meridian is a fictional target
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
        </div>
      </section>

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
