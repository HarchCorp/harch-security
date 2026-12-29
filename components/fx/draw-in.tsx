"use client";

/* Chantier 186 — DrawIn: SVG line-drawing on scroll. Wrap any atlas scene;
   its .wire/.wire-active strokes get a measured dash and draw themselves
   when the plate enters the viewport, then the packets/labels fade in.
   The scenes stay server-renderable: this shell only sets CSS vars. */

import { useEffect, useRef, type ReactNode } from "react";
import { useInViewOnce, useMotionOK } from "@/components/fx/motion";

export function DrawIn({ children, className = "", dur = 1600 }: { children: ReactNode; className?: string; dur?: number }) {
  const ref = useRef<HTMLDivElement | null>(null);
  const inView = useInViewOnce(ref, { threshold: 0.3 });
  const motionOK = useMotionOK();

  useEffect(() => {
    const host = ref.current;
    if (!host || !motionOK) return;
    const paths = host.querySelectorAll<SVGGeometryElement>(".wire, .wire-active, [data-draw]");
    let i = 0;
    for (const p of paths) {
      let len = 0;
      try {
        len = p.getTotalLength();
      } catch {
        continue;
      }
      if (!len) continue;
      const stagger = Math.min(900, i * 110);
      p.style.setProperty("--draw-len", `${len.toFixed(0)}`);
      p.style.setProperty("--draw-dur", `${Math.round(dur * (0.5 + Math.min(1, len / 600) * 0.5))}ms`);
      p.style.setProperty("--draw-delay", `${stagger}ms`);
      p.classList.add("is-drawn");
      i++;
    }
  }, [motionOK, dur]);

  return (
    <div ref={ref} data-drawin="" data-live={inView && motionOK ? "" : undefined} className={`drawin ${className}`}>
      {children}
    </div>
  );
}
