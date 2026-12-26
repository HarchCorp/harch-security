"use client";

/* The how-it-works journey (chantier 128-B) — a sticky scroll tour of the run.
   Five tall stations scroll past a sticky left column; ONE IntersectionObserver
   watches the middle tenth of the viewport, and whichever station covers it is
   the active one: the left column crossfades to it (rule, counter, domain,
   giant word, two paragraphs — .h-pop staggers back in), the tick-strip
   stepper advances, and the station's mock pops in its paper card.

   Progressive enhancement, per the house rules:
   - Without JS (no html.js) every station renders its text in flow above its
     mock; the sticky swap column and the dimming never engage — the page
     reads top to bottom, fully visible.
   - Inactive station text in the swap column is visually clipped, never
     display:none — screen readers still get all five stations on desktop.
   - Reduced motion: the CSS layer neutralizes every animation; the numerals
     jump with behavior:auto.

   Every simulated interface is illustrative; Meridian is a fictional target. */

import { useEffect, useRef, useState, type CSSProperties, type ReactNode } from "react";
import { Corners } from "@/components/fx/corners";
import { SectionHead } from "@/components/page";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";

export type Station = {
  n: string;
  word: string;
  domain: string;
  glyph: GlyphName;
  paras: string[];
  crumb: string;
  mock: ReactNode;
};

/* Display matrix, scoped to this component (globals.css is shared and not
   mine to touch). Unlayered CSS wins over Tailwind utilities on purpose:
   nothing else may set display on these two hooks. */
const DISPLAY_CSS = `
/* .hiw-swap — the sticky crossfade column: desktop + JS only. */
.hiw-swap{display:none}
/* .hiw-flow — per-station text in flow: always on mobile, and the desktop
   fallback when JS never runs. */
.hiw-flow{display:block}
/* .hiw-off — visually hidden, still in the accessibility tree. */
.hiw-off{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap}
@media (min-width:64rem){
  html.js .hiw-swap{display:flex;flex-direction:column}
  html.js .hiw-flow{display:none}
}
`;

/* ------------------------------------------------------------ stepper -- */

function Stepper({
  stations,
  active,
  onGo,
  scrollable = false,
}: {
  stations: Station[];
  active: number;
  onGo: (i: number) => void;
  scrollable?: boolean;
}) {
  return (
    <div
      role="group"
      aria-label="The five stations"
      className={`flex gap-6 ${scrollable ? "overflow-x-auto" : ""}`}
    >
      {stations.map((s, i) => {
        const done = i < active;
        const now = i === active;
        return (
          <button
            key={s.n}
            type="button"
            onClick={() => onGo(i)}
            aria-label={`Station ${s.n} — ${s.word}`}
            aria-current={now ? "step" : undefined}
            className="group flex flex-col items-start gap-2 shrink-0"
          >
            <span
              className={`font-mono text-[0.75rem] tracking-[0.08em] transition-colors duration-300 ${
                now || done ? "text-ink" : "text-ink-3 group-hover:text-ink-2"
              }`}
            >
              {s.n}
            </span>
            {/* the tick strip: completed ticks ink, the live one acid,
                the rest pale hairline */}
            <span
              className={`w-8 h-0.5 transition-colors duration-300 ${
                done ? "bg-ink" : now ? "bg-acid-2" : "bg-hairline-2 group-hover:bg-ink-3"
              }`}
            />
          </button>
        );
      })}
    </div>
  );
}

/* ------------------------------------------------------- station text -- */

function StationText({
  station,
  last,
  animate,
}: {
  station: Station;
  last: string;
  animate: boolean;
}) {
  /* .h-pop replays whenever the station becomes active: the class is added
     on activation (no remount needed), so the CSS animation restarts each
     time. Without JS the classes never hide anything (html.js gate in CSS). */
  const pop = (on: boolean) => (on ? " h-pop" : "");
  const d = (ms: number): CSSProperties | undefined =>
    animate ? ({ "--d": `${ms}ms` } as CSSProperties) : undefined;
  return (
    <div>
      <div className={`w-10 h-px bg-acid-2${pop(animate)}`} style={d(0)} />
      <p
        className={`mt-7 font-mono text-[0.8125rem] tracking-[0.14em] text-ink-3${pop(animate)}`}
        style={d(0)}
      >
        {station.n} <span className="text-ink-3/50">/ {last}</span>
      </p>
      <p
        className={`mt-2 flex items-center gap-2 kicker kicker-acid${pop(animate)}`}
        style={d(0)}
      >
        <Glyph name={station.glyph} size={13} className="shrink-0 opacity-80" />
        {station.domain}
      </p>
      {/* the giant step word — inline clamp because Tailwind v4 refuses to
          infer text-[clamp(...)] as a font-size (ambiguous text- utility) */}
      <h2
        className={`mt-3 font-display font-medium text-ink leading-[0.95] tracking-[-0.03em]${pop(animate)}`}
        style={{ fontSize: "clamp(2.5rem,5vw,4.5rem)", ...(d(80) ?? {}) }}
      >
        {station.word}
      </h2>
      <div className={`mt-6 flex flex-col gap-4 max-w-sm${pop(animate)}`} style={d(160)}>
        {station.paras.map((p, i) => (
          <p key={i} className="text-body muted-2 leading-relaxed">
            {p}
          </p>
        ))}
      </div>
    </div>
  );
}

/* ----------------------------------------------------------- journey -- */

export function Journey({
  stations,
  intro,
}: {
  stations: Station[];
  intro?: { kicker: string; title: string; accent?: string; sub?: string };
}) {
  const [active, setActive] = useState(0);
  /* flips true once the observer has reported anything — the dim/swap
     enhancements must never engage for no-JS visitors (SSR keeps false). */
  const [enhanced, setEnhanced] = useState(false);
  const trackRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    const track = trackRef.current;
    if (!track || typeof IntersectionObserver === "undefined") return;
    const panels = Array.from(track.querySelectorAll<HTMLElement>("section[data-station]"));
    if (panels.length === 0) return;
    /* one observer, middle-tenth band: exactly one 78vh panel can cover it */
    const io = new IntersectionObserver(
      (entries) => {
        setEnhanced(true);
        for (const e of entries) {
          if (!e.isIntersecting) continue;
          const i = Number(e.target.getAttribute("data-station"));
          if (Number.isInteger(i)) setActive(i);
        }
      },
      { rootMargin: "-45% 0px -45% 0px", threshold: 0 }
    );
    panels.forEach((p) => io.observe(p));
    return () => io.disconnect();
  }, [stations]);

  if (stations.length === 0) return null;
  const last = stations[stations.length - 1].n;

  const goTo = (i: number) => {
    const panel = trackRef.current?.querySelector<HTMLElement>(`section[data-station="${i}"]`);
    if (!panel) return;
    const reduce =
      typeof window.matchMedia === "function" &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    panel.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
  };

  return (
    <section className="bg-paper hairline-b">
      {/* mobile: the tick strip pins below the header and rides along */}
      <div className="lg:hidden sticky top-[68px] z-10 bg-paper py-2 border-b border-hairline">
        <div className="container-h">
          <Stepper stations={stations} active={active} onGo={goTo} scrollable />
        </div>
      </div>

      <div className="container-h pt-10 pb-section lg:pt-section">
        {intro && <SectionHead {...intro} />}

        <div className="lg:grid lg:grid-cols-[380px_1fr] lg:gap-14">
          {/* left — the sticky crossfade column (desktop, JS on) */}
          <aside className="hiw-swap lg:sticky lg:top-28 lg:self-start lg:min-h-[60vh]">
            <Stepper stations={stations} active={active} onGo={goTo} />
            <div className="relative mt-12">
              {stations.map((s, i) => (
                <div key={s.n} className={i === active ? "" : "hiw-off"}>
                  <StationText station={s} last={last} animate={i === active} />
                </div>
              ))}
            </div>
          </aside>

          {/* right — the station track */}
          <div className="min-w-0" ref={trackRef}>
            {stations.map((s, i) => {
              const isActive = active === i;
              const dim = enhanced && !isActive;
              return (
                <section
                  key={s.n}
                  data-station={i}
                  aria-label={`Station ${s.n} — ${s.word}`}
                  className={`py-14 lg:py-0 lg:min-h-[78vh] lg:flex lg:items-center scroll-mt-[120px] lg:scroll-mt-24 ${
                    i > 0 ? "border-t border-hairline" : ""
                  }`}
                >
                  <div className="w-full">
                    {/* in-flow text: mobile always, desktop fallback without JS */}
                    <div className="hiw-flow mb-8">
                      <StationText station={s} last={last} animate={false} />
                    </div>

                    {/* the mock card — always rendered, never hidden; inactive
                        stations just sit paler on desktop */}
                    <div
                      className={`transition-[opacity,transform] duration-500 ${
                        dim ? "lg:opacity-40 lg:translate-y-3" : ""
                      }`}
                    >
                      <div
                        key={enhanced && isActive ? "live" : "idle"}
                        className={enhanced && isActive ? "h-pop" : undefined}
                      >
                        <div className="relative panel bg-paper p-0 overflow-hidden">
                          <Corners color="var(--color-acid-2)" />
                          {/* breadcrumb toolbar */}
                          <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-hairline">
                            <p className="font-mono text-[0.6875rem] text-ink-3 truncate">{s.crumb}</p>
                            <span className="chip chip-neutral shrink-0 !text-[0.5625rem] !py-0.5 !px-1.5">
                              <span className="chip-dot" aria-hidden="true" />
                              Example
                            </span>
                          </div>
                          <div className="p-2">{s.mock}</div>
                        </div>
                        <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                          Illustrative — Meridian is a fictional target
                        </p>
                      </div>
                    </div>
                  </div>
                </section>
              );
            })}
          </div>
        </div>
      </div>

      <style dangerouslySetInnerHTML={{ __html: DISPLAY_CSS }} />
    </section>
  );
}
