"use client";

/* ScrambleText — a label that resolves from mechanical glyphs on hover or on
   first view. Harch's glyph set is ASCII mechanical (+-·:%/#), set in the mono
   face. The resolved label stays in the accessibility tree; the scramble layer
   is aria-hidden. Reduced motion: no scramble, plain label. */

import { useEffect, useRef, useState } from "react";

const GLYPHS = "+-·:%/#*+=-·";

type Props = {
  text: string;
  className?: string;
  /** when to play: on parent hover/focus, once in view, or both */
  trigger?: "hover" | "view" | "view+hover";
  duration?: number;
};

export function Scramble({ text, className = "", trigger = "hover", duration = 340 }: Props) {
  const [display, setDisplay] = useState(text);
  const [play, setPlay] = useState(false);
  const timer = useRef<ReturnType<typeof setInterval> | null>(null);
  const hostRef = useRef<HTMLSpanElement | null>(null);

  /* find the closest interactive host (a/button) for hover triggers */
  useEffect(() => {
    const host = hostRef.current?.closest("a,button,[data-fx-host]");
    if (!host) return;
    const on = () => setPlay(true);
    host.addEventListener("pointerenter", on);
    host.addEventListener("focusvisible", on);
    host.addEventListener("focusin", on);
    return () => {
      host.removeEventListener("pointerenter", on);
      host.removeEventListener("focusvisible", on);
      host.removeEventListener("focusin", on);
    };
  }, []);

  /* view trigger */
  useEffect(() => {
    if (trigger === "hover" || play) return;
    const el = hostRef.current;
    if (!el || typeof IntersectionObserver === "undefined") return;
    const io = new IntersectionObserver(
      (entries) => {
        for (const e of entries) if (e.isIntersecting) {
          setPlay(true);
          io.disconnect();
        }
      },
      { threshold: 1, rootMargin: "0px 0px -8% 0px" }
    );
    io.observe(el);
    return () => io.disconnect();
  }, [trigger, play]);

  /* the scramble run */
  useEffect(() => {
    if (!play) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      setDisplay(text);
      return;
    }
    const start = performance.now();
    const run = () => {
      const t = Math.min(1, (performance.now() - start) / duration);
      const solved = Math.floor(t * text.length);
      let out = "";
      for (let i = 0; i < text.length; i++) {
        const ch = text[i];
        if (ch === " ") { out += " "; continue; }
        if (i < solved || t >= 1) out += ch;
        else out += GLYPHS[(i * 7 + Math.floor(performance.now() / 40)) % GLYPHS.length];
      }
      setDisplay(out);
      if (t < 1) timer.current = setTimeout(run, 34);
    };
    run();
    return () => {
      if (timer.current) clearTimeout(timer.current);
    };
  }, [play, text, duration]);

  /* hover triggers replay whenever the play state is already consumed */
  useEffect(() => {
    if (trigger === "view") return;
    const host = hostRef.current?.closest("a,button,[data-fx-host]");
    if (!host) return;
    const reset = () => {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      setDisplay(text);
      setTimeout(() => setPlay(false), 120);
      setTimeout(() => setPlay(true), 240);
    };
    host.addEventListener("pointerenter", reset);
    return () => host.removeEventListener("pointerenter", reset);
  }, [trigger, text]);

  return (
    <span ref={hostRef} className={className}>
      <span className="sr-only">{text}</span>
      <span aria-hidden="true">{display}</span>
    </span>
  );
}
