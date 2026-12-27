"use client";

import { useRef } from "react";
import { Reveal } from "@/components/reveal";
import { useAutoAdvance, AdvanceBar } from "@/components/fx/auto-advance";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";

/* ============================================================================
   The kill chain (chantier 153) — rebuilt to the reference's own economy.

   What the reference shows: one luminous route on a deep field, five
   numbered stages, and SMALL TAGS hanging off the path with leader lines —
   the proof, the flaw, the origin line — never paragraphs, never big
   squares. Two cases alternate: the checkout flaw (IDOR 8.2) and the
   cloud route (exports bucket 9.1). The story steps are one line each;
   the tags carry the technical detail; the map carries the motion.

   Grammar held from the previous chantiers: the numbered stage rail, the
   moving brackets, the probes, the flaw ignition, the vault breathing.
   Everything that talked too much is gone — the callout chips, the
   artifact panels, the filed dossier. Illustrative; Meridian is a
   fictional target.
   ========================================================================== */

/* ---------------------------------------------------------------- data -- */

const NODES = [
  { id: 0, label: "Internet", x: 80, y: 168, shape: "dashed" as const },
  { id: 1, label: "Web app", x: 300, y: 106, shape: "solid" as const },
  { id: 2, label: "API", x: 520, y: 168, shape: "solid" as const },
  { id: 3, label: "Code + cloud", x: 740, y: 106, shape: "cells" as const },
  { id: 4, label: "Data", x: 940, y: 168, shape: "vault" as const },
];

/* stepped circuit route — enters and exits outside the frame: the route
   continues beyond what you can see */
const PATH_D = "M -60 168 H 190 V 106 H 410 V 168 H 630 V 106 H 840 V 168 H 1080";
/* cumulative route length at each node — drives the lit overlay */
const CUM = [0, 282, 564, 846, 1108];

/* a path tag — the reference's small label with its leader line */
type TagDef = {
  text: string;
  node: number;
  zone: "above" | "above2" | "below" | "below2" | "under";
  tone?: "err";
  show: number; /* the step from which the tag is lit */
};

type Kase = {
  id: string;
  tab: string;
  name: string;
  flawNode: number;
  breach: string; /* the run-in segment to the flaw */
  notes: string[]; /* one short note per node — the mobile rail */
  tags: TagDef[];
  steps: { active: number[]; bracket: number }[];
};

const CASES: Kase[] = [
  {
    id: "checkout",
    tab: "01",
    name: "The checkout flaw",
    flawNode: 2,
    breach: "M 410 168 H 520",
    notes: ["the open web", "checkout.meridian.shop", "POST /api/v1/orders", "src/api/orders.ts:41", "customer orders — PII"],
    tags: [
      { text: "checkout.meridian.shop", node: 1, zone: "above", show: 0 },
      { text: "missing authentication", node: 2, zone: "below", tone: "err", show: 1 },
      { text: "reported with a proof of concept", node: 2, zone: "below2", show: 1 },
      { text: "readable across tenants", node: 4, zone: "below", show: 2 },
      { text: "written in src/api/orders.ts:41", node: 3, zone: "above", show: 3 },
      { text: "merged in PR #482", node: 3, zone: "above2", show: 3 },
      { text: "served by ECS checkout-7f3b", node: 3, zone: "under", show: 3 },
    ],
    steps: [
      { active: [0, 1, 2], bracket: 1 },
      { active: [2], bracket: 2 },
      { active: [4], bracket: 4 },
      { active: [3], bracket: 3 },
    ],
  },
  {
    id: "cloud",
    tab: "02",
    name: "The cloud route",
    flawNode: 3,
    breach: "M 630 106 H 740",
    notes: ["the open web", "api.meridian.shop", "the deploy role, read-only", "infra/policies/exports.json", "tenant exports"],
    tags: [
      { text: "api.meridian.shop", node: 1, zone: "above", show: 0 },
      { text: "the deploy role, read-only", node: 2, zone: "below", show: 1 },
      { text: "public read on the exports bucket", node: 3, zone: "above", tone: "err", show: 1 },
      { text: "replayed from a clean session", node: 3, zone: "above2", show: 1 },
      { text: "tenant exports, public read", node: 4, zone: "below", show: 2 },
      { text: "critical · 9.1", node: 4, zone: "below2", tone: "err", show: 2 },
      { text: "declared in infra/policies/exports.json", node: 3, zone: "under", show: 3 },
    ],
    steps: [
      { active: [0, 1, 2], bracket: 1 },
      { active: [2, 3], bracket: 3 },
      { active: [4], bracket: 4 },
      { active: [3], bracket: 3 },
    ],
  },
];

const STEP_TITLES: { n: string; title: string }[] = [
  { n: "01", title: "The way in" },
  { n: "02", title: "The proof" },
  { n: "03", title: "What's at risk" },
  { n: "04", title: "Where to fix it" },
];

const STEP_TEXTS: Record<string, string[]> = {
  checkout: [
    "No credentials, no inside knowledge — the agent walks the checkout flow like a paying customer.",
    "Any session reads any tenant's orders. Two accounts, one replay — the finding lands with evidence.",
    "Every customer's order history — names, addresses, payments. Reach decides the priority.",
    "One missing check, written in src/api/orders.ts:41 — closed by the retest, not by a word.",
  ],
  cloud: [
    "The deploy role can list the storage buckets — and one of them exports its contents.",
    "The exports bucket grants public read. A signed URL, replayed from a clean session, proves it.",
    "Every tenant's export files — invoices, PII — readable by anyone holding the URL.",
    "One line of terraform, declared in infra/policies/exports.json — and the retest closes it.",
  ],
};

const STEP_MS = 7000;

/* ------------------------------------------------------- node glyphs -- */

/* each node's own technical mark — the mark rides the label line: dim when
   the node is quiet, bright when the story touches it */
const NODE_GLYPH: GlyphName[] = ["globe", "window", "endpoint", "branch", "vault"];
/* label half-widths (display 13.5px) — measured, so the mark clears the
   label's left edge instead of guessing */
const LABEL_HALF = [34, 33, 18, 52, 24];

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

function StageRail({ active }: { active: number[] }) {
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
            <span className={`font-mono text-[0.5625rem] sm:text-[0.625rem] shrink-0 ${lit ? "text-acid-night" : "text-cream-2/80"}`}>
              {String(nd.id + 1).padStart(2, "0")}
            </span>
            <Glyph
              name={NODE_GLYPH[i]}
              size={13}
              className={`shrink-0 transition-colors duration-500 ${lit ? "text-acid-night" : "text-cream-2/70"}`}
            />
            <span className={`font-mono text-[0.5625rem] sm:text-[0.625rem] tracking-[0.1em] uppercase truncate transition-colors duration-500 ${
              lit ? "text-cream" : "text-cream-2"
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
  const h = 30;
  const arm = 11;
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

/* the flaw ignition — red pixel-scatter around the flaw node */
function FlawScatter({ cx, cy, on }: { cx: number; cy: number; on: boolean }) {
  const pts: [number, number, number][] = [
    [12, -28, 5], [-20, -16, 4], [26, -10, 5], [-28, 14, 4], [18, 26, 5], [-8, 32, 4],
  ];
  return (
    <g opacity={on ? 1 : 0} style={{ transition: "opacity .5s" }}>
      {pts.map(([dx, dy, s], i) => (
        <rect key={i} x={cx + dx} y={cy + dy} width={s} height={s} fill="#e08585" opacity=".92" />
      ))}
    </g>
  );
}

/* a path tag — the reference's small label, its leader line, its tone dot.
   Zone geometry (labels sit BELOW every node, so the air above the upper
   row and below the lower row belongs to the tags alone):
   · above / above2 — stacked above an upper-row node, leader to its top
   · below / below2 — stacked below a lower-row node's label
   · under — below an upper-row node's label, chained to it */
function PathTag({ tag, on }: { tag: TagDef; on: boolean }) {
  const nd = NODES[tag.node];
  const w = Math.round(tag.text.length * 5.9) + 30;
  let cy: number; /* the tag's rect top */
  let ly1: number, ly2: number; /* the leader's span */
  if (tag.zone === "above") { cy = 28; ly1 = 48; ly2 = nd.y - 28; }
  else if (tag.zone === "above2") { cy = -8; ly1 = 13; ly2 = 27; }
  else if (tag.zone === "below") { cy = 232; ly1 = nd.y + 52; ly2 = 232; }
  else if (tag.zone === "below2") { cy = 268; ly1 = 253; ly2 = 267; }
  else { cy = 180; ly1 = nd.y + 54; ly2 = 180; } /* "under": below the upper row's label */
  const stroke = on ? "#ffffff" : "#2b2d33";
  return (
    <g opacity={on ? 1 : 0} style={{ transition: "opacity .55s cubic-bezier(.32,.72,0,1)" }}>
      <line x1={nd.x} y1={ly1} x2={nd.x} y2={ly2} stroke={on ? "#ffffff" : "#2b2d33"} strokeWidth="1" strokeDasharray="2 3" opacity={on ? 0.55 : 0.3} />
      <rect x={nd.x - w / 2} y={cy} width={w} height="20" rx="2" fill="#0c0d10" stroke={stroke} strokeWidth="1" />
      <rect x={nd.x - w / 2 + 8} y={cy + 8} width="4" height="4" fill={tag.tone === "err" ? "#e08585" : on ? "#f1f1f3" : "#71717a"} />
      <text x={nd.x + 4} y={cy + 13.5} textAnchor="middle" fontSize="9.5" fill={on ? "#f1f1f3" : "#71717a"} fontFamily="var(--font-mono)">
        {tag.text}
      </text>
    </g>
  );
}

/* the deep field — the world the route travels through: horizon band,
   scattered far pixels, a faint perspective floor under the scene */
function DeepField() {
  /* deterministic scatter — far pixels in the field */
  const dots: [number, number, number][] = [];
  let seed = 11;
  const rnd = () => {
    seed = (seed * 48271) % 2147483647;
    return seed / 2147483647;
  };
  for (let i = 0; i < 26; i++) {
    dots.push([Math.round(-60 + rnd() * 1120), Math.round(-14 + rnd() * 284), rnd() > 0.6 ? 2 : 1]);
  }
  /* the floor — converging lines under the route, a quiet perspective */
  const VP = { x: 600, y: 96 };
  const floorXs = [-70, 130, 330, 530, 730, 930, 1080];
  return (
    <g aria-hidden="true">
      {/* the horizon — the world's atmosphere behind the route */}
      <rect x="-70" y="-24" width="1150" height="356" fill="url(#kc-horizon)" />
      {/* the far pixels — depth, not decoration */}
      {dots.map(([x, y, s], i) => (
        <rect key={i} x={x} y={y} width={s} height={s} fill="#f1f1f3" opacity={0.05 + (i % 4) * 0.02} />
      ))}
      {/* the floor — the ground the map stands on */}
      {[296, 312, 328].map((y, i) => (
        <line key={y} x1="-70" y1={y} x2="1080" y2={y} stroke="#f1f1f3" strokeWidth="1" opacity={[0.05, 0.035, 0.02][i]} />
      ))}
      {floorXs.map((bx) => {
        const t = (288 - VP.y) / (330 - VP.y);
        const xTop = VP.x + (bx - VP.x) * t;
        return <line key={bx} x1={xTop} y1="288" x2={bx} y2="330" stroke="#f1f1f3" strokeWidth="1" opacity="0.03" />;
      })}
    </g>
  );
}

function Diagram({ kase, step }: { kase: Kase; step: number }) {
  const st = kase.steps[step];
  const active = st.active;
  const on = (i: number) => active.includes(i);
  const glowOn = step >= 1;
  const vaultOn = step >= 2;
  const lit = CUM[Math.max(...active)];
  const flaw = NODES[kase.flawNode];
  return (
    <svg
      viewBox="-70 -24 1150 360"
      className="w-full h-auto"
      role="img"
      aria-label={`Attack path for ${kase.name}: from the internet, through the web application and API, to code, cloud and customer data`}
    >
      <defs>
        <radialGradient id="kc-breach" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#e08585" stopOpacity=".38" />
          <stop offset="100%" stopColor="#e08585" stopOpacity="0" />
        </radialGradient>
        <radialGradient id="kc-vault" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#ffffff" stopOpacity=".3" />
          <stop offset="100%" stopColor="#ffffff" stopOpacity="0" />
        </radialGradient>
        <linearGradient id="kc-horizon" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#f1f1f3" stopOpacity="0" />
          <stop offset="0.42" stopColor="#f1f1f3" stopOpacity=".035" />
          <stop offset="0.62" stopColor="#f1f1f3" stopOpacity="0" />
        </linearGradient>
        <filter id="kc-lit-glow" x="-20%" y="-60%" width="140%" height="220%">
          <feGaussianBlur stdDeviation="4.2" />
        </filter>
      </defs>

      {/* the world — horizon, far pixels, the perspective floor */}
      <DeepField />

      {/* base trace — the whole route, present */}
      <path d={PATH_D} fill="none" stroke="#857e73" strokeWidth="2" />
      {/* the rail — a faint dotted promise over the FULL route, so the road
          ahead always reads as road — the story hasn't lit it yet, not broken */}
      <path d={PATH_D} fill="none" stroke="#f1f1f3" strokeWidth="1.2" strokeDasharray="1.5 7" opacity=".28" strokeLinecap="round" />

      {/* the lit route — white to the step's furthest node, glow twin under it */}
      <path
        d={PATH_D}
        pathLength="1108"
        fill="none"
        stroke="#ffffff"
        strokeWidth="6.5"
        opacity=".38"
        filter="url(#kc-lit-glow)"
        strokeDasharray={`${lit} 1108`}
        style={{ transition: "stroke-dasharray .8s cubic-bezier(.32,.72,0,1)" }}
      />
      <path
        d={PATH_D}
        pathLength="1108"
        fill="none"
        stroke="#ffffff"
        strokeWidth="2.6"
        strokeDasharray={`${lit} 1108`}
        style={{ transition: "stroke-dasharray .8s cubic-bezier(.32,.72,0,1)" }}
      />

      {/* the breach run-in — an erratic red entry into the flaw, lit on proof */}
      <path
        d={kase.breach}
        fill="none"
        stroke="#e08585"
        strokeWidth="2"
        strokeDasharray="2 3"
        opacity={glowOn ? 0.9 : 0}
        style={{ transition: "opacity .5s" }}
      />

      {/* breach glow + flaw ignition at the flaw node */}
      <circle cx={flaw.x} cy={flaw.y} r="36" fill="url(#kc-breach)" opacity={glowOn ? 1 : 0} style={{ transition: "opacity .6s" }} />
      <FlawScatter cx={flaw.x} cy={flaw.y} on={glowOn} />

      {/* vault breathing at the data node */}
      <circle cx={940} cy={168} r="48" fill="url(#kc-vault)" opacity={vaultOn ? undefined : 0} style={{ transition: "opacity .6s" }} className={vaultOn ? "h-breathe" : ""} />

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

      {/* the tags — the story's technical detail, hanging off the path */}
      {kase.tags.map((t) => (
        <PathTag key={t.text} tag={t} on={step >= t.show} />
      ))}

      {/* the moving brackets — they follow the story */}
      <Brackets target={st.bracket} />

      {NODES.map((nd, i) => {
        /* every label rides BELOW its node — the air above the upper row
           and below the lower row belongs to the tags alone, so no leader
           ever crosses a label (chantier 153 r2) */
        const labelY = nd.y + (nd.y > 137 ? 46 : 48);
        const activeNow = on(nd.id);
        const isFlaw = nd.id === kase.flawNode;
        const strokeCol = activeNow ? "#ffffff" : "#8a8478";
        const sw = activeNow ? "1.6" : "1.1";
        return (
          <g key={`${kase.id}-${nd.id}`} style={{ transition: "opacity .45s cubic-bezier(.32,.72,0,1)", opacity: activeNow ? 1 : 0.8 }}>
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
            {nd.shape === "cells" && (
              <g>
                <rect x={nd.x - 27} y={nd.y - 27} width="54" height="54" rx="4" fill="#141519" stroke={strokeCol} strokeWidth={sw} style={{ transition: "stroke .45s" }} />
                {[[nd.x - 9, nd.y - 9], [nd.x + 9, nd.y - 9], [nd.x - 9, nd.y + 9], [nd.x + 9, nd.y + 9]].map(([cx, cy], j) => (
                  <circle key={j} cx={cx} cy={cy} r="2.4" fill="#ffffff" opacity={activeNow ? 1 : 0.5} />
                ))}
              </g>
            )}
            {nd.shape === "vault" && (
              <g>
                <circle cx={nd.x} cy={nd.y} r="30" fill="#141519" stroke={strokeCol} strokeWidth={sw} style={{ transition: "stroke .45s" }} />
                <circle cx={nd.x} cy={nd.y} r="21" fill="none" stroke={strokeCol} strokeWidth="1" strokeDasharray="2 3" opacity=".8" />
              </g>
            )}
            {isFlaw && (
              <rect x={nd.x - 17} y={nd.y - 17} width="34" height="34" fill="none" stroke={strokeCol} strokeWidth="1" strokeDasharray="3 4" opacity=".7" style={{ transition: "stroke .45s" }} />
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
                the story */}
            <g
              transform={`translate(${nd.x - LABEL_HALF[i] - 18}, ${labelY - 10})`}
              style={{ transition: "opacity .45s" }}
              opacity={activeNow ? 1 : 0.4}
            >
              <NODE_MARK id={i} tone={activeNow ? "#f1f1f3" : "#71717a"} />
            </g>
          </g>
        );
      })}
    </svg>
  );
}

/* mobile vertical version — the case's notes ride each stage */
function DiagramMobile({ kase, step }: { kase: Kase; step: number }) {
  const active = kase.steps[step].active;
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
              {kase.notes[i]}
            </p>
            {nd.id === kase.flawNode && step >= 1 && (
              <span className="inline-flex mt-2 chip chip-proof">reproduced with proof</span>
            )}
          </div>
        </div>
      ))}
    </div>
  );
}

/* ------------------------------------------------------------ section -- */

export function KillChain() {
  const hostRef = useRef<HTMLDivElement | null>(null);
  /* the walk: 8 frames = 2 cases × 4 steps — the case flips when its story
     completes, the reference's "several cases, and it changes" */
  const { index: frame, select, pinned, inView } = useAutoAdvance(CASES.length * 4, STEP_MS, hostRef);
  const kaseIdx = Math.min(CASES.length - 1, Math.floor(frame / 4));
  const step = frame % 4;
  const kase = CASES[kaseIdx];
  const stepTexts = STEP_TEXTS[kase.id];

  return (
    <section className="night bg-night bg-grid-night relative overflow-hidden">
      {/* the fog the route travels through — depth behind the map, not a box */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute inset-0"
        style={{ background: "radial-gradient(560px 300px at 22% 26%, rgba(212,243,74,.08), transparent 70%), radial-gradient(820px 460px at 74% 66%, rgba(243,241,236,.075), transparent 70%)" }}
      />
      <div className="container-h pt-section pb-24" ref={hostRef}>
        {/* the header — the two-line display left, the muted line right */}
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
            Most tools hand you a count. Harch shows the narrative — how the
            agent got in, what it reached, and the exact line that opened the door.
          </p>
        </Reveal>

        {/* the case switcher — two engagements, one map: the route redraws */}
        <Reveal className="flex flex-wrap items-center gap-2 mb-6">
          <span className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3/70 mr-2">
            Two engagements
          </span>
          {CASES.map((c, i) => (
            <button
              key={c.id}
              onClick={() => select(i * 4 + step)}
              aria-pressed={kaseIdx === i}
              className={`font-mono text-[0.6875rem] tracking-[0.08em] uppercase border rounded-[2px] px-3 py-1.5 transition-colors duration-300 ${
                kaseIdx === i
                  ? "border-white/60 text-cream bg-white/[0.05]"
                  : "border-nline text-cream-3 hover:text-cream-2 hover:border-nline-2"
              }`}
            >
              <span className={kaseIdx === i ? "text-acid-night" : "text-cream-3/70"}>{c.tab}</span>
              <span className="ml-2">{c.name}</span>
            </button>
          ))}
        </Reveal>

        {/* the map — full-bleed to the viewport edges. The route enters from
            outside the frame and exits the other side: the story continues. */}
        <Reveal delay={90} className="mt-2">
          <StageRail active={kase.steps[step].active} />
        </Reveal>
        <Reveal delay={120} className="mt-6 hidden md:block">
          <div style={{ width: "100vw", marginLeft: "calc(50% - 50vw)" }}>
            <Diagram kase={kase} step={step} />
          </div>
        </Reveal>
        <Reveal delay={120} className="mt-10 md:hidden">
          <DiagramMobile kase={kase} step={step} />
        </Reveal>

        {/* four-step stepper — one line per step, no artifact wall */}
        <Reveal delay={180} className="mt-10 hidden md:block">
          <div role="tablist" aria-label="Finding story steps" className="grid grid-cols-4 gap-px bg-nline border border-nline rounded-[3px] overflow-hidden">
            {STEP_TITLES.map((s, i) => (
              <button
                key={s.n}
                role="tab"
                aria-selected={step === i}
                onClick={() => select(kaseIdx * 4 + i)}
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
                    step === i ? "text-cream-2 max-h-24" : "text-cream-3/70 max-h-0 overflow-hidden"
                  }`}
                >
                  {stepTexts[i]}
                </span>
              </button>
            ))}
          </div>
          <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-2">
            {pinned ? "auto-play paused — click a step or a case to keep it pinned" : "advancing on its own — the next case follows this one"}
          </p>
        </Reveal>

        {/* vertical stepper — mobile */}
        <Reveal delay={180} className="mt-10 md:hidden">
          <div role="tablist" aria-label="Finding story steps" className="flex flex-col gap-1.5">
            {STEP_TITLES.map((s, i) => (
              <button
                key={s.n}
                role="tab"
                aria-selected={step === i}
                onClick={() => select(kaseIdx * 4 + i)}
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
                      step === i ? "text-cream-2 max-h-24" : "text-cream-3/80 max-h-0 overflow-hidden"
                    }`}
                  >
                    {stepTexts[i]}
                  </span>
                </span>
                <AdvanceBar active={step === i} pinned={pinned} inView={inView} interval={STEP_MS} color="var(--color-acid-night)" />
              </button>
            ))}
          </div>
        </Reveal>

        <p className="mt-8 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-2">
          Illustrative — Meridian is a fictional target
        </p>
      </div>
    </section>
  );
}
