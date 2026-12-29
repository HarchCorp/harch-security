import type { ReactNode } from "react";
import Link from "next/link";
import { Aurora } from "@/components/fx/aurora";
import { HeroCanvas } from "@/components/fx/hero-canvas";
import { Reveal } from "@/components/reveal";
import { TextSplit } from "@/components/fx/text-split";
import { Ticker } from "@/components/fx/ticker";
import { Magnetic } from "@/components/fx/magnetic";
import { Tilt } from "@/components/fx/tilt";

/* Chantier 186-B — the solutions hero, alive. The paired hero grammar from
   components/page.tsx (chantier 137/142), reproduced faithfully for the
   solutions verticals and wired with the living layer: the H1 rises word
   by word, both CTAs are magnetic, the fold plate leans into the pointer,
   and a rotating truth line — items drawn from the page's own copy —
   rides under the status. Pages stay server components; this file needs
   no directive (it only composes client primitives). */

export function SolutionsHero({
  id,
  railLabel,
  kicker,
  title,
  titleAccent,
  sub,
  status,
  primary = { label: "Request access", href: "/demo" },
  secondary = { label: "See how it works", href: "/how-it-works" },
  truth,
  visual,
  tiltMax = 4,
  tiltGlare = true,
}: {
  /** section rail hooks (chantier 186 — the right-edge dots) */
  id?: string;
  railLabel?: string;
  kicker: string;
  title: string;
  titleAccent?: string;
  sub: string;
  status?: { label: string; note: string };
  primary?: { label: string; href: string };
  secondary?: { label: string; href: string };
  /** the rotating truth line — items must be existing copy from the page */
  truth?: { prefix?: string; items: string[] };
  visual: ReactNode;
  tiltMax?: number;
  tiltGlare?: boolean;
}) {
  return (
    <section
      id={id}
      data-rail-section={railLabel}
      className="bg-paper hairline-b relative overflow-hidden"
    >
      {/* the Atlas atmosphere — one soft aurora plane over the paper */}
      <Aurora />
      <div
        aria-hidden="true"
        className="pointer-events-none absolute right-0 top-0 h-full w-[46%] bg-dots-paper max-lg:opacity-40"
        style={{
          maskImage: "linear-gradient(to top right, black 8%, transparent 58%)",
          WebkitMaskImage: "linear-gradient(to top right, black 8%, transparent 58%)",
          opacity: 0.4,
        }}
      />
      <div className="container-h relative pt-12 lg:pt-16 pb-0">
        <div className="grid lg:grid-cols-[1.15fr_1fr] gap-10 lg:gap-14 items-start">
          <div className="min-w-0 pb-12 lg:pb-16">
            <Reveal>
              <p className="kicker mb-5 flex items-center gap-2">
                <span className="w-[7px] h-[7px] bg-ink inline-block" aria-hidden="true" />
                {kicker}
              </p>
            </Reveal>
            <Reveal delay={60}>
              {/* the two-tone h1 grammar (chantier 142 A1-12) — the accent
                  breaks to its own muted line; each line rises word by word */}
              <h1 className="display-1 !text-[clamp(2rem,3.4vw,3rem)] text-ink text-balance max-w-[36rem]">
                <TextSplit text={title} step={60} as="span" />
                {titleAccent && (
                  <span className="block text-ink-3">
                    <TextSplit text={titleAccent} step={40} delay={260} as="span" />
                  </span>
                )}
              </h1>
            </Reveal>
            <Reveal delay={140}>
              <p className="mt-6 text-[1.0625rem] leading-[1.65] text-ink-2 max-w-[34rem]">{sub}</p>
            </Reveal>
            <Reveal delay={200}>
              <div className="mt-7 flex flex-wrap gap-3">
                <Magnetic strength={5} scale>
                  <Link href={primary.href} className="btn-hero btn-hero-fill">
                    {primary.label}
                  </Link>
                </Magnetic>
                <Magnetic strength={4}>
                  <Link href={secondary.href} className="btn-hero btn-hero-line">
                    {secondary.label}
                  </Link>
                </Magnetic>
              </div>
            </Reveal>
            {status && (
              <Reveal delay={240}>
                <div className="mt-6 flex flex-wrap items-center gap-x-3 gap-y-1 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                  <span className="inline-block w-[6px] h-[6px] bg-ink-3" aria-hidden="true" />
                  <span>{status.label}</span>
                  <span>{status.note}</span>
                </div>
              </Reveal>
            )}
            {truth && (
              <Reveal delay={280}>
                <p className="mt-5 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                  {truth.prefix && <span>{truth.prefix} </span>}
                  <span className="text-ink">
                    <Ticker items={truth.items} interval={2100} />
                  </span>
                </p>
              </Reveal>
            )}
          </div>
          <Reveal delay={160} className="min-w-0 lg:pt-10 pb-10 lg:pb-14">
            {/* the fold plate — the hero card leans into the pointer */}
            <Tilt max={tiltMax} glare={tiltGlare} className="min-w-0">
              {visual}
            </Tilt>
            {/* the living hero field — the solutions-subpage canvas (a
                stepping route scene) as the band under the product card */}
            <div className="relative mt-6 h-[180px] sm:h-[220px] lg:h-[260px] border border-hairline-2 bg-paper overflow-hidden">
              <HeroCanvas height={260} />
              {/* the frame's corner ticks — the ways-card crop grammar */}
              {["tl", "tr", "bl", "br"].map((pos) => {
                const posCls =
                  pos === "tl" ? "top-2 left-2 border-t border-l"
                  : pos === "tr" ? "top-2 right-2 border-t border-r"
                  : pos === "bl" ? "bottom-2 left-2 border-b border-l"
                  : "bottom-2 right-2 border-b border-r";
                return (
                  <span key={pos} aria-hidden="true" className={`pointer-events-none absolute w-[14px] h-[14px] border-ink-2 opacity-60 ${posCls}`} />
                );
              })}
            </div>
          </Reveal>
        </div>
      </div>
    </section>
  );
}
