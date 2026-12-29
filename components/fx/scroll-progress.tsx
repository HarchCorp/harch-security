"use client";

/* Chantier 186 — ScrollProgress: the 2px ink rail that rides the top of the
   viewport and fills as you read. Page-level, one rAF, passive, gone under
   reduced-motion (stays empty, costless). */

import { useEffect, useRef } from "react";

export function ScrollProgress() {
  const hostRef = useRef<HTMLDivElement | null>(null);
  const barRef = useRef<HTMLDivElement | null>(null);
  useEffect(() => {
    const bar = barRef.current;
    if (!bar) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    let ticking = false;
    const on = () => {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(() => {
        const max = document.documentElement.scrollHeight - window.innerHeight;
        const p = max > 0 ? window.scrollY / max : 0;
        bar.style.transform = `scaleX(${p})`;
        ticking = false;
      });
    };
    on();
    window.addEventListener("scroll", on, { passive: true });
    window.addEventListener("resize", on);
    return () => {
      window.removeEventListener("scroll", on);
      window.removeEventListener("resize", on);
    };
  }, []);
  return (
    <div className="scroll-progress" aria-hidden="true" ref={hostRef}>
      <div className="scroll-progress-bar" ref={barRef} />
    </div>
  );
}
