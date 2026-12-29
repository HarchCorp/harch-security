"use client";

import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { ArrowRight } from "@/components/ui";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { Scramble } from "@/components/fx/scramble";
import { dateLong } from "@/lib/reading";
import type { ArticleData } from "@/lib/types";

/* Chantier 186 — the research index, alive. The essays grid carries the
   LabNotes grammar with the living layer wired in: the grid is a
   SpotlightGrid (each card a SpotCard, so the warm field tracks the
   cursor), heights equalize through items-stretch + h-full + the mt-auto
   meta row (the misaligned bottoms the home audit caught, fixed here the
   same way), and every title resolves from mechanical glyphs on hover.
   Client component: the /blog page keeps its metadata and stays server. */

export function EssayGrid({
  articles,
  covers,
}: {
  articles: ArticleData[];
  covers: Record<string, string>;
}) {
  return (
    <SpotlightGrid className="mt-6 grid md:grid-cols-3 gap-5 min-w-0 items-stretch">
      {articles.map((a, i) => (
        <Reveal key={a.slug} delay={i * 80} className="min-w-0 h-full">
          <Link href={`/blog/${a.slug}`} className="group block h-full min-w-0">
            <SpotCard className="rail-photo h-full flex flex-col min-w-0">
              <div className="rail-img">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img
                  src={covers[a.slug] ?? "/media/img/blog-zero-trust.webp"}
                  alt={`${a.title} — cover photograph`}
                  loading="lazy"
                />
                <div aria-hidden="true" className="duo-tint duo-tint-soft" />
                <div aria-hidden="true" className="photo-scrim" />
                <p className="absolute left-3.5 bottom-3 z-[3] font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-white/95 drop-shadow-[0_1px_6px_rgba(14,13,11,0.85)]">
                  {a.readingMinutes} min · essay
                </p>
              </div>
              <div className="p-5 min-w-0 flex flex-col flex-1">
                <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
                  {a.category}
                </p>
                <h3 className="mt-2.5 font-display font-medium text-[1.0625rem] md:text-[1.125rem] text-ink leading-snug group-hover:text-[#1a1817] transition-colors">
                  <Scramble text={a.title} trigger="hover" className="block" duration={520} />
                </h3>
                <p className="mt-2 text-small text-ink-2 leading-relaxed line-clamp-3">{a.dek}</p>
                <p className="mt-auto pt-5 flex items-center justify-between gap-3">
                  <span className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
                    {dateLong(a.date)}
                  </span>
                  <ArrowRight className="text-ink-3 group-hover:text-ink transition-all group-hover:translate-x-1 shrink-0" />
                </p>
              </div>
            </SpotCard>
          </Link>
        </Reveal>
      ))}
    </SpotlightGrid>
  );
}
