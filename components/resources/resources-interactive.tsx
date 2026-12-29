"use client";

import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { SpotlightGrid, SpotCard } from "@/components/fx/spotlight";
import { Scramble } from "@/components/fx/scramble";
import { categoryTail, exhibitTotal, headings, pad2 } from "@/lib/reading";
import type { ArticleData } from "@/lib/types";

/* Chantier 186 — the manual cover, alive. The guides grid gets the same
   treatment as the research index: a SpotlightGrid of SpotCards (the warm
   cursor field), equalized heights (items-stretch + h-full + flex column,
   the LabNotes fix), and titles that resolve from glyphs on hover. The
   structure line under each title keeps computing the guide's real
   anatomy — sections, exhibits, workflow — from the content itself.
   Client component: /resources keeps its metadata and stays server. */

function structureStats(g: ArticleData): string {
  const secs = headings(g).length;
  const ex = exhibitTotal(g);
  const wf = g.sections.filter((s) => s.type === "steps").length;
  return [
    `${pad2(secs)} sections`,
    `${pad2(ex)} exhibits`,
    wf > 0 ? `${wf} workflow` : null,
  ]
    .filter(Boolean)
    .join(" · ")
    .toUpperCase();
}

export function GuidesGrid({
  guides,
  imgs,
}: {
  guides: ArticleData[];
  imgs: Record<string, string>;
}) {
  return (
    <SpotlightGrid className="grid md:grid-cols-2 lg:grid-cols-3 gap-5 min-w-0 items-stretch">
      {guides.map((g, i) => (
        <Reveal key={g.slug} delay={i * 70} className="min-w-0 h-full">
          <Link href={`/resources/${g.slug}`} className="group block h-full min-w-0">
            <SpotCard className="rail-photo h-full flex flex-col min-w-0">
              <div className="rail-img">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img
                  src={imgs[g.slug] ?? "/media/img/cat-operations.jpg"}
                  alt={`${g.title} — cover photograph`}
                  loading="lazy"
                />
                <div aria-hidden="true" className="duo-tint duo-tint-soft" />
                <div aria-hidden="true" className="photo-scrim" />
                <p className="absolute left-3.5 bottom-3 z-[3] font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-white/95 drop-shadow-[0_1px_6px_rgba(14,13,11,0.85)]">
                  {pad2(g.readingMinutes)} min · field guide
                </p>
              </div>
              <div className="p-5 min-w-0 flex flex-col flex-1">
                <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
                  Field guide <span aria-hidden="true" className="text-ink-3/60">/</span>{" "}
                  <span className="text-[#52525b]">{categoryTail(g.category)}</span>
                </p>
                <h2 className="mt-2.5 font-display font-medium text-[1.125rem] md:text-[1.1875rem] text-ink leading-snug group-hover:text-[#1a1817] transition-colors">
                  <Scramble text={g.title} trigger="hover" className="block" duration={520} />
                </h2>
                <p className="mt-auto pt-4 font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink-3">
                  {structureStats(g)}
                </p>
              </div>
            </SpotCard>
          </Link>
        </Reveal>
      ))}
    </SpotlightGrid>
  );
}
