"use client";

/* AttackPath (chantier 129) — the cloud path window, armed.
   Account columns settle in, nodes pop, the proven path draws wire by wire,
   the choke point pings, the data node ignites, and the draft-PR card slides
   over the corner — the sequence plays when scrolled into view, then rests.
   Mobile: the same path as a chip-walk. Illustrative; Meridian is fictional. */

import { Arm, armStyle } from "@/components/fx/arm";
import { Corners } from "@/components/fx/corners";

const W = 760;
const H = 330;

/* proven path nodes */
const P = {
  internet: { x: 66, y: 44 },
  web: { x: 200, y: 108 },
  api: { x: 200, y: 196 },
  role: { x: 418, y: 152 },
  data: { x: 636, y: 120 },
  ci: { x: 418, y: 250 },
  analytics: { x: 636, y: 226 },
};

const wire = (a: { x: number; y: number }, b: { x: number; y: number }) =>
  `M ${a.x} ${a.y} C ${(a.x + b.x) / 2} ${a.y}, ${(a.x + b.x) / 2} ${b.y}, ${b.x} ${b.y}`;

const PROVEN: [keyof typeof P, keyof typeof P][] = [
  ["internet", "web"],
  ["web", "api"],
  ["api", "role"],
  ["role", "data"],
];
const REACHABLE: [keyof typeof P, keyof typeof P][] = [
  ["role", "analytics"],
  ["ci", "role"],
];

const LABEL: Record<keyof typeof P, string> = {
  internet: "internet",
  web: "checkout-web",
  api: "orders-api",
  role: "deploy-role",
  data: "exports bucket",
  ci: "ci-runner",
  analytics: "analytics",
};

const NOTE: Record<keyof typeof P, string> = {
  internet: "the open web",
  web: "load balancer · prod",
  api: "container service · prod",
  role: "over-privileged role",
  data: "customer invoices",
  ci: "compute · ci",
  analytics: "dataset · gcp",
};

const COLUMNS = [
  { x: 200, label: "aws · prod", note: "12 resources" },
  { x: 418, label: "aws · ci", note: "07 resources" },
  { x: 636, label: "gcp · data", note: "09 resources" },
];

function Desktop() {
  return (
    <div className="night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)]">
      <Corners />
      {/* header */}
      <div className="flex flex-wrap items-center justify-between gap-2 px-4 py-2.5 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-2 truncate">
          Cloud <span className="text-nline-2">›</span> Attack paths <span className="text-nline-2">›</span> <span className="text-cream">Internet to customer invoices</span>
        </p>
        <span className="font-mono text-[0.5625rem] text-cream-3 shrink-0">
          4 hops · <span className="text-warn-n">ranked 01 of 03</span>
        </span>
      </div>

      <Arm threshold={0.3} step={95}>
        <div className="relative bg-night-2 bg-dots-night">
          <svg viewBox={`0 0 ${W} ${H}`} className="w-full h-auto" role="img" aria-label="Proven attack path: internet through checkout-web and orders-api, across the deploy-role choke point, to a bucket of customer invoices. Analytics is reachable but not on the path.">
            {/* account column plates */}
            {COLUMNS.map((c, i) => (
              <g key={c.label}>
                <rect
                  x={c.x - 92} y={64} width="184" height={H - 84} rx="5"
                  fill="rgba(27,25,23,0.55)" stroke="var(--color-nline)" strokeDasharray="3 4"
                  className="arm-settle"
                  style={{ "--ai": i, "--afrom": "18px" } as React.CSSProperties}
                />
                <text x={c.x} y={54} textAnchor="middle" fontSize="10" fill="var(--color-cream-2)" fontFamily="var(--font-mono)" className="arm-rise" style={armStyle(i)}>
                  {c.label}
                </text>
                <text x={c.x} y={H - 8} textAnchor="middle" fontSize="9" fill="var(--color-cream-3)" fontFamily="var(--font-mono)" className="arm-rise" style={armStyle(i)}>
                  {c.note}
                </text>
              </g>
            ))}

            {/* reachable-but-not-proven (dashed, dim, arrowed) */}
            {REACHABLE.map(([a, b], i) => {
              const dx = P[b].x - (P[a].x + 54);
              const dy = P[b].y - P[a].y;
              const len = Math.hypot(dx, dy) || 1;
              const bx = P[b].x - 54 * (dx / len);
              const by = P[b].y - 15 * (dy / len);
              return (
                <g key={`${a}${b}`} className="arm-lit" style={{ "--ai": 6 + i } as React.CSSProperties}>
                  <path d={wire(P[a], P[b])} fill="none" stroke="var(--color-nline-2)" strokeWidth="1.1" strokeDasharray="3 5" />
                  <circle cx={bx} cy={by} r="2" fill="var(--color-nline-2)" />
                </g>
              );
            })}

            {/* the proven path — draws wire by wire */}
            {PROVEN.map(([a, b], i) => (
              <path
                key={`${a}${b}`}
                d={wire(P[a], P[b])}
                fill="none"
                stroke={b === "data" ? "var(--color-err-n)" : "var(--color-acid-night)"}
                strokeWidth="1.7"
                strokeLinecap="round"
                className="arm-dash"
                style={{ "--alen": 260, "--ai": 4 + i, "--astep": "160ms" } as React.CSSProperties}
              />
            ))}

            {/* nodes */}
            {(Object.keys(P) as (keyof typeof P)[]).map((k, i) => {
              const isRole = k === "role";
              const isData = k === "data";
              return (
                <g key={k}>
                  {isRole && (
                    <circle cx={P[k].x} cy={P[k].y} r="23" fill="none" stroke="var(--color-warn-n)" strokeWidth="1" opacity="0" className="arm-lit h-ping" style={{ "--ai": 8 } as React.CSSProperties} />
                  )}
                  {isData && (
                    <circle cx={P[k].x} cy={P[k].y} r="26" fill="none" stroke="var(--color-err-n)" strokeWidth="1" opacity="0" className="arm-lit h-breathe" style={{ "--ai": 9 } as React.CSSProperties} />
                  )}
                  <rect
                    x={P[k].x - 54} y={P[k].y - 15} width="108" height="30" rx="3"
                    fill="var(--color-night)"
                    className="arm-pop"
                    style={{ ...armStyle(i + 4), stroke: isRole ? "var(--color-warn-n)" : isData ? "var(--color-err-n)" : "var(--color-nline-2)", strokeWidth: 1.2 } as React.CSSProperties}
                  />
                  <text x={P[k].x} y={P[k].y - 1} textAnchor="middle" fontSize="10" fill="var(--color-cream)" fontFamily="var(--font-mono)" className="arm-lit" style={armStyle(i + 4)}>
                    {LABEL[k]}
                  </text>
                  <text x={P[k].x} y={P[k].y + 11} textAnchor="middle" fontSize="9" fill={isRole ? "var(--color-warn-n)" : isData ? "var(--color-err-n)" : "var(--color-cream-3)"} fontFamily="var(--font-mono)" className="arm-lit" style={armStyle(i + 4)}>
                    {NOTE[k]}
                  </text>
                  {isRole && (
                    <text x={P[k].x} y={P[k].y - 42} textAnchor="middle" fontSize="9" fill="var(--color-warn-n)" fontFamily="var(--font-mono)" letterSpacing="1.5" className="arm-lit" style={{ "--ai": 8 } as React.CSSProperties}>
                      CHOKE POINT
                    </text>
                  )}
                </g>
              );
            })}
          </svg>

          {/* draft PR card — slides over the corner */}
          <div className="absolute bottom-3 right-3 w-[240px] night rounded-[3px] border border-nline bg-night-2 shadow-[0_18px_40px_-16px_rgba(0,0,0,0.7)] overflow-hidden arm-slide hidden sm:block" style={{ "--ai": 10, "--adx": "40px", "--astep": "160ms" } as React.CSSProperties}>
            <div className="flex items-center gap-1.5 px-2.5 py-1.5 border-b border-nline bg-night">
              <span className="flex gap-1" aria-hidden="true">
                <i className="w-1.5 h-1.5 rounded-full bg-err-n/70" />
                <i className="w-1.5 h-1.5 rounded-full bg-warn-n/70" />
                <i className="w-1.5 h-1.5 rounded-full bg-ok-n/70" />
              </span>
              <p className="font-mono text-[0.5625rem] text-cream-3 truncate">meridian/infra · draft PR</p>
            </div>
            <div className="px-2.5 py-2.5">
              <p className="font-mono text-[0.625rem] text-cream leading-snug">Close the path at deploy-role</p>
              <pre className="mt-2 font-mono text-[0.5625rem] leading-[1.8] overflow-x-auto"><span className="text-err-n">- trusted_services = ["orders-api"]</span>{"\n"}<span className="text-ok-n">+ trusted_services = ["ci-runner"]</span></pre>
              <p className="mt-2 font-mono text-[0.5625rem] text-cream-3">retest replays the path after merge</p>
            </div>
          </div>
        </div>
      </Arm>

      {/* legend + severity strip */}
      <div className="px-4 pt-3.5 pb-4 border-t border-nline bg-night flex flex-wrap items-center gap-x-4 gap-y-2">
        <span className="flex items-center gap-2 font-mono text-[0.5625rem] text-cream-3">
          <svg width="18" height="2" aria-hidden="true"><line x1="0" y1="1" x2="18" y2="1" stroke="var(--color-acid-night)" strokeWidth="1.6" /></svg>
          proven path
        </span>
        <span className="flex items-center gap-2 font-mono text-[0.5625rem] text-cream-3">
          <svg width="18" height="2" aria-hidden="true"><line x1="0" y1="1" x2="18" y2="1" stroke="var(--color-nline-2)" strokeWidth="1.2" strokeDasharray="3 3" /></svg>
          reachable, not on the path
        </span>
        <span className="ml-auto flex items-center gap-2 min-w-0">
          <span className="chip chip-high !text-[0.5625rem] !py-0 !px-1.5 shrink-0">high</span>
          <span className="font-mono text-[0.5625rem] text-cream-3 truncate hidden sm:block">
            internet › checkout-web › orders-api › deploy-role › exports bucket
          </span>
        </span>
      </div>
    </div>
  );
}

/* mobile — the walk */
function ChipWalk() {
  const HOPS: [string, string][] = [
    ["internet", "the open web"],
    ["checkout-web", "load balancer · prod"],
    ["orders-api", "container service · prod"],
    ["deploy-role", "choke point — over-privileged"],
    ["exports bucket", "customer invoices"],
  ];
  return (
    <div className="night rounded-[4px] border border-nline bg-night-2 overflow-hidden">
      <div className="px-4 py-2.5 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-2">Cloud <span className="text-nline-2">›</span> Attack paths <span className="text-cream-3">· 4 hops</span></p>
      </div>
      <div className="px-4 py-4 flex flex-col gap-1.5">
        {HOPS.map(([h, n], i) => (
          <div key={h} className="flex items-center gap-2.5">
            <span className={`font-mono text-[0.625rem] px-2 py-1 rounded-[2px] border ${
              h === "deploy-role" ? "text-warn-n border-warn-n/50" : h === "exports bucket" ? "text-err-n border-err-n/50" : "text-cream-2 border-nline-2"
            }`}>{h}</span>
            <span className="font-mono text-[0.5625rem] text-cream-3">{n}</span>
            {i < HOPS.length - 1 && <span className="font-mono text-[0.5625rem] text-cream-3 ml-auto" aria-hidden="true">↓</span>}
          </div>
        ))}
        <p className="mt-2 font-mono text-[0.5625rem] text-cream-3">cheapest cut: deploy-role · retest replays the path</p>
      </div>
    </div>
  );
}

export function AttackPath({ className = "" }: { className?: string }) {
  return (
    <div className={className}>
      <div className="hidden sm:block"><Desktop /></div>
      <div className="sm:hidden"><ChipWalk /></div>
    </div>
  );
}
