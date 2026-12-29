"use client";

/* Chantier 186 — TextSplit: a headline cut into words; each word rises out
   of its own mask with the house stagger when the line enters the viewport.
   The words are real text (screen readers read the sentence, not letters);
   only the wrapper is aria-composed. Reduced-motion: the sentence renders
   in place, untouched. */

import { useEffect, useRef, useState, type CSSProperties } from "react";
import { useInViewOnce, useMotionOK } from "@/components/fx/motion";

type Props = {
  text: string;
  className?: string;
  /** base stagger delay ms per word */
  step?: number;
  /** initial delay ms */
  delay?: number;
  as?: "h1" | "h2" | "h3" | "p" | "span" | "div";
  /** split level: words or characters */
  by?: "words" | "chars";
};

export function TextSplit({ text, className = "", step = 55, delay = 0, as: Tag = "span", by = "words" }: Props) {
  const ref = useRef<HTMLElement | null>(null);
  const inView = useInViewOnce(ref);
  const motionOK = useMotionOK();
  const units = by === "chars" ? Array.from(text) : text.split(" ");

  return (
    <Tag
      // eslint-disable-next-line @typescript-eslint/no-explicit-any
      ref={ref as any}
      className={`tsplit ${className}`}
      data-live={inView && motionOK ? "" : undefined}
      style={{ "--ts-step": `${step}ms`, "--ts-delay": `${delay}ms` } as CSSProperties}
    >
      {units.map((u, i) => (
        <span key={`${u}-${i}`} className="ts-mask" aria-hidden={motionOK ? true : undefined}>
          <span className="ts-unit" style={{ "--ts-i": i } as CSSProperties}>
            {u === " " ? "\u00A0" : u}
            {by === "words" && i < units.length - 1 ? "\u00A0" : ""}
          </span>
        </span>
      ))}
      {motionOK ? <span className="sr-only-harch">{text}</span> : null}
    </Tag>
  );
}
