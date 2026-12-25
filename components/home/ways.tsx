"use client";

import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Corners } from "@/components/fx/corners";
import { ArrowRight } from "@/components/ui";

/* ------------------------------------------------------------ ways in -- */
/* Each card carries a live miniature of the product experience: a browser
   under active recon, a code trace, a gated diff, and a cloud path. All
   illustrative; Meridian is a fictional target. */

function MiniBrowser() {
  return (
    <div className="border border-nline bg-night rounded-[3px] overflow-hidden">
      <div className="flex items-center gap-1.5 px-2.5 py-1.5 border-b border-nline">
        <i className="w-1.5 h-1.5 rounded-full bg-nline-2" />
        <i className="w-1.5 h-1.5 rounded-full bg-nline-2" />
        <i className="w-1.5 h-1.5 rounded-full bg-nline-2" />
        <span className="ml-2 font-mono text-[0.5625rem] text-cream-3 bg-night-3 rounded-[2px] px-2 py-0.5 h-type-loop" style={{ "--d": "300ms", "--tdur": "0.9s" } as React.CSSProperties}>
          checkout.meridian.shop/orders
        </span>
      </div>
      <div className="relative px-3 py-4 flex items-center justify-between overflow-hidden">
        {/* the sweep */}
        <svg width="120" height="60" viewBox="0 0 120 60" aria-hidden="true" className="shrink-0">
          <circle cx="34" cy="30" r="17" stroke="#4a453d" strokeWidth="1" fill="none" />
          <circle cx="34" cy="30" r="10" stroke="#333028" strokeWidth="1" fill="none" />
          <circle cx="34" cy="30" r="3" stroke="#4a453d" strokeWidth="1" fill="none" />
          <g>
            <line x1="34" y1="30" x2="34" y2="13" stroke="#d4f34a" strokeWidth="1.4">
              <animateTransform attributeName="transform" type="rotate" from="0 34 30" to="360 34 30" dur="3.4s" repeatCount="indefinite" />
            </line>
          </g>
          <circle cx="34" cy="30" r="1.4" fill="#d4f34a" />
        </svg>
        {/* mapped routes */}
        <div className="flex flex-col gap-1 items-end">
          {[["GET /orders", "mapped"], ["GET /orders/:id", "flaw"], ["POST /coupon", "mapped"]].map(([route, state], i) => (
            <span
              key={route}
              className="h-type-loop font-mono text-[0.5rem] flex items-center gap-1.5"
              style={{ "--d": `${500 + i * 260}ms`, "--tdur": "0.7s" } as React.CSSProperties}
            >
              <span className={state === "flaw" ? "text-warn-n" : "text-cream-3"}>{route}</span>
              <i className={`w-1 h-1 rounded-full ${state === "flaw" ? "bg-warn-n" : "bg-nline-2"}`} />
            </span>
          ))}
        </div>
      </div>
    </div>
  );
}

function MiniCode() {
  return (
    <div className="border border-nline bg-night rounded-[3px] px-3 py-3.5 font-mono text-[0.5625rem] leading-[2] overflow-hidden">
      <p className="text-cream-3">router.get(&quot;/orders/:id&quot;, …)</p>
      <p className="text-cream-3 pl-3">const order = await db.find({"{"}</p>
      <p className="pl-6 text-warn-n bg-warn-n/10 inline-block px-1 relative">
        where: {"{ id }"} — no org scope
        <span className="absolute -left-3 top-0 bottom-0 flex items-center" aria-hidden="true">
          <span className="text-warn-n">→</span>
        </span>
      </p>
      <p className="text-cream-3 pl-3">)</p>
      <p className="mt-1 text-acid-night h-type-loop" style={{ "--d": "700ms", "--tdur": "0.8s" } as React.CSSProperties}>
        trace: reachable by any session
      </p>
    </div>
  );
}

function MiniDiff() {
  return (
    <div className="border border-nline bg-night rounded-[3px] overflow-hidden font-mono text-[0.5625rem] leading-[2]">
      <div className="px-3 py-1.5 border-b border-nline text-cream-3 flex items-center justify-between">
        <span>PR #491 · invoices.ts</span>
        <span className="text-warn-n text-[0.5rem] tracking-[0.1em] uppercase">held</span>
      </div>
      <p className="px-3 text-err-n bg-err-n/10">- where: {"{ id: req.params.id }"}</p>
      <p className="px-3 text-ok-n bg-ok-n/10">+ where: {"{ id, orgId: req.org.id }"}</p>
      <p className="px-3 py-1.5 text-acid-night border-t border-nline flex items-center gap-2">
        <svg width="10" height="10" viewBox="0 0 12 12" aria-hidden="true" className="shrink-0">
          <path d="M2 6.5 5 9.5 10 3" stroke="#d4f34a" strokeWidth="1.6" fill="none" className="draw-line is-in" style={{ "--len": 20 } as React.CSSProperties} />
        </svg>
        gate: fix lands → check passes
      </p>
    </div>
  );
}

function MiniGraph() {
  return (
    <div className="border border-nline bg-night rounded-[3px] overflow-hidden">
      <div className="px-3 py-1.5 border-b border-nline font-mono text-[0.5625rem] text-cream-3">
        internet → exports bucket · 3 hops
      </div>
      <svg viewBox="0 0 200 56" className="w-full" aria-hidden="true">
        <path id="mg-path" d="M 20 36 C 55 36 65 18 100 18 C 135 18 145 36 180 36" stroke="#333028" strokeWidth="1.5" fill="none" />
        <path
          d="M 20 36 C 55 36 65 18 100 18 C 135 18 145 36 180 36"
          stroke="#d4f34a" strokeWidth="2" fill="none" strokeLinecap="round"
          strokeDasharray="6 96"
          className="h-comet"
          style={{ "--cfrom": 104, "--cto": -14, "--cdur": "3.2s" } as React.CSSProperties}
        />
        <circle cx="20" cy="36" r="5.5" fill="#1b1917" stroke="#d4f34a" strokeWidth="1.2" />
        <circle cx="100" cy="18" r="5.5" fill="#1b1917" stroke="#e0a35c" strokeWidth="1.2" />
        <circle cx="100" cy="18" r="10" fill="none" stroke="#e0a35c" strokeWidth="1" className="h-ping" />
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
                className="group panel relative p-5 flex flex-col gap-5 h-full hover:border-hairline-2 hover:-translate-y-1 hover:shadow-[0_18px_40px_-24px_rgba(26,24,21,0.35)] transition-all duration-300"
              >
                <Corners color="var(--color-hairline-2)" className="opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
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
