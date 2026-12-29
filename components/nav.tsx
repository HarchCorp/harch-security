"use client";

/* The chrome: announcement ticker, mega-menu navigation, mobile drawer.
   The reference's own grammar, carried exactly: TWO triggers (Platform,
   Solutions) that open TWO DIFFERENT panels — Platform is two columns
   (Attack, More) with a "Platform overview" footer; Solutions is two
   columns (By need, By company with its Industries row) plus the
   sample-report context card and the "All solutions / Partner program"
   footer. Each panel centers under its trigger, clamped inside the
   container — never a wall, never a spill. Research is a page of its
   own, no dropdown. Hover intent (80ms), graceful close (150ms), full
   keyboard support (Esc, focus). On mobile the drawer is the
   reference's sheet: grouped accordions, one open at a time, Research
   a plain link. */

import { Fragment, useEffect, useRef, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { NAV } from "@/lib/site";
import { Lockup, ArrowRight } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { Scramble } from "@/components/fx/scramble";
import { NavArt, type NavArtName } from "@/components/fx/nav-art";

/* ------------------------------------------------------------- ticker -- */

export function AnnouncementBar() {
  const pathname = usePathname();
  // The band is the home page's chrome only — the reference carries it on
  // its home alone; every other route opens directly on its field.
  // Chantier 184 — the Atlas restyle: the PixelField flanks are gone; the
  // band is light paper under a hairline, the announcement rides a
  // .pill-tag chip, the message and the door stay word for word.
  if (pathname !== "/") return null;
  return (
    <div className="bg-paper text-ink relative z-[60] hairline-b overflow-hidden">
      <div className="relative flex min-h-10 items-center justify-center gap-3 px-4 py-1.5">
        <span className="pill-tag shrink-0">Pilot cohort 01</span>
        <p className="relative z-10 text-center text-[0.8125rem] text-ink-2 min-w-0">
          <span className="whitespace-nowrap hidden min-[520px]:inline">
            opens early 2027 — <span className="text-ink font-medium">scope in writing, proof in every finding.</span>
          </span>
          <span className="whitespace-nowrap min-[520px]:hidden font-medium">early 2027</span>
        </p>
        <span aria-hidden="true" className="hidden min-[520px]:inline-block w-px h-3.5 bg-hairline-2 shrink-0" />
        <Link
          href="/demo"
          className="shrink-0 font-mono text-[0.6875rem] font-medium tracking-[0.08em] uppercase text-ink hover:underline underline-offset-4 transition-opacity hover:opacity-70"
        >
          Request access →
        </Link>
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

/* The Platform panel's two columns — the reference's exact set and
   order. Attack: the four products. More: the preview, the research
   flagship, the integrations, the walkthrough — four rows, the same
   55px pitch. The overview lives in the panel's footer bar, not in a
   column. */
const ATTACK_ITEMS: Item[] = [
  { label: "Web & API pentest", href: "/products/web-app-pentesting", note: "AI agents test your live app", art: "webapp" },
  { label: "Source code review", href: "/products/white-box-pentest", note: "Finds flaws an attacker could use", art: "whitebox" },
  { label: "Pull request review", href: "/products/pr-review", note: "Checks each GitHub pull request", art: "review" },
  { label: "Cloud security", href: "/products/cloud-security", note: "A read-only check of your cloud", art: "cloud" },
];

const MORE_ITEMS: Item[] = [
  { label: "Defend", href: "/defend", note: "Spots AI agents attacking your app", art: "defend", badge: "Preview" },
  { label: "The offensive turn", href: "/blog/the-offensive-turn", note: "Our research manifesto", art: "record" },
  { label: "Integrations", href: "/integrations", note: "GitHub, Slack, Jira, Linear and MCP", art: "integrations" },
  { label: "How it works", href: "/how-it-works", note: "Step by step, from URL to fix", art: "steps" },
];

/* The Solutions panel's two columns — By need (four rows), By company
   (three rows) with the Industries links tacked under the second
   column, exactly the reference's third group. */
const BY_NEED_ITEMS: Item[] = [
  { label: "One-time pentest", href: "/products/pentest", note: "One report, then one retest", art: "onetime" },
  { label: "SOC 2 evidence", href: "/solutions/soc-2", note: "Pentest proof for your auditor", art: "soc2" },
  { label: "Compare Harch", href: "/compare", note: "Next to pentest firms and scanners", art: "compare" },
  { label: "Security & data handling", href: "/security", note: "What we touch and what we keep", art: "datahand" },
];

const BY_COMPANY_ITEMS: Item[] = [
  { label: "Startups", href: "/solutions/startups", note: "The pentest big buyers ask for", art: "startups" },
  { label: "Enterprise", href: "/enterprise", note: "Many apps and teams in one place", art: "enterprise" },
  { label: "Government & defense", href: "/government", note: "Agencies and public portals", art: "government" },
];

const INDUSTRY_ITEMS: { label: string; href: string }[] = [
  { label: "Fintech", href: "/solutions/fintech" },
  { label: "Banking", href: "/solutions/banks" },
  { label: "Healthcare", href: "/solutions/healthcare" },
];

/* the panels' footer bars — Platform carries the overview alone;
   Solutions carries the full index and the partner door */
const PLATFORM_FOOTER = { label: "Platform overview", href: "/products" };
const SOLUTIONS_FOOTER = {
  left: { label: "All solutions", href: "/solutions" },
  right: { prefix: "For MSPs and resellers:", label: "Partner program", href: "/partner" },
};

/* the sample-report context card — Solutions' third column: the honest
   door, no theater. Title, one line, the link (chantier 185 — the
   animated check rows are retired). */
const SAMPLE_REPORT = {
  kicker: "Sample report",
  href: "/products/pentest#sample-report",
  title: "The sample report — public",
  line: "Every section, cut open, with the five questions that expose a hollow one.",
  cta: "Read it",
};

/* ----------------------------------------------------------------- nav -- */

export function Navbar() {
  const pathname = usePathname();
  const [openMenu, setOpenMenu] = useState<string | null>(null);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [openGroup, setOpenGroup] = useState<"Platform" | "Solutions" | null>(null);
  const [tone, setTone] = useState<"day" | "night">("day");
  const [scrolled, setScrolled] = useState(false);
  const [panelLeft, setPanelLeft] = useState<number>(0);
  const openTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const closeTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const headerRef = useRef<HTMLElement | null>(null);
  const barRef = useRef<HTMLDivElement | null>(null);
  const triggerRefs = useRef<Record<string, HTMLAnchorElement | null>>({});

  useEffect(() => {
    setMobileOpen(false);
    setOpenMenu(null);
    setOpenGroup(null);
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

  /* the panel centers under its trigger, clamped inside the container —
     the reference's anchoring, measured live so it can never spill */
  const place = (label: string) => {
    const trig = triggerRefs.current[label];
    const bar = barRef.current;
    if (!trig || !bar) return;
    const tr = trig.getBoundingClientRect();
    const br = bar.getBoundingClientRect();
    const cx = tr.left + tr.width / 2 - br.left;
    const w = 900;
    const maxLeft = Math.max(0, br.width - w);
    setPanelLeft(Math.min(Math.max(cx - w / 2, 0), maxLeft));
  };

  const open = (label: string) => {
    if (closeTimer.current) clearTimeout(closeTimer.current);
    openTimer.current = setTimeout(() => {
      place(label);
      setOpenMenu(label);
    }, 80);
  };
  const scheduleClose = () => {
    if (openTimer.current) clearTimeout(openTimer.current);
    closeTimer.current = setTimeout(() => setOpenMenu(null), 150);
  };

  /* while a panel is open, a resize re-clamps it in place */
  useEffect(() => {
    if (!openMenu) return;
    const onResize = () => place(openMenu);
    window.addEventListener("resize", onResize);
    return () => window.removeEventListener("resize", onResize);
  }, [openMenu]);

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
        <div ref={barRef} className="container-h relative flex h-16 items-center justify-between gap-6">
          <Link href="/" aria-label="Harch Security — home" className="flex items-center gap-3 shrink-0">
            <Lockup height={26} tone={tone === "night" ? "cream" : "ink"} live />
          </Link>

          {/* desktop nav — Platform and Solutions each open THEIR panel;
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
                        ref={hasMenu ? (el) => { triggerRefs.current[group.label] = el; } : undefined}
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
                              place(group.label);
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
            {/* the index summon — chantier 186: the whole site, one keystroke */}
            <button
              type="button"
              aria-label="Open the site index (Ctrl K or Command K)"
              onClick={() => window.dispatchEvent(new CustomEvent("harch:cmdk"))}
              className={`nav-cmdk hidden lg:inline-flex items-center gap-1.5 font-mono text-[0.6875rem] tracking-[0.08em] uppercase transition-colors ${
                tone === "night"
                  ? "text-cream-2 hover:text-cream border-nline"
                  : "text-ink-2 hover:text-ink border-hairline-2"
              }`}
            >
              <svg width="12" height="12" viewBox="0 0 16 16" fill="none" aria-hidden="true">
                <circle cx="7" cy="7" r="5" stroke="currentColor" strokeWidth="1.5" />
                <path d="M11 11l3.5 3.5" stroke="currentColor" strokeWidth="1.5" />
              </svg>
              Search
              <kbd aria-hidden="true">⌘K</kbd>
            </button>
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
              <Scramble text="Request access" trigger="hover" duration={420} />
              <span className="btn-arrow" aria-hidden="true">→</span>
            </Link>
            {/* mobile toggle — the 44px touch floor */}
            <button
              className="lg:hidden flex flex-col items-center justify-center gap-[5px] w-11 h-11 -mr-2"
              aria-label={mobileOpen ? "Close menu" : "Open menu"}
              aria-expanded={mobileOpen}
              onClick={() => {
                setMobileOpen((v) => !v);
                setOpenGroup(null);
              }}
            >
              <span className={`nav-bar h-[1.5px] w-5 transition-transform ${tone === "night" ? "bg-cream" : "bg-ink"} ${mobileOpen ? "translate-y-[6.5px] rotate-45" : ""}`} />
              <span className={`nav-bar h-[1.5px] w-5 transition-opacity ${tone === "night" ? "bg-cream" : "bg-ink"} ${mobileOpen ? "opacity-0" : ""}`} />
              <span className={`nav-bar h-[1.5px] w-5 transition-transform ${tone === "night" ? "bg-cream" : "bg-ink"} ${mobileOpen ? "-translate-y-[6.5px] -rotate-45" : ""}`} />
            </button>
          </div>

          {/* the open panel — centered under its trigger, clamped in the
              container: never a wall, never a spill */}
          {openMenu && (openMenu === "Platform" || openMenu === "Solutions") && (
            <div
              className="absolute top-full pt-2.5 z-50"
              style={{ left: `${panelLeft}px` }}
              onMouseEnter={() => open(openMenu)}
              onMouseLeave={scheduleClose}
            >
              {openMenu === "Platform" ? <PlatformPanel /> : <SolutionsPanel />}
            </div>
          )}
        </div>
      </header>

      {/* mobile drawer — outside <header> so position:fixed anchors to the
          viewport. The reference's sheet: grouped accordions, one open at
          a time; Research is a plain link. */}
      <div
        className={`lg:hidden fixed inset-0 top-0 z-40 bg-paper transition-transform duration-300 ${
          mobileOpen ? "translate-y-0" : "-translate-y-full"
        }`}
        style={{ transitionTimingFunction: "cubic-bezier(.32,.72,0,1)" }}
        aria-hidden={!mobileOpen}
        inert={!mobileOpen}
      >
        <div className="container-h pt-[84px] pb-10 h-full overflow-y-auto">
          {/* the index summon — mobile's door to the ⌘K palette */}
          <button
            type="button"
            onClick={() => {
              window.dispatchEvent(new CustomEvent("harch:cmdk"));
              setMobileOpen(false);
            }}
            className="mb-5 w-full flex items-center gap-2.5 rounded-xl border border-hairline-2 bg-paper-2 px-4 py-3.5 text-left"
          >
            <svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true" className="text-ink-3">
              <circle cx="7" cy="7" r="5" stroke="currentColor" strokeWidth="1.5" />
              <path d="M11 11l3.5 3.5" stroke="currentColor" strokeWidth="1.5" />
            </svg>
            <span className="font-mono text-[0.8125rem] text-ink-3">Search the estate…</span>
          </button>
          <nav aria-label="Mobile">
            <MobileGroup
              id="mnav-platform"
              label="Platform"
              open={openGroup === "Platform"}
              onToggle={() => setOpenGroup(openGroup === "Platform" ? null : "Platform")}
            >
              <MobileCol head="Attack" items={ATTACK_ITEMS} />
              <MobileCol head="More" items={MORE_ITEMS} />
              <Link href="/products" className="block kicker py-3 hover:underline underline-offset-4">
                Platform overview →
              </Link>
            </MobileGroup>

            <MobileGroup
              id="mnav-solutions"
              label="Solutions"
              open={openGroup === "Solutions"}
              onToggle={() => setOpenGroup(openGroup === "Solutions" ? null : "Solutions")}
            >
              <MobileCol head="By need" items={BY_NEED_ITEMS} />
              <MobileCol head="By company" items={BY_COMPANY_ITEMS} />
              <div className="pb-1">
                <p className="kicker py-2">Industries</p>
                <p className="flex flex-wrap items-center gap-x-2 gap-y-1 text-[1.0625rem]">
                  {INDUSTRY_ITEMS.map((it, i) => (
                    <Fragment key={it.href}>
                      {i > 0 && <span className="text-ink-3" aria-hidden="true">·</span>}
                      <Link href={it.href} className="text-ink-2 hover:text-ink transition-colors">
                        {it.label}
                      </Link>
                    </Fragment>
                  ))}
                </p>
              </div>
              <Link href="/solutions" className="block kicker py-3 hover:underline underline-offset-4">
                All solutions →
              </Link>
            </MobileGroup>

            <div className="hairline-b py-4">
              <Link href="/blog" className="display-3 flex items-center justify-between text-ink">
                The research <ArrowRight className="text-ink-3" />
              </Link>
            </div>
            <div className="hairline-b py-4">
              <Link
                href="/demo"
                className="font-mono text-[0.75rem] font-medium tracking-[0.12em] uppercase text-ink-2 hover:text-ink transition-colors"
              >
                Sign in →
              </Link>
            </div>
          </nav>

          <div className="pt-6 flex flex-col gap-3">
            <Link href="/demo" className="btn btn-primary justify-center">
              Request access <span className="btn-arrow" aria-hidden="true">→</span>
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

/* ------------------------------------------------------- the two panels -- */

/* a column of rows — pixel icon + label + one-line note, the 55px pitch */
function MenuCol({ head, href, items, last = false }: { head: string; href?: string; items: Item[]; last?: boolean }) {
  return (
    <div className={`py-2.5 min-w-0 ${last ? "" : "border-r border-hairline"}`}>
      {href ? (
        <Link href={href} className="px-5 pb-1.5 pt-1.5 kicker hover:underline underline-offset-4 block">
          {head} →
        </Link>
      ) : (
        <p className="px-5 pb-1.5 pt-1.5 kicker">{head}</p>
      )}
      <ul>
        {items.map((item) => (
          <li key={item.href + item.label}>
            <Link href={item.href} className="group flex items-center gap-3 px-5 py-2 hover:bg-paper-2 transition-colors">
              <NavArt name={item.art} size={36} />
              <span className="min-w-0 flex-1">
                <span className="flex items-center gap-2 text-[0.875rem] font-medium text-ink">
                  {item.label}
                  {item.badge && (
                    <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-acid-2 border border-acid-2/40 rounded-[2px] px-1 py-px leading-none">
                      {item.badge}
                    </span>
                  )}
                  <ActiveDot href={item.href} />
                </span>
                {item.note && (
                  <span className="block text-[0.75rem] text-ink-3 leading-snug mt-0.5 whitespace-nowrap overflow-hidden text-ellipsis">{item.note}</span>
                )}
              </span>
              <ArrowRight className="text-ink-3 opacity-0 -translate-x-1 transition-all group-hover:opacity-100 group-hover:translate-x-0 shrink-0" />
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}

/* the shared footer bar */
function PanelFooter({ left, right }: { left: { label: string; href: string }; right?: { prefix?: string; label: string; href: string } }) {
  return (
    <div className="flex items-center justify-between gap-4 border-t border-hairline bg-paper-2/60 px-5 py-2.5">
      <Link
        href={left.href}
        className="kicker text-ink-2 hover:text-ink transition-colors inline-flex items-center gap-1.5 hover:underline underline-offset-4"
      >
        {left.label} <ArrowRight />
      </Link>
      {right && (
        <span className="flex items-center gap-1.5 text-[0.75rem] text-ink-3">
          {right.prefix && <span>{right.prefix}</span>}
          <Link
            href={right.href}
            className="kicker text-ink-2 hover:text-ink transition-colors inline-flex items-center gap-1.5 hover:underline underline-offset-4"
          >
            {right.label} <ArrowRight />
          </Link>
        </span>
      )}
    </div>
  );
}

/* the Platform panel — the reference's two-column card: Attack, More,
   the overview in the footer bar. Nothing else. */
function PlatformPanel() {
  return (
    <div
      className="h-rise-sm relative border border-hairline-2 bg-paper shadow-[0_32px_64px_-20px_rgba(26,24,21,0.22)] rounded-[3px] overflow-hidden w-[900px] max-w-[calc(100vw-2.5rem)]"
      style={{ "--d": "0ms" } as React.CSSProperties}
    >
      <Corners color="var(--color-acid-2)" />
      <div className="grid grid-cols-2">
        <MenuCol head="Attack" href="/attack" items={ATTACK_ITEMS} />
        <MenuCol head="More" items={MORE_ITEMS} last />
      </div>
      <PanelFooter left={PLATFORM_FOOTER} />
    </div>
  );
}

/* the Solutions panel — By need, By company (+ Industries), the
   sample-report card third, the index and the partner door in the
   footer bar */
function SolutionsPanel() {
  return (
    <div
      className="h-rise-sm relative border border-hairline-2 bg-paper shadow-[0_32px_64px_-20px_rgba(26,24,21,0.22)] rounded-[3px] overflow-hidden w-[900px] max-w-[calc(100vw-2.5rem)]"
      style={{ "--d": "0ms" } as React.CSSProperties}
    >
      <Corners color="var(--color-acid-2)" />
      <div className="grid grid-cols-[minmax(0,1fr)_minmax(0,1fr)_260px]">
        <MenuCol head="By need" items={BY_NEED_ITEMS} />
        <div className="border-r border-hairline py-2.5 min-w-0 flex flex-col">
          <div className="flex-1">
            <p className="px-5 pb-1.5 pt-1.5 kicker">By company</p>
            <ul>
              {BY_COMPANY_ITEMS.map((item) => (
                <li key={item.href + item.label}>
                  <Link href={item.href} className="group flex items-center gap-3 px-5 py-2 hover:bg-paper-2 transition-colors">
                    <NavArt name={item.art} size={36} />
                    <span className="min-w-0 flex-1">
                      <span className="flex items-center gap-2 text-[0.875rem] font-medium text-ink">
                        {item.label}
                        <ActiveDot href={item.href} />
                      </span>
                      {item.note && (
                        <span className="block text-[0.75rem] text-ink-3 leading-snug mt-0.5 whitespace-nowrap overflow-hidden text-ellipsis">{item.note}</span>
                      )}
                    </span>
                    <ArrowRight className="text-ink-3 opacity-0 -translate-x-1 transition-all group-hover:opacity-100 group-hover:translate-x-0 shrink-0" />
                  </Link>
                </li>
              ))}
            </ul>
          </div>
          <div className="px-5 pb-1 pt-1 border-t border-hairline mt-2">
            <p className="kicker pt-1.5 pb-1">Industries</p>
            <p className="flex flex-wrap items-center gap-x-2 gap-y-1 text-[0.8125rem]">
              {INDUSTRY_ITEMS.map((it, i) => (
                <Fragment key={it.href}>
                  {i > 0 && <span className="text-ink-3" aria-hidden="true">·</span>}
                  <Link href={it.href} className="text-ink-2 hover:text-ink transition-colors hover:underline underline-offset-4">
                    {it.label}
                  </Link>
                </Fragment>
              ))}
            </p>
          </div>
        </div>
        <SampleReportCard />
      </div>
      <PanelFooter left={SOLUTIONS_FOOTER.left} right={SOLUTIONS_FOOTER.right} />
    </div>
  );
}

/* the context card — the sample report, third column of the Solutions
   panel: a simple honest card — title, one line, the door */
function SampleReportCard() {
  const r = SAMPLE_REPORT;
  return (
    <div className="bg-paper-2/60 p-4 flex flex-col">
      <p className="kicker kicker-acid mb-3">{r.kicker}</p>
      <p className="text-[0.875rem] font-medium text-ink leading-snug">{r.title}</p>
      <p className="mt-1.5 font-mono text-[0.625rem] leading-relaxed tracking-[0.06em] text-ink-3">
        {r.line}
      </p>
      <Link
        href={r.href}
        className="mt-auto pt-3 kicker hover:underline underline-offset-4 text-ink-2 hover:text-ink transition-colors inline-flex items-center gap-1.5"
      >
        {r.cta} <ArrowRight />
      </Link>
    </div>
  );
}

/* ------------------------------------------------------------ mobile -- */

/* one accordion of the mobile sheet — the big header, the plus that
   folds into a minus, the rows riding the 0fr→1fr grid */
function MobileGroup({
  id,
  label,
  open,
  onToggle,
  children,
}: {
  id: string;
  label: string;
  open: boolean;
  onToggle: () => void;
  children: React.ReactNode;
}) {
  return (
    <div className="hairline-b">
      <button
        type="button"
        aria-expanded={open}
        aria-controls={id}
        onClick={onToggle}
        className="w-full flex items-center justify-between gap-4 py-4"
      >
        <span className="display-3 text-ink">{label}</span>
        <span
          className={`grid place-items-center w-8 h-8 border transition-colors ${
            open ? "bg-ink text-paper border-ink" : "border-hairline-2 text-ink"
          }`}
          aria-hidden="true"
        >
          <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
            <path d="M1.5 6h9" stroke="currentColor" strokeWidth="1.4" />
            <path d="M6 1.5v9" stroke="currentColor" strokeWidth="1.4" className={`transition-opacity duration-200 ${open ? "opacity-0" : "opacity-100"}`} />
          </svg>
        </span>
      </button>
      <div
        id={id}
        className={`grid transition-[grid-template-rows] duration-300 ease-[cubic-bezier(.32,.72,0,1)] ${open ? "grid-rows-[1fr]" : "grid-rows-[0fr]"}`}
      >
        <div className="overflow-hidden">
          <div className="pb-3">{children}</div>
        </div>
      </div>
    </div>
  );
}

/* a group's column inside an accordion — kicker + icon rows, no notes:
   the reference's mobile rows are label-only */
function MobileCol({ head, items }: { head: string; items: Item[] }) {
  return (
    <div className="pb-1">
      <p className="kicker py-2">{head}</p>
      <ul>
        {items.map((item) => (
          <li key={item.href + item.label}>
            <Link href={item.href} className="flex items-center gap-3 py-2.5">
              <NavArt name={item.art} size={40} />
              <span className="flex items-center gap-2 text-[1.0625rem] text-ink-2">
                {item.label}
                {item.badge && (
                  <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-acid-2 border border-acid-2/40 rounded-[2px] px-1 py-px">
                    {item.badge}
                  </span>
                )}
              </span>
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}

/* the active-route dot, extracted so the panels stay pure */
function ActiveDot({ href }: { href: string }) {
  const pathname = usePathname();
  const base = href.split("#")[0];
  const active = pathname === base || pathname.startsWith(base + "/");
  if (!active) return null;
  return <span className="h-1.5 w-1.5 rounded-full bg-acid" aria-hidden="true" />;
}
