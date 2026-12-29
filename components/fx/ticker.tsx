"use client";

/* Chantier 186 — Ticker: one line, many truths. Items rotate in place with
   a mask-slide (the outgoing rises out, the incoming rises in); pauses on
   hover; dots between beats. Reduced motion: static first item. */

import { useEffect, useRef, useState } from "react";
import { useMotionOK } from "@/components/fx/motion";

export function Ticker({
  items,
  interval = 2600,
  className = "",
}: {
  items: string[];
  interval?: number;
  className?: string;
}) {
  const [i, setI] = useState(0);
  const motionOK = useMotionOK();
  const paused = useRef(false);

  useEffect(() => {
    if (!motionOK || items.length < 2) return;
    const id = setInterval(() => {
      if (!paused.current) setI((v) => (v + 1) % items.length);
    }, interval);
    return () => clearInterval(id);
  }, [motionOK, interval, items.length]);

  return (
    <span
      data-ticker=""
      className={`ticker ${className}`}
      onPointerEnter={() => (paused.current = true)}
      onPointerLeave={() => (paused.current = false)}
    >
      {motionOK ? (
        <span className="ticker-window" key={i} aria-live="off">
          {items.map((t, k) => (
            <span key={k} className="ticker-item" aria-hidden={k !== i}>
              {t}
            </span>
          ))}
        </span>
      ) : (
        <span className="ticker-static">{items[0]}</span>
      )}
      <span className="sr-only-harch">{items.join(". ")}</span>
    </span>
  );
}
