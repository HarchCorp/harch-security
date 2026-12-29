"use client";

import { Fragment, useEffect, useRef } from "react";

/* chantier 188 — the statement develops like film. One scroll-linked
   variable, --stmt-p ∈ [0,1], is written on the heading — one rAF
   write per frame, zero re-renders, the walk's own pattern. Each word
   i of n then inks on the linear ramp, computed entirely in CSS:

       opacity_i = 0.13 + 0.87 · clamp(0, p·n − i, 1)

   so the sentence reads itself in at the reader's own pace — word 0
   first, word n−1 last, one formula for the whole band. The math
   lives in globals §8; no-JS and reduced-motion keep full ink. */
export function InkHeadline({
  lines,
  className = "",
}: {
  lines: { text: string; className?: string }[];
  className?: string;
}) {
  const ref = useRef<HTMLHeadingElement | null>(null);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      el.style.setProperty("--stmt-p", "1");
      return;
    }
    let raf = 0;
    let queued = false;
    const write = () => {
      queued = false;
      const r = el.getBoundingClientRect();
      const vh = window.innerHeight || 1;
      /* p = 0 while the headline rides below 92% of the viewport,
         p = 1 once it reaches 44% — a comfortable reading arrival */
      const t = (vh * 0.92 - r.top) / (vh * 0.48);
      el.style.setProperty("--stmt-p", Math.min(1, Math.max(0, t)).toFixed(4));
    };
    const onScroll = () => {
      if (queued) return;
      queued = true;
      raf = requestAnimationFrame(write);
    };
    write();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onScroll);
    };
  }, []);

  const words = lines.map((l) => l.text.split(" "));
  const n = words.reduce((acc, w) => acc + w.length, 0);
  let running = -1;

  return (
    <h2 ref={ref} className={className} style={{ "--stmt-n": n } as React.CSSProperties}>
      {lines.map((line, li) => (
        <Fragment key={li}>
          {li > 0 && <br />}
          <span className={line.className}>
            {words[li].map((w, j) => {
              running += 1;
              const i = running;
              return (
                <Fragment key={`${li}-${j}`}>
                  {j > 0 && " "}
                  <span className="stmt-word" style={{ "--i": i } as React.CSSProperties}>
                    {w}
                  </span>
                </Fragment>
              );
            })}
          </span>
        </Fragment>
      ))}
    </h2>
  );
}
