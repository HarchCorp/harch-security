"use client";

import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn } from "@/components/ui";
import { PathScene } from "@/components/fx/atlas-scenes";
import { PhotoFrame } from "@/components/fx/photo";
import { DrawIn } from "@/components/fx/draw-in";
import { Magnetic } from "@/components/fx/magnetic";
import { Parallax } from "@/components/fx/parallax";
import { useState } from "react";

/* The attack, drawn (chantier 181 → 186: the chain, alive). The path scene
   now draws itself stroke by stroke on entry; the four stations are a live
   index — hovering a station lights its row and pins its ink rail, and the
   photo chip rides its own parallax INSIDE the plate (the chantier-181
   bleed that ate the curve's tail is gone). */

const STATIONS = [
  ["01", "Map the surface", "Every route, role and parameter — the estate as the attacker sees it, ranked by reach."],
  ["02", "Attack like them", "Recon, walk, chain — real techniques against live surfaces, inside the written scope."],
  ["03", "Prove everything", "Request, response, impact, origin line — each finding reproduced, not asserted."],
  ["04", "Guard the fix", "The fix drafted, merged, then retested — a finding only closes when it stays closed."],
];

export function AttackDrawn() {
  const [hover, setHover] = useState<number | null>(null);

  return (
    <section className="bg-paper relative overflow-hidden">
      <div className="container-h pt-section pb-section">
        <div className="grid lg:grid-cols-[1.1fr_0.9fr] gap-10 lg:gap-16 items-center min-w-0">
          {/* the scene plate — the whole chain on one canvas, drawn in */}
          <Reveal className="min-w-0 order-2 lg:order-1">
            <div className="relative">
              <div className="media-frame aspect-[16/10] bg-paper-2 w-full">
                <DrawIn dur={1800}>
                  <PathScene className="absolute inset-0 w-full h-full" />
                </DrawIn>
              </div>
              {/* the photo chip — the stakes, INSIDE the plate now: parallaxed,
                  captioned, never eating the path's tail again */}
              <Parallax speed={22} className="absolute right-3 bottom-3 z-[3] w-[24%] min-w-[110px]">
                <PhotoFrame
                  src="/media/img/cat-data.jpg"
                  alt="Data center roof photograph"
                  tint="soft"
                  scrim
                  className="aspect-[4/3] !rounded-[10px] !shadow-[0_18px_40px_-16px_rgba(22,19,14,0.45)]"
                >
                  <p className="absolute left-2.5 bottom-1.5 z-[3] font-mono text-[0.5rem] tracking-[0.12em] uppercase text-white/95 drop-shadow-[0_1px_6px_rgba(14,13,11,0.9)]">
                    your data
                  </p>
                </PhotoFrame>
              </Parallax>
            </div>
          </Reveal>

          {/* the four stations — a live index */}
          <div className="order-1 lg:order-2 min-w-0">
            <Reveal>
              <p className="pill-tag">The method</p>
              <h2 className="mt-5 display-2 !text-[clamp(1.9rem,3vw,2.75rem)] !leading-[1.12] text-ink">
                The whole chain,
                <br />
                drawn end&nbsp;to&nbsp;end.
              </h2>
              <p className="mt-4 text-[1.0625rem] leading-relaxed text-ink-2 max-w-[30rem]">
                A pentest is a story with four stations. The agents run all of
                them — and you watch every step with the evidence attached.
              </p>
            </Reveal>

            <div className="mt-8 space-y-0 min-w-0">
              {STATIONS.map(([n, t, b], i) => (
                <Reveal key={n} delay={i * 90}>
                  <div
                    className="relative flex gap-4 py-4 border-b border-hairline last:border-b-0 group min-w-0 cursor-default"
                    onPointerEnter={() => setHover(i)}
                    onPointerLeave={() => setHover(null)}
                    onFocus={() => setHover(i)}
                    onBlur={() => setHover(null)}
                  >
                    {/* the live rail */}
                    <span
                      aria-hidden="true"
                      className={`absolute left-[-14px] top-3 bottom-3 w-[3px] rounded-full transition-all duration-300 ${
                        hover === i ? "bg-ink opacity-100" : "bg-ink opacity-0"
                      }`}
                    />
                    <span
                      className={`num-badge !mt-0.5 flex-none transition-colors duration-300 ${
                        hover === i ? "!bg-ink !text-paper !border-ink" : ""
                      }`}
                    >
                      {n}
                    </span>
                    <div className="min-w-0">
                      <h3 className={`font-display font-medium text-[1.0625rem] transition-colors duration-300 ${hover === i ? "text-ink" : "text-ink"}`}>
                        {t}
                      </h3>
                      <p
                        className={`mt-1 text-small leading-relaxed transition-all duration-300 ${
                          hover === i ? "text-ink-2 translate-x-1" : "text-ink-2"
                        }`}
                      >
                        {b}
                      </p>
                    </div>
                  </div>
                </Reveal>
              ))}
            </div>

            <Reveal delay={120}>
              <div className="mt-7 flex flex-wrap gap-3">
                <Magnetic strength={5} scale>
                  <Btn href="/how-it-works" variant="primary" arrow>
                    How a run works
                  </Btn>
                </Magnetic>
                <Magnetic strength={4}>
                  <Link href="/blog/the-offensive-turn" className="btn btn-ghost">
                    Read the letter
                  </Link>
                </Magnetic>
              </div>
            </Reveal>
          </div>
        </div>
      </div>
    </section>
  );
}
