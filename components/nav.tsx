"use client";

/* The chrome: announcement ticker, mega-menu navigation, mobile drawer.
   The reference's own grammar, carried exactly: TWO triggers (Platform,
   Solutions) that open the SAME full panel — five groups read left to
   right (Attack, More, By need, By company, Industries), every item with
   its naive pixel illustration, the sample-report context card sixth —
   and Research is a page of its own, no dropdown. The panel opens
   left-to-right, anchored at the bar's left edge. Hover intent (80ms),
   graceful close (150ms), full keyboard support (Esc, focus). */

import { useEffect, useRef, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { NAV } from "@/lib/site";
import { Lockup, ArrowRight } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { Scramble } from "@/components/fx/scramble";
import { NavArt, type NavArtName } from "@/components/fx/nav-art";
import { PixelField } from "@/components/fx/pixel-field";

/* ------------------------------------------------------------- ticker -- */

export function AnnouncementBar() {
  const pathname = usePathname();
  // The band is the home page's chrome only — the reference carries it on
  // its home alone; every other route opens directly on its field.
  if (pathname !== "/") return null;
  return (
    <div className="bg-paper text-ink relative z-[60] overflow-hidden">
      <div className="flex items-center h-10 relative">
        <div
          aria-hidden="true"
          className="hidden md:block absolute left-0 top-0 h-full w-[36%]"
          style={{
            maskImage: "linear-gradient(to right, black 20%, transparent 94%)",
            WebkitMaskImage: "linear-gradient(to right, black 20%, transparent 94%)",
          }}
        >
          <PixelField variant="band" beamDeg={18} ink="#101014" />
        </div>
        <div
          aria-hidden="true"
          className="hidden md:block absolute right-0 top-0 h-full w-[36%]"
          style={{
            maskImage: "linear-gradient(to left, black 20%, transparent 94%)",
            WebkitMaskImage: "linear-gradient(to left, black 20%, transparent 94%)",
          }}
        >
          <PixelField variant="band" beamDeg={18} ink="#101014" />
        </div>
        <p className="relative z-10 mx-auto flex items-center justify-center gap-3 px-4 text-center text-[0.875rem] text-ink-2">
          <span className="whitespace-nowrap hidden min-[520px]:inline">
            Pilot cohort 01 opens early 2027 — <span className="text-ink font-medium">scope in writing, proof in every finding.</span>
          </span>
          <span className="whitespace-nowrap min-[520px]:hidden font-medium">Pilot cohort 01 — early 2027</span>
          <span aria-hidden="true" className="hidden min-[520px]:inline-block w-px h-3.5 bg-hairline-2" />
          <Link
            href="/demo"
            className="shrink-0 font-mono text-[0.75rem] font-medium tracking-[0.08em] uppercase text-ink hover:underline underline-offset-4 transition-opacity hover:opacity-70"
          >
            Request access →
          </Link>
        </p>
      </div>
    </div>
  );
}

/* ------------------------------------------------------------ mega menu -- */

type Item = {
  label: string;
  href: string;
  note?: string;
  art: NavArtName;
  badge?: string;
};

/* THE panel — one structure, the same for both triggers, exactly the
   reference's groups and order. Attack: the four products. More: Defend
   (preview), the research flagship, integrations, how it works, and the
   overview closing the group. By need, By company, Industries — then the
   sample-report card and the closing bar (All solutions · Partner
   program). */
const MEGA_COLS: { head: string; href?: string; items: Item[] }[] = [
  {
    head: "Attack",
    href: "/attack",
    items: [
      { label: "Web & API pentest", href: "/products/web-app-pentesting", note: "AI agents test your live app", art: "webapp" },
      { label: "Source code review", href: "/products/white-box-pentest", note: "Finds flaws an attacker could use", art: "whitebox" },
      { label: "Pull request review", href: "/products/pr-review", note: "Checks each GitHub pull request", art: "review" },
      { label: "Cloud security", href: "/products/cloud-security", note: "A read-only check of your cloud", art: "cloud" },
    ],
  },
  {
    head: "More",
    items: [
      { label: "Defend", href: "/defend", note: "Spots AI agents attacking your app", art: "defend", badge: "Preview" },
      { label: "The offensive turn", href: "/blog/the-offensive-turn", note: "Our research manifesto", art: "record" },
      { label: "Integrations", href: "/integrations", note: "GitHub, Slack, Jira, Linear and MCP", art: "integrations" },
      { label: "How it works", href: "/how-it-works", note: "Step by step, from URL to fix", art: "steps" },
      { label: "Platform overview", href: "/products", art: "all" },
    ],
  },
  {
    head: "By need",
    items: [
      { label: "One-time pentest", href: "/products/pentest", note: "One report, then one retest", art: "onetime" },
      { label: "SOC 2 evidence", href: "/solutions/soc-2", note: "Pentest proof for your auditor", art: "soc2" },
      { label: "Compare Harch", href: "/compare", note: "Next to pentest firms and scanners", art: "compare" },
      { label: "Security & data handling", href: "/security", note: "What we touch and what we keep", art: "datahand" },
    ],
  },
  {
    head: "By company",
    items: [
      { label: "Startups", href: "/solutions/startups", note: "The pentest big buyers ask for", art: "startups" },
      { label: "Enterprise", href: "/enterprise", note: "Many apps and teams in one place", art: "enterprise" },
      { label: "Government & defense", href: "/government", note: "Agencies and public portals", art: "government" },
    ],
  },
  {
    head: "Industries",
    items: [
      { label: "Fintech", href: "/solutions/fintech", art: "fintech" },
      { label: "Banking", href: "/solutions/banks", art: "bank" },
      { label: "Healthcare", href: "/solutions/healthcare", art: "health" },
    ],
  },
];

/* the panel's footer bar — the reference's closing line: the full index
   and the partner door */
const MEGA_FOOTER = {
  label: "All solutions",
  href: "/solutions",
  right: { label: "Partner program", href: "/partner" },
};

/* the mobile drawer — the flat list per group, art included */
const MOBILE_ITEMS: Record<string, Item[]> = {
  Platform: [...MEGA_COLS[0].items, ...MEGA_COLS[1].items],
  Solutions: [...MEGA_COLS[2].items, ...MEGA_COLS[3].items, ...MEGA_COLS[4].items],
  Research: [
    { label: "The writing", href: "/blog", note: "Essays from the team building Harch", art: "record" },
    { label: "Field guides", href: "/resources", note: "Explained with sources", art: "walkthrough" },
    { label: "How it works", href: "/how-it-works", note: "From a URL to a verified fix", art: "steps" },
    { label: "About", href: "/about", note: "Why Harch exists", art: "desk" },
    { label: "Sample report", href: "/products/pentest#sample-report", note: "Read a finding end to end", art: "console" },
  ],
};

/* the context card — the sample report, sixth column of the panel */
const MEGA_CONTEXT = {
  kicker: "Sample report",
  href: "/products/pentest#sample-report",
  cta: "Read a sample pentest report",
  body: (
    /* the proof sheet — what every finding carries, rows draw in on open */
    <div className="relative flex-1 rounded-[3px] border border-hairline bg-paper-2/70 p-3.5">
      <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3 mb-2.5">Finding 001 — what it carries</p>
      <div className="flex flex-col">
        {[
          ["the requests", true],
          ["the impact", true],
          ["the origin line", true],
          ["the fix, scoped", true],
          ["the retest", false],
        ].map(([label, done], i) => (
          <span key={label as string} className="flex items-center gap-2.5 py-1 h-pop" style={{ "--d": `${80 + i * 90}ms` } as React.CSSProperties}>
            {done ? (
              <svg width="11" height="11" viewBox="0 0 12 12" aria-hidden="true" className="shrink-0">
                <path d="M2 6.5 5 9.5 10 3" stroke="var(--color-acid-2)" strokeWidth="1.6" fill="none" />
              </svg>
            ) : (
              <span className="w-[11px] h-[11px] rounded-full border border-hairline-2 grid place-items-center shrink-0">
                <i className="w-1.5 h-1.5 rounded-full bg-acid-2 h-blink" />
              </span>
            )}
            <span className={`font-mono text-[0.625rem] ${done ? "text-ink-2" : "text-ink-3"}`}>{label as string}</span>
          </span>
        ))}
      </div>
      <p className="mt-3 font-mono text-[0.5625rem] leading-relaxed tracking-[0.06em] text-ink-3">
        The full report from a test of Meridian, a made-up target. The format is the product.
      </p>
    </div>
  ),
};

/* ----------------------------------------------------------------- nav -- */

export function Navbar() {
  const pathname = usePathname();
  const [openMenu, setOpenMenu] = useState<string | null>(null);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [tone, setTone] = useState<"day" | "night">("day");
  const [scrolled, setScrolled] = useState(false);
  const openTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const closeTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const headerRef = useRef<HTMLElement | null>(null);

  useEffect(() => {
    setMobileOpen(false);
    setOpenMenu(null);
  }, [pathname]);

  /* tone-aware header: flips to night when a dark section passes under it.
     The section list is collected once per route and on resize; the scroll
     handler only reads cached geometry. */
  useEffect(() => {
    const el = headerRef.current;
    if (!el) return;
    let ticking = false;
    let sections: Element[] = [];
    const collect = () => {
      sections = Array.from(document.querySelectorAll("main section.night"));
    };
    const check = () => {
      ticking = false;
      const hr = el.getBoundingClientRect();
      let night = false;
      for (const s of sections) {
        const sr = s.getBoundingClientRect();
        if (sr.top <= hr.bottom - 4 && sr.bottom >= hr.top + 4) {
          night = true;
          break;
        }
      }
      setTone(night ? "night" : "day");
      setScrolled(window.scrollY > 88);
    };
    const onScroll = () => {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(check);
    };
    collect();
    check();
    /* sections can appear after images load shift layout — refresh the
       list on a slow beat while the reader is active */
    const slowBeat = window.setInterval(() => {
      if (window.scrollY > 88) return; /* deep pages are past the hero */
      collect();
    }, 4000);
    const onResize = () => {
      collect();
      onScroll();
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onResize);
    return () => {
      window.clearInterval(slowBeat);
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onResize);
    };
  }, [pathname]);

  useEffect(() => {
    document.body.style.overflow = mobileOpen ? "hidden" : "";
    return () => {
      document.body.style.overflow = "";
    };
  }, [mobileOpen]);

  /* Esc + outside click close the mega-menu */
  useEffect(() => {
    if (!openMenu) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") setOpenMenu(null);
    };
    const onPointer = (e: PointerEvent) => {
      if (headerRef.current && !headerRef.current.contains(e.target as Node)) setOpenMenu(null);
    };
    document.addEventListener("keydown", onKey);
    document.addEventListener("pointerdown", onPointer);
    return () => {
      document.removeEventListener("keydown", onKey);
      document.removeEventListener("pointerdown", onPointer);
    };
  }, [openMenu]);

  /* the drawer answers Esc the same way the mega-menu does */
  useEffect(() => {
    if (!mobileOpen) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") setMobileOpen(false);
    };
    document.addEventListener("keydown", onKey);
    return () => document.removeEventListener("keydown", onKey);
  }, [mobileOpen]);

  const open = (label: string) => {
    if (closeTimer.current) clearTimeout(closeTimer.current);
    openTimer.current = setTimeout(() => setOpenMenu(label), 80);
  };
  const scheduleClose = () => {
    if (openTimer.current) clearTimeout(openTimer.current);
    closeTimer.current = setTimeout(() => setOpenMenu(null), 150);
  };

  const isActive = (href: string) =>
    href === "/" ? pathname === "/" : pathname === href || pathname.startsWith(href + "/");

  return (
    <>
      <header
        ref={headerRef}
        data-tone={tone}
        className={`site-header sticky top-0 z-50 ${
          tone === "night" && !scrolled
            ? "bg-transparent border-b-0"
            : tone === "night"
              ? "bg-night/95 backdrop-blur-sm border-b border-nline"
              : "bg-paper/95 backdrop-blur-sm hairline-b"
        }`}
      >
        <div className="container-h relative flex h-16 items-center justify-between gap-6">
          <Link href="/" aria-label="Harch Security — home" className="flex items-center gap-3 shrink-0">
            <Lockup height={26} tone={tone === "night" ? "cream" : "ink"} live />
          </Link>

          {/* desktop nav — Platform and Solutions open the SAME panel;
              Research is a page of its own */}
          <nav aria-label="Primary" className="hidden lg:block">
            <ul className="flex items-center gap-1">
              {NAV.map((group) => {
                const hasMenu = group.label === "Platform" || group.label === "Solutions";
                return (
                  <li
                    key={group.label}
                    className="relative"
                    onMouseEnter={() => hasMenu && open(group.label)}
                    onMouseLeave={scheduleClose}
                  >
                    <div className="flex items-center">
                      <Link
                        href={group.href}
                        aria-expanded={hasMenu ? openMenu === group.label : undefined}
                        aria-haspopup={hasMenu ? "true" : undefined}
                        aria-current={isActive(group.href) ? "page" : undefined}
                        onClick={(e) => {
                          if (hasMenu) {
                            if (openMenu === group.label) {
                              setOpenMenu(null);
                            } else {
                              e.preventDefault();
                              setOpenMenu(group.label);
                            }
                          }
                        }}
                        onFocus={() => hasMenu && open(group.label)}
                        className={`nav-ul nav-link flex items-center gap-2 px-3.5 py-2.5 font-mono text-[0.75rem] tracking-[0.12em] uppercase transition-colors ${
                          isActive(group.href) || openMenu === group.label ? (tone === "night" ? "text-cream" : "text-ink") : tone === "night" ? "" : "text-ink-2 hover:text-ink"
                        }`}
                      >
                        {group.label}
                        {hasMenu && (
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
                        <span className="nav-dot absolute left-3 top-1.5 h-1.5 w-1.5 rounded-full bg-acid" aria-hidden="true" />
                      )}
                    </div>
                  </li>
                );
              })}
            </ul>
          </nav>

          <div className="flex items-center gap-3">
            <Link
              href="/demo"
              className={`hidden md:inline-flex font-mono text-[0.75rem] font-medium tracking-[0.1em] uppercase transition-colors ${
                tone === "night" ? "text-cream-2 hover:text-cream" : "text-ink-2 hover:text-ink"
              }`}
            >
              Sign in
            </Link>
            <Link
              href="/demo"
              className="btn btn-primary btn-notch hidden sm:inline-flex !py-2.5 !px-4 !text-[0.75rem] group/mega"
            >
              <Scramble text="Book a demo" trigger="view" duration={420} />
              <span className="btn-arrow" aria-hidden="true">→</span>
            </Link>
            {/* mobile toggle — the 44px touch floor */}
            <button
              className="lg:hidden flex flex-col items-center justify-center gap-[5px] w-11 h-11 -mr-2"
              aria-label={mobileOpen ? "Close menu" : "Open menu"}
              aria-expanded={mobileOpen}
              onClick={() => setMobileOpen((v) => !v)}
            >
              <span className={`nav-bar h-[1.5px] w-5 transition-transform ${tone === "night" ? "bg-cream" : "bg-ink"} ${mobileOpen ? "translate-y-[6.5px] rotate-45" : ""}`} />
              <span className={`nav-bar h-[1.5px] w-5 transition-opacity ${tone === "night" ? "bg-cream" : "bg-ink"} ${mobileOpen ? "opacity-0" : ""}`} />
              <span className={`nav-bar h-[1.5px] w-5 transition-transform ${tone === "night" ? "bg-cream" : "bg-ink"} ${mobileOpen ? "-translate-y-[6.5px] -rotate-45" : ""}`} />
            </button>
          </div>

          {/* the mega-menu panel — anchored at the bar's LEFT edge, opening
              left-to-right (the reference's grammar): it can never spill
              off-screen, whatever the item or the viewport */}
          {openMenu && (openMenu === "Platform" || openMenu === "Solutions") && (
            <div
              className="absolute top-full left-5 pt-2.5 z-50"
              onMouseEnter={() => open(openMenu)}
              onMouseLeave={scheduleClose}
            >
              <MegaPanel />
            </div>
          )}
        </div>
      </header>

      {/* mobile drawer — outside <header> so position:fixed anchors to the viewport */}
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
                  <Link href={group.href} className="block display-3 py-2.5">
                    {group.label === "Research" ? "The research" : `${group.label} overview`}
                  </Link>
                </li>
                {(MOBILE_ITEMS[group.label] ?? []).map((item) => (
                  <li key={item.href + item.label}>
                    <Link href={item.href} className="flex items-center gap-3 py-2.5">
                      <NavArt name={item.art} size={44} />
                      <span className="min-w-0">
                        <span className="flex items-center gap-2 text-[1.0625rem] text-ink-2">
                          {item.label}
                          {item.badge && (
                            <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-acid-2 border border-acid-2/40 rounded-[2px] px-1 py-px">
                              {item.badge}
                            </span>
                          )}
                        </span>
                        {item.note && (
                          <span className="block mt-0.5 font-mono text-[0.6875rem] text-ink-3 leading-snug">
                            {item.note}
                          </span>
                        )}
                      </span>
                    </Link>
                  </li>
                ))}
              </ul>
            </div>
          ))}
          <div className="pt-6 flex flex-col gap-3">
            <Link href="/demo" className="btn btn-primary justify-center">
              Book a demo <span className="btn-arrow" aria-hidden="true">→</span>
            </Link>
            <Link href="/blog/the-offensive-turn" className="btn btn-ghost justify-center">
              Read the letter
            </Link>
          </div>
        </div>
      </div>
    </>
  );
}

/* the mega-menu panel itself — the reference's grammar: five columns of
   groups (Attack · More · By need · By company · Industries), the
   sample-report context card sixth, and the closing bar */
function MegaPanel() {
  const ctx = MEGA_CONTEXT;
  const footer = MEGA_FOOTER;
  return (
    <div
      className="h-rise-sm relative border border-hairline-2 bg-paper shadow-[0_32px_64px_-20px_rgba(26,24,21,0.22)] rounded-[3px] overflow-hidden w-[1080px] max-w-[calc(100vw-2.5rem)]"
      style={{ "--d": "0ms" } as React.CSSProperties}
    >
      <Corners color="var(--color-acid-2)" />
      <div className="grid grid-cols-[repeat(5,minmax(0,1fr))_250px]">
        {MEGA_COLS.map((col) => (
          <div key={col.head} className="border-r border-hairline py-3 min-w-0">
            {col.href ? (
              <Link href={col.href} className="px-5 pb-2 pt-1 kicker hover:underline underline-offset-4 block">
                {col.head} →
              </Link>
            ) : (
              <p className="px-5 pb-2 pt-1 kicker">{col.head}</p>
            )}
            <ul>
              {col.items.map((item) => (
                <li key={item.href + item.label}>
                  <Link href={item.href} className="group flex items-center gap-3 px-5 py-2.5 hover:bg-paper-2 transition-colors">
                    <NavArt name={item.art} />
                    <span className="min-w-0 flex-1">
                      <span className="flex items-center gap-2 text-[0.9375rem] text-ink">
                        {item.label}
                        {item.badge && (
                          <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-acid-2 border border-acid-2/40 rounded-[2px] px-1 py-px leading-none">
                            {item.badge}
                          </span>
                        )}
                        <ActiveDot href={item.href} />
                      </span>
                      {item.note && (
                        <span className="block text-[0.75rem] text-ink-3 leading-snug mt-0.5">{item.note}</span>
                      )}
                    </span>
                    <ArrowRight className="text-ink-3 opacity-0 -translate-x-1 transition-all group-hover:opacity-100 group-hover:translate-x-0 shrink-0" />
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        ))}
        <div className="bg-paper-2/60 p-5 flex flex-col">
          <p className="kicker kicker-acid mb-3">{ctx.kicker}</p>
          <div className="flex-1 flex flex-col">{ctx.body}</div>
          <Link
            href={ctx.href}
            className="mt-auto pt-4 kicker hover:underline underline-offset-4 text-ink-2 hover:text-ink transition-colors flex items-center gap-1.5"
          >
            {ctx.cta} <ArrowRight />
          </Link>
        </div>
      </div>
      {footer && (
        <div className="flex items-center justify-between gap-4 border-t border-hairline bg-paper-2/60 px-5 py-2.5">
          <Link
            href={footer.href}
            className="kicker text-ink-2 hover:text-ink transition-colors inline-flex items-center gap-1.5 hover:underline underline-offset-4"
          >
            {footer.label} <ArrowRight />
          </Link>
          {footer.right && (
            <Link
              href={footer.right.href}
              className="kicker text-ink-3 hover:text-ink transition-colors inline-flex items-center gap-1.5 hover:underline underline-offset-4"
            >
              {footer.right.label} <ArrowRight />
            </Link>
          )}
        </div>
      )}
    </div>
  );
}

/* the active-route dot, extracted so MegaPanel stays pure */
function ActiveDot({ href }: { href: string }) {
  const pathname = usePathname();
  const base = href.split("#")[0];
  const active = pathname === base || pathname.startsWith(base + "/");
  if (!active) return null;
  return <span className="h-1.5 w-1.5 rounded-full bg-acid" aria-hidden="true" />;
}
