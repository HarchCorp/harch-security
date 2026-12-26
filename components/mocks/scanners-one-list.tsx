"use client";

/* ScannersOneList (chantier 129) — the merge, armed.
   The design argument drawn: six alert feeds on the left (tick bars grow),
   dotted convergence curves draw into the merge chip, and the ranked list
   on the right staggers in — paths, not counters. Footnote keeps it honest.
   Illustrative; bar heights show alert volume, not measured counts. */

import { Arm, armStyle } from "@/components/fx/arm";
import { Corners } from "@/components/fx/corners";

const FEEDS = [
  { label: "exposure", h: 74 },
  { label: "IAM", h: 92 },
  { label: "network", h: 58 },
  { label: "workloads", h: 66 },
  { label: "identities", h: 44 },
  { label: "data stores", h: 36 },
] as const;

const RANKED = [
  { path: "internet → customer invoices", hops: "balancer · api · role · bucket", sev: "high" },
  { path: "ci-runner → analytics", hops: "role · federation · dataset", sev: "medium" },
  { path: "orders-api → orders-db", hops: "pod · netpol · secret", sev: "medium" },
  { path: "nightly-sync → exports", hops: "lambda · policy · object", sev: "low" },
] as const;

export function ScannersOneList({ className = "" }: { className?: string }) {
  return (
    <Arm className={`relative ${className}`} threshold={0.3} step={90}>
      <div className="grid lg:grid-cols-[1.05fr_1fr] gap-0 night rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)]">
        <Corners />
        {/* left — the feeds and the convergence */}
        <div className="relative border-b lg:border-b-0 lg:border-r border-nline bg-night-2 bg-dots-night px-5 pt-8 pb-10">
          <p className="absolute top-3 left-4 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3/70">
            six feeds in
          </p>
          <div className="flex items-end justify-between gap-3 h-[150px]">
            {FEEDS.map((f, i) => (
              <div key={f.label} className="flex flex-col items-center gap-2 min-w-0 flex-1">
                <div
                  className="w-[26px] arm-grow"
                  style={{
                    ...armStyle(i),
                    height: `${f.h}px`,
                    background: "repeating-linear-gradient(to bottom, var(--color-cream-3) 0 4px, transparent 4px 6px)",
                    opacity: 0.72,
                  }}
                  aria-hidden="true"
                />
                <p className="font-mono text-[0.5625rem] uppercase tracking-[0.06em] text-cream-3 truncate arm-lit" style={armStyle(i)}>
                  {f.label}
                </p>
              </div>
            ))}
          </div>

          {/* convergence curves → the merge chip → the line to the list */}
          <svg viewBox="0 0 380 96" className="w-full h-auto mt-1" aria-hidden="true">
            {FEEDS.map((_, i) => {
              const x0 = 24 + i * 66;
              const x1 = 190;
              return (
                <path
                  key={i}
                  d={`M ${x0} 4 C ${x0 + 18} 52, ${x1 - 34} 44, ${x1 - 2} 50`}
                  fill="none"
                  stroke="var(--color-acid-night)"
                  strokeWidth="1.1"
                  strokeDasharray="3 4"
                  className="arm-dash"
                  style={{ "--alen": 130, "--ai": i, "--astep": "110ms" } as React.CSSProperties}
                />
              );
            })}
            <circle cx="190" cy="50" r="21" fill="var(--color-night)" stroke="var(--color-acid-night)" strokeWidth="1.2" className="arm-pop" style={armStyle(7)} />
            <text x="190" y="53" textAnchor="middle" fontSize="10" fill="var(--color-cream)" fontFamily="var(--font-mono)" className="arm-lit" style={armStyle(8)}>
              06→01
            </text>
            <path d="M 211 50 H 356" fill="none" stroke="var(--color-acid-night)" strokeWidth="1.4" className="arm-dash" style={{ "--alen": 150, "--ai": 9 } as React.CSSProperties} />
            <text x="284" y="82" textAnchor="middle" fontSize="9" fill="var(--color-cream-3)" fontFamily="var(--font-mono)" className="arm-lit" style={armStyle(10)}>
              correlated · ranked by reach
            </text>
          </svg>
        </div>

        {/* right — the ranked list */}
        <div className="bg-night-2 flex flex-col">
          <p className="px-5 pt-4 pb-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 border-b border-nline">
            One list out — ranked by what it reaches
          </p>
          <div className="flex flex-col flex-1">
            {RANKED.map((r, i) => (
              <div
                key={r.path}
                className={`arm-rise flex items-center gap-3 px-5 py-3 ${i > 0 ? "border-t border-nline" : ""} ${
                  i === 0 ? "bg-acid-night/[0.05] border-l-2 border-l-acid-night" : ""
                }`}
                style={armStyle(i + 7)}
              >
                <span className={`font-mono text-[0.5625rem] ${i === 0 ? "text-acid-night" : "text-cream-3/60"}`}>
                  {String(i + 1).padStart(2, "0")}
                </span>
                <span className="min-w-0 flex-1">
                  <span className="block font-mono text-[0.6875rem] text-cream truncate">{r.path}</span>
                  <span className="block font-mono text-[0.5625rem] text-cream-3 mt-0.5 truncate">{r.hops}</span>
                </span>
                <span className={`chip !text-[0.5625rem] !py-0 !px-1.5 shrink-0 ${
                  r.sev === "high" ? "chip-high" : r.sev === "medium" ? "chip-neutral" : "chip-dropped"
                }`}>{r.sev}</span>
              </div>
            ))}
          </div>
          <p className="px-5 py-3 border-t border-nline font-mono text-[0.5625rem] text-cream-3/80 leading-relaxed">
            Each path names its choke point and ships a draft fix. Illustrative — bar heights show alert volume, not measured counts.
          </p>
        </div>
      </div>
    </Arm>
  );
}
