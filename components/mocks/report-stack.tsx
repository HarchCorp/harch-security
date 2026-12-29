"use client";

import { useEffect, useRef } from "react";

/* ============================================================================
   ReportStack — the hero object of /products/pentest (chantier 189).
   The engagement's deliverable made physical: eight report pages fanned on
   the night ground, Meridian's fictional engagement written on every sheet.
   The choreography is the house partition, not improvisation:
     — entrance : each sheet rises 14px + fades, 0.6s, --ease-harch,
                  staggered 70ms per layer (sheet 01 lands last, on top);
     — idle     : the whole stack floats ±3px on a 6s ease-in-out alternate
                  loop, paused until the stack is in view (IO), never larger
                  than 3px — nothing here is "too big";
     — hover    : the cover lifts 10px, the second sheet 5px, 0.24s;
     — reduced motion: every animation off, the stack renders assembled.
   Illustrative only — Meridian is a fictional target.
   ========================================================================== */

/* the eight pages, front to back — the same walk the showcase rail gives */
const PAGES = [
  { n: "01", label: "Cover" },
  { n: "02", label: "Scope" },
  { n: "03", label: "Method" },
  { n: "04", label: "Findings" },
  { n: "05", label: "Evidence" },
  { n: "06", label: "Severity" },
  { n: "07", label: "Attestation" },
  { n: "08", label: "Retest" },
];

export function ReportStack() {
  const wrapRef = useRef<HTMLDivElement>(null);

  /* idle drift runs only while the stack is on stage (the reference gates
     its float the same way: paused until [data-live]) */
  useEffect(() => {
    const el = wrapRef.current;
    if (!el || typeof IntersectionObserver === "undefined") return;
    const io = new IntersectionObserver(
      (entries) => {
        for (const e of entries) el.classList.toggle("is-live", e.isIntersecting);
      },
      { threshold: 0.2 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);

  return (
    <div ref={wrapRef} className="rs-stage group" aria-label="Illustrative sample report — eight pages, Meridian engagement">
      <style>{`
        .rs-stage { position: relative; width: 100%; max-width: 460px; margin-inline: auto; }
        .rs-float { animation: rs-float 6s ease-in-out infinite alternate; animation-play-state: paused; }
        .rs-stage.is-live .rs-float { animation-play-state: running; }
        @keyframes rs-float { from { transform: translateY(-3px); } to { transform: translateY(3px); } }
        .rs-sheet {
          position: absolute; inset: 0;
          background: var(--color-paper);
          border: 1px solid var(--color-hairline);
          box-shadow: 0 18px 40px -24px rgba(21,20,18,.6);
          border-radius: 2px;
          transform: translateY(14px) rotate(var(--r, 0deg)) translate(var(--x, 0px), var(--y, 0px));
          opacity: 0;
          animation: rs-rise .6s var(--ease-harch) both;
          animation-delay: var(--d, 0s);
          overflow: hidden;
          transition: transform .24s var(--ease-harch);
        }
        @keyframes rs-rise { to { transform: translateY(0) rotate(var(--r, 0deg)) translate(var(--x, 0px), var(--y, 0px)); opacity: 1; } }
        .rs-sheet-1 { transition: transform .24s var(--ease-harch); }
        .group:hover .rs-sheet-1 { transform: translateY(0) rotate(var(--r,0deg)) translate(var(--x,0px),var(--y,0px)) translateY(-10px); }
        .group:hover .rs-sheet-2 { transform: translateY(0) rotate(var(--r,0deg)) translate(var(--x,0px),var(--y,0px)) translateY(-5px); }
        @media (prefers-reduced-motion: reduce) {
          .rs-float { animation: none; }
          .rs-sheet { animation: none; opacity: 1; transform: rotate(var(--r,0deg)) translate(var(--x,0px),var(--y,0px)); }
          .group:hover .rs-sheet-1, .group:hover .rs-sheet-2 { transform: rotate(var(--r,0deg)) translate(var(--x,0px),var(--y,0px)); }
        }
      `}</style>

      <div className="rs-float">
        <div className="relative aspect-[3/4] w-full">
          {/* back pages — visible as edges, labelled; deeper pages sit lower
              and further out, the fan the reference shows */}
          {PAGES.slice(2).map((p, i) => (
            <div
              key={p.n}
              className="rs-sheet"
              style={{
                // front-to-back geometry: index 0 is sheet 03 … 5 is sheet 08
                ["--x" as string]: `${-14 + i * 5}px`,
                ["--y" as string]: `${10 + i * 4}px`,
                ["--r" as string]: `${-4.5 + i * 1.6}deg`,
                ["--d" as string]: `${(PAGES.length - 3 - i) * 0.07}s`,
              }}
              aria-hidden="true"
            >
              <span className="absolute top-2.5 left-3 font-mono text-[0.5rem] tracking-[0.14em] uppercase text-ink-3">
                {p.n} · {p.label}
              </span>
            </div>
          ))}

          {/* sheet 02 — scope, half a step behind the cover */}
          <div
            className="rs-sheet rs-sheet-2"
            style={{ ["--x" as string]: "-6px", ["--y" as string]: "5px", ["--r" as string]: "-1.6deg", ["--d" as string]: "0.07s" }}
            aria-hidden="true"
          >
            <div className="p-5">
              <p className="font-mono text-[0.5rem] tracking-[0.14em] uppercase text-ink-3">02 · Scope</p>
              <p className="mt-3 font-display text-[0.75rem] leading-snug text-ink">One estate, four layers</p>
              <div className="mt-3 space-y-1.5">
                {["shop.meridian.example — live app + API", "repository — read-only", "cloud — read-only role", "window 02:00–04:00, in writing"].map((l) => (
                  <p key={l} className="font-mono text-[0.5rem] leading-relaxed text-ink-3">{l}</p>
                ))}
              </div>
            </div>
          </div>

          {/* sheet 01 — the cover, on top, the pixel register */}
          <div
            className="rs-sheet rs-sheet-1"
            style={{ ["--x" as string]: "0px", ["--y" as string]: "0px", ["--r" as string]: "0deg", ["--d" as string]: "0.14s" }}
          >
            <div className="flex h-full flex-col p-6">
              <span className="self-start border border-hairline-2 px-2 py-1 font-mono text-[0.5rem] tracking-[0.18em] uppercase text-ink-2">
                Confidential
              </span>
              <div className="mt-auto">
                <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">
                  Harch Security — engagement report
                </p>
                <p className="mt-3 font-display text-[1.375rem] leading-tight text-ink">
                  Meridian Commerce
                </p>
                <p className="mt-1.5 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
                  one-time pentest · 01/08 pages · illustrative
                </p>
                <p className="mt-4 font-mono text-[0.5rem] leading-[1.4] text-ink-3 select-none" aria-hidden="true">
                  {"░░░░░░░░░▒▒░░░░░░░░░░▒░░░░░░░░░░"}
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <p className="mt-5 text-center font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
        Illustrative — Meridian is a fictional target · report format as designed
      </p>
    </div>
  );
}
