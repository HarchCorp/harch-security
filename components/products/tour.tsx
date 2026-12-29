"use client";

/* Tour — the product-tour pattern shared by the platform pages (chantier 128,
   decontaminated 185): a sticky scroll-spy rail on the left, long Atlas blocks
   on the right. Each block carries a plate passed by its page — a real
   photograph or a drawn scene in a media-frame, never a simulated product
   window. The rail tracks which block crosses the upper band of the viewport;
   clicking a stop scrolls its block into view — auto, not smooth, when the
   visitor prefers reduced motion. The plate in each block renders
   unconditionally; only the heading cluster reveals, so the illustrations
   never depend on an observer transition to be seen.

   Chantier 186 — the tour comes alive: the rail labels resolve from glyphs
   on hover (Scramble), the Explore button leans toward the cursor (Magnetic),
   and each plate carries the registration ticks. Content untouched. */

import { useEffect, useRef, useState, type ReactNode } from "react";
import { Btn } from "@/components/ui";
import { Reveal } from "@/components/reveal";
import { Scramble } from "@/components/fx/scramble";
import { Magnetic } from "@/components/fx/magnetic";

export type TourItem = {
  /** anchor id of the demo block */
  id: string;
  /** rail label — short, mono, uppercase */
  label: string;
  /** block heading */
  h3: string;
  blurb: string;
  /** href for the ghost Explore button */
  explore: string;
  /** the block's plate — a photo plate or a drawn scene in a media-frame,
      rendered unconditionally */
  plate: ReactNode;
};

export function Tour({ items }: { items: TourItem[] }) {
  const [active, setActive] = useState(items[0]?.id ?? "");
  const blocksRef = useRef<(HTMLElement | null)[]>([]);
  const idsKey = items.map((it) => it.id).join("|");

  /* scroll-spy — a block is current while it crosses the band between 30% and
     45% of the viewport. When two neighbours straddle the band, the later one
     (the stop you've scrolled into) wins. Reduced motion changes nothing here:
     the spy tracks position, not animation. */
  useEffect(() => {
    if (typeof IntersectionObserver === "undefined") return;
    const ordered = idsKey ? idsKey.split("|") : [];
    const inBand = new Set<string>();
    const io = new IntersectionObserver(
      (entries) => {
        for (const e of entries) {
          const id = (e.target as HTMLElement).getAttribute("id");
          if (!id) continue;
          if (e.isIntersecting) inBand.add(id);
          else inBand.delete(id);
        }
        if (inBand.size === 0) return;
        let current: string | undefined;
        for (const id of ordered) {
          if (inBand.has(id)) current = id;
        }
        if (current) setActive(current);
      },
      { rootMargin: "-30% 0px -55% 0px" }
    );
    for (const el of blocksRef.current) {
      if (el) io.observe(el);
    }
    return () => io.disconnect();
  }, [idsKey]);

  const goTo = (index: number) => {
    const el = blocksRef.current[index];
    if (!el) return;
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    el.scrollIntoView({ behavior: reduced ? "auto" : "smooth", block: "start" });
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-[260px_1fr] gap-12 items-start">
      {/* the rail — scroll-spy stops (horizontal strip below lg; min-w-0 so the
          nowrap buttons never force the mobile grid track wider than the
          viewport — they scroll inside the rail instead) */}
      <div className="self-start lg:sticky lg:top-28 min-w-0 w-full">
        <nav aria-label="Product tour">
          <p className="kicker mb-4 hidden lg:block">The tour</p>
          <ol className="flex lg:flex-col gap-1 overflow-x-auto lg:overflow-visible -mx-1 px-1 max-w-full">
            {items.map((it, i) => {
              const isActive = it.id === active;
              return (
                <li key={it.id} className="shrink-0">
                  <button
                    type="button"
                    onClick={() => goTo(i)}
                    aria-current={isActive ? "true" : undefined}
                    className={`w-full text-left whitespace-nowrap border-l-2 pl-3 pr-4 py-2 font-mono text-[0.75rem] tracking-[0.1em] uppercase transition-colors duration-200 ${
                      isActive
                        ? "border-acid text-ink"
                        : "border-transparent text-ink-3 hover:text-ink-2"
                    }`}
                  >
                    <span className="mr-2.5 opacity-60" aria-hidden="true">
                      {String(i + 1).padStart(2, "0")}
                    </span>
                    <Scramble text={it.label} trigger="hover" duration={420} />
                  </button>
                </li>
              );
            })}
          </ol>
        </nav>
      </div>

      {/* the demo blocks */}
      <div className="min-w-0 flex flex-col gap-16 lg:gap-24">
        {items.map((it, i) => (
          <section
            key={it.id}
            id={it.id}
            aria-labelledby={`${it.id}-title`}
            ref={(el) => {
              blocksRef.current[i] = el;
            }}
            className="scroll-mt-24"
          >
            {/* heading cluster — the only part that reveals */}
            <Reveal delay={i * 90}>
              <div className="max-w-xl">
                <h3
                  id={`${it.id}-title`}
                  className="font-display font-medium text-[1.75rem] leading-[1.15] text-ink"
                >
                  {it.h3}
                </h3>
                <p className="mt-3 text-body muted-2">{it.blurb}</p>
                <div className="mt-5">
                  <Magnetic strength={4}>
                    <Btn href={it.explore} variant="ghost">
                      Explore
                    </Btn>
                  </Magnetic>
                </div>
              </div>
            </Reveal>

            {/* the plate — a photo or a drawn scene, renders unconditionally;
                the registration ticks frame it (chantier 186) */}
            <div className="relative mt-8 min-w-0">
              <span aria-hidden="true" className="tick tick-tl" />
              <span aria-hidden="true" className="tick tick-br" />
              {it.plate}
            </div>
          </section>
        ))}
      </div>
    </div>
  );
}
