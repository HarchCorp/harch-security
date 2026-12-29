"use client";

/* Chantier 186 — SectionRail: the sticky section index — ink dots at the
   right edge that track the fold you're in (IntersectionObserver on
   [data-rail-section]), click to travel, hover for the mono label.
   Desktop ≥1100px only (CSS-gated), invisible in print. */

import { useEffect, useState } from "react";

export function SectionRail() {
  const [items, setItems] = useState<{ id: string; label: string; on: boolean }[]>([]);

  useEffect(() => {
    const secs = Array.from(document.querySelectorAll<HTMLElement>("[data-rail-section]"));
    const list = secs.map((s, i) => ({
      id: s.id || `sec-${i}`,
      label: s.dataset.railSection || "",
      on: false,
    }));
    if (!list.length) return;
    setItems(list);

    const byId = new Map<string, number>();
    secs.forEach((s, i) => {
      if (!s.id) s.id = `sec-${i}`;
      byId.set(s.id, i);
    });

    const io = new IntersectionObserver(
      (es) => {
        setItems((prev) => {
          const next = [...prev];
          let anyOn = false;
          // pick the topmost intersecting section
          let topIdx = -1;
          for (const e of es) {
            if (!e.isIntersecting) continue;
            const idx = byId.get((e.target as HTMLElement).id);
            if (idx === undefined) continue;
            if (topIdx === -1 || idx < topIdx) topIdx = idx;
          }
          if (topIdx >= 0) {
            next.forEach((_, i) => (next[i] = { ...next[i], on: i === topIdx }));
            anyOn = true;
          }
          return anyOn ? next : prev;
        });
      },
      { rootMargin: "-30% 0px -55% 0px", threshold: 0 }
    );
    secs.forEach((s) => io.observe(s));
    return () => io.disconnect();
  }, []);

  if (!items.length) return null;
  return (
    <nav className="rail" aria-label="Sections">
      {items.map((it) => (
        <button
          key={it.id}
          type="button"
          className={`rail-dot ${it.on ? "is-on" : ""}`}
          data-label={it.label}
          aria-label={it.label}
          onClick={() => {
            document.getElementById(it.id)?.scrollIntoView({ behavior: "smooth", block: "start" });
          }}
        >
          <i />
        </button>
      ))}
    </nav>
  );
}
