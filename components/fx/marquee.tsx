"use client";

/* Chantier 186 — Marquee: the infinite strip. One row of items, mirrored
   once, riding a GPU translateX keyframe (the width is measured, the
   duration derived — constant pixel speed whatever the content). Pauses on
   hover; the duplicate is aria-hidden. Reduced motion: a static, wrapped
   flex row. */

import { useEffect, useRef, useState, type ReactNode } from "react";
import { useMotionOK } from "@/components/fx/motion";

type Props = {
  children: ReactNode;
  /** px per second */
  speed?: number;
  reverse?: boolean;
  /** gap between items in px (must match the rendered gap) */
  gap?: number;
  className?: string;
  /** pause when hovered */
  pauseOnHover?: boolean;
};

export function Marquee({
  children,
  speed = 60,
  reverse = false,
  gap = 48,
  className = "",
  pauseOnHover = true,
}: Props) {
  const trackRef = useRef<HTMLDivElement | null>(null);
  const [dur, setDur] = useState(24);
  const motionOK = useMotionOK();

  useEffect(() => {
    const el = trackRef.current;
    if (!el) return;
    const measure = () => {
      const w = el.scrollWidth / 2; // one copy
      if (w > 0) setDur(Math.max(8, w / speed));
    };
    measure();
    const ro = typeof ResizeObserver !== "undefined" ? new ResizeObserver(measure) : null;
    ro?.observe(el);
    return () => ro?.disconnect();
  }, [speed]);

  return (
    <div
      data-marquee=""
      className={`marquee-host ${pauseOnHover ? "marquee-pause" : ""} ${className}`}
      style={
        motionOK
          ? ({ "--marquee-dur": `${dur}s`, "--marquee-gap": `${gap}px` } as React.CSSProperties)
          : { overflowX: "auto" as const }
      }
      data-reverse={reverse ? "" : undefined}
    >
      <div ref={trackRef} className="marquee-track" aria-hidden={false}>
        {children}
      </div>
      {motionOK && (
        <div className="marquee-track" aria-hidden="true">
          {children}
        </div>
      )}
    </div>
  );
}
