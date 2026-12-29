"use client";

/* Chantier 186 — StickyStack: a column of plates that pin as you scroll —
   each card sticks below the previous one's tail (top offset climbs by
   14px per layer), so a long story reads like a dealing deck. The wrapper
   reserves the full height; cards keep normal flow spacing. */

import type { ReactNode, CSSProperties } from "react";

export function StickyStack({ children, className = "", gapClass = "space-y-8" }: { children: ReactNode[]; className?: string; gapClass?: string }) {
  return (
    <div className={`stack-host ${gapClass} ${className}`}>
      {children.map((c, i) => (
        <div
          key={i}
          className="stack-item"
          style={{ "--stack-i": i } as CSSProperties}
        >
          {c}
        </div>
      ))}
    </div>
  );
}
