"use client";

/* Chantier 186 — the product hero CTA pair, magnetized. Same grammar and
   same copy as HeroPair (the filled primary + the bordered secondary), each
   button now leaning toward the cursor (Magnetic, desktop only — touch and
   reduced motion get the static pair, exactly as before). */

import Link from "next/link";
import { Magnetic } from "@/components/fx/magnetic";

export function HeroCtas({
  primary = "Request access",
  primaryHref = "/demo",
  secondary = "See how it works",
  secondaryHref = "/how-it-works",
}: {
  primary?: string;
  primaryHref?: string;
  secondary?: string;
  secondaryHref?: string;
} = {}) {
  return (
    <>
      <Magnetic strength={5} scale>
        <Link href={primaryHref} className="btn-hero btn-hero-fill">
          {primary}
        </Link>
      </Magnetic>
      <Magnetic strength={4}>
        <Link href={secondaryHref} className="btn-hero btn-hero-line">
          {secondary}
        </Link>
      </Magnetic>
    </>
  );
}
