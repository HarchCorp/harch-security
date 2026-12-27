"use client";

/* The chrome: announcement ticker, mega-menu navigation, mobile drawer.
   Chantier 155 — the mega-menu rebuilt to the reference's own grammar:
   opens LEFT-TO-RIGHT (anchored at the item, never spilling off-screen),
   two compact columns of four (ATTACK / MORE) instead of one tall list,
   every item carrying its own naive pixel illustration, the context card
   third — and Research is a page of its own, no dropdown. Hover intent
   (80ms) and graceful close (150ms), full keyboard support (Esc, focus). */

import { useEffect, useRef, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { NAV } from "@/lib/site";
import { Lockup, Signal, ArrowRight } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { Scramble } from "@/components/fx/scramble";
import { PixelField } from "@/components/fx/pixel-field";
import { NavArt, type NavArtName } from "@/components/fx/nav-art";

/* ------------------------------------------------------------- ticker -- */

const TICKER = [
  "Pilot cohort 01 opens early 2027",
  "Proof, or it isn't reported",
  "Read-only by design",
  "Scope in writing",
  "No invented numbers",
  "Every finding reproduces",
];
void TICKER;

export function AnnouncementBar() {
  const pathname = usePathname();
  // The band is the home page's chrome only — the reference carries it on
  // its home alone; every other route opens directly on its field.
  if (pathname !== "/") return null;
  return (
    /* The reference's announcement grammar: a light 40px band, animated
       pixel-wave fields flanking it and fading toward a centered sentence
       with one mono CTA. No dismissal — the band is chrome, not a notice. */
    <div className="bg-paper text-ink relative z-[60] overflow-hidden">
      <div className="flex items-center h-10 relative">
        {/* mirrored living waves — the band's ambient motion */}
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
            href="/contact"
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

type Item = { label: string; href: string; note?: string; art: NavArtName };

/* the columns — the reference's own grammar. Platform: ATTACK four + MORE
   four, no promo, the overview in the footer bar. Solutions: BY NEED and
   BY COMPANY, the sample-report card third — exactly where the reference
   carries it. */
const GROUP_COLS: Record<string, { head: string; items: Item[] }[]> = {
  Platform: [
    {
      head: "Attack",
      items: [
        { label: "Black-box pentest", href: "/platform/black-box", note: "Your live app, from the outside", art: "blackbox" },
        { label: "White-box analysis", href: "/platform/white-box", note: "Your code, read like an attacker", art: "whitebox" },
        { label: "Continuous code review", href: "/platform/code-review", note: "Checked before it ever ships", art: "review" },
        { label: "Cloud attack paths", href: "/platform/cloud", note: "The routes that reach your data", art: "cloud" },
      ],
    },
    {
      head: "More",
      items: [
        { label: "The console", href: "/console", note: "The operator's workspace, live", art: "console" },
        { label: "The walkthrough", href: "/demo", note: "Watch one run, end to end", art: "walkthrough" },
        { label: "The run record", href: "/runs/run-041", note: "The map, the log, the record", art: "record" },
        { label: "The engagement desk", href: "/desk", note: "The customer's side of the work", art: "desk" },
      ],
    },
  ],
  Solutions: [
    {
      head: "By need",
      items: [
        { label: "One-time pentest", href: "/platform/black-box", note: "One engagement, one retest", art: "blackbox" },
        { label: "Compare the ways", href: "/compare", note: "Pentest firms vs scanners", art: "compare" },
        { label: "Security & data handling", href: "/security", note: "What we touch, what we keep", art: "datahand" },
        { label: "How it works", href: "/how-it-works", note: "From a URL to a verified fix", art: "steps" },
      ],
    },
    {
      head: "By company",
      items: [
        { label: "For startups", href: "/solutions/startups", note: "Your first enterprise deal", art: "startups" },
        { label: "For security teams", href: "/solutions/security-teams", note: "An always-on red team", art: "security" },
        { label: "For engineering teams", href: "/solutions/engineering-teams", note: "Findings that arrive as code", art: "engineering" },
        { label: "For enterprise", href: "/solutions/enterprise", note: "Nobody can draw the estate", art: "enterprise" },
      ],
    },
  ],
};

/* the panel's footer bar — the reference's own closing line: the overview
   (Platform) or the full index + a way to talk (Solutions) */
const FOOTERS: Record<string, { label: string; href: string; right?: { label: string; href: string } }> = {
  Platform: { label: "Platform overview", href: "/platform" },
  Solutions: {
    label: "All solutions",
    href: "/solutions",
    right: { label: "Not sure where you fit? Talk to us", href: "/contact" },
  },
};

/* the mobile drawer — the flat list per group, art included */
const MOBILE_ITEMS: Record<string, Item[]> = {
  Platform: [...GROUP_COLS.Platform[0].items, ...GROUP_COLS.Platform[1].items],
  Solutions: [...GROUP_COLS.Solutions[0].items, ...GROUP_COLS.Solutions[1].items],
  Research: [
    { label: "Writing", href: "/writing", note: "Essays from the team building Harch", art: "record" },
    { label: "Field guides", href: "/guides", note: "Explained with sources", art: "walkthrough" },
    { label: "How it works", href: "/how-it-works", note: "From a URL to a verified fix", art: "console" },
    { label: "About", href: "/about", note: "Why Harch exists", art: "desk" },
    { label: "Platform status", href: "/status", note: "What exists, what's next — honestly", art: "all" },
  ],
};

const CONTEXT: Record<string, { kicker: string; body: React.ReactNode; cta: string; href: string }> = {
  /* the sample report rides SOLUTIONS — exactly where the reference carries
     its own sample-report card (Platform keeps its four-and-four clean) */
  Solutions: {
    kicker: "Sample report",
    href: "/report",
    cta: "Open the report",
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
      </div>
    ),
  },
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

  /* Chantier 149 — the console carries its own application chrome (rail,
     engagement header, status bar); the site header steps aside there. */
  if (pathname.startsWith("/console")) return null;

  useEffect(() => {
    setMobileOpen(false);
    setOpenMenu(null);
  }, [pathname]);

  /* tone-aware header: flips to night when a dark section passes under it.
     Chantier 150 — the section list is collected once per route and on
     resize; the scroll handler only reads cached geometry (it used to
     querySelectorAll the whole DOM every frame). */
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

          {/* desktop nav */}
          <nav aria-label="Primary" className="hidden lg:block">
            <ul className="flex items-center gap-1">
              {NAV.map((group) => {
                const cols = GROUP_COLS[group.label] ?? [];
                const hasMenu = cols.length > 0;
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
              href="/report"
              className={`hidden md:inline-flex font-mono text-[0.75rem] font-medium tracking-[0.1em] uppercase transition-colors ${
                tone === "night" ? "text-cream-2 hover:text-cream" : "text-ink-2 hover:text-ink"
              }`}
            >
              View the report
            </Link>
            <Link
              href="/contact"
              className="btn btn-primary btn-notch hidden sm:inline-flex !py-2.5 !px-4 !text-[0.75rem] group/mega"
            >
              <Scramble text="Request access" trigger="view" duration={420} />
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
          {openMenu && (GROUP_COLS[openMenu]?.length ?? 0) > 0 && (
            <div
              className="absolute top-full left-5 pt-2.5 z-50"
              onMouseEnter={() => open(openMenu)}
              onMouseLeave={scheduleClose}
            >
              <MegaPanel label={openMenu} />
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
                    {group.label === "Research" ? "The lab" : `${group.label} overview`}
                  </Link>
                </li>
                {(MOBILE_ITEMS[group.label] ?? []).map((item) => (
                  <li key={item.href + item.label}>
                    <Link href={item.href} className="flex items-center gap-3 py-2.5">
                      <NavArt name={item.art} size={44} />
                      <span className="min-w-0">
                        <span className="block text-[1.0625rem] text-ink-2">{item.label}</span>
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

/* the context card — the menu's third element (the sample report, the
   compare table) */
function ContextCard({ label }: { label: string }) {
  const ctx = CONTEXT[label];
  if (!ctx) return null;
  return (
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
  );
}

/* the mega-menu panel itself — the reference's grammar: two columns of
   four, the context card third where the menu carries one (Solutions),
   and the footer bar closing every panel */
function MegaPanel({ label }: { label: string }) {
  const cols = GROUP_COLS[label] ?? [];
  const ctx = CONTEXT[label];
  const footer = FOOTERS[label];
  return (
    <div
      className={`h-rise-sm relative border border-hairline-2 bg-paper shadow-[0_32px_64px_-20px_rgba(26,24,21,0.22)] rounded-[3px] overflow-hidden max-w-[calc(100vw-2.5rem)] ${
        ctx ? "w-[860px]" : "w-[660px]"
      }`}
      style={{ "--d": "0ms" } as React.CSSProperties}
    >
      <Corners color="var(--color-acid-2)" />
      <div className={`grid ${ctx ? "grid-cols-[1fr_1fr_248px]" : "grid-cols-2"}`}>
        {cols.map((col) => (
          <div key={col.head} className="border-r border-hairline py-3">
            <p className="px-5 pb-2 pt-1 kicker">{col.head}</p>
            <ul>
              {col.items.map((item) => (
                <li key={item.href + item.label}>
                  <Link href={item.href} className="group flex items-center gap-3.5 px-5 py-2.5 hover:bg-paper-2 transition-colors">
                    <NavArt name={item.art} />
                    <span className="min-w-0 flex-1">
                      <span className="flex items-center gap-2 text-[0.9375rem] text-ink">
                        {item.label}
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
        {ctx && <ContextCard label={label} />}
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
  const active = pathname === href || pathname.startsWith(href + "/");
  if (!active) return null;
  return <span className="h-1.5 w-1.5 rounded-full bg-acid" aria-hidden="true" />;
}
