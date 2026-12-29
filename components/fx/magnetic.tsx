"use client";

/* Chantier 186 — Magnetic: the element leans toward the cursor when it comes
   near, springs back when it leaves. The house rule: motion is a whisper —
   max 6px of pull on buttons, 10px on big cards. Desktop pointers only;
   touch and reduced-motion get the static element. */

import { useEffect, useRef, type ReactNode } from "react";
import { useMotionOK, usePointerFine, lerp } from "@/components/fx/motion";

type Props = {
  children: ReactNode;
  /** max pull in px */
  strength?: number;
  /** radius beyond the element's edge where the field starts (px) */
  field?: number;
  className?: string;
  /** also scale up slightly while engaged */
  scale?: boolean;
};

export function Magnetic({ children, strength = 6, field = 90, className = "", scale = false }: Props) {
  const ref = useRef<HTMLSpanElement | null>(null);
  const fine = usePointerFine();
  const motionOK = useMotionOK();
  const raf = useRef(0);
  const target = useRef({ x: 0, y: 0 });
  const cur = useRef({ x: 0, y: 0 });

  useEffect(() => {
    const el = ref.current;
    if (!el || !fine || !motionOK) return;

    const tick = () => {
      cur.current.x = lerp(cur.current.x, target.current.x, 0.16);
      cur.current.y = lerp(cur.current.y, target.current.y, 0.16);
      el.style.transform = `translate3d(${cur.current.x.toFixed(2)}px,${cur.current.y.toFixed(2)}px,0)`;
      if (Math.abs(cur.current.x - target.current.x) > 0.05 || Math.abs(cur.current.y - target.current.y) > 0.05) {
        raf.current = requestAnimationFrame(tick);
      } else {
        el.style.transform = target.current.x === 0 && target.current.y === 0 ? "" : el.style.transform;
      }
    };

    const onMove = (e: PointerEvent) => {
      const r = el.getBoundingClientRect();
      const cx = r.left + r.width / 2;
      const cy = r.top + r.height / 2;
      const dx = e.clientX - cx;
      const dy = e.clientY - cy;
      const dist = Math.hypot(dx, dy);
      const reach = Math.max(r.width, r.height) / 2 + field;
      if (dist < reach) {
        const falloff = 1 - dist / reach;
        target.current = { x: (dx / (reach)) * strength * falloff * 2, y: (dy / (reach)) * strength * falloff * 2 };
      } else {
        target.current = { x: 0, y: 0 };
      }
      cancelAnimationFrame(raf.current);
      raf.current = requestAnimationFrame(tick);
    };

    const onLeave = () => {
      target.current = { x: 0, y: 0 };
      cancelAnimationFrame(raf.current);
      raf.current = requestAnimationFrame(tick);
    };

    // the field listens on the element's padded zone, the window handles exit
    el.addEventListener("pointermove", onMove);
    el.addEventListener("pointerleave", onLeave);
    return () => {
      el.removeEventListener("pointermove", onMove);
      el.removeEventListener("pointerleave", onLeave);
      cancelAnimationFrame(raf.current);
      el.style.transform = "";
    };
  }, [fine, motionOK, strength, field]);

  return (
    <span
      ref={ref}
      data-magnetic=""
      className={`inline-block ${scale && fine && motionOK ? "magnetic-scale" : ""} ${className}`}
      style={{ willChange: fine && motionOK ? "transform" : undefined }}
    >
      {children}
    </span>
  );
}
