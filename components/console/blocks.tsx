"use client";

/* ============================================================================
   blocks.tsx (chantier 149) — the console's shared primitives and its data
   visualizations. One register: night panes, mono micro-labels, state dots,
   tabular numbers. Every viz draws its data from canon-derived props — no
   invented series. Reduced-motion: everything renders its final state.
   ========================================================================== */

import { useEffect, useRef, useState } from "react";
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

/* --------------------------------------------------------- the heat strip -- */

export type HeatDay = { day: number; marks: string[]; label?: string; nightly: boolean };

export function HeatStrip({ days, onDay }: { days: HeatDay[]; onDay?: (d: HeatDay) => void }) {
  const [hover, setHover] = useState<HeatDay | null>(null);
  const active = hover;
  return (
    <div>
      <div className="cs-heat" role="img" aria-label="68-day activity strip — events marked where the canon records them">
        {days.map((d) => {
          const cls = d.marks.includes("reopen") ? "reop" : d.marks.includes("filed") ? "fil" : d.marks.length >= 2 ? "m3" : d.marks.length === 1 ? "m2" : d.nightly ? "m1" : "";
          return (
            <i
              key={d.day}
              className={cls}
              style={{ opacity: d.day > 21 && d.nightly && !d.marks.length ? 0.55 : 1 }}
              title={d.label ? `day ${String(d.day).padStart(2, "0")} — ${d.label}` : `day ${String(d.day).padStart(2, "0")}${d.nightly ? " — the nightly held" : ""}`}
              onMouseEnter={() => setHover(d)}
              onMouseLeave={() => setHover(null)}
              onFocus={undefined}
              tabIndex={-1}
            />
          );
        })}
      </div>
      <div className="flex items-center justify-between mt-2 font-mono text-[0.5625rem] tracking-[0.08em] text-cream-3">
        <span>day 01</span>
        <span className={`transition-colors ${active ? "text-cream" : ""}`}>
          {active
            ? active.label
              ? `day ${String(active.day).padStart(2, "0")} — ${active.label}`
              : `day ${String(active.day).padStart(2, "0")}`
            : "hover a day — the record lives there"}
        </span>
        <span>day 68 — today</span>
      </div>
    </div>
  );
}

/* ------------------------------------------------------- the coverage grid -- */

export function CoverageGrid({ endpoints, hot }: { endpoints: number; hot: readonly { at: number; id: string; note: string }[] }) {
  const [hover, setHover] = useState<number | null>(null);
  const hotAt = new Map(hot.map((h) => [h.at, h]));
  const active = hover !== null ? hotAt.get(hover) : null;
  return (
    <div>
      <div className="cs-grid-dots" style={{ gridTemplateColumns: `repeat(43, 1fr)` }} role="img" aria-label={`${endpoints} endpoints walked — four carried findings`}>
        {Array.from({ length: endpoints }, (_, i) => {
          const h = hotAt.get(i + 1);
          return (
            <i
              key={i}
              className={h ? "hot" : ""}
              title={h ? `${h.id} — ${h.note}` : undefined}
              onMouseEnter={() => setHover(i + 1)}
              onMouseLeave={() => setHover(null)}
            />
          );
        })}
      </div>
      <div className="flex items-center justify-between mt-2.5 font-mono text-[0.5625rem] tracking-[0.08em] text-cream-3">
        <span>214 routes · walked and enumerated</span>
        <span className={active ? "text-cream" : ""}>{active ? `${active.id} — ${active.note}` : "04 carried findings — hover the lit cells"}</span>
      </div>
    </div>
  );
}

/* -------------------------------------------------------- the sparkline ----- */
/* The request rate against the ceiling — drawn from the canon's own numbers
   (60/min ceiling, the F-004 burst stopped at 500 attempts). */

export function SparkCeiling({ points, ceiling, unit }: { points: number[]; ceiling: number; unit: string }) {
  const ref = useRef<HTMLDivElement | null>(null);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const io = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && el.classList.add("is-in")), { threshold: 0.4 });
    io.observe(el);
    return () => io.disconnect();
  }, []);
  const W = 300;
  const H = 64;
  const max = Math.max(...points, ceiling) * 1.15;
  const x = (i: number) => (i / (points.length - 1)) * W;
  const y = (v: number) => H - (v / max) * H;
  const cy = y(ceiling);
  return (
    <div ref={ref}>
      <svg viewBox={`0 0 ${W} ${H}`} className="cs-spark w-full h-auto" role="img" aria-label={`Request rate against the ${unit} ceiling — held`}>
        <line x1="0" y1={cy} x2={W} y2={cy} className="ceiling" />
        {/* the label rides whichever side of the line has room (r2 — the panel
            caught it clipped against the chart's top edge) */}
        <text
          x="3"
          y={cy < 16 ? cy + 10 : cy - 3}
          fontSize="7"
          fill="var(--color-warn-n)"
          fontFamily="IBM Plex Mono, monospace"
          letterSpacing="0.1em"
        >
          CEILING {ceiling}/min
        </text>
        <polyline
          points={points.map((p, i) => `${x(i)},${y(p)}`).join(" ")}
          fill="none"
          stroke="var(--color-cream)"
          strokeWidth="1.5"
          strokeLinecap="round"
          className="draw-line"
          style={{ "--len": 420 } as React.CSSProperties}
        />
        {[...points].map((p, i) => (i % 3 === 0 ? <circle key={i} cx={x(i)} cy={y(p)} r="1.6" fill="var(--color-cream-2)" /> : null))}
      </svg>
    </div>
  );
}

/* -------------------------------------------------------- the chain blocks -- */

export function ChainBlocks({
  blocks,
  verifiedUpTo,
}: {
  blocks: { id: string; label: string; sub: string }[];
  verifiedUpTo: number; /* -1 = none yet */
}) {
  return (
    <div className="cs-chain" role="img" aria-label="The evidence chain — hash-linked, append-only">
      {blocks.map((b, i) => (
        <div key={b.id} className={`blk ${i <= verifiedUpTo ? "verified on" : ""}`} title={`${b.label} · ${b.sub}`}>
          <p className={`lb font-mono text-[0.5625rem] tracking-[0.1em] ${i <= verifiedUpTo ? "text-cream" : "text-cream-2"}`}>{b.id}</p>
          <p className="font-mono text-[0.625rem] leading-[1.3] text-cream-2 mt-1 truncate">{b.label}</p>
          <p className="font-mono text-[0.5625rem] leading-[1.3] text-cream-3 mt-0.5 truncate">{b.sub}</p>
        </div>
      ))}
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
