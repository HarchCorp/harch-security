"use client";

/* ScatterField — the dot-matrix scatter canvas (chantier 129). Harch's answer
   to the reference's particle CTA fields: a seeded field of ink squares with
   a drifting acid minority, denser toward one corner. Paper or night host.
   rAF; pauses offscreen/hidden; reduced-motion renders one static frame. */

import { useEffect, useRef } from "react";
import { useMotionOK } from "@/components/fx/typewriter";

type Dot = { x: number; y: number; s: number; a: number; acid: boolean; vx: number; vy: number; ph: number };

export function ScatterField({
  tone = "paper",
  density = 1,
  className = "",
}: {
  tone?: "paper" | "night";
  density?: number;
  className?: string;
}) {
  const ref = useRef<HTMLCanvasElement | null>(null);
  const motionOK = useMotionOK();

  useEffect(() => {
    const cvs = ref.current;
    if (!cvs) return;
    const ctx = cvs.getContext("2d");
    if (!ctx) return;

    let raf = 0;
    let running = false;
    let dots: Dot[] = [];
    let w = 0;
    let h = 0;

    const seed = (i: number) => {
      // deterministic pseudo-random so SSR/CSR agree on nothing visible anyway
      const r = (n: number) => ((Math.sin(i * 127.1 + n * 311.7) * 43758.5453) % 1 + 1) % 1;
      const x = r(1) * w;
      // density gradient: more dots toward the bottom (paper) / upper-right (night)
      const bias = tone === "paper" ? Math.pow(r(2), 0.62) : Math.pow(r(2), 0.62);
      const y = tone === "paper" ? h * (0.25 + 0.75 * bias) : h * (1 - 0.8 * bias);
      return {
        x, y,
        s: r(3) < 0.86 ? 2 : 3,
        a: 0.14 + r(4) * 0.5,
        acid: r(5) < 0.055,
        vx: (r(6) - 0.5) * 0.16,
        vy: (r(7) - 0.5) * 0.11,
        ph: r(8) * Math.PI * 2,
      } as Dot;
    };

    const layout = () => {
      const rect = cvs.getBoundingClientRect();
      const dpr = Math.min(2, window.devicePixelRatio || 1);
      w = Math.max(1, Math.round(rect.width));
      h = Math.max(1, Math.round(rect.height));
      cvs.width = w * dpr;
      cvs.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const n = Math.round((w * h) / 4200 * density);
      dots = Array.from({ length: n }, (_, i) => seed(i));
    };

    const draw = (t: number) => {
      ctx.clearRect(0, 0, w, h);
      for (const d of dots) {
        if (motionOK) {
          d.x += d.vx;
          d.y += d.vy;
          if (d.x < -4) d.x = w + 4; else if (d.x > w + 4) d.x = -4;
          if (d.y < -4) d.y = h + 4; else if (d.y > h + 4) d.y = -4;
        }
        const flick = motionOK ? 0.75 + 0.25 * Math.sin(t / 1400 + d.ph) : 1;
        ctx.globalAlpha = d.a * flick;
        ctx.fillStyle = d.acid
          ? tone === "paper" ? "#101014" : "#ffffff"
          : tone === "paper" ? "#3f3f46" : "#a1a1aa";
        ctx.fillRect(d.x, d.y, d.s, d.s);
      }
      ctx.globalAlpha = 1;
    };

    const loop = (t: number) => {
      if (!running) return;
      draw(t);
      raf = requestAnimationFrame(loop);
    };
    let inView = false; /* set by the observer below — never guessed */

    layout();
    if (motionOK) {
      const io = new IntersectionObserver(
        (es) =>
          es.forEach((e) => {
            inView = e.isIntersecting;
            if (e.isIntersecting && !running) {
              running = true;
              raf = requestAnimationFrame(loop);
            } else if (!e.isIntersecting && running) {
              running = false;
              cancelAnimationFrame(raf);
            }
          }),
        { threshold: 0.05 }
      );
      io.observe(cvs);
      const onVis = () => {
        /* chantier 150 — pause hidden, resume on return only if the field
           is on screen (the old handler froze forever after one switch) */
        if (document.hidden) {
          if (running) {
            running = false;
            cancelAnimationFrame(raf);
          }
        } else if (inView && !running) {
          running = true;
          raf = requestAnimationFrame(loop);
        }
      };
      document.addEventListener("visibilitychange", onVis);
      const ro = new ResizeObserver(() => layout());
      ro.observe(cvs);
      draw(0);
      return () => {
        io.disconnect();
        ro.disconnect();
        document.removeEventListener("visibilitychange", onVis);
        cancelAnimationFrame(raf);
      };
    }
    draw(0); // static frame
    const ro = new ResizeObserver(() => {
      layout();
      draw(0);
    });
    ro.observe(cvs);
    return () => ro.disconnect();
  }, [tone, density, motionOK]);

  return (
    <canvas
      ref={ref}
      aria-hidden="true"
      className={`pointer-events-none absolute inset-0 h-full w-full ${className}`}
    />
  );
}
