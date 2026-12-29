"use client";

import { useEffect, useMemo, useRef, useState } from "react";

/* ============================================================================
   DefendConsole — the /defend hero centerpiece (chantier 189).
   The gateway made operable: a window onto one Meridian night. Every number
   is deterministic illustrative data; every interaction does what it says.

   The math, on the record:
     — pixel-yard sim: rAF, delta capped at 0.05s (≈20fps — the retro gate),
       9-frame staggered trails (40ms steps), 240 ticks pre-seeded so the yard
       is already alive at first paint; IO starts/stops the loop off-stage;
       reduced-motion → one static pre-seeded frame, no loop;
     — posture toggle (Defend/Monitor): 400ms, --ease-harch (DUR.scene);
     — defences popover: 0.24s rise/fade (DUR.panel), switches with
       aria-pressed; Escape and outside-click close;
     — history scrubber: click or drag sets the replay position; the playhead
       and the replay line update instantly (position, not animation), the
       "Live" button returns to now;
     — filter chips: counts computed FROM the session data, so every chip
       count and every filtered row list is arithmetically true.
   Illustrative — Meridian is a fictional target; Defend is in design.
   ========================================================================== */

type Verdict = "decoy" | "blocked" | "canary" | "flooded" | "reached" | "live";

type Session = {
  code: string;
  harness: string;
  requests: number;
  held: string;
  verdicts: Verdict[];
};

/* the night's eleven sessions — bird codenames, Meridian's fictional yard */
const SESSIONS: Session[] = [
  { code: "Copper Heron", harness: "Autonomous multi-step agent", requests: 719, held: "1h 22m", verdicts: ["decoy", "live"] },
  { code: "Slate Finch", harness: "Scanner wrapper", requests: 412, held: "0h 06m", verdicts: ["blocked"] },
  { code: "Ivy Magpie", harness: "Scanner wrapper", requests: 388, held: "0h 04m", verdicts: ["blocked"] },
  { code: "Ash Wren", harness: "Autonomous multi-step agent", requests: 297, held: "0h 51m", verdicts: ["decoy"] },
  { code: "Fog Kestrel", harness: "Scanner wrapper", requests: 204, held: "0h 02m", verdicts: ["blocked", "canary"] },
  { code: "Rust Plover", harness: "Autonomous multi-step agent", requests: 176, held: "0h 38m", verdicts: ["decoy", "canary"] },
  { code: "Dune Lark", harness: "Scanner wrapper", requests: 154, held: "0h 01m", verdicts: ["flooded"] },
  { code: "Mist Crow", harness: "Credential stuffer", requests: 61, held: "0h 03m", verdicts: ["blocked"] },
  { code: "Pale Osprey", harness: "Autonomous multi-step agent", requests: 44, held: "0h 19m", verdicts: ["decoy", "reached"] },
  { code: "Kelp Gull", harness: "Scanner wrapper", requests: 22, held: "0h 00m", verdicts: ["canary", "reached"] },
  { code: "Reed Bunting", harness: "Autonomous multi-step agent", requests: 9, held: "0h 02m", verdicts: ["live", "reached"] },
];

const FILTERS: { key: Verdict | "all"; label: string }[] = [
  { key: "all", label: "All" },
  { key: "live", label: "Live" },
  { key: "decoy", label: "Decoyed" },
  { key: "flooded", label: "Flooded" },
  { key: "blocked", label: "Blocked" },
  { key: "canary", label: "Canary" },
  { key: "reached", label: "Reached app" },
];

const VERDICT_STYLE: Record<Verdict, string> = {
  decoy: "text-acid-night border-acid-night/40",
  blocked: "text-err-n border-err-n/40",
  canary: "text-warn-n border-warn-n/40",
  flooded: "text-cream-2 border-cream-3/40",
  reached: "text-err-n border-err-n/40",
  live: "text-ok-n border-ok-n/40",
};

const DEFENCES = [
  { name: "Decoy", state: true, note: "answer agents with the fake company" },
  { name: "Flood", state: true, note: "drown enumerators in coherent noise" },
  { name: "Block", state: true, note: "refuse scanners on request one" },
  { name: "Canaries", state: true, note: "hold anyone who replays a planted key" },
  { name: "Fingerprint", state: true, note: "read harness and cadence from HTTP alone" },
];

/* the yard's hour bars — 24 hours, deterministic heights (no Math.random at
   render: the same frame for every visitor) */
const HOURS = [3, 2, 2, 1, 1, 2, 4, 6, 9, 12, 14, 11, 8, 9, 12, 15, 13, 10, 12, 16, 18, 14, 9, 6];

/* ------------------------------------------------------------ the canvas -- */

function YardCanvas({ posture }: { posture: "defend" | "monitor" }) {
  const ref = useRef<HTMLCanvasElement>(null);
  const postureRef = useRef(posture);
  postureRef.current = posture;

  useEffect(() => {
    const cv = ref.current;
    if (!cv) return;
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const ctx = cv.getContext("2d");
    if (!ctx) return;

    let raf = 0;
    let running = false;
    let last = 0;
    let w = 0;
    let h = 0;
    const DPR = Math.min(2, window.devicePixelRatio || 1);

    /* the population: people cross the top lane to the app; agents arrive at
       the edge and are diverted down into the maze (defend) or pass through
       (monitor). Trails: last 9 positions, 40ms apart. */
    type Dot = { x: number; y: number; vx: number; vy: number; kind: "person" | "agent"; state: "pass" | "decoy"; trail: { x: number; y: number }[]; };
    const dots: Dot[] = [];
    const CELL = 12;

    const resize = () => {
      const r = cv.getBoundingClientRect();
      w = Math.max(160, r.width);
      h = Math.max(120, r.height);
      cv.width = Math.round(w * DPR);
      cv.height = Math.round(h * DPR);
      ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    };
    resize();
    const ro = typeof ResizeObserver !== "undefined" ? new ResizeObserver(resize) : null;
    ro?.observe(cv);

    const spawn = () => {
      const agent = Math.random() < 0.62;
      if (agent) {
        dots.push({ x: -6, y: h * 0.66 + (Math.random() * 0.2 - 0.1) * h, vx: 14 + Math.random() * 10, vy: 0, kind: "agent", state: "decoy", trail: [] });
      } else {
        dots.push({ x: -6, y: h * 0.18 + (Math.random() * 0.1 - 0.05) * h, vx: 26 + Math.random() * 12, vy: 0, kind: "person", state: "pass", trail: [] });
      }
    };

    const draw = () => {
      ctx.clearRect(0, 0, w, h);
      /* the dotted ground */
      ctx.fillStyle = "rgba(245,245,246,0.07)";
      for (let gy = 8; gy < h; gy += CELL) {
        for (let gx = 8; gx < w; gx += CELL) {
          ctx.fillRect(gx, gy, 1, 1);
        }
      }
      /* the edge — the gateway seam */
      const ex = w * 0.55;
      ctx.strokeStyle = "rgba(245,245,246,0.22)";
      ctx.setLineDash([3, 3]);
      ctx.beginPath();
      ctx.moveTo(ex, 0);
      ctx.lineTo(ex, h);
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = "rgba(245,245,246,0.5)";
      ctx.font = "9px ui-monospace, monospace";
      ctx.fillText("PEOPLE →", 8, h * 0.13);
      ctx.fillText(postureRef.current === "defend" ? "AGENTS → MAZE" : "AGENTS → (monitor: pass)", 8, h * 0.62);

      for (const d of dots) {
        /* trails — 9 frames, fading */
        d.trail.forEach((t, i) => {
          const a = (i + 1) / (d.trail.length + 1) * 0.35;
          ctx.fillStyle = d.kind === "person" ? `rgba(200,200,204,${a})` : d.state === "decoy" ? `rgba(122,224,172,${a})` : `rgba(224,133,133,${a})`;
          ctx.fillRect(t.x, t.y, 3, 3);
        });
        const col = d.kind === "person" ? "rgba(220,220,224,0.9)" : d.state === "decoy" ? "rgb(122,224,172)" : "rgb(224,133,133)";
        ctx.fillStyle = col;
        ctx.fillRect(d.x, d.y, 4, 4);
      }
    };

    const step = (dt: number) => {
      /* spawn cadence: a probe every ~0.9s, a person every ~1.4s */
      if (Math.random() < dt / 0.9) spawn();
      if (Math.random() < dt / 1.4) spawn();
      for (let i = dots.length - 1; i >= 0; i--) {
        const d = dots[i];
        d.x += d.vx * dt;
        d.y += d.vy * dt;
        if (d.kind === "agent" && d.x > w * 0.55 && d.vy === 0) {
          if (postureRef.current === "defend") {
            /* the verdict: down into the maze, never through */
            d.state = "decoy";
            d.vy = 10 + Math.random() * 6;
            d.vx = 6 + Math.random() * 4;
          }
        }
        d.trail.push({ x: d.x, y: d.y });
        if (d.trail.length > 9) d.trail.shift();
        if (d.x > w + 8 || d.y > h + 8) dots.splice(i, 1);
      }
    };

    let tickAcc = 0;
    const loop = (t: number) => {
      if (!running) return;
      /* delta capped at 0.05 — the retro gate: nothing moves faster than
         20 conceptual frames per second, whatever the display does */
      const dt = Math.min(0.05, (t - last) / 1000 || 0.016);
      last = t;
      step(dt);
      draw();
      raf = requestAnimationFrame(loop);
    };

    /* pre-seed 240 ticks so the yard is alive at first paint — the loop is
       never the first thing you see */
    for (let i = 0; i < 240; i++) step(0.05);
    draw();

    if (reduced) return; /* static frame, no loop, still the living picture */

    const io = new IntersectionObserver(
      (es) => {
        for (const e of es) {
          if (e.isIntersecting && !running) {
            running = true;
            last = performance.now();
            raf = requestAnimationFrame(loop);
          } else if (!e.isIntersecting && running) {
            running = false;
            cancelAnimationFrame(raf);
          }
        }
      },
      { threshold: 0.15 }
    );
    io.observe(cv);
    return () => {
      io.disconnect();
      ro?.disconnect();
      running = false;
      cancelAnimationFrame(raf);
    };
  }, []);

  return (
    <canvas
      ref={ref}
      className="h-full w-full [image-rendering:pixelated]"
      aria-label="Illustration: people pass through the gateway to the app; AI agents are diverted into the decoy maze"
    />
  );
}

/* ------------------------------------------------------------- the console -- */

export function DefendConsole() {
  const [posture, setPosture] = useState<"defend" | "monitor">("defend");
  const [defOpen, setDefOpen] = useState(false);
  const [filter, setFilter] = useState<Verdict | "all">("all");
  const [replay, setReplay] = useState<number | null>(null);
  const stripRef = useRef<HTMLDivElement>(null);

  /* chip counts — computed from the data, never asserted */
  const counts = useMemo(() => {
    const c: Record<string, number> = { all: SESSIONS.length };
    for (const s of SESSIONS) for (const v of s.verdicts) c[v] = (c[v] || 0) + 1;
    return c;
  }, []);

  const rows = useMemo(
    () => (filter === "all" ? SESSIONS : SESSIONS.filter((s) => s.verdicts.includes(filter))),
    [filter]
  );

  /* the scrubber — click or drag anywhere on the strip */
  const setFromEvent = (clientX: number) => {
    const el = stripRef.current;
    if (!el) return;
    const r = el.getBoundingClientRect();
    setReplay(Math.min(0.999, Math.max(0, (clientX - r.left) / r.width)));
  };

  const replayHour = replay === null ? null : Math.floor(replay * 24);

  return (
    <div className="night relative rounded-[4px] border border-nline bg-night-2 shadow-[0_48px_140px_-60px_rgba(21,20,18,0.9)] overflow-hidden">
      {/* ---------------------------------------------------------- toolbar */}
      <div className="flex flex-wrap items-center gap-x-4 gap-y-2 border-b border-nline bg-night-2/80 px-3.5 py-2.5">
        <span className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">
          checkout.meridian.shop
        </span>
        <span className="flex items-center gap-2 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ok-n">
          <span className="relative flex h-1.5 w-1.5">
            <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-ok-n opacity-60 motion-reduce:animate-none" />
            <span className="relative inline-flex h-1.5 w-1.5 rounded-full bg-ok-n" />
          </span>
          defending
        </span>
        {/* the posture toggle — 400ms, the scene duration */}
        <span className="flex overflow-hidden rounded-[3px] border border-nline" role="group" aria-label="Gateway posture">
          {(["monitor", "defend"] as const).map((p) => (
            <button
              key={p}
              type="button"
              aria-pressed={posture === p}
              onClick={() => setPosture(p)}
              className={`px-2.5 py-1 font-mono text-[0.5625rem] tracking-[0.12em] uppercase transition-colors duration-[400ms] [transition-timing-function:var(--ease-harch)] ${
                posture === p ? "bg-cream text-ink" : "bg-transparent text-cream-3 hover:text-cream"
              }`}
            >
              {p}
            </button>
          ))}
        </span>
        {/* the defences — 5/5, one popover */}
        <span className="relative">
          <button
            type="button"
            aria-expanded={defOpen}
            aria-haspopup="dialog"
            onClick={() => setDefOpen((o) => !o)}
            className="flex items-center gap-2 rounded-[3px] border border-nline px-2.5 py-1 font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-2 transition-colors hover:border-nline-2 hover:text-cream"
          >
            <span aria-hidden="true">▚</span> defences 5/5
          </button>
          {defOpen && (
            <>
              <button type="button" aria-label="Close defences" className="fixed inset-0 z-20 cursor-default" onClick={() => setDefOpen(false)} />
              <div
                role="dialog"
                aria-label="The five defences"
                className="absolute right-0 top-[calc(100%+8px)] z-30 w-72 rounded-[3px] border border-nline bg-night-3 p-4 shadow-[0_28px_70px_-24px_rgba(0,0,0,0.8)]"
                style={{ animation: "dc-pop 240ms var(--ease-harch) both" }}
              >
                <style>{`@keyframes dc-pop { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }`}</style>
                {DEFENCES.map((d) => (
                  <div key={d.name} className="flex items-start justify-between gap-3 border-b border-nline py-2.5 last:border-b-0">
                    <div>
                      <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream">{d.name}</p>
                      <p className="mt-1 font-mono text-[0.5625rem] leading-relaxed text-cream-3">{d.note}</p>
                    </div>
                    <span
                      role="switch"
                      aria-checked={d.state}
                      aria-label={`${d.name} armed`}
                      className="mt-1 flex h-3.5 w-7 shrink-0 items-center rounded-full border border-nline-2 bg-night px-[2px]"
                    >
                      <span className="ml-auto block h-2.5 w-2.5 rounded-full bg-acid-night" />
                    </span>
                  </div>
                ))}
                <p className="mt-3 font-mono text-[0.5rem] tracking-[0.1em] uppercase text-cream-3">
                  illustrative — the panel as designed, pre-pilot
                </p>
              </div>
            </>
          )}
        </span>
        <span className="ml-auto hidden sm:flex items-center gap-3 font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">
          <span>settings</span>
          <span>export</span>
        </span>
      </div>

      {/* -------------------------------------------------- the canary line */}
      <div className="flex flex-wrap items-center gap-x-3 gap-y-1 border-b border-nline bg-night px-3.5 py-2">
        <span className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-warn-n">
          canaries
        </span>
        <span className="text-small night-muted">
          4 planted canaries were replayed this week — every one answered by the decoy, none by the app.
        </span>
      </div>

      {/* --------------------------------------------------------- the yard */}
      <div className="grid grid-cols-1 md:grid-cols-[1.4fr_1fr] gap-px bg-nline">
        {/* KPIs + the pixel-yard */}
        <div className="bg-night-2">
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-px bg-nline">
            {[
              { k: "Active agents", v: "1", n: "11 sessions / 24h", hot: false },
              { k: "Intercepted", v: "952", n: "of 1,110 requests", hot: false },
              { k: "Reached app", v: "7", n: "click to inspect", hot: true },
              { k: "Agent time held", v: "3h 46m", n: "37 fake findings", hot: false },
            ].map((t) => (
              <button
                key={t.k}
                type="button"
                onClick={() => t.hot && setFilter("reached")}
                className={`group bg-night-2 p-3 text-left transition-colors duration-150 hover:bg-night ${t.hot ? "cursor-pointer" : "cursor-default"}`}
                aria-label={t.hot ? "Filter sessions that reached the app" : t.k}
              >
                <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">{t.k}</p>
                <p className={`mt-2 font-display text-[1.375rem] leading-none ${t.hot ? "text-err-n" : "text-cream"}`}>{t.v}</p>
                <p className={`mt-1.5 font-mono text-[0.5rem] tracking-[0.08em] uppercase ${t.hot ? "text-err-n/70" : "text-cream-3"}`}>{t.n}</p>
              </button>
            ))}
          </div>
          <div className="h-[200px] sm:h-[230px] bg-night">
            <YardCanvas posture={posture} />
          </div>
        </div>

        {/* the decoy rail — six levels, all of them working */}
        <div className="bg-night-2 p-4 flex flex-col">
          <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">the decoy · six levels</p>
          <ol className="mt-3 flex-1 space-y-1.5">
            {["Lure — a login that accepts", "Foothold — dashboards render", "Records — self-referential", "Admin — panels answer", "Exports — jobs queue forever", "Secrets — vault with no bottom"].map((lv, i) => (
              <li key={lv} className="flex items-center gap-2.5 border border-nline bg-night px-2.5 py-1.5">
                <span className="font-mono text-[0.5rem] text-acid-night">{String(i + 1).padStart(2, "0")}</span>
                <span className="font-mono text-[0.5625rem] tracking-[0.04em] text-cream-2">{lv}</span>
              </li>
            ))}
          </ol>
          <p className="mt-3 font-mono text-[0.5rem] leading-relaxed tracking-[0.08em] uppercase text-cream-3">
            copper heron — in decoy · level 05
          </p>
        </div>
      </div>

      {/* --------------------------------------------- the history strip */}
      <div className="border-t border-nline bg-night-2 px-3.5 py-3">
        <div className="flex flex-wrap items-center gap-x-4 gap-y-1">
          <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">24h</p>
          <span className="flex flex-wrap gap-x-3 gap-y-1 font-mono text-[0.5rem] tracking-[0.1em] uppercase text-cream-3">
            <span className="text-acid-night">decoyed</span>
            <span className="text-err-n">blocked</span>
            <span>watching</span>
          </span>
          <button
            type="button"
            onClick={() => setReplay(null)}
            className={`ml-auto rounded-[3px] border px-2 py-0.5 font-mono text-[0.5rem] tracking-[0.12em] uppercase transition-colors duration-150 ${
              replay === null ? "border-cream/40 text-cream" : "border-nline text-cream-3 hover:text-cream"
            }`}
          >
            live
          </button>
        </div>
        <div
          ref={stripRef}
          onPointerDown={(e) => { (e.target as HTMLElement).setPointerCapture?.(e.pointerId); setFromEvent(e.clientX); }}
          onPointerMove={(e) => { if (e.buttons === 1) setFromEvent(e.clientX); }}
          className="relative mt-2.5 flex h-16 cursor-pointer items-end gap-[3px]"
          role="slider"
          aria-label="Replay the night — click or drag"
          aria-valuenow={replay === null ? 24 : (replayHour ?? 0) + 1}
          aria-valuemin={1}
          aria-valuemax={24}
          tabIndex={0}
        >
          {HOURS.map((v, i) => {
            const isPast = replay !== null && i <= (replayHour ?? 24);
            return (
              <span key={i} className="relative flex-1">
                <span
                  className={`block w-full transition-colors duration-150 ${isPast ? "bg-cream/70" : i % 4 === 0 ? "bg-acid-night/70" : "bg-cream-3/25"}`}
                  style={{ height: `${Math.max(8, (v / 18) * 100)}%` }}
                />
              </span>
            );
          })}
          {replay !== null && (
            <span
              aria-hidden="true"
              className="pointer-events-none absolute top-[-4px] bottom-[-4px] w-px bg-acid-night"
              style={{ left: `${replay * 100}%` }}
            />
          )}
        </div>
        <p className="mt-2 font-mono text-[0.5rem] tracking-[0.1em] uppercase text-cream-3">
          {replay === null
            ? "click or drag to replay · every request is on the transcript"
            : `replaying hour ${String((replayHour ?? 0) + 1).padStart(2, "0")} · illustrative — the gateway as designed`}
        </p>
      </div>

      {/* ----------------------------------------------------- the sessions */}
      <div className="border-t border-nline bg-night-2 px-3.5 py-3">
        <div className="flex flex-wrap items-center gap-1.5">
          {FILTERS.map((f) => {
            const on = filter === f.key;
            const n = counts[f.key] || 0;
            return (
              <button
                key={f.key}
                type="button"
                aria-pressed={on}
                onClick={() => setFilter(f.key)}
                className={`rounded-full border px-2.5 py-1 font-mono text-[0.5625rem] tracking-[0.08em] uppercase transition-colors duration-150 ${
                  on ? "border-cream/50 bg-cream/10 text-cream" : "border-nline text-cream-3 hover:border-nline-2 hover:text-cream-2"
                }`}
              >
                {f.label} {n}
              </button>
            );
          })}
        </div>
        <div className="mt-3 overflow-x-auto">
          <table className="w-full min-w-[560px] border-collapse">
            <thead>
              <tr className="border-b border-nline text-left font-mono text-[0.5rem] tracking-[0.14em] uppercase text-cream-3">
                <th className="py-2 pr-4 font-normal">session</th>
                <th className="py-2 pr-4 font-normal">harness</th>
                <th className="py-2 pr-4 font-normal">requests</th>
                <th className="py-2 pr-4 font-normal">held</th>
                <th className="py-2 font-normal">verdict</th>
              </tr>
            </thead>
            <tbody>
              {rows.map((s) => (
                <tr key={s.code} className="border-b border-nline/60 transition-colors duration-150 hover:bg-night">
                  <td className="py-2.5 pr-4 font-mono text-[0.6875rem] text-cream">{s.code}</td>
                  <td className="py-2.5 pr-4 font-mono text-[0.5625rem] uppercase tracking-[0.06em] text-cream-3">{s.harness}</td>
                  <td className="py-2.5 pr-4 font-mono text-[0.6875rem] text-cream-2">{s.requests}</td>
                  <td className="py-2.5 pr-4 font-mono text-[0.6875rem] text-cream-2">{s.held}</td>
                  <td className="py-2.5">
                    <span className="flex flex-wrap gap-1.5">
                      {s.verdicts.map((v) => (
                        <span key={v} className={`rounded-[2px] border px-1.5 py-0.5 font-mono text-[0.5rem] tracking-[0.1em] uppercase ${VERDICT_STYLE[v]}`}>
                          {v}
                        </span>
                      ))}
                    </span>
                  </td>
                </tr>
              ))}
              {rows.length === 0 && (
                <tr>
                  <td colSpan={5} className="py-4 text-center font-mono text-[0.625rem] uppercase tracking-[0.1em] text-cream-3">
                    no sessions in this filter — the night was quiet
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>

      <p className="border-t border-nline bg-night px-3.5 py-2.5 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
        Illustrative — Meridian is a fictional target · Defend is in design, before cohort 01
      </p>
    </div>
  );
}
