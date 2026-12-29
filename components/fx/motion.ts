"use client";

/* Chantier 186 — the living layer's shared motion core.
   Small, dependency-free hooks every fx primitive shares:
   · useMotionOK   — prefers-reduced-motion gate (SSR-safe: false until mount)
   · useInViewOnce — one-shot IntersectionObserver with fallback scroll check
   · usePointerFine— pointer:fine only (magnetic/tilt die politely on touch)
   · useScrollY    — rAF-throttled scroll position
   · lerp / clamp  — the math of settling
   Everything is passive, cleaned up, and reduced-motion aware. */

import { useEffect, useRef, useState } from "react";

export { useMotionOK } from "@/components/fx/typewriter";

/* ------------------------------------------------------------- the math -- */
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const clamp = (v: number, min = 0, max = 1) => Math.min(max, Math.max(min, v));
export const easeOutExpo = (t: number) => (t >= 1 ? 1 : 1 - Math.pow(2, -10 * t));
export const easeOutQuint = (t: number) => 1 - Math.pow(1 - t, 5);

/* -------------------------------------------------------------- pointer -- */
export function usePointerFine(): boolean {
  const [fine, setFine] = useState(false);
  useEffect(() => {
    const mq = window.matchMedia("(pointer: fine)");
    const set = () => setFine(mq.matches);
    set();
    mq.addEventListener("change", set);
    return () => mq.removeEventListener("change", set);
  }, []);
  return fine;
}

/* ----------------------------------------------------------- in view once */
export function useInViewOnce<T extends HTMLElement>(
  ref: React.RefObject<T | null>,
  opts?: { threshold?: number; margin?: string }
): boolean {
  const [inView, setInView] = useState(false);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    if (typeof IntersectionObserver === "undefined") {
      setInView(true);
      return;
    }
    const io = new IntersectionObserver(
      (es) => {
        for (const e of es) {
          if (e.isIntersecting) {
            setInView(true);
            io.disconnect();
          }
        }
      },
      { threshold: opts?.threshold ?? 0.18, rootMargin: opts?.margin ?? "0px 0px -8% 0px" }
    );
    io.observe(el);
    return () => io.disconnect();
  }, [ref, opts?.threshold, opts?.margin]);
  return inView;
}

/* ------------------------------------------------------------ scroll y --- */
export function useScrollY(): number {
  const [y, setY] = useState(0);
  useEffect(() => {
    let ticking = false;
    const on = () => {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(() => {
        setY(window.scrollY);
        ticking = false;
      });
    };
    on();
    window.addEventListener("scroll", on, { passive: true });
    return () => window.removeEventListener("scroll", on);
  }, []);
  return y;
}

/* ------------------------------------------------- element scroll ratio -- */
/* Returns a 0..1 progress for an element traveling through the viewport:
   0 when its top hits the bottom edge, 1 when its bottom hits the top.
   rAF-throttled, passive, SSR-safe (0 until mount). */
export function useScrollProgress<T extends HTMLElement>(
  ref: React.RefObject<T | null>,
  span: "cover" | "tuck" = "cover"
): number {
  const [p, setP] = useState(0);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    let ticking = false;
    const measure = () => {
      const r = el.getBoundingClientRect();
      const vh = window.innerHeight;
      let t: number;
      if (span === "cover") t = 1 - (r.top + r.height) / (vh + r.height);
      else t = 1 - (r.top + r.height * 0.5) / vh;
      setP(clamp(t));
    };
    const on = () => {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(() => {
        measure();
        ticking = false;
      });
    };
    measure();
    window.addEventListener("scroll", on, { passive: true });
    window.addEventListener("resize", on);
    return () => {
      window.removeEventListener("scroll", on);
      window.removeEventListener("resize", on);
    };
  }, [ref, span]);
  return p;
}
