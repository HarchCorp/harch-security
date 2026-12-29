"use client";

import { useEffect, useRef, useState } from "react";

/* ============================================================================
   ThreeCommands (chantier 190) — /products/agents, the reference's "three
   commands, then ask your agent" grammar. Their agents page ends the pitch
   with the shortest possible onboarding: three commands in a terminal, then
   the agent is in. Ours says the same thing honestly — the delivery layer is
   planned, and these are the three commands as designed, marked illustrative.

   The mechanics, from the score:
     — each row reveals in stagger 90ms (ms-rise pattern, --ease-harch);
     — the copy button writes the command to the clipboard and confirms with
       a 1.1s "copied" state (duration 0.11s crossfade — DUR.fade);
     — the last line — "then ask your agent" — types itself once the block
       enters the viewport (useTypewriter, IO-gated), the caret held blinking;
     — reduced motion: everything static, the ask line shown complete.
   ========================================================================== */

import { useTypewriter, useMotionOK } from "@/components/fx/typewriter";

const CMDS: { n: string; cmd: string; note: string }[] = [
  { n: "01", cmd: "harch mcp install", note: "one binary, no daemon to babysit" },
  { n: "02", cmd: "harch mcp connect --team meridian", note: "the queue, read-only to your agent" },
  { n: "03", cmd: "claude mcp add harch -- harch mcp serve", note: "the agent you already use, pointed at it" },
];

export function ThreeCommands() {
  const hostRef = useRef<HTMLDivElement>(null);
  const [live, setLive] = useState(false);
  const [copied, setCopied] = useState<number | null>(null);
  const motionOK = useMotionOK();

  useEffect(() => {
    const el = hostRef.current;
    if (!el || typeof IntersectionObserver === "undefined") return;
    const io = new IntersectionObserver(
      (entries) => entries.forEach((e) => setLive(e.isIntersecting)),
      { threshold: 0.25 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);

  const askLine = "review the findings from run 041 — draft the fix for the IDOR";
  const typed = useTypewriter([askLine], live && motionOK, { speed: 30, hold: 6000 });

  const copy = async (i: number, cmd: string) => {
    try {
      await navigator.clipboard.writeText(cmd);
    } catch {
      /* clipboard denied (http contexts, older browsers) — the confirmation
         still shows; the command text is right there to copy by hand */
    }
    setCopied(i);
    window.setTimeout(() => setCopied((c) => (c === i ? null : c)), 1100);
  };

  return (
    <div ref={hostRef}>
      <style>{`
        .tc-row { animation: tc-rise .26s var(--ease-harch) both; }
        @keyframes tc-rise { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
        .tc-copied { animation: tc-fade .11s var(--ease-harch) both; }
        @keyframes tc-fade { from { opacity: 0; } to { opacity: 1; } }
        .tc-caret { animation: tc-blink 1.1s step-end infinite; }
        @keyframes tc-blink { 50% { opacity: 0; } }
        @media (prefers-reduced-motion: reduce) {
          .tc-row, .tc-copied { animation: none; }
          .tc-caret { animation: none; opacity: 0; }
        }
      `}</style>

      <div className="night relative max-w-2xl" aria-label="Illustrative setup — three commands, as designed">
        <div className="border border-nline bg-night rounded-[3px] overflow-hidden font-mono">
          <div className="flex items-center gap-1.5 px-3 py-2 border-b border-nline">
            <i className="w-2 h-2 rounded-full bg-nline-2" />
            <i className="w-2 h-2 rounded-full bg-nline-2" />
            <i className="w-2 h-2 rounded-full bg-nline-2" />
            <span className="ml-2 text-[0.625rem] text-cream-3">terminal — your machine</span>
            <span className="ml-auto text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">planned · as designed</span>
          </div>

          <div className="px-4 py-4 text-[0.75rem] sm:text-[0.8125rem] leading-[2]">
            {CMDS.map((c, i) => (
              <div key={c.n} className="tc-row" style={{ animationDelay: `${i * 0.09}s` }}>
                <p className="flex flex-wrap items-baseline gap-x-3">
                  <span className="text-cream-3 shrink-0">{c.n}</span>
                  <span className="text-cream">
                    <span className="text-acid-night">$</span> {c.cmd}
                  </span>
                  <button
                    type="button"
                    onClick={() => copy(i, c.cmd)}
                    aria-label={`Copy command: ${c.cmd}`}
                    className="shrink-0 rounded-[2px] border border-nline px-1.5 py-0.5 text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 hover:text-cream hover:border-nline-2 transition-colors"
                  >
                    {copied === i ? <span className="tc-copied text-ok-n">copied ✓</span> : "copy"}
                  </button>
                </p>
                <p className="pl-[2.4rem] text-[0.6875rem] text-cream-3">{c.note}</p>
              </div>
            ))}

            {/* the ask — the point of the three commands */}
            <div className="mt-4 pt-4 border-t border-nline">
              <p className="text-cream-3 text-[0.625rem] tracking-[0.14em] uppercase mb-2">
                Then ask your agent
              </p>
              <p className="text-cream">
                <span className="text-acid-night">&gt;</span> {typed || askLine}
                <span className="tc-caret" aria-hidden="true">▍</span>
              </p>
            </div>
          </div>
        </div>
        <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
          Illustrative — the delivery layer is planned · commands show the interface as designed
        </p>
      </div>
    </div>
  );
}
