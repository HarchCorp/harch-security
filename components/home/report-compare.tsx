"use client";

import { BeforeAfter } from "@/components/fx/before-after";
import { Btn } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { Magnetic } from "@/components/fx/magnetic";

/* Chantier 186 — the report, cut open. The BeforeAfter seam compares the two
   reports a buyer actually meets: the hollow one (claims, redactions, a
   scanner's dump) against the Harch one (findings carried by sealed pairs).
   The plates are typographic skeletons — no invented client data, no fake
   screenshots; the five questions label the seam you drag. */

function HollowPlate() {
  return (
    <div className="absolute inset-0 bg-paper-3 p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">vendor report — 78 pages</span>
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-err-n/70">no evidence</span>
      </div>
      <div className="mt-2 space-y-2.5">
        {[92, 78, 85, 60].map((w, i) => (
          <div key={i} className="h-2.5 rounded-sm bg-ink/15" style={{ width: `${w}%` }} />
        ))}
      </div>
      <div className="mt-4 grid grid-cols-2 gap-2.5">
        {Array.from({ length: 8 }).map((_, i) => (
          <div key={i} className="h-14 rounded-md border border-hairline bg-paper-2" />
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        screenshot · screenshot · screenshot · “believed critical”
      </p>
    </div>
  );
}

function HarchPlate() {
  return (
    <div className="absolute inset-0 bg-paper p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2">harch report — sealed</span>
        <span className="inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ok">
          <span className="inline-block h-1.5 w-1.5 rounded-full bg-ok" /> evidence on every line
        </span>
      </div>
      <div className="mt-2 space-y-2.5">
        {["finding · the pair that reproduces it", "impact · shown, not asserted", "origin · file, line, commit", "fix · drafted, merged, retested"].map(
          (line, i) => (
            <div key={i} className="flex items-center gap-3">
              <span className="font-mono text-[0.5625rem] text-ink-3">0{i + 1}</span>
              <div className="h-2.5 rounded-sm bg-ink" style={{ width: `${[72, 58, 66, 50][i]}%` }} />
              <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-2">{line.split(" · ")[0]}</span>
            </div>
          )
        )}
      </div>
      <div className="mt-4 grid grid-cols-3 gap-2.5">
        {["request", "response", "retest"].map((t) => (
          <div key={t} className="rounded-md border border-hairline bg-paper-2 px-3 py-2.5 flex items-center gap-2">
            <svg width="11" height="11" viewBox="0 0 16 16" fill="none" aria-hidden="true">
              <path d="M3 8.4 6.2 11.6 13 4.8" stroke="var(--color-ink)" strokeWidth="2" strokeLinecap="round" />
            </svg>
            <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-2">{t}</span>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        sha-256 sealed · replayable · the retest decides
      </p>
    </div>
  );
}

export function ReportCompare() {
  return (
    <section className="bg-paper-2 hairline-t relative overflow-hidden">
      <div className="container-h pt-section pb-section">
        <Reveal>
          <div className="max-w-[46rem]">
            <p className="pill-tag">The report, cut open</p>
            <h2 className="mt-5 display-2 !text-[clamp(1.9rem,3vw,2.75rem)] !leading-[1.12] text-ink">
              Drag the seam between
              <br />
              hollow and honest.
            </h2>
            <p className="mt-4 text-[1.0625rem] leading-relaxed text-ink-2">
              Two reports a buyer meets: one hides behind screenshots and
              redaction, one survives a replay. Drag the handle — the
              difference is the product.
            </p>
          </div>
        </Reveal>

        <Reveal delay={120} className="mt-10 md:mt-12 min-w-0">
          <div className="relative max-w-[54rem] mx-auto">
            <BeforeAfter
              before={<HollowPlate />}
              after={<HarchPlate />}
              labelBefore="the hollow one"
              labelAfter="the harch one"
              initial={46}
              className="aspect-[16/10] md:aspect-[16/8]"
            />
            <p className="mt-3 text-center font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
              typographic plates — the sample report itself is public, cut open, five questions deep
            </p>
          </div>
        </Reveal>

        <Reveal delay={200}>
          <div className="mt-8 flex justify-center">
            <Magnetic strength={5}>
              <Btn href="/products/pentest#sample-report" variant="primary" arrow dots>
                Read the sample report
              </Btn>
            </Magnetic>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
