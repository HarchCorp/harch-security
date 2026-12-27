"use client";

/* ============================================================================
   shell.tsx (chantier 149) — the console's application frame.

   A night workspace: brand strip · engagement header · module rail · live
   status bar · the command palette (⌘K). The frame is the product's chrome;
   the modules mount inside it. The honesty chip sits IN the chrome — the
   reference-implementation label travels with the workspace, one click from
   every screen.
   ========================================================================== */

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Signal } from "@/components/ui";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";
import { useMotionOK } from "@/components/fx/typewriter";
import { CONSOLE, MODULES, TICKER_LINES, FINDINGS_SUMMARY, RUN_INDEX, EVIDENCE_INDEX, AGENTS } from "@/components/canon-console";
import { Palette } from "@/components/console/palette";

/* ---------------------------------------------------------------- the clock --
   the run clock's little brother: the wall clock of the operating night,
   ticking only after mount (SSR renders the quiet base). */

function Clock() {
  const [t, setT] = useState<string | null>(null);
  useEffect(() => {
    const tick = () => setT(new Date().toLocaleTimeString("en-GB", { hour: "2-digit", minute: "2-digit", second: "2-digit" }));
    tick();
    const id = window.setInterval(tick, 1000);
    return () => window.clearInterval(id);
  }, []);
  return (
    <span className="font-mono text-[0.5625rem] tracking-[0.14em] text-cream-3 tabular-nums" suppressHydrationWarning>
      {t ?? "--:--:--"}
    </span>
  );
}

/* ------------------------------------------------------------ the ticker ---- */

function Ticker() {
  const ok = useMotionOK();
  const [i, setI] = useState(0);
  useEffect(() => {
    if (!ok) return;
    const id = window.setInterval(() => setI((s) => (s + 1) % TICKER_LINES.length), 7000);
    return () => window.clearInterval(id);
  }, [ok]);
  return (
    <span className="min-w-0 truncate inline" aria-live="off">
      <span key={ok ? i : 0} className={ok ? "cs-tick-line inline-flex items-center gap-2" : "inline-flex items-center gap-2"}>
        <i className="w-1 h-1 rounded-full bg-ok-n h-blink flex-none" aria-hidden="true" />
        <span className="truncate">{TICKER_LINES[i]}</span>
      </span>
    </span>
  );
}

/* -------------------------------------------------------- the honesty pane -- */

function HonestyPane({ open, onClose }: { open: boolean; onClose: () => void }) {
  if (!open) return null;
  return (
    <div className="fixed inset-0 z-[95] grid place-items-start pt-[12vh] px-4" role="dialog" aria-modal="true" aria-label="What this console is">
      <button type="button" aria-label="Close" onClick={onClose} className="absolute inset-0 bg-night/80 backdrop-blur-[2px] cursor-default" />
      <div className="relative w-full max-w-xl night bg-night-2 border border-nline rounded-[5px] shadow-window overflow-hidden" style={{ animation: "h-palette .2s var(--ease-harch) both" }}>
        <div className="flex items-center justify-between px-5 py-3 border-b border-nline">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-warn-n">what this console is</p>
          <button type="button" onClick={onClose} className="font-mono text-[0.625rem] text-cream-3 hover:text-cream">esc ✕</button>
        </div>
        <div className="px-5 py-4 space-y-3 text-[0.875rem] leading-relaxed text-cream-2">
          <p>{CONSOLE.honesty}</p>
          <div className="grid sm:grid-cols-2 gap-3 pt-1">
            <div className="border border-nline rounded-[3px] p-3">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ok-n mb-1.5">demonstrated now</p>
              <p className="text-[0.8125rem] text-cream-3">the working interfaces — filters, the journal player, the palette, the real generators — every number traceable to the public corpus.</p>
            </div>
            <div className="border border-nline rounded-[3px] p-3">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-warn-n mb-1.5">being built — cohort 01</p>
              <p className="text-[0.8125rem] text-cream-3">the engine exists and is tested in the open-source core — wiring it to a customer&apos;s store is the pilot&apos;s work. no customer has used this console.</p>
            </div>
          </div>
          <p className="text-[0.8125rem] text-cream-3">Meridian is a fictional target. Nothing here is a measured result or an operational guarantee.</p>
        </div>
      </div>
    </div>
  );
}

/* ------------------------------------------------------------ the rail ------- */

const RAIL: { id: string; label: string; href: string; glyph: GlyphName; count?: string; note: string }[] = MODULES.map((m) => ({
  id: m.id,
  label: m.label,
  href: m.href,
  glyph: m.glyph as GlyphName,
  count: m.count ?? undefined,
  note: m.note,
}));

function Rail() {
  const pathname = usePathname();
  return (
    <nav aria-label="The console's modules" className="hidden lg:flex flex-col gap-0.5 w-[13.5rem] shrink-0 border-r border-nline bg-night sticky top-[6.75rem] self-start max-h-[calc(100dvh-6.75rem)] overflow-y-auto py-4">
      <p className="px-4 pb-2 font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the modules</p>
      {RAIL.map((m) => {
        const on = pathname === m.href || (m.href !== "/console" && pathname.startsWith(m.href));
        return (
          <Link key={m.id} href={m.href} aria-current={on ? "page" : undefined} className="cs-rail-btn">
            <Glyph name={m.glyph} size={15} />
            <span className="font-mono text-[0.75rem] tracking-[0.06em] flex-1 min-w-0 truncate">{m.label}</span>
            {m.count ? (
              <span className={`font-mono text-[0.5625rem] tabular-nums ${on ? "text-cream" : "text-cream-3"}`}>{m.count}</span>
            ) : null}
          </Link>
        );
      })}
      <div className="mt-5 pt-4 border-t border-nline px-4 space-y-3">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the other side</p>
        <Link href="/desk" className="group flex items-center gap-2.5 text-cream-3 hover:text-cream transition-colors">
          <Glyph name="lock" size={14} />
          <span className="font-mono text-[0.6875rem] tracking-[0.05em]">the engagement desk</span>
        </Link>
        <Link href="/" className="group flex items-center gap-2.5 text-cream-3 hover:text-cream transition-colors">
          <Glyph name="globe" size={14} />
          <span className="font-mono text-[0.6875rem] tracking-[0.05em]">the site</span>
        </Link>
        <Link href="/status" className="group flex items-center gap-2.5 text-cream-3 hover:text-cream transition-colors">
          <Glyph name="endpoint" size={14} />
          <span className="font-mono text-[0.6875rem] tracking-[0.05em]">platform status</span>
        </Link>
      </div>
    </nav>
  );
}

/* ------------------------------------------------------- mobile tab bar ------ */

function MobileTabs() {
  const pathname = usePathname();
  return (
    <nav aria-label="The console's modules" className="lg:hidden fixed bottom-0 inset-x-0 z-40 bg-night border-t border-nline">
      {/* chantier 150 — the module rail scrolls on small screens (six
          modules never fit 390px), snaps per module, and keeps the bar
          symmetric with edge fades */}
      <div
        className="cs-mtabs px-3 py-2 overflow-x-auto"
        style={{ scrollbarWidth: "none", WebkitOverflowScrolling: "touch" }}
      >
        {RAIL.map((m) => {
          const on = pathname === m.href || (m.href !== "/console" && pathname.startsWith(m.href));
          return (
            <Link
              key={m.id}
              href={m.href}
              aria-current={on ? "page" : undefined}
              className={`flex flex-col items-center gap-1 px-3 py-1 rounded-[3px] shrink-0 snap-start transition-colors ${on ? "text-cream bg-white/[0.06]" : "text-cream-3"}`}
            >
              <Glyph name={m.glyph} size={16} />
              <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase">{m.label}</span>
            </Link>
          );
        })}
      </div>
    </nav>
  );
}

/* ============================================================ the shell ===== */

export function ConsoleShell({ children }: { children: React.ReactNode }) {
  const [honesty, setHonesty] = useState(false);
  const [palette, setPalette] = useState(false);
  const ref = useRef<HTMLDivElement | null>(null);

  /* ⌘K / Ctrl+K — and `/` when not in a field. Esc closes whatever is open. */
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const inField = (e.target as HTMLElement | null)?.closest?.("input,textarea,select,[contenteditable]");
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        setPalette((p) => !p);
      } else if (e.key === "/" && !inField && !palette) {
        e.preventDefault();
        setPalette(true);
      } else if (e.key === "Escape") {
        setPalette(false);
        setHonesty(false);
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [palette]);

  const openPalette = useCallback(() => setPalette(true), []);

  return (
    <div className="console night" ref={ref}>
      {/* ---------------------------------------------------- the brand strip -- */}
      <header className="border-b border-nline bg-night">
        <div className="flex items-center justify-between gap-4 px-4 sm:px-5 h-[3.25rem]">
          <div className="flex items-center gap-3 min-w-0">
            <Signal size={18} tone="cream" />
            <p className="font-mono text-[0.75rem] tracking-[0.12em] text-cream truncate">
              harch <span className="text-cream-3">/</span> <span className="text-cream">the console</span>
            </p>
            <button type="button" className="cs-demo-chip" onClick={() => setHonesty(true)} aria-haspopup="dialog">
              <i className="w-1 h-1 rounded-full bg-warn-n" aria-hidden="true" />
              demo — what this is
            </button>
          </div>
          <div className="flex items-center gap-4">
            <Clock />
            <button type="button" onClick={openPalette} className="hidden sm:flex items-center gap-2 border border-nline-2 rounded-[3px] px-2.5 py-1.5 text-cream-3 hover:text-cream hover:border-cream-3 transition-colors">
              <Glyph name="key" size={12} />
              <span className="font-mono text-[0.625rem] tracking-[0.08em]">search</span>
              <span className="cs-kbd">⌘K</span>
            </button>
          </div>
        </div>
        {/* ------------------------------------------- the engagement strip -- */}
        <div className="flex items-center justify-between gap-x-6 gap-y-1.5 flex-wrap px-4 sm:px-5 py-2 border-t border-nline bg-night-2/60">
          <p className="flex items-center gap-2.5 font-mono text-[0.6875rem] tracking-[0.08em] text-cream-2 min-w-0" title={`${CONSOLE.engagement} · ${CONSOLE.target} · ${CONSOLE.state}`}>
            <i className="w-1.5 h-1.5 rounded-full bg-ok-n h-blink flex-none" aria-hidden="true" />
            <span className="truncate">
              {CONSOLE.engagement} <span className="text-cream-3">·</span> {CONSOLE.target} <span className="text-cream-3">·</span> {CONSOLE.state}
            </span>
          </p>
          <div className="flex items-center gap-3.5 font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">
            <span className="hidden md:inline">day 68</span>
            <span className="text-err-n">02 open</span>
            <span className="text-ok-n">03 closed</span>
            <button type="button" onClick={openPalette} className="sm:hidden flex items-center gap-1" aria-label="Open the command palette">
              <Glyph name="key" size={12} />
              <span>⌘K</span>
            </button>
          </div>
        </div>
      </header>

      {/* -------------------------------------------- the rail + the view -- */}
      <div className="flex flex-1 min-h-0">
        <Rail />
        <div className="flex-1 min-w-0">
          <div key="view" className="cs-view pb-24 lg:pb-10">{children}</div>
        </div>
      </div>

      {/* --------------------------------------------- the status bar -- */}
      <footer className="border-t border-nline bg-night px-4 sm:px-5 py-2 hidden lg:block">
        <div className="flex items-center justify-between gap-6">
          <p className="cs-tick min-w-0 max-w-[60%]">
            <Ticker />
          </p>
          <div className="flex items-center gap-4 font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3 shrink-0">
            <span className="flex items-center gap-1.5"><i className="w-1 h-1 rounded-full bg-cream-3 h-blink" aria-hidden="true" />agents 06 · alive</span>
            <span>ceiling 60/min · held</span>
            <span>0 scope drift</span>
          </div>
        </div>
      </footer>

      <MobileTabs />
      <Palette open={palette} onClose={() => setPalette(false)} />
      <HonestyPane open={honesty} onClose={() => setHonesty(false)} />
    </div>
  );
}

/* --------------------------------------------- the toast host + helper ------- */

export function toast(text: string, tone: "ok" | "err" | "warn" = "ok") {
  if (typeof window === "undefined") return;
  window.dispatchEvent(new CustomEvent("harch-toast", { detail: { text, tone } }));
}

export function ToastHost() {
  const [msgs, setMsgs] = useState<{ id: number; text: string; tone: string }[]>([]);
  useEffect(() => {
    const on = (e: Event) => {
      const d = (e as CustomEvent).detail;
      const id = Date.now() + Math.random();
      setMsgs((m) => [...m, { id, text: d.text, tone: d.tone }]);
      window.setTimeout(() => setMsgs((m) => m.filter((x) => x.id !== id)), 3400);
    };
    window.addEventListener("harch-toast", on);
    return () => window.removeEventListener("harch-toast", on);
  }, []);
  if (!msgs.length) return null;
  return (
    <div aria-live="polite" className="pointer-events-none">
      {msgs.map((m) => (
        <p key={m.id} className="cs-toast">
          <i
            className={`w-1.5 h-1.5 rounded-full flex-none ${m.tone === "err" ? "bg-err-n" : m.tone === "warn" ? "bg-warn-n" : "bg-ok-n"}`}
            aria-hidden="true"
          />
          {m.text}
        </p>
      ))}
    </div>
  );
}
