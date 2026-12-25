"use client";

/* The operating loop — Harch runs at every step of shipping.
   A five-row auto-advancing accordion; the active row drives two live
   artifacts: the outcome panel (a real interface mock per step) and the
   pipeline map (actors → the Harch hub → surfaces, with the active route
   carrying a comet). Illustrative; Meridian is a fictional target. */

import { useRef } from "react";
import { Reveal } from "@/components/reveal";
import { useAutoAdvance, AdvanceBar } from "@/components/fx/auto-advance";
import { Corners } from "@/components/fx/corners";
import { Terminal } from "@/components/mocks/terminal";
import { FindingDetail } from "@/components/mocks/finding-detail";
import { PrReview } from "@/components/mocks/pr-review";
import { CloudGraph } from "@/components/mocks/cloud-graph";

/* ---------------------------------------------------------------- data -- */

type RunStep = {
  n: string;
  title: string;
  text: string;
  chip: string;
  surface: 0 | 1 | 2 | 3; // CODE / LIVE APPS / CLOUD / TICKETS
};

const STEPS: RunStep[] = [
  {
    n: "01",
    title: "Map the surface",
    text: "Before the first probe, the agent knows what you own: domains, endpoints, repos, cloud accounts. Scope is drawn from reality, not from a spreadsheet.",
    chip: "214 endpoints · 03 flows",
    surface: 1,
  },
  {
    n: "02",
    title: "Attack like an adversary",
    text: "Runs are triggered by change — a deploy, a new domain, a merged PR — and every candidate finding is replayed from a clean session before it is allowed to count.",
    chip: "reproduced with proof",
    surface: 1,
  },
  {
    n: "03",
    title: "Review every merge",
    text: "The same offensive rules that drive pentests read every pull request — on the exact line, before it merges, not in next quarter's audit.",
    chip: "merge held until fixed",
    surface: 0,
  },
  {
    n: "04",
    title: "Trace cloud paths",
    text: "Cloud findings are joined into multi-hop routes — exposure to identity to permission to data — and ranked by what they reach, so you cut at choke points.",
    chip: "internet → data · 4 hops",
    surface: 2,
  },
  {
    n: "05",
    title: "Retest until closed",
    text: "A finding is never closed by a human's word. The proof replays on every fix until it fails — only then does the door count as shut.",
    chip: "closed by the retest",
    surface: 3,
  },
];

const STEP_MS = 7000;

/* --------------------------------------------------------- retest mock -- */

function RetestLedger() {
  const rows = [
    ["retest 01 · fix attempted", "still reproduces — 200 OK", "text-warn-n"],
    ["retest 02 · fix attempted", "still reproduces — 200 OK", "text-warn-n"],
    ["retest 03 · fix merged", "replaying the proof…", "text-cream-3"],
    ["retest 04 · today", "GET /api/v1/orders/1043 → 403", "text-ok-n"],
  ] as const;
  return (
    <div className="night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)]">
      <Corners />
      <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-2 truncate">Retest · IDOR on /api/v1/orders/:id</p>
        <span className="chip chip-ok !text-[0.5625rem] !py-0.5 !px-1.5">closed by the machine</span>
      </div>
      <div className="px-4 py-4 flex flex-col gap-2.5">
        {rows.map(([label, result, tone], i) => (
          <p
            key={label}
            className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-0.5 font-mono text-[0.6875rem] h-pop"
            style={{ "--d": `${i * 150}ms` } as React.CSSProperties}
          >
            <span className="text-cream-3">{label}</span>
            <span className={tone}>{result}</span>
          </p>
        ))}
        <p className="mt-2 pt-3 border-t border-nline font-mono text-[0.5625rem] text-cream-3 leading-relaxed">
          The replay failed — the door is shut. No one clicked &quot;resolved&quot;.
        </p>
      </div>
    </div>
  );
}

/* ----------------------------------------------------- pipeline map ---- */

const ACTORS = [
  { label: "Engineers", x: 100, y: 64 },
  { label: "Coding agents", x: 280, y: 42 },
  { label: "Packages", x: 460, y: 64 },
];

const SURFACES = [
  { label: "CODE", x: 82 },
  { label: "LIVE APPS", x: 214 },
  { label: "CLOUD", x: 346 },
  { label: "TICKETS", x: 478 },
];

const HUB = { x: 280, y: 208 };
const SURFACE_Y = 356;

function Pipeline({ step }: { step: number }) {
  const activeSurface = STEPS[step].surface;
  return (
    <svg
      viewBox="0 0 560 420"
      className="w-full h-auto"
      role="img"
      aria-label="Pipeline map: engineers, coding agents and packages flow through the Harch hub into code, live apps, cloud and tickets"
    >
      {/* actor → hub connectors */}
      {ACTORS.map((a) => {
        const midY = (a.y + HUB.y) / 2 + 24;
        return (
          <path
            key={a.label}
            d={`M ${a.x} ${a.y + 20} C ${a.x} ${midY}, ${HUB.x} ${midY - 20}, ${HUB.x} ${HUB.y - 34}`}
            fill="none"
            stroke="var(--color-hairline-2)"
            strokeWidth="1.2"
          />
        );
      })}

      {/* hub → surface connectors */}
      {SURFACES.map((s, i) => {
        const midY = (HUB.y + SURFACE_Y) / 2;
        const d = `M ${HUB.x} ${HUB.y + 34} C ${HUB.x} ${midY + 16}, ${s.x} ${midY}, ${s.x} ${SURFACE_Y - 16}`;
        const active = i === activeSurface;
        return (
          <g key={s.label}>
            <path d={d} fill="none" stroke={active ? "var(--color-acid-2)" : "var(--color-hairline-2)"} strokeWidth={active ? 1.6 : 1.2} style={{ transition: "stroke .45s" }} />
            {active && (
              <path
                d={d}
                fill="none"
                stroke="var(--color-ink)"
                strokeWidth="2"
                strokeLinecap="round"
                strokeDasharray="7 220"
                className="h-comet"
                style={{ "--cfrom": 240, "--cto": -30, "--cdur": "2.4s" } as React.CSSProperties}
              />
            )}
          </g>
        );
      })}

      {/* ripple rings around the hub */}
      {[46, 68, 92].map((r, i) => (
        <circle
          key={r}
          cx={HUB.x}
          cy={HUB.y}
          r={r}
          fill="none"
          stroke="var(--color-acid-2)"
          strokeWidth="1"
          opacity={[0.3, 0.16, 0.07][i]}
          className="h-ripple"
          style={{ animationDelay: `${i * 0.8}s` }}
        />
      ))}

      {/* actors */}
      {ACTORS.map((a) => (
        <g key={a.label}>
          <circle cx={a.x} cy={a.y} r="15" fill="var(--color-paper)" stroke="var(--color-ink-3)" strokeWidth="1.2" />
          <text x={a.x} y={a.y - 24} textAnchor="middle" fontSize="10.5" fill="var(--color-ink-2)" fontFamily="var(--font-mono)" letterSpacing="1">
            {a.label.toUpperCase()}
          </text>
        </g>
      ))}

      {/* hub — the signal mark in a notched square */}
      <g>
        <rect x={HUB.x - 27} y={HUB.y - 27} width="54" height="54" rx="4" fill="var(--color-ink)" stroke="var(--color-acid-2)" strokeWidth="1.2" />
        {/* 9-cell signal mark, acid */}
        {[
          [HUB.x - 12, HUB.y - 12], [HUB.x, HUB.y - 12], [HUB.x + 12, HUB.y - 12],
          [HUB.x - 12, HUB.y], [HUB.x, HUB.y], [HUB.x + 12, HUB.y],
          [HUB.x - 12, HUB.y + 12], [HUB.x, HUB.y + 12], [HUB.x + 12, HUB.y + 12],
        ].map(([cx, cy], i) => (
          <circle key={i} cx={cx} cy={cy} r="2.6" fill="#d4f34a" className="h-blink" style={{ animationDelay: `${i * 0.18}s` }} />
        ))}
      </g>

      {/* surfaces */}
      {SURFACES.map((s, i) => {
        const active = i === activeSurface;
        return (
          <g key={s.label} style={{ transition: "opacity .45s" }} opacity={active ? 1 : 0.62}>
            <rect
              x={s.x - 52} y={SURFACE_Y - 15} width="104" height="30" rx="3"
              fill={active ? "var(--color-ink)" : "var(--color-paper-3)"}
              stroke={active ? "var(--color-ink)" : "var(--color-hairline-2)"}
              strokeWidth="1"
            />
            <text
              x={s.x} y={SURFACE_Y + 4} textAnchor="middle"
              fontSize="10" letterSpacing="1.5"
              fill={active ? "#d4f34a" : "var(--color-ink-3)"}
              fontFamily="var(--font-mono)"
              style={{ transition: "fill .45s" }}
            >
              {s.label}
            </text>
          </g>
        );
      })}
    </svg>
  );
}

/* ------------------------------------------------------------ section -- */

export function RunsSection() {
  const hostRef = useRef<HTMLDivElement | null>(null);
  const { index: step, select, pinned, inView } = useAutoAdvance(STEPS.length, STEP_MS, hostRef);

  return (
    <section className="bg-paper-2 hairline-b bg-dots-paper">
      <div className="container-h py-section" ref={hostRef}>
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

        <Reveal delay={100} className="grid lg:grid-cols-[1.15fr_1fr] gap-10 items-start">
          {/* accordion */}
          <div className="hairline-t">
            {STEPS.map((s, i) => (
              <div key={s.n} className="hairline-b">
                <button
                  aria-expanded={step === i}
                  onClick={() => select(i)}
                  className={`relative w-full flex items-center gap-5 sm:gap-7 py-5 text-left transition-opacity duration-300 overflow-hidden ${
                    step === i || step === i ? "opacity-100" : "opacity-60 hover:opacity-90"
                  }`}
                >
                  <span className={`font-mono text-[0.8125rem] ${step === i ? "text-ink" : "text-ink-3"}`}>{s.n}</span>
                  <span className="font-display text-[1.0625rem] sm:text-[1.1875rem] text-ink flex-1">{s.title}</span>
                  <span
                    className={`text-ink-3 transition-transform duration-300 ${step === i ? "rotate-45" : ""}`}
                    aria-hidden="true"
                  >
                    <svg width="13" height="13" viewBox="0 0 12 12" fill="none">
                      <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.3" />
                    </svg>
                  </span>
                  <AdvanceBar active={step === i} pinned={pinned} inView={inView} interval={STEP_MS} />
                </button>
                <div className="acc-panel" data-open={step === i}>
                  <div>
                    <p className="pl-[52px] sm:pl-[68px] pr-4 pb-5 text-small muted-2 leading-relaxed max-w-xl">
                      {s.text}
                    </p>
                    <p className="pl-[52px] sm:pl-[68px] pr-4 pb-6">
                      <span className="chip chip-proof">{s.chip}</span>
                    </p>
                  </div>
                </div>
              </div>
            ))}
            <p className="py-4 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
              {pinned ? "auto-play paused — click a step to pin it" : "click a step to pin it"}
            </p>
          </div>

          {/* live artifacts: pipeline + outcome */}
          <div className="flex flex-col gap-6 lg:sticky lg:top-24">
            <div className="panel-raised relative p-5 overflow-hidden">
              <Corners color="var(--color-acid-2)" />
              <p className="kicker mb-2">The loop, mapped</p>
              <Pipeline step={step} />
            </div>

            <div key={step} className="h-pop">
              {step === 0 && (
                <Terminal
                  title="harch — surface map · meridian"
                  lines={[
                    { t: "cmd", text: "harch surface map --org meridian" },
                    { t: "out", text: "domains    checkout.meridian.shop · api.meridian.shop" },
                    { t: "out", text: "endpoints  214 mapped · 03 flows walked" },
                    { t: "out", text: "repos      04 watched · cloud 03 accounts, read-only" },
                    { t: "ok", text: "scope verified — authorized targets only" },
                    { t: "accent", text: "surface drawn from reality, not a spreadsheet" },
                  ]}
                />
              )}
              {step === 1 && <FindingDetail />}
              {step === 2 && <PrReview />}
              {step === 3 && <CloudGraph />}
              {step === 4 && <RetestLedger />}
            </div>

            <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
              Illustrative — Meridian is a fictional target
            </p>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
