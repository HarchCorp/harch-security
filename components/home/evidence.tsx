"use client";

import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn } from "@/components/ui";
import { VerifyScene } from "@/components/fx/atlas-scenes";
import { PhotoFrame } from "@/components/fx/photo";
import { DrawIn } from "@/components/fx/draw-in";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { CopyChip } from "@/components/fx/copy";
import { Ticker } from "@/components/fx/ticker";

/* Proof, not promises (chantier 181 → 186: the evidence, alive). The seal
   scene draws itself in; the proof cards carry the cursor field; the hash
   is a live copy chip; the sample-report strip rides a ticker of the five
   questions. No mini-terminals, no fake UI — the discipline is the show. */

const PROOFS = [
  {
    t: "Pairs, not screenshots",
    b: "A request that reproduces and a response that shows the impact — your engineers replay them line by line.",
  },
  {
    t: "The origin, named",
    b: "The file, the line, the commit that introduced the weakness — so the fix lands where the bug was born.",
  },
  {
    t: "Closed by retest",
    b: "A finding only closes when the retest proves it closed. Regressions that come back are caught in the act.",
  },
];

/* the copy payload is the rule itself — the chip copies the exact sentence
   the discipline runs on. Nothing invented, nothing to verify beyond the
   words. */
const RULE_TEXT = "a finding is a claim — carried by its proof — or dropped";

const FIVE_QUESTIONS = [
  "can you replay the finding?",
  "does the retest decide closure?",
  "is the origin named — file, line, commit?",
  "is the impact shown, not asserted?",
  "is the scope in writing, enforced in code?",
];

export function Evidence() {
  return (
    <section className="bg-paper-2 relative overflow-hidden">
      <div className="container-h pt-section pb-section">
        <Reveal>
          <div className="max-w-[46rem]">
            <p className="pill-tag">The evidence</p>
            <h2 className="mt-5 display-2 !text-[clamp(1.9rem,3vw,2.75rem)] !leading-[1.12] text-ink">
              Proof, not promises.
            </h2>
            <p className="mt-4 text-[1.0625rem] leading-relaxed text-ink-2">
              Any scanner can list weaknesses. The report you can act on is the one
              whose every claim survives a replay. That is the bar every Harch
              finding clears before it reaches you.
            </p>
            {/* the rule + its live copy chip */}
            <div className="mt-5 flex flex-wrap items-center gap-2.5">
              <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-ink-2">
                the rule — <span className="text-ink">a claim, carried by its proof, or dropped</span>
              </p>
              <CopyChip value={RULE_TEXT} label="copy the rule" />
            </div>
          </div>
        </Reveal>

        <div className="mt-10 md:mt-14 grid lg:grid-cols-[1fr_1fr] gap-6 lg:gap-10 items-stretch min-w-0">
          {/* the seal scene — drawn in, corner-registered */}
          <Reveal className="min-w-0">
            <div className="relative media-frame aspect-[16/11] bg-paper w-full h-full min-h-[260px]">
              <DrawIn dur={1600}>
                <VerifyScene className="absolute inset-0 w-full h-full" />
              </DrawIn>
              <span aria-hidden="true" className="tick tick-tl" />
              <span aria-hidden="true" className="tick tick-br" />
              <p className="absolute left-3.5 bottom-2.5 font-mono text-[0.5rem] tracking-[0.14em] uppercase text-ink-3">
                request · response · retest — sealed by sha-256
              </p>
            </div>
          </Reveal>

          {/* the three formats + the photo */}
          <SpotlightGrid className="grid gap-5 min-w-0 content-start">
            {PROOFS.map((p, i) => (
              <Reveal key={p.t} delay={i * 100}>
                <SpotCard className="atlas-card flex gap-4 p-5 md:p-6 min-w-0">
                  <svg width="20" height="20" viewBox="0 0 16 16" fill="none" className="flex-none mt-1" aria-hidden="true">
                    <path d="M8 1.2 13.6 3.4v4.1c0 3.4-2.3 6.4-5.6 7.3-3.3-.9-5.6-3.9-5.6-7.3V3.4Z" stroke="#1a1817" strokeWidth="1.4" />
                    <path d="M5.4 8.1 7.2 10l3.4-3.6" stroke="#1a1817" strokeWidth="1.4" />
                  </svg>
                  <div className="min-w-0">
                    <h3 className="font-display font-medium text-[1.0625rem] text-ink">{p.t}</h3>
                    <p className="mt-1.5 text-small text-ink-2 leading-relaxed">{p.b}</p>
                  </div>
                </SpotCard>
              </Reveal>
            ))}
          </SpotlightGrid>
        </div>

        {/* the sample report strip — the honest conversion door, now ticking
            the five questions */}
        <Reveal delay={140}>
          <div className="mt-10 md:mt-12 grid md:grid-cols-[1fr_auto] gap-6 md:gap-10 items-center min-w-0 max-w-[62rem] mx-auto">
            <div className="relative min-w-0">
              <PhotoFrame
                src="/media/img/cat-operations.jpg"
                alt="Network operations center photograph"
                tint="soft"
                className="aspect-[16/7] md:aspect-[16/6]"
              >
                <p className="absolute left-4 bottom-3 z-[3] font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-white/85">
                  A real report — cut open, public
                </p>
              </PhotoFrame>
            </div>
            <div className="md:max-w-[16rem] min-w-0 text-center md:text-left">
              <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3 min-h-[2.5em]">
                <span className="text-ink-2">five questions:</span>{" "}
                <Ticker items={FIVE_QUESTIONS} interval={2200} />
              </p>
              <p className="mt-2 text-small text-ink-2 leading-relaxed">
                The sample report is public — every section, cut open, with the
                five questions that expose a hollow one.
              </p>
              <Btn href="/products/pentest#sample-report" variant="primary" arrow className="mt-4">
                Read the sample report
              </Btn>
            </div>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
