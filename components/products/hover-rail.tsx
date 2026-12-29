"use client";

/* Chantier 186 — HoverRail: a numbered list as a live index. Hovering a row
   lights its ink rail and slides the body (the attack-drawn grammar); the
   numbers invert. Works on paper and on the night bands. Reduced motion and
   touch: the rows are plain rows. */

import { useState } from "react";
import { Reveal } from "@/components/reveal";

export function HoverRail({
  items,
  tone = "paper",
  className = "",
}: {
  items: { n: string; title: string; text: string }[];
  tone?: "paper" | "night";
  className?: string;
}) {
  const [hover, setHover] = useState<number | null>(null);
  const night = tone === "night";
  return (
    <div className={`min-w-0 ${className}`}>
      {items.map((it, i) => (
        <Reveal key={it.n} delay={i * 80}>
          <div
            className={`relative flex gap-4 sm:gap-6 py-6 border-b group min-w-0 cursor-default last:border-b-0 ${
              night ? "border-nline" : "border-hairline"
            }`}
            onPointerEnter={() => setHover(i)}
            onPointerLeave={() => setHover(null)}
            onFocus={() => setHover(i)}
            onBlur={() => setHover(null)}
          >
            {/* the live rail */}
            <span
              aria-hidden="true"
              className={`absolute left-[-14px] top-4 bottom-4 w-[3px] rounded-full transition-all duration-300 ${
                hover === i
                  ? night
                    ? "bg-cream opacity-100"
                    : "bg-ink opacity-100"
                  : "opacity-0"
              }`}
            />
            <span
              className={`font-mono text-[0.8125rem] pt-1.5 shrink-0 transition-colors duration-300 ${
                night ? "text-cream-3" : "text-ink-3"
              }`}
            >
              {it.n}
            </span>
            <div className="min-w-0">
              <p
                className={`font-display text-[1.1875rem] mb-2 transition-colors duration-300 ${
                  night ? "text-cream" : "text-ink"
                }`}
              >
                {it.title}
              </p>
              <p
                className={`text-small leading-relaxed max-w-xl transition-all duration-300 ${
                  hover === i ? "translate-x-1" : ""
                } ${night ? "muted-2" : "muted-2"}`}
              >
                {it.text}
              </p>
            </div>
          </div>
        </Reveal>
      ))}
    </div>
  );
}
