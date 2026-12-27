"use client";

/* HeroCanvas — chantier 140: the reference's solutions-subpage hero art,
   decoded from the live route family: a split hero whose right panel is a
   live <canvas> (~800×310) that STEPS — not loops at 60fps — a slow
   scene advancing every few seconds (on /solutions/cloud, ~270 pixels
   inside a 26×26 region changed over 7s). Harch's grayscale translation:
   an isometric route field — nodes on a grid, the walking path lighting
   hop by hop, cells drifting — advancing on a 2.4s step timer.
   Chantier 150 — the canvas now practices what the reference preached:
   redraws are sampled at ~12fps (the drift is slow, the steps are slower),
   and the loop hard-stops offscreen or on hidden tabs. Reduced motion
   renders one static frame. */

import { useEffect, useRef } from "react";

const NODES: { x: number; y: number; label?: string }[] = [
  { x: 0.08, y: 0.72 },
  { x: 0.22, y: 0.38, label: "edge" },
  { x: 0.36, y: 0.62 },
  { x: 0.5, y: 0.3, label: "api" },
  { x: 0.64, y: 0.58 },
  { x: 0.78, y: 0.36, label: "role" },
  { x: 0.92, y: 0.6 },
];

export function HeroCanvas({ height = 310 }: { height?: number }) {
  const ref = useRef<HTMLCanvasElement | null>(null);
  useEffect(() => {
    const cv = ref.current;
    if (!cv) return;
    const parent = cv.parentElement;
    if (!parent) return;
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    let W = 0, H = 0, raf = 0, step = 0, last = 0;
    let running = false;
    let inView = true;
    let docVisible = !document.hidden;
    const ctx = cv.getContext("2d", { alpha: true });
    if (!ctx) return;

    const size = () => {
      W = parent.clientWidth;
      H = parent.clientHeight;
      cv.width = Math.max(1, Math.round(W * dpr));
      cv.height = Math.max(1, Math.round(H * dpr));
      cv.style.width = "100%";
      cv.style.height = "100%";
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      draw();
    };

    const draw = (t?: number) => {
      if (!ctx || W < 2 || H < 2) return;
      const time = t ?? performance.now() / 1000;
      ctx.clearRect(0, 0, W, H);

      /* the field's dot grid — engineering paper */
      ctx.fillStyle = "rgba(16,16,20,0.16)";
      for (let gx = 14; gx < W; gx += 22) {
        for (let gy = 14; gy < H; gy += 22) {
          ctx.fillRect(gx - 0.8, gy - 0.8, 1.6, 1.6);
        }
      }

      /* the route — hops light one at a time as the step advances */
      const lit = step % (NODES.length + 2);
      for (let i = 0; i < NODES.length - 1; i++) {
        const a = NODES[i], b = NODES[i + 1];
        const on = i < lit;
        ctx.strokeStyle = on ? "rgba(16,16,20,0.85)" : "rgba(16,16,20,0.22)";
        ctx.lineWidth = on ? 1.6 : 1;
        ctx.setLineDash(on ? [] : [3, 4]);
        ctx.beginPath();
        ctx.moveTo(a.x * W, a.y * H);
        /* a stepped elbow — the pixel route grammar */
        ctx.lineTo(b.x * W, a.y * H);
        ctx.lineTo(b.x * W, b.y * H);
        ctx.stroke();
      }
      ctx.setLineDash([]);

      /* the nodes — squares, the lit one carrying its halo */
      NODES.forEach((n, i) => {
        const on = i <= lit;
        const x = n.x * W, y = n.y * H;
        if (i === lit) {
          ctx.fillStyle = "rgba(16,16,20,0.14)";
          ctx.fillRect(x - 13, y - 13, 26, 26);
        }
        ctx.fillStyle = on ? "#101014" : "rgba(16,16,20,0.4)";
        ctx.fillRect(x - 6, y - 6, 12, 12);
        if (n.label && on) {
          ctx.fillStyle = "rgba(61,63,74,0.9)";
          ctx.font = "9px ui-monospace, monospace";
          ctx.fillText(n.label.toUpperCase(), x + 10, y + 3);
        }
      });

      /* the drift — a slow wave of cells rising through the field */
      for (let i = 0; i < 14; i++) {
        const px = ((i * 97) % 100) / 100 * W;
        const py = H - ((time * 6 + i * 53) % (H + 40));
        ctx.fillStyle = `rgba(16,16,20,${0.1 + (i % 3) * 0.06})`;
        ctx.fillRect(px, py, 3, 3);
      }

      /* the stepping timer — the scene advances on its own clock,
         like the reference's canvas (a step, not a swarm) */
      if (time - last > 2.4) {
        last = time;
        step = (step + 1) % (NODES.length + 2);
      }
    };

    /* ~12fps — the drift rises 6px/s; 83ms samples move it half a pixel.
       The eye cannot ask for more on a scene this still. Chantier 150 r2:
       the scene also parks while the page scrolls (the same yield rule as
       the pixel field). */
    let lastDraw = 0;
    let scrolling = false;
    let scrollArm = 0;
    const loop = (t: number) => {
      if (!running) return;
      if (t - lastDraw >= 83) {
        lastDraw = t;
        draw(t / 1000);
      }
      raf = requestAnimationFrame(loop);
    };
    const arm = () => {
      if (reduced || running || !inView || !docVisible || scrolling) return;
      running = true;
      raf = requestAnimationFrame(loop);
    };
    const disarm = () => {
      running = false;
      cancelAnimationFrame(raf);
    };
    const onScroll = () => {
      scrolling = true;
      disarm();
      window.clearTimeout(scrollArm);
      scrollArm = window.setTimeout(() => {
        scrolling = false;
        arm();
      }, 160);
    };

    size();
    const ro = new ResizeObserver(size);
    ro.observe(parent);

    if (reduced) {
      draw(0);
      return () => ro.disconnect();
    }
    const io = new IntersectionObserver(
      (es) => es.forEach((e) => { inView = e.isIntersecting; inView ? arm() : disarm(); }),
      { rootMargin: "60px" }
    );
    io.observe(cv);
    const onVis = () => {
      docVisible = !document.hidden;
      docVisible ? arm() : disarm();
    };
    document.addEventListener("visibilitychange", onVis);
    window.addEventListener("scroll", onScroll, { passive: true });
    arm();
    return () => {
      disarm();
      window.clearTimeout(scrollArm);
      ro.disconnect();
      io.disconnect();
      document.removeEventListener("visibilitychange", onVis);
      window.removeEventListener("scroll", onScroll);
    };
  }, [height]);

  return (
    <canvas
      ref={ref}
      aria-hidden="true"
      className="pointer-events-none absolute inset-0 h-full w-full"
    />
  );
}
