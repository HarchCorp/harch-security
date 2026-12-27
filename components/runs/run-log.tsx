"use client";

/* RunLog (chantier 146) — the operation log of run 041, phase-filtered.
   Every line of the run's life is present from the start — the record is
   readable at a glance — but on scroll-in the lines land in sequence, the
   same grammar as the hero's live log. The phase chips filter the record
   to one phase; the count stays honest (the filter never invents lines).
   Reduced motion: the log renders full and static, the filter still works.

   Illustrative — Meridian is a fictional target; the log draws from canon. */

import { useEffect, useRef, useState } from "react";
import { RUN_LOG, type RunLogPhase } from "@/components/canon";
import { useMotionOK } from "@/components/fx/typewriter";

const PHASES: RunLogPhase[] = ["MAP", "PROBE", "PROVE", "CHAIN", "FILE", "RETEST"];

const PHASE_NOTE: Record<RunLogPhase, string> = {
  MAP: "the surface, drawn from reality",
  PROBE: "inputs tampered within the written scope",
  PROVE: "candidates replayed from clean sessions",
  CHAIN: "what reaches what",
  FILE: "findings become objects",
  RETEST: "fixes held to the same proof",
};

export function RunLog() {
  const motionOK = useMotionOK();
  const [filter, setFilter] = useState<RunLogPhase | null>(null);
  const [lit, setLit] = useState(RUN_LOG.length);
  const frameRef = useRef<HTMLDivElement | null>(null);
  const seenRef = useRef(false);

  const lines = filter ? RUN_LOG.filter((l) => l.phase === filter) : RUN_LOG;

  /* land the lines in sequence when the record first scrolls into view */
  useEffect(() => {
    if (!motionOK) {
      setLit(RUN_LOG.length);
      return;
    }
    const el = frameRef.current;
    if (!el) return;
    const obs = new IntersectionObserver(
      (entries) => {
        if (!entries[0].isIntersecting || seenRef.current) return;
        seenRef.current = true;
        setLit(1);
        let i = 0;
        const id = window.setInterval(() => {
          i += 1;
          setLit(Math.min(i, RUN_LOG.length));
          if (i >= RUN_LOG.length) window.clearInterval(id);
        }, 90);
      },
      { threshold: 0.15 }
    );
    obs.observe(el);
    return () => obs.disconnect();
  }, [motionOK]);

  return (
    <div ref={frameRef} className="relative">
      {/* the phase rail — the record's own filter, bound to the log in one
          ruled unit (the VLM panel read the bare rail as orphaned) */}
      <div className="border border-hairline rounded-[3px] bg-paper-2 px-4 py-3.5">
        <div className="flex flex-wrap items-center gap-x-2 gap-y-2" role="group" aria-label="Filter the log by phase">
          <button
            onClick={() => setFilter(null)}
            aria-pressed={filter === null}
            className={`font-mono text-[0.625rem] tracking-[0.12em] uppercase border rounded-[2px] px-2 py-1 transition-colors ${
              filter === null
                ? "border-ink bg-ink text-paper"
                : "border-hairline text-ink-3 hover:text-ink hover:border-ink-3"
            }`}
          >
            all · {String(RUN_LOG.length).padStart(2, "0")} lines
          </button>
          {PHASES.map((p) => {
            const n = RUN_LOG.filter((l) => l.phase === p).length;
            const on = filter === p;
            return (
              <button
                key={p}
                onClick={() => setFilter(on ? null : p)}
                aria-pressed={on}
                className={`font-mono text-[0.625rem] tracking-[0.12em] uppercase border rounded-[2px] px-2 py-1 transition-colors ${
                  on
                    ? "border-ink bg-ink text-paper"
                    : "border-hairline text-ink-3 hover:text-ink hover:border-ink-3"
                }`}
              >
                {p} · {String(n).padStart(2, "0")}
              </button>
            );
          })}
        </div>
        <p className="mt-2.5 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3" aria-live="polite">
          {filter ? `${filter} — ${PHASE_NOTE[filter]}` : "the whole record — day 01 to day 21, then the watch"}
        </p>
      </div>

      {/* the log itself — set inside the same ruled unit */}
      <ol className="border border-hairline border-t-0 rounded-[0_0_3px_3px] bg-paper divide-y divide-hairline">
        {lines.map((l, i) => {
          const on = i < lit;
          return (
            <li
              key={`${l.stamp}-${l.phase}-${i}`}
              className="flex gap-3.5 sm:gap-4 items-baseline px-3.5 sm:px-5 py-[8px] sm:py-[7px] font-mono text-[0.75rem] sm:text-[0.6875rem] leading-[1.55] transition-opacity duration-500"
              style={{ opacity: on ? 1 : 0.25 }}
            >
              <span className="w-[5.4rem] sm:w-[5.6rem] shrink-0 text-ink-3 tabular-nums tracking-[0.02em]">{l.stamp}</span>
              <span
                className={`w-[3.6rem] shrink-0 tracking-[0.08em] ${
                  on && (l.tone === "acid" || l.tone === "err") ? "text-ink" : "text-ink-2"
                }`}
              >
                {l.phase}
              </span>
              <span
                className={`min-w-0 ${
                  on && l.tone === "err"
                    ? "text-err"
                    : on && l.tone === "acid"
                      ? "text-ink"
                      : on && l.tone === "dim"
                        ? "text-ink-3"
                        : "text-ink-2"
                }`}
              >
                {l.text}
              </span>
            </li>
          );
        })}
      </ol>
    </div>
  );
}
