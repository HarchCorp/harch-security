"use client";

/* Chantier 186 — StatRing: an SVG progress ring that fills on entry, the
   number ticking beside it. The ring is the house geometry: hairline track,
   ink arc, square butt caps, mono numerals. */

import { useEffect, useRef, useState } from "react";
import { useInViewOnce, useMotionOK, easeOutQuint } from "@/components/fx/motion";

export function StatRing({
  value,
  label,
  sub,
  size = 132,
  className = "",
  tone = "paper",
}: {
  value: number; // 0..100
  label: string;
  sub?: string;
  size?: number;
  className?: string;
  tone?: "paper" | "night";
}) {
  const ref = useRef<HTMLDivElement | null>(null);
  const inView = useInViewOnce(ref, { threshold: 0.5 });
  const motionOK = useMotionOK();
  const [n, setN] = useState(motionOK ? 0 : Math.round(value));

  const R = 54;
  const C = 2 * Math.PI * R;

  useEffect(() => {
    if (!inView) return;
    if (!motionOK) {
      setN(Math.round(value));
      return;
    }
    const t0 = performance.now();
    const dur = 1300;
    let raf = 0;
    const tick = (t: number) => {
      const p = Math.min(1, (t - t0) / dur);
      setN(Math.round(value * easeOutQuint(p)));
      if (p < 1) raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [inView, value, motionOK]);

  const shown = motionOK ? n : Math.round(value);

  return (
    <div ref={ref} className={`statring ${className}`} data-tone={tone}>
      <svg width={size} height={size} viewBox="0 0 128 128" aria-hidden="true">
        <circle cx="64" cy="64" r={R} fill="none" strokeWidth="5" className="sr-track" />
        <circle
          cx="64"
          cy="64"
          r={R}
          fill="none"
          strokeWidth="5"
          className="sr-arc"
          strokeDasharray={C}
          strokeDashoffset={C * (1 - (inView ? value : 0) / 100)}
          style={{ transition: motionOK ? "stroke-dashoffset 1.3s cubic-bezier(.32,.72,0,1)" : undefined }}
        />
      </svg>
      <div className="sr-center">
        <span className="sr-num">{shown}</span>
        <span className="sr-pct">%</span>
      </div>
      <p className="sr-label">{label}</p>
      {sub && <p className="sr-sub">{sub}</p>}
    </div>
  );
}
