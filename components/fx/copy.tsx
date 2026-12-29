"use client";

/* Chantier 186 — CopyChip: click-to-copy with a two-state morph — the label
   resolves into "copied" and a checkmark holds for a beat, then falls back.
   One timeout, cleaned. */

import { useEffect, useRef, useState } from "react";

export function CopyChip({
  value,
  label = "copy",
  className = "",
}: {
  value: string;
  label?: string;
  className?: string;
}) {
  const [done, setDone] = useState(false);
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);

  useEffect(() => () => {
    if (timer.current) clearTimeout(timer.current);
  }, []);

  return (
    <button
      type="button"
      className={`copy-chip ${done ? "is-done" : ""} ${className}`}
      aria-label={`Copy ${value}`}
      onClick={() => {
        navigator.clipboard?.writeText(value).catch(() => {});
        setDone(true);
        if (timer.current) clearTimeout(timer.current);
        timer.current = setTimeout(() => setDone(false), 1400);
      }}
    >
      <span className="copy-label">{done ? "copied" : label}</span>
      <span className="copy-icon" aria-hidden="true">
        {done ? (
          <svg width="11" height="11" viewBox="0 0 12 12" fill="none">
            <path d="M2 6.5 4.8 9 10 3.5" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
          </svg>
        ) : (
          <svg width="11" height="11" viewBox="0 0 12 12" fill="none">
            <rect x="3.6" y="3.6" width="7" height="7" stroke="currentColor" strokeWidth="1.2" />
            <path d="M8.4 1.4H1.4v7" stroke="currentColor" strokeWidth="1.2" />
          </svg>
        )}
      </span>
    </button>
  );
}
