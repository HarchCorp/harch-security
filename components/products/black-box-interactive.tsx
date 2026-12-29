"use client";

/* Chantier 186 — the black-box page's living sections. The fold was called
   out as ugly/boring, so it gets the richest treatment on the family: a
   custom hero (same grammar, same copy, same window card as the shared
   PageHero stack branch) whose headline rises word by word, whose CTAs are
   magnetic, whose truth line ticks through the run's three beats, and whose
   recon radar draws itself while the machine-room loop floats inside the
   plate. Below it, the "how it attacks" rows become a live hover rail with
   the proof rule as a copy chip. Every word is the page's own. */

import { useState } from "react";
import { Reveal } from "@/components/reveal";
import { Aurora } from "@/components/fx/aurora";
import { TextSplit } from "@/components/fx/text-split";
import { Ticker } from "@/components/fx/ticker";
import { Magnetic } from "@/components/fx/magnetic";
import { DrawIn } from "@/components/fx/draw-in";
import { Parallax } from "@/components/fx/parallax";
import { HoverVideo } from "@/components/fx/hover-video";
import { CopyChip } from "@/components/fx/copy";
import { ReconScene } from "@/components/fx/atlas-scenes";
import { HeroCtas } from "@/components/products/hero-ctas";

/* the run's three beats — the how-it-attacks titles, verbatim */
const RUN_BEATS = [
  "signs in like your users",
  "replays every candidate",
  "proof, or it isn't reported",
];

/* the copy payload is the rule itself — the chip copies the exact sentence
   the run runs on. Nothing invented. */
const RULE_TEXT = "proof, or it isn't reported";

export function BlackBoxHero() {
  return (
    <section className="bg-paper hairline-b relative overflow-hidden">
      {/* the Atlas atmosphere — one soft aurora plane over the light fold */}
      <Aurora />
      {/* the light hero's floating object — the dither ridge */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute right-0 top-0 h-full w-[44%] bg-dots-paper max-lg:opacity-40"
        style={{
          maskImage: "linear-gradient(to top right, black 6%, transparent 60%)",
          WebkitMaskImage: "linear-gradient(to top right, black 6%, transparent 60%)",
          opacity: 0.4,
        }}
      />
      <div className="container-h relative pt-8 lg:pt-12 text-center">
        <Reveal delay={60}>
          <h1 className="display-xl text-ink text-balance mx-auto">
            <TextSplit text="Your live application," step={70} as="span" />
            <br />
            <span className="text-ink-3">
              <TextSplit text="attacked from the outside." step={40} delay={300} as="span" />
            </span>
          </h1>
        </Reveal>
        <Reveal delay={140}>
          <p className="mt-5 text-[1.0625rem] leading-[1.6] text-ink-2 max-w-[40rem] mx-auto">
            Point Harch at a URL. The agent walks your app like a real attacker — and lands
            every finding with the requests that prove it.
          </p>
        </Reveal>
        <Reveal delay={200}>
          <div className="mt-6 flex flex-wrap justify-center gap-3">
            <HeroCtas />
          </div>
        </Reveal>
        {/* the meta line — the honest status, unchanged */}
        <Reveal delay={240}>
          <div className="mt-6 flex flex-wrap items-center justify-center gap-x-3 gap-y-1 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
            <span className="flex items-center gap-2.5">
              <span className="inline-block w-[6px] h-[6px] bg-[var(--color-ok)]" aria-hidden="true" />
              <span>In the lab — the attack engine for live web apps is in active development</span>
            </span>
          </div>
        </Reveal>
        {/* the truth line — the run's three beats, ticking */}
        <Reveal delay={270}>
          <p className="mt-3 flex flex-wrap items-center justify-center gap-x-2 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
            <span className="text-ink-2">every run —</span>
            <span className="text-ink">
              <Ticker items={RUN_BEATS} interval={2200} />
            </span>
          </p>
        </Reveal>
        {/* the window — the reference's measured geometry, unchanged; the
            radar inside it now draws itself and the machine-room loop floats
            INSIDE the plate (never bleeding the frame) */}
        <Reveal delay={260} className="min-w-0">
          <div className="mx-auto mt-4 w-full max-w-[1240px]">
            <div className="bg-paper-2 rounded-[8px] p-2 sm:p-2.5 shadow-[0_18px_50px_-30px_rgba(22,19,14,0.4)]">
              <div className="relative overflow-hidden rounded-[6px] max-lg:h-[300px] sm:max-lg:h-[340px] md:max-lg:h-[380px]">
                <div className="relative media-frame aspect-[16/10] bg-paper-2">
                  <DrawIn dur={1700}>
                    <ReconScene className="absolute inset-0 w-full h-full" />
                  </DrawIn>
                  <span aria-hidden="true" className="tick tick-tl" />
                  <span aria-hidden="true" className="tick tick-br" />
                  {/* the live chip — the machine room, waking on hover,
                      drifting inside the plate on the scroll */}
                  <Parallax speed={16} className="hidden sm:block absolute bottom-4 right-4 z-[4] w-[136px] lg:w-[156px]">
                    <HoverVideo
                      src="/media/video/loop-datacenter.mp4"
                      poster="/media/video/loop-datacenter-poster.webp"
                      caption="live · the run, boxed"
                      className="!rounded-[10px] aspect-[4/3] w-full !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]"
                    />
                  </Parallax>
                </div>
                <div
                  aria-hidden="true"
                  className="lg:hidden pointer-events-none absolute inset-x-0 bottom-0 h-[88px]"
                  style={{
                    background: "linear-gradient(to bottom, transparent, var(--color-paper-2))",
                  }}
                />
              </div>
            </div>
          </div>
        </Reveal>
      </div>
    </section>
  );
}

/* ------------------------------------------------------ how it attacks -- */

/* The three beats as a live index — hovering a row lights its ink rail and
   slides the body (the attack-drawn grammar). The proof rule rides below as
   a copy chip. */

export function HowItAttacks({
  items,
}: {
  items: { n: string; title: string; text: string }[];
}) {
  const [hover, setHover] = useState<number | null>(null);
  return (
    <div className="max-w-3xl">
      <div className="min-w-0">
        {items.map((it, i) => (
          <Reveal key={it.n} delay={i * 90}>
            <div
              className="relative flex gap-4 sm:gap-6 py-6 border-b border-hairline last:border-b-0 group min-w-0 cursor-default"
              onPointerEnter={() => setHover(i)}
              onPointerLeave={() => setHover(null)}
              onFocus={() => setHover(i)}
              onBlur={() => setHover(null)}
            >
              {/* the live rail */}
              <span
                aria-hidden="true"
                className={`absolute left-[-14px] top-4 bottom-4 w-[3px] rounded-full transition-all duration-300 ${
                  hover === i ? "bg-ink opacity-100" : "bg-ink opacity-0"
                }`}
              />
              <span
                className={`num-badge !mt-0.5 flex-none transition-colors duration-300 ${
                  hover === i ? "!bg-ink !text-paper !border-ink" : ""
                }`}
              >
                {it.n}
              </span>
              <div className="min-w-0">
                <h3 className="font-display font-medium text-[1.1875rem] text-ink">{it.title}</h3>
                <p
                  className={`mt-1.5 text-small leading-relaxed transition-all duration-300 ${
                    hover === i ? "text-ink-2 translate-x-1" : "text-ink-2"
                  }`}
                >
                  {it.text}
                </p>
              </div>
            </div>
          </Reveal>
        ))}
      </div>
      {/* the rule + its live copy chip */}
      <Reveal delay={items.length * 90}>
        <div className="mt-7 flex flex-wrap items-center gap-2.5">
          <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-ink-2">
            the rule — <span className="text-ink">proof, or it isn't reported</span>
          </p>
          <CopyChip value={RULE_TEXT} label="copy the rule" />
        </div>
      </Reveal>
    </div>
  );
}
