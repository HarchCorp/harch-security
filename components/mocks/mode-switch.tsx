"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";

/* ============================================================================
   ModeSwitch (chantier 190) — the /products/web-app-pentesting modes, made
   operable. The reference's grammar (their web-app page, y≈1192): the two
   modes are not two brochures side by side — they are one machine with a tab,
   and the tab swaps the command AND the window together. Our truth keeps the
   two modes as they are: black-box from a URL, deeper with the repo.

   The choreography, from the score (not improvised):
     — the ink underline slides to the active tab: 0.24s --ease-harch,
       measured left/width from the DOM (the nav hairline's own pattern);
     — the panes crossfade: the outgoing one leaves at --ease-exit (out faster
       than in), the incoming one rises 8px in 0.24s --ease-harch;
     — the command line retypes itself per tab (useTypewriter, IO-gated so it
       only runs while on stage);
     — reduced motion: instant swap, no underline travel, first line static.
   Illustrative — Meridian is a fictional target; commands show the interface
   as designed.
   ========================================================================== */

import { useTypewriter, useMotionOK } from "@/components/fx/typewriter";

type ModeKey = "blackbox" | "repo";

const MODES: {
  key: ModeKey;
  tab: string;
  n: string;
  title: string;
  text: string;
  cmd: string;
  window: { title: string; rows: { k: string; v: string; tone?: "ok" | "err" | "dim" }[] };
  cta: string;
  href: string;
}[] = [
  {
    key: "blackbox",
    tab: "Black-box",
    n: "MODE 01 · BLACK-BOX",
    title: "From a URL",
    text: "Point it at your live app. The agent registers, signs in, resets passwords and walks checkout like a real user — then past the user. Nothing needed but the URL and your written authorization.",
    cmd: "harch target add https://checkout.meridian.shop",
    window: {
      title: "harch run 041 — outside view",
      rows: [
        { k: "surface", v: "shop.meridian.example — 214 endpoints walked" },
        { k: "session", v: "mallory@… signed up, verified, in the cart" },
        { k: "candidate", v: "GET /api/v1/orders/1043 → 200 · not the owner", tone: "err" },
        { k: "replay", v: "fresh session → reproduces, twice", tone: "ok" },
        { k: "filed", v: "F-001 · IDOR · high · proof attached", tone: "ok" },
      ],
    },
    cta: "The black-box pentest",
    href: "/products/black-box-pentest",
  },
  {
    key: "repo",
    tab: "With the repo",
    n: "MODE 02 · WITH THE REPO",
    title: "Deeper with the code",
    text: "Connect the repository and the same attack reads the code it is probing — candidates traced from route to line, replayed against the live app, fixed at the source where the flaw was written.",
    cmd: "harch repo connect meridian/payments-api",
    window: {
      title: "harch trace — route to line",
      rows: [
        { k: "route", v: "GET /api/v1/orders/:id" },
        { k: "origin", v: "src/api/orders.ts:41 — owner never checked", tone: "err" },
        { k: "trace", v: "route → middleware → query → line 41" },
        { k: "replay", v: "against the live app → reproduces", tone: "ok" },
        { k: "fix", v: "scoped diff drafted at the origin line", tone: "ok" },
      ],
    },
    cta: "The white-box analysis",
    href: "/products/white-box-pentest",
  },
];

export function ModeSwitch() {
  const [mode, setMode] = useState<ModeKey>("blackbox");
  const barRef = useRef<HTMLDivElement>(null);
  const stageRef = useRef<HTMLDivElement>(null);
  const inkRef = useRef<HTMLSpanElement>(null);
  const [live, setLive] = useState(false);
  const motionOK = useMotionOK();

  const active = MODES.find((m) => m.key === mode) ?? MODES[0];

  /* the ink underline follows the active tab — measured, never guessed */
  useEffect(() => {
    const bar = barRef.current;
    const ink = inkRef.current;
    if (!bar || !ink) return;
    const btn = bar.querySelector<HTMLButtonElement>(`[data-tab="${mode}"]`);
    if (!btn) return;
    const move = () => {
      const bb = bar.getBoundingClientRect();
      const tb = btn.getBoundingClientRect();
      ink.style.width = `${tb.width}px`;
      ink.style.transform = `translateX(${tb.left - bb.left}px)`;
    };
    move();
    const ro = new ResizeObserver(move);
    ro.observe(bar);
    return () => ro.disconnect();
  }, [mode]);

  /* the retyping command runs only while the switch is on stage */
  useEffect(() => {
    const el = stageRef.current;
    if (!el || typeof IntersectionObserver === "undefined") return;
    const io = new IntersectionObserver(
      (entries) => entries.forEach((e) => setLive(e.isIntersecting)),
      { threshold: 0.2 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);

  /* one stable line per mode — the hook re-keys on it, never on identity */
  const lines = useMemo(() => [active.cmd], [active.cmd]);
  const typed = useTypewriter(lines, live && motionOK, { speed: 26, hold: 4000 });

  return (
    <div ref={stageRef}>
      <style>{`
        .ms-ink { transition: transform .24s var(--ease-harch), width .24s var(--ease-harch); }
        .ms-in { animation: ms-rise .24s var(--ease-harch) both; }
        @keyframes ms-rise { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
        .ms-caret { animation: ms-blink 1.1s step-end infinite; }
        @keyframes ms-blink { 50% { opacity: 0; } }
        @media (prefers-reduced-motion: reduce) {
          .ms-ink { transition: none; }
          .ms-in { animation: none; }
          .ms-caret { animation: none; opacity: 0; }
        }
      `}</style>

      {/* the tab bar — one machine, two modes; the ink under the owner */}
      <div
        ref={barRef}
        role="group"
        aria-label="Attack mode"
        className="relative flex gap-1 border-b border-hairline max-w-full overflow-x-auto"
      >
        {MODES.map((m) => {
          const on = mode === m.key;
          return (
            <button
              key={m.key}
              type="button"
              data-tab={m.key}
              aria-pressed={on}
              onClick={() => setMode(m.key)}
              className={`relative whitespace-nowrap px-4 py-2.5 font-mono text-[0.75rem] tracking-[0.1em] uppercase transition-colors duration-150 ${
                on ? "text-ink" : "text-ink-3 hover:text-ink-2"
              }`}
            >
              {m.tab}
              <span className="ml-2 opacity-50" aria-hidden="true">
                {m.key === "blackbox" ? "01" : "02"}
              </span>
            </button>
          );
        })}
        <span
          ref={inkRef}
          aria-hidden="true"
          className="ms-ink absolute bottom-[-1px] left-0 h-[1.5px] bg-ink"
          style={{ width: 0 }}
        />
      </div>

      {/* the pane — command and window swap together */}
      <div key={mode} className="ms-in grid md:grid-cols-2 gap-8 lg:gap-10 items-start mt-8">
        <div className="min-w-0">
          <p className="font-mono text-[0.6875rem] tracking-[0.1em] uppercase text-ink-3">{active.n}</p>
          <p className="mt-2 font-display text-[1.375rem] text-ink">{active.title}</p>
          <p className="mt-2.5 text-small muted-2 leading-relaxed">{active.text}</p>
          <p className="mt-4 font-mono text-[0.6875rem] text-ink-2 border border-hairline rounded-[3px] bg-paper px-3 py-2 truncate">
            <span className="text-ink-3" aria-hidden="true">▸ </span>
            {typed || active.cmd}
            <span className="ms-caret" aria-hidden="true">▍</span>
          </p>
          <Link
            href={active.href}
            className="group mt-5 inline-flex items-center gap-2 kicker kicker-acid"
          >
            {active.cta}
            <span className="transition-transform group-hover:translate-x-1 inline-block">→</span>
          </Link>
        </div>

        <div className="night relative min-w-0" aria-hidden="true">
          <div className="border border-nline bg-night rounded-[3px] overflow-hidden font-mono">
            <div className="flex items-center gap-1.5 px-3 py-2 border-b border-nline">
              <i className="w-2 h-2 rounded-full bg-nline-2" />
              <i className="w-2 h-2 rounded-full bg-nline-2" />
              <i className="w-2 h-2 rounded-full bg-nline-2" />
              <span className="ml-2 text-[0.625rem] text-cream-3">{active.window.title}</span>
              <span className="ml-auto text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">run 041</span>
            </div>
            <div className="px-4 py-4 text-[0.6875rem] sm:text-[0.75rem] leading-[2]">
              {active.window.rows.map((r) => (
                <p key={r.k} className="flex flex-wrap items-baseline gap-x-3 gap-y-0.5">
                  <span className="text-cream-3 w-[5.5rem] shrink-0">{r.k}</span>
                  <span
                    className={
                      r.tone === "ok" ? "text-ok-n" : r.tone === "err" ? "text-err-n" : "text-cream"
                    }
                  >
                    {r.v}
                  </span>
                </p>
              ))}
            </div>
          </div>
          <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
            Illustrative — Meridian is a fictional target · one queue, one standard of proof
          </p>
        </div>
      </div>

    </div>
  );
}
