"use client";

import { useEffect, useRef, useState } from "react";

/* ============================================================================
   ReportShowcase — the scroll-choreographed walk through the sample report
   (chantier 189). The pattern the reference made its showpiece, rebuilt in
   the house grammar and the house math:
     — a tall scroll runway (8 steps × 62vh on lg) with a sticky stage;
     — one step sentinel per report page; an IntersectionObserver (band
       30–55%) sets the active page — position, not animation, so
       reduced-motion changes nothing about correctness;
     — the active sheet cross-fades + rises 10px on stage: 0.24s
       (--ease-harch, DUR.panel);
     — captions fade + rise 16px with the reference's stagger:
       0.15s base + i × 40ms;
     — severity bars scale from 0 when the severity page is active:
       0.7s, 0.2s delay, origin left (the one duration above the ladder,
       motivated — bars are data, they arrive as data);
     — below lg the rig collapses into a plain vertical dossier — the same
       pages, read in order, no machinery.
   Illustrative only — Meridian is a fictional target.
   ========================================================================== */

type PageDef = {
  n: string;
  label: string;
  title: string;
  lines: string[];
  bars?: { tone: "critical" | "high" | "medium" | "low"; w: string; label: string }[];
};

const PAGES: PageDef[] = [
  {
    n: "01", label: "Cover", title: "The object itself.",
    lines: ["Meridian Commerce — one-time pentest.", "Written for three readers at once: engineering, customers, auditors."],
  },
  {
    n: "02", label: "Scope", title: "What was tested, and when.",
    lines: ["The live app and its API, the repository, the cloud account — read-only.", "Window agreed in writing before the first probe fired."],
  },
  {
    n: "03", label: "Method", title: "How the estate was walked.",
    lines: ["Agents map and probe at machine speed; the human steers, chains, goes for impact.", "Destructive actions stay off the whole time."],
  },
  {
    n: "04", label: "Findings", title: "Eight validated findings.",
    lines: ["Every one reproduced end to end — the rest were dropped.", "Ranked by reach, not by scanner volume."],
  },
  {
    n: "05", label: "Evidence", title: "The proof behind each line.",
    lines: ["Steps a terminal can follow and an assessor can read.", "Recorded before the fix, replayed after it."],
  },
  {
    n: "06", label: "Severity", title: "Argued, never asserted.",
    lines: ["Reach, exploitability and impact — reasoned per finding.", "The critical one was fixed during testing and retested the same day."],
    bars: [
      { tone: "critical", w: "12%", label: "critical · 1" },
      { tone: "high", w: "34%", label: "high · 3" },
      { tone: "medium", w: "46%", label: "medium · 4" },
      { tone: "low", w: "22%", label: "low · 2" },
    ],
  },
  {
    n: "07", label: "Attestation", title: "What an auditor can hold.",
    lines: ["Scope, coverage and dates — attested by the people who did the work.", "No claim the engagement cannot survive a follow-up question about."],
  },
  {
    n: "08", label: "Retest", title: "Closed by a replay, not a click.",
    lines: ["Seven findings closed by replayed proof; one came back and was reopened.", "The ledger names the attempt that shut each door."],
  },
];

/* which caption (by index) reads over which steps — the five reading groups */
const CAPTION_STEPS: { from: number; to: number; text: string }[] = [
  { from: 0, to: 1, text: "01–02 — leadership and customers read this far: what was tested, when, and in whose hands." },
  { from: 2, to: 2, text: "03 — the security lead reads the method: how the estate was walked, and what stayed off." },
  { from: 3, to: 5, text: "04–06 — engineering lives here: findings, evidence, severities argued line by line." },
  { from: 6, to: 6, text: "07 — auditors and partners hold the attestation: dates, coverage, no adjectives." },
  { from: 7, to: 7, text: "08 — the loop closes: every fix replayed, one finding honestly reopened." },
];

const BAR_COLORS: Record<string, string> = {
  critical: "var(--color-err)",
  high: "var(--color-warn)",
  medium: "var(--color-gold, #BD830F)",
  low: "var(--color-ink-3)",
};

export function ReportShowcase() {
  const [active, setActive] = useState(0);
  const stepsRef = useRef<(HTMLDivElement | null)[]>([]);

  /* the spy: a step is current while it crosses the band between 30% and
     55% of the viewport — the same band logic as the product tour rail */
  useEffect(() => {
    if (typeof IntersectionObserver === "undefined") return;
    const inBand = new Set<number>();
    const io = new IntersectionObserver(
      (entries) => {
        for (const e of entries) {
          const i = Number((e.target as HTMLElement).dataset.step);
          if (e.isIntersecting) inBand.add(i);
          else inBand.delete(i);
        }
        if (inBand.size === 0) return;
        setActive(Math.max(...inBand));
      },
      { rootMargin: "-30% 0px -45% 0px" }
    );
    for (const el of stepsRef.current) el && io.observe(el);
    return () => io.disconnect();
  }, []);

  const page = PAGES[active];

  return (
    <div>
      {/* ------------------------------------------------ the desktop rig */}
      <div className="hidden lg:block">
        <div className="relative grid grid-cols-[220px_1fr] gap-12">
          {/* the rail — 01→08, the active stop inks and draws its rule
              (the reference's growing underline, 0.24s) */}
          <nav aria-label="Report pages" className="sticky top-28 self-start">
            <ol className="space-y-1">
              {PAGES.map((p, i) => {
                const on = i === active;
                return (
                  <li key={p.n}>
                    <button
                      type="button"
                      onClick={() => {
                        const el = stepsRef.current[i];
                        if (el) {
                          const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
                          el.scrollIntoView({ behavior: reduced ? "auto" : "smooth", block: "start" });
                        }
                      }}
                      aria-current={on ? "true" : undefined}
                      className={`w-full flex items-baseline gap-3 border-l-2 py-2 pl-3 text-left font-mono text-[0.75rem] tracking-[0.1em] uppercase transition-[color,border-color] duration-200 ${
                        on ? "border-acid text-ink" : "border-transparent text-ink-3 hover:text-ink-2"
                      }`}
                    >
                      <span className="opacity-60">{p.n}</span>
                      {p.label}
                      <span
                        aria-hidden="true"
                        className={`ml-auto h-px bg-acid transition-[width] duration-[240ms] ${on ? "w-4" : "w-0"}`}
                      />
                    </button>
                  </li>
                );
              })}
            </ol>
          </nav>

          {/* the stage — sticky while the runway scrolls underneath */}
          <div className="relative">
            <div className="sticky top-24 flex min-h-[62vh] items-center">
              <div className="relative w-full max-w-xl">
                {/* the sheet on stage — cross-fade + 10px rise, 0.24s */}
                <div className="relative aspect-[4/3] overflow-hidden rounded-[3px] border border-hairline-2 bg-paper shadow-[0_32px_70px_-36px_rgba(21,20,18,0.45)]">
                  {PAGES.map((p, i) => {
                    const on = i === active;
                    return (
                      <div
                        key={p.n}
                        aria-hidden={!on}
                        className="absolute inset-0 flex flex-col p-8 transition-[opacity,transform] duration-[240ms] [transition-timing-function:var(--ease-harch)]"
                        style={{ opacity: on ? 1 : 0, transform: on ? "translateY(0)" : "translateY(10px)" }}
                      >
                        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-ink-3">
                          {p.n} · {p.label}
                        </p>
                        <p className="mt-4 font-display text-[1.5rem] leading-tight text-ink">{p.title}</p>
                        <div className="mt-5 space-y-3 max-w-md">
                          {p.lines.map((l) => (
                            <p key={l} className="text-small leading-relaxed text-ink-2">{l}</p>
                          ))}
                        </div>
                        {/* the severity bars — data arrives as data:
                            scale 0→1, 0.7s, 0.2s delay, origin left */}
                        {p.bars && (
                          <div className="mt-auto space-y-2.5">
                            {p.bars.map((b) => (
                              <div key={b.tone} className="flex items-center gap-3">
                                <span className="w-24 shrink-0 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">{b.label}</span>
                                <span className="h-2.5 flex-1 bg-paper-2 border border-hairline overflow-hidden">
                                  <span
                                    className="block h-full origin-left transition-transform duration-700 delay-200"
                                    style={{
                                      width: b.w,
                                      background: BAR_COLORS[b.tone],
                                                      transform: on ? "scaleX(1)" : "scaleX(0)",
                                      transitionTimingFunction: "var(--ease-harch)",
                                    }}
                                  />
                                </span>
                              </div>
                            ))}
                          </div>
                        )}
                      </div>
                    );
                  })}
                  <span className="absolute bottom-3 right-4 font-mono text-[0.5rem] tracking-[0.14em] uppercase text-ink-3">
                    illustrative — meridian
                  </span>
                </div>

                {/* the captions — the five reading groups, staggered
                    0.15s + i × 40ms as they take the stage */}
                <div className="mt-6 min-h-[3.5rem]">
                  {CAPTION_STEPS.map((c, i) => {
                    const on = active >= c.from && active <= c.to;
                    return (
                      <p
                        key={c.from}
                        aria-hidden={!on}
                        className="absolute inset-x-0 font-mono text-[0.6875rem] leading-relaxed tracking-[0.06em] uppercase text-ink-3 transition-[opacity,transform] duration-[150ms]"
                        style={{
                          opacity: on ? 1 : 0,
                          transform: on ? "translateY(0)" : "translateY(16px)",
                          transitionDelay: on ? `${150 + i * 40}ms` : "0ms",
                          transitionTimingFunction: "var(--ease-harch)",
                          pointerEvents: "none",
                        }}
                      >
                        {c.text}
                      </p>
                    );
                  })}
                </div>
              </div>
            </div>

            {/* the runway — 8 sentinels the spy reads */}
            <div>
              {PAGES.map((p, i) => (
                <div
                  key={p.n}
                  data-step={i}
                  ref={(el) => { stepsRef.current[i] = el; }}
                  className="h-[62vh] scroll-mt-24"
                  aria-hidden="true"
                />
              ))}
            </div>
          </div>
        </div>
      </div>

      {/* --------------------------------------- the mobile dossier (lg:hidden) */}
      <div className="lg:hidden space-y-4">
        {PAGES.map((p) => (
          <div key={p.n} className="panel p-6">
            <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-ink-3">
              {p.n} · {p.label}
            </p>
            <p className="mt-3 font-display text-[1.125rem] leading-tight text-ink">{p.title}</p>
            <div className="mt-3 space-y-2">
              {p.lines.map((l) => (
                <p key={l} className="text-small leading-relaxed text-ink-2">{l}</p>
              ))}
            </div>
            {p.bars && (
              <div className="mt-4 space-y-2">
                {p.bars.map((b) => (
                  <div key={b.tone} className="flex items-center gap-3">
                    <span className="w-24 shrink-0 font-mono text-[0.5625rem] uppercase text-ink-3">{b.label}</span>
                    <span className="h-2 flex-1 bg-paper-2 border border-hairline overflow-hidden">
                      <span className="block h-full" style={{ width: b.w, background: BAR_COLORS[b.tone] }} />
                    </span>
                  </div>
                ))}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
