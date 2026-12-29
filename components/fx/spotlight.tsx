"use client";

/* Chantier 186 — SpotlightCard: the card grid gets a field — each card
   carries a warm radial highlight that tracks the cursor (--mx/--my), plus
   a hairline that brightens where you point. Pure CSS variables; the JS is
   one passive pointermove per grid, delegated. Touch: a slow ambient pulse
   instead. Reduced-motion: static. */

import { useEffect, useRef, type ReactNode, type CSSProperties } from "react";
import { useMotionOK, usePointerFine } from "@/components/fx/motion";

export function SpotlightGrid({ children, className = "" }: { children: ReactNode; className?: string }) {
  const ref = useRef<HTMLDivElement | null>(null);
  const fine = usePointerFine();
  const motionOK = useMotionOK();

  useEffect(() => {
    const grid = ref.current;
    if (!grid || !fine || !motionOK) return;
    const onMove = (e: PointerEvent) => {
      const card = (e.target as HTMLElement).closest?.("[data-spot]");
      if (!card) return;
      const r = (card as HTMLElement).getBoundingClientRect();
      (card as HTMLElement).style.setProperty("--mx", `${((e.clientX - r.left) / r.width) * 100}%`);
      (card as HTMLElement).style.setProperty("--my", `${((e.clientY - r.top) / r.height) * 100}%`);
    };
    grid.addEventListener("pointermove", onMove, { passive: true });
    return () => grid.removeEventListener("pointermove", onMove);
  }, [fine, motionOK]);

  return (
    <div ref={ref} data-spotlight className={`spot-grid ${fine && motionOK ? "spot-live" : ""} ${className}`}>
      {children}
    </div>
  );
}

export function SpotCard({
  children,
  className = "",
  style,
}: {
  children: ReactNode;
  className?: string;
  style?: CSSProperties;
}) {
  return (
    <div data-spot="" className={`spot-card ${className}`} style={style}>
      {children}
    </div>
  );
}
