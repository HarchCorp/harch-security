"use client";

/* The pixel field — the reference's animated halftone mosaic translated to
   grayscale. A grid of dots whose brightness rides slow sine waves, with a
   diagonal beam sweeping across the field. Two variants:
   - hero:  fills the hero section (waves + travelling beam)
   - band:  the announcement bar's flanking wave strips (440x40)

   Chantier 150 — the field is redraw on a budget: the animation is slow
   sines, so the loop samples at ~30fps (visually identical, half the work),
   hard-stops when the canvas is offscreen (IntersectionObserver), hidden
   (visibilitychange) or zero-sized, and paints through a quantized alpha
   LUT instead of building an rgba string per cell — thousands of string
   allocations per frame removed. Reduced motion renders a single frame. */

import { useEffect, useRef } from "react";

type Props = {
  variant?: "hero" | "band";
  className?: string;
  /** beam angle in degrees — the diagonal the beam travels along */
  beamDeg?: number;
  /** dot color — light ink on night fields, dark ink on the light band */
  ink?: string;
  /** chantier 180 v2 — the faint code-glyph fragments. On hero pages
      whose field is exposed (the stack hubs), the audit read them as
      "illegible ghosted labels / broken rendering" — pass false to
      keep the field pure. The home keeps its sprinkle (it sits behind
      the dense console, never flagged). */
  glyphs?: boolean;
};

/* the alpha LUT — alphas quantized to 0.02 steps, one fillStyle string per
   step. 0.75 cap → 38 strings. */
const ALPHA_STEP = 0.02;
const ALPHA_MAX = 0.76;

function buildLut(r: number, g: number, b: number): string[] {
  const lut: string[] = [];
  for (let a = 0; a <= ALPHA_MAX; a += ALPHA_STEP) {
    lut.push(`rgba(${r},${g},${b},${a.toFixed(2)})`);
  }
  return lut;
}

export function PixelField({ variant = "hero", className = "", beamDeg = 24, ink = "#f1f1f3", glyphs = true }: Props) {
  const ref = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const cv = ref.current;
    if (!cv) return;
    const parent = cv.parentElement;
    if (!parent) return;

    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const CELL = variant === "hero" ? 12 : 8;
    const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    let W = 0,
      H = 0;
    let raf = 0;
    let running = false; /* is the rAF loop scheduled */
    let inView = true; /* on-screen per IntersectionObserver */
    let docVisible = !document.hidden;
    const ctx = cv.getContext("2d", { alpha: true });
    if (!ctx) return;

    const inkR = parseInt(ink.slice(1, 3), 16);
    const inkG = parseInt(ink.slice(3, 5), 16);
    const inkB = parseInt(ink.slice(5, 7), 16);
    const LUT = buildLut(inkR, inkG, inkB);
    const lutMax = LUT.length - 1;
    const fast = (a: number) => LUT[Math.max(0, Math.min(lutMax, Math.round(a / ALPHA_STEP)))];

    const rad = (beamDeg * Math.PI) / 180;
    const bx = Math.cos(rad),
      by = Math.sin(rad);
    const lineW = variant === "hero" ? 80 : 64;

    const draw = (t?: number) => {
      if (!ctx || W < 2 || H < 2) return;
      const time = t ?? performance.now() / 1000;
      ctx.clearRect(0, 0, W, H);
      const cols = Math.ceil(W / CELL) + 1;
      const rows = Math.ceil(H / CELL) + 1;

      /* the beam — travels along its own diagonal, wraps around.
         chantier 139: base alpha ~2× (full-coverage halftone). */
      const span = W + H;
      /* the streak anchor — recomputed from live geometry so a resize
         re-anchors the diagonal through the same relative position */
      const anchorProj = 0.63 * W * bx + 0.36 * H * by;
      const baseA = variant === "hero" ? 0.16 : 0.13;
      const ampA = variant === "hero" ? 0.11 : 0.13;
      const pulsePos = anchorProj + (((time * 0.11) % 2) - 0.5) * span * 0.8;

      /* two secondary streaks — the reference sweeps a fan of diagonals
         off its top-right corner; fainter, thinner, slower */
      const s2 = anchorProj - 300;
      const s3 = anchorProj - 640;

      for (let i = 0; i < cols; i++) {
        for (let j = 0; j < rows; j++) {
          const x = i * CELL + ((j % 2) * CELL) / 2;
          const y = j * CELL;
          /* slow waves — density as 2 drifting sines (the halftone drift) */
          const w1 = Math.sin(x * 0.012 + time * 0.21 + j * 0.06);
          const w2 = Math.sin(y * 0.014 - time * 0.16 + i * 0.05);
          const w3 = Math.sin((x + y) * 0.008 + time * 0.11);
          /* the density gradient — the field gathers toward the lower left,
             thinning as it rises right (the reference's product-page field) */
          const depth = variant === "hero" ? (0.35 + 0.65 * (y / H)) * (1 - 0.45 * (x / W)) : 1;
          /* the center lift — the halo that follows the light behind the
             headline (upper-center): the texture brightens inside it */
          let lift = 0;
          if (variant === "hero") {
            const dx = (x - W * 0.5) / (W * 0.42);
            const dy = (y - H * 0.3) / (H * 0.5);
            const r = Math.sqrt(dx * dx + dy * dy);
            lift = r < 1 ? 0.5 * (1 - r) * (1 - r) : 0;
          }
          let a = (baseA + ampA * (w1 + w2 + w3) / 3) * depth + lift * 0.22;
          let sz = variant === "hero" ? 2.4 : 2;
          /* the left rail — faint vertical code-like dashes down the far
             left edge (the reference's left-edge texture) */
          if (variant === "hero" && x < W * 0.14) {
            const rail = Math.abs((x / (W * 0.14)) * 3 % 1 - 0.5);
            if (rail < 0.16 && Math.sin(y * 0.09 + x * 0.4) > 0.15) {
              a += 0.14;
              sz += 1;
            }
          }
          /* the streak — permanent bright dotted diagonal through the field */
          {
            const proj = x * bx + y * by;
            const d = Math.abs(proj - anchorProj);
            if (d < lineW) {
              const k = 1 - d / lineW;
              a += (variant === "hero" ? 0.62 : 0.66) * k * k;
              sz += 2.6 * k;
            }
            /* the travelling pulse along the streak */
            const dp = Math.abs(proj - pulsePos);
            if (dp < 230) {
              const k = 1 - dp / 230;
              a += (variant === "hero" ? 0.4 : 0.36) * k * k;
              sz += 1.4 * k;
            }
            /* secondary streaks — the fan off the top-right corner */
            if (variant === "hero") {
              const d2 = Math.abs(proj - s2);
              if (d2 < 40) {
                const k = 1 - d2 / 40;
                a += 0.3 * k * k;
                sz += 1.2 * k;
              }
              const d3 = Math.abs(proj - s3);
              if (d3 < 26) {
                const k = 1 - d3 / 26;
                a += 0.2 * k * k;
                sz += 0.8 * k;
              }
            }
          }
          if (a > 0.75) a = 0.75;
          if (a <= 0.04) continue;
          ctx.fillStyle = fast(a);
          ctx.fillRect(x - sz / 2, y - sz / 2, sz, sz);
        }
      }

      /* the glyph sprinkle — faint mono fragments riding the lower-left
         field, the reference's scattered code-glyph texture */
      if (variant === "hero" && glyphs && W > 700) {
        const FRAGMENTS: [string, number, number][] = [
          ["GET /api/v1", 0.08, 0.72],
          ["</>", 0.16, 0.86],
          ["PR #482", 0.05, 0.9],
          ["200 OK", 0.13, 0.66],
          ["IDOR", 0.24, 0.94],
          ["scope: ro", 0.02, 0.58],
        ];
        ctx.font = "10px ui-monospace, monospace";
        ctx.fillStyle = `rgba(${inkR},${inkG},${inkB},0.16)`;
        for (const [txt, fx, fy] of FRAGMENTS) {
          const gx = fx * W + Math.sin(time * 0.14 + fy * 8) * 5;
          const gy = fy * H + Math.cos(time * 0.1 + fx * 8) * 4;
          ctx.fillText(txt, gx, gy);
        }
      }
    };

    const size = () => {
      W = parent.clientWidth;
      H = parent.clientHeight;
      cv.width = Math.max(1, Math.round(W * dpr));
      cv.height = Math.max(1, Math.round(H * dpr));
      cv.style.width = "100%";
      cv.style.height = "100%";
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      draw(); /* the current frame re-lays out immediately on resize */
    };
    size();
    const ro = new ResizeObserver(size);
    ro.observe(parent);

    /* the loop — scheduled only while alive, on screen, and the tab is
       front. Sampled at ~30fps: the field is slow sines; 60Hz sampling
       bought nothing but double the cost. Chantier 150 r2: the field also
       parks while the page scrolls — the decorative drift yields the main
       thread to the interaction, and resumes ~150ms after it stops. */
    let lastDraw = 0;
    let scrolling = false;
    let scrollArm = 0;
    const loop = (t: number) => {
      if (!running) return;
      if (t - lastDraw >= 31) {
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

    if (reduced) {
      draw(0);
      return () => {
        ro.disconnect();
      };
    }
    {
      const io = new IntersectionObserver(
        (es) => {
          es.forEach((e) => {
            inView = e.isIntersecting;
            if (inView) arm();
            else disarm();
          });
        },
        { rootMargin: "80px" }
      );
      io.observe(cv);
      const onVis = () => {
        docVisible = !document.hidden;
        if (docVisible) arm();
        else disarm();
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
    }
  }, [variant, beamDeg, ink]);

  return (
    <canvas
      ref={ref}
      aria-hidden="true"
      className={`pointer-events-none absolute inset-0 ${className}`}
    />
  );
}
