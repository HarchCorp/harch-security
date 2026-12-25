"use client";

/* RetestLedger — the retest mock: a ledger of fix attempts where every row is
   a replay of the proof, ending in the one that fails and closes the finding.
   Extracted from components/home/runs.tsx (chantier 128-B) so the home runs
   section and the /how-it-works journey share one artifact. Illustrative;
   Meridian is a fictional target. */

import { Corners } from "@/components/fx/corners";

export function RetestLedger({ className = "" }: { className?: string }) {
  const rows = [
    ["retest 01 · fix attempted", "still reproduces — 200 OK", "text-warn-n"],
    ["retest 02 · fix attempted", "still reproduces — 200 OK", "text-warn-n"],
    ["retest 03 · fix merged", "replaying the proof…", "text-cream-3"],
    ["retest 04 · today", "GET /api/v1/orders/1043 → 403", "text-ok-n"],
  ] as const;
  return (
    <div className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)] ${className}`}>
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
