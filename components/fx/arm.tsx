"use client";

/* Arm — scroll-triggered choreography host (chantier 129).
   Adds data-armed when the region enters the viewport; children carrying
   .arm-pop / .arm-rise / .arm-dash … classes play once, staggered by
   --ai (index) × --astep. Reduced-motion & no-JS: resting state, no hiding. */

import { useEffect, useRef, type ReactNode, type CSSProperties } from "react";
import { useMotionOK } from "@/components/fx/typewriter";

export function Arm({
  children,
  className = "",
  step = 85,
  base = 0,
  threshold = 0.35,
  as: Tag = "div",
  once = true,
  style,
}: {
  children: ReactNode;
  className?: string;
  step?: number;
  base?: number;
  threshold?: number;
  as?: "div" | "section" | "li" | "span";
  once?: boolean;
  style?: CSSProperties;
}) {
  const ref = useRef<HTMLElement | null>(null);
  const motionOK = useMotionOK();

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    if (!motionOK) {
      el.setAttribute("data-armed", "");
      return;
    }
    const io = new IntersectionObserver(
      (es) =>
        es.forEach((e) => {
          if (e.isIntersecting) {
            el.setAttribute("data-armed", "");
            el.classList.add("is-in"); // lights .h-type / .h-glint children too
            if (once) io.disconnect();
          } else if (!once) {
            el.removeAttribute("data-armed");
            el.classList.remove("is-in");
          }
        }),
      { threshold }
    );
    io.observe(el);
    return () => io.disconnect();
  }, [motionOK, once, threshold]);

  return (
    <Tag
      // eslint-disable-next-line @typescript-eslint/no-explicit-any
      ref={ref as any}
      className={className}
      style={{ "--astep": `${step}ms`, "--abase": `${base}ms`, ...style } as CSSProperties}
    >
      {children}
    </Tag>
  );
}

/* armIndex helper — spreads --ai over children of a list */
export function armStyle(i: number): CSSProperties {
  return { "--ai": i } as CSSProperties;
}
