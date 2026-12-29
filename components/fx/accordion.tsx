"use client";

/* Chantier 186 — Accordion: the FAQ gets real. Rows open with a measured
   height transition (no max-height magic numbers), the plus icon rotates to
   a close, one row open at a time (the reference's discipline), full
   keyboard support (button semantics + aria-expanded), and the open panel
   gets the warm signal-soft wash. Reduced motion: instant open. */

import { useEffect, useRef, useState } from "react";

export type QA = { q: string; a: string };

export function Accordion({ items, tone = "paper" }: { items: QA[]; tone?: "paper" | "night" }) {
  const [open, setOpen] = useState<number | null>(0);
  const refs = useRef<(HTMLDivElement | null)[]>([]);

  useEffect(() => {
    refs.current.forEach((el, i) => {
      if (!el) return;
      if (i === open) {
        el.style.height = `${el.scrollHeight}px`;
        el.style.opacity = "1";
      } else {
        el.style.height = "0px";
        el.style.opacity = "0";
      }
    });
  }, [open]);

  return (
    <div data-accordion="" data-tone={tone} className={`acc-root ${tone === "night" ? "acc-night" : ""}`}>
      {items.map((it, i) => {
        const isOpen = open === i;
        return (
          <div key={it.q} className={`acc-row ${isOpen ? "is-open" : ""}`}>
            <button
              type="button"
              className="acc-btn"
              aria-expanded={isOpen}
              onClick={() => setOpen(isOpen ? null : i)}
            >
              <span className="acc-q">{it.q}</span>
              <span className="acc-x" aria-hidden="true">
                <i />
                <i />
              </span>
            </button>
            <div
              ref={(el) => {
                refs.current[i] = el;
              }}
              className="acc-panel"
              role="region"
            >
              <div className="acc-a">{it.a}</div>
            </div>
          </div>
        );
      })}
    </div>
  );
}
