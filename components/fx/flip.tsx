"use client";

/* Chantier 186 — FlipCard: a two-faced card. Desktop flips on hover, touch
   flips on tap (a real button, aria-pressed, focusable — the front and back
   both read in the a11y tree as the flip state changes). 3D transform with
   the house backface treatment: the reverse is a paper-2 plate with the mono
   spec. */

import { useState, type ReactNode } from "react";
import { usePointerFine } from "@/components/fx/motion";

export function FlipCard({
  front,
  back,
  className = "",
  style,
}: {
  front: ReactNode;
  back: ReactNode;
  className?: string;
  style?: React.CSSProperties;
}) {
  const [flipped, setFlipped] = useState(false);
  const fine = usePointerFine();
  return (
    <div
      className={`flip-host ${fine ? "flip-hover" : "flip-tap"} ${className}`}
      style={style}
    >
      <button
        type="button"
        className={`flip-inner ${flipped ? "is-flipped" : ""}`}
        aria-pressed={flipped}
        aria-label="Flip the card"
        onClick={() => {
          if (!fine) setFlipped((f) => !f);
        }}
      >
        <span className="flip-face flip-front">{front}</span>
        <span className="flip-face flip-back" aria-hidden={!flipped}>
          {back}
        </span>
      </button>
    </div>
  );
}
