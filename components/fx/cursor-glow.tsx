"use client";

/* Chantier 186 — CursorGlow: the page-level pointer companion — a soft warm
   halo (240px, 8% ink) that follows with lerp lag under the reading cursor.
   Desktop pointers only; it sits behind everything (z-0, pointer-events
   none) and is invisible on touch and under reduced-motion. */

import { useEffect, useRef } from "react";
import { useMotionOK, usePointerFine, lerp } from "@/components/fx/motion";

export function CursorGlow() {
  const ref = useRef<HTMLDivElement | null>(null);
  const fine = usePointerFine();
  const motionOK = useMotionOK();

  useEffect(() => {
    const el = ref.current;
    if (!el || !fine || !motionOK) return;
    let raf = 0;
    const tgt = { x: -400, y: -400 };
    const cur = { x: -400, y: -400 };
    const tick = () => {
      cur.x = lerp(cur.x, tgt.x, 0.09);
      cur.y = lerp(cur.y, tgt.y, 0.09);
      el.style.transform = `translate3d(${(cur.x - 120).toFixed(1)}px,${(cur.y - 120).toFixed(1)}px,0)`;
      raf = requestAnimationFrame(tick);
    };
    const onMove = (e: PointerEvent) => {
      tgt.x = e.clientX;
      tgt.y = e.clientY;
      el.style.opacity = "1";
    };
    window.addEventListener("pointermove", onMove, { passive: true });
    raf = requestAnimationFrame(tick);
    return () => {
      window.removeEventListener("pointermove", onMove);
      cancelAnimationFrame(raf);
    };
  }, [fine, motionOK]);

  if (!fine || !motionOK) return null;
  return <div ref={ref} className="cursor-glow" aria-hidden="true" style={{ position: "fixed", inset: "0 auto auto 0" }} />;
}
