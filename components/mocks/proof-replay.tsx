"use client";

/* ProofReplay (chantier 144) — the operator's instrument: finding F-001's
   three recorded evidence pairs, replayed one press at a time. The request
   types out, the response lands, the note reads — the same "evidence you
   can replay" promise the whole site carries, made operable.

   The grammar follows the report reader's EvidencePairRow (control/proof
   chips, request|response split, the note under) so the two surfaces read
   as one product. Replay / step buttons are real buttons; the arrows and R
   work when the instrument holds focus. Reduced motion: the request shows
   statically. Illustrative; Meridian is a fictional target. */

import { useEffect, useRef, useState } from "react";
import { findingById } from "@/components/canon";
import { useMotionOK } from "@/components/fx/typewriter";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";
import { Corners } from "@/components/fx/corners";

const F = findingById("F-001");

/* the three beats of one finding's life — control, proof, close */
const STEPS: {
  glyph: GlyphName;
  mark: string;
  title: string;
  tone: "ok" | "err";
}[] = [
  { glyph: "probe", mark: "control", title: "The owner reads their own order — expected.", tone: "ok" },
  { glyph: "vault", mark: "proof", title: "Another tenant reads the same order — the 200 is the finding.", tone: "err" },
  { glyph: "retest", mark: "close", title: "The same call after the fix — the replay fails, the finding closes.", tone: "ok" },
];

export function ProofReplay({ className = "" }: { className?: string }) {
  const motionOK = useMotionOK();
  const [step, setStep] = useState(0);
  const [typed, setTyped] = useState("");
  const [landed, setLanded] = useState(false);
  const [replayKey, setReplayKey] = useState(0);
  const frameRef = useRef<HTMLDivElement | null>(null);

  const ev = F!.evidence[step];
  const request = ev.request.join("\n");
  const response = ev.response.join("\n");

  /* type the request, then let the response land */
  useEffect(() => {
    if (!motionOK) {
      setTyped(request);
      setLanded(true);
      return;
    }
    setTyped("");
    setLanded(false);
    let i = 0;
    const id = window.setInterval(() => {
      i += 2;
      setTyped(request.slice(0, i));
      if (i >= request.length) {
        window.clearInterval(id);
        setLanded(true);
      }
    }, 13);
    return () => window.clearInterval(id);
  }, [step, replayKey, request, motionOK]);

  const go = (dir: 1 | -1) => {
    setStep((s) => Math.min(STEPS.length - 1, Math.max(0, s + dir)));
    /* keep focus inside the instrument when stepping by key */
    frameRef.current?.focus({ preventScroll: true });
  };

  return (
    <div className={`night relative rounded-[5px] border border-white/10 bg-night-2 overflow-hidden shadow-[0_40px_80px_-32px_rgba(0,0,0,0.45)] ${className}`}>
      <Corners />

      {/* instrument head */}
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-white/10 bg-night px-4 py-3">
        <div className="flex min-w-0 items-center gap-3">
          <span className="font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-cream-2">
            Proof replay
          </span>
          <span className="chip chip-neutral !text-[0.5625rem] !py-0.5 !px-1.5">
            F-001 · high 8.2
          </span>
        </div>
        <span className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
          step {String(step + 1).padStart(2, "0")} / 0{STEPS.length}
        </span>
      </div>

      {/* the step rail — the finding's three beats */}
      <ol className="grid grid-cols-3 border-b border-white/10">
        {STEPS.map((s, i) => {
          const active = i === step;
          const done = i < step;
          return (
            <li
              key={s.mark}
              className={`relative flex items-start gap-2.5 px-3.5 py-3 sm:px-4 ${
                i < STEPS.length - 1 ? "border-r border-white/10" : ""
              } ${active ? "bg-night-3" : ""}`}
            >
              {active && (
                <span aria-hidden="true" className="absolute inset-x-0 top-0 h-px bg-acid-night/70" />
              )}
              <Glyph name={s.glyph} size={15} className={`shrink-0 mt-px ${active ? "text-cream" : "text-cream-3"}`} />
              <span className="min-w-0">
                <span className={`block font-mono text-[0.5625rem] tracking-[0.14em] uppercase ${active ? "text-acid-night" : done ? "text-cream-2" : "text-cream-3"}`}>
                  {String(i + 1).padStart(2, "0")} · {s.mark}
                  {done ? " ✓" : ""}
                </span>
                <span className={`mt-1 hidden text-[0.6875rem] leading-snug sm:block ${active ? "text-cream" : "text-cream-3"}`}>
                  {s.title}
                </span>
                <span className={`mt-0.5 font-mono text-[0.5625rem] sm:hidden ${active ? "text-cream-2" : "text-cream-3"}`}>
                  {ev.label && i === step ? ev.label : s.mark}
                </span>
              </span>
            </li>
          );
        })}
      </ol>

      {/* the transcript — request types, response lands */}
      <div
        ref={frameRef}
        tabIndex={0}
        role="group"
        aria-label="Proof replay instrument — use the buttons, or the left and right arrow keys to step through the evidence"
        onKeyDown={(e) => {
          if (e.key === "ArrowRight") { e.preventDefault(); go(1); }
          if (e.key === "ArrowLeft") { e.preventDefault(); go(-1); }
          if (e.key.toLowerCase() === "r") { e.preventDefault(); setReplayKey((k) => k + 1); }
        }}
        className="focus:outline-none focus-visible:outline-2 focus-visible:outline-offset-[-6px]"
        style={{ outlineColor: "var(--color-acid-night)" }}
      >
        <div className="grid md:grid-cols-2 md:divide-x md:divide-white/10">
          {/* request */}
          <div className="bg-night px-4 py-4">
            <p className="mb-2.5 flex items-center gap-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
              <span className={`h-1.5 w-1.5 rounded-full ${landed ? "bg-ok-n" : "bg-acid-night h-blink"}`} aria-hidden="true" />
              the request {landed ? "· sent" : "· sending"}
            </p>
            <pre className="code-block !m-0 !border-0 !bg-transparent !p-0 !text-[0.6875rem] !whitespace-pre-wrap !break-all text-cream-2">
              {typed}
              {!landed && <span className="caret" aria-hidden="true" />}
            </pre>
            <p className="mt-3 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">
              {ev.label}
            </p>
          </div>

          {/* response */}
          <div className="bg-night-2 px-4 py-4 md:min-h-[176px]" aria-live="polite">
            <p className="mb-2.5 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
              the response
            </p>
            {landed ? (
              <pre
                key={`${step}-${replayKey}`}
                className="code-block h-pop !m-0 !border-0 !bg-transparent !p-0 !text-[0.6875rem] !whitespace-pre-wrap !break-all text-cream"
                style={{ "--d": "0ms" } as React.CSSProperties}
              >
                {response}
              </pre>
            ) : (
              <p className="font-mono text-[0.6875rem] text-cream-3/60" aria-hidden="true">
                awaiting…
              </p>
            )}
            {landed && (
              <p
                key={`note-${step}-${replayKey}`}
                className={`mt-3 font-mono text-[0.625rem] leading-relaxed h-pop ${ev.tone === "err" ? "text-err-n" : "text-ok-n"}`}
                style={{ "--d": "160ms" } as React.CSSProperties}
              >
                {ev.note}
              </p>
            )}
          </div>
        </div>

        {/* the close strip — only after the last beat lands */}
        {step === STEPS.length - 1 && landed && (
          <div
            key={`close-${replayKey}`}
            className="h-pop border-t border-white/10 bg-night-3/60 px-4 py-3"
            style={{ "--d": "240ms" } as React.CSSProperties}
          >
            <p className="font-mono text-[0.625rem] leading-relaxed text-cream-2">
              <span className="text-acid-night">closure rule — </span>
              the finding closed only when this replay failed. Then a refactor reverted the
              orgId check: the next run caught it, reopened the finding, cited the commit.
              <span className="text-cream-3"> Nothing closes on a human&apos;s word.</span>
            </p>
          </div>
        )}
      </div>

      {/* controls */}
      <div className="flex flex-wrap items-center gap-2 border-t border-white/10 bg-night px-4 py-3">
        <button
          type="button"
          onClick={() => setReplayKey((k) => k + 1)}
          className="font-mono text-[0.6875rem] tracking-[0.06em] uppercase text-cream-2 border border-nline-2 rounded-[3px] px-3 py-1.5 transition-colors hover:border-cream-3 hover:text-cream"
        >
          ↺ replay step
        </button>
        <div className="ml-auto flex items-center gap-1.5">
          <button
            type="button"
            onClick={() => go(-1)}
            disabled={step === 0}
            className="font-mono text-[0.6875rem] text-cream-2 border border-nline-2 rounded-[3px] px-3 py-1.5 transition-colors enabled:hover:border-cream-3 enabled:hover:text-cream disabled:opacity-40"
            aria-label="Previous step"
          >
            ← prev
          </button>
          <button
            type="button"
            onClick={() => go(1)}
            disabled={step === STEPS.length - 1}
            className="font-mono text-[0.6875rem] uppercase text-night bg-acid-night rounded-[3px] px-3 py-1.5 transition-opacity enabled:hover:opacity-85 disabled:opacity-40"
            aria-label="Next step"
          >
            next →
          </button>
        </div>
        <p className="w-full font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3/80">
          keyboard — ← → step · R replays the current beat
        </p>
      </div>

      {/* the honesty line */}
      <p className="border-t border-white/10 bg-night px-4 py-2.5 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3/70">
        Illustrative — Meridian is a fictional target · recorded evidence, replayed — not a live target
      </p>
    </div>
  );
}
