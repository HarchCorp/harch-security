"use client";

import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import { Reveal } from "@/components/reveal";
import { useMotionOK, useTypewriter, useInView } from "@/components/fx/typewriter";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";

/* The ways-in band — the reference's grammar: on a light field, a numbered
   list of the ways in (left, hairline rows, the active first item), and the
   dark integrations panel (right): the four source groups as tiles over a
   drifting dot field, and the agent run — the terminal that never stops —
   framed in the panel's center. All illustrative; Meridian is fictional. */

const WAYS: { n: string; title: string; href: string; note: string; glyph: GlyphName }[] = [
  { n: "01", title: "Attack your live app", href: "/products/black-box-pentest", note: "outside, like a real attacker", glyph: "probe" },
  { n: "02", title: "Read your code", href: "/products/white-box-pentest", note: "paths and intent, not warnings", glyph: "window" },
  { n: "03", title: "Review every pull request", href: "/products/pr-review", note: "before the door merges open", glyph: "branch" },
  { n: "04", title: "Map your cloud attack paths", href: "/products/cloud-security", note: "the routes that reach data", glyph: "cloud" },
  { n: "05", title: "Retest what you fixed", href: "/how-it-works", note: "closed by the retest, not a word", glyph: "retest" },
];

/* the source groups — what the agent reads, honestly */
const GROUPS: { label: string; tiles: string[] }[] = [
  { label: "Code", tiles: ["GH", "PR"] },
  { label: "Live apps", tiles: ["◎"] },
  { label: "Cloud", tiles: ["AWS", "GCP", "AZ", "K8S"] },
  { label: "Tickets", tiles: ["T", "S"] },
];

/* the run log — what the terminal carries */
const RUN_LOG = [
  "recon checkout.meridian.shop — 214 endpoints",
  "walk: /orders → /orders/:id → POST /coupon",
  "GET /api/v1/orders/1043 — 200, cross-tenant",
  "read src/api/orders.ts — missing org scope",
  "infra/policies/exports.json — exports bucket public",
];

function DotField() {
  /* the drifting dot field behind the panel's frame — chantier 150:
     sampled at ~30fps through an alpha LUT, parked hard when the panel
     is offscreen or the tab is hidden (it used to burn a full 60Hz
     redraw for nobody) */
  const ref = useRef<HTMLCanvasElement | null>(null);
  useEffect(() => {
    const cv = ref.current;
    if (!cv) return;
    const parent = cv.parentElement;
    if (!parent) return;
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    let W = 0, H = 0, raf = 0, running = false, inView = true, docFront = !document.hidden;
    const ctx = cv.getContext("2d");
    if (!ctx) return;
    /* the LUT — alphas quantized to 0.02, one string per step */
    const LUT: string[] = [];
    for (let a = 0.08; a <= 0.28; a += 0.02) LUT.push(`rgba(241,241,243,${a.toFixed(2)})`);
    const fast = (a: number) => LUT[Math.max(0, Math.min(LUT.length - 1, Math.round(a / 0.02)))];
    const size = () => {
      W = parent.clientWidth; H = parent.clientHeight;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      cv.style.width = "100%"; cv.style.height = "100%";
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      draw();
    };
    const draw = (t?: number) => {
      if (!ctx || W < 2 || H < 2) return;
      const time = t ?? performance.now() / 1000;
      ctx.clearRect(0, 0, W, H);
      const CELL = 26;
      for (let x = CELL; x < W; x += CELL) {
        for (let y = CELL; y < H; y += CELL) {
          const w = Math.sin(x * 0.05 + time * 0.4) + Math.sin(y * 0.07 - time * 0.3);
          const a = 0.1 + 0.13 * (w / 2);
          if (a <= 0.08) continue;
          ctx.fillStyle = fast(a);
          ctx.fillRect(x - 1, y - 1, 2, 2);
        }
      }
    };
    let lastDraw = 0;
    const loop = (t: number) => {
      if (!running) return;
      if (t - lastDraw >= 31) { lastDraw = t; draw(t / 1000); }
      raf = requestAnimationFrame(loop);
    };
    const arm = () => { if (reduced || running || !inView || !docFront) return; running = true; raf = requestAnimationFrame(loop); };
    const disarm = () => { running = false; cancelAnimationFrame(raf); };
    size();
    const ro = new ResizeObserver(size);
    ro.observe(parent);
    if (reduced) { draw(0); return () => ro.disconnect(); }
    const io = new IntersectionObserver((es) => es.forEach((e) => { inView = e.isIntersecting; inView ? arm() : disarm(); }), { rootMargin: "60px" });
    io.observe(cv);
    const onVis = () => { docFront = !document.hidden; docFront ? arm() : disarm(); };
    document.addEventListener("visibilitychange", onVis);
    arm();
    return () => { disarm(); ro.disconnect(); io.disconnect(); document.removeEventListener("visibilitychange", onVis); };
  }, []);
  return <canvas ref={ref} aria-hidden="true" className="pointer-events-none absolute inset-0" />;
}

function RunTerminal() {
  const motionOK = useMotionOK();
  /* the terminal types only while it is on screen — chantier 150: an
     offscreen typewriter re-rendering 30×/s is pure waste */
  const hostRef = useRef<HTMLDivElement | null>(null);
  const inView = useInView(hostRef);
  const typed = useTypewriter(RUN_LOG, motionOK && inView);
  return (
    <div ref={hostRef} className="relative rounded-[6px] border border-nline bg-night/60 overflow-hidden">
      <div className="px-4 py-2 border-b border-nline flex items-center justify-between">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
          run — checkout-web · 12m
        </span>
        <span className="flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-err-n">
          <i className="w-1.5 h-1.5 rounded-full bg-err-n h-blink" aria-hidden="true" />
          03 found
        </span>
      </div>
      <div className="px-4 py-3 min-h-[128px]">
        <p className="font-mono text-[0.6875rem] leading-[1.9] text-cream-2 break-words">
          <span className="text-acid-night">▸ </span>
          {typed}
          <span className="caret" aria-hidden="true" />
        </p>
      </div>
    </div>
  );
}

export function WaysIn() {
  const [active, setActive] = useState(0);
  return (
    <section className="bg-paper-2">
      <div className="container-h pt-section">
        <Reveal className="max-w-3xl mb-14">
          <p className="kicker mb-5">The platform</p>
          <h2 className="display-2">
            The agent runs at every step
            <br />
            <span className="muted">of shipping.</span>
          </h2>
        </Reveal>
        <div className="grid lg:grid-cols-[1fr_1.35fr] gap-14 lg:gap-16 items-start">
          {/* the numbered list — the ways, hairline rows */}
          <Reveal>
            <ol className="border-t border-hairline-2">
              {WAYS.map((w, i) => (
                <li key={w.n}>
                  <Link
                    href={w.href}
                    onMouseEnter={() => setActive(i)}
                    className={`group flex items-baseline gap-6 border-b border-hairline-2 py-5 transition-colors ${
                      active === i ? "border-ink" : ""
                    }`}
                  >
                    <span className={`font-mono text-[0.75rem] ${active === i ? "text-ink" : "text-ink-3/70"}`}>{w.n}</span>
                    <span>
                      <span
                        className={`flex items-center gap-2.5 text-[1.625rem] leading-tight font-display transition-colors ${
                          active === i ? "text-ink" : "text-ink-3"
                        }`}
                      >
                        <Glyph name={w.glyph} size={15} className={`shrink-0 transition-colors ${active === i ? "text-ink" : "text-ink-3/60"}`} />
                        {w.title}
                      </span>
                      <span className={`block text-small mt-1 transition-colors ${active === i ? "text-ink-2" : "text-ink-3/70"}`}>{w.note}</span>
                    </span>
                  </Link>
                </li>
              ))}
            </ol>
          </Reveal>

          {/* the dark panel — the sources the agent reads, the run in flight */}
          <Reveal delay={140}>
            <div className="relative rounded-[8px] border border-nline bg-night overflow-hidden p-5">
              <DotField />
              {/* the source groups */}
              <div className="relative grid grid-cols-4 gap-2.5">
                {GROUPS.map((g) => (
                  <div key={g.label} className="rounded-[6px] border border-nline bg-night-2/80 px-3 py-2.5">
                    <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">{g.label}</p>
                    <div className="flex flex-wrap gap-1.5">
                      {g.tiles.map((t) => (
                        <span
                          key={t}
                          className="grid place-items-center w-7 h-7 rounded-[4px] border border-nline-2 bg-night-3 font-mono text-[0.5625rem] tracking-[0.04em] text-cream-2"
                        >
                          {t}
                        </span>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
              {/* the run — the terminal that never stops */}
              <div className="relative mt-5">
                <RunTerminal />
                <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
                  Illustrative run — Meridian is a fictional target
                </p>
              </div>
            </div>
          </Reveal>
        </div>
      </div>
      {/* the band's air — the reference's numbered-list band carries
          content on top of deliberate emptiness, its measured proportion */}
      <div aria-hidden="true" className="h-[320px] lg:h-[520px]" />
    </section>
  );
}
