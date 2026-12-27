"use client";

/* ============================================================================
   overview.tsx — the console's first screen: the engagement, alive. Every
   number is the canon's own; every "live" line is the nightly's own replay,
   labeled as such. The viz set lands here first: the odometer, the heat
   strip, the coverage grid, the ceiling spark, the day scrub.
   ========================================================================== */

import Link from "next/link";
import { useEffect, useState } from "react";
import { ENGAGEMENT, FOLLOW, DAYS, FINDINGS } from "@/components/canon";
import { TONIGHT, DAY_STRIP, COVERAGE, AGENTS, BOUNDARY } from "@/components/canon-console";
import { ModuleHead, Tile, Odo, HeatStrip, CoverageGrid, SparkCeiling, DayScrub, PhaseBar } from "@/components/console/blocks";
import { Glyph } from "@/components/fx/glyphs";
import { useMotionOK } from "@/components/fx/typewriter";

/* ---------------------------------------------------- tonight's activity feed -- */

function TonightFeed() {
  const ok = useMotionOK();
  const [n, setN] = useState(ok ? 0 : TONIGHT.lines.length);
  useEffect(() => {
    if (!ok) return;
    setN(0);
    const id = window.setInterval(() => setN((s) => Math.min(s + 1, TONIGHT.lines.length)), 700);
    return () => window.clearInterval(id);
  }, [ok]);
  return (
    <div className="border border-nline rounded-[3px] bg-night-2 overflow-hidden">
      <div className="flex items-center justify-between px-4 py-2.5 border-b border-nline">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">tonight — run 061, replayed</p>
        <span className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">{TONIGHT.stamp}</span>
      </div>
      <div className="px-4 py-3 space-y-2" aria-live="off">
        {TONIGHT.lines.slice(0, n).map((l, i) => (
          <p key={i} className="font-mono text-[0.7188rem] leading-[1.5] text-cream-2 h-rise-sm" style={{ ["--d" as string]: "0ms" }}>
            <span className="text-cream-3 mr-2">{String(i + 1).padStart(2, "0")}</span>
            {l}
          </p>
        ))}
        {n < TONIGHT.lines.length && ok ? (
          <p className="font-mono text-[0.7188rem] text-cream-3">
            <span className="caret" aria-hidden="true" />
          </p>
        ) : null}
      </div>
    </div>
  );
}

/* ------------------------------------------------------------ the module ----- */

export function Overview() {
  const sev = { critical: 1, high: 2, medium: 1, low: 1 } as const;
  return (
    <div className="px-4 sm:px-6 lg:px-8 py-7">
      <ModuleHead
        kicker="the console · 01"
        title="The engagement, alive"
        sub="HR-041 · Meridian Commerce · day 68 — one workspace, six modules, every number from the same public corpus. This is the operator's side; the customer's side is the desk."
        actions={
          <Link href="/console/runs/run-061" className="btn btn-primary !py-2 !px-3.5 !text-[0.6875rem]">
            <Glyph name="terminal" size={13} /> replay the nightly
          </Link>
        }
      />

      {/* ------------------------------------------------ the live row ------- */}
      <div className="grid lg:grid-cols-[1fr_1.15fr] gap-5 mb-5">
        <div className="grid grid-cols-2 gap-3 cs-stagger">
          <div style={{ ["--si" as string]: "0" }}>
            <div className="cs-tile h-full">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">requests, on the record</p>
              <Odo value={TONIGHT.counts.requests} className="font-display font-medium text-[1.5rem] leading-none text-cream" />
              <p className="mt-2 font-mono text-[0.625rem] text-cream-3">484,233 across the engagement · ceiling 60/min held</p>
            </div>
          </div>
          <div style={{ ["--si" as string]: "1" }}>
            <div className="cs-tile h-full">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">findings</p>
              <p className="font-display font-medium text-[1.5rem] leading-none text-cream tabular-nums">{ENGAGEMENT.reported}</p>
              <p className="mt-2 font-mono text-[0.625rem] leading-[1.5] text-cream-3">
                <span className="text-err-n">02 open</span> · <span className="text-ok-n">03 closed</span> · 02 candidates dropped, on record
              </p>
            </div>
          </div>
          <div style={{ ["--si" as string]: "2" }}>
            <div className="cs-tile h-full">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">retests</p>
              <p className="font-display font-medium text-[1.5rem] leading-none text-cream tabular-nums">{TONIGHT.counts.retests}</p>
              <p className="mt-2 font-mono text-[0.625rem] leading-[1.5] text-cream-3">{TONIGHT.counts.passed} passed — the one that failed caught the regression</p>
            </div>
          </div>
          <div style={{ ["--si" as string]: "3" }}>
            <div className="cs-tile h-full">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">the surface</p>
              <p className="font-display font-medium text-[1.5rem] leading-none text-cream tabular-nums">{ENGAGEMENT.endpoints}</p>
              <p className="mt-2 font-mono text-[0.625rem] leading-[1.5] text-cream-3">endpoints · 04 flows · 04 repos · 03 cloud, read-only</p>
            </div>
          </div>
        </div>
        <TonightFeed />
      </div>

      {/* ----------------------------------------------- the 68-day strip ------ */}
      <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5 mb-5">
        <div className="flex items-center justify-between mb-3">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the 68 days, as a strip</p>
          <p className="font-mono text-[0.5625rem] tracking-[0.08em] text-cream-3">
            <span className="text-warn-n mr-1">■</span> filed <span className="text-err-n mr-1 ml-2">■</span> reopened <span className="ml-2 mr-1">■</span> nightly
          </p>
        </div>
        <HeatStrip days={DAY_STRIP} />
      </div>

      {/* --------------------------------------------- the coverage + ceiling -- */}
      <div className="grid lg:grid-cols-2 gap-5 mb-5">
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <div className="flex items-center justify-between mb-3">
            <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the surface, walked</p>
            <Link href="/console/scope" className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 hover:text-cream">the scope ↗</Link>
          </div>
          <CoverageGrid endpoints={COVERAGE.endpoints} hot={COVERAGE.hot} />
        </div>
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <div className="flex items-center justify-between mb-3">
            <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the request rate, against the ceiling</p>
            <span className="font-mono text-[0.5625rem] tracking-[0.08em] text-warn-n">held</span>
          </div>
          <SparkCeiling
            points={[9, 14, 11, 18, 15, 22, 19, 26, 24, 31, 27, 34, 30, 37, 33, 40, 38, 44, 41, 47, 45, 52, 49, 55, 53, 58, 56, 59, 57, 54]}
            ceiling={60}
            unit="60"
          />
          <p className="mt-2.5 font-mono text-[0.625rem] leading-[1.5] text-cream-3">
            the F-004 burst stopped at 500 attempts — the harness stops, not the app. <span className="text-warn-n">0 scope drift</span> across {BOUNDARY.requests} requests.
          </p>
        </div>
      </div>

      {/* -------------------------------------------------- the day scrub ----- */}
      <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5 mb-5">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the engagement, day by day</p>
        <DayScrub
          days={DAYS.map((d) => ({ label: d.label, note: `${d.days} — ${d.requests} requests · ${d.endpoints} endpoints · ${d.note}` }))}
        />
      </div>

      {/* ------------------------------------------------------ the strips ----- */}
      <div className="grid lg:grid-cols-3 gap-5">
        {/* the roster */}
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <div className="flex items-center justify-between mb-3">
            <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the roster, tonight</p>
            <Link href="/console/agents" className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 hover:text-cream">06 agents ↗</Link>
          </div>
          <ul className="space-y-2">
            {AGENTS.map((a) => (
              <li key={a.id} className="flex items-baseline gap-2.5 font-mono text-[0.6875rem]">
                <i className={`w-1 h-1 rounded-full flex-none translate-y-[-1px] ${a.tonightTone === "err" ? "bg-err-n" : a.tonightTone === "dim" ? "bg-cream-3" : "bg-ok-n"} h-blink`} aria-hidden="true" />
                <span className="text-cream-2 w-[4.5rem] shrink-0">{a.name}</span>
                <span className="text-cream-3">{a.tonight}</span>
              </li>
            ))}
          </ul>
        </div>
        {/* the boundary */}
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <div className="flex items-center justify-between mb-3">
            <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the boundary, tonight</p>
            <Link href="/console/scope" className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 hover:text-cream">the object ↗</Link>
          </div>
          <ul className="space-y-2.5">
            {BOUNDARY.events.map((e) => (
              <li key={e.id} className="font-mono text-[0.6875rem] leading-[1.5]">
                <span className="text-cream-2">{e.id} — {e.event}</span>
                <p className="text-cream-3 text-[0.625rem] mt-0.5">{e.text}</p>
              </li>
            ))}
          </ul>
          <p className="mt-3 pt-3 border-t border-nline font-mono text-[0.625rem] text-cream-3">
            ceiling {BOUNDARY.ceiling.split("—")[0]} · drift 0 — the attestation&apos;s own numbers
          </p>
        </div>
        {/* the findings */}
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <div className="flex items-center justify-between mb-3">
            <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the five, filed</p>
            <Link href="/console/findings" className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 hover:text-cream">the queue ↗</Link>
          </div>
          <ul className="space-y-2">
            {FINDINGS.map((f) => (
              <li key={f.id}>
                <Link
                  href={`/console/findings/${f.id.toLowerCase()}`}
                  className="group block font-mono text-[0.6875rem] hover:opacity-80 transition-opacity"
                >
                  <span className="flex items-center gap-2.5">
                    <span className={`w-1.5 h-1.5 rounded-[1px] flex-none ${f.severity === "critical" ? "bg-err-n" : f.severity === "high" ? "bg-warn-n" : f.severity === "medium" ? "bg-cream-2" : "bg-cream-3"}`} aria-hidden="true" />
                    <span className="text-cream-2 shrink-0">{f.id}</span>
                    <span className={`text-[0.5625rem] uppercase tracking-[0.1em] shrink-0 ${f.status === "open" ? "text-err-n" : f.status === "came-back" ? "text-warn-n" : "text-ok-n"}`}>{f.status}</span>
                  </span>
                  <span className="block mt-1 ml-[1.375rem] text-cream-3 group-hover:text-cream-2 transition-colors leading-[1.4] line-clamp-2">{f.title}</span>
                </Link>
              </li>
            ))}
          </ul>
          <p className="mt-3 pt-3 border-t border-nline font-mono text-[0.625rem] text-cream-3">
            01 critical · 02 high · 01 medium · 01 low — {sev.critical + sev.high + sev.medium + sev.low} objects, 12 evidence pairs
          </p>
        </div>
      </div>
    </div>
  );
}
