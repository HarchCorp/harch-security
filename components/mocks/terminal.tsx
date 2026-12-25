"use client";

/* Terminal — the shared macOS-chrome shell for every simulated command line on
   the site (dependency guard, agent transcripts, MCP setup). Lines reveal with
   a staggered clip-path typing effect that replays whenever the component
   mounts — so step-through panels retype on every step change. All content is
   illustrative; Meridian is a fictional target. */

import { Corners } from "@/components/fx/corners";

export type TermLine = {
  t: "cmd" | "out" | "ok" | "err" | "dim" | "accent";
  text: string;
};

const TONES: Record<TermLine["t"], string> = {
  cmd: "text-cream",
  out: "text-cream-2",
  ok: "text-ok-n",
  err: "text-err-n",
  dim: "text-cream-3",
  accent: "text-acid-night",
};

export function Terminal({
  title,
  lines,
  className = "",
  cornersColor,
  stepDelay = 240,
}: {
  title: string;
  lines: TermLine[];
  className?: string;
  cornersColor?: string;
  /** extra delay before the first line starts, ms */
  stepDelay?: number;
}) {
  return (
    <div className={`night relative rounded-[4px] border border-nline bg-night overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)] ${className}`}>
      <Corners color={cornersColor} />
      {/* chrome */}
      <div className="flex items-center gap-3 px-3.5 py-2 border-b border-nline bg-night-2/60">
        <span className="flex gap-1.5 shrink-0" aria-hidden="true">
          <i className="w-2 h-2 rounded-full bg-err-n/70" />
          <i className="w-2 h-2 rounded-full bg-warn-n/70" />
          <i className="w-2 h-2 rounded-full bg-ok-n/70" />
        </span>
        <span className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3 truncate">{title}</span>
      </div>
      {/* body */}
      <div className="px-3.5 sm:px-4 py-3.5 font-mono text-[0.6875rem] sm:text-[0.75rem] leading-[1.9]">
        {lines.map((l, i) => (
          <p key={i} className={`h-type-loop ${TONES[l.t]} break-words`} style={{ "--d": `${stepDelay + i * 260}ms`, "--tdur": `${Math.max(0.5, l.text.length / 42)}s` } as React.CSSProperties}>
            {l.t === "cmd" ? <span className="text-acid-night">▸ </span> : l.t === "ok" ? <span>✓ </span> : l.t === "err" ? <span>✕ </span> : null}
            {l.text}
          </p>
        ))}
        <p className="text-cream-3" aria-hidden="true">
          <span className="text-acid-night">▸</span> <span className="caret" />
        </p>
      </div>
    </div>
  );
}
