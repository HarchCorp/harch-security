"use client";

import { useEffect, useRef, useState } from "react";

/* The typing agent line — cycles through run-log phrases. */
const TYPED_LINES = [
  "agent: enumerating /api/v1/orders → 214 endpoints mapped",
  "agent: session B reads order 1043 → 200 OK (not owner)",
  "proof: replayed with two sessions — object-level authz missing",
  "impact: every tenant's order history reachable → PII",
  "fix drafted: scope query by orgId → src/api/orders.ts:41",
];

function useTypewriter(enabled: boolean) {
  const [text, setText] = useState("");
  const state = useRef({ line: 0, char: 0, hold: 0 });

  useEffect(() => {
    if (!enabled) {
      setText(TYPED_LINES[0]);
      return;
    }
    let raf: number;
    let last = 0;
    const tick = (t: number) => {
      if (t - last > 34) {
        last = t;
        const s = state.current;
        const current = TYPED_LINES[s.line];
        if (s.hold > 0) {
          s.hold -= 1;
          if (s.hold === 0) {
            s.line = (s.line + 1) % TYPED_LINES.length;
            s.char = 0;
            setText("");
          }
        } else if (s.char < current.length) {
          s.char += 1;
          setText(current.slice(0, s.char));
        } else {
          s.hold = 90;
        }
      }
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [enabled]);

  return text;
}

function ConsoleChip({
  tone,
  children,
}: {
  tone: "proof" | "critical" | "high" | "dropped" | "neutral";
  children: React.ReactNode;
}) {
  const map: Record<string, string> = {
    proof: "text-acid-night border-[color-mix(in_srgb,#ffffff_45%,transparent)] bg-[color-mix(in_srgb,#ffffff_10%,transparent)]",
    critical: "text-err-n border-[color-mix(in_srgb,#e08585_45%,transparent)] bg-[color-mix(in_srgb,#e08585_10%,transparent)]",
    high: "text-warn-n border-[color-mix(in_srgb,#e0a35c_45%,transparent)] bg-[color-mix(in_srgb,#e0a35c_12%,transparent)]",
    dropped: "text-cream-3 border-nline-2",
    neutral: "text-cream-2 border-nline-2 bg-night-3",
  };
  return (
    <span
      className={`inline-flex items-center gap-1.5 border rounded-[2px] px-1.5 py-[3px] font-mono text-[0.625rem] tracking-[0.08em] uppercase whitespace-nowrap ${map[tone]}`}
    >
      {children}
    </span>
  );
}

export function AgentConsole() {
  const [motionOK, setMotionOK] = useState(true);
  useEffect(() => {
    const mq = window.matchMedia("(prefers-reduced-motion: reduce)");
    setMotionOK(!mq.matches);
    const fn = (e: MediaQueryListEvent) => setMotionOK(!e.matches);
    mq.addEventListener("change", fn);
    return () => mq.removeEventListener("change", fn);
  }, []);
  const typed = useTypewriter(motionOK);

  return (
    <div className="night">
      <div className="panel !bg-night-2 !border-nline rounded-[4px] overflow-hidden shadow-[0_40px_80px_-32px_rgba(21,20,18,0.5)]">
        {/* window chrome */}
        <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-nline bg-night">
          <div className="flex items-center gap-2.5 min-w-0">
            <span className="flex gap-[5px] shrink-0" aria-hidden="true">
              <i className="w-2 h-2 rounded-full bg-nline-2" />
              <i className="w-2 h-2 rounded-full bg-nline-2" />
              <i className="w-2 h-2 rounded-full bg-acid-night" />
            </span>
            <span className="font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-cream-2 truncate min-w-0">
              <span className="sm:hidden">Harch // Ops</span>
              <span className="hidden sm:inline">Harch // Operations</span>
            </span>
          </div>
          <span className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3 truncate min-w-0 shrink-0">
            meridian — <span className="text-acid-night">demo</span>
          </span>
        </div>

        <div className="flex">
          {/* sidebar */}
          <div className="hidden sm:flex w-[168px] shrink-0 flex-col border-r border-nline bg-night px-3 py-4 gap-0.5">
            {[
              ["Kill chain", "05", true],
              ["Surface", "", false],
              ["Findings", "02", false],
              ["Cloud", "03", false],
              ["Scope", "", false],
              ["Reports", "", false],
              ["Settings", "", false],
            ].map(([label, count, active]) => (
              <div
                key={label as string}
                className={`flex items-center justify-between px-2 py-[7px] font-mono text-[0.6875rem] tracking-[0.06em] rounded-[2px] ${
                  active ? "bg-night-3 text-acid-night" : "text-cream-3"
                }`}
              >
                <span>{label as string}</span>
                {count ? (
                  <span className="text-[0.625rem] border border-nline-2 rounded-[2px] px-1 py-px">{count as string}</span>
                ) : null}
              </div>
            ))}
            <div className="mt-auto pt-4 border-t border-nline">
              <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3 leading-relaxed">
                Coverage
                <br />
                <span className="text-cream-2">05 assets · 03 cloud</span>
              </p>
            </div>
          </div>

          {/* main */}
          <div className="flex-1 min-w-0 bg-night-2 px-4 sm:px-5 py-4 pb-5 flex flex-col gap-4">
            {/* in-flight */}
            <div>
              <div className="flex items-center justify-between mb-2">
                <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-cream-3">
                  Kill chain — in flight
                </p>
                <ConsoleChip tone="proof">
                  <span className="w-1 h-1 rounded-full bg-acid-night inline-block" />
                  live run
                </ConsoleChip>
              </div>
              <div className="flex flex-col gap-1.5">
                {[
                  ["checkout-web", "12m", "attacking", "03 found", "neutral"],
                  ["api-gateway", "1h", "done", "01 found", "neutral"],
                  ["retest · IDOR orders", "2m", "replaying proof", "", "neutral"],
                ].map(([name, time, state, found, tone]) => (
                  <div
                    key={name as string}
                    className="flex items-center justify-between gap-3 border border-nline rounded-[2px] bg-night px-2.5 py-2"
                  >
                    <span className="font-mono text-[0.6875rem] text-cream-2 truncate">{name as string}</span>
                    <span className="flex items-center gap-2 shrink-0">
                      <span className="font-mono text-[0.625rem] text-cream-3 hidden sm:inline">{time as string}</span>
                      <span className="font-mono text-[0.625rem] text-cream-2 hidden md:inline">{state as string}</span>
                      {found ? (
                        <ConsoleChip tone={tone as "proof" | "neutral"}>
                          {found as string}
                        </ConsoleChip>
                      ) : null}
                    </span>
                  </div>
                ))}
              </div>
            </div>

            {/* findings */}
            <div>
              <div className="flex items-center justify-between mb-2">
                <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-cream-3">
                  Open findings — 02
                  <span className="hidden lg:inline"> · across 05 assets</span>
                </p>
                <span className="font-mono text-[0.625rem] text-cream-3 hidden sm:inline">12 closed / 30d</span>
              </div>
              <div className="flex flex-col gap-1.5">
                {[
                  ["IDOR on /api/v1/orders/:id", "8.2", "proof", "PROOF", "high"],
                  ["Exports bucket public", "9.1", "critical", "PROOF", "critical"],
                  ["Coupon applied twice", "—", "dropped", "DROPPED", "dropped"],
                ].map(([name, score, tone, label, sev]) => (
                  <div
                    key={name as string}
                    className="flex items-center justify-between gap-3 border border-nline rounded-[2px] bg-night px-2.5 py-2"
                  >
                    <span className="font-mono text-[0.6875rem] text-cream-2 truncate min-w-0 flex items-center gap-2.5">
                      {(tone as string) !== "dropped" ? (
                        <span className="w-1.5 h-1.5 rounded-full shrink-0" style={{ background: sev === "critical" ? "#e08585" : "#e0a35c" }} />
                      ) : (
                        <span className="w-1.5 h-1.5 rounded-full bg-nline-2 shrink-0" />
                      )}
                      <span className={`truncate ${(tone as string) === "dropped" ? "line-through decoration-cream-3/60" : ""}`}>
                        {name as string}
                      </span>
                    </span>
                    <span className="flex items-center gap-2 shrink-0">
                      <span className="font-mono text-[0.625rem] text-cream-3">{score as string}</span>
                      <ConsoleChip tone={tone as "proof" | "critical" | "dropped"}>{label as string}</ConsoleChip>
                    </span>
                  </div>
                ))}
                <p className="font-mono text-[0.625rem] text-cream-3 pt-1">
                  What doesn&apos;t reproduce is dropped, not reported.
                </p>
              </div>
            </div>

            {/* typing line */}
            <div className="border-t border-nline pt-3">
              <p className="font-mono text-[0.6875rem] text-cream-2 leading-relaxed min-h-[2.6em] break-words">
                <span className="text-acid-night">› </span>
                {typed}
                <span className="caret" aria-hidden="true" />
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
