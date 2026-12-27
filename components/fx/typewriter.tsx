"use client";

/* useTypewriter — the cycling typed line used by consoles and terminals.
   Types a line, holds, wipes, moves to the next. Reduced motion: the first
   line is shown statically. Extracted from the hero console so every mock on
   the site can share one implementation. */

import { useEffect, useRef, useState } from "react";

export function useTypewriter(lines: string[], enabled = true, opts?: { speed?: number; hold?: number }) {
  const [text, setText] = useState(lines[0] ?? "");
  const state = useRef({ line: 0, char: 0, hold: 0 });

  useEffect(() => {
    if (!enabled) {
      state.current = { line: 0, char: 0, hold: 0 };
      setText(lines[0] ?? "");
      return;
    }
    const speed = opts?.speed ?? 34;
    const hold = opts?.hold ?? 90;
    let raf = 0;
    let last = 0;
    const tick = (t: number) => {
      if (t - last > speed) {
        last = t;
        const s = state.current;
        const current = lines[s.line];
        if (s.hold > 0) {
          s.hold -= 1;
          if (s.hold === 0) {
            s.line = (s.line + 1) % lines.length;
            s.char = 0;
            setText("");
          }
        } else if (s.char < current.length) {
          s.char += 1;
          setText(current.slice(0, s.char));
        } else {
          s.hold = hold;
        }
      }
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [enabled, lines, opts?.speed, opts?.hold]);

  return text;
}

/* useMotionOK — shared prefers-reduced-motion probe. */
export function useMotionOK() {
  const [ok, setOk] = useState(true);
  useEffect(() => {
    const mq = window.matchMedia("(prefers-reduced-motion: reduce)");
    setOk(!mq.matches);
    const fn = (e: MediaQueryListEvent) => setOk(!e.matches);
    mq.addEventListener("change", fn);
    return () => mq.removeEventListener("change", fn);
  }, []);
  return ok;
}

/* useInView — chantier 150: a shared intersection probe so ambient
   effects (typewriters, tickers) can pause when their host leaves the
   viewport instead of re-rendering for nobody. Returns false until the
   observer fires, so SSR and first paint stay quiet. */
export function useInView<T extends HTMLElement>(ref: React.RefObject<T | null>, margin = "60px") {
  const [inView, setInView] = useState(false);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const io = new IntersectionObserver((es) => es.forEach((e) => setInView(e.isIntersecting)), {
      rootMargin: margin,
    });
    io.observe(el);
    return () => io.disconnect();
  }, [ref, margin]);
  return inView;
}
