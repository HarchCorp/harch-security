import type { Transition, Variants } from "motion/react";

/* chantier 188 — the score.
   The house keeps one sheet of music and every instrument obeys it.
   Before this, the durations lived inline in each rule and springs
   didn't exist; now the whole Motion pass reads from here — the same
   ladder the CSS tokens keep (globals §2: 70 · 110 · 150 · 240 · 400
   ms), two named curves, and damped springs tuned once, by their math. */

/* The two voices — identical to the CSS tokens --ease-harch/--ease-express,
   plus the cinema's third rule: departures are always faster than
   arrivals (exits ride a steeper curve than entrances ever do). */
export const EASE = {
  /* productive: travel, exits, color — fast start, long glide out */
  harch: [0.32, 0.72, 0, 1] as [number, number, number, number],
  /* expressive: arrivals and CTA moments — lands soft, no overshoot */
  express: [0.16, 1, 0.3, 1] as [number, number, number, number],
  /* departures: out faster than in */
  exit: [0.4, 0, 0.2, 1] as [number, number, number, number],
};

/* The ladder, in seconds — mirrors --dur-* 1:1 so the CSS pass and the
   Motion pass can never drift apart. */
export const DUR = { micro: 0.07, fade: 0.11, move: 0.15, panel: 0.24, scene: 0.4 };

/* Damped harmonic springs — x'' = −(k/m)·x − (c/m)·x'.
   stiffness k, damping c, mass m; settle time ≈ 4m/c; overshoot
   vanishes at critical damping c = 2√(km). Each spring has one job: */
export const SPRING = {
  /* the nav ink: high k, just above critical — one sure glide, no bounce */
  ink: { type: "spring", stiffness: 520, damping: 44, mass: 1 } as Transition,
  /* the mega stage's box morphs (height, scale) — felt, not seen */
  panel: { type: "spring", stiffness: 300, damping: 30, mass: 1 } as Transition,
  /* button press: fast in, faster back — a physical click */
  press: { type: "spring", stiffness: 640, damping: 36, mass: 0.8 } as Transition,
  /* the magnetic CTA: soft follow, softer return */
  magnet: { type: "spring", stiffness: 240, damping: 20, mass: 0.9 } as Transition,
  /* scroll-linked smoothing (the dolly): heavy and calm */
  glide: { type: "spring", stiffness: 90, damping: 24, mass: 0.5 } as Transition,
};

/* ---- the mega-menu scene: one shared stage, the columns rise like a
     curtain, the footer bar follows last ---------------------------------- */
export const megaScene: Variants = {
  hidden: { opacity: 0 },
  show: { opacity: 1, transition: { staggerChildren: 0.055, delayChildren: 0.02 } },
  exit: { opacity: 0, transition: { duration: 0.13, ease: EASE.exit } },
};
export const megaColumn: Variants = {
  hidden: { opacity: 0, y: 10 },
  show: { opacity: 1, y: 0, transition: { duration: 0.26, ease: EASE.express } },
};
export const megaFooter: Variants = {
  hidden: { opacity: 0 },
  show: { opacity: 1, transition: { duration: 0.2, ease: EASE.harch, delay: 0.16 } },
};

/* ---- the mobile drawer: the sheet arrives, its rows follow -------------- */
export const drawerList: Variants = {
  hidden: {},
  show: { transition: { staggerChildren: 0.045, delayChildren: 0.12 } },
};
export const drawerItem: Variants = {
  hidden: { opacity: 0, y: 12 },
  show: { opacity: 1, y: 0, transition: { duration: 0.28, ease: EASE.express } },
};
