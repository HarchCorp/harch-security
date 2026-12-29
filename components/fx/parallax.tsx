"use client";

import { useRef, type CSSProperties, type ReactNode } from "react";
import { motion, useScroll, useSpring, useTransform, useReducedMotion } from "motion/react";
import { SPRING } from "@/components/motion/score";

/* chantier 188 — the dolly. A plane drifts against the scroll across
   its full pass through the viewport: y goes −distance → +distance on
   the section progress, smoothed by one heavy spring — the layer lags
   behind the page and the frame gains depth. Composited transforms
   only, one rAF read per plane; reduced motion: the plane sits still. */
export function Parallax({
  children,
  className = "",
  style,
  distance = 36,
  ...rest
}: {
  children?: ReactNode;
  className?: string;
  style?: CSSProperties;
  distance?: number;
  "aria-hidden"?: boolean | "true" | "false";
}) {
  const ref = useRef<HTMLDivElement | null>(null);
  const reduce = useReducedMotion();
  const { scrollYProgress } = useScroll({ target: ref, offset: ["start end", "end start"] });
  const raw = useTransform(scrollYProgress, [0, 1], [-distance, distance]);
  const y = useSpring(raw, SPRING.glide);

  if (reduce) {
    return (
      <div ref={ref} className={className} style={style} {...rest}>
        {children}
      </div>
    );
  }
  return (
    <motion.div ref={ref} className={className} style={{ ...style, y }} {...rest}>
      {children}
    </motion.div>
  );
}
