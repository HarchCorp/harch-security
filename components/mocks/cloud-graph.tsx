"use client";

/* CloudGraph — the cloud attack-path mock: a node graph where the active route
   carries a comet packet, the choke point pings, and account pills show where
   the path crosses boundaries. Desktop renders the SVG map; mobile falls back
   to a chip-row walk of the same path. Illustrative; Meridian is fictional. */

import { Corners } from "@/components/fx/corners";

const NODES = [
  { id: "internet", label: "Internet", x: 70, y: 120, note: "the open web" },
  { id: "web", label: "checkout-web", x: 235, y: 62, note: "public app" },
  { id: "api", label: "orders-api", x: 400, y: 120, note: "ECS · prod" },
  { id: "role", label: "deploy-role", x: 560, y: 62, note: "choke point" },
  { id: "data", label: "exports bucket", x: 700, y: 120, note: "customer data" },
];

const PATH_D = "M 70 120 C 125 120 180 62 235 62 C 290 62 345 120 400 120 C 455 120 505 62 560 62 C 610 62 650 120 700 120";

const HOPS = ["internet", "checkout-web", "orders-api", "deploy-role", "exports bucket"];

function Graph() {
  return (
    <div className="relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)]">
      <Corners />
      <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-2 truncate">Cloud <span className="text-nline-2">›</span> Attack paths <span className="text-cream-3">· ranked 01 of 03</span></p>
        <span className="font-mono text-[0.5625rem] text-acid-night shrink-0 hidden sm:block">discovered read-only</span>
      </div>

      {/* the map */}
      <div className="px-3 pt-4 pb-2 bg-night-2 bg-dots-night">
        <svg viewBox="0 0 770 190" className="w-full h-auto" role="img" aria-label="Attack path from the internet through the web app, the API and a deploy role, to a bucket of customer data">
          {/* base path */}
          <path d={PATH_D} fill="none" stroke="var(--color-nline-2)" strokeWidth="1.4" />
          {/* comet trail */}
          <path
            d={PATH_D}
            fill="none"
            stroke="var(--color-acid-night)"
            strokeWidth="2.2"
            strokeLinecap="round"
            strokeDasharray="10 300"
            className="h-comet"
            style={{ "--cfrom": 320, "--cto": -40, "--cdur": "4.6s" } as React.CSSProperties}
          />
          <path
            d={PATH_D}
            fill="none"
            stroke="#f1f1f3"
            strokeWidth="1"
            strokeLinecap="round"
            strokeDasharray="3 308"
            className="h-comet"
            style={{ "--cfrom": 320, "--cto": -40, "--cdur": "4.6s", "--cdel": "0.18s" } as React.CSSProperties}
          />

          {NODES.map((n) => {
            const isChoke = n.id === "role";
            const isTarget = n.id === "data";
            return (
              <g key={n.id}>
                {isChoke && (
                  <circle cx={n.x} cy={n.y} r="26" fill="none" stroke="var(--color-warn-n)" strokeWidth="1" className="h-ping" />
                )}
                {isTarget && (
                  <circle cx={n.x} cy={n.y} r="26" fill="none" stroke="var(--color-err-n)" strokeWidth="1" opacity=".5" className="h-breathe" />
                )}
                <rect
                  x={n.x - 46} y={n.y - 17} width="92" height="34" rx="3"
                  fill="var(--color-night)"
                  stroke={isChoke ? "var(--color-warn-n)" : isTarget ? "var(--color-err-n)" : "var(--color-nline-2)"}
                  strokeWidth="1.2"
                />
                <text x={n.x} y={n.y - 2} textAnchor="middle" fontSize="10.5" fill="var(--color-cream)" fontFamily="var(--font-mono)">
                  {n.label}
                </text>
                <text x={n.x} y={n.y + 10} textAnchor="middle" fontSize="8" fill={isChoke ? "var(--color-warn-n)" : "var(--color-cream-3)"} fontFamily="var(--font-mono)">
                  {n.note}
                </text>
                {isChoke && (
                  <text x={n.x} y={n.y - 26} textAnchor="middle" fontSize="8.5" fill="var(--color-warn-n)" fontFamily="var(--font-mono)" letterSpacing="1">
                    CHOKE POINT
                  </text>
                )}
              </g>
            );
          })}
        </svg>
      </div>

      {/* footer chips */}
      <div className="px-4 py-3 border-t border-nline bg-night flex flex-wrap items-center gap-2">
        <span className="chip chip-neutral !text-[0.5625rem] !py-0.5">internet → data · 4 hops</span>
        <span className="chip chip-neutral !text-[0.5625rem] !py-0.5">aws · prod</span>
        <span className="chip chip-neutral !text-[0.5625rem] !py-0.5">aws · ci</span>
        <span className="chip chip-critical !text-[0.5625rem] !py-0.5 !gap-1">sensitive data</span>
        <span className="ml-auto font-mono text-[0.5625rem] text-cream-3 hidden sm:block">cheapest cut: deploy-role</span>
      </div>
    </div>
  );
}

/* mobile: the same path as a walkable chip row */
function ChipWalk() {
  return (
    <div className="rounded-[4px] border border-nline bg-night-2 overflow-hidden">
      <div className="px-4 py-2.5 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-2">Cloud <span className="text-nline-2">›</span> Attack paths</p>
      </div>
      <div className="px-4 py-4 flex flex-col gap-1.5">
        {HOPS.map((h, i) => (
          <div key={h} className="flex items-center gap-2.5">
            <span className={`font-mono text-[0.625rem] px-2 py-1 rounded-[2px] border ${
              h === "deploy-role"
                ? "text-warn-n border-warn-n/50"
                : h === "exports bucket"
                  ? "text-err-n border-err-n/50"
                  : "text-cream-2 border-nline-2"
            }`}>
              {h}
            </span>
            {i < HOPS.length - 1 && (
              <span className="font-mono text-[0.5625rem] text-cream-3" aria-hidden="true">↓</span>
            )}
          </div>
        ))}
        <p className="mt-2 font-mono text-[0.5625rem] text-cream-3">4 hops · choke point: deploy-role</p>
      </div>
    </div>
  );
}

export function CloudGraph() {
  return (
    <div>
      <div className="hidden sm:block"><Graph /></div>
      <div className="sm:hidden"><ChipWalk /></div>
    </div>
  );
}
