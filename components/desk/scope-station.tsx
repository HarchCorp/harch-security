"use client";

/* Station 01 — the scope. The written scope object and the authorization
   record, then the scope builder: seven elements the customer can toggle,
   each showing what the element was worth. The scope as an asset, not
   paperwork. Toggle text only — nothing is computed, nothing is stored. */

import { useState } from "react";
import { SCOPE, SCOPE_ELEMENTS } from "@/components/canon";
import { Pane, PaneHead, KV, DeskNote } from "@/components/desk/blocks";

export function ScopeStation() {
  const [off, setOff] = useState<Record<string, boolean>>({});
  const inForce = SCOPE_ELEMENTS.length - Object.values(off).filter(Boolean).length;

  return (
    <div className="space-y-5">
      {/* the written scope object */}
      <Pane head={<PaneHead>the written scope — {SCOPE.engagement}, before the first request</PaneHead>}>
        <KV k="the targets" v={<>checkout.meridian.shop · api.meridian.shop — production, the estate as deployed, not as documented</>} />
        <KV
          k="the surface"
          v={
            <>
              <span className="block">214 endpoints — every reachable route, walked and enumerated</span>
              <span className="block">04 flows — register · sign-in · checkout · order history</span>
              <span className="block">04 repos — read access, code correlated by file and line</span>
              <span className="block">03 cloud accounts — read-only role, write access never requested</span>
            </>
          }
        />
        <KV k="the ceiling" v={SCOPE.ceiling} tone="acid" />
        <KV k="the exclusions" v={<>{SCOPE.exclusions.map((e) => (<span key={e} className="block">{e}</span>))}</>} />
        <KV k="the window" v={SCOPE.window} />
        <KV k="the kill switch" v={SCOPE.killSwitch} tone="acid" />
        <KV k="the handling" v={SCOPE.handling} />
      </Pane>

      {/* the authorization record */}
      <Pane head={<PaneHead>the authorization record</PaneHead>}>
        <KV k="what was signed" v={SCOPE.authorization.what} />
        <KV k="by whom" v={SCOPE.authorization.signed} />
        <KV k="how it changes" v={SCOPE.authorization.changes} />
      </Pane>

      {/* the scope builder — the customer's act, demonstrated */}
      <div>
        <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1 mb-3">
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
            the scope builder — reference implementation · nothing stored
          </p>
          <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3" aria-live="polite">
            {inForce} of {String(SCOPE_ELEMENTS.length).padStart(2, "0")} elements in force
            {inForce < SCOPE_ELEMENTS.length ? " — the corpus's scope had all of them" : " — as the corpus wrote it"}
          </p>
        </div>
        <div className="border border-white/10 rounded-[3px] bg-night divide-y divide-white/[0.06]">
          {SCOPE_ELEMENTS.map((el) => {
            const isOff = !!off[el.id];
            return (
              <div key={el.id}>
                <button
                  type="button"
                  aria-pressed={isOff}
                  onClick={() => setOff((m) => ({ ...m, [el.id]: !m[el.id] }))}
                  className="w-full text-left px-4 sm:px-5 py-3.5 hover:bg-white/[0.02] transition-colors group"
                >
                  <div className="flex items-baseline gap-3">
                    <span
                      aria-hidden="true"
                      className={`shrink-0 w-3.5 h-3.5 rounded-[2px] border grid place-items-center mt-0.5 ${
                        isOff ? "border-nline-2 bg-transparent" : "border-acid-night bg-acid-night"
                      }`}
                    >
                      {!isOff && (
                        <svg width="9" height="9" viewBox="0 0 12 12" fill="none">
                          <path d="M2.5 6.5 5 9 9.5 3.5" stroke="var(--color-night)" strokeWidth="1.8" />
                        </svg>
                      )}
                    </span>
                    <div className="min-w-0">
                      <p className={`font-mono text-[0.75rem] ${isOff ? "text-cream-3 line-through decoration-nline-2" : "text-cream"}`}>
                        {el.label}
                      </p>
                      <p className="font-mono text-[0.625rem] text-cream-3 mt-1">{el.note}</p>
                    </div>
                  </div>
                </button>
                {isOff && (
                  <div className="px-4 sm:px-5 pb-4 pt-1">
                    <p className="border-l-2 border-acid-night pl-3.5 text-[0.8125rem] text-cream-2 leading-[1.65]">
                      {el.consequence}
                    </p>
                  </div>
                )}
              </div>
            );
          })}
        </div>
        <DeskNote>
          demonstration — the toggles store nothing and compute nothing; they show what each element of the
          scope was worth, from the record the corpus kept. the pilot&apos;s builder writes the real scope,
          in the platform, signed.
        </DeskNote>
      </div>
    </div>
  );
}
