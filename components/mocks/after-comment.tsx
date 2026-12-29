"use client";

import { useEffect, useRef, useState } from "react";

/* ============================================================================
   AfterComment (chantier 190) — /products/pr-review, the reference's
   "inside the product, after the comment" grammar. Their page walks the
   conversation that follows the bot's line comment; ours walks the same
   beats in the honest voice: the comment lands with the why, the engineer
   pushes the fix, the gate replays the finding against the staged build —
   and the merge opens on the 403, not on a click.

   The mechanics, from the score:
     — three tabs, one thread: switching crossfades the pane (0.24s
       --ease-harch, rise 8px — out faster than in at --ease-exit);
     — the active beat's message carries the inked left rail (2px, acid);
     — the 403 line in the recheck beat pulses once on entry (the proof
       point animating, 0.6s --ease-harch, IO-gated, once);
     — reduced motion: panes swap instantly, no pulse.
   Illustrative — the merge review is planned; Meridian is fictional.
   ========================================================================== */

type Beat = "comment" | "fix" | "recheck";

const BEATS: { key: Beat; tab: string }[] = [
  { key: "comment", tab: "The comment" },
  { key: "fix", tab: "The fix pushed" },
  { key: "recheck", tab: "The recheck" },
];

export function AfterComment() {
  const [beat, setBeat] = useState<Beat>("comment");
  const hostRef = useRef<HTMLDivElement>(null);
  const [seen, setSeen] = useState(false);

  useEffect(() => {
    const el = hostRef.current;
    if (!el || typeof IntersectionObserver === "undefined") return;
    const io = new IntersectionObserver(
      (entries) => entries.forEach((e) => e.isIntersecting && setSeen(true)),
      { threshold: 0.25 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);

  return (
    <div ref={hostRef}>
      <style>{`
        .ac-in { animation: ac-rise .24s var(--ease-harch) both; }
        @keyframes ac-rise { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
        .ac-pass { animation: ac-pass .6s var(--ease-harch) both; }
        @keyframes ac-pass { from { transform: translateX(-6px); opacity: .2; } to { transform: translateX(0); opacity: 1; } }
        @media (prefers-reduced-motion: reduce) { .ac-in, .ac-pass { animation: none; } }
      `}</style>

      <div className="night relative" aria-label="Illustrative — the review thread after the comment">
        {/* the beat bar — the reference's tab grammar, one thread three beats.
            bg-night: the white active tab must sit on the night surface, never
            on the light page behind it (the VLM round caught the miss). */}
        <div className="flex flex-wrap gap-1 border border-nline border-b-0 rounded-t-[3px] bg-night px-2" role="group" aria-label="The thread, beat by beat">
          {BEATS.map((b) => {
            const on = beat === b.key;
            return (
              <button
                key={b.key}
                type="button"
                aria-pressed={on}
                onClick={() => setBeat(b.key)}
                className={`px-3 py-2.5 font-mono text-[0.6875rem] tracking-[0.1em] uppercase transition-colors duration-150 border-b-2 -mb-px ${
                  on ? "text-acid-night border-acid-night" : "text-cream-3 border-transparent hover:text-cream-2"
                }`}
              >
                {b.tab}
              </button>
            );
          })}
          <span className="ml-auto self-center pr-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
            PR #491 · meridian/billing
          </span>
        </div>

        {/* the thread */}
        <div className="border border-nline border-t-0 bg-night rounded-b-[3px] overflow-hidden font-mono px-4 py-4 text-[0.75rem] sm:text-[0.8125rem] leading-[1.9] min-h-[13rem]">
          {beat === "comment" && (
            <div key="comment" className="ac-in">
              <p className="text-cream-3 text-[0.625rem] tracking-[0.14em] uppercase mb-2">
                harch · on the line · src/routes/invoices.ts:42
              </p>
              <div className="border-l-2 border-acid-night pl-3">
                <p className="text-cream">
                  invoice fetched by id alone — orgId never checked.
                </p>
                <p className="text-cream-3 mt-1">
                  any signed-in tenant can download another tenant&apos;s invoice.
                </p>
                <p className="mt-2 text-cream-3">
                  {"→ suggested: where: { id, orgId: req.org.id }"}
                </p>
              </div>
              <p className="mt-3 text-cream-3">
                <span className="text-warn-n">merge: HELD</span> — the gate waits for the fix, not for a click.
              </p>
            </div>
          )}

          {beat === "fix" && (
            <div key="fix" className="ac-in">
              <p className="text-cream-3 text-[0.625rem] tracking-[0.14em] uppercase mb-2">
                dev · 14:02 · push 3f9a2c1
              </p>
              <div className="border-l-2 border-nline-2 pl-3">
                <p className="text-cream">&quot;Fix pushed — org scoped in the query.&quot;</p>
                <p className="mt-2 text-cream-3">{"const invoice = await db.findFirst({"}</p>
                <p className="text-err-n bg-err-n/10">- where: {"{ id: req.params.id }"}</p>
                <p className="text-ok-n bg-ok-n/10">+ where: {"{ id, orgId: req.org.id }"}</p>
                <p className="text-cream-3">{"});"}</p>
              </div>
              <p className="mt-3 text-cream-3">
                harch: diff read · finding staged for replay against the build —
                <span className="text-acid-night"> now the recheck</span>.
              </p>
            </div>
          )}

          {beat === "recheck" && (
            <div key="recheck" className="ac-in">
              <p className="text-cream-3 text-[0.625rem] tracking-[0.14em] uppercase mb-2">
                harch gate · replay — the finding, against the staged build
              </p>
              <p className="text-cream-3">wrong tenant → GET /invoices/INV-0042 …</p>
              {seen && (
                <p className="ac-pass text-ok-n">
                  403 Forbidden — the check holds, the invoice stays unseen
                </p>
              )}
              <p className="mt-2 text-cream">
                <span className="text-ok-n">gate: PASS</span> · finding closed by retest · merge unblocked
              </p>
              <p className="mt-3 text-cream-3">
                the merge opened on a 403 — the same standard that filed the finding closed it.
              </p>
            </div>
          )}
        </div>
        <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
          Illustrative — merge review is planned · Meridian is a fictional target
        </p>
      </div>
    </div>
  );
}
