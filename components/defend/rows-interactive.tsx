"use client";

/* The defend rows, alive (chantier 186). The numbered rows keep the shared
   FeatureRow grammar exactly — mono numeral, display title, small text, same
   spacing — and gain the hover-rail station pattern the home's method band
   uses: an ink (cream, at night) rail pins to the left of the hovered row,
   the numeral inks and the text leans a pixel in. Touch and reduced-motion
   visitors read the rows exactly as before; nothing hides, nothing moves
   permanently. */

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
  /** render the hairline separators the page's original wrappers carried */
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
            {/* the live rail — the row's ink pin, arrived with the pointer */}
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
