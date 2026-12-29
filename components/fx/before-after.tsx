"use client";

/* Chantier 186 — BeforeAfter: the drag comparison plate — a claim on the
   left, its proof on the right, one ink handle riding the seam. Pointer +
   touch + keyboard (role=slider, arrows step 4%). The seam line and the
   handle read as house chrome: hairline, mono labels, no glass. */

import { useEffect, useRef, useState, type ReactNode } from "react";
import { useMotionOK } from "@/components/fx/motion";

export function BeforeAfter({
  before,
  after,
  labelBefore = "before",
  labelAfter = "after",
  className = "",
  initial = 62,
}: {
  before: ReactNode;
  after: ReactNode;
  labelBefore?: string;
  labelAfter?: string;
  className?: string;
  initial?: number;
}) {
  const ref = useRef<HTMLDivElement | null>(null);
  const [pos, setPos] = useState(initial);
  const [dragging, setDragging] = useState(false);
  const motionOK = useMotionOK();

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const setFromClientX = (x: number) => {
      const r = el.getBoundingClientRect();
      setPos(Math.min(100, Math.max(0, ((x - r.left) / r.width) * 100)));
    };
    const onMove = (e: PointerEvent) => {
      if (!dragging) return;
      setFromClientX(e.clientX);
    };
    const onUp = () => setDragging(false);
    if (dragging) {
      window.addEventListener("pointermove", onMove, { passive: true });
      window.addEventListener("pointerup", onUp);
      window.addEventListener("pointercancel", onUp);
    }
    return () => {
      window.removeEventListener("pointermove", onMove);
      window.removeEventListener("pointerup", onUp);
      window.removeEventListener("pointercancel", onUp);
    };
  }, [dragging]);

  const step = (d: number) => setPos((p) => Math.min(100, Math.max(0, p + d)));

  return (
    <div
      ref={ref}
      data-ba=""
      className={`ba-host ${className}`}
      onPointerDown={(e) => {
        const r = e.currentTarget.getBoundingClientRect();
        setPos(Math.min(100, Math.max(0, ((e.clientX - r.left) / r.width) * 100)));
        setDragging(true);
      }}
    >
      <div className="ba-after">{after}</div>
      <div className="ba-before" style={{ clipPath: `inset(0 ${100 - pos}% 0 0)` }}>
        {before}
      </div>
      <div className="ba-seam" style={{ left: `${pos}%` }}>
        <span className="ba-line" />
        <button
          type="button"
          className="ba-handle"
          role="slider"
          aria-label={`Comparison: ${labelBefore} versus ${labelAfter}`}
          aria-valuenow={Math.round(pos)}
          aria-valuemin={0}
          aria-valuemax={100}
          onKeyDown={(e) => {
            if (e.key === "ArrowLeft") step(-4);
            if (e.key === "ArrowRight") step(4);
            if (e.key === "Home") setPos(0);
            if (e.key === "End") setPos(100);
          }}
          tabIndex={0}
        >
          <svg width="18" height="12" viewBox="0 0 18 12" fill="none" aria-hidden="true">
            <path d="M6 1 1.5 6 6 11M12 1l4.5 5L12 11" stroke="currentColor" strokeWidth="1.5" strokeLinecap="square" />
          </svg>
        </button>
      </div>
      <span className="ba-tag ba-tag-l">{labelBefore}</span>
      <span className="ba-tag ba-tag-r">{labelAfter}</span>
      {motionOK && dragging && <span className="ba-cue" aria-hidden="true" />}
    </div>
  );
}
