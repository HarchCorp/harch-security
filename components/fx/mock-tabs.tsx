"use client";

/* MockTabs — the operable tab system for simulated windows (chantier 129).
   Real buttons, real ARIA, arrow-key navigation. Tone vars adapt to the host:
   --tab-dim / --tab-lit / --tab-accent / --sep / --tab-hi.
   `tabs` = [{ id, label, count? }]; active state owned by the parent mock so
   panels can live anywhere in the window layout.
   When the strip overflows (mobile), a right-edge fade hints the swipe. */

import { useCallback, useEffect, useRef, type KeyboardEvent } from "react";

export type MockTab = { id: string; label: string; count?: number };

export function MockTabs({
  tabs,
  active,
  onChange,
  label = "View switcher",
  className = "",
}: {
  tabs: MockTab[];
  active: string;
  onChange: (id: string) => void;
  label?: string;
  className?: string;
}) {
  const rowRef = useRef<HTMLDivElement | null>(null);

  /* overflow fade: only while the strip actually scrolls and isn't at its end */
  useEffect(() => {
    const row = rowRef.current;
    if (!row) return;
    const check = () => {
      const over = row.scrollWidth > row.clientWidth + 1;
      const atEnd = row.scrollLeft + row.clientWidth >= row.scrollWidth - 1;
      row.classList.toggle("mtab-more", over && !atEnd);
    };
    check();
    row.addEventListener("scroll", check, { passive: true });
    const t = window.setTimeout(check, 400);
    return () => {
      row.removeEventListener("scroll", check);
      window.clearTimeout(t);
    };
  }, [tabs]);

  const onKey = useCallback(
    (e: KeyboardEvent<HTMLButtonElement>) => {
      const i = tabs.findIndex((t) => t.id === active);
      let next = -1;
      if (e.key === "ArrowRight") next = (i + 1) % tabs.length;
      else if (e.key === "ArrowLeft") next = (i - 1 + tabs.length) % tabs.length;
      else if (e.key === "Home") next = 0;
      else if (e.key === "End") next = tabs.length - 1;
      if (next >= 0) {
        e.preventDefault();
        onChange(tabs[next].id);
        (e.currentTarget.parentElement?.children[next] as HTMLElement | undefined)?.focus();
      }
    },
    [tabs, active, onChange]
  );

  return (
    <div ref={rowRef} className={`mtab-row ${className}`} role="tablist" aria-label={label}>
      {tabs.map((t) => (
        <button
          key={t.id}
          role="tab"
          id={`mt-${t.id}`}
          aria-selected={active === t.id}
          aria-controls={`mp-${t.id}`}
          tabIndex={active === t.id ? 0 : -1}
          onClick={() => onChange(t.id)}
          onKeyDown={onKey}
          className="mtab"
          type="button"
        >
          {t.label}
          {typeof t.count === "number" && <span className="opacity-55 ml-1">{t.count}</span>}
        </button>
      ))}
    </div>
  );
}

/* TabPanel — the panel body, keyed so it re-mounts and re-plays .mpanel */
export function TabPanel({ id, active, children, className = "" }: { id: string; active: string; children: React.ReactNode; className?: string }) {
  if (id !== active) return null;
  return (
    <div id={`mp-${id}`} role="tabpanel" aria-labelledby={`mt-${id}`} tabIndex={0} className={`mpanel outline-none ${className}`}>
      {children}
    </div>
  );
}
