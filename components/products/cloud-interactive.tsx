"use client";

/* Chantier 186 — the cloud page's living sections. The fold was called out
   as ugly/boring, so it gets the richest treatment on the family: a custom
   hero (same asymmetric split grammar, same copy, same bleeding window as
   the shared PageHero split branch) whose headline rises word by word, whose
   CTAs are magnetic, whose truth line ticks the three stops, and whose
   attack-path scene draws itself while the server-room loop floats inside
   the plate. Below it, the estate seam: the drag comparison between the
   alert dump and the ranked route, built typographically (the
   report-compare grammar — no invented data, only the page's own words).
   Every word is the page's own. */

import { Reveal } from "@/components/reveal";
import { Aurora } from "@/components/fx/aurora";
import { TextSplit } from "@/components/fx/text-split";
import { Ticker } from "@/components/fx/ticker";
import { DrawIn } from "@/components/fx/draw-in";
import { Parallax } from "@/components/fx/parallax";
import { HoverVideo } from "@/components/fx/hover-video";
import { BeforeAfter } from "@/components/fx/before-after";
import { PathScene } from "@/components/fx/atlas-scenes";
import { HeroCtas } from "@/components/products/hero-ctas";

/* the three stops through the estate — the tour headings, verbatim */
const STOPS = ["one graph", "ranked by reach", "cut at the choke point"];

export function CloudHero() {
  return (
    <section className="bg-paper hairline-b relative overflow-hidden">
      {/* the Atlas atmosphere — one soft aurora plane over the paper */}
      <Aurora />
      {/* the dotted panel behind the window — the reference's light field */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute right-0 top-16 bottom-0 w-[60%] bg-dots-paper max-lg:top-8 max-lg:w-[52%] max-lg:opacity-40"
        style={{
          maskImage: "linear-gradient(to left, black 55%, transparent 96%)",
          WebkitMaskImage: "linear-gradient(to left, black 55%, transparent 96%)",
          opacity: 0.4,
        }}
      />
      <div className="relative pt-10 lg:pt-12 pb-0 container-h lg:px-10 lg:min-h-[1100px]">
        {/* the window — absolutely placed like the reference: begins below the
            headline baseline at ~x34%, and bleeds off the right viewport edge */}
        <Reveal delay={180} className="lg:absolute lg:top-[390px] lg:left-[40%] lg:right-[-5rem] z-0">
          <div className="relative">
            <div className="relative overflow-hidden max-lg:h-[320px] sm:max-lg:h-[360px]">
              {/* the estate, drawn as routes — now stroke by stroke, with the
                  real server room floating INSIDE the plate */}
              <div className="relative media-frame aspect-[16/10] bg-paper-2">
                <DrawIn dur={1700}>
                  <PathScene className="absolute inset-0 w-full h-full" />
                </DrawIn>
                <span aria-hidden="true" className="tick tick-tl" />
                <span aria-hidden="true" className="tick tick-br" />
                <Parallax speed={16} className="hidden sm:block absolute bottom-4 right-4 z-[4] w-[136px] lg:w-[156px]">
                  <HoverVideo
                    src="/media/video/loop-serverroom.mp4"
                    poster="/media/video/loop-serverroom-poster.webp"
                    caption="live · the estate, read-only"
                    className="!rounded-[10px] aspect-[4/3] w-full !shadow-[0_16px_36px_-14px_rgba(22,19,14,0.5)]"
                  />
                </Parallax>
              </div>
              <div
                aria-hidden="true"
                className="lg:hidden pointer-events-none absolute inset-x-0 bottom-0 h-[96px]"
                style={{ background: "linear-gradient(to bottom, transparent, var(--color-paper))" }}
              />
            </div>
          </div>
        </Reveal>
        <div className="relative z-10 grid gap-8 lg:max-w-[52%] lg:pt-2">
          <div className="min-w-0 max-w-[44rem]">
            <Reveal delay={60}>
              <h1 className="display-xl text-ink text-balance">
                <TextSplit text="The paths that reach" step={70} as="span" />
                <br />
                <span className="text-ink-3">
                  <TextSplit text="your data." step={40} delay={280} as="span" />
                </span>
              </h1>
            </Reveal>
            <Reveal delay={140}>
              <p className="mt-5 text-[1.0625rem] leading-[1.6] text-ink-2 max-w-[27rem]">
                A public bucket means nothing until you know what can reach it. The cloud graph —
                planned — joins exposure, identities and permissions into ranked, multi-hop routes.
              </p>
            </Reveal>
            <Reveal delay={200}>
              <div className="mt-6 flex flex-wrap gap-3">
                <HeroCtas />
              </div>
            </Reveal>
            <Reveal delay={240}>
              <div className="mt-5 flex flex-wrap items-center gap-x-3 gap-y-1 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3 max-w-[26rem]">
                <span className="flex items-center gap-2.5">
                  <span className="inline-block w-[6px] h-[6px] bg-[var(--color-ink-3)]" aria-hidden="true" />
                  <span>Planned — ships after the core attack loop proves out</span>
                </span>
              </div>
            </Reveal>
            {/* the truth line — the three stops, ticking */}
            <Reveal delay={270}>
              <p className="mt-3 flex flex-wrap items-center gap-x-2 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                <span className="text-ink-2">the estate —</span>
                <span className="text-ink">
                  <Ticker items={STOPS} interval={2200} />
                </span>
              </p>
            </Reveal>
          </div>
        </div>
      </div>
    </section>
  );
}

/* ------------------------------------------------------- the estate seam -- */

/* The drag comparison the section's own words promise: scanners dump alerts,
   attackers walk routes. Both plates are typographic skeletons built only
   from the page's copy — the six feeds, the route labels, the choke point.
   No invented numbers, no fake data (the report-compare grammar). */

function AlertDumpPlate() {
  const FEEDS = ["exposure", "iam", "network", "workloads", "identities", "data stores"];
  const widths = [86, 64, 92, 58, 74, 68];
  return (
    <div className="absolute inset-0 bg-paper-3 p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">
          the scanner dump
        </span>
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-err-n/70">
          thousands of alerts
        </span>
      </div>
      <div className="mt-2 space-y-2.5">
        {FEEDS.map((f, i) => (
          <div key={f} className="flex items-center gap-3">
            <span className="w-[5.5rem] font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">
              {f}
            </span>
            <div className="h-2.5 rounded-sm bg-ink/15 flex-1 overflow-hidden">
              <div className="h-full rounded-sm bg-ink/25" style={{ width: `${widths[i]}%` }} />
            </div>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        thousands of standalone misconfigurations · what to fix first?
      </p>
    </div>
  );
}

function RankedRoutePlate() {
  const HOPS = ["your api", "weak link", "the data", "exposure"];
  return (
    <div className="absolute inset-0 bg-paper p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2">
          the cloud graph
        </span>
        <span className="inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ok">
          <span className="inline-block h-1.5 w-1.5 rounded-full bg-ok" /> one list — ranked by reach
        </span>
      </div>
      <div className="mt-2 space-y-2.5">
        {HOPS.map((h, i) => (
          <div key={h} className="flex items-center gap-3">
            <span className="font-mono text-[0.5625rem] text-ink-3">0{i + 1}</span>
            <div
              className={`h-2.5 rounded-sm ${i === 1 ? "bg-ink" : "bg-ink/45"}`}
              style={{ width: `${[64, 92, 78, 56][i]}%` }}
            />
            <span
              className={`font-mono text-[0.5625rem] tracking-[0.06em] ${
                i === 1 ? "text-ink" : "text-ink-2"
              }`}
            >
              {h}
            </span>
          </div>
        ))}
      </div>
      <div className="mt-3 rounded-md border border-hairline bg-paper-2 px-3 py-2.5 flex items-center gap-2 self-start">
        <svg width="11" height="11" viewBox="0 0 16 16" fill="none" aria-hidden="true">
          <path d="M3 8.4 6.2 11.6 13 4.8" stroke="var(--color-ink)" strokeWidth="2" strokeLinecap="round" />
        </svg>
        <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-2">
          cut at the choke point — the whole route dies
        </span>
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        the cheapest cut that kills the route · the paths set the order
      </p>
    </div>
  );
}

export function EstateCompare() {
  return (
    <div className="relative max-w-5xl mx-auto min-w-0">
      <BeforeAfter
        before={<AlertDumpPlate />}
        after={<RankedRoutePlate />}
        labelBefore="the alert dump"
        labelAfter="the ranked route"
        initial={44}
        className="aspect-[16/10] md:aspect-[16/8]"
      />
      <p className="mt-3 text-center font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
        typographic plates — drag the seam between the counters and the route
      </p>
    </div>
  );
}
