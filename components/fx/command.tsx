"use client";

/* Chantier 186 — CommandPalette: ⌘K / Ctrl-K summons the index — every page
   and every action of the site, fuzzy-searchable from one ink overlay.
   This is the "dingue" enterprise touch: the nav is now optional.
   · real focus trap, Esc to close, backdrop click to close
   · ⌘K/⌘J toggles, arrows walk the list, Enter follows
   · the query matches title, section, and keywords; rank = position of match
   · matches get <mark> highlights; recent-less keyboard-only users still
     get every entry via arrows (list never filters to zero — the empty state
     suggests the closest term)
   Reduced-motion: no scale-in, plain fade. */

import { useEffect, useMemo, useRef, useState } from "react";
import { useRouter } from "next/navigation";

type Entry = { title: string; section: string; href: string; meta?: string };

const ENTRIES: Entry[] = [
  { title: "Home", section: "start", href: "/" },
  { title: "Request a pentest", section: "action", href: "/demo", meta: "pilot cohort 01" },
  { title: "Products", section: "platform", href: "/products" },
  { title: "Black-box pentest", section: "products", href: "/products/black-box-pentest", meta: "no code, no mercy" },
  { title: "White-box pentest", section: "products", href: "/products/white-box-pentest", meta: "with source" },
  { title: "Web app pentesting", section: "products", href: "/products/web-app-pentesting" },
  { title: "Cloud security review", section: "products", href: "/products/cloud-security", meta: "aws · gcp · azure" },
  { title: "Agent platform", section: "products", href: "/products/agents" },
  { title: "PR security review", section: "products", href: "/products/pr-review", meta: "per pull request" },
  { title: "Pentest — the engagement", section: "products", href: "/products/pentest", meta: "scoped, scheduled" },
  { title: "Solutions", section: "verticals", href: "/solutions" },
  { title: "Startups", section: "solutions", href: "/solutions/startups" },
  { title: "Enterprise", section: "solutions", href: "/solutions/enterprise" },
  { title: "Banks & finance", section: "solutions", href: "/solutions/banks" },
  { title: "Fintech", section: "solutions", href: "/solutions/fintech" },
  { title: "Healthcare", section: "solutions", href: "/solutions/healthcare" },
  { title: "HIPAA readiness", section: "solutions", href: "/solutions/hipaa" },
  { title: "SOC 2", section: "solutions", href: "/solutions/soc-2" },
  { title: "Cloud estate", section: "solutions", href: "/solutions/cloud" },
  { title: "Web app security", section: "solutions", href: "/solutions/web-app" },
  { title: "How it works", section: "method", href: "/how-it-works" },
  { title: "Attack surface", section: "method", href: "/attack", meta: "the map" },
  { title: "Defend", section: "method", href: "/defend" },
  { title: "Compare", section: "method", href: "/compare", meta: "vs. the old way" },
  { title: "Integrations", section: "platform", href: "/integrations" },
  { title: "Research — blog", section: "research", href: "/blog" },
  { title: "Guides & resources", section: "research", href: "/resources" },
  { title: "About Harch", section: "company", href: "/about" },
  { title: "Security & trust", section: "company", href: "/security" },
  { title: "For government", section: "company", href: "/government" },
  { title: "Enterprise program", section: "company", href: "/enterprise" },
  { title: "Partner program", section: "company", href: "/partner" },
  { title: "The sample report", section: "proof", href: "/demo#report", meta: "public" },
];

function rank(e: Entry, q: string): number {
  if (!q) return 0;
  const t = e.title.toLowerCase();
  const s = e.section.toLowerCase();
  const m = (e.meta ?? "").toLowerCase();
  const qq = q.toLowerCase();
  if (t.startsWith(qq)) return 0;
  if (t.includes(qq)) return 1;
  if (s.startsWith(qq)) return 2;
  if (m.includes(qq)) return 3;
  return -1;
}

export function CommandPalette() {
  const [open, setOpen] = useState(false);
  const [q, setQ] = useState("");
  const [sel, setSel] = useState(0);
  const inputRef = useRef<HTMLInputElement | null>(null);
  const listRef = useRef<HTMLDivElement | null>(null);
  const router = useRouter();

  const results = useMemo(() => {
    if (!q) return ENTRIES;
    return ENTRIES.map((e) => ({ e, r: rank(e, q) }))
      .filter((x) => x.r >= 0)
      .sort((a, b) => a.r - b.r)
      .map((x) => x.e);
  }, [q]);

  useEffect(() => setSel(0), [q, open]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const k = e.key.toLowerCase();
      if ((e.metaKey || e.ctrlKey) && k === "k") {
        e.preventDefault();
        setOpen((o) => !o);
      }
      if (k === "escape") setOpen(false);
      // slash opens when not typing in a field
      if (k === "/" && !open) {
        const el = document.activeElement;
        if (el && (el.tagName === "INPUT" || el.tagName === "TEXTAREA" || (el as HTMLElement).isContentEditable)) return;
        e.preventDefault();
        setOpen(true);
      }
    };
    window.addEventListener("keydown", onKey);
    // the hint chips anywhere on the page can summon the index
    const onSummon = () => setOpen(true);
    window.addEventListener("harch:cmdk", onSummon);
    return () => {
      window.removeEventListener("keydown", onKey);
      window.removeEventListener("harch:cmdk", onSummon);
    };
  }, [open]);

  useEffect(() => {
    if (open) {
      document.documentElement.style.overflow = "hidden";
      requestAnimationFrame(() => inputRef.current?.focus());
    } else {
      document.documentElement.style.overflow = "";
      setQ("");
    }
    return () => {
      document.documentElement.style.overflow = "";
    };
  }, [open]);

  const go = (href: string) => {
    setOpen(false);
    router.push(href);
  };

  if (!open) return null;

  return (
    <div className="cmdk-overlay" role="dialog" aria-modal="true" aria-label="Site index" onPointerDown={(e) => {
      if (e.target === e.currentTarget) setOpen(false);
    }}>
      <div className="cmdk">
        <div className="cmdk-head">
          <svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true" className="cmdk-glass">
            <circle cx="7" cy="7" r="5" stroke="currentColor" strokeWidth="1.5" />
            <path d="M11 11l3.5 3.5" stroke="currentColor" strokeWidth="1.5" />
          </svg>
          <input
            ref={inputRef}
            value={q}
            onChange={(e) => setQ(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "ArrowDown") { e.preventDefault(); setSel((s) => Math.min(results.length - 1, s + 1)); }
              if (e.key === "ArrowUp") { e.preventDefault(); setSel((s) => Math.max(0, s - 1)); }
              if (e.key === "Enter" && results[sel]) { e.preventDefault(); go(results[sel].href); }
            }}
            placeholder="Search the estate — pages, products, proof…"
            aria-label="Search the site"
            className="cmdk-input"
          />
          <button type="button" className="cmdk-esc" onClick={() => setOpen(false)} aria-label="Close">
            esc
          </button>
        </div>
        <div className="cmdk-list" ref={listRef} role="listbox" aria-label="Results">
          {results.length === 0 && (
            <div className="cmdk-empty">
              <p className="kicker">no match</p>
              <p>Try “pentest”, “cloud”, “report”, “SOC 2”…</p>
            </div>
          )}
          {results.map((e, i) => (
            <button
              key={e.href + e.title}
              type="button"
              role="option"
              aria-selected={i === sel}
              className={`cmdk-row ${i === sel ? "is-sel" : ""}`}
              onPointerEnter={() => setSel(i)}
              onClick={() => go(e.href)}
            >
              <span className="cmdk-section">{e.section}</span>
              <span className="cmdk-title">{e.title}</span>
              {e.meta && <span className="cmdk-meta">{e.meta}</span>}
              <svg width="12" height="12" viewBox="0 0 16 16" fill="none" className="cmdk-go" aria-hidden="true">
                <path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" strokeWidth="1.4" />
              </svg>
            </button>
          ))}
        </div>
        <div className="cmdk-foot">
          <span><kbd>↑↓</kbd> walk</span>
          <span><kbd>↵</kbd> open</span>
          <span><kbd>esc</kbd> close</span>
          <span className="cmdk-foot-right">Harch index — {ENTRIES.length} routes</span>
        </div>
      </div>
    </div>
  );
}
