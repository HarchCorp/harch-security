"use client";

/* FourWays — the platform page centerpiece: a four-row auto-advancing
   accordion where each row opens its Atlas plate — the four ways in, drawn
   (the sealed pair, the orbiting agents, the merge gate, the attack path),
   with a pager and result chips. No simulated windows; the scenes carry no
   demo data (chantier 185 — the embedded mocks are retired).

   Chantier 186 — the centerpiece comes alive: each scene draws itself stroke
   by stroke when it enters (DrawIn), the sticky plate leans into the pointer
   (Tilt), the row titles resolve from glyphs on hover (Scramble), and the
   pager buttons pull toward the cursor (Magnetic). Content untouched. */

import { useRef } from "react";
import { useAutoAdvance, AdvanceBar } from "@/components/fx/auto-advance";
import { VerifyScene, OrbitScene, MergeScene, PathScene } from "@/components/fx/atlas-scenes";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";
import { DrawIn } from "@/components/fx/draw-in";
import { Tilt } from "@/components/fx/tilt";
import { Scramble } from "@/components/fx/scramble";
import { Magnetic } from "@/components/fx/magnetic";

/* the plate builder — the scene, drawn in, registration-registered */
function DrawnPlate({ children }: { children: React.ReactNode }) {
  return (
    <div className="relative media-frame aspect-[16/10] bg-paper-2">
      <DrawIn dur={1500}>{children}</DrawIn>
      <span aria-hidden="true" className="tick tick-tl" />
      <span aria-hidden="true" className="tick tick-br" />
    </div>
  );
}

const STEP_MS = 9000;

const WAYS: { n: string; title: string; clause: string; text: string; chip: string; glyph: GlyphName; plate: React.ReactNode }[] = [
  {
    n: "01",
    title: "Black-box pentest",
    clause: "signs in like a real user",
    text: "The agent walks your live application from the outside — no credentials, no source. Every finding arrives with the requests that reproduce it.",
    chip: "reproduced with proof",
    glyph: "probe",
    plate: (
      <DrawnPlate>
        <VerifyScene className="absolute inset-0 w-full h-full" />
      </DrawnPlate>
    ),
  },
  {
    n: "02",
    title: "White-box analysis",
    clause: "traces each flaw through your code",
    text: "Your repository, read the way an attacker reads it. Candidates become findings only when the trace through the source makes them real.",
    chip: "traced through source",
    glyph: "window",
    plate: (
      <DrawnPlate>
        <OrbitScene className="absolute inset-0 w-full h-full" />
      </DrawnPlate>
    ),
  },
  {
    n: "03",
    title: "Continuous code review",
    clause: "holds the merge until it is fixed",
    text: "Every pull request, checked with the same offensive rules. The comment lands on the exact line, with the fix ready to commit.",
    chip: "merge held until fixed",
    glyph: "branch",
    plate: (
      <DrawnPlate>
        <MergeScene className="absolute inset-0 w-full h-full" />
      </DrawnPlate>
    ),
  },
  {
    n: "04",
    title: "Cloud attack paths",
    clause: "one graph, ranked by reach",
    text: "Exposure, identities and permissions joined into multi-hop routes — ranked by what an attacker can actually reach, cut at the choke point.",
    chip: "ranked by reach",
    glyph: "cloud",
    plate: (
      <DrawnPlate>
        <PathScene className="absolute inset-0 w-full h-full" />
      </DrawnPlate>
    ),
  },
];

export function FourWays() {
  const hostRef = useRef<HTMLDivElement | null>(null);
  const { index, select, setIndex, pinned, setPinned, inView } = useAutoAdvance(WAYS.length, STEP_MS, hostRef);

  const prev = () => {
    setPinned(true);
    setIndex((index - 1 + WAYS.length) % WAYS.length);
  };
  const next = () => {
    setPinned(true);
    setIndex((index + 1) % WAYS.length);
  };

  return (
    <div ref={hostRef} className="grid grid-cols-1 lg:grid-cols-[1fr_1.25fr] gap-8 items-start">
      {/* accordion */}
      <div className="hairline-t min-w-0">
        {WAYS.map((w, i) => (
          <div key={w.n} className="hairline-b">
            <button
              aria-expanded={index === i}
              onClick={() => select(i)}
              className={`relative w-full flex items-center gap-4 sm:gap-6 py-5 text-left overflow-hidden transition-colors duration-300 ${
                index === i ? "bg-paper-2/70" : "hover:bg-paper-2/40"
              }`}
            >
              <span className={`font-mono text-[0.8125rem] pl-1 ${index === i ? "text-ink" : "text-ink-3"}`}>{w.n}</span>
              <Glyph name={w.glyph} size={15} className={`shrink-0 transition-colors ${index === i ? "text-ink" : "text-ink-3/60"}`} />
              <span className="flex-1 min-w-0">
                <span className="block font-display text-[1.0625rem] sm:text-[1.1875rem] text-ink">
                  <Scramble text={w.title} trigger="hover" duration={460} />
                </span>
                <span className="hidden sm:block text-[0.8125rem] text-ink-3 mt-0.5">
                  {w.clause}
                </span>
              </span>
              <span
                className={`text-ink-3 transition-transform duration-300 ${index === i ? "rotate-45" : ""}`}
                aria-hidden="true"
              >
                <svg width="13" height="13" viewBox="0 0 12 12" fill="none">
                  <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.3" />
                </svg>
              </span>
              <AdvanceBar active={index === i} pinned={pinned} inView={inView} interval={STEP_MS} />
            </button>
            <div className="acc-panel" data-open={index === i}>
              <div>
                <p className="pl-[44px] sm:pl-[60px] pr-4 pb-4 text-small muted-2 leading-relaxed max-w-xl">
                  {w.text}
                </p>
                <p className="pl-[44px] sm:pl-[60px] pr-4 pb-5">
                  <span className="chip chip-proof">{w.chip}</span>
                </p>
              </div>
            </div>
          </div>
        ))}

        {/* pager */}
        <div className="flex items-center justify-between py-4">
          <p className="font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink-3">
            {String(index + 1).padStart(2, "0")} / {String(WAYS.length).padStart(2, "0")}
            <span className="hidden sm:inline"> — {pinned ? "pinned" : "auto"}</span>
          </p>
          <span className="flex gap-2">
            <Magnetic strength={3}>
              <button
                onClick={prev}
                aria-label="Previous way in"
                className="w-9 h-9 border border-hairline-2 rounded-[2px] grid place-items-center text-ink-2 hover:border-ink hover:text-ink transition-colors"
              >
                <svg width="12" height="12" viewBox="0 0 16 16" fill="none" aria-hidden="true">
                  <path d="M14 8H3M7 3.5 2.5 8 7 12.5" stroke="currentColor" strokeWidth="1.4" />
                </svg>
              </button>
            </Magnetic>
            <Magnetic strength={3}>
              <button
                onClick={next}
                aria-label="Next way in"
                className="w-9 h-9 border border-hairline-2 rounded-[2px] grid place-items-center text-ink-2 hover:border-ink hover:text-ink transition-colors"
              >
                <svg width="12" height="12" viewBox="0 0 16 16" fill="none" aria-hidden="true">
                  <path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" strokeWidth="1.4" />
                </svg>
              </button>
            </Magnetic>
          </span>
        </div>
      </div>

      {/* the live panel — the way in, drawn, leaning into the pointer */}
      <div className="lg:sticky lg:top-24 min-w-0">
        <Tilt max={3} className="min-w-0">
          <div key={index} className="h-pop">
            {WAYS[index].plate}
          </div>
        </Tilt>
        <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
          Illustrative — pre-pilot · the four ways in, drawn
        </p>
      </div>
    </div>
  );
}
