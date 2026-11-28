// Harch Security — Design System v3 primitives ("Engineering Cinema").
// docs/research/05-design-system-v3.md. Server-safe: no client hooks here.

import { Link } from "@/i18n/navigation";
import type { AppHref } from "@/i18n/navigation";
import { ArrowRight } from "lucide-react";

/* ---------------------------------------------------------------- labels */

export function SectionLabel({
  children,
  dark = false,
}: {
  children: React.ReactNode;
  dark?: boolean;
}) {
  return (
    <p
      className={`text-label font-semibold uppercase tracking-[0.2em] ${
        dark ? "text-sky-500" : "text-sky-700"
      }`}
    >
      {children}
    </p>
  );
}

export function SectionTitle({
  children,
  dark = false,
}: {
  children: React.ReactNode;
  dark?: boolean;
}) {
  return (
    <h2
      className={`text-subtitle md:text-h3 xl:text-h2 font-bold tracking-tight ${
        dark ? "text-white" : "text-neutral-950"
      }`}
    >
      {children}
    </h2>
  );
}

/** The section header block: label + title + lede + optional accent bar. */
export function SectionHeader({
  label,
  title,
  lede,
  dark = false,
  index,
  className = "",
}: {
  label: string;
  title: string;
  lede?: string;
  dark?: boolean;
  index?: string;
  className?: string;
}) {
  return (
    <div className={className}>
      {index && (
        <p className="font-mono text-label uppercase tracking-widest text-neutral-400">
          {index}
        </p>
      )}
      <div className="mt-4">
        <SectionLabel dark={dark}>{label}</SectionLabel>
        <div className="mt-4">
          <SectionTitle dark={dark}>{title}</SectionTitle>
        </div>
      </div>
      {lede && (
        <p
          className={`mt-6 max-w-[760px] text-body-lg leading-relaxed ${
            dark ? "text-neutral-400" : "text-neutral-600"
          }`}
        >
          {lede}
        </p>
      )}
    </div>
  );
}

/* ------------------------------------------------------------------ CTAs */

export function PrimaryCta({
  href,
  children,
  large = false,
}: {
  href: AppHref;
  children: React.ReactNode;
  large?: boolean;
}) {
  return (
    <Link
      href={href}
      className={`inline-flex items-center justify-center gap-2 bg-emerald-500 text-sm font-semibold uppercase tracking-wider text-white transition-colors hover:bg-emerald-400 active:bg-emerald-600 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-neutral-950 ${
        large ? "min-h-14 px-10 text-base" : "min-h-12 px-8"
      }`}
    >
      {children}
      <ArrowRight size={16} aria-hidden="true" />
    </Link>
  );
}

export function SecondaryCta({
  href,
  children,
  dark = false,
  large = false,
}: {
  href: AppHref;
  children: React.ReactNode;
  dark?: boolean;
  large?: boolean;
}) {
  return (
    <Link
      href={href}
      className={`inline-flex items-center justify-center gap-2 border px-8 text-sm font-semibold uppercase tracking-wider transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 ${
        large ? "min-h-14 px-10 text-base" : "min-h-12"
      } ${
        dark
          ? "border-white/30 text-white hover:bg-white/10 active:bg-white/20 focus-visible:outline-sky-400"
          : "border-neutral-300 text-neutral-950 hover:bg-neutral-100 active:bg-neutral-200 focus-visible:outline-neutral-950"
      }`}
    >
      {children}
      <ArrowRight size={16} aria-hidden="true" />
    </Link>
  );
}

/* ----------------------------------------------------------------- cards */

export function LightCard({
  children,
  className = "",
}: {
  children: React.ReactNode;
  className?: string;
}) {
  return (
    <div
      className={`rounded-2xl border border-neutral-200 bg-white p-8 transition-colors hover:border-neutral-300 focus-within:border-neutral-300 ${className}`}
    >
      {children}
    </div>
  );
}

export function DarkCard({
  children,
  className = "",
}: {
  children: React.ReactNode;
  className?: string;
}) {
  return (
    <div
      className={`rounded-2xl border border-neutral-800 bg-neutral-900 p-8 transition-colors hover:bg-neutral-800/70 ${className}`}
    >
      {children}
    </div>
  );
}

/* -------------------------------------------------------- honesty chips */

export type ChipState = "implemented" | "in-development" | "long-term";

export function StatusChip({
  state,
  label,
  dark = false,
}: {
  state: ChipState;
  label: string;
  dark?: boolean;
}) {
  const styles: Record<ChipState, string> = {
    implemented: dark
      ? "border-emerald-500/40 text-emerald-400"
      : "border-emerald-600/40 text-emerald-700",
    "in-development": dark
      ? "border-sky-500/40 text-sky-400"
      : "border-sky-600/40 text-sky-700",
    "long-term": dark
      ? "border-dashed border-neutral-700 text-neutral-400"
      : "border-dashed border-neutral-300 text-neutral-500",
  };
  return (
    <span
      className={`inline-flex min-h-8 items-center gap-2 rounded-full border px-3 font-mono text-label uppercase tracking-wider ${styles[state]}`}
    >
      {label}
    </span>
  );
}

/* ------------------------------------------------------------- stat band */

export function StatBand({
  items,
  dark = false,
  id,
}: {
  items: Array<{ key: string; value: string; accent?: boolean }>;
  dark?: boolean;
  id?: string;
}) {
  return (
    <div
      id={id}
      className={`grid gap-6 border-t pt-8 sm:grid-cols-2 xl:gap-8 ${
        items.length > 4 ? "md:grid-cols-5" : "md:grid-cols-4"
      } ${dark ? "border-neutral-800" : "border-neutral-200"}`}
    >
      {items.map((item) => (
        <div key={item.key}>
          <p className="font-mono text-label uppercase tracking-[0.1em] text-neutral-400">
            {item.key}
          </p>
          <p
            className={`mt-2 text-subtitle xl:text-h3 font-bold ${
              item.accent
                ? dark
                  ? "text-sky-500"
                  : "text-sky-700"
                : dark
                  ? "text-white"
                  : "text-neutral-950"
            }`}
          >
            {item.value}
          </p>
        </div>
      ))}
    </div>
  );
}

/* ---------------------------------------------------------- crosshair grid */

/**
 * The Harch Security visual signature: a fine blueprint field of crosshairs.
 * Scaled for large cinematic surfaces (v3 heroes).
 */
export function CrosshairGrid({
  className = "",
  opacity = 60,
}: {
  className?: string;
  opacity?: number;
}) {
  const crosses: React.ReactNode[] = [];
  for (let y = 1; y <= 4; y++) {
    for (let x = 1; x <= 5; x++) {
      const cx = x * 200;
      const cy = y * 125;
      crosses.push(
        <g key={`c-${x}-${y}`} stroke="currentColor" strokeWidth="1">
          <line x1={cx - 8} y1={cy} x2={cx + 8} y2={cy} />
          <line x1={cx} y1={cy - 8} x2={cx} y2={cy + 8} />
          <circle cx={cx} cy={cy} r="16" className="opacity-30" fill="none" />
        </g>,
      );
    }
  }
  return (
    <svg
      aria-hidden="true"
      viewBox="0 0 1000 500"
      style={{ opacity: opacity / 100 }}
      className={`text-sky-500/20 ${className}`}
      fill="none"
      preserveAspectRatio="xMidYMid slice"
    >
      {crosses}
    </svg>
  );
}

/* --------------------------------------------------------- editorial list */

export function EditorialListRow({
  number,
  title,
  body,
  dark = false,
}: {
  number: string;
  title: string;
  body: string;
  dark?: boolean;
}) {
  return (
    <div
      className={`grid gap-4 border-t py-8 md:grid-cols-[80px_240px_1fr] md:gap-8 ${
        dark ? "border-neutral-800" : "border-neutral-200"
      }`}
    >
      <p className="font-mono text-label tracking-widest text-sky-700">{number}</p>
      <h3
        className={`text-body-lg xl:text-subtitle font-bold ${
          dark ? "text-white" : "text-neutral-950"
        }`}
      >
        {title}
      </h3>
      <p
        className={`text-caption xl:text-body leading-relaxed ${
          dark ? "text-neutral-400" : "text-neutral-600"
        }`}
      >
        {body}
      </p>
    </div>
  );
}

/* ------------------------------------------------------------- quote band */

export function QuoteBand({ text, attribution }: { text: string; attribution?: string }) {
  return (
    <section className="bg-white py-16 md:py-24 xl:py-32" aria-label={attribution}>
      <div className="mx-auto max-w-wide px-6 md:px-12 xl:px-24">
        <blockquote className="mx-auto max-w-[880px] text-h3 xl:text-h2 font-bold tracking-tight text-neutral-950 md:text-center">
          {text}
        </blockquote>
        {attribution && (
          <p className="mt-8 font-mono text-label uppercase tracking-widest text-neutral-400 md:text-center">
            {attribution}
          </p>
        )}
      </div>
    </section>
  );
}

/* --------------------------------------------------------------- CTA band */

export function CtaBand({
  label,
  title,
  primary,
  secondary,
  footnote,
}: {
  label?: string;
  title: string;
  primary: { href: AppHref; label: string };
  secondary: { href: AppHref; label: string };
  footnote?: string;
}) {
  return (
    <section className="bg-neutral-950 py-16 md:py-24 xl:py-32">
      <div className="mx-auto max-w-standard px-6 text-center md:px-12 xl:px-24">
        {label && (
          <div className="mb-6">
            <SectionLabel dark>{label}</SectionLabel>
          </div>
        )}
        <h2 className="mx-auto max-w-[720px] text-h3 xl:text-h2 font-bold tracking-tight text-white">
          {title}
        </h2>
        <div className="mt-8 flex flex-col items-center justify-center gap-4 sm:flex-row">
          <PrimaryCta href={primary.href}>{primary.label}</PrimaryCta>
          <SecondaryCta href={secondary.href} dark>
            {secondary.label}
          </SecondaryCta>
        </div>
        {footnote && <p className="mt-8 text-label text-neutral-400">{footnote}</p>}
      </div>
    </section>
  );
}

/* ------------------------------------------------------------ breadcrumbs */

export function Breadcrumbs({
  items,
  homeLabel,
}: {
  items: Array<{ label: string; href?: AppHref }>;
  homeLabel: string;
}) {
  return (
    <nav aria-label="Breadcrumb" className="py-6">
      <ol className="flex flex-wrap items-center gap-2 text-caption">
        <li>
          <Link href="/" className="text-neutral-500 hover:text-neutral-950">
            {homeLabel}
          </Link>
        </li>
        {items.map((item, i) => (
          <li key={item.label} className="flex items-center gap-2">
            <span aria-hidden="true" className="font-mono text-neutral-300">
              /
            </span>
            {item.href && i < items.length - 1 ? (
              <Link href={item.href} className="text-neutral-500 hover:text-neutral-950">
                {item.label}
              </Link>
            ) : (
              <span className="font-semibold text-neutral-950" aria-current="page">
                {item.label}
              </span>
            )}
          </li>
        ))}
      </ol>
    </nav>
  );
}

/* ------------------------------------------------------------- containers */

export function Container({
  children,
  width = "standard",
  className = "",
}: {
  children: React.ReactNode;
  width?: "wide" | "standard" | "editorial" | "lede";
  className?: string;
}) {
  const widths: Record<string, string> = {
    wide: "max-w-wide",
    standard: "max-w-standard",
    editorial: "max-w-editorial",
    lede: "max-w-lede",
  };
  return (
    <div
      className={`mx-auto ${widths[width]} px-6 md:px-12 xl:px-24 ${className}`}
    >
      {children}
    </div>
  );
}
