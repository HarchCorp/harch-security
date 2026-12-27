"use client";

/* Station 07 — the retest. The state machine, the demonstration retest you
   can run yourself (F-002, open, armed — the honest outcome: the object
   still serves 200, so nothing closes), and the regression ledger: F-001's
   full timeline — closed by the machine, reopened by reality. The one retest
   that failed is the one that caught the regression. */

import { useState } from "react";
import Link from "next/link";
import { RETEST_FLOW, RETEST_DEMO, REGRESSION_LEDGER, RETEST_COUNT } from "@/components/canon";
import { Pane, PaneHead, DeskNote } from "@/components/desk/blocks";

const TONE_TEXT: Record<string, string> = {
  new: "text-cream-2",
  ok: "text-ok-n",
  err: "text-err-n",
  warn: "text-warn-n",
};

export function RetestStation() {
  const [step, setStep] = useState(0); /* 0 = idle, 1..4 = the walkthrough */

  return (
    <div className="space-y-5">
      {/* the state machine */}
      <Pane head={<PaneHead>the retest state machine — standing, not requested</PaneHead>}>
        <div className="grid md:grid-cols-2 gap-px bg-white/[0.06]">
          {RETEST_FLOW.map((s, i) => (
            <div key={s.k} className="bg-night px-4 sm:px-5 py-4">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">
                {String(i + 1).padStart(2, "0")} · {s.k}
              </p>
              <p className="text-[0.875rem] text-cream leading-[1.4] mb-2">{s.title}</p>
              <p className="text-[0.8125rem] text-cream-2 leading-[1.65]">{s.body}</p>
            </div>
          ))}
        </div>
      </Pane>

      {/* the demonstration retest — run it yourself */}
      <Pane
        head={
          <div className="flex flex-wrap items-center justify-between gap-3">
            <PaneHead>the demonstration retest — {RETEST_DEMO.finding}, armed since day 33</PaneHead>
            <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">
              open · 34 days · fix awaited
            </span>
          </div>
        }
      >
        <div className="px-4 sm:px-5 py-4">
          <ol className="mb-4 space-y-2">
            {[
              `the replay is armed — the filed proof is the script: ${RETEST_DEMO.replay}`,
              "the trigger has not fired — the policy scoping is drafted, awaiting the change window",
              "run the replay anyway, as the nightly does every 06:00 —",
              RETEST_DEMO.verdict,
            ].map((l, i) => {
              const on = step > i;
              return (
                <li
                  key={i}
                  className={`flex gap-3.5 items-baseline font-mono text-[0.6875rem] leading-[1.6] transition-opacity duration-300 ${
                    on ? "opacity-100" : "opacity-40"
                  }`}
                >
                  <span className={`w-4 shrink-0 ${on ? "text-acid-night" : "text-cream-3"}`}>{on ? "✓" : "·"}</span>
                  <span className={i === 3 ? "text-err-n" : "text-cream-2"}>{l}</span>
                </li>
              );
            })}
          </ol>
          <div className="flex flex-wrap items-center gap-4">
            <button
              type="button"
              onClick={() => setStep((s) => (s >= 4 ? 0 : s + 1))}
              className="font-mono text-[0.625rem] tracking-[0.12em] uppercase border rounded-[2px] px-3 py-2 bg-acid-night text-night border-transparent font-medium hover:opacity-90 transition-opacity"
            >
              {step >= 4 ? "reset" : step === 0 ? "run the armed retest — the state today" : "advance"}
            </button>
            <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3" aria-live="polite">
              {step === 0
                ? "idle — the demonstration replays the machine's own process on request"
                : step >= 4
                  ? "the verdict is in — nothing closed"
                  : `step ${step} of 4 — the machine's own process, replayed`}
            </p>
          </div>
          {step >= 4 && (
            <div className="mt-4 border-l-2 border-acid-night pl-3.5">
              <p className="text-[0.8125rem] text-cream-2 leading-[1.65]">
                That is the honest outcome of most retests on open findings: the proof still works, so
                nothing closes. {RETEST_DEMO.close}. A retest that passes silently is the norm; the one
                that fails — loudly, cited to the commit — is the product.
              </p>
            </div>
          )}
        </div>
      </Pane>

      {/* the regression ledger — F-001 */}
      <Pane head={<PaneHead>the regression ledger — F-001, the whole life</PaneHead>}>
        <ol className="divide-y divide-white/[0.06]">
          {REGRESSION_LEDGER.map((r) => (
            <li key={r.stamp} className="flex gap-4 sm:gap-6 items-baseline px-4 sm:px-5 py-3.5">
              <span className="w-[4.6rem] sm:w-[5.6rem] shrink-0 font-mono text-[0.625rem] text-cream-3 tabular-nums">{r.stamp}</span>
              <span className={`min-w-0 text-[0.8125rem] leading-[1.6] ${TONE_TEXT[r.tone]}`}>{r.event}</span>
            </li>
          ))}
        </ol>
        <div className="px-4 sm:px-5 py-3.5 border-t border-white/10 bg-white/[0.02]">
          <p className="font-mono text-[0.6875rem] text-cream-2 leading-[1.65]">
            {RETEST_COUNT.run} retests run · {RETEST_COUNT.passed} passed —{" "}
            <span className="text-acid-night">{RETEST_COUNT.line}</span>. Closed by the machine, reopened
            by reality: a fix is only as good as its last replay.
          </p>
        </div>
      </Pane>

      <DeskNote>
        the watch that caught the regression is the same watch that follows the engagement —{" "}
        <Link href="/runs/run-041" className="text-cream-2 underline underline-offset-4 decoration-nline-2 hover:text-cream">
          the run record, station 07
        </Link>
        . demonstration — the stepper shows the machine&apos;s own process against the corpus&apos; current
        state; illustrative, Meridian is fictional.
      </DeskNote>
    </div>
  );
}
