"use client";

/* The chrome: announcement ticker, mega-menu navigation, mobile drawer.
   The mega-menu opens with hover intent (80ms) and closes with grace (150ms),
   carries a two-pane layout — item rows with signal-dot glyphs and a context
   card — full keyboard support (Esc, focus) and stepped underlines. */

import { useEffect, useRef, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { NAV, SITE } from "@/lib/site";
import { Lockup, Signal, ArrowRight } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { Scramble } from "@/components/fx/scramble";
import { PixelField } from "@/components/fx/pixel-field";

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

/* -------------------------------------------------------------- glyphs -- */

/* 3×3 signal-dot glyphs — the mark's own vocabulary, one pattern per item. */
const GLYPHS: Record<string, string> = {
  console: "100100111",
  overview: "110111011",
  blackbox: "111101111",
  whitebox: "010111010",
  review: "101011101",
  cloud: "011110110",
  agents: "101010101",
  report: "101111101",
  walkthrough: "010101111",
  comparew: "011011010",
  all: "111111111",
  startups: "001011100",
  security: "010010111",
  engineering: "101101000",
  enterprise: "110111111",
  guides: "011110100",
  writing: "100110001",
  how: "111000111",
  about: "110110110",
  status: "010111010",
  trust: "101110101",
  contact: "111010111",
  desk: "011110010",
  record: "110010110",
};

function Glyph({ name }: { name: string }) {
  const p = GLYPHS[name] ?? GLYPHS.overview;
  return (
    <span className="grid grid-cols-3 gap-[2.5px] shrink-0" aria-hidden="true">
      {p.split("").map((c, i) => (
        <i
          key={i}
          className="w-[3.5px] h-[3.5px] rounded-full"
          style={{ background: "var(--color-ink)", opacity: c === "1" ? 0.92 : 0.22 }}
        />
      ))}
    </span>
  );
}

/* ------------------------------------------------------------ mega menu -- */

type Item = { label: string; href: string; note?: string; glyph?: string };

const CONTEXT: Record<string, { kicker: string; body: React.ReactNode; cta: string; href: string }> = {
  Platform: {
    kicker: "How a finding reads",
    href: "/report",
    cta: "Open the sample report",
    body: (
      /* the proof sheet — what every finding carries, rows draw in on open */
      <div className="relative rounded-[3px] border border-hairline bg-paper-2/70 p-3.5">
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
  Solutions: {
    kicker: "Pilot cohort 01",
    href: "/contact",
    cta: "Talk to the founder",
    body: (
      <p className="text-[0.8125rem] text-ink-2 leading-relaxed">
        The first cohort opens early 2027, scoped directly with the founder — your feedback, our
        attention, no lock-in.
      </p>
    ),
  },
  Research: {
    kicker: "Latest from the lab",
    href: "/writing",
    cta: "Read the writing",
    body: (
      <p className="text-[0.8125rem] text-ink-2 leading-relaxed">
        Essays and field guides on the offense we are encoding — with sources, not slogans.
      </p>
    ),
  },
};

const GROUP_ITEMS: Record<string, Item[]> = {
  Platform: [
    { label: "The console", href: "/console", note: "The operator's workspace — runs, findings, evidence, live", glyph: "console" },
    { label: "Overview", href: "/platform", note: "One platform, four ways in", glyph: "overview" },
    { label: "The walkthrough", href: "/demo", note: "Watch one run, end to end", glyph: "walkthrough" },
    { label: "The run record", href: "/runs/run-041", note: "One run — the map, the log, the record", glyph: "record" },
    { label: "The engagement desk", href: "/desk", note: "The customer's side — scope, review, export, retest", glyph: "desk" },
    { label: "Black-box pentest", href: "/platform/black-box", note: "Your live app, attacked from the outside", glyph: "blackbox" },
    { label: "White-box analysis", href: "/platform/white-box", note: "Your code, read like an attacker", glyph: "whitebox" },
    { label: "Continuous code review", href: "/platform/code-review", note: "Every merge, checked before it ships", glyph: "review" },
    { label: "Cloud attack paths", href: "/platform/cloud", note: "The routes that reach your data", glyph: "cloud" },
    { label: "Agents & integrations", href: "/platform/agents", note: "Findings land where you fix code", glyph: "agents" },
    { label: "Sample report", href: "/report", note: "The engagement report, operable", glyph: "report" },
  ],
  Solutions: [
    { label: "All solutions", href: "/solutions", note: "Where Harch fits", glyph: "all" },
    { label: "Compare the ways", href: "/compare", note: "Four ways to test, one standard of proof", glyph: "comparew" },
    { label: "For startups", href: "/solutions/startups", note: "Your first enterprise deal wants a pentest", glyph: "startups" },
    { label: "For security teams", href: "/solutions/security-teams", note: "An always-on red team, not a queue", glyph: "security" },
    { label: "For engineering teams", href: "/solutions/engineering-teams", note: "Findings that arrive as code", glyph: "engineering" },
    { label: "Enterprise", href: "/solutions/enterprise", note: "Nobody can draw the estate anymore", glyph: "enterprise" },
  ],
  Research: [
    { label: "The lab", href: "/lab", note: "Methods, format, the record — public on purpose", glyph: "trust" },
    { label: "Writing", href: "/writing", note: "Essays from the team building Harch", glyph: "writing" },
    { label: "Field guides", href: "/guides", note: "Pentesting and cloud security, explained with sources", glyph: "guides" },
    { label: "How it works", href: "/how-it-works", note: "From a URL to a verified fix", glyph: "how" },
    { label: "About", href: "/about", note: "Why Harch exists", glyph: "about" },
    { label: "Platform status", href: "/status", note: "What exists, what's next — honestly", glyph: "status" },
  ],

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

  /* chantier 142.1 — the drawer answers Esc the same way the mega-menu does:
     one dismissal grammar for every surface that opens */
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
        <div className="container-h flex h-16 items-center justify-between gap-6">
          <Link href="/" aria-label="Harch Security — home" className="flex items-center gap-3 shrink-0">
            <Lockup height={26} tone={tone === "night" ? "cream" : "ink"} live />
          </Link>

          {/* desktop nav */}
          <nav aria-label="Primary" className="hidden lg:block">
            <ul className="flex items-center gap-1">
              {NAV.map((group, gi) => {
                const items = GROUP_ITEMS[group.label] ?? [];
                const ctx = CONTEXT[group.label];
                const anchorRight = gi >= NAV.length - 2;
                return (
                  <li
                    key={group.label}
                    className="relative"
                    onMouseEnter={() => items.length && open(group.label)}
                    onMouseLeave={scheduleClose}
                  >
                    <div className="flex items-center">
                      <Link
                        href={group.href}
                        aria-expanded={openMenu === group.label}
                        aria-haspopup="true"
                        aria-current={isActive(group.href) ? "page" : undefined}
                        onClick={(e) => {
                          if (openMenu === group.label) {
                            setOpenMenu(null);
                          } else if (items.length) {
                            e.preventDefault();
                            setOpenMenu(group.label);
                          }
                        }}
                        onFocus={() => items.length && open(group.label)}
                        className={`nav-ul nav-link flex items-center gap-2 px-3.5 py-2.5 font-mono text-[0.75rem] tracking-[0.12em] uppercase transition-colors ${
                          isActive(group.href) || openMenu === group.label ? (tone === "night" ? "text-cream" : "text-ink") : tone === "night" ? "" : "text-ink-2 hover:text-ink"
                        }`}
                      >
                        {group.label}
                        {items.length > 0 && (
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

                    {items.length > 0 && openMenu === group.label && (
                      <div
                        className={`absolute top-full pt-2.5 ${anchorRight ? "right-0" : "left-1/2 -translate-x-1/2"}`}
                        onMouseEnter={() => open(group.label)}
                        onMouseLeave={scheduleClose}
                      >
                        <div className="h-rise-sm relative w-[680px] max-w-[calc(100vw-2rem)] border border-hairline-2 bg-paper shadow-[0_32px_64px_-20px_rgba(26,24,21,0.22)] rounded-[3px] overflow-hidden" style={{ "--d": "0ms" } as React.CSSProperties}>
                          <Corners color="var(--color-acid-2)" />
                          <div className="grid grid-cols-[1.25fr_1fr]">
                            {/* items */}
                            <div className="border-r border-hairline py-3">
                              <p className="px-5 pb-2 pt-1 kicker">{group.label}</p>
                              <ul>
                                {items.map((item) => (
                                  <li key={item.href + item.label}>
                                    <Link
                                      href={item.href}
                                      className="group flex items-center gap-3.5 px-5 py-2.5 hover:bg-paper-2 transition-colors"
                                    >
                                      <Glyph name={item.glyph ?? "overview"} />
                                      <span className="min-w-0 flex-1">
                                        <span className="flex items-center gap-2 text-[0.9375rem] text-ink">
                                          {item.label}
                                          {isActive(item.href) && (
                                            <span className="h-1.5 w-1.5 rounded-full bg-acid" aria-hidden="true" />
                                          )}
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
                            {/* context card */}
                            {ctx && (
                              <div className="bg-paper-2/60 p-5 flex flex-col">
                                <p className="kicker kicker-acid mb-3">{ctx.kicker}</p>
                                <div className="flex-1">{ctx.body}</div>
                                <Link
                                  href={ctx.href}
                                  className="mt-auto pt-4 kicker hover:underline underline-offset-4 text-ink-2 hover:text-ink transition-colors flex items-center gap-1.5"
                                >
                                  {ctx.cta} <ArrowRight />
                                </Link>
                              </div>
                            )}
                          </div>
                        </div>
                      </div>
                    )}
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
            {/* mobile toggle — chantier 142 (C2-01): the 44px touch floor */}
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
                  <Link href={group.href} className="block display-3 py-2.5">
                    {group.label} overview
                  </Link>
                </li>
                {(GROUP_ITEMS[group.label] ?? []).map((item) => (
                  <li key={item.href + item.label}>
                    {/* chantier 142 (C2-03): the drawer keeps the desktop
                        mega-menu's context layer — each row carries its note,
                        so the mobile menu informs, not just lists */}
                    <Link href={item.href} className="block text-[1.0625rem] text-ink-2 py-2.5">
                      {item.label}
                      {item.note && (
                        <span className="block mt-0.5 font-mono text-[0.6875rem] text-ink-3 leading-snug">
                          {item.note}
                        </span>
                      )}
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
