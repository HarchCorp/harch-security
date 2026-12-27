"use client";

/* ============================================================================
   blocks.tsx (chantier 149/150) — the console's shared primitives and its
   data visualizations. One register: night panes, mono micro-labels, state
   dots, tabular numbers.

   Chantier 150 — the four viz (the day strip, the coverage map, the rate
   chart, the hash chain) are redrawn as purpose-built interactive SVG:
   real hit targets, keyboard paths, crosshair readouts, draw-in motion.
   Every viz still draws its data from canon-derived props — no invented
   series. Reduced-motion: everything renders its final state.
   ========================================================================== */

import { useEffect, useRef, useState, useCallback } from "react";
import { useRouter } from "next/navigation";
import { CountUp } from "@/components/fx/count-up";
import { useMotionOK } from "@/components/fx/typewriter";

/* ------------------------------------------------------------ module head -- */

export function ModuleHead({
  kicker,
  title,
  sub,
  actions,
}: {
  kicker: string;
  title: string;
  sub?: string;
  actions?: React.ReactNode;
}) {
  return (
    <div className="flex flex-wrap items-end justify-between gap-x-8 gap-y-3 mb-6">
      <div className="min-w-0">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-2">{kicker}</p>
        <h1 className="font-display font-medium text-[1.375rem] sm:text-[1.625rem] leading-[1.15] text-cream">{title}</h1>
        {sub ? <p className="mt-2 font-mono text-[0.6875rem] tracking-[0.03em] text-cream-3 max-w-2xl">{sub}</p> : null}
      </div>
      {actions ? <div className="flex items-center gap-3">{actions}</div> : null}
    </div>
  );
}

/* ------------------------------------------------------------- stat tiles -- */

export function Tile({
  label,
  value,
  note,
  tone = "cream",
  big,
}: {
  label: string;
  value: string;
  note?: string;
  tone?: "cream" | "ok" | "warn" | "err";
  big?: boolean;
}) {
  const toneCls = tone === "ok" ? "text-ok-n" : tone === "warn" ? "text-warn-n" : tone === "err" ? "text-err-n" : "text-cream";
  return (
    <div className="cs-tile">
      <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">{label}</p>
      <p className={`font-display font-medium tabular-nums ${big ? "text-[1.75rem]" : "text-[1.375rem]"} leading-none ${toneCls}`}>{value}</p>
      {note ? <p className="mt-2 font-mono text-[0.625rem] leading-[1.5] text-cream-3">{note}</p> : null}
    </div>
  );
}

/* ------------------------------------------------------------- the odo ----- */
/* A number that rolls its digits on mount — the console's live feel, honest:
   it lands on the canon's own number. */

export function Odo({ value, className = "" }: { value: string; className?: string }) {
  const ok = useMotionOK();
  if (!ok) return <span className={`tabular-nums ${className}`}>{value}</span>;
  return (
    <span className={`cs-odo ${className}`} aria-label={value}>
      {value.split("").map((ch, i) =>
        /\d/.test(ch) ? (
          <i key={i} aria-hidden="true">
            <b style={{ animationDelay: `${Math.min(i * 40, 320)}ms` }}>{ch}</b>
          </i>
        ) : (
          <span key={i} aria-hidden="true">{ch}</span>
        )
      )}
    </span>
  );
}

/* --------------------------------------------------------- the day strip ---
   The 68 days as an instrument, not a decoration: one SVG, one cell per
   day (a real hit target — 14×34px), the canon's marks encoded as glyphs
   above each cell, a readout that answers hover AND keyboard arrows,
   and a today ring on day 68. r2's defect — 6px hover targets with no
   keyboard path — is dead. */

export type HeatDay = { day: number; marks: string[]; label?: string; nightly: boolean };

const DAY_MARK_GLYPH: Record<string, { shape: string; fill: string }> = {
  /* filed reads hollow-warn, reopen filled-err — two shapes, two tones,
   distinguishable at 4px (r2 VLM: the two were near-identical) */
  filed: { shape: "hollow", fill: "var(--color-warn-n)" },
  dropped: { shape: "hollow", fill: "var(--color-cream-2)" },
  retest: { shape: "ring", fill: "var(--color-ok-n)" },
  reopen: { shape: "sq", fill: "var(--color-err-n)" },
  map: { shape: "tick", fill: "var(--color-cream-2)" },
};

export function HeatStrip({ days, onDay }: { days: HeatDay[]; onDay?: (d: HeatDay) => void }) {
  const [sel, setSel] = useState<HeatDay | null>(null);
  const stripRef = useRef<SVGSVGElement | null>(null);
  const [kb, setKb] = useState<number>(days.length - 1); /* keyboard cursor — today */

  const cell = (d: HeatDay, i: number) => {
    const PITCH = 15; /* cell pitch: 12px cell + 3px gap */
    const x = i * PITCH;
    /* NB: children carry absolute coords — the group never carries a
       transform attribute, because the draw-in animation animates CSS
       transform and a CSS transform would override the attribute (the
       chantier 150 trap: 68 cells stacked on day 01). */
    const cls =
      d.marks.includes("reopen") ? "reop" :
      d.marks.includes("filed") ? "fil" :
      d.marks.length >= 2 ? "m3" :
      d.marks.length === 1 ? "m2" :
      d.nightly ? "m1" : "";
    const fill = cls === "reop" ? "var(--color-err-n)" : cls === "fil" ? "var(--color-warn-n)" : `rgba(241,241,243,${cls === "m3" ? 0.85 : cls === "m2" ? 0.5 : cls === "m1" ? 0.28 : 0.1})`;
    const on = sel?.day === d.day;
    const today = i === days.length - 1;
    return (
      <g
        key={d.day}
        className="cs-ds-cell"
        style={{ ["--si" as string]: String(Math.min(i, 40)) }}
      >
        {/* the hit target — a stable 15×26px zone; the visuals never move
            it, so hover and keyboard automation stay deterministic */}
        <rect
          x={x} y="7" width={PITCH - 1} height="26"
          fill="transparent"
          className="cs-ds-hit"
          onMouseEnter={() => setSel(d)}
          onMouseLeave={() => setSel(null)}
        />
        {/* the day cell — the visual */}
        <rect
          x={x} y="20" width="12" height="12" rx="1"
          fill={on ? "var(--color-cream)" : fill}
          opacity={d.day > 21 && d.nightly && !d.marks.length && !on ? 0.55 : 1}
          className="cs-ds-fill"
        />
        {/* the marks — the canon's events, encoded as glyphs above the cell */}
        {d.marks.map((m, mi) => {
          const g = DAY_MARK_GLYPH[m];
          if (!g) return null;
          const mx = x + 1.5 + mi * 5.5;
          if (g.shape === "sq") return <rect key={m} x={mx} y="13" width="4" height="4" fill={g.fill} />;
          if (g.shape === "hollow") return <rect key={m} x={mx} y="13" width="4" height="4" fill="none" stroke={g.fill} strokeWidth="1" />;
          if (g.shape === "ring") return <circle key={m} cx={mx + 2} cy="15" r="2" fill="none" stroke={g.fill} strokeWidth="1" />;
          return <line key={m} x1={mx} y1="16.5" x2={mx + 4} y2="16.5" stroke={g.fill} strokeWidth="1.4" />;
        })}
        {/* today — the ring that says the watch is still on */}
        {today ? (
          <rect x={x - 1.5} y="18.5" width="15" height="15" rx="2" fill="none" stroke="var(--color-cream-2)" strokeWidth="1" className="cs-ds-today" />
        ) : null}
      </g>
    );
  };

  const W = days.length * 15 - 3;
  const active = sel ?? days[kb];

  /* keyboard walk — arrows move the cursor across the engagement's days */
  const onKey = useCallback(
    (e: React.KeyboardEvent) => {
      if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
        e.preventDefault();
        setKb((k) => Math.max(0, Math.min(days.length - 1, k + (e.key === "ArrowRight" ? 1 : -1))));
      } else if (e.key === "Enter" && onDay) {
        onDay(days[kb]);
      }
    },
    [days, kb, onDay]
  );

  return (
    <div className="cs-ds overflow-x-auto">
      <svg
        ref={stripRef}
        viewBox={`0 0 ${W} 34`}
        width="100%"
        height="34"
        preserveAspectRatio="xMinYMid meet"
        style={{ minWidth: `${W}px` }}
        role="img"
        aria-label={`68-day activity strip — events marked where the canon records them; arrow keys walk the days`}
        tabIndex={0}
        onKeyDown={onKey}
        className="cs-ds-svg focus:outline-none focus-visible:ring-1 focus-visible:ring-cream/60 rounded-[2px] block"
      >
        {/* the baseline — the days sit on it */}
        <line x1="0" y1="33" x2={W} y2="33" stroke="var(--color-nline)" strokeWidth="1" />
        {/* the keyboard cursor — a hairline that follows the arrows */}
        <g className="cs-ds-cursor" style={{ transform: `translateX(${kb * 15}px)` }}>
          <rect
            x="-1.5"
            y="17"
            width="15"
            height="19"
            rx="2"
            fill="none"
            stroke="var(--color-cream)"
            strokeWidth="0.75"
            opacity={sel ? 0 : 0.7}
          />
        </g>
        {days.map(cell)}
      </svg>
      <div className="flex items-center justify-between mt-2 font-mono text-[0.5625rem] tracking-[0.08em] text-cream-3">
        <span>day 01</span>
        <span className={`transition-colors text-center flex-1 px-2 truncate ${sel ? "text-cream" : ""}`} aria-live="polite">
          {active
            ? `day ${String(active.day).padStart(2, "0")}${active.label ? ` — ${active.label}` : active.nightly ? " — the nightly held" : ""}`
            : "hover a day — or focus the strip and walk it with the arrows"}
        </span>
        <span>day 68 — today</span>
      </div>
    </div>
  );
}

/* ------------------------------------------------------- the coverage map ---
   The 214 endpoints as a walked surface: an SVG grid where every cell is
   an instrument — the crosshair rides the pointer, the four carried
   findings are lit and clickable, and the keyboard walks the same grid
   with arrows + Enter. */

export function CoverageGrid({ endpoints, hot }: { endpoints: number; hot: readonly { at: number; id: string; note: string }[] }) {
  const [hover, setHover] = useState<number | null>(null);
  const [kb, setKb] = useState<number | null>(null);
  const router = useRouter();
  const hotAt = new Map(hot.map((h) => [h.at, h]));
  const COLS = 43;
  const active = hover !== null ? hotAt.get(hover) : kb !== null ? hotAt.get(kb) : null;

  const openFinding = (at: number) => {
    const h = hotAt.get(at);
    if (h) router.push(`/console/findings/${h.id.toLowerCase()}`);
  };

  const cell = (i: number) => {
    const n = i + 1;
    const h = hotAt.get(n);
    const x = (i % COLS) * 11;
    const y = Math.floor(i / COLS) * 11;
    const on = hover === n || kb === n;
    return (
      <rect
        key={i}
        x={x} y={y} width="8" height="8" rx="1"
        fill={h ? "var(--color-cream)" : "rgba(241,241,243,.16)"}
        opacity={h ? (on ? 1 : 0.9) : on ? 1 : 1}
        className={`cs-cg-cell${h ? " hot" : ""}`}
        onMouseEnter={() => setHover(n)}
        onMouseLeave={() => setHover(null)}
        onClick={() => openFinding(n)}
        style={{ cursor: h ? "pointer" : "default" }}
      >
        {h ? <title>{`${h.id} — ${h.note}`}</title> : <title>{`endpoint ${String(n).padStart(3, "0")} — walked, no finding`}</title>}
      </rect>
    );
  };

  const onKey = useCallback(
    (e: React.KeyboardEvent) => {
      if (kb === null) {
        if (e.key === "ArrowRight" || e.key === "ArrowLeft" || e.key === "ArrowDown" || e.key === "ArrowUp") setKb(1);
        return;
      }
      const move = (d: number) => setKb((k) => Math.max(1, Math.min(endpoints, (k ?? 1) + d)));
      if (e.key === "ArrowRight") { e.preventDefault(); move(1); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); move(-1); }
      else if (e.key === "ArrowDown") { e.preventDefault(); move(COLS); }
      else if (e.key === "ArrowUp") { e.preventDefault(); move(-COLS); }
      else if (e.key === "Enter") { e.preventDefault(); openFinding(kb); }
    },
    [kb, endpoints, hotAt] // eslint-disable-line react-hooks/exhaustive-deps
  );

  const W = COLS * 11 - 3;
  const H = Math.ceil(endpoints / COLS) * 11 - 3;
  const cursorAt = hover ?? kb;
  const cx = cursorAt !== null ? ((cursorAt - 1) % COLS) * 11 + 4 : 0;
  const cy = cursorAt !== null ? Math.floor((cursorAt - 1) / COLS) * 11 + 4 : 0;

  return (
    <div>
      <svg
        viewBox={`0 0 ${W} ${H}`}
        width="100%"
        height={H}
        role="img"
        aria-label={`${endpoints} endpoints walked — four carried findings, lit`}
        tabIndex={0}
        onKeyDown={onKey}
        className="cs-cg focus:outline-none focus-visible:ring-1 focus-visible:ring-cream/60 rounded-[2px]"
      >
        {/* the crosshair — the instrument's guides follow the pointer */}
        {cursorAt !== null ? (
          <>
            <line x1={cx} y1="0" x2={cx} y2={H} stroke="var(--color-cream)" strokeWidth="0.5" opacity="0.35" className="cs-cg-guide" />
            <line x1="0" y1={cy} x2={W} y2={cy} stroke="var(--color-cream)" strokeWidth="0.5" opacity="0.35" className="cs-cg-guide" />
          </>
        ) : null}
        {Array.from({ length: endpoints }, (_, i) => cell(i))}
      </svg>
      <div className="flex items-center justify-between mt-2.5 font-mono text-[0.5625rem] tracking-[0.08em] text-cream-3">
        <span>214 routes · walked and enumerated · <i className="inline-block w-[7px] h-[7px] bg-cream align-middle mx-0.5" aria-hidden="true" />04 carried a finding</span>
        <span className={`transition-colors ${active ? "text-cream" : ""}`}>
          {active ? (
            <button type="button" className="underline underline-offset-2 decoration-nline-2 hover:decoration-cream" onClick={() => openFinding(hover ?? kb ?? 0)}>
              {active.id} — {active.note} ↗
            </button>
          ) : (
            "04 carried findings — hover or arrow onto the lit cells"
          )}
        </span>
      </div>
    </div>
  );
}

/* -------------------------------------------------------- the rate chart ---
   The request rate against the ceiling, drawn as an instrument: axis ticks,
   the ceiling as a labeled zone (label clear of the line — r2's clipping
   defect), an area under the walked line, a crosshair readout on hover,
   and the peak — the F-004 burst — carrying its annotation. */

export function SparkCeiling({ points, ceiling, unit }: { points: number[]; ceiling: number; unit: string }) {
  const ref = useRef<HTMLDivElement | null>(null);
  const [hovers, setHovers] = useState<number | null>(null);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const io = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && el.classList.add("is-in")), { threshold: 0.4 });
    io.observe(el);
    return () => io.disconnect();
  }, []);

  const W = 320;
  const H = 84;
  const PAD_T = 14, PAD_B = 16;
  const max = Math.max(...points, ceiling) * 1.15;
  const x = (i: number) => (i / (points.length - 1)) * W;
  const y = (v: number) => PAD_T + (1 - v / max) * (H - PAD_T - PAD_B);
  const cy = y(ceiling);
  const peak = points.reduce((pi, v, i) => (v > points[pi] ? i : pi), 0);

  /* nearest point to a pointer x */
  const onMove = (e: React.PointerEvent<SVGSVGElement>) => {
    const r = (e.currentTarget as SVGSVGElement).getBoundingClientRect();
    const px = ((e.clientX - r.left) / r.width) * W;
    let ni = Math.round((px / W) * (points.length - 1));
    ni = Math.max(0, Math.min(points.length - 1, ni));
    setHovers(ni);
  };

  return (
    <div ref={ref}>
      <svg
        viewBox={`0 0 ${W} ${H}`}
        className="cs-spark w-full h-auto"
        role="img"
        aria-label={`Request rate against the ${unit} ceiling — held`}
        onPointerMove={onMove}
        onPointerLeave={() => setHovers(null)}
      >
        {/* the ceiling zone — hatched above the line: the never-space.
           The label lives at the LEFT (clear of the peak at the right —
           the r2 clipping defect, dead for good), with y-axis ticks so the
           scale reads without a legend. */}
        <defs>
          <pattern id="ceilpat" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
            <rect width="6" height="6" fill="none" />
            <line x1="0" y1="0" x2="0" y2="6" stroke="var(--color-warn-n)" strokeWidth="1" opacity="0.35" />
          </pattern>
          <linearGradient id="ratefill" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="rgba(241,241,243,0.14)" />
            <stop offset="1" stopColor="rgba(241,241,243,0)" />
          </linearGradient>
        </defs>
        <rect x="0" y="0" width={W} height={cy} fill="url(#ceilpat)" opacity="0.4" />
        <line x1="0" y1={cy} x2={W} y2={cy} className="ceiling" />
        <line x1="0" y1={cy} x2="4" y2={cy} stroke="var(--color-warn-n)" strokeWidth="1" />
        <text x="7" y={cy - 3} fontSize="7" fill="var(--color-warn-n)" fontFamily="IBM Plex Mono, monospace" letterSpacing="0.1em">
          CEILING {ceiling}/MIN — NEVER CROSSED
        </text>
        {/* the axis — scale ticks, left; the 60 rides below-left of the
            label so the two never collide (r2 VLM) */}
        <text x="4" y={H - PAD_B - 3} fontSize="6" fill="var(--color-cream-3)" fontFamily="IBM Plex Mono, monospace" letterSpacing="0.06em">0</text>
        <text x="4" y={cy + 8} fontSize="6" fill="var(--color-warn-n)" fontFamily="IBM Plex Mono, monospace" letterSpacing="0.06em">{ceiling}</text>

        {/* the walked rate — area + line, drawn in on view */}
        <polygon
          points={`${x(0)},${y(points[0])} ${points.map((p, i) => `${x(i)},${y(p)}`).join(" ")} ${x(points.length - 1)},${H - PAD_B}`}
          fill="url(#ratefill)"
          className="cs-rate-area"
        />
        <polyline
          points={points.map((p, i) => `${x(i)},${y(p)}`).join(" ")}
          fill="none"
          stroke="var(--color-cream)"
          strokeWidth="1.5"
          strokeLinecap="round"
          strokeLinejoin="round"
          className="draw-line"
          style={{ "--len": 420 } as React.CSSProperties}
        />
        {[...points].map((p, i) => (i % 3 === 0 ? <circle key={i} cx={x(i)} cy={y(p)} r="1.6" fill="var(--color-cream-2)" /> : null))}

        {/* the peak — the burst the harness stopped */}
        <circle cx={x(peak)} cy={y(points[peak])} r="3.4" fill="none" stroke="var(--color-warn-n)" strokeWidth="1" />
        <circle cx={x(peak)} cy={y(points[peak])} r="1.6" fill="var(--color-warn-n)" />

        {/* the axis — a baseline with 0/ceiling ticks */}
        <line x1="0" y1={H - PAD_B} x2={W} y2={H - PAD_B} stroke="var(--color-nline)" strokeWidth="1" />
        <line x1="0" y1={H - PAD_B} x2="0" y2={PAD_T} stroke="var(--color-nline)" strokeWidth="1" />

        {/* the crosshair — the readout of the exact minute */}
        {hovers !== null ? (
          <g className="cs-rate-xh">
            <line x1={x(hovers)} y1={PAD_T} x2={x(hovers)} y2={H - PAD_B} stroke="var(--color-cream)" strokeWidth="0.5" opacity="0.5" />
            <circle cx={x(hovers)} cy={y(points[hovers])} r="2.6" fill="var(--color-cream)" />
            <text
              x={Math.min(Math.max(x(hovers), 34), W - 34)}
              y={Math.max(10, y(points[hovers]) - 8)}
              textAnchor="middle"
              fontSize="7"
              fill="var(--color-cream)"
              fontFamily="IBM Plex Mono, monospace"
              letterSpacing="0.08em"
            >
              {points[hovers]}/MIN
            </text>
          </g>
        ) : null}
      </svg>
      <p className="mt-1.5 font-mono text-[0.5625rem] tracking-[0.08em] text-cream-3">
        {hovers !== null ? (
          <>
            minute {String(hovers + 1).padStart(2, "0")} — {points[hovers]} requests · {Math.round((points[hovers] / ceiling) * 100)}% of ceiling · <span className="text-ok-n">held</span>
          </>
        ) : (
          <>
            hover the chart — every minute on the record · the peak ({points[peak]}/min) is the F-004 burst, stopped by the harness
          </>
        )}
      </p>
    </div>
  );
}

/* -------------------------------------------------------- the chain blocks ---
   The evidence chain as an actual chain: twelve blocks linked by hash
   edges, the verify walk lighting block after block — each link drawing
   its stroke as the walk crosses it. */

export function ChainBlocks({
  blocks,
  verifiedUpTo,
}: {
  blocks: { id: string; label: string; sub: string }[];
  verifiedUpTo: number; /* -1 = none yet */
}) {
  const BW = 46, GAP = 8, BH = 44;
  const W = blocks.length * (BW + GAP) - GAP;
  const linkX = (i: number) => i * (BW + GAP) + BW; /* link start of block i */
  return (
    <div className="cs-chain2" role="img" aria-label="The evidence chain — hash-linked, append-only">
      <svg viewBox={`0 0 ${W} ${BH + 6}`} width="100%" height={BH + 6} className="overflow-visible">
        {/* the links — hash edges between the blocks; each lights as the
            verify walk crosses it */}
        {blocks.slice(0, -1).map((_, i) => {
          const lit = i < verifiedUpTo;
          return (
            <g key={i} className={`cs-chain-link${lit ? " lit" : ""}`}>
              <line x1={linkX(i)} y1={BH / 2} x2={linkX(i) + GAP} y2={BH / 2} stroke={lit ? "var(--color-ok-n)" : "var(--color-nline-2)"} strokeWidth="1.2" strokeDasharray={lit ? "none" : "2 2"} className="cs-chain-link-line" />
              <rect x={linkX(i) + GAP / 2 - 1.75} y={BH / 2 - 1.75} width="3.5" height="3.5" transform={`rotate(45 ${linkX(i) + GAP / 2} ${BH / 2})`} fill={lit ? "var(--color-ok-n)" : "var(--color-cream-3)"} />
            </g>
          );
        })}
        {/* the blocks */}
        {blocks.map((b, i) => {
          const on = i <= verifiedUpTo;
          return (
            <g key={b.id} transform={`translate(${i * (BW + GAP)},0)`} className={`cs-chain-blk${on ? " on" : ""}`}>
              <title>{`${b.id} — ${b.label} · ${b.sub}`}</title>
              <rect x="0" y="0" width={BW} height={BH} rx="2" fill={on ? "rgba(241,241,243,.05)" : "transparent"} stroke={on ? "var(--color-cream)" : "var(--color-nline)"} strokeWidth="1" />
              <text x={BW / 2} y={BH / 2 + 3} textAnchor="middle" fontSize="8" fill={on ? "var(--color-cream)" : "var(--color-cream-2)"} fontFamily="IBM Plex Mono, monospace" letterSpacing="0.1em">
                {b.id.toUpperCase()}
              </text>
              {/* the status rule — a two-pixel bar at the block's foot:
                  ok tone when the walk has verified it, a dim hairline before */}
              <rect x="6" y={BH - 4} width={BW - 12} height="2" fill={on ? "var(--color-ok-n)" : "var(--color-nline-2)"} opacity={on ? 0.9 : 1} />
              {/* the seal — the check that lands when the walk verifies */}
              <path
                d={`M${BW / 2 - 3.5} ${BH / 2 + 7} l2.4 2.4 l4.6 -5`}
                fill="none"
                stroke={on ? "var(--color-ok-n)" : "transparent"}
                strokeWidth="1.2"
                className="cs-chain-seal"
              />
            </g>
          );
        })}
      </svg>
      {/* the HTML mirror — accessible labels for every block (SVG text at
          5px is texture, not reading; the titles carry the content) */}
      <div className="sr-only">
        {blocks.map((b) => (
          <p key={b.id}>{`${b.id} — ${b.label} · ${b.sub}`}</p>
        ))}
      </div>
    </div>
  );
}

/* ------------------------------------------------------------ phase bars ---- */

export function PhaseBar({ phases }: { phases: string[] }) {
  const tones: Record<string, string> = {
    MAP: "rgba(241,241,243,.55)",
    PROBE: "rgba(241,241,243,.4)",
    PROVE: "rgba(241,241,243,.75)",
    CHAIN: "rgba(241,241,243,.3)",
    FILE: "var(--color-warn-n)",
    RETEST: "rgba(241,241,243,.9)",
  };
  return (
    <span className="inline-flex items-center gap-1" aria-hidden="true">
      {phases.map((p) => (
        <i key={p} title={p} className="w-2 h-2 rounded-[1px]" style={{ background: tones[p] ?? "rgba(241,241,243,.4)" }} />
      ))}
    </span>
  );
}

/* ------------------------------------------------------------ the day scrub -- */

export function DayScrub({ days }: { days: { label: string; note: string }[] }) {
  const [on, setOn] = useState(0);
  return (
    <div>
      <div className="flex gap-1">
        {days.map((d, i) => (
          <button
            key={d.label}
            type="button"
            aria-pressed={i === on}
            onClick={() => setOn(i)}
            className={`flex-1 py-2.5 border rounded-[2px] font-mono text-[0.5625rem] tracking-[0.1em] uppercase transition-colors ${
              i === on ? "border-cream text-cream bg-white/[0.05]" : "border-nline text-cream-3 hover:text-cream-2 hover:border-nline-2"
            }`}
          >
            {d.label}
          </button>
        ))}
      </div>
      <p className="mt-2.5 font-mono text-[0.6875rem] leading-[1.5] text-cream-3 min-h-[2.5em]" aria-live="polite">
        {days[on].note}
      </p>
    </div>
  );
}

/* --------------------------------------------------------------- KV list ----- */

export function KV({ rows }: { rows: { k: string; v: React.ReactNode }[] }) {
  return (
    <dl className="grid gap-0">
      {rows.map((r) => (
        <div key={r.k} className="grid grid-cols-[8.5rem_1fr] gap-x-4 py-2 border-b border-nline last:border-b-0">
          <dt className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3 pt-0.5">{r.k}</dt>
          <dd className="font-mono text-[0.75rem] leading-[1.55] text-cream-2">{r.v}</dd>
        </div>
      ))}
    </dl>
  );
}

/* ------------------------------------------------------ live count tile ------ */

export function LiveTile({ label, value, note, tone = "cream", pad }: { label: string; value: string; note?: string; tone?: "cream" | "ok" | "warn" | "err"; pad?: number }) {
  const num = parseInt(value.replace(/,/g, ""), 10);
  return (
    <div className="cs-tile">
      <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">{label}</p>
      <CountUp
        to={num}
        pad={pad}
        className={`font-display font-medium text-[1.375rem] tabular-nums leading-none ${tone === "ok" ? "text-ok-n" : tone === "err" ? "text-err-n" : "text-cream"}`}
      />
      {note ? <p className="mt-2 font-mono text-[0.625rem] text-cream-3">{note}</p> : null}
    </div>
  );
}
