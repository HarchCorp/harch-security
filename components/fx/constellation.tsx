"use client";

/* Chantier 186 — Constellation: the interactive field. A canvas of ink dots
   on paper (or cream dots on night) that link into a lattice and lean away
   from the cursor — the estate metaphor, alive. DPR-aware, pauses when the
   section leaves the viewport (IntersectionObserver), 42 nodes max, 60fps
   with distance-capped pair checks. Reduced-motion: a single static frame. */

import { useEffect, useRef } from "react";
import { useMotionOK } from "@/components/fx/motion";

export function Constellation({
  height = 340,
  density = 26,
  tone = "paper",
  className = "",
  linkDist = 130,
}: {
  height?: number;
  density?: number;
  tone?: "paper" | "night";
  className?: string;
  linkDist?: number;
}) {
  const ref = useRef<HTMLCanvasElement | null>(null);
  const motionOK = useMotionOK();

  useEffect(() => {
    const cvs = ref.current;
    if (!cvs) return;
    const ctx = cvs.getContext("2d");
    if (!ctx) return;

    let W = 0;
    let H = 0;
    let dpr = 1;
    const mouse = { x: -9999, y: -9999 };

    type N = { x: number; y: number; vx: number; vy: number; r: number };
    let nodes: N[] = [];

    const resize = () => {
      const rect = cvs.getBoundingClientRect();
      dpr = Math.min(2, window.devicePixelRatio || 1);
      W = rect.width;
      H = rect.height;
      cvs.width = Math.max(1, Math.round(W * dpr));
      cvs.height = Math.max(1, Math.round(H * dpr));
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const count = Math.max(14, Math.min(46, Math.round((W * H) / (1000 * (46 - density) + 4000))));
      nodes = Array.from({ length: count }, () => ({
        x: Math.random() * W,
        y: Math.random() * H,
        vx: (Math.random() - 0.5) * 0.16,
        vy: (Math.random() - 0.5) * 0.16,
        r: 1.2 + Math.random() * 1.6,
      }));
      if (!motionOK) drawFrame();
    };

    const dot = tone === "night" ? "rgba(239,238,233,0.85)" : "rgba(26,24,23,0.8)";
    const link = tone === "night" ? "239,238,233" : "26,24,23";

    const drawFrame = () => {
      ctx.clearRect(0, 0, W, H);
      // links
      for (let i = 0; i < nodes.length; i++) {
        const a = nodes[i];
        for (let j = i + 1; j < nodes.length; j++) {
          const b = nodes[j];
          const dx = a.x - b.x;
          const dy = a.y - b.y;
          const d = Math.hypot(dx, dy);
          if (d < linkDist) {
            const o = (1 - d / linkDist) * 0.28;
            ctx.strokeStyle = `rgba(${link},${o.toFixed(3)})`;
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.moveTo(a.x, a.y);
            ctx.lineTo(b.x, b.y);
            ctx.stroke();
          }
        }
      }
      // nodes
      for (const n of nodes) {
        // cursor repulsion
        const dx = n.x - mouse.x;
        const dy = n.y - mouse.y;
        const d = Math.hypot(dx, dy);
        if (d < 120 && d > 0.01) {
          const f = (1 - d / 120) * 0.5;
          n.x += (dx / d) * f;
          n.y += (dy / d) * f;
        }
        ctx.fillStyle = dot;
        ctx.beginPath();
        ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
        ctx.fill();
      }
    };

    let raf = 0;
    let visible = true;
    const step = () => {
      if (!visible) return;
      for (const n of nodes) {
        n.x += n.vx;
        n.y += n.vy;
        if (n.x < 4 || n.x > W - 4) n.vx *= -1;
        if (n.y < 4 || n.y > H - 4) n.vy *= -1;
        n.x = Math.max(2, Math.min(W - 2, n.x));
        n.y = Math.max(2, Math.min(H - 2, n.y));
      }
      drawFrame();
      raf = requestAnimationFrame(step);
    };

    const onMove = (e: PointerEvent) => {
      const r = cvs.getBoundingClientRect();
      mouse.x = e.clientX - r.left;
      mouse.y = e.clientY - r.top;
    };
    const onLeave = () => {
      mouse.x = -9999;
      mouse.y = -9999;
    };

    resize();
    const ro = typeof ResizeObserver !== "undefined" ? new ResizeObserver(resize) : null;
    ro?.observe(cvs);
    const io = typeof IntersectionObserver !== "undefined" ? new IntersectionObserver((es) => {
      for (const e of es) {
        visible = e.isIntersecting;
        if (visible && motionOK) {
          cancelAnimationFrame(raf);
          raf = requestAnimationFrame(step);
        }
      }
    }) : null;
    io?.observe(cvs);

    if (motionOK) {
      raf = requestAnimationFrame(step);
      cvs.addEventListener("pointermove", onMove, { passive: true });
      cvs.addEventListener("pointerleave", onLeave, { passive: true });
    } else {
      drawFrame();
    }

    return () => {
      cancelAnimationFrame(raf);
      ro?.disconnect();
      io?.disconnect();
      cvs.removeEventListener("pointermove", onMove);
      cvs.removeEventListener("pointerleave", onLeave);
    };
  }, [motionOK, density, tone, linkDist]);

  return (
    <canvas
      ref={ref}
      data-constellation=""
      className={`constellation ${className}`}
      style={{ height: height ?? "100%", width: "100%" }}
      aria-hidden="true"
    />
  );
}
