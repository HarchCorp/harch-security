"use client";

/* Chantier 186 — Parallax: scroll-linked translation for plates, chips and
   floating marks. `speed` in rems of travel across a full viewport pass
   (negative = drifts up). rAF + lerp-settled, passive, dies entirely under
   prefers-reduced-motion (children stay exactly in place — the layout never
   depended on the drift). */

import { useEffect, useRef, type ReactNode, type CSSProperties } from "react";
import { useMotionOK, usePointerFine, lerp, clamp } from "@/components/fx/motion";

type Props = {
  children: ReactNode;
  /** px of travel across a full viewport pass; negative travels up */
  speed?: number;
  /** subtle scale 1 -> 1+0.0N as it crosses; combines with speed */
  zoom?: number;
  className?: string;
  style?: CSSProperties;
  as?: "div" | "span" | "li";
};

export function Parallax({ children, speed = 40, zoom = 0, className = "", style, as: Tag = "div" }: Props) {
  const ref = useRef<HTMLElement | null>(null);
  const motionOK = useMotionOK();
  const fine = usePointerFine();
  const raf = useRef(0);
  const cur = useRef(0);
  const tgt = useRef(0);

  useEffect(() => {
    const el = ref.current;
    if (!el || !motionOK || (speed === 0 && zoom === 0)) return;

    const tick = () => {
      cur.current = lerp(cur.current, tgt.current, 0.12);
      const p = cur.current; // -1 .. 1
      const ty = (p * speed).toFixed(2);
      const sc = zoom ? (1 + Math.abs(p) * zoom) : 0;
      el.style.transform =
        `translate3d(0,${ty}px,0)` + (sc ? ` scale(${sc.toFixed(4)})` : "");
      if (Math.abs(cur.current - tgt.current) > 0.002) {
        raf.current = requestAnimationFrame(tick);
      }
    };

    const measure = () => {
      const r = el.getBoundingClientRect();
      const vh = window.innerHeight;
      // center offset: -1 at bottom edge .. 1 at top edge
      const c = (r.top + r.height / 2 - vh / 2) / (vh / 2 + r.height / 2);
      tgt.current = -clamp(c, -1, 1);
      cancelAnimationFrame(raf.current);
      raf.current = requestAnimationFrame(tick);
    };

    let ticking = false;
    const onScroll = () => {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(() => {
        measure();
        ticking = false;
      });
    };
    measure();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    return () => {
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onScroll);
      cancelAnimationFrame(raf.current);
      el.style.transform = "";
    };
  }, [motionOK, speed, zoom, fine]);

  return (
    <Tag
      // eslint-disable-next-line @typescript-eslint/no-explicit-any
      ref={ref as any}
      data-parallax=""
      className={className}
      style={{ willChange: motionOK ? "transform" : undefined, ...style }}
    >
      {children}
    </Tag>
  );
}
