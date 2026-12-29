"use client";

import { useEffect, useRef, useState } from "react";

/* ============================================================================
   SigninReplay (chantier 190) — /products/black-box-pentest, the reference's
   "signs in, replays, proves it" made walkable. Their section shows the
   outside attack as one motion: the agent arrives as a user, walks the app
   like one, then steps out of character to prove what it found. Ours walks
   the same three beats — and the middle one actually walks.

   The choreography, from the score:
     — the three frames rise in stagger 90ms (--ease-harch, 0.26s) on entry;
     — beat 02's session steps ink one by one, 340ms apart, once, IO-gated
       (the walk — data speed, not emotion speed);
     — the caret on beat 01 blinks at the terminal's own 1.1s step-end;
     — the hairline that ties the frames sits behind them, never in front;
     — reduced motion: frames shown assembled, every step lit, no blink.
   Illustrative — Meridian is a fictional target.
   ========================================================================== */

const STEPS = [
  { n: "01", title: "Signs in like your users", rows: ["register — mallory@proton.example", "verify — the link, clicked", "signed in — session cookie held"] },
  { n: "02", title: "Walks the app like one", rows: ["cart — two items added", "checkout — address, card form", "orders — the id in the URL noticed"] },
  { n: "03", title: "Proves it like an attacker", rows: ["session B — tenant A's order 1043", "GET /api/v1/orders/1043 → 200", "replay from clean → 200 again · filed"] },
];

export function SigninReplay() {
  const hostRef = useRef<HTMLDivElement>(null);
  const [walk, setWalk] = useState(0); /* how many steps of beat 02 are lit */

  useEffect(() => {
    const el = hostRef.current;
    if (!el || typeof IntersectionObserver === "undefined") return;
    const io = new IntersectionObserver(
      (entries) => {
        if (!entries[0].isIntersecting) return;
        io.disconnect();
        if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
          setWalk(3);
          return;
        }
        /* the walk: three beats, 340ms apart, once — then it rests lit */
        const ids = [1, 2, 3].map((k) => window.setTimeout(() => setWalk(k), 340 * k));
        return () => ids.forEach((id) => window.clearTimeout(id));
      },
      { threshold: 0.3 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);

  return (
    <div ref={hostRef}>
      <style>{`
        .sr-frame { animation: sr-rise .26s var(--ease-harch) both; }
        @keyframes sr-rise { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
        .sr-lit { transition: color .24s var(--ease-harch), opacity .24s var(--ease-harch); }
        .sr-caret { animation: sr-blink 1.1s step-end infinite; }
        @keyframes sr-blink { 50% { opacity: 0; } }
        @media (prefers-reduced-motion: reduce) {
          .sr-frame { animation: none; }
          .sr-caret { animation: none; opacity: 0; }
        }
      `}</style>

      <div className="relative" aria-label="Illustrative — the outside attack, beat by beat">
        {/* the hairline that ties the three frames — behind, never in front */}
        <div
          aria-hidden="true"
          className="hidden md:block absolute left-[16.6%] right-[16.6%] top-10 h-px bg-hairline-2"
        />
        <div className="relative grid md:grid-cols-3 gap-4">
          {STEPS.map((s, i) => (
            <div key={s.n} className="sr-frame" style={{ animationDelay: `${i * 0.09}s` }}>
              <div className="night border border-nline bg-night rounded-[3px] overflow-hidden font-mono h-full">
                <div className="flex items-center justify-between px-3 py-2 border-b border-nline">
                  <span className="text-[0.625rem] text-cream-3">{s.title}</span>
                  <span className="text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3/70">
                    {s.n}
                  </span>
                </div>
                <div className="px-3 py-3 text-[0.6875rem] leading-[2] min-h-[7.5rem]">
                  {s.rows.map((r, ri) => {
                    /* beat 02 inks row by row as it walks; beats 01/03 rest lit */
                    const lit = i !== 1 || walk > ri;
                    return (
                      <p
                        key={r}
                        className={`sr-lit flex items-baseline gap-2 ${
                          lit ? "text-cream" : "text-cream-3/40"
                        }`}
                      >
                        <span className="text-cream-3/50 shrink-0" aria-hidden="true">
                          {"·"}
                        </span>
                        <span className="min-w-0">{r}</span>
                      </p>
                    );
                  })}
                  {i === 0 && (
                    <p className="text-cream-3/50">
                      <span className="sr-caret" aria-hidden="true">▍</span>
                    </p>
                  )}
                </div>
              </div>
            </div>
          ))}
        </div>
        <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
          Illustrative — Meridian is a fictional target · the walk above plays once, then rests
        </p>
      </div>
    </div>
  );
}
