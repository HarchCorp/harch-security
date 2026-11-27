import Link from "next/link"
import { BackToHarchCorp } from "./brand"

export function SiteFooter() {
  return (
    <footer className="border-t border-neutral-800 bg-neutral-950">
      <div className="mx-auto flex max-w-6xl flex-col gap-8 px-6 py-12 md:flex-row md:items-center md:justify-between">
        <div>
          <div className="flex items-center gap-3">
            <span className="flex h-8 w-8 items-center justify-center rounded-sm bg-white font-mono text-xs font-bold text-emerald-500">
              H
            </span>
            <span className="text-sm font-semibold uppercase tracking-[0.15em] text-white">
              Harch Security
            </span>
          </div>
          <p className="mt-3 max-w-sm text-sm leading-relaxed text-neutral-500">
            An AI-native cybersecurity company built by HarchCorp. Engineering
            phase — the platform foundation is under active development with
            synthetic data only.
          </p>
        </div>
        <nav className="flex flex-col gap-2 text-sm" aria-label="Footer">
          <Link href="/company" className="text-neutral-400 transition-colors hover:text-white">
            Company
          </Link>
          <Link href="/technology" className="text-neutral-400 transition-colors hover:text-white">
            Technology
          </Link>
          <Link href="/methodology" className="text-neutral-400 transition-colors hover:text-white">
            Methodology
          </Link>
          <Link href="/login" className="text-neutral-400 transition-colors hover:text-white">
            Operator Login
          </Link>
          <BackToHarchCorp />
        </nav>
      </div>
      <div className="border-t border-neutral-900">
        <div className="mx-auto flex max-w-6xl flex-col gap-2 px-6 py-6 text-xs text-neutral-600 md:flex-row md:items-center md:justify-between">
          <p>
            Harch Security — a HarchCorp company. This website is a
            development-stage preview; no commercial services are offered yet.
          </p>
          <p className="font-mono">SYNTHETIC DEVELOPMENT PREVIEW</p>
        </div>
      </div>
    </footer>
  )
}
