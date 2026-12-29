"use client";

/* The chrome: announcement ticker, mega-menu navigation, mobile drawer.
   Chantier 188 — the cinema pass: the two triggers (Platform,
   Solutions) now share ONE stage, dead-center of the container — every
   menu departs from and arrives at the same address, and the stage's
   height morphs between scenes (layout spring, from the score). Behind
   the open stage rides the thin frost: 3px of blur under a 12% ink
   veil (globals §8). The three doors carry one hairline of ink that
   glides between them (layoutId + spring), perfectly centered under
   whichever label owns the pointer or the route. Research is a page of
   its own, no dropdown. Hover intent (80ms), graceful close (150ms),
   full keyboard support (Esc, focus). On mobile the drawer is the
   reference's sheet: grouped accordions, one open at a time, Research
   a plain link — its rows now stagger in behind the slide (the score). */

import { Fragment, useEffect, useRef, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { AnimatePresence, motion } from "motion/react";
import { NAV } from "@/lib/site";
import { Lockup, ArrowRight } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { Scramble } from "@/components/fx/scramble";
import { NavArt, type NavArtName } from "@/components/fx/nav-art";
import { PixelField } from "@/components/fx/pixel-field";
import {
  DUR, EASE, SPRING,
  drawerItem, drawerList,
  megaColumn, megaFooter, megaScene,
} from "@/components/motion/score";
import { Magnetic } from "@/components/fx/magnetic";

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

/* the sample-report context card — Solutions' third column, the
   reference's mini-illustration: the proof sheet, severity tick rows
   that pop in on open, then the heading, the honest body, the door */
const SAMPLE_REPORT = {
  kicker: "Sample report",
  href: "/products/pentest#sample-report",
  heading: "Read a sample pentest report",
  body: "The full report from a test of Meridian, a made-up target.",
  cta: "Open the report",
  rows: [
    ["the requests", true],
    ["the impact", true],
    ["the origin line", true],
    ["the fix, scoped", true],
    ["the retest", false],
  ] as [string, boolean][],
};

/* ----------------------------------------------------------------- nav -- */

export function Navbar() {
  const pathname = usePathname();
  const [openMenu, setOpenMenu] = useState<string | null>(null);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [openGroup, setOpenGroup] = useState<"Platform" | "Solutions" | null>(null);
  const [inkFor, setInkFor] = useState<string | null>(null);
  const [tone, setTone] = useState<"day" | "night">("day");
  const [scrolled, setScrolled] = useState(false);
  const [panelLeft, setPanelLeft] = useState<number>(0);
  const openTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const closeTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const headerRef = useRef<HTMLElement | null>(null);
  const barRef = useRef<HTMLDivElement | null>(null);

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

  /* chantier 188 — the stage no longer chases its trigger: it lives at
     ONE address, dead-center of the container, so Platform and
     Solutions depart from and arrive at the same place — the rational
     stage. Measured live so it can never spill. */
  const placeCentered = () => {
    const bar = barRef.current;
    if (!bar) return;
    const w = Math.min(900, bar.clientWidth);
    setPanelLeft(Math.max(0, (bar.clientWidth - w) / 2));
  };

  const open = (label: string) => {
    if (closeTimer.current) clearTimeout(closeTimer.current);
    openTimer.current = setTimeout(() => {
      placeCentered();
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
    const onResize = () => placeCentered();
    window.addEventListener("resize", onResize);
    return () => window.removeEventListener("resize", onResize);
  }, [openMenu]);

  const isActive = (href: string) =>
    href === "/" ? pathname === "/" : pathname === href || pathname.startsWith(href + "/");

  /* the ink's address: the hovered door wins while the pointer is in
     the bar, the active route holds it otherwise — one element, one
     spring, always centered under its owner */
  const activeLabel = NAV.find((g) => isActive(g.href))?.label ?? null;
  const inkTarget = inkFor ?? activeLabel;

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
        {/* chantier 187 (C) — the reading-progress hairline: pure CSS
            scroll-driven animation (see globals §7), tone-aware, hidden
            where the timeline is unsupported and under reduced motion */}
        <span aria-hidden="true" className="nav-progress" />
        <div ref={barRef} className="container-h relative flex h-16 items-center justify-between gap-6">
          <Link href="/" aria-label="Harch Security — home" className="flex items-center gap-3 shrink-0">
            <Lockup height={26} tone={tone === "night" ? "cream" : "ink"} live />
          </Link>

          {/* desktop nav — Platform and Solutions each open THEIR panel;
              Research is a page of its own */}
          <nav aria-label="Primary" className="hidden lg:block">
            <ul
              className="flex items-center gap-1"
              onMouseLeave={() => setInkFor(null)}
            >
              {NAV.map((group) => {
                const hasMenu = group.label === "Platform" || group.label === "Solutions";
                return (
                  <li
                    key={group.label}
                    className="relative"
                    onMouseEnter={() => {
                      setInkFor(group.label);
                      if (hasMenu) open(group.label);
                    }}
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
                              placeCentered();
                              setOpenMenu(group.label);
                            }
                          }
                        }}
                        onFocus={() => {
                          setInkFor(group.label);
                          if (hasMenu) open(group.label);
                        }}
                        className={`nav-ul nav-link relative flex items-center gap-2 px-3.5 py-2.5 font-mono text-[0.75rem] tracking-[0.12em] uppercase transition-colors ${
                          isActive(group.href) || openMenu === group.label ? (tone === "night" ? "text-cream" : "text-ink") : tone === "night" ? "" : "text-ink-2 hover:text-ink"
                        }`}
                      >
                        {group.label}
                        {hasMenu && (
                          <motion.span
                            aria-hidden="true"
                            className="grid"
                            animate={{ rotate: openMenu === group.label ? 180 : 0 }}
                            transition={SPRING.press}
                          >
                            <svg width="9" height="6" viewBox="0 0 9 6" fill="none">
                              <path d="M1 1l3.5 3.5L8 1" stroke="currentColor" strokeWidth="1.2" />
                            </svg>
                          </motion.span>
                        )}
                        {inkTarget === group.label && (
                          <motion.span
                            layoutId="nav-ink"
                            className="nav-ink"
                            transition={SPRING.ink}
                            initial={{ opacity: 0 }}
                            animate={{ opacity: 1 }}
                          />
                        )}
                      </Link>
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
            <Magnetic strength={0.16} range={5} className="hidden sm:inline-flex">
              <Link
                href="/demo"
                className="btn btn-primary btn-notch !py-2.5 !px-4 !text-[0.75rem] group/mega"
              >
                <Scramble text="Request access" trigger="view" duration={420} />
                <span className="btn-arrow" aria-hidden="true">→</span>
              </Link>
            </Magnetic>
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

          {/* chantier 188 — the shared stage: ONE centered address for
              both scenes; the frosted surface morphs its height between
              them (layout spring), the scenes crossfade in place */}
          <AnimatePresence>
            {openMenu && (openMenu === "Platform" || openMenu === "Solutions") && (
              <motion.div
                key="mega-stage"
                className="absolute top-full pt-2.5 z-50"
                style={{ left: `${panelLeft}px` }}
                initial={{ opacity: 0, y: -10, scale: 0.985 }}
                animate={{ opacity: 1, y: 0, scale: 1 }}
                exit={{ opacity: 0, y: -8, scale: 0.99, transition: { duration: DUR.move, ease: EASE.exit } }}
                transition={{ duration: DUR.panel, ease: EASE.express }}
                onMouseEnter={() => open(openMenu)}
                onMouseLeave={scheduleClose}
              >
                <motion.div layout transition={SPRING.panel} className="mega-surface">
                  <Corners color="var(--color-acid-2)" />
                  <AnimatePresence mode="popLayout">
                    <motion.div key={openMenu} variants={megaScene} initial="hidden" animate="show" exit="exit">
                      {openMenu === "Platform" ? <PlatformPanel /> : <SolutionsPanel />}
                    </motion.div>
                  </AnimatePresence>
                </motion.div>
              </motion.div>
            )}
          </AnimatePresence>
        </div>
      </header>

      {/* chantier 188 — the thin frost behind the open stage: 3px of
          blur under a 12% ink veil (globals §8). It dims nothing, it
          only tells the page to step back. */}
      <AnimatePresence>
        {openMenu && (
          <motion.div
            key="nav-scrim"
            className="nav-scrim"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: DUR.fade }}
          />
        )}
      </AnimatePresence>

      {/* mobile drawer — outside <header> so position:fixed anchors to the
          viewport. The reference's sheet: grouped accordions, one open at
          a time; Research is a plain link. Chantier 188: the slide reads
          the score (scene + harch) and its rows stagger in behind it. */}
      <motion.div
        className="lg:hidden fixed inset-0 top-0 z-40 bg-paper"
        initial={false}
        animate={{ y: mobileOpen ? "0%" : "-100%" }}
        transition={{ duration: DUR.scene, ease: EASE.harch }}
        aria-hidden={!mobileOpen}
        inert={!mobileOpen}
      >
        <motion.div
          className="container-h pt-[84px] pb-10 h-full overflow-y-auto"
          variants={drawerList}
          initial="hidden"
          animate={mobileOpen ? "show" : "hidden"}
        >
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

            <motion.div variants={drawerItem} className="hairline-b py-4">
              <Link href="/blog" className="display-3 flex items-center justify-between text-ink">
                The research <ArrowRight className="text-ink-3" />
              </Link>
            </motion.div>
            <motion.div variants={drawerItem} className="hairline-b py-4">
              <Link
                href="/demo"
                className="font-mono text-[0.75rem] font-medium tracking-[0.12em] uppercase text-ink-2 hover:text-ink transition-colors"
              >
                Sign in →
              </Link>
            </motion.div>
          </nav>

          <motion.div variants={drawerItem} className="pt-6 flex flex-col gap-3">
            <Link href="/demo" className="btn btn-primary justify-center">
              Request access <span className="btn-arrow" aria-hidden="true">→</span>
            </Link>
            <Link href="/blog/the-offensive-turn" className="btn btn-ghost justify-center">
              Read the letter
            </Link>
          </motion.div>
        </motion.div>
      </motion.div>
    </>
  );
}

/* ------------------------------------------------------- the two panels -- */

/* a column of rows — pixel icon + label + one-line note, the 55px pitch */
function MenuCol({ head, href, items, last = false }: { head: string; href?: string; items: Item[]; last?: boolean }) {
  return (
    <motion.div variants={megaColumn} className={`py-2.5 min-w-0 ${last ? "" : "border-r border-hairline"}`}>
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
    </motion.div>
  );
}

/* the shared footer bar */
function PanelFooter({ left, right }: { left: { label: string; href: string }; right?: { prefix?: string; label: string; href: string } }) {
  return (
    <motion.div variants={megaFooter} className="flex items-center justify-between gap-4 border-t border-hairline bg-paper-2/60 px-5 py-2.5">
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
    </motion.div>
  );
}

/* the Platform panel — the reference's two-column card: Attack, More,
   the overview in the footer bar. Nothing else. */
function PlatformPanel() {
  return (
    <div>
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
    <div>
      <div className="grid grid-cols-[minmax(0,1fr)_minmax(0,1fr)_260px]">
        <MenuCol head="By need" items={BY_NEED_ITEMS} />
        <motion.div variants={megaColumn} className="border-r border-hairline py-2.5 min-w-0 flex flex-col">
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
        </motion.div>
        <SampleReportCard />
      </div>
      <PanelFooter left={SOLUTIONS_FOOTER.left} right={SOLUTIONS_FOOTER.right} />
    </div>
  );
}

/* the context card — the sample report, third column of the Solutions
   panel: the proof sheet pops in, the heading carries the promise, the
   body stays honest about Meridian */
function SampleReportCard() {
  const r = SAMPLE_REPORT;
  return (
    <motion.div variants={megaColumn} className="bg-paper-2/60 p-4 flex flex-col">
      <p className="kicker kicker-acid mb-3">{r.kicker}</p>
      <div className="relative rounded-[3px] border border-hairline bg-paper p-3 mb-3">
        <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-ink-3 mb-2">Finding 001 — what it carries</p>
        <div className="flex flex-col">
          {r.rows.map(([label, done], i) => (
            <span key={label} className="flex items-center gap-2.5 py-1 h-pop" style={{ "--d": `${80 + i * 90}ms` } as React.CSSProperties}>
              {done ? (
                <svg width="11" height="11" viewBox="0 0 12 12" aria-hidden="true" className="shrink-0">
                  <path d="M2 6.5 5 9.5 10 3" stroke="var(--color-acid-2)" strokeWidth="1.6" fill="none" />
                </svg>
              ) : (
                <span className="w-[11px] h-[11px] rounded-full border border-hairline-2 grid place-items-center shrink-0">
                  <i className="w-1.5 h-1.5 rounded-full bg-acid-2 h-blink" />
                </span>
              )}
              <span className={`font-mono text-[0.625rem] ${done ? "text-ink-2" : "text-ink-3"}`}>{label}</span>
            </span>
          ))}
        </div>
      </div>
      <p className="text-[0.875rem] font-medium text-ink leading-snug">{r.heading}</p>
      <p className="mt-1 font-mono text-[0.625rem] leading-relaxed tracking-[0.06em] text-ink-3">
        {r.body}
      </p>
      <Link
        href={r.href}
        className="mt-auto pt-3 kicker hover:underline underline-offset-4 text-ink-2 hover:text-ink transition-colors inline-flex items-center gap-1.5"
      >
        {r.cta} <ArrowRight />
      </Link>
    </motion.div>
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
    <motion.div variants={drawerItem} className="hairline-b">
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
    </motion.div>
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
