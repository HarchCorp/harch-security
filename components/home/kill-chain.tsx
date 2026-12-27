"use client";

import { useRef } from "react";
import { Reveal } from "@/components/reveal";
import { useAutoAdvance, AdvanceBar } from "@/components/fx/auto-advance";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";
import { Dossier } from "@/components/home/dossier";

/* The kill chain — how one flaw becomes a story.
   The route is a stepped circuit (pixel-trace aesthetic); probes travel it
   continuously; per step the corner brackets MOVE to the node that matters,
   the flaw at the API ignites into a red pixel-scatter, and the callout chips
   swap. A four-column stepper (desktop) auto-advances with a progress bar.
   Illustrative; Meridian is a fictional target. */

/* ---------------------------------------------------------------- data -- */

const NODES = [
  { id: 0, label: "Internet", x: 80, y: 168, note: "the open web", shape: "dashed" as const, meta: null },
  { id: 1, label: "Web app", x: 300, y: 106, note: "checkout.meridian.shop", shape: "solid" as const, meta: "swept 2h ago" },
  { id: 2, label: "API", x: 520, y: 168, note: "POST /api/v1/orders", shape: "flaw" as const, meta: null },
  { id: 3, label: "Code + cloud", x: 740, y: 106, note: "src/api/orders.ts:41 · PR #482", shape: "cells" as const, meta: "served by ECS checkout-7f3b" },
  { id: 4, label: "Data", x: 940, y: 168, note: "customer orders — PII", shape: "vault" as const, meta: "readable across tenants" },
];

/* stepped circuit route — the trace an attacker's packets follow. It enters
   and exits outside the frame: the route continues beyond what you can see. */
const PATH_D = "M -60 168 H 190 V 106 H 410 V 168 H 630 V 106 H 840 V 168 H 1080";

/* cumulative route length at each node — drives the lit overlay */
const CUM = [0, 282, 564, 846, 1108];

type Step = {
  n: string;
  title: string;
  text: string;
  active: number[]; // highlighted nodes
  bracket: number; // node the corner brackets frame
  artifact: "curl" | "fix" | "impact" | null;
  callouts: [string, string][];
};

const STEPS: Step[] = [
  {
    n: "01",
    title: "The way in",
    text: "The agent tries your application from the outside, exactly like a real attacker — no credentials, no inside knowledge. It walks the checkout flow and finds a door the team forgot to close.",
    active: [0, 1, 2],
    bracket: 1,
    artifact: null,
    callouts: [
      ["target", "checkout.meridian.shop"],
      ["entry", "the checkout flow"],
      ["credentials", "a normal user account"],
    ],
  },
  {
    n: "02",
    title: "The proof",
    text: "Any logged-in user could read any tenant's order history. The agent proves it with two sessions and records the exact requests — the finding lands with evidence, not a hunch.",
    active: [2],
    bracket: 2,
    artifact: "curl",
    callouts: [
      ["request", "GET /api/v1/orders/1043"],
      ["result", "200 OK — not the owner"],
      ["reported", "with a proof of concept"],
    ],
  },
  {
    n: "03",
    title: "What's at risk",
    text: "That open door reaches every customer's order — names, addresses, payment history. Reach decides priority: this one goes to the top of the queue, not into a backlog of counters.",
    active: [3, 4],
    bracket: 4,
    artifact: "impact",
    callouts: [
      ["reaches", "every tenant's order history"],
      ["data", "names · addresses · payment refs"],
      ["priority", "ranked by reach, not by count"],
    ],
  },
  {
    n: "04",
    title: "Where to fix it",
    text: "The missing check was written in src/api/orders.ts:41 and merged in PR #482. The fix names the line, the change that introduced it — and the retest that closes the finding once merged.",
    active: [3],
    bracket: 3,
    artifact: "fix",
    callouts: [
      ["written in", "src/api/orders.ts:41"],
      ["merged in", "PR #482"],
      ["closed by", "the retest, not a word"],
    ],
  },
];

const STEP_MS = 7000;

/* ------------------------------------------------------- node glyphs -- */

/* each node's own technical mark (chantier 143) — the mark rides the
   label line: dim when the node is quiet, bright when the story touches
   it. The mark names the stage the way an engineering drawing names a
   part: globe = the open web, window = the app, brackets = the route,
   branch = the code that owns it, vault = the data. */
const NODE_GLYPH: GlyphName[] = ["globe", "window", "endpoint", "branch", "vault"];

/* label half-widths (display 13.5px) — measured, so the mark clears the
   label's left edge instead of guessing */
const LABEL_HALF = [34, 33, 18, 52, 24];

/* the in-diagram node marks — the same alphabet as the Glyph library,
   drawn as raw SVG groups so they live inside the circuit's own svg.
   12×12 drawing space, stroke = the passed tone, one pixel accent each. */
function NODE_MARK({ id, tone }: { id: number; tone: string }) {
  const st = { stroke: tone, strokeWidth: 1.2, fill: "none" } as const;
  switch (id) {
    case 0: /* globe — the open web */
      return (
        <g>
          <circle cx="6" cy="6" r="5" {...st} />
          <ellipse cx="6" cy="6" rx="5" ry="2" stroke={tone} strokeWidth=".8" fill="none" opacity=".7" />
          <line x1="6" y1="1" x2="6" y2="11" stroke={tone} strokeWidth=".8" opacity=".7" />
          <rect x="5.4" y="5.4" width="1.2" height="1.2" fill={tone} />
        </g>
      );
    case 1: /* window — the app */
      return (
        <g>
          <rect x="1" y="1.5" width="10" height="9" rx="1" {...st} />
          <line x1="1" y1="4" x2="11" y2="4" stroke={tone} strokeWidth=".8" opacity=".7" />
          <circle cx="2.6" cy="2.8" r=".6" fill={tone} />
          <circle cx="4.2" cy="2.8" r=".6" fill={tone} opacity=".6" />
          <rect x="2.6" y="5.4" width="3.4" height="1.1" fill={tone} opacity=".5" />
          <rect x="2.6" y="7.4" width="5.4" height="1.1" fill={tone} opacity=".25" />
        </g>
      );
    case 2: /* endpoint — the route */
      return (
        <g>
          <path d="M4 2 H1.8 V10 H4" {...st} />
          <path d="M8 2 H10.2 V10 H8" {...st} />
          <rect x="5" y="5.2" width="2.2" height="1.6" fill={tone} />
          <line x1="5" y1="8.4" x2="7.2" y2="8.4" stroke={tone} strokeWidth=".9" opacity=".5" />
        </g>
      );
    case 3: /* branch — the code that owns it */
      return (
        <g>
          <path d="M1.5 3 H4.4 C7 3 6.2 6 8.8 6 H10.6" {...st} />
          <path d="M1.5 9 H4.4 C7 9 6.2 6 8.8 6" stroke={tone} strokeWidth="1.2" fill="none" opacity=".6" />
          <circle cx="1.5" cy="3" r="1.1" fill={tone} />
          <circle cx="1.5" cy="9" r="1.1" fill={tone} opacity=".55" />
          <circle cx="10.6" cy="6" r="1.1" fill={tone} />
        </g>
      );
    default: /* vault — the data */
      return (
        <g>
          <rect x="1.5" y="1.5" width="9" height="9" rx="1" {...st} />
          <rect x="4" y="4" width="4" height="4" fill={tone} opacity=".85" />
          <rect x="5.1" y="5.1" width="1.8" height="1.8" fill="#0c0d10" opacity=".4" />
        </g>
      );
  }
}

/* ------------------------------------------------------------ stage rail -- */

/* The stage rail — the reference's own numbered band (its 01 INTERNET →
   02 WEBSITE → 03 API → 04 CODE+CLOUD → 05 DATA strip), in Harch's
   grammar: one hairline row, five cells, each its glyph; the nodes the
   active story-step touches carry the acid mark. A mini-map for the
   whole circuit — the diagram below is the zoom-in. (chantier 143) */
function StageRail({ step }: { step: number }) {
  const active = STEPS[step].active;
  return (
    <div
      className="flex border-t border-nline"
      aria-label="The five stages of the chain: internet, website, API, code and cloud, data"
    >
      {NODES.map((nd, i) => {
        const lit = active.includes(nd.id);
        return (
          <div
            key={nd.id}
            className={`relative flex-1 min-w-0 flex items-center gap-2 sm:gap-2.5 py-3 px-2 sm:px-3 border-l border-nline first:border-l-0 transition-colors duration-500 ${
              lit ? "bg-white/[0.03]" : ""
            }`}
          >
            {lit && <span aria-hidden="true" className="absolute left-0 right-0 top-0 h-[2px] bg-acid-night" />}
            <span className={`font-mono text-[0.5625rem] sm:text-[0.625rem] shrink-0 ${lit ? "text-acid-night" : "text-cream-3/70"}`}>
              {String(nd.id + 1).padStart(2, "0")}
            </span>
            <Glyph
              name={NODE_GLYPH[i]}
              size={13}
              className={`shrink-0 transition-colors duration-500 ${lit ? "text-acid-night" : "text-cream-3/60"}`}
            />
            <span className={`font-mono text-[0.5625rem] sm:text-[0.625rem] tracking-[0.1em] uppercase truncate transition-colors duration-500 ${
              lit ? "text-cream" : "text-cream-3"
            }`}>
              {nd.id === 3 ? "code+cloud" : nd.label.toLowerCase()}
            </span>
          </div>
        );
      })}
    </div>
  );
}

/* -------------------------------------------------------------- pieces -- */

/* the moving corner brackets — four L-marks framing the node that matters */
function Brackets({ target }: { target: number }) {
  const nd = NODES[target];
  const h = 34;
  const arm = 12;
  const corners = [
    `M ${-h} ${-h + arm} V ${-h} H ${-h + arm}`,
    `M ${h - arm} ${-h} H ${h} V ${-h + arm}`,
    `M ${h} ${h - arm} V ${h} H ${h - arm}`,
    `M ${-h + arm} ${h} H ${-h} V ${h - arm}`,
  ];
  return (
    <g
      style={{
        transform: `translate(${nd.x}px, ${nd.y}px)`,
        transition: "transform .6s cubic-bezier(.32,.72,0,1)",
      }}
    >
      {corners.map((d, i) => (
        <path key={i} d={d} fill="none" stroke="#ffffff" strokeWidth="1.6" strokeLinecap="square" />
      ))}
    </g>
  );
}

/* the flaw ignition — red pixel-scatter around the API node */
function FlawScatter({ on }: { on: boolean }) {
  const pts: [number, number, number][] = [
    [12, -28, 5], [-20, -16, 4], [26, -10, 5], [-28, 14, 4], [18, 26, 5], [-8, 32, 4],
  ];
  return (
    <g opacity={on ? 1 : 0} style={{ transition: "opacity .5s" }}>
      {pts.map(([dx, dy, s], i) => (
        <rect
          key={i}
          x={520 + dx}
          y={168 + dy}
          width={s}
          height={s}
          fill="#e08585"
          opacity=".92"
        />
      ))}
    </g>
  );
}

function Diagram({ step }: { step: number }) {
  const active = STEPS[step].active;
  const on = (i: number) => active.includes(i);
  const glowOn = step >= 1;
  const vaultOn = step >= 2;
  const lit = CUM[Math.max(...STEPS[step].active)];
  return (
    <svg
      viewBox="-70 -56 1150 356"
      className="w-full h-auto"
      role="img"
      aria-label="Attack path from the internet, through the web application and API, to code, cloud and customer data"
    >
      <defs>
        <radialGradient id="kc-breach" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#e08585" stopOpacity=".5" />
          <stop offset="100%" stopColor="#e08585" stopOpacity="0" />
        </radialGradient>
        <radialGradient id="kc-vault" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#ffffff" stopOpacity=".45" />
          <stop offset="100%" stopColor="#ffffff" stopOpacity="0" />
        </radialGradient>
        <filter id="kc-lit-glow" x="-20%" y="-60%" width="140%" height="220%">
          <feGaussianBlur stdDeviation="3.4" />
        </filter>
      </defs>

      {/* base trace — the whole route, present */}
      <path d={PATH_D} fill="none" stroke="#6a645b" strokeWidth="2" />

      {/* the lit route — acid up to the step's furthest node, glow twin under it */}
      <path
        d={PATH_D}
        pathLength="1108"
        fill="none"
        stroke="#ffffff"
        strokeWidth="6"
        opacity=".3"
        filter="url(#kc-lit-glow)"
        strokeDasharray={`${lit} 1108`}
        style={{ transition: "stroke-dasharray .8s cubic-bezier(.32,.72,0,1)" }}
      />
      <path
        d={PATH_D}
        pathLength="1108"
        fill="none"
        stroke="#ffffff"
        strokeWidth="2.4"
        strokeDasharray={`${lit} 1108`}
        style={{ transition: "stroke-dasharray .8s cubic-bezier(.32,.72,0,1)" }}
      />

      {/* the breach run-in — an erratic red entry into the flaw, lit on proof */}
      <path
        d="M 410 168 H 520"
        fill="none"
        stroke="#e08585"
        strokeWidth="2"
        strokeDasharray="2 3"
        opacity={glowOn ? 0.9 : 0}
        style={{ transition: "opacity .5s" }}
      />

      {/* breach glow + flaw ignition at the API node */}
      <circle cx={520} cy={168} r="72" fill="url(#kc-breach)" opacity={glowOn ? 1 : 0} style={{ transition: "opacity .6s" }} />
      <FlawScatter on={glowOn} />

      {/* vault breathing at the data node */}
      <circle cx={940} cy={168} r="66" fill="url(#kc-vault)" opacity={vaultOn ? undefined : 0} style={{ transition: "opacity .6s" }} className={vaultOn ? "h-breathe" : ""} />

      {/* probes — lead with glow + two trailing packets */}
      <circle r="4.5" fill="#ffffff" className="probe">
        <animateMotion dur="7.5s" repeatCount="indefinite" path={PATH_D} />
      </circle>
      <circle r="3" fill="#d4d4d8" opacity=".55" className="probe">
        <animateMotion dur="7.5s" begin="-0.28s" repeatCount="indefinite" path={PATH_D} />
      </circle>
      <circle r="2.2" fill="#949e6a" opacity=".35">
        <animateMotion dur="7.5s" begin="-0.56s" repeatCount="indefinite" path={PATH_D} />
      </circle>
      <circle r="10" fill="none" stroke="#ffffff" strokeWidth="1" opacity="0.35">
        <animateMotion dur="7.5s" repeatCount="indefinite" path={PATH_D} />
      </circle>

      {/* the moving brackets — they follow the story */}
      <Brackets target={STEPS[step].bracket} />

      {/* the code branch — the fix route down to the PR that introduced it.
          It swerves around the node's serving metadata. */}
      <path
        d="M 740 136 C 786 162, 786 200, 740 232"
        fill="none"
        stroke="#3f3f46"
        strokeWidth="1.4"
        strokeDasharray="3 4"
        opacity={step === 3 ? 0.9 : 0.25}
        style={{ transition: "opacity .5s" }}
      />
      <g opacity={step === 3 ? 1 : 0.35} style={{ transition: "opacity .5s" }}>
        <rect x="660" y="232" width="160" height="26" rx="2" fill="#0c0d10" stroke={step === 3 ? "#ffffff" : "#2b2d33"} strokeWidth="1" />
        <text x="740" y="249" textAnchor="middle" fontSize="10.5" fill={step === 3 ? "#ffffff" : "#71717a"} fontFamily="var(--font-mono)">
          PR #482 — THE FIX
        </text>
      </g>

      {NODES.map((nd, i) => {
        const below = nd.y > 137;
        /* chantier 141 (X009/X010): above-midline notes cleared the node-box top
           by −5px (text clipped into the box border) — label/note lifted */
        const labelY = below ? nd.y + 48 : nd.y - 44;
        const noteY = below ? nd.y + 66 : nd.y - 30;
        /* the cells node's meta sits left of the code branch — the dashed
           connector crossed it at y≈154 (chantier 141 X010) */
        const metaX = nd.id === 3 ? nd.x - 92 : nd.x;
        const activeNow = on(nd.id);
        const strokeCol = activeNow ? "#ffffff" : "#8a8478";
        const sw = activeNow ? "1.6" : "1.1";
        return (
          <g key={nd.id} style={{ transition: "opacity .45s cubic-bezier(.32,.72,0,1)", opacity: activeNow ? 1 : 0.8 }}>
            {activeNow && (
              <circle cx={nd.x} cy={nd.y} r="34" fill="none" stroke="#ffffff" strokeWidth="1" opacity=".5" className="h-ping" />
            )}
            {/* the node body — the form carries the meaning:
                origin (dashed), surface (solid), the flaw (bracketed),
                code (cells), data (the vault) */}
            {nd.shape === "dashed" && (
              <circle cx={nd.x} cy={nd.y} r="26" fill="#0c0d10" stroke={strokeCol} strokeWidth="1.4" strokeDasharray="4 5" style={{ transition: "stroke .45s" }} />
            )}
            {nd.shape === "solid" && (
              <rect x={nd.x - 27} y={nd.y - 27} width="54" height="54" rx="4" fill="#141519" stroke={strokeCol} strokeWidth={sw} style={{ transition: "stroke .45s" }} />
            )}
            {nd.shape === "flaw" && (
              <g>
                <rect x={nd.x - 27} y={nd.y - 27} width="54" height="54" rx="4" fill="#141519" stroke={strokeCol} strokeWidth={sw} style={{ transition: "stroke .45s" }} />
                <rect x={nd.x - 17} y={nd.y - 17} width="34" height="34" fill="none" stroke={strokeCol} strokeWidth="1" strokeDasharray="3 4" opacity=".7" />
              </g>
            )}
            {nd.shape === "cells" && (
              <g>
                <rect x={nd.x - 27} y={nd.y - 27} width="54" height="54" rx="4" fill="#141519" stroke={strokeCol} strokeWidth={sw} style={{ transition: "stroke .45s" }} />
                {[[nd.x - 9, nd.y - 9], [nd.x + 9, nd.y - 9], [nd.x - 9, nd.y + 9], [nd.x + 9, nd.y + 9]].map(([cx, cy], i) => (
                  <circle key={i} cx={cx} cy={cy} r="2.4" fill="#ffffff" opacity={activeNow ? 1 : 0.5} />
                ))}
              </g>
            )}
            {nd.shape === "vault" && (
              <g>
                <circle cx={nd.x} cy={nd.y} r="30" fill="#141519" stroke={strokeCol} strokeWidth={sw} style={{ transition: "stroke .45s" }} />
                <circle cx={nd.x} cy={nd.y} r="21" fill="none" stroke={strokeCol} strokeWidth="1" strokeDasharray="2 3" opacity=".8" />
              </g>
            )}
            <text
              x={nd.x}
              y={nd.y + 4}
              textAnchor="middle"
              fontSize="13"
              fill={activeNow ? "#f1f1f3" : "#a1a1aa"}
              fontFamily="var(--font-mono)"
              style={{ transition: "fill .45s" }}
            >
              {String(nd.id + 1).padStart(2, "0")}
            </text>
            <text
              x={nd.x}
              y={labelY}
              textAnchor="middle"
              fontSize="13.5"
              fill={activeNow ? "#f1f1f3" : "#a1a1aa"}
              fontFamily="var(--font-display)"
              fontWeight="500"
            >
              {nd.label}
            </text>
            {/* the node's technical mark — rides the label line, lights with
                the story (chantier 143) */}
            <g
              transform={`translate(${nd.x - LABEL_HALF[i] - 18}, ${labelY - 10})`}
              style={{ transition: "opacity .45s" }}
              opacity={activeNow ? 1 : 0.4}
            >
              <NODE_MARK id={i} tone={activeNow ? "#f1f1f3" : "#71717a"} />
            </g>
            <text
              x={nd.x}
              y={noteY}
              textAnchor="middle"
              fontSize="11"
              fill={activeNow ? "#ffffff" : "#71717a"}
              fontFamily="var(--font-mono)"
              style={{ transition: "fill .45s" }}
            >
              {nd.note}
            </text>
            {nd.meta && (
              <text
                x={metaX}
                y={nd.y > 137 ? nd.y + 82 : nd.y + 48}
                textAnchor="middle"
                fontSize="9.5"
                fill="#52525b"
                fontFamily="var(--font-mono)"
                opacity=".8"
              >
                {nd.meta}
              </text>
            )}
          </g>
        );
      })}

      {/* proof chip under the API node — clear of all labels */}
      <g opacity={step === 1 ? 1 : 0.5} style={{ transition: "opacity .45s" }}>
        <rect
          x={438}
          y={256}
          width="164"
          height="26"
          rx="2"
          fill="#0c0d10"
          stroke={step === 1 ? "#ffffff" : "#2b2d33"}
          strokeWidth="1"
        />
        <text x={520} y={273} textAnchor="middle" fontSize="10.5" fill="#ffffff" fontFamily="var(--font-mono)">
          REPRODUCED WITH PROOF
        </text>
        <line x1={520} y1={234} x2={520} y2={256} stroke={step === 1 ? "#ffffff" : "#2b2d33"} strokeWidth="1" strokeDasharray="2 3" opacity={step === 1 ? 0.7 : 0.3} />
      </g>
    </svg>
  );
}

/* mobile vertical version */
function DiagramMobile({ step }: { step: number }) {
  const active = STEPS[step].active;
  return (
    <div className="flex flex-col md:hidden" aria-hidden="true">
      {NODES.map((nd, i) => (
        <div key={nd.id} className="flex items-stretch gap-4">
          <div className="flex flex-col items-center">
            <div
              className={`w-11 h-11 rounded-full border flex items-center justify-center font-mono text-[0.75rem] transition-colors duration-500 ${
                active.includes(nd.id)
                  ? "border-acid-night text-acid-night bg-night-2"
                  : "border-nline-2 text-cream-3 bg-night"
              }`}
            >
              {String(nd.id + 1).padStart(2, "0")}
            </div>
            {i < NODES.length - 1 && (
              <div className={`w-px flex-1 min-h-[26px] my-1 transition-colors duration-500 ${active.includes(nd.id) && active.includes(nd.id + 1) ? "bg-acid-night" : "bg-nline"}`} />
            )}
          </div>
          <div className="pt-2 pb-6">
            <p className={`font-display text-[0.9375rem] transition-colors duration-500 ${active.includes(nd.id) ? "text-cream" : "text-cream-3"}`}>
              {nd.label}
            </p>
            <p
              className={`font-mono text-[0.6875rem] mt-1 transition-colors duration-500 ${active.includes(nd.id) ? "text-acid-night" : "text-cream-3/70"}`}
            >
              {nd.note}
            </p>
            {nd.id === 2 && (
              <span className="inline-flex mt-2 chip chip-proof">reproduced with proof</span>
            )}
          </div>
        </div>
      ))}
    </div>
  );
}

/* swapping callout chips under the map */
function Callouts({ step }: { step: number }) {
  const chips = STEPS[step].callouts;
  return (
    <div className="flex flex-wrap gap-2 min-h-[30px] mt-1 justify-center" aria-hidden="true">
      {chips.map(([label, value], i) => (
        <span
          key={`${step}-${label}`}
          className="h-pop inline-flex items-center gap-2 border border-nline bg-night rounded-[2px] px-2.5 py-1.5"
          style={{ "--d": `${i * 110}ms` } as React.CSSProperties}
        >
          <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">{label}</span>
          <span className="font-mono text-[0.6875rem] text-acid-night">{value}</span>
        </span>
      ))}
    </div>
  );
}

function Artifact({ kind }: { kind: Step["artifact"] }) {
  if (kind === "curl") {
    return (
      <div>
        <p className="kicker mb-2.5">The proof, replayable</p>
        <pre className="code-block !bg-night-3 text-[0.75rem]">{`# session B (attacker) reads order 1043 — owned by tenant A
$ curl -H "Authorization: Bearer $B" \\
  https://checkout.meridian.shop/api/v1/orders/1043

HTTP/1.1 200 OK
{ "id": 1043, "items": [...], "customer_email": "…" }`}</pre>
      </div>
    );
  }
  if (kind === "impact") {
    return (
      <div>
        <p className="kicker mb-2.5">What the door reaches</p>
        <ul className="!my-0 text-cream-2">
          <li>Every tenant&apos;s order history — names, addresses, payment references</li>
          <li>Reachable by any registered account, no privilege required</li>
          <li>Ranked first in the queue: reach decides priority</li>
        </ul>
      </div>
    );
  }
  if (kind === "fix") {
    return (
      <div>
        <p className="kicker mb-2.5">Where to fix it</p>
        <div className="grid grid-cols-2 gap-px bg-nline border border-nline rounded-[3px] overflow-hidden text-[0.8125rem]">
          {[
            ["Written in", "src/api/orders.ts:41"],
            ["Merged in", "PR #482"],
            ["Served by", "ECS task checkout-7f3b"],
            ["Closed by", "the retest, not a human's word"],
          ].map(([k, v]) => (
            <div key={k} className="bg-night-2 px-4 py-3">
              <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">{k}</p>
              <p className="font-mono text-[0.8125rem] text-cream mt-1 break-words">{v}</p>
            </div>
          ))}
        </div>
      </div>
    );
  }
  return null;
}

/* ------------------------------------------------------------ section -- */

export function KillChain() {
  const hostRef = useRef<HTMLDivElement | null>(null);
  const { index: step, select, pinned, inView } = useAutoAdvance(STEPS.length, STEP_MS, hostRef);

  return (
    <section className="night bg-night bg-grid-night relative overflow-hidden">
      {/* the fog the route travels through — depth behind the map, not a box */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{ background: "radial-gradient(560px 300px at 22% 26%, rgba(212,243,74,.08), transparent 70%), radial-gradient(820px 460px at 74% 66%, rgba(243,241,236,.075), transparent 70%)" }}
      />
      <div className="container-h py-section" ref={hostRef}>
        {/* chantier 142 (A1-03): the reference's asymmetric heading row —
            the two-line display left, the muted supporting paragraph right,
            baseline-aligned — instead of the symmetric stacked header */}
        <Reveal className="grid lg:grid-cols-[1.75fr_1fr] gap-8 lg:gap-14 items-end mb-10">
          <div>
            <p className="kicker kicker-acid mb-5">The kill chain</p>
            <h2 className="display-2 text-cream">
              A list tells you what&apos;s broken.
              <br />
              <span className="text-cream-2">A story tells you how.</span>
            </h2>
          </div>
          <p className="lg:pb-1.5 text-body muted-2 max-w-[26rem]">
            Most tools hand you a count. Harch shows the narrative of a real
            intrusion — how the agent got in, what it reached, and the exact
            line of code that opened the door.
          </p>
        </Reveal>

        {/* the map — full-bleed to the viewport edges. The route enters from
            outside the frame and exits the other side: the story continues. */}
        <Reveal delay={90} className="mt-8">
          <StageRail step={step} />
        </Reveal>
        <Reveal delay={120} className="mt-6 hidden md:block">
          <div style={{ width: "100vw", marginLeft: "calc(50% - 50vw)" }}>
            <Diagram step={step} />
          </div>
        </Reveal>
        <Reveal delay={120} className="mt-10 md:hidden">
          <DiagramMobile step={step} />
        </Reveal>

        {/* swapping callouts */}
        <div className="hidden md:block mt-7">
          <Callouts step={step} />
        </div>

        {/* four-column stepper — desktop */}
        <Reveal delay={180} className="mt-10 hidden md:block">
          <div role="tablist" aria-label="Finding story steps" className="grid grid-cols-4 gap-px bg-nline border border-nline rounded-[3px] overflow-hidden">
            {STEPS.map((s, i) => (
              <button
                key={s.n}
                role="tab"
                aria-selected={step === i}
                onClick={() => select(i)}
                className={`relative text-left px-5 py-4 transition-colors duration-300 overflow-hidden ${
                  step === i ? "bg-night-2" : "bg-night hover:bg-night-2/60"
                }`}
              >
                <AdvanceBar active={step === i} pinned={pinned} inView={inView} interval={STEP_MS} color="var(--color-acid-night)" className="top-0" />
                <span className={`font-mono text-[0.75rem] ${step === i ? "text-acid-night" : "text-cream-3"}`}>{s.n}</span>
                <span className={`block font-display text-[1.0625rem] mt-1.5 ${step === i ? "text-cream" : "text-cream-2"}`}>
                  {s.title}
                </span>
                <span
                  className={`block text-[0.8125rem] mt-1 leading-relaxed transition-all duration-300 ${
                    step === i ? "text-cream-2 max-h-40" : "text-cream-3/70 max-h-0 overflow-hidden"
                  }`}
                >
                  {s.text}
                </span>
              </button>
            ))}
          </div>
          <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3/70">
            {pinned ? "auto-play paused — click another step to keep it pinned" : "advancing on its own — click a step to pin it"}
          </p>
        </Reveal>

        {/* vertical stepper — mobile */}
        <Reveal delay={180} className="mt-10 md:hidden">
          <div role="tablist" aria-label="Finding story steps" className="flex flex-col gap-1.5">
            {STEPS.map((s, i) => (
              <button
                key={s.n}
                role="tab"
                aria-selected={step === i}
                onClick={() => select(i)}
                className={`relative flex items-start gap-4 text-left px-4 py-4 border rounded-[3px] transition-all duration-300 overflow-hidden ${
                  step === i
                    ? "border-acid-night/60 bg-night-2"
                    : "border-nline bg-night/40 hover:border-nline-2"
                }`}
              >
                <span className={`font-mono text-[0.8125rem] mt-0.5 ${step === i ? "text-acid-night" : "text-cream-3"}`}>
                  {s.n}
                </span>
                <span>
                  <span className={`block font-display text-[1.0625rem] ${step === i ? "text-cream" : "text-cream-2"}`}>
                    {s.title}
                  </span>
                  <span
                    className={`block text-small mt-1 leading-relaxed transition-all duration-300 ${
                      step === i ? "text-cream-2 max-h-40" : "text-cream-3/80 max-h-0 overflow-hidden"
                    }`}
                  >
                    {s.text}
                  </span>
                </span>
                <AdvanceBar active={step === i} pinned={pinned} inView={inView} interval={STEP_MS} color="var(--color-acid-night)" />
              </button>
            ))}
          </div>
        </Reveal>

        {/* the artifact — what the step produces */}
        <Reveal delay={220} className="mt-10 max-w-4xl">
          <div className="panel !bg-night-2 !border-nline rounded-[3px] p-6 sm:p-8 min-h-[240px]" key={step}>
            <span className="h-pop block">
              <Artifact kind={STEPS[step].artifact} />
              {STEPS[step].artifact === null && (
                <div>
                  <p className="kicker mb-2.5">Outside, like an attacker</p>
                  <ul className="!my-0 text-cream-2">
                    <li>No credentials, no inside knowledge, no source to start from</li>
                    <li>Walks the real application: pages, forms, API calls, redirects</li>
                    <li>Stays inside the scope you authorized — enforced in code, not policy</li>
                  </ul>
                </div>
              )}
              <p className="mt-6 pt-4 border-t border-nline font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
                Illustrative run — Meridian is a fictional target
              </p>
            </span>
          </div>
        </Reveal>

        {/* chantier 145 — the story ends as a record: the filed dossier
            closes the section, the artifact the whole narrative lands in */}
        <Dossier />
      </div>
    </section>
  );
}
