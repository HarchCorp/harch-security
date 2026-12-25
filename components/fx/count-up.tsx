"use client";

/* CountUp — the number ticks from 0 (or from) to `to` when armed/scrolled into
   view. rAF, eased, honors prefers-reduced-motion (renders final value).
   Format: pad with leading zeros when `pad` is set (02, 014…). */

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
  const [val, setVal] = useState(from);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const fmt = (v: number) => `${prefix}${String(v).padStart(pad, "0")}${suffix}`;
    if (!motionOK) {
      setVal(to);
      return;
    }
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
