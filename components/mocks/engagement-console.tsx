"use client";

/* EngagementConsole — the mission dashboard, operable (chantier 130).
   What a visitor gets: the run, watched from inside. Five scrub states walk
   the engagement's life — connect, first proofs, fixes landing, the queue
   draining, and today's watch — and every region answers a real question:
   how agents work (the roster), how findings evolve (the ledger), how
   vulnerabilities are verified (proofs, retests), how remediation
   progresses (the segment bar). Auto-advances every 8s until the visitor
   takes over; the feed types in line by line; nothing is a static image.

   Illustrative — Meridian is a fictional target. */

import { useEffect, useRef, useState } from "react";
import { DAYS } from "@/components/canon";
import { Corners } from "@/components/fx/corners";
import { useAutoAdvance, AdvanceBar } from "@/components/fx/auto-advance";
import { useMotionOK } from "@/components/fx/typewriter";

/* the feed: lines appear one by one, like a run log — reduced motion or
   offscreen shows them all, settled */
function useFeed(lines: string[], dayKey: string, inView: boolean, motionOK: boolean) {
  const [shown, setShown] = useState(motionOK ? 0 : lines.length);
  useEffect(() => {
    if (!motionOK || !inView) {
      setShown(lines.length);
      return;
    }
    setShown(0);
    let n = 0;
    const id = setInterval(() => {
      n += 1;
      setShown(n);
      if (n >= lines.length) clearInterval(id);
    }, 750);
    return () => clearInterval(id);
  }, [lines, dayKey, inView, motionOK]);
  return shown;
}

const STATE_DOT: Record<string, string> = {
  err: "var(--color-err-n)",
  warn: "var(--color-warn-n)",
  ok: "var(--color-ok-n)",
  new: "var(--color-acid-night)",
  dim: "var(--color-nline-2)",
};

const STATE_TEXT: Record<string, string> = {
  err: "text-err-n",
  warn: "text-warn-n",
  ok: "text-ok-n",
  new: "text-acid-night",
  dim: "text-cream-3",
};

export function EngagementConsole({ className = "" }: { className?: string }) {
  const hostRef = useRef<HTMLDivElement | null>(null);
  const motionOK = useMotionOK();
  const { index, select, pinned, inView } = useAutoAdvance(DAYS.length, 8000, hostRef);
  const day = DAYS[index];

  const allIds = ["F-001", "F-002", "F-003", "F-004", "F-005"];
  const dayFindings = new Map(day.findings.map((f) => [f.id, f]));
  const verified = day.findings.filter((f) => f.tone !== "new" || f.state.includes("verified")).length;
  const surfaced = day.findings.length;

  const shown = useFeed(day.feed, day.label, inView && !pinned, motionOK);

  return (
    <div
      ref={hostRef}
      className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_40px_90px_-40px_rgba(21,20,18,0.7)] ${className}`}
      style={{
        "--sep": "var(--color-nline)",
        "--tab-dim": "var(--color-cream-3)",
        "--tab-lit": "var(--color-cream)",
        "--tab-accent": "var(--color-acid-night)",
      } as React.CSSProperties}
    >
      <Corners color="var(--color-acid-night)" />

      {/* window header */}
      <div className="flex flex-wrap items-center justify-between gap-3 px-4 sm:px-5 py-3 border-b border-nline bg-night">
        <div className="flex items-center gap-3 min-w-0">
          <span className="flex gap-1.5 shrink-0" aria-hidden="true">
            <i className="w-1.5 h-1.5 rounded-full bg-acid-night h-blink" />
            <i className="w-1.5 h-1.5 rounded-full bg-nline-2" />
            <i className="w-1.5 h-1.5 rounded-full bg-nline-2" />
          </span>
          <p className="font-mono text-[0.6875rem] text-cream-3 truncate">
            <span className="text-cream">meridian</span> — engagement HR-041 <span className="hidden sm:inline">· continuous</span>
          </p>
        </div>
        <span className="chip chip-neutral !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0">
          <span className="chip-dot" aria-hidden="true" />
          illustrative demo
        </span>
      </div>

      {/* the scrubber — the engagement's five days; auto-advances, click pins */}
      <div
        role="group"
        aria-label="Engagement days"
        className="grid grid-cols-5 border-b border-nline bg-night"
      >
        {DAYS.map((d, i) => {
          const on = i === index;
          return (
            <button
              key={d.label}
              type="button"
              onClick={() => select(i)}
              aria-pressed={on}
              className={`relative px-2 sm:px-3 py-2.5 text-left border-l transition-colors ${
                i === 0 ? "border-l-0" : "border-nline"
              } ${on ? "bg-night-3" : "hover:bg-night-3/50"}`}
            >
              <span
                className={`block font-mono text-[0.6875rem] sm:text-[0.75rem] ${
                  on ? "text-acid-night" : "text-cream-3"
                }`}
              >
                {d.label.replace("Day ", "d")}
              </span>
              <span
                className={`hidden sm:block font-mono text-[0.5625rem] tracking-[0.06em] uppercase truncate ${
                  on ? "text-cream-2" : "text-cream-3/70"
                }`}
              >
                {d.days}
              </span>
              <AdvanceBar active={on} pinned={pinned} inView={inView} interval={8000} color="var(--color-acid-night)" />
            </button>
          );
        })}
      </div>

      {/* the dashboard body */}
      <div className="grid lg:grid-cols-[240px_1fr]">
        {/* agents — how the work is done */}
        <div className="border-b lg:border-b-0 lg:border-r border-nline px-4 sm:px-5 py-4 bg-night-2/60">
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3">
            agents on the estate
          </p>
          <ul className="flex lg:flex-col flex-row flex-wrap gap-2.5">
            {day.agents.map((a) => (
              <li key={a.name} className="flex items-start gap-2.5 min-w-0 lg:min-w-full">
                <span
                  className="sdot mt-1 shrink-0"
                  data-s={a.state === "done" ? "done" : a.state === "active" ? "live" : "todo"}
                  aria-hidden="true"
                />
                <div className="min-w-0">
                  <p className={`font-mono text-[0.6875rem] ${a.state === "queued" ? "text-cream-3" : "text-cream"}`}>
                    {a.name}
                  </p>
                  <p className="font-mono text-[0.5625rem] text-cream-3 leading-snug hidden lg:block">
                    {a.role}
                  </p>
                </div>
              </li>
            ))}
          </ul>
          <p className="mt-4 font-mono text-[0.5625rem] text-cream-3 leading-relaxed hidden lg:block">
            Every agent works inside the harness — same rate ceilings, same forbidden list, same
            kill switch.
          </p>
        </div>

        {/* the mission column */}
        <div className="min-w-0">
          {/* stats strip */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-px bg-nline border-b border-nline">
            {[
              ["requests", day.requests],
              ["endpoints mapped", day.endpoints],
              ["fixed", `${day.fixed}/${surfaced}`],
              ["retests", day.retests],
            ].map(([k, v]) => (
              <div key={k} className="bg-night-2 px-3.5 py-3">
                <p key={day.label + k} className="h-pop font-display text-[0.9375rem] text-cream" style={{ "--d": "0ms" } as React.CSSProperties}>
                  {v}
                </p>
                <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 mt-0.5">{k}</p>
              </div>
            ))}
          </div>

          {/* findings ledger — how findings evolve */}
          <div className="px-4 sm:px-5 py-4 border-b border-nline">
            <div className="flex items-baseline justify-between gap-3 mb-3">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
                findings ledger
              </p>
              <p className="font-mono text-[0.5625rem] text-cream-3">
                {surfaced} of 5 surfaced
              </p>
            </div>
            <div className="flex flex-col gap-1.5">
              {allIds.map((id) => {
                const f = dayFindings.get(id);
                return (
                  <div
                    key={day.label + id}
                    className={`h-pop flex items-center gap-3 px-3 py-2 rounded-[3px] border ${
                      f
                        ? f.tone === "err"
                          ? "border-err-n/40 bg-err-n/[0.07]"
                          : "border-nline bg-night-3/60"
                        : "border-nline/50 bg-night-3/25"
                    }`}
                    style={{ "--d": "60ms" } as React.CSSProperties}
                  >
                    <span className="font-mono text-[0.625rem] text-cream-2 shrink-0">{id}</span>
                    <span
                      className="w-1.5 h-1.5 rounded-full shrink-0"
                      style={{ background: f ? STATE_DOT[f.tone] : "var(--color-nline-2)" }}
                      aria-hidden="true"
                    />
                    <span className={`font-mono text-[0.625rem] sm:text-[0.6875rem] min-w-0 flex-1 truncate ${f ? STATE_TEXT[f.tone] : "text-cream-3/75"}`}>
                      {f ? f.state : "not yet surfaced"}
                    </span>
                    <span
                      className={`hidden sm:inline font-mono text-[0.5625rem] tracking-[0.08em] uppercase shrink-0 ${
                        f?.tone === "err" ? "text-err-n" : "text-cream-3"
                      }`}
                    >
                      {f ? (f.tone === "ok" ? "closed by retest" : f.tone === "err" ? "open" : "in flight") : "—"}
                    </span>
                  </div>
                );
              })}
            </div>
            {/* remediation progress — one segment per reported finding */}
            <div className="mt-4">
              <div className="flex items-baseline justify-between gap-3 mb-1.5">
                <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">
                  remediation
                </p>
                <p className="font-mono text-[0.5625rem] text-cream-3">
                  {day.fixed} of {surfaced} closed
                </p>
              </div>
              <div className="flex gap-1 h-1.5" aria-hidden="true">
                {allIds.map((id) => {
                  const f = dayFindings.get(id);
                  return (
                    <span
                      key={day.label + id + "seg"}
                      className="h-pop flex-1 rounded-[1px]"
                      style={{
                        background: f ? (f.tone === "ok" ? "var(--color-ok-n)" : f.tone === "err" ? "var(--color-err-n)" : "var(--color-warn-n)") : "var(--color-nline)",
                        opacity: f ? (f.tone === "ok" ? 0.75 : 1) : 0.6,
                        "--d": "120ms",
                      } as React.CSSProperties}
                    />
                  );
                })}
              </div>
            </div>
          </div>

          {/* the run log — types in line by line */}
          <div className="px-4 sm:px-5 py-4">
            <div className="flex items-baseline justify-between gap-3 mb-3">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
                run log — {day.label.toLowerCase()}
              </p>
              <span className="font-mono text-[0.5625rem] text-cream-3/70 shrink-0">
                {day.days}
              </span>
            </div>
            <pre className="code-block !bg-night !text-[0.6875rem] !p-3.5 !leading-[1.9] min-h-[132px]">
              {day.feed.slice(0, shown).join("\n")}
              {shown < day.feed.length && <span className="h-blink" aria-hidden="true">▌</span>}
            </pre>
            <p key={day.label} className="h-pop mt-3 text-[0.8125rem] text-cream-2 leading-relaxed" style={{ "--d": "80ms" } as React.CSSProperties}>
              {day.note}
            </p>
          </div>
        </div>
      </div>

      {/* window footer — the story continues in the report */}
      <div className="border-t border-nline bg-night px-4 sm:px-5 py-3 flex flex-wrap items-center justify-between gap-2">
        <p className="font-mono text-[0.5625rem] text-cream-3">
          the same objects the report carries — every row above is a section you can read
        </p>
        <a
          href="/products/pentest#sample-report#findings"
          className="font-mono text-[0.625rem] text-acid-night underline decoration-acid-night/40 underline-offset-4 hover:decoration-acid-night transition-colors"
        >
          open the sample report →
        </a>
      </div>
    </div>
  );
}
