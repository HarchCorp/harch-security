"use client";

/* McpOrbit (chantier 129) — the protocol surface, drawn honestly.
   Harch's answer to the agent-integration orbit: the hub is our signal mark;
   the orbiting chips are the surfaces the MCP server is being built to serve
   (generic categories — no third-party logos, no claimed integrations).
   The ring rotates slowly; the chips light in sequence; the status line says
   exactly where the build stands. */

import { Arm, armStyle } from "@/components/fx/arm";

const SURFACES = [
  { label: "your editor", note: "fix in place" },
  { label: "your terminal", note: "replay proofs" },
  { label: "your CI", note: "gate merges" },
  { label: "your repo host", note: "draft PRs" },
  { label: "your tracker", note: "file findings" },
  { label: "your team chat", note: "answer with evidence" },
] as const;

/* position chips on an ellipse, text stays upright */
function pos(i: number, n: number, rx: number, ry: number) {
  const a = (i / n) * Math.PI * 2 - Math.PI / 2;
  return { left: `${50 + rx * Math.cos(a)}%`, top: `${50 + ry * Math.sin(a)}%` };
}

export function McpOrbit({ className = "" }: { className?: string }) {
  return (
    <Arm className={`relative ${className}`} threshold={0.35} step={130}>
      <div className="relative aspect-square max-w-[520px] mx-auto pb-8" role="img"
        aria-label="Harch's planned MCP server at the center, serving the surfaces where teams already work: the editor, terminal, CI, repository host, tracker and team chat.">
        {/* orbit rings — the outer one drifts */}
        <svg viewBox="0 0 100 100" className="absolute inset-0 w-full h-full" aria-hidden="true">
          <ellipse cx="50" cy="50" rx="34" ry="34" fill="none" stroke="var(--color-hairline-2)" strokeWidth="0.35" />
          <ellipse cx="50" cy="50" rx="44" ry="44" fill="none" stroke="var(--color-hairline-2)" strokeWidth="0.35" strokeDasharray="1.2 2.4" className="orbit-ring" />
          {/* the pulse traveling the outer ring */}
          <circle r="1.1" fill="var(--color-acid)" className="orbit-pulse">
            <animateMotion dur="9s" repeatCount="indefinite" path="M 96 50 A 46 46 0 1 1 95.9 50 Z" />
          </circle>
        </svg>

        {/* hub */}
        <div className="absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 arm-pop" style={armStyle(0)}>
          <div className="w-[104px] h-[104px] rounded-[10px] border-2 border-ink bg-paper-2 shadow-[0_18px_40px_-16px_rgba(26,24,21,0.4)] grid place-items-center relative">
            <svg viewBox="0 0 40 40" className="w-[44px] h-[44px]" aria-hidden="true">
              <rect x="4" y="26" width="32" height="3" fill="var(--color-ink)" />
              <rect x="18.5" y="4" width="3" height="25" fill="var(--color-ink)" />
              <rect x="8" y="8" width="4" height="18" fill="var(--color-acid)" />
              <rect x="28" y="8" width="4" height="18" fill="var(--color-ink)" />
            </svg>
            <p className="absolute -bottom-6 left-1/2 -translate-x-1/2 whitespace-nowrap font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2">
              harch · mcp
            </p>
          </div>
        </div>

        {/* surface chips — light in sequence, text upright */}
        {SURFACES.map((s, i) => {
          const p = pos(i, SURFACES.length, 44, 44);
          return (
            <div
              key={s.label}
              className="absolute -translate-x-1/2 -translate-y-1/2 arm-settle"
              style={{ ...armStyle(i + 2), ...p, "--afrom": "10px" } as React.CSSProperties}
            >
              <div className="border border-hairline-2 bg-paper px-3 py-2 rounded-[3px] shadow-[0_10px_24px_-14px_rgba(26,24,21,0.35)] text-center">
                <p className="font-mono text-[0.625rem] text-ink leading-none whitespace-nowrap">{s.label}</p>
                <p className="font-mono text-[0.5625rem] text-ink-3 mt-1 leading-none whitespace-nowrap">{s.note}</p>
              </div>
            </div>
          );
        })}
      </div>

      <p className="mt-8 text-center font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3">
        the protocol surface, drawn as designed —{" "}
        <span className="text-ink-2">in the lab · no live integrations claimed</span>
      </p>
    </Arm>
  );
}
