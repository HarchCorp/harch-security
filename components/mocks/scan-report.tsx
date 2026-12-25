"use client";

/* ScanReport — the white-box mock: a source scan report with the
   "since the last scan" delta tiles and a findings table where each row was
   traced through the source. Illustrative; Meridian is a fictional target. */

import { Corners } from "@/components/fx/corners";

const FINDINGS = [
  { title: "SQL built from the raw query string in order search", where: "src/search/orders.ts:88", state: "Came back", tone: "critical" },
  { title: "IDOR on /api/v1/orders/:id", where: "src/api/orders.ts:41", state: "New", tone: "high" },
  { title: "Verbose stack traces on unhandled errors", where: "middleware/error.ts:19", state: "New", tone: "neutral" },
] as const;

const TILES: [string, string, string][] = [
  ["New", "02", "text-ink"],
  ["Fixed", "00", "text-ink-3"],
  ["Still there", "01", "text-ink-2"],
  ["Came back", "01", "text-err"],
];

export function ScanReport({ className = "" }: { className?: string }) {
  return (
    <div className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)] ${className}`}>
      <Corners />
      {/* header */}
      <div className="flex flex-wrap items-center justify-between gap-3 px-4 py-2.5 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-2 truncate">
          meridian/payments-api <span className="text-cream-3">· scan #14</span>
        </p>
        <span className="chip chip-proof !text-[0.5625rem] !py-0.5 !px-1.5">
          <i className="w-1 h-1 rounded-full bg-acid-night h-blink" aria-hidden="true" />
          completed · 28m
        </span>
      </div>

      <div className="px-4 py-4 flex flex-col gap-4">
        {/* confirmed line */}
        <div>
          <p className="font-display text-[1.0625rem] text-cream">
            03 confirmed <span className="text-cream-3 font-normal text-[0.8125rem]">— each traced through the source</span>
          </p>
          <div className="mt-2 flex items-center gap-3">
            <div className="flex h-[6px] rounded-[2px] overflow-hidden w-[140px] border border-nline">
              <span className="bg-err-n" style={{ flex: 1 }} />
              <span className="bg-warn-n" style={{ flex: 1 }} />
              <span className="bg-nline-2" style={{ flex: 1 }} />
            </div>
            <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">critical 01 · high 01 · medium 01</span>
          </div>
        </div>

        {/* delta tiles */}
        <div>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">Since the last scan</p>
          <div className="grid grid-cols-4 gap-px border border-nline rounded-[3px] overflow-hidden bg-nline">
            {TILES.map(([label, value, tone], i) => (
              <div key={label} className="bg-night-2 px-2.5 py-2.5 h-pop" style={{ "--d": `${120 + i * 90}ms` } as React.CSSProperties}>
                <p className={`font-display font-medium text-[1.25rem] leading-none ${tone}`}>{value}</p>
                <p className="font-mono text-[0.5rem] tracking-[0.1em] uppercase text-cream-3 mt-1.5">{label}</p>
              </div>
            ))}
          </div>
        </div>

        {/* findings table */}
        <div className="border border-nline rounded-[3px] overflow-hidden">
          {FINDINGS.map((f, i) => (
            <div key={f.title} className={`flex items-center justify-between gap-3 px-3 py-2.5 ${i > 0 ? "border-t border-nline" : ""} bg-night-2`}>
              <span className="min-w-0">
                <span className="block font-mono text-[0.6875rem] text-cream truncate">{f.title}</span>
                <span className="block font-mono text-[0.5625rem] text-cream-3 mt-0.5 truncate">{f.where}</span>
              </span>
              <span className={`chip chip-${f.tone === "neutral" ? "neutral" : f.tone} !text-[0.5rem] !py-0 !px-1.5 shrink-0`}>
                {f.state}
              </span>
            </div>
          ))}
        </div>
        <p className="font-mono text-[0.5625rem] text-cream-3 leading-relaxed">
          Every candidate was replayed before it counted — traced from the route to the query that made it real.
        </p>
      </div>
    </div>
  );
}
