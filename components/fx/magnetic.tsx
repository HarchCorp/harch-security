"use client";

import { useRef, type PointerEvent, type ReactNode } from "react";
import { motion, useMotionValue, useSpring, useReducedMotion } from "motion/react";
import { SPRING } from "@/components/motion/score";

/* chantier 188 — the magnetic wrapper. The pointer's offset from the
   element's center, times a strength, clamped to ±range px — that is
   the whole law:  x = clamp(Δx · s, −r, r).  Two springs return it to
   zero when the pointer leaves. Felt on the CTAs, never on layout:
   the pull rides a transform, nothing re-flows. Reduced motion: the
   element stays put (the press physics stay, as a tap is not motion). */
export function Magnetic({
  children,
  className = "",
  strength = 0.2,
  range = 8,
  tap = true,
}: {
  children: ReactNode;
  className?: string;
  strength?: number;
  range?: number;
  tap?: boolean;
}) {
  const ref = useRef<HTMLSpanElement | null>(null);
  const reduce = useReducedMotion();
  const x = useMotionValue(0);
  const y = useMotionValue(0);
  const sx = useSpring(x, SPRING.magnet);
  const sy = useSpring(y, SPRING.magnet);

  const onMove = (e: PointerEvent) => {
    const el = ref.current;
    if (!el) return;
    const r = el.getBoundingClientRect();
    const dx = (e.clientX - (r.left + r.width / 2)) * strength;
    const dy = (e.clientY - (r.top + r.height / 2)) * strength;
    x.set(Math.max(-range, Math.min(range, dx)));
    y.set(Math.max(-range, Math.min(range, dy)));
  };
  const reset = () => {
    x.set(0);
    y.set(0);
  };

  if (reduce) {
    return (
      <span ref={ref} className={`inline-flex ${className}`}>
        {children}
      </span>
    );
  }
  return (
    <motion.span
      ref={ref}
      className={`inline-flex ${className}`}
      style={{ x: sx, y: sy }}
      onPointerMove={onMove}
      onPointerLeave={reset}
      whileTap={tap ? { scale: 0.965 } : undefined}
      transition={SPRING.press}
    >
      {children}
    </motion.span>
  );
}
