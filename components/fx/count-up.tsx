"use client";

/* CountUp — the number ticks from 0 (or from) to `to` when armed/scrolled into
   view. rAF, eased, honors prefers-reduced-motion (renders final value).
   Format: pad with leading zeros when `pad` is set (02, 014…).

   Chantier 142.1 — the served value is the DATA, not the animation's start:
   SSR and hydration render the final value (curl, crawlers, view-source and
   the pre-animation instant all read the true number). The tick-up plays only
   for elements that enter the viewport AFTER hydration — an element already
   on screen at mount keeps its final value (no 02→00→02 restart flash). */

import { useEffect, useRef, useState } from "react";
import { useMotionOK } from "@/components/fx/typewriter";

export function CountUp({
  to,
  from = 0,
  dur = 1100,
  pad = 0,
  className = "",
  suffix = "",
  prefix = "",
}: {
  to: number;
  from?: number;
  dur?: number;
  pad?: number;
  className?: string;
  suffix?: string;
  prefix?: string;
}) {
  const ref = useRef<HTMLSpanElement | null>(null);
  const motionOK = useMotionOK();
  const [val, setVal] = useState(to);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    if (!motionOK) {
      setVal(to);
      return;
    }
    // already on screen at hydration → hold the final value, no restart flash
    const r = el.getBoundingClientRect();
    const onScreen = r.top < window.innerHeight && r.bottom > 0;
    if (onScreen) {
      setVal(to);
      return;
    }
    // off screen: the reset to `from` happens where nobody can see it, then
    // the tick-up plays when the element scrolls into view
    setVal(from);
    let raf = 0;
    const io = new IntersectionObserver(
      (es) =>
        es.forEach((e) => {
          if (!e.isIntersecting) return;
          io.disconnect();
          const t0 = performance.now();
          const tick = (t: number) => {
            const p = Math.min(1, (t - t0) / dur);
            // ease-out cubic on the last 40% — reads as "settling"
            const eased = p < 0.6 ? p / 0.6 * 0.55 : 0.55 + 0.45 * (1 - Math.pow(1 - (p - 0.6) / 0.4, 3));
            setVal(Math.round(from + (to - from) * eased));
            if (p < 1) raf = requestAnimationFrame(tick);
          };
          raf = requestAnimationFrame(tick);
        }),
      { threshold: 0.6 }
    );
    io.observe(el);
    return () => {
      io.disconnect();
      cancelAnimationFrame(raf);
    };
  }, [to, from, dur, pad, suffix, prefix, motionOK]);

  return (
    <span ref={ref} className={className}>
      {`${prefix}${String(val).padStart(pad, "0")}${suffix}`}
    </span>
  );
}
