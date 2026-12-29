"use client";

import { CountUp } from "@/components/fx/count-up";
import { StatRing } from "@/components/fx/stat-ring";
import { Ticker } from "@/components/fx/ticker";
import { Reveal } from "@/components/reveal";

/* Chantier 186 — the honest numbers band. Nothing invented: every figure is
   a standing product truth already carried by the copy — the surfaces, the
   proof bar, the seal, the retest rule. Three CountUp odometers, two proof
   rings, and a ticker of what the discipline costs us. The band replaces
   empty paper between the stack marquee and the statement. */

export function StatsBand() {
  return (
    <section className="bg-paper hairline-t relative overflow-hidden" aria-label="The discipline, in numbers">
      <div className="container-h py-14 md:py-16">
        <Reveal>
          <div className="flex flex-wrap items-center justify-between gap-3">
            <p className="pill-tag">The discipline, in numbers</p>
            <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
              <span className="text-ink-2">the bar every finding clears —</span>{" "}
              <Ticker items={["no proof, no finding", "sealed by hash", "closed by retest", "replayable line by line"]} interval={2400} />
            </p>
          </div>
        </Reveal>

        <div className="mt-10 grid grid-cols-2 md:grid-cols-4 gap-8 md:gap-6 items-start min-w-0">
          {/* three surfaces */}
          <Reveal delay={0} className="min-w-0">
            <div className="border-t-2 border-ink pt-4">
              <p className="font-display font-medium text-[clamp(2.6rem,4.2vw,3.75rem)] leading-none tracking-[-0.04em] text-ink tabular-nums">
                <CountUp to={3} pad={2} />
              </p>
              <p className="mt-2.5 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
                ways in — outside, code, cloud
              </p>
            </div>
          </Reveal>

          {/* the proof bar */}
          <Reveal delay={90} className="min-w-0">
            <div className="border-t-2 border-ink pt-4">
              <p className="font-display font-medium text-[clamp(2.6rem,4.2vw,3.75rem)] leading-none tracking-[-0.04em] text-ink tabular-nums">
                <CountUp to={100} pad={3} suffix="%" />
              </p>
              <p className="mt-2.5 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
                of findings carry a replayable pair
              </p>
            </div>
          </Reveal>

          {/* the ring — kept without dropping */}
          <Reveal delay={180} className="min-w-0 flex justify-start md:justify-center">
            <StatRing
              value={100}
              label="Findings that survive the replay bar"
              sub="kept — the rest are dropped, loudly"
              size={124}
            />
          </Reveal>

          {/* the ring — the retest */}
          <Reveal delay={270} className="min-w-0 flex justify-start md:justify-end">
            <StatRing
              value={100}
              label="Closures proven by retest"
              sub="regressions caught in the act"
              size={124}
            />
          </Reveal>
        </div>

        <Reveal delay={340}>
          <p className="mt-10 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
            The rule under the numbers — a finding is a claim, carried by its proof, or it is dropped.
          </p>
        </Reveal>
      </div>
    </section>
  );
}
