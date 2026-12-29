"use client";

/* The compare rows, alive (chantier 186). The numbered rows — the seven
   questions at night, the three limits on paper — keep the shared FeatureRow
   grammar exactly and gain the hover-rail station pattern: the rail pins to
   the hovered row, the numeral inks (creams, at night), the text leans a
   pixel in. The hairline separators the page's original wrappers carried
   are rendered by `separated`; nothing hides, nothing moves permanently. */

import { useState } from "react";
import { Reveal } from "@/components/reveal";

export type LiveRow = { n: string; title: string; text: string };

export function HoverRows({
  rows,
  night = false,
  separated = false,
  className = "",
}: {
  rows: LiveRow[];
  night?: boolean;
  separated?: boolean;
  className?: string;
}) {
  const [hover, setHover] = useState<number | null>(null);
  return (
    <div className={`min-w-0 ${className}`}>
      {rows.map((r, i) => (
        <Reveal key={r.n} delay={i * 70}>
          <div
            className={`relative flex gap-5 sm:gap-7 py-7 group min-w-0 cursor-default ${
              separated
                ? night
                  ? "border-b border-nline last:border-b-0"
                  : "border-b border-hairline last:border-b-0"
                : ""
            }`}
            onPointerEnter={() => setHover(i)}
            onPointerLeave={() => setHover(null)}
          >
            {/* the live rail — the row's pin, arrived with the pointer */}
            <span
              aria-hidden="true"
              className={`absolute left-[-12px] top-4 bottom-4 w-[3px] rounded-full transition-all duration-300 ${
                night ? "bg-cream" : "bg-ink"
              } ${hover === i ? "opacity-100" : "opacity-0"}`}
            />
            <span
              className={`font-mono text-[0.8125rem] pt-1.5 shrink-0 transition-colors duration-300 ${
                night
                  ? hover === i
                    ? "text-cream"
                    : "text-cream-3"
                  : hover === i
                    ? "text-ink"
                    : "text-ink-3"
              }`}
            >
              {r.n}
            </span>
            <div className="min-w-0">
              <p className={`font-display text-[1.1875rem] mb-2 ${night ? "text-cream" : "text-ink"}`}>
                {r.title}
              </p>
              <p
                className={`text-small leading-relaxed max-w-xl muted-2 transition-transform duration-300 ${
                  hover === i ? "translate-x-1" : ""
                }`}
              >
                {r.text}
              </p>
            </div>
          </div>
        </Reveal>
      ))}
    </div>
  );
}
