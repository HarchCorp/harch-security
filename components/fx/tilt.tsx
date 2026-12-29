"use client";

/* Chantier 186 — Tilt: a card in 3D — the plate leans into the pointer
   (max 7°), a hairline glare sweeps with it, and a soft ink wash tracks the
   cursor position as --gx/--gy custom properties (useful for the spotlight
   without the geometry). Desktop only; touch + reduced-motion stay flat. */

import { useEffect, useRef, type ReactNode, type CSSProperties } from "react";
import { useMotionOK, usePointerFine, lerp } from "@/components/fx/motion";

type Props = {
  children: ReactNode;
  /** max degrees */
  max?: number;
  /** add the moving glare sheen */
  glare?: boolean;
  className?: string;
  style?: CSSProperties;
};

export function Tilt({ children, max = 6, glare = true, className = "", style }: Props) {
  const ref = useRef<HTMLDivElement | null>(null);
  const fine = usePointerFine();
  const motionOK = useMotionOK();
  const raf = useRef(0);
  const cur = useRef({ rx: 0, ry: 0 });
  const tgt = useRef({ rx: 0, ry: 0 });

  useEffect(() => {
    const el = ref.current;
    if (!el || !fine || !motionOK) return;

    const tick = () => {
      cur.current.rx = lerp(cur.current.rx, tgt.current.rx, 0.14);
      cur.current.ry = lerp(cur.current.ry, tgt.current.ry, 0.14);
      el.style.setProperty("--rx", `${cur.current.rx.toFixed(3)}deg`);
      el.style.setProperty("--ry", `${cur.current.ry.toFixed(3)}deg`);
      if (Math.abs(cur.current.rx - tgt.current.rx) > 0.02 || Math.abs(cur.current.ry - tgt.current.ry) > 0.02) {
        raf.current = requestAnimationFrame(tick);
      }
    };

    const onMove = (e: PointerEvent) => {
      const r = el.getBoundingClientRect();
      const px = (e.clientX - r.left) / r.width;
      const py = (e.clientY - r.top) / r.height;
      tgt.current = { rx: (0.5 - py) * max * 2, ry: (px - 0.5) * max * 2 };
      el.style.setProperty("--gx", `${(px * 100).toFixed(1)}%`);
      el.style.setProperty("--gy", `${(py * 100).toFixed(1)}%`);
      cancelAnimationFrame(raf.current);
      raf.current = requestAnimationFrame(tick);
    };
    const onLeave = () => {
      tgt.current = { rx: 0, ry: 0 };
      cancelAnimationFrame(raf.current);
      raf.current = requestAnimationFrame(tick);
    };

    el.addEventListener("pointermove", onMove);
    el.addEventListener("pointerleave", onLeave);
    return () => {
      el.removeEventListener("pointermove", onMove);
      el.removeEventListener("pointerleave", onLeave);
      cancelAnimationFrame(raf.current);
    };
  }, [fine, motionOK, max]);

  const live = fine && motionOK;
  return (
    <div
      ref={ref}
      data-tilt=""
      className={`tilt-host ${glare && live ? "tilt-glare" : ""} ${className}`}
      style={{
        ...(live ? ({ "--rx": "0deg", "--ry": "0deg" } as CSSProperties) : {}),
        ...style,
      }}
    >
      {children}
    </div>
  );
}
