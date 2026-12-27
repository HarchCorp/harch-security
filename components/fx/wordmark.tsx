"use client";

/* ============================================================================
   The wordmark (chantier 158) — the site's closing gesture, the reference's
   own: the brand name written LARGE at the very bottom, a left-to-right
   density ramp instead of a flat fill, and a fluctuation — on hover, the
   letters ripple around the cursor like a heat shimmer, very light. The
   reference ends its page the same way: a word you can play with.
   Reduced motion: the ramp stays, the ripple parks.
   ========================================================================== */

import { useEffect, useRef, useState } from "react";

const WORD = "HARCH SECURITY";

export function Wordmark({ className = "" }: { className?: string }) {
  const hostRef = useRef<HTMLDivElement | null>(null);
  const lettersRef = useRef<(HTMLSpanElement | null)[]>([]);
  /* per-letter live offsets, written by the raf loop, never by React */
  const [armed, setArmed] = useState(false);

  useEffect(() => {
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) return;
    setArmed(true);
    let raf = 0;
    let mx = -1;
    let running = false;
    const host = hostRef.current;
    if (!host) return;

    const tick = (t: number) => {
      if (!running) return;
      const time = t / 1000;
      const rect = host.getBoundingClientRect();
      lettersRef.current.forEach((el, i) => {
        if (!el) return;
        const lr = el.getBoundingClientRect();
        const cx = lr.left + lr.width / 2 - rect.left;
        /* the idle wave — a very light breath, one letter after the next */
        let y = Math.sin(time * 0.9 + i * 0.55) * 1.6;
        let o = 0;
        if (mx >= 0) {
          /* the ripple — distance-driven, strongest at the cursor */
          const d = Math.abs(cx - mx);
          const infl = Math.max(0, 1 - d / 240);
          y += Math.sin(time * 5.2 + i * 0.8) * 7 * infl * infl;
          o = infl * 0.75;
        }
        el.style.transform = `translateY(${y.toFixed(2)}px)`;
        el.style.opacity = String(0.58 + o);
      });
      raf = requestAnimationFrame(tick);
    };
    const start = () => {
      if (running) return;
      running = true;
      raf = requestAnimationFrame(tick);
    };
    const stop = () => {
      running = false;
      cancelAnimationFrame(raf);
      /* settle back to the ramp */
      lettersRef.current.forEach((el, i) => {
        if (!el) return;
        el.style.transform = "";
        el.style.opacity = "";
        void i;
      });
    };
    /* the loop runs while the wordmark is on screen — parked otherwise */
    let inView = true;
    const io = new IntersectionObserver(
      (es) => es.forEach((e) => {
        inView = e.isIntersecting;
        inView ? start() : stop();
      }),
      { rootMargin: "80px" }
    );
    io.observe(host);
    const onMove = (e: MouseEvent) => {
      const rect = host.getBoundingClientRect();
      if (e.clientY < rect.top - 60 || e.clientY > rect.bottom + 60) {
        mx = -1;
        return;
      }
      mx = e.clientX - rect.left;
    };
    const onLeave = () => { mx = -1; };
    host.addEventListener("mousemove", onMove);
    host.addEventListener("mouseleave", onLeave);
    start();
    return () => {
      stop();
      io.disconnect();
      host.removeEventListener("mousemove", onMove);
      host.removeEventListener("mouseleave", onLeave);
    };
  }, []);

  return (
    <div
      ref={hostRef}
      aria-label="Harch Security"
      className={`group select-none cursor-default ${className}`}
    >
      <p className="font-display font-medium uppercase leading-[0.95] tracking-[-0.03em] text-[clamp(3rem,10.5vw,9.5rem)] whitespace-nowrap flex justify-center">
        {WORD.split("").map((ch, i) => (
          <span
            key={i}
            ref={(el) => { lettersRef.current[i] = el; }}
            aria-hidden="true"
            className="inline-block will-change-transform transition-opacity"
            style={{
              /* the left-to-right ramp — the word gains confidence as it
                 runs, but never disappears (chantier 158 r2, lifted again in
                 167: the floor reads as ink, never as a rendering error) */
              opacity: 0.6 + (i / (WORD.length - 1)) * 0.35,
              transition: "opacity .45s var(--ease-harch), transform .45s var(--ease-harch)",
              ...(ch === " " ? { width: "0.32em" } : {}),
            }}
          >
            {ch === " " ? "\u00A0" : ch}
          </span>
        ))}
      </p>
    </div>
  );
}
