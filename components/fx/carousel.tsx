"use client";

/* Chantier 186 — Carousel: the horizontal plate rail with real physics —
   native scroll-snap for touch, a drag handle for mouse, arrow keys, a
   progress hairline under the strip, and ink arrow buttons that hold the
   house notched style. No libraries: the track is overflow-x with
   scroll-snap, the mouse-drag turns pointer deltas into scrollLeft. */

import { useEffect, useRef, useState, type ReactNode } from "react";

export function Carousel({
  children,
  className = "",
  itemClass = "",
  tone = "paper",
  label,
}: {
  children: ReactNode;
  className?: string;
  itemClass?: string;
  tone?: "paper" | "night";
  label?: string;
}) {
  const trackRef = useRef<HTMLDivElement | null>(null);
  const [prog, setProg] = useState(0);
  const [canPrev, setCanPrev] = useState(false);
  const [canNext, setCanNext] = useState(true);
  const drag = useRef({ down: false, x: 0, left: 0, moved: false });

  const measure = () => {
    const el = trackRef.current;
    if (!el) return;
    const max = el.scrollWidth - el.clientWidth;
    setProg(max > 4 ? el.scrollLeft / max : 1);
    setCanPrev(el.scrollLeft > 8);
    setCanNext(el.scrollLeft < max - 8);
  };

  useEffect(() => {
    const el = trackRef.current;
    if (!el) return;
    measure();
    el.addEventListener("scroll", measure, { passive: true });
    const ro = typeof ResizeObserver !== "undefined" ? new ResizeObserver(measure) : null;
    ro?.observe(el);
    return () => {
      el.removeEventListener("scroll", measure);
      ro?.disconnect();
    };
  }, []);

  const nudge = (dir: number) => {
    const el = trackRef.current;
    if (!el) return;
    const card = el.querySelector<HTMLElement>("[data-car-item]");
    const w = card ? card.offsetWidth + 24 : el.clientWidth * 0.8;
    el.scrollBy({ left: dir * w, behavior: "smooth" });
  };

  return (
    <div data-carousel="" data-tone={tone} className={`car-root ${className}`}>
      <div className="car-top">
        {label && <span className="kicker">{label}</span>}
        <div className="car-arrows" data-visible={canPrev || canNext ? "" : undefined}>
          <button type="button" className="car-arrow" aria-label="Previous" data-off={!canPrev || undefined} onClick={() => nudge(-1)}>
            <svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M10.5 2 5 8l5.5 6" stroke="currentColor" strokeWidth="1.5" /></svg>
          </button>
          <button type="button" className="car-arrow" aria-label="Next" data-off={!canNext || undefined} onClick={() => nudge(1)}>
            <svg width="14" height="14" viewBox="0 0 16 16" fill="none"><path d="M5.5 2 11 8l-5.5 6" stroke="currentColor" strokeWidth="1.5" /></svg>
          </button>
        </div>
      </div>
      <div
        ref={trackRef}
        className="car-track"
        onPointerDown={(e) => {
          if (e.pointerType !== "mouse") return;
          const el = e.currentTarget;
          drag.current = { down: true, x: e.clientX, left: el.scrollLeft, moved: false };
        }}
        onPointerMove={(e) => {
          const el = e.currentTarget;
          if (!drag.current.down) return;
          const dx = e.clientX - drag.current.x;
          if (Math.abs(dx) > 4) drag.current.moved = true;
          el.scrollLeft = drag.current.left - dx;
        }}
        onPointerUp={() => (drag.current.down = false)}
        onPointerLeave={() => (drag.current.down = false)}
        onClick={(e) => {
          if (drag.current.moved) {
            e.preventDefault();
            e.stopPropagation();
            drag.current.moved = false;
          }
        }}
      >
        {Array.isArray(children)
          ? children.map((c, i) => (
              <div data-car-item="" className={`car-item ${itemClass}`} key={i}>
                {c}
              </div>
            ))
          : children}
      </div>
      <div className="car-progress" aria-hidden="true">
        <span style={{ transform: `scaleX(${prog})` }} />
      </div>
    </div>
  );
}
