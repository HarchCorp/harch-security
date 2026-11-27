// Harch Security site — brand primitives.
// Implements the Harch brand system: neutral palette, emerald CTAs,
// sky-500 accent for Harch Security (assumption documented in docs/08).

import Link from "next/link"
import { ArrowRight } from "lucide-react"

export function SiteBadge({ children }: { children: React.ReactNode }) {
  return (
    <span className="inline-flex items-center gap-2 rounded-full border border-neutral-200 bg-white px-4 py-1.5 text-xs font-medium uppercase tracking-wider text-neutral-700">
      <span className="h-1.5 w-1.5 rounded-full bg-sky-500" />
      {children}
    </span>
  )
}

export function DarkBadge({ children }: { children: React.ReactNode }) {
  return (
    <span className="inline-flex items-center gap-2 rounded-full border border-neutral-800 bg-neutral-900 px-4 py-1.5 text-xs font-medium uppercase tracking-wider text-neutral-400">
      <span className="h-1.5 w-1.5 rounded-full bg-sky-400" />
      {children}
    </span>
  )
}

export function SectionLabel({ children }: { children: React.ReactNode }) {
  return (
    <p className="mb-4 text-xs font-semibold uppercase tracking-[0.2em] text-sky-500">
      {children}
    </p>
  )
}

export function SectionTitle({ children, dark = false }: { children: React.ReactNode; dark?: boolean }) {
  return (
    <h2
      className={`text-2xl font-bold tracking-tight md:text-4xl ${
        dark ? "text-white" : "text-neutral-950"
      }`}
    >
      {children}
    </h2>
  )
}

export function PrimaryCta({ href, children }: { href: string; children: React.ReactNode }) {
  return (
    <Link
      href={href}
      className="inline-flex items-center gap-2 bg-emerald-500 px-8 py-4 text-sm font-semibold uppercase tracking-wider text-white transition-colors hover:bg-emerald-400"
    >
      {children}
      <ArrowRight size={16} />
    </Link>
  )
}

export function SecondaryCta({ href, children, dark = false }: { href: string; children: React.ReactNode; dark?: boolean }) {
  return (
    <Link
      href={href}
      className={
        dark
          ? "inline-flex items-center gap-2 border border-white/30 px-8 py-4 text-sm font-semibold uppercase tracking-wider text-white transition-colors hover:bg-white/10"
          : "inline-flex items-center gap-2 border border-neutral-300 px-8 py-4 text-sm font-semibold uppercase tracking-wider text-neutral-950 transition-colors hover:bg-neutral-100"
      }
    >
      {children}
      <ArrowRight size={16} />
    </Link>
  )
}

export function LightCard({ children, className = "" }: { children: React.ReactNode; className?: string }) {
  return (
    <div className={`rounded-2xl border border-neutral-200 bg-white p-8 shadow-sm transition-shadow hover:shadow-md ${className}`}>
      {children}
    </div>
  )
}

export function DarkCard({ children, className = "" }: { children: React.ReactNode; className?: string }) {
  return (
    <div className={`rounded-2xl border border-neutral-800 bg-neutral-900 p-8 transition-colors hover:bg-neutral-800/70 ${className}`}>
      {children}
    </div>
  )
}

export function BackToHarchCorp() {
  return (
    <Link
      href="https://github.com/HarchCorp"
      className="text-sm text-neutral-500 transition-colors hover:text-neutral-900"
      target="_blank"
      rel="noreferrer"
    >
      ← Back to Harch Corp
    </Link>
  )
}

/**
 * The Harch Security visual signature: a fine blueprint grid with small
 * crosshairs. Distinct from other Harch subsidiaries' details (scanlines,
 * circuit traces, etc.) per the brand system.
 */
export function CrosshairGrid({ className = "" }: { className?: string }) {
  const crosses: React.ReactNode[] = []
  for (let y = 1; y <= 3; y++) {
    for (let x = 1; x <= 4; x++) {
      const cx = x * 160
      const cy = y * 100
      crosses.push(
        <g key={`${x}-${y}`} stroke="currentColor" strokeWidth="1">
          <line x1={cx - 7} y1={cy} x2={cx + 7} y2={cy} />
          <line x1={cx} y1={cy - 7} x2={cx} y2={cy + 7} />
          <circle cx={cx} cy={cy} r="13.5" className="opacity-30" fill="none" />
        </g>,
      )
    }
  }
  return (
    <svg
      aria-hidden="true"
      viewBox="0 0 640 400"
      className={`text-sky-500/20 ${className}`}
      fill="none"
    >
      {crosses}
    </svg>
  )
}

export function StatusChip({ state, children }: { state: "built" | "planned" | "external"; children: React.ReactNode }) {
  const styles: Record<string, string> = {
    built: "border-emerald-500/40 text-emerald-400",
    planned: "border-neutral-700 text-neutral-400",
    external: "border-sky-500/40 text-sky-400",
  }
  const labels: Record<string, string> = {
    built: "BUILT",
    planned: "PLANNED",
    external: "EXTERNAL",
  }
  return (
    <span
      className={`inline-flex items-center gap-2 rounded-full border px-3 py-1 font-mono text-[10px] uppercase tracking-wider ${styles[state]}`}
    >
      {labels[state]}
      <span className="text-neutral-500">{children}</span>
    </span>
  )
}
