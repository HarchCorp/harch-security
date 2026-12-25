"use client";

import { useEffect } from "react";

/* Reading progress — the acid bar along the very top of an essay.
   Client component; renders nothing itself, drives one fixed element. */
export function ReadProgress() {
  useEffect(() => {
    const bar = document.getElementById("read-progress");
    if (!bar) return;
    let raf = 0;
    const update = () => {
      const el = document.documentElement;
      const max = el.scrollHeight - window.innerHeight;
      const p = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
      bar.style.transform = `scaleX(${p})`;
    };
    const onScroll = () => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(update);
    };
    update();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    return () => {
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onScroll);
      cancelAnimationFrame(raf);
    };
  }, []);
  return <div id="read-progress" aria-hidden="true" className="read-progress" />;
}
