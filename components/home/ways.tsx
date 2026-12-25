"use client";

import { useState } from "react";
import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { ArrowRight } from "@/components/ui";

/* ------------------------------------------------------------ ways in -- */

function MiniBrowser() {
  return (
    <div className="border border-nline bg-night rounded-[3px] overflow-hidden">
      <div className="flex items-center gap-1.5 px-2.5 py-1.5 border-b border-nline">
        <i className="w-1.5 h-1.5 rounded-full bg-nline-2" />
        <i className="w-1.5 h-1.5 rounded-full bg-nline-2" />
        <i className="w-1.5 h-1.5 rounded-full bg-nline-2" />
        <span className="ml-2 font-mono text-[0.5625rem] text-cream-3 bg-night-3 rounded-[2px] px-2 py-0.5">
          checkout.meridian.shop
        </span>
      </div>
      <div className="relative px-3 py-4 flex items-center justify-between">
        <div className="flex flex-col gap-1.5 w-2/3">
          <i className="h-1.5 bg-night-3 rounded-full w-full" />
          <i className="h-1.5 bg-night-3 rounded-full w-5/6" />
          <i className="h-1.5 bg-acid-night/50 rounded-full w-2/3" />
        </div>
        <svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true">
          <circle cx="17" cy="17" r="11" stroke="#d4f34a" strokeWidth="1.2" fill="none" />
          <path d="M17 2v6M17 26v6M2 17h6M26 17h6" stroke="#d4f34a" strokeWidth="1.2" />
          <circle cx="17" cy="17" r="1.6" fill="#d4f34a" />
        </svg>
      </div>
    </div>
  );
}

function MiniCode() {
  return (
    <div className="border border-nline bg-night rounded-[3px] px-3 py-3.5 font-mono text-[0.5625rem] leading-[1.9]">
      <p className="text-cream-3">router.get(&quot;/orders/:id&quot;, …)</p>
      <p className="text-cream-3 pl-3">const order = await db.find({ "{ id }" })</p>
      <p className="pl-3 text-warn-n bg-warn-n/10 inline-block px-1">← no orgId scope</p>
      <p className="text-cream-3 pl-3">res.json(order)</p>
    </div>
  );
}

function MiniDiff() {
  return (
    <div className="border border-nline bg-night rounded-[3px] overflow-hidden font-mono text-[0.5625rem] leading-[1.9]">
      <div className="px-3 py-1.5 border-b border-nline text-cream-3">PR #488 — fix order lookup</div>
      <p className="px-3 text-err-n bg-err-n/10">- where: {"{ id: req.params.id }"}</p>
      <p className="px-3 text-ok-n bg-ok-n/10">+ where: {"{ id, orgId: req.org.id }"}</p>
      <p className="px-3 py-1.5 text-acid-night border-t border-nline">✓ harch: proof replayed — closed</p>
    </div>
  );
}

function MiniGraph() {
  return (
    <div className="border border-nline bg-night rounded-[3px] overflow-hidden">
      <div className="px-3 py-1.5 border-b border-nline font-mono text-[0.5625rem] text-cream-3">
        internet → exports bucket · 3 hops
      </div>
      <svg viewBox="0 0 200 56" className="w-full">
        <path d="M 20 36 C 55 36 65 18 100 18 C 135 18 145 36 180 36" stroke="#333028" strokeWidth="1.5" fill="none" />
        <circle cx="20" cy="36" r="5.5" fill="#1b1917" stroke="#d4f34a" strokeWidth="1.2" />
        <circle cx="100" cy="18" r="5.5" fill="#1b1917" stroke="#e0a35c" strokeWidth="1.2" />
        <circle cx="180" cy="36" r="5.5" fill="#1b1917" stroke="#e08585" strokeWidth="1.2" />
        <text x="100" y="46" textAnchor="middle" fontSize="9" fill="#948e83" fontFamily="var(--font-mono)">choke point</text>
      </svg>
    </div>
  );
}

const WAYS = [
  {
    href: "/platform/black-box",
    kicker: "01 — From outside",
    title: "Black-box pentest",
    text: "Your live application, attacked from the outside. The agent signs in like your users, walks your flows, and proves what it finds.",
    visual: <MiniBrowser />,
  },
  {
    href: "/platform/white-box",
    kicker: "02 — From inside",
    title: "White-box analysis",
    text: "Your code, read the way an attacker reads it — paths and intent, not a wall of static-analysis warnings.",
    visual: <MiniCode />,
  },
  {
    href: "/platform/code-review",
    kicker: "03 — At every merge",
    title: "Continuous code review",
    text: "Every pull request, checked with the same offensive rules before it merges. New doors close before they open.",
    visual: <MiniDiff />,
  },
  {
    href: "/platform/cloud",
    kicker: "04 — Across the estate",
    title: "Cloud attack paths",
    text: "Your cloud, read as a graph. Exposure, identities and permissions joined into the routes that actually reach your data.",
    visual: <MiniGraph />,
  },
];

export function WaysIn() {
  return (
    <section className="bg-paper hairline-b">
      <div className="container-h pt-section pb-20">
        <Reveal className="max-w-3xl mb-14">
          <p className="kicker mb-5">The platform</p>
          <h2 className="display-2">
            One platform. Four ways in.
            <br />
            <span className="muted">Outside, inside, at every merge — and across the estate.</span>
          </h2>
        </Reveal>
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-5">
          {WAYS.map((w, i) => (
            <Reveal key={w.href} delay={i * 80}>
              <Link
                href={w.href}
                className="group panel p-5 flex flex-col gap-5 h-full hover:border-hairline-2 hover:-translate-y-1 transition-all duration-300"
              >
                <div className="h-[118px] flex items-center transition-transform duration-300 group-hover:scale-[1.02]">{w.visual}</div>
                <div className="mt-auto">
                  <p className="kicker mb-2">{w.kicker}</p>
                  <p className="font-display text-[1.0625rem] text-ink flex items-center justify-between gap-2">
                    {w.title}
                    <ArrowRight className="shrink-0 text-ink-3 transition-all group-hover:text-ink group-hover:translate-x-1" />
                  </p>
                  <p className="text-small muted-2 mt-2 leading-relaxed">{w.text}</p>
                </div>
              </Link>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
}

/* -------------------------------------------------------- shipping -- */

type ShipStep = {
  n: string;
  title: string;
  text: string;
  detail: string[];
};

const SHIP: ShipStep[] = [
  {
    n: "01",
    title: "Map the surface",
    text: "Before the first probe, the agent knows what you own: domains, endpoints, repos, cloud accounts. Scope is drawn from reality, not from a spreadsheet.",
    detail: ["domains · checkout.meridian.shop", "endpoints · 214 mapped", "repos · 12 watched", "cloud · 03 accounts, read-only"],
  },
  {
    n: "02",
    title: "Attack like an adversary",
    text: "Runs are triggered by change — a deploy, a new domain, a merged PR — and every candidate finding is replayed before it is allowed to count.",
    detail: ["trigger: deploy #2191", "state: chaining 03 candidates", "gate: unproven → dropped", "output: findings with proof"],
  },
  {
    n: "03",
    title: "Review every merge",
    text: "The same offensive rules that drive pentests read every pull request — on the exact line, before it merges, not in next quarter's audit.",
    detail: ["PR #488 · 14 files", "flag: missing orgId scope — line 41", "suggestion: scope query by org", "gate: fix lands → check passes"],
  },
  {
    n: "04",
    title: "Trace cloud paths",
    text: "Cloud findings are joined into multi-hop routes — exposure to identity to permission to data — and ranked by what they reach, so you cut at choke points.",
    detail: ["internet → exports bucket · 3 hops", "choke point: deploy role", "cheapest cut first", "retested after every change"],
  },
  {
    n: "05",
    title: "Retest until closed",
    text: "A finding is never closed by a human's word. The proof replays on every fix until it fails — only then does the door count as shut.",
    detail: ["retest: replaying proof · 2m", "last full run: 1h 4m", "status: open until replay fails", "history: every run, kept"],
  },
];

export function ShippingSteps() {
  const [open, setOpen] = useState(0);
  return (
    <section className="bg-paper-2 hairline-b">
      <div className="container-h py-section">
        <Reveal className="max-w-3xl mb-12">
          <p className="kicker mb-5">The operating loop</p>
          <h2 className="display-2">
            Harch runs at every step
            <br />
            <span className="muted">of shipping.</span>
          </h2>
          <p className="mt-5 text-body muted-2 max-w-2xl">
            Security that happens once a year is a ritual. Security that happens on every change
            is a habit — and habits are what keep doors closed.
          </p>
        </Reveal>

        <Reveal delay={100} className="grid lg:grid-cols-[1.2fr_1fr] gap-8 items-start">
          <div className="hairline-t">
            {SHIP.map((s, i) => (
              <div key={s.n} className="hairline-b">
                <button
                  aria-expanded={open === i}
                  onClick={() => setOpen(open === i ? -1 : i)}
                  className={`w-full flex items-center gap-5 sm:gap-7 py-5 text-left transition-opacity duration-300 ${
                    open === i || open === -1 ? "opacity-100" : "opacity-60"
                  }`}
                >
                  <span className={`font-mono text-[0.8125rem] ${open === i ? "text-ink" : "text-ink-3"}`}>{s.n}</span>
                  <span className="font-display text-[1.0625rem] sm:text-[1.1875rem] text-ink flex-1">{s.title}</span>
                  <span
                    className={`text-ink-3 transition-transform duration-300 ${open === i ? "rotate-45" : ""}`}
                    aria-hidden="true"
                  >
                    <svg width="13" height="13" viewBox="0 0 12 12" fill="none">
                      <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.3" />
                    </svg>
                  </span>
                </button>
                <div className="acc-panel" data-open={open === i}>
                  <div>
                    <p className="pl-[52px] sm:pl-[68px] pr-4 pb-6 text-small muted-2 leading-relaxed max-w-xl">
                      {s.text}
                    </p>
                  </div>
                </div>
              </div>
            ))}
          </div>

          {/* synced detail panel */}
          <div className="panel-raised p-6 lg:sticky lg:top-24">
            <p className="kicker mb-4">Inside the run</p>
            <div className="night rounded-[3px] border border-nline bg-night px-4 py-4 font-mono text-[0.6875rem] leading-[2.2] text-cream-2">
              {SHIP[Math.max(open, 0)].detail.map((d, j) => (
                <p key={j} className="flex gap-3">
                  <span className="text-cream-3 shrink-0">{String(j + 1).padStart(2, "0")}</span>
                  <span className={j === 0 ? "text-acid-night" : ""}>{d}</span>
                </p>
              ))}
            </div>
            <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — Meridian is a fictional target
            </p>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
