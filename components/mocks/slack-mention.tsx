"use client";

import { useEffect, useRef, useState } from "react";

/* ============================================================================
   SlackMention (chantier 190) — /products/agents, the reference's "one
   mention, a straight answer" band. Their agents page shows the Slack
   surface as a conversation you can read in three seconds: someone mentions
   the bot, the bot answers with the finding and its proof. Ours carries the
   same grammar in the honest voice: the answer points at the run, the
   finding, and the proof — and says where the deep view lives.

   The choreography, from the score:
     — the two messages rise in stagger 120ms on first view (IO-gated,
       --ease-harch 0.26s — the drawer item timing);
     — the "typing" ghost appears for 0.9s before the answer lands (only on
       first view, never looping — a conversation, not a screensaver);
     — reduced motion: both messages shown, no typing beat.
   ========================================================================== */

export function SlackMention() {
  const hostRef = useRef<HTMLDivElement>(null);
  const [stage, setStage] = useState<0 | 1 | 2>(0);

  useEffect(() => {
    const el = hostRef.current;
    if (!el || typeof IntersectionObserver === "undefined") return;
    const io = new IntersectionObserver(
      (entries) => {
        if (!entries[0].isIntersecting) return;
        io.disconnect();
        if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
          setStage(2);
          return;
        }
        setStage(1);
        const t = window.setTimeout(() => setStage(2), 900);
        /* the timer is not cancelled on unmount-in-view — the conversation
           finishes even if the visitor scrolls past; it plays exactly once */
        void t;
      },
      { threshold: 0.3 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);

  return (
    <div ref={hostRef}>
      <style>{`
        .sm-msg { animation: sm-rise .26s var(--ease-harch) both; }
        @keyframes sm-rise { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
        .sm-dots span { animation: sm-dot 1s ease-in-out infinite; }
        .sm-dots span:nth-child(2) { animation-delay: .15s; }
        .sm-dots span:nth-child(3) { animation-delay: .3s; }
        @keyframes sm-dot { 40% { opacity: .25; } }
        @media (prefers-reduced-motion: reduce) { .sm-msg, .sm-dots span { animation: none; } }
      `}</style>

      <div className="night relative max-w-2xl" aria-label="Illustrative — one mention, a straight answer">
        <div className="border border-nline bg-night rounded-[3px] overflow-hidden font-mono">
          <div className="flex items-center gap-1.5 px-3 py-2 border-b border-nline">
            <i className="w-2 h-2 rounded-full bg-nline-2" />
            <i className="w-2 h-2 rounded-full bg-nline-2" />
            <i className="w-2 h-2 rounded-full bg-nline-2" />
            <span className="ml-2 text-[0.625rem] text-cream-3">#security — meridian engineering</span>
            <span className="ml-auto text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">@Harch · planned</span>
          </div>

          <div className="px-4 py-4 text-[0.75rem] sm:text-[0.8125rem] leading-[1.9]">
            {/* the mention */}
            <p className="sm-msg text-cream">
              <span className="text-cream-3">10:41</span> {" "}
              <span className="text-acid-night">@harch</span>{" "}
              what did run 041 find on the orders API?
            </p>

            {/* the typing beat, then the answer */}
            {stage < 2 && (
              <p className="sm-msg text-cream-3 flex items-center gap-1.5 mt-2" aria-hidden="true">
                <span className="sm-dots inline-flex gap-1">
                  <span>·</span><span>·</span><span>·</span>
                </span>
              </p>
            )}
            {stage === 2 && (
              <div className="sm-msg mt-3 border border-nline bg-night-2 rounded-[3px] px-4 py-3">
                <p className="text-cream-3 text-[0.625rem] tracking-[0.14em] uppercase mb-2">
                  Harch · run 041 · 2 findings
                </p>
                <p className="flex flex-wrap items-baseline gap-x-3 gap-y-1">
                  <span className="text-cream">F-001 · IDOR /api/v1/orders/:id</span>
                  <span className="text-warn-n">high</span>
                  <span className="text-ok-n">proof ✓</span>
                  <span className="text-cream-3">owner check missing · src/api/orders.ts:41</span>
                </p>
                <p className="mt-1.5 flex flex-wrap items-baseline gap-x-3 gap-y-1">
                  <span className="text-cream">F-002 · reset link reusable</span>
                  <span className="text-warn-n">medium</span>
                  <span className="text-ok-n">proof ✓</span>
                  <span className="text-err-n">retest: failing</span>
                </p>
                <p className="mt-2.5 text-cream-3">
                  {"→ each carries its replay — ask me “explain F-001” or open the console"}
                </p>
              </div>
            )}
          </div>
        </div>
        <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
          Illustrative — the @Harch surface is planned · Meridian is a fictional target
        </p>
      </div>
    </div>
  );
}
