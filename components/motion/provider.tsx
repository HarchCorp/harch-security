"use client";

import { MotionConfig } from "motion/react";
import type { ReactNode } from "react";

/* chantier 188 — one MotionConfig at the root. "user" means the entire
   Motion pass yields to prefers-reduced-motion automatically: transforms
   and layout morphs are skipped, opacity still allowed — the same
   contract the five CSS guards in globals.css already keep. One flag,
   obeyed by every instrument in the score. */
export function MotionProvider({ children }: { children: ReactNode }) {
  return <MotionConfig reducedMotion="user">{children}</MotionConfig>;
}
