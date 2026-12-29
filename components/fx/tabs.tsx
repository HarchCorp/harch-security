"use client";

/* Chantier 186 — Tabs: a segmented control whose indicator is a real element
   that slides (measured with getBoundingClientRect — resize-safe), not a
   re-rendered border. Panels cross-fade with a 4px rise. Keyboard: arrow
   keys walk the strip, Home/End jump. */

import { useEffect, useLayoutEffect, useRef, useState, type ReactNode } from "react";

export type Tab = { id: string; label: string; panel: ReactNode };

export function Tabs({
  tabs,
  className = "",
  tone = "paper",
  dense = false,
}: {
  tabs: Tab[];
  className?: string;
  tone?: "paper" | "night";
  dense?: boolean;
}) {
  const [active, setActive] = useState(0);
  const stripRef = useRef<HTMLDivElement | null>(null);
  const indRef = useRef<HTMLSpanElement | null>(null);

  useLayoutEffect(() => {
    const strip = stripRef.current;
    const ind = indRef.current;
    if (!strip || !ind) return;
    const btn = strip.querySelector<HTMLButtonElement>(`[data-tab="${active}"]`);
    if (!btn) return;
    const sr = strip.getBoundingClientRect();
    const br = btn.getBoundingClientRect();
    ind.style.width = `${br.width}px`;
    ind.style.transform = `translateX(${br.left - sr.left}px)`;
  }, [active]);

  useEffect(() => {
    const strip = stripRef.current;
    if (!strip) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "ArrowRight") setActive((a) => Math.min(tabs.length - 1, a + 1));
      if (e.key === "ArrowLeft") setActive((a) => Math.max(0, a - 1));
      if (e.key === "Home") setActive(0);
      if (e.key === "End") setActive(tabs.length - 1);
    };
    strip.addEventListener("keydown", onKey);
    return () => strip.removeEventListener("keydown", onKey);
  }, [tabs.length]);

  return (
    <div data-tabs="" className={`tabs-root ${className}`} data-tone={tone}>
      <div ref={stripRef} className={`tabs-strip ${dense ? "tabs-dense" : ""}`} role="tablist">
        {tabs.map((t, i) => (
          <button
            key={t.id}
            type="button"
            role="tab"
            data-tab={i}
            aria-selected={i === active}
            tabIndex={i === active ? 0 : -1}
            className={`tabs-btn ${i === active ? "is-on" : ""}`}
            onClick={() => setActive(i)}
          >
            {t.label}
          </button>
        ))}
        <span ref={indRef} className="tabs-indicator" aria-hidden="true" />
      </div>
      <div className="tabs-panels">
        {tabs.map((t, i) => (
          <div
            key={t.id}
            role="tabpanel"
            className={`tabs-panel ${i === active ? "is-on" : ""}`}
            aria-hidden={i !== active}
            style={i === active ? undefined : { display: "none" }}
          >
            {t.panel}
          </div>
        ))}
      </div>
    </div>
  );
}
