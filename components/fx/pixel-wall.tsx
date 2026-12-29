"use client";

import { useEffect, useRef } from "react";

/* ============================================================================
   PixelWall (chantier 189) — the /government hero canvas.
   The page's argument made physical: a wall with ONE gate. The sessions the
   public sends at a portal walk the wall and pass through the gate — the
   precise cut, never the blanket one.

   The math, on the record:
     — reveal: the wall draws in 8 discrete steps of one ease-out run,
       680ms total, started once by IntersectionObserver;
     — the walk: rAF, delta capped at 0.05s (≈20fps — the retro gate), dots
       queue at the gate and pass in single file; 260 ticks pre-seeded so the
       scene is alive at first paint;
     — ResizeObserver redraws; IO stops the loop off-stage;
     — reduced-motion: one static pre-seeded frame, no loop, no reveal run.
   Illustrative — a metaphor drawn, not a map of any real network.
   ========================================================================== */

export function PixelWall({ className = "" }: { className?: string }) {
  const ref = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const cv = ref.current;
    if (!cv) return;
    const ctx = cv.getContext("2d");
    if (!ctx) return;
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    let raf = 0;
    let running = false;
    let last = 0;
    let w = 0;
    let h = 0;
    let reveal = 0; /* 0..1 — the wall's 8-step draw */
    const DPR = Math.min(2, window.devicePixelRatio || 1);
    const CELL = 4;

    type Dot = { x: number; y: number; y0: number; ty: number; v: number; queued: boolean; trail: { x: number; y: number }[] };
    const dots: Dot[] = [];
    let gateX = 0;

    const resize = () => {
      const r = cv.getBoundingClientRect();
      w = Math.max(200, r.width);
      h = Math.max(140, r.height);
      cv.width = Math.round(w * DPR);
      cv.height = Math.round(h * DPR);
      ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
      gateX = Math.round(w * 0.62);
    };
    resize();
    const ro = typeof ResizeObserver !== "undefined" ? new ResizeObserver(resize) : null;
    ro?.observe(cv);

    /* the wall: a solid strip across the middle with one gate seven cells
       wide, and a single carved meander line on its middle row — the Greek
       key's nod. A wall must read as a wall: solid, one opening, and the
       sessions must read around it — lanes above and below, converging
         only at the gate. */
    const bandTopF = () => Math.floor(h * 0.42 / CELL);
    const bandBotF = () => Math.floor(h * 0.58 / CELL);
    const isWall = (cx: number, cy: number) => {
      const bandTop = bandTopF();
      const bandBot = bandBotF();
      if (cy < bandTop || cy > bandBot) return false;
      const gateCol = Math.floor(gateX / CELL);
      if (cx >= gateCol - 3 && cx <= gateCol + 3) return false; /* the gate */
      const midRow = Math.floor((bandTop + bandBot) / 2);
      if (cy === midRow && (cx + 2) % 9 === 0) return false; /* the meander */
      return true;
    };

    const draw = () => {
      ctx.clearRect(0, 0, w, h);
      /* the wall — revealed in 8 steps: floor(reveal*8)/8 of the columns */
      const steps = Math.floor(reveal * 8) / 8;
      const maxCol = Math.ceil((w / CELL) * steps);
      ctx.fillStyle = "rgba(21,20,18,0.92)";
      for (let cy = 0; cy * CELL < h; cy++) {
        for (let cx = 0; cx < maxCol; cx++) {
          if (isWall(cx, cy)) ctx.fillRect(cx * CELL, cy * CELL, CELL - 1, CELL - 1);
        }
      }
      /* the gate — the argument in three words, under the opening; the
         jambs are drawn hard so the opening reads at any zoom */
      ctx.fillStyle = "rgba(21,20,18,0.55)";
      ctx.font = "9px ui-monospace, monospace";
      ctx.fillText("THE GATE · ONE SESSION AT A TIME", gateX - 86, Math.floor(h * 0.58) + 20);
      ctx.fillStyle = "rgba(21,20,18,0.75)";
      ctx.fillRect(gateX - 15, Math.floor(h * 0.42), 2, Math.floor(h * 0.16));
      ctx.fillRect(gateX + 13, Math.floor(h * 0.42), 2, Math.floor(h * 0.16));
      /* the sessions */
      for (const d of dots) {
        d.trail.forEach((t, i) => {
          const a = ((i + 1) / (d.trail.length + 1)) * 0.3;
          ctx.fillStyle = `rgba(21,20,18,${a})`;
          ctx.fillRect(t.x, t.y, 3, 3);
        });
        ctx.fillStyle = "rgba(21,20,18,0.9)";
        ctx.fillRect(d.x, d.y, 4.5, 4.5);
      }
    };

    const spawn = () => {
      /* sessions arrive in the open lanes — above or below the wall strip —
         never inside it: every dot is visible from its first pixel */
      const above = Math.random() < 0.5;
      const y = above
        ? h * 0.12 + Math.random() * h * 0.22
        : h * 0.66 + Math.random() * h * 0.22;
      const gateY = h * 0.5;
      dots.push({
        x: -4,
        y,
        y0: y,
        ty: gateY + (Math.random() * 16 - 8),
        v: 16 + Math.random() * 10,
        queued: false,
        trail: [],
      });
    };

    const step = (dt: number) => {
      if (Math.random() < dt / 0.5) spawn();
      /* one dot through the gate at a time — the queue is the point */
      let inGate = false;
      for (let i = 0; i < dots.length; i++) {
        const d = dots[i];
        const nearGate = d.x > gateX - 8 && d.x < gateX + 8;
        if (nearGate && inGate) {
          d.queued = true;
        } else {
          d.queued = false;
          if (nearGate) inGate = true;
        }
        if (!d.queued) d.x += d.v * dt;
        /* the funnel, in three phases: open lane (no steering), the cone —
           last 170px before the gate, converge to the queue — then the
           fan-out: past the gate, each session returns to its own lane.
           The trails tell the story: many lanes, one gate, many lanes. */
        if (d.x > gateX + 14) {
          if (Math.abs(d.y0 - d.y) > 0.5) {
            const dy = d.y0 - d.y;
            d.y += Math.max(-30 * dt, Math.min(30 * dt, dy));
          }
        } else if (d.x > gateX - 170) {
          if (Math.abs(d.ty - d.y) > 0.5) {
            const dy = d.ty - d.y;
            d.y += Math.max(-30 * dt, Math.min(30 * dt, dy));
          }
        }
        d.trail.push({ x: d.x, y: d.y });
        if (d.trail.length > 9) d.trail.shift();
      }
      for (let i = dots.length - 1; i >= 0; i--) {
        if (dots[i].x > w + 8) dots.splice(i, 1);
      }
    };

    const loop = (t: number) => {
      if (!running) return;
      const dt = Math.min(0.05, (t - last) / 1000 || 0.016);
      last = t;
      if (reveal < 1) {
        /* 8 steps of one ease-out run, 680ms — the wall arrives as a wall */
        reveal = Math.min(1, reveal + dt / 0.68);
      }
      step(dt);
      draw();
      raf = requestAnimationFrame(loop);
    };

    /* pre-seed: alive at first paint, whatever the visitor's scroll */
    for (let i = 0; i < 260; i++) step(0.05);
    reveal = reduced ? 1 : 0;
    draw();
    if (reduced) return;

    const io = new IntersectionObserver(
      (es) => {
        for (const e of es) {
          if (e.isIntersecting && !running) {
            running = true;
            last = performance.now();
            raf = requestAnimationFrame(loop);
          } else if (!e.isIntersecting && running) {
            running = false;
            cancelAnimationFrame(raf);
          }
        }
      },
      { threshold: 0.15 }
    );
    io.observe(cv);
    return () => {
      io.disconnect();
      ro?.disconnect();
      running = false;
      cancelAnimationFrame(raf);
    };
  }, []);

  return (
    <canvas
      ref={ref}
      className={`h-full w-full [image-rendering:pixelated] ${className}`}
      aria-label="Illustration: a wall with one gate — sessions from the public pass through the gate one at a time"
    />
  );
}
