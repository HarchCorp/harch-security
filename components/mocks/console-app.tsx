"use client";

/* ConsoleApp — the full simulated product window: browser chrome, dark
   operations sidebar with live runs, light paper main panel with the findings
   queue, a self-drawing trend sparkline, a CVSS dial and floating stat cards.
   This is the hero centerpiece — the "product you can almost touch" moment.
   All data is illustrative; Meridian is a fictional target. */

import { useEffect, useRef, useState } from "react";
import { Corners } from "@/components/fx/corners";
import { useTypewriter, useMotionOK, useInView } from "@/components/fx/typewriter";
import { CountUp } from "@/components/fx/count-up";

const AGENT_LOG = [
  "agent: enumerating checkout.meridian.shop → 214 endpoints mapped",
  "agent: session B reads order 1043 → 200 OK (not owner)",
  "proof: replayed with two sessions — object-level authz missing",
  "chain: public exports bucket reachable via deploy role",
  "fix drafted: scope query by orgId → src/api/orders.ts:41",
];

/* chantier 145 — the run log: the live op stream that replaces the passive
   trend chart in the hero window. Phase-tagged lines landing in sequence,
   all canon (run 041 · 214 endpoints · F-001 high 8.2 proof on file ·
   F-002 fix awaited · retest 2m). The FILE line carries the acid tone, the
   cross-tenant read the err tone — the window's one moment of red. */
const RUN_LOG: { phase: string; text: string; tone?: "err" | "acid" }[] = [
  { phase: "MAP", text: "checkout.meridian.shop → 214 endpoints · 04 flows walked" },
  { phase: "PROBE", text: "session A reads order 1043 → 200 · owner" },
  { phase: "PROBE", text: "session B reads the same order → 200 · not the owner", tone: "err" },
  { phase: "PROVE", text: "two-session replay — object-level authorization missing" },
  { phase: "FILE", text: "F-001 · IDOR /api/v1/orders/:id · high 8.2 — proof on file", tone: "acid" },
  { phase: "CHAIN", text: "public exports bucket reachable via deploy role — F-002 · fix awaited" },
  { phase: "RETEST", text: "F-001 · replaying the proof · 2m — still open" },
];
const RUN_HOLD_TICKS = 5;
const RUN_TICK_MS = 950;

/* sidebar nav rows — chantier 142 (B3-05): Code = 04, the same count the
   inventory and coverage strip carry (04 repos) — one canonical story */
const NAV_ROWS: [string, string | null, boolean][] = [
  ["Overview", null, false],
  ["Kill chain", "05", true],
  ["Surface", null, false],
  ["Findings", "02", false],
  ["Code", "04", false],
  ["Cloud", "03", false],
  ["Scope", null, false],
];

function Sparkbar({ segments, tone }: { segments: number[]; tone: string }) {
  return (
    <span className="inline-flex items-end gap-[2px] h-[10px]" aria-hidden="true">
      {segments.map((h, i) => (
        <i key={i} className="w-[3px] rounded-[1px]" style={{ height: `${h}%`, background: tone, opacity: 0.35 + (i === segments.length - 1 ? 0.65 : i * 0.12) }} />
      ))}
    </span>
  );
}

/* the trend sparkline — self-draws when scrolled into view */
function Trend() {
  const ref = useRef<HTMLDivElement | null>(null);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const io = new IntersectionObserver(
      (es) => es.forEach((e) => e.isIntersecting && el.classList.add("is-in")),
      { threshold: 0.4 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);
  const pts = "0,6 26,10 52,8 78,16 104,13 130,22 156,19 182,28 208,26 234,34 260,31 286,38";
  return (
    <div ref={ref} className="relative">
      <svg viewBox="0 0 300 46" className="w-full h-auto" role="img" aria-label="Open findings trend, declining over the last 30 days">
        {[10, 24, 38].map((y) => (
          <line key={y} x1="0" y1={y} x2="300" y2={y} stroke="var(--color-hairline)" strokeWidth="1" />
        ))}
        <polyline
          points={pts}
          fill="none"
          stroke="var(--color-ink)"
          strokeWidth="1.6"
          strokeLinecap="round"
          className="draw-line"
          style={{ "--len": 420 } as React.CSSProperties}
        />
        {/* chantier 142.1 — the annotated "IDOR found" dot is retired: the
            IDOR is 68 days old, outside this 30-day window, and no canonical
            event sits mid-window. The endpoint labels carry the true story:
            14 open a month ago, 02 today. */}
      </svg>
      <div className="flex justify-between mt-1.5 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">
        <span>30 days ago</span>
        <span>14 open</span>
        <span>today · 02</span>
      </div>
    </div>
  );
}

/* CVSS dial — the ring draws on view */
function CvssDial() {
  const ref = useRef<HTMLDivElement | null>(null);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const io = new IntersectionObserver(
      (es) => es.forEach((e) => e.isIntersecting && el.classList.add("is-in")),
      { threshold: 0.5 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);
  const C = 2 * Math.PI * 26; // r=26
  return (
    <div ref={ref} className="relative w-[72px] h-[72px] shrink-0">
      <svg viewBox="0 0 64 64" className="w-full h-full" role="img" aria-label="CVSS 8.2 of 10">
        <circle cx="32" cy="32" r="26" fill="none" stroke="var(--color-nline-2)" strokeWidth="4" />
        <circle
          cx="32" cy="32" r="26" fill="none"
          stroke="#e0a35c" strokeWidth="4" strokeLinecap="butt"
          strokeDasharray={C} strokeDashoffset={C}
          className="draw-line"
          style={{ "--len": C, transform: "rotate(-90deg)", transformOrigin: "center", strokeDashoffset: undefined } as React.CSSProperties}
        />
      </svg>
      <span className="absolute inset-0 grid place-items-center">
        <span className="text-center">
          <span className="block font-display font-medium text-[1.0625rem] text-cream leading-none">8.2</span>
          <span className="block font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 mt-1">CVSS</span>
        </span>
      </span>
    </div>
  );
}

/* chantier 145 — the run clock: the elapsed read that ticks while the run
   is in flight. SSR renders the static base (12:04, matching the sidebar's
   12m) so hydration holds; the tick starts only after mount. */
function RunClock() {
  const [t, setT] = useState(12 * 60 + 4);
  useEffect(() => {
    const id = window.setInterval(() => setT((s) => s + 1), 1000);
    return () => window.clearInterval(id);
  }, []);
  const mm = String(Math.floor(t / 60)).padStart(2, "0");
  const ss = String(t % 60).padStart(2, "0");
  return (
    <span className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-2 tabular-nums">
      elapsed {mm}:{ss}
    </span>
  );
}

/* chantier 145 — the run log: the window's live op stream. All lines are
   always present — the run reads at a glance even mid-cycle — but each
   line only lights up when it lands, in sequence, hold, then the log dims
   and refills. Reduced motion (or SSR) keeps every line lit — the evidence
   is never hidden behind the animation. */
function RunLog({ motionOK }: { motionOK: boolean }) {
  const [lit, setLit] = useState(RUN_LOG.length);
  useEffect(() => {
    if (!motionOK) {
      setLit(RUN_LOG.length);
      return;
    }
    let s = 0;
    setLit(1);
    const id = window.setInterval(() => {
      s += 1;
      if (s > RUN_LOG.length + RUN_HOLD_TICKS) s = 0;
      setLit(Math.min(s + 1, RUN_LOG.length));
    }, RUN_TICK_MS);
    return () => window.clearInterval(id);
  }, [motionOK]);

  return (
    <div className="relative">
      <div className="flex items-center justify-between gap-3 mb-2.5">
        <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3">
          Run log <span className="text-ink-2">— 041</span>
        </p>
        <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3 flex items-center gap-1.5">
          <i className="w-1.5 h-1.5 rounded-full bg-acid h-blink" aria-hidden="true" />
          live
        </p>
      </div>
      <ol className="font-mono text-[0.6875rem] leading-[1.9]">
        {RUN_LOG.map((l, i) => {
          const on = i < lit;
          return (
            <li key={i} className="flex gap-2 items-baseline transition-opacity duration-500" style={{ opacity: on ? 1 : 0.55 }}>
              <span className={`w-[3.6rem] shrink-0 tracking-[0.08em] ${on ? (l.tone === "acid" ? "text-ink" : "text-ink-2") : "text-ink-3"}`}>
                {l.phase}
              </span>
              <span className={`min-w-0 ${on && l.tone === "err" ? "text-err" : on && l.tone === "acid" ? "text-ink" : "text-ink-2"}`}>
                {l.text}
              </span>
            </li>
          );
        })}
      </ol>
    </div>
  );
}

export function ConsoleApp({ compact = false, hero = false }: { compact?: boolean; hero?: boolean }) {
  const motionOK = useMotionOK();
  /* chantier 150 — the hero console types only while it is on screen */
  const hostRef = useRef<HTMLDivElement | null>(null);
  const inView = useInView(hostRef);
  const typed = useTypewriter(AGENT_LOG, motionOK && inView);
  const [showMore, setShowMore] = useState(false);

  return (
    <div ref={hostRef} className="relative">
      {/* ---------------------------------------------------- the window
          chantier 142 (B1-03): the chrome grammar — a translucent hairline
          seam (white at 10%) instead of the hard nline, the 3-step night
          shell ramp (sidebar night · main night-2 · elevated rows night-3),
          lit edges on the active row, and the window drop eased to the
          reference's 0.45 register */}
      <div className="night relative rounded-[5px] border border-white/10 bg-night-2 overflow-hidden shadow-[0_40px_80px_-32px_rgba(0,0,0,0.45)]">
        <Corners />
        {/* chrome — in hero mode a clean app-window bar, not a terminal strip */}
        <div className={`flex items-center justify-between gap-3 px-4 ${compact ? "py-1.5" : "py-2.5"} border-b border-white/10 bg-night`}>
          <div className="flex items-center gap-3 min-w-0">
            <span className="flex gap-[5px] shrink-0" aria-hidden="true">
              <i className="w-2 h-2 rounded-full bg-err-n/70" />
              <i className="w-2 h-2 rounded-full bg-warn-n/70" />
              <i className="w-2 h-2 rounded-full bg-ok-n/70" />
            </span>
            {hero ? (
              <span className="font-mono text-[0.6875rem] tracking-[0.1em] text-cream-2">Harch console</span>
            ) : (
              <span className="font-mono text-[0.625rem] sm:text-[0.6875rem] tracking-[0.1em] text-cream-3 bg-night-3 border border-nline rounded-[2px] px-2.5 py-1 truncate min-w-0 lg:max-w-[62%]">
                console.harchsecurity.tech<span className="text-nline-2">/</span><span className="text-cream-2">meridian</span><span className="text-nline-2">/</span><span className="text-cream-2">findings</span>
              </span>
            )}
          </div>
          <span className="chip chip-proof !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0">demo</span>
        </div>

        <div className="flex">
          {/* -------------------------------------------------- sidebar */}
          <div className={`hidden sm:flex w-[184px] shrink-0 flex-col border-r border-white/10 bg-night px-3 ${compact ? "py-3" : "py-4"}`}>
            <div className="flex items-center justify-between px-1 mb-3">
              <span className="font-mono text-[0.625rem] tracking-[0.16em] uppercase text-cream-2">Meridian</span>
              <span className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 border border-nline-2 rounded-[2px] px-1 py-px">demo</span>
            </div>

            <div className="flex flex-col gap-px">
              {NAV_ROWS.map(([label, count, active]) => (
                <div
                  key={label}
                  className={`flex items-center justify-between px-2 py-[7px] font-mono text-[0.6875rem] rounded-[2px] border ${
                    active
                      ? "bg-night-3 text-acid-night border-white/10 shadow-[inset_0_1px_0_rgba(241,241,243,0.16)]"
                      : "text-cream-3 border-transparent"
                  }`}
                >
                  <span>{label}</span>
                  {count && (
                    <span className={`text-[0.5625rem] rounded-[2px] px-1 py-px border ${active ? "border-acid-night/40 text-acid-night" : "border-nline-2 text-cream-3"}`}>
                      {count}
                    </span>
                  )}
                </div>
              ))}
            </div>

            {/* in-flight runs */}
            <p className="mt-5 mb-2 px-1 font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">In flight — 02</p>
            <div className="flex flex-col gap-1.5">
              <div className="border border-white/[0.08] bg-white/[0.03] rounded-[2px] px-2.5 py-2">
                <p className="flex items-center justify-between font-mono text-[0.625rem] text-cream-2">
                  <span className="truncate">checkout-web</span>
                  <span className="text-cream-3 shrink-0">12m</span>
                </p>
                <div className="mt-1.5 h-[3px] rounded-[2px] bg-night-3 overflow-hidden">
                  <div className="h-full h-segfill rounded-[2px]" style={{ background: "var(--color-acid-night)", "--sdur": "4.6s" } as React.CSSProperties} />
                </div>
                <p className="mt-1.5 font-mono text-[0.5625rem] text-cream-3 flex items-center justify-between">
                  <span>attacking</span>
                  <span className="text-err-n flex items-center gap-1">
                    03 found
                    <Sparkbar segments={[35, 55, 75, 100]} tone="var(--color-err-n)" />
                  </span>
                </p>
              </div>
              <div className="border border-white/[0.08] bg-white/[0.03] rounded-[2px] px-2.5 py-2">
                <p className="font-mono text-[0.625rem] text-cream-2 truncate">retest · IDOR orders</p>
                <p className="mt-1 font-mono text-[0.5625rem] text-acid-night flex items-center gap-1.5">
                  <i className="w-1.5 h-1.5 rounded-full bg-acid-night h-blink" aria-hidden="true" />
                  replaying the proof · 2m
                </p>
              </div>
              <button
                onClick={() => setShowMore((v) => !v)}
                className="text-left font-mono text-[0.5625rem] text-cream-3 hover:text-cream-2 transition-colors px-1 py-0.5"
                aria-expanded={showMore}
              >
                {showMore ? "− hide" : "+ show 1 more"}
              </button>
              {showMore && (
                <div className="border border-white/[0.08] bg-white/[0.03] rounded-[2px] px-2.5 py-2 h-pop">
                  <p className="font-mono text-[0.625rem] text-cream-2 truncate">api-gateway</p>
                  <p className="mt-1 font-mono text-[0.5625rem] text-cream-3">done · 01 found · 1h</p>
                </div>
              )}
            </div>

            {/* inventory */}
            <div className="mt-auto pt-4 border-t border-white/10">
              <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-2">Inventory</p>
              <ul className="font-mono text-[0.625rem] text-cream-3 leading-[2]">
                <li className="flex justify-between"><span>Domains</span><span className="text-cream-2">03</span></li>
                <li className="flex justify-between"><span>Repositories</span><span className="text-cream-2">04</span></li>
                <li className="flex justify-between"><span>Cloud accounts</span><span className="text-cream-2">03</span></li>
              </ul>
              <p className="mt-3 flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ok-n">
                <i className="w-1.5 h-1.5 rounded-full bg-ok-n" aria-hidden="true" />
                cloud: read-only
              </p>
            </div>

            <div className="mt-3 border border-white/[0.08] bg-white/[0.03] rounded-[2px] px-2.5 py-2 flex items-center justify-between">
              <span className="font-mono text-[0.625rem] text-cream-2">Ask the agent</span>
              <span className="font-mono text-[0.5625rem] text-cream-3 border border-nline-2 rounded-[2px] px-1">⌘J</span>
            </div>
          </div>

          {/* ------------------------------------------------- main panel */}
          <div className={`flex-1 min-w-0 bg-paper text-ink flex flex-col`}>
            {/* panel header — chantier 145: the run in flight, not a
                dashboard greeting. What the window opens on is the same
                thing the company sells: an offensive run, mid-attack. */}
            <div className={`flex items-end justify-between gap-3 px-4 sm:px-5 ${compact ? "pt-2.5 pb-2" : hero ? "pt-4 pb-3.5" : "pt-4 pb-3"} border-b border-hairline`}>
              <div className="min-w-0">
                {hero && (
                  <p className="font-display font-normal text-[1.375rem] text-ink leading-tight">
                    Run 041 <span className="text-ink-3">— in flight</span>
                  </p>
                )}
                <p className={`font-mono text-[0.625rem] tracking-[0.12em] uppercase ${hero ? "text-ink-2 mt-1" : "text-ink-3"}`}>
                  {hero ? (
                    <>
                      kestrel + azim · Meridian — last swept 2h ago
                    </>
                  ) : (
                    <>
                      Surface <span className="text-hairline-2">›</span> <span className="text-ink">Findings</span>
                      <span className="text-hairline-2 mx-1.5">·</span>
                      <span className="hidden sm:inline">last swept 2h ago</span>
                    </>
                  )}
                </p>
                {hero && <div className="mt-1.5"><RunClock /></div>}
              </div>
              <span className="chip chip-ok !text-[0.5625rem] !py-0.5 !px-1.5 !gap-1 shrink-0">live</span>
            </div>

            {/* the integration banner — the reference's connected-tracker
                moment (its "Linear is connected" card): one honest sentence,
                a filled action and a plain opt-out, on a paper-2 card.
                chantier 180 v3: hidden below lg — in the mobile glimpse it
                landed mid-sentence under the crop and read unfinished */}
            {hero && (
              <div className="mx-4 sm:mx-5 mt-3 rounded-[3px] border border-hairline bg-paper-2/70 px-3.5 py-2.5 hidden lg:flex flex-wrap items-center gap-x-3 gap-y-2">
                <span className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3 border border-hairline-2 rounded-full px-1.5 py-px shrink-0">
                  linked
                </span>
                <p className="min-w-0 flex-1 text-[0.6875rem] leading-snug text-ink-2">
                  The tracker is connected. The 02 open findings (one critical, one high) can
                  land as issues your team starts fixing today.
                </p>
                <span className="flex items-center gap-2 shrink-0">
                  <span className="font-mono text-[0.5625rem] tracking-[0.06em] uppercase text-ink bg-ink text-paper rounded-[3px] px-2.5 py-1.5 border border-ink">
                    review and file
                  </span>
                  <span className="font-mono text-[0.5625rem] tracking-[0.06em] uppercase text-ink-3 hover:text-ink-2 transition-colors">
                    don&apos;t offer again
                  </span>
                </span>
              </div>
            )}

            <div className={`${compact ? "px-3.5 sm:px-4 py-3 gap-4" : "px-4 sm:px-5 py-4 gap-5"} grid lg:grid-cols-[1.5fr_1fr]`}>
              {/* findings block */}
              <div className="min-w-0">
                <div className="flex items-end justify-between gap-3 flex-wrap">
                  <div>
                    <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3">Open findings</p>
                    <p className={`font-display font-medium ${compact ? "text-[1.75rem]" : "text-[2.25rem]"} leading-none mt-1.5`}>
                      <CountUp to={2} pad={2} dur={950} /> <span className="font-mono text-[0.6875rem] text-ink-3 font-normal tracking-[0.08em] uppercase ml-2">across 05 assets</span>
                    </p>
                  </div>
                  <p className="font-mono text-[0.625rem] text-ink-3">↓ 12 closed / 30 days</p>
                </div>

                {/* stacked severity bar */}
                <div className="mt-3 flex h-[8px] rounded-[2px] overflow-hidden border border-hairline">
                  <span className="bg-err" style={{ flex: 1 }} />
                  <span className="bg-warn" style={{ flex: 1 }} />
                  <span className="bg-paper-3" style={{ flex: 2 }} title="no medium or low open" />
                </div>
                <div className="mt-2 flex gap-4 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">
                  <span className="flex items-center gap-1.5"><i className="w-1.5 h-1.5 rounded-full bg-err" />Critical 01</span>
                  <span className="flex items-center gap-1.5"><i className="w-1.5 h-1.5 rounded-full bg-warn" />High 01</span>
                  <span className="hidden sm:inline">Medium 00 · Low 00</span>
                </div>

                <div className="mt-5">
                  {/* chantier 145 — hero mode: the passive trend chart gives
                      its prime slot to the run log; the platform console
                      (non-hero) keeps the trend. The findings count and
                      severity bar above stay — the canonical anchor. */}
                  {hero ? <RunLog motionOK={motionOK} /> : <Trend />}
                </div>

                {/* coverage strip — what the sweep actually touched */}
                <div className="mt-4 flex flex-wrap gap-1.5">
                  {["214 endpoints", "04 flows walked", "04 repos watched", "03 cloud accounts"].map((c) => (
                    <span key={c} className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-2 border border-hairline rounded-[2px] px-1.5 py-1 bg-paper-2/60">
                      {c}
                    </span>
                  ))}
                </div>
              </div>

              {/* fix-first list */}
              <div className="min-w-0">
                <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-ink-3 mb-2.5">
                  Fix these first <span className="text-ink-2">— closes 02</span>
                </p>
                <ol className="flex flex-col gap-1.5">
                  {[
                    { title: "IDOR on /api/v1/orders/:id", note: "any session reads any tenant's order", sev: "err", meta: "Web app · 68d" },
                    { title: "Exports bucket grants public read", note: "reachable via the deploy role", sev: "err", meta: "Cloud · 34d" },
                  ].map((f, i) => (
                    <li key={f.title} className="border border-hairline rounded-[2px] bg-paper-2/60 px-3 py-2.5 flex gap-3">
                      <span className="font-mono text-[0.625rem] text-ink-3 pt-0.5">{String(i + 1).padStart(2, "0")}</span>
                      <span className="min-w-0">
                        <span className="block font-mono text-[0.6875rem] text-ink truncate">{f.title}</span>
                        <span className="block font-mono text-[0.5625rem] text-ink-3 mt-0.5 truncate">{f.note}</span>
                        <span className="block font-mono text-[0.5625rem] text-ink-3 mt-1">
                          <span className="inline-flex items-center gap-1.5">
                            <Sparkbar segments={f.sev === "err" ? [45, 70, 88, 100] : [45, 70, 88, 100]} tone={f.sev === "err" ? "var(--color-err)" : "var(--color-warn)"} />
                            {f.meta}
                          </span>
                        </span>
                      </span>
                    </li>
                  ))}
                  <li className="border border-hairline-2 border-dashed rounded-[2px] px-3 py-2.5 flex items-center gap-3">
                    <span className="font-mono text-[0.625rem] text-ink-3">03</span>
                    <span className="font-mono text-[0.6875rem] text-ink-3 line-through decoration-ink-3/50 truncate">coupon applied twice at checkout</span>
                    <span className="ml-auto font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3 border border-hairline-2 rounded-[2px] px-1 py-px shrink-0">dropped</span>
                  </li>
                </ol>
                <p className="mt-2.5 font-mono text-[0.5625rem] text-ink-3 leading-relaxed">
                  The coupon never reproduced — dropped, not reported.
                </p>
              </div>
            </div>

            {/* the window's conclusion — chantier 145: in hero mode the
                bottom strip is what the whole run was for: the proof on
                file. The platform console keeps the cycling agent line. */}
            {hero ? (
              <div className="night bg-night border-t border-white/10 px-4 sm:px-5 py-3 mt-auto flex items-center justify-between gap-3 flex-wrap">
                <p className="font-mono text-[0.6875rem] text-cream-2 min-w-0">
                  <span className="text-acid-night">F-001</span>
                  <span className="text-cream-3"> — </span>proof on file · two sessions · four requests
                </p>
                <span className="chip chip-proof !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0">evidence · reproducible</span>
              </div>
            ) : (
              <div className={`night bg-night border-t border-white/10 px-4 sm:px-5 ${compact ? "py-2.5" : "py-3"} mt-auto`}>
                <p className="font-mono text-[0.6875rem] text-cream-2 leading-relaxed min-h-[2.4em] break-words">
                  <span className="text-acid-night">▸ </span>
                  {typed}
                  <span className="caret" aria-hidden="true" />
                </p>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* ---------------------------------------------- floating stat cards */}
      {!compact && !hero && (
      <>
      <div className="hidden lg:block absolute -top-6 -right-5 z-10 h-float" aria-hidden="true">
        <div className="night relative rounded-[3px] border border-nline-2 bg-night-3 px-4 py-3 shadow-[0_0_0_2px_rgba(241,241,243,0.04),0_24px_56px_-16px_rgba(0,0,0,0.5)]">
          <Corners />
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">Open findings</p>
          <p className="font-display font-medium text-[1.75rem] text-cream leading-none mt-1">
            02 <span className="font-mono text-[0.5625rem] text-cream-3 font-normal tracking-[0.1em] uppercase">↓12 / 30d</span>
          </p>
          {/* the severity histogram — what the two open findings are */}
          <div className="mt-2 flex h-[5px] rounded-[2px] overflow-hidden w-[132px] border border-nline">
            <span className="bg-err" style={{ flex: 1 }} />
            <span className="bg-warn" style={{ flex: 1 }} />
            <span className="bg-night-3" style={{ flex: 3 }} title="no medium or low open" />
          </div>
          <div className="mt-1.5 flex gap-3 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">
            <span className="flex items-center gap-1"><i className="w-1 h-1 rounded-full bg-err" />Crit 01</span>
            <span className="flex items-center gap-1"><i className="w-1 h-1 rounded-full bg-warn" />High 01</span>
            <span>Med 00</span>
          </div>
        </div>
      </div>

      <div className="hidden lg:block absolute top-[188px] -left-14 z-10 h-float" style={{ animationDelay: "-3.5s" }} aria-hidden="true">
        <div className="night relative rounded-[3px] border border-nline-2 bg-night-3 p-4 shadow-[0_0_0_2px_rgba(241,241,243,0.04),0_24px_56px_-16px_rgba(0,0,0,0.5)] w-[260px]">
          <Corners />
          <div className="flex items-center gap-4">
            <CvssDial />
            <div className="min-w-0">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">Finding 001</p>
              <p className="font-mono text-[0.75rem] text-cream mt-1 truncate">IDOR on /api/v1/orders/:id</p>
              <p className="mt-2 inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-acid-night">
                <i className="w-1.5 h-1.5 rounded-full bg-acid-night" /> reproduced with proof
              </p>
            </div>
          </div>
        </div>
      </div>
      </>
      )}
    </div>
  );
}
