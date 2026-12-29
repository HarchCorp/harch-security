"use client";

/* SignalField — the ambient hero canvas: layered halftone waves drifting
   across the surface, with sparse live cells riding the crest. Night tone:
   white-on-black dither bands (the grayscale answer to the reference's
   pixel ocean). rAF-driven, paused when offscreen or hidden, one static
   frame under reduced motion. */

import { useEffect, useRef } from "react";

type Wave = {
  sp: number; // drift speed, px/s
  wl: number; // wavelength, px
  amp: number; // amplitude, px
  base: number; // baseline as a ratio of height
  a: number; // fill alpha
};

const WAVES: Wave[] = [
  { sp: 9, wl: 560, amp: 22, base: 0.55, a: 0.10 },
  { sp: 17, wl: 380, amp: 30, base: 0.65, a: 0.13 },
  { sp: 29, wl: 260, amp: 26, base: 0.76, a: 0.17 },
];

const CELL = 8;

type Live = { x: number; band: number; v: number; life: number; max: number };

/* gain (chantier 193-d) — alpha multiplier for hosts that need the field
   as texture rather than hero art. The night alphas were tuned for a tall
   hero canvas; on a short band they stack into a near-solid crest strip
   (measured: rgb(170,170,171) behind the CTAs). gain ≤ 0.6 keeps the crest
   cells a dither, never a wash. */
export function SignalField({
  className = "",
  tone = "paper",
  gain = 1,
}: {
  className?: string;
  tone?: "paper" | "night";
  gain?: number;
}) {
  const night = tone === "night";
  const waveInk = night ? "255,255,255" : "26,24,21";
  const liveInk = night ? "255,255,255" : "181,224,46";
  const aScale = (night ? 2.2 : 1) * gain;
  const ref = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const cvs = ref.current;
    if (!cvs) return;
    const ctx = cvs.getContext("2d");
    if (!ctx) return;

    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const dpr = Math.min(2, window.devicePixelRatio || 1);
    let W = 0;
    let H = 0;
    let raf = 0;
    let last = 0;
    let alive = true;
    const live: Live[] = [];

    const crestY = (w: Wave, x: number, t: number) => {
      const ph = ((x + t * w.sp) / w.wl) * Math.PI * 2;
      return H * w.base + Math.sin(ph) * w.amp + Math.sin(ph * 2.6 + 1.7) * w.amp * 0.32;
    };

    const spawnLive = (t: number) => {
      if (live.length >= 22 || Math.random() > 0.05) return;
      const band = Math.floor(Math.random() * WAVES.length);
      live.push({
        x: Math.random() * W,
        band,
        v: WAVES[band].sp * (2.2 + Math.random() * 1.4),
        life: t,
        max: 3200 + Math.random() * 2600,
      });
    };

    const draw = (t: number) => {
      ctx.clearRect(0, 0, W, H);

      // 1 — translucent wave bodies (stacked sine areas)
      for (const w of WAVES) {
        ctx.beginPath();
        ctx.moveTo(0, H);
        for (let x = 0; x <= W; x += 8) ctx.lineTo(x, crestY(w, x, t));
        ctx.lineTo(W, H);
        ctx.closePath();
        ctx.fillStyle = `rgba(${waveInk},${w.a * aScale})`;
        ctx.fill();
      }

      // 2 — halftone crest cells (the printed texture)
      for (const w of WAVES) {
        const step = CELL * 2;
        for (let x = 0; x <= W; x += step) {
          const y = crestY(w, x, t);
          const qy = Math.round(y / CELL) * CELL;
          ctx.fillStyle = `rgba(${waveInk},${w.a * 3.2 * aScale})`;
          ctx.fillRect(x, qy, CELL - 2, CELL - 2);
        }
      }

      // 3 — sparse live cells riding the crests (the accent on night)
      for (let i = live.length - 1; i >= 0; i--) {
        const p = live[i];
        const age = t - p.life;
        if (age > p.max || p.x > W + 20) {
          live.splice(i, 1);
          continue;
        }
        const w = WAVES[p.band];
        const fade = Math.sin((age / p.max) * Math.PI); // in → out
        const y = crestY(w, p.x, t) - CELL / 2;
        ctx.fillStyle = `rgba(${liveInk},${Math.min(1, ((night ? 0.3 : 0.34) + fade * 0.52) * Math.max(gain, 0.4))});`;
        ctx.fillRect(p.x, y, CELL - 2, CELL - 2);
        // small tail
        ctx.fillStyle = `rgba(${liveInk},${Math.min(1, (0.1 + fade * 0.18) * Math.max(gain, 0.4))});`;
        ctx.fillRect(p.x - CELL, y + 1, CELL - 3, CELL - 4);
        p.x += (p.v * 16) / 1000;
      }
      if (!reduce) spawnLive(t);
    };

    const resize = () => {
      const rect = cvs.parentElement?.getBoundingClientRect();
      if (!rect) return;
      W = rect.width;
      H = rect.height;
      cvs.width = Math.round(W * dpr);
      cvs.height = Math.round(H * dpr);
      cvs.style.width = `${W}px`;
      cvs.style.height = `${H}px`;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      draw(0);
    };

    const loop = (t: number) => {
      if (!alive) return;
      if (t - last > 33) {
        last = t;
        draw(t);
      }
      raf = requestAnimationFrame(loop);
    };
    /* chantier 150 — the loop is scheduled only while the field is on
       screen and the tab is front; offscreen it stops consuming frames
       entirely (the old loop kept waking the CPU ~60×/s to skip work). */
    const arm = () => {
      if (!alive || raf) return;
      raf = requestAnimationFrame(loop);
    };
    const disarm = () => {
      cancelAnimationFrame(raf);
      raf = 0;
    };

    resize();
    const ro = new ResizeObserver(resize);
    if (cvs.parentElement) ro.observe(cvs.parentElement);

    if (reduce) {
      return () => {
        alive = false;
        ro.disconnect();
      };
    }
    let onScreen = true;
    let docFront = !document.hidden;
    const io = new IntersectionObserver((es) => {
      es.forEach((e) => {
        onScreen = e.isIntersecting;
        onScreen && docFront ? arm() : disarm();
      });
    });
    io.observe(cvs);
    const onVis = () => {
      docFront = !document.hidden;
      onScreen && docFront ? arm() : disarm();
    };
    document.addEventListener("visibilitychange", onVis);
    arm();
    return () => {
      alive = false;
      disarm();
      ro.disconnect();
      io.disconnect();
      document.removeEventListener("visibilitychange", onVis);
    };
  }, []);

  return (
    <canvas
      ref={ref}
      aria-hidden="true"
      className={`pointer-events-none absolute inset-0 h-full w-full ${className}`}
    />
  );
}
