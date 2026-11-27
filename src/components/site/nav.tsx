"use client"

import { useState } from "react"
import Link from "next/link"
import { Menu, X } from "lucide-react"

const NAV_ITEMS = [
  { href: "/", label: "Home" },
  { href: "/company", label: "Company" },
  { href: "/capabilities", label: "Capabilities" },
  { href: "/technology", label: "Technology" },
  { href: "/methodology", label: "Methodology" },
  { href: "/contact", label: "Contact" },
]

export function SiteNav() {
  const [open, setOpen] = useState(false)
  return (
    <header className="sticky top-0 z-50 border-b border-neutral-200 bg-white/90 backdrop-blur">
      <div className="mx-auto flex h-16 max-w-6xl items-center justify-between px-6">
        <Link href="/" className="flex items-center gap-3" aria-label="Harch Security home">
          <span className="flex h-8 w-8 items-center justify-center rounded-sm bg-neutral-950 font-mono text-xs font-bold text-emerald-500">
            H
          </span>
          <span className="text-sm font-semibold uppercase tracking-[0.15em] text-neutral-950">
            Harch Security
          </span>
        </Link>
        <nav className="hidden items-center gap-6 md:flex" aria-label="Primary">
          {NAV_ITEMS.map((item) => (
            <Link
              key={item.href}
              href={item.href}
              className="text-sm font-medium text-neutral-500 transition-colors hover:text-neutral-950"
            >
              {item.label}
            </Link>
          ))}
          <Link
            href="/login"
            className="ml-2 border border-neutral-300 px-4 py-2 text-xs font-semibold uppercase tracking-wider text-neutral-950 transition-colors hover:bg-neutral-100"
          >
            Operator Login
          </Link>
        </nav>
        <button
          className="flex h-10 w-10 items-center justify-center md:hidden"
          onClick={() => setOpen(!open)}
          aria-expanded={open}
          aria-label="Toggle navigation menu"
        >
          {open ? <X size={20} /> : <Menu size={20} />}
        </button>
      </div>
      {open && (
        <nav className="border-t border-neutral-200 bg-white px-6 py-4 md:hidden" aria-label="Mobile">
          <ul className="flex flex-col gap-3">
            {NAV_ITEMS.map((item) => (
              <li key={item.href}>
                <Link
                  href={item.href}
                  onClick={() => setOpen(false)}
                  className="block text-sm font-medium text-neutral-700"
                >
                  {item.label}
                </Link>
              </li>
            ))}
            <li>
              <Link
                href="/login"
                onClick={() => setOpen(false)}
                className="block text-sm font-semibold uppercase tracking-wider text-neutral-950"
              >
                Operator Login
              </Link>
            </li>
          </ul>
        </nav>
      )}
    </header>
  )
}
