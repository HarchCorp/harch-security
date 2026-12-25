"use client";

import { useEffect, useRef, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { NAV } from "@/lib/site";
import { Lockup, Signal, ArrowRight } from "@/components/ui";

/* ------------------------------------------------------------------ bar -- */

export function AnnouncementBar() {
  const pathname = usePathname();
  const [open, setOpen] = useState(true);
  // The letter does not need to announce itself (chantier 126 r5).
  if (!open || pathname === "/writing/the-offensive-turn") return null;
  return (
    <div className="bg-night text-cream relative z-[60]">
      <div className="container-h flex items-center justify-center gap-3 py-2 pr-10 text-center">
        <Signal size={12} tone="acid" className="shrink-0 hidden lg:block" pulse />
        <p className="font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-cream-2">
          The offensive turn
          <span className="hidden lg:inline"> — Harch is building autonomous offensive security agents</span>
        </p>
        <Link
          href="/writing/the-offensive-turn"
          className="font-mono text-[0.6875rem] tracking-[0.14em] uppercase text-cream-2 underline decoration-cream-3 underline-offset-4 hover:text-cream hover:decoration-cream transition-colors"
        >
          Read <span className="hidden lg:inline">the letter</span> <span aria-hidden="true">→</span>
        </Link>
        <button
          onClick={() => setOpen(false)}
          aria-label="Dismiss announcement"
          className="absolute right-4 top-1/2 -translate-y-1/2 text-cream-3 hover:text-cream transition-colors"
        >
          <svg width="12" height="12" viewBox="0 0 12 12" fill="none" aria-hidden="true">
            <path d="M2 2l8 8M10 2l-8 8" stroke="currentColor" strokeWidth="1.3" />
          </svg>
        </button>
      </div>
    </div>
  );
}

/* ----------------------------------------------------------------- nav -- */

export function Navbar() {
  const pathname = usePathname();
  const [openMenu, setOpenMenu] = useState<string | null>(null);
  const [mobileOpen, setMobileOpen] = useState(false);
  const closeTimer = useRef<ReturnType<typeof setTimeout> | null>(null);

  useEffect(() => {
    setMobileOpen(false);
    setOpenMenu(null);
  }, [pathname]);

  useEffect(() => {
    document.body.style.overflow = mobileOpen ? "hidden" : "";
    return () => {
      document.body.style.overflow = "";
    };
  }, [mobileOpen]);

  const open = (label: string) => {
    if (closeTimer.current) clearTimeout(closeTimer.current);
    setOpenMenu(label);
  };
  const scheduleClose = () => {
    if (closeTimer.current) clearTimeout(closeTimer.current);
    closeTimer.current = setTimeout(() => setOpenMenu(null), 140);
  };

  const isActive = (href: string) =>
    href === "/" ? pathname === "/" : pathname === href || pathname.startsWith(href + "/");

  return (
    <>
      <header className="sticky top-0 z-50 bg-paper/95 backdrop-blur-sm hairline-b">
        <div className="container-h flex h-[68px] items-center justify-between gap-6">
        <Link href="/" aria-label="Harch Security — home" className="flex items-center gap-3 shrink-0">
          <Lockup height={26} />
        </Link>

        {/* desktop nav */}
        <nav aria-label="Primary" className="hidden lg:block">
          <ul className="flex items-center gap-1">
            {NAV.map((group) => (
              <li key={group.label} className="relative" onMouseEnter={() => open(group.label)} onMouseLeave={scheduleClose}>
                <div className="flex items-center">
                  <Link
                    href={group.href}
                    aria-expanded={openMenu === group.label}
                    aria-haspopup="true"
                    onClick={(e) => {
                      if (openMenu === group.label) {
                        setOpenMenu(null);
                      } else {
                        e.preventDefault();
                        open(group.label);
                      }
                    }}
                    onFocus={() => open(group.label)}
                    className={`flex items-center gap-2 px-3.5 py-2.5 font-mono text-[0.8125rem] tracking-[0.08em] uppercase transition-colors ${
                      isActive(group.href) || openMenu === group.label ? "text-ink" : "text-ink-2 hover:text-ink"
                    }`}
                  >
                    {group.label}
                    {group.items && (
                      <svg
                        width="9"
                        height="6"
                        viewBox="0 0 9 6"
                        fill="none"
                        aria-hidden="true"
                        className={`transition-transform duration-200 ${openMenu === group.label ? "rotate-180" : ""}`}
                      >
                        <path d="M1 1l3.5 3.5L8 1" stroke="currentColor" strokeWidth="1.2" />
                      </svg>
                    )}
                  </Link>
                  {isActive(group.href) && (
                    <span className="absolute left-3 top-1.5 h-1.5 w-1.5 rounded-full bg-acid" aria-hidden="true" />
                  )}
                </div>

                {group.items && openMenu === group.label && (
                  <div
                    className="absolute left-0 top-full pt-2.5"
                    onMouseEnter={() => open(group.label)}
                    onMouseLeave={scheduleClose}
                  >
                    <div className="w-[340px] border border-hairline-2 bg-paper shadow-[0_24px_48px_-16px_rgba(26,24,21,0.18)] rounded-[3px]">
                      <div className="hairline-b px-5 pt-3.5 pb-2.5">
                        <span className="kicker">{group.label}</span>
                      </div>
                      <ul className="py-2">
                        {group.items.map((item) => (
                          <li key={item.href + item.label}>
                            <Link
                              href={item.href}
                              className="group flex items-start justify-between gap-3 px-5 py-2.5 hover:bg-paper-2 transition-colors"
                            >
                              <span>
                                <span className={`block text-[0.9375rem] ${isActive(item.href) ? "text-ink" : "text-ink"}`}>
                                  {item.label}
                                  {isActive(item.href) && (
                                    <span className="ml-2 inline-block h-1.5 w-1.5 rounded-full bg-acid align-middle" aria-hidden="true" />
                                  )}
                                </span>
                                {item.note && (
                                  <span className="block text-[0.8125rem] text-ink-3 leading-snug mt-0.5">{item.note}</span>
                                )}
                              </span>
                              <ArrowRight className="mt-1.5 text-ink-3 opacity-0 -translate-x-1 transition-all group-hover:opacity-100 group-hover:translate-x-0 shrink-0" />
                            </Link>
                          </li>
                        ))}
                      </ul>
                    </div>
                  </div>
                )}
              </li>
            ))}
          </ul>
        </nav>

        <div className="flex items-center gap-3">
          <Link
            href="/contact"
            className="btn btn-primary hidden sm:inline-flex !py-2.5 !px-4 !text-[0.75rem]"
          >
            Request access
          </Link>
          {/* mobile toggle */}
          <button
            className="lg:hidden flex flex-col items-center justify-center gap-[5px] w-10 h-10 -mr-2"
            aria-label={mobileOpen ? "Close menu" : "Open menu"}
            aria-expanded={mobileOpen}
            onClick={() => setMobileOpen((v) => !v)}
          >
            <span className={`h-[1.5px] w-5 bg-ink transition-transform ${mobileOpen ? "translate-y-[6.5px] rotate-45" : ""}`} />
            <span className={`h-[1.5px] w-5 bg-ink transition-opacity ${mobileOpen ? "opacity-0" : ""}`} />
            <span className={`h-[1.5px] w-5 bg-ink transition-transform ${mobileOpen ? "-translate-y-[6.5px] -rotate-45" : ""}`} />
          </button>
        </div>
        </div>
      </header>

      {/* mobile drawer — outside <header> so position:fixed anchors to the viewport (backdrop-blur on the header would otherwise become its containing block) */}
      <div
        className={`lg:hidden fixed inset-0 top-0 z-40 bg-paper transition-transform duration-300 ${
          mobileOpen ? "translate-y-0" : "-translate-y-full"
        }`}
        style={{ transitionTimingFunction: "cubic-bezier(.32,.72,0,1)" }}
        aria-hidden={!mobileOpen}
        inert={!mobileOpen}
      >
        <div className="container-h pt-[84px] pb-10 h-full overflow-y-auto">
          {NAV.map((group, gi) => (
            <div key={group.label} className="hairline-b py-4">
              <p className="kicker mb-2">{String(gi + 1).padStart(2, "0")} / {group.label}</p>
              <ul>
                <li>
                  <Link href={group.href} className="block display-3 py-1.5">
                    {group.label} overview
                  </Link>
                </li>
                {group.items?.map((item) => (
                  <li key={item.href + item.label}>
                    <Link href={item.href} className="block text-[1.0625rem] text-ink-2 py-1.5">
                      {item.label}
                    </Link>
                  </li>
                ))}
              </ul>
            </div>
          ))}
          <div className="pt-6 flex flex-col gap-3">
            <Link href="/contact" className="btn btn-primary justify-center">
              Request access <span className="btn-arrow" aria-hidden="true">→</span>
            </Link>
            <Link href="/writing/the-offensive-turn" className="btn btn-ghost justify-center">
              Read the letter
            </Link>
          </div>
        </div>
      </div>
    </>
  );
}
