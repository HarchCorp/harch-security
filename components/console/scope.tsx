"use client";

/* ============================================================================
   scope.tsx — the boundary object. The written scope, the ceiling held, the
   two boundary events, the attestation, the kill switch — and the scope
   builder: seven toggleable elements, each consequence drawn from the
   record. The operator's side of the same object the desk reviews.
   ========================================================================== */

import { useState } from "react";
import Link from "next/link";
import { SCOPE, ATTESTATION } from "@/components/canon";
import { SCOPE_ELEMENTS_COPY, BOUNDARY } from "@/components/canon-console";
import { ModuleHead, KV, SparkCeiling } from "@/components/console/blocks";
import { Glyph } from "@/components/fx/glyphs";

/* -------------------------------------------------------- the scope builder -- */

function ScopeBuilder() {
  const [off, setOff] = useState<Record<string, boolean>>({});
  const removed = SCOPE_ELEMENTS_COPY.filter((e) => off[e.id]);

  return (
    <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
      <div className="flex items-center justify-between gap-3 mb-1">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the scope builder — remove an element, meet the consequence</p>
        <span className="font-mono text-[0.5625rem] text-cream-3">nothing stored</span>
      </div>
      <p className="font-mono text-[0.625rem] leading-[1.5] text-cream-3 mb-4">
        Toggle text only — the engagement&apos;s own scope never changes here. Each consequence is the record&apos;s own showing of what the element was worth.
      </p>
      <div className="grid sm:grid-cols-2 gap-2.5">
        {SCOPE_ELEMENTS_COPY.map((e, i) => {
          const isOff = !!off[e.id];
          return (
            <button
              key={e.id}
              type="button"
              aria-pressed={isOff}
              onClick={() => setOff((m) => ({ ...m, [e.id]: !m[e.id] }))}
              className={`text-left border rounded-[3px] p-3.5 transition-colors cursor-pointer ${
                isOff ? "border-err-n/40 bg-err-n/[0.06]" : "border-nline bg-night hover:border-nline-2"
              } ${i === SCOPE_ELEMENTS_COPY.length - 1 ? "sm:col-span-2" : ""}`}
            >
              <div className="flex items-center justify-between gap-3 mb-1.5">
                <p className={`font-mono text-[0.7188rem] flex items-center gap-2.5 ${isOff ? "text-cream-3 line-through decoration-err-n/60" : "text-cream-2"}`}>
                  {/* the toggle indicator — a filled square reads as a switch, not a label */}
                  <span
                    aria-hidden="true"
                    className={`w-[13px] h-[13px] border rounded-[2px] flex-none grid place-items-center transition-colors ${
                      isOff ? "border-err-n/60" : "border-cream-2"
                    }`}
                  >
                    <span className={`w-[5px] h-[5px] rounded-[1px] transition-colors ${isOff ? "bg-transparent" : "bg-cream-2"}`} />
                  </span>
                  {e.label}
                </p>
                <span className={`font-mono text-[0.5625rem] tracking-[0.12em] uppercase shrink-0 ${isOff ? "text-err-n" : "text-ok-n"}`}>
                  {isOff ? "removed" : "in force"}
                </span>
              </div>
              <p className="font-mono text-[0.625rem] leading-[1.4] text-cream-3">{e.note}</p>
              {isOff ? (
                <p className="mt-2.5 pt-2.5 border-t border-err-n/20 font-mono text-[0.625rem] leading-[1.5] text-err-n/90">
                  {e.consequence}
                </p>
              ) : null}
            </button>
          );
        })}
      </div>
      {removed.length ? (
        <p className="mt-4 pt-3.5 border-t border-nline font-mono text-[0.625rem] leading-[1.5] text-cream-3" aria-live="polite">
          <span className="text-err-n">{String(removed.length).padStart(2, "0")} element{removed.length > 1 ? "s" : ""} removed — </span>
          the drift above is what the attestation would have to carry. The real engagement&apos;s answer is 0 drift, and the two boundary events stayed inside the line.
        </p>
      ) : null}
    </div>
  );
}

/* ---------------------------------------------------------------- the module -- */

export function ScopeModule() {
  return (
    <div className="px-4 sm:px-6 lg:px-8 py-7">
      <ModuleHead
        kicker="the console · 07"
        title="The boundary, written and enforced"
        sub="Scope is the engagement: what is tested, how fast, when, and what the machine must never do. Here it is as the operator holds it — the same object the customer signs at the desk."
        actions={
          <Link href="/desk#scope" className="btn btn-ghost !py-2 !px-3.5 !text-[0.6875rem] !border-nline-2">
            <Glyph name="lock" size={13} /> the customer&apos;s copy
          </Link>
        }
      />

      {/* -------------------------------------------------- the written scope -- */}
      <div className="grid lg:grid-cols-2 gap-5 mb-5">
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the written scope</p>
          <KV
            rows={[
              { k: "targets", v: <span>{SCOPE.targets.join(" · ")} — <span className="text-cream-3">{SCOPE.targetNote}</span></span> },
              { k: "the surface", v: <span>{SCOPE.surface.endpoints} · {SCOPE.surface.flows} · {SCOPE.surface.repos} · {SCOPE.surface.cloud}</span> },
              { k: "the ceiling", v: <span className="text-warn-n">{SCOPE.ceiling}</span> },
              { k: "exclusions", v: <span>{SCOPE.exclusions.join(" · ")}</span> },
              { k: "the window", v: SCOPE.window },
              { k: "the kill switch", v: SCOPE.killSwitch },
              { k: "data handling", v: SCOPE.handling },
            ]}
          />
        </div>
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the authorization record</p>
          <KV
            rows={[
              { k: "before", v: SCOPE.authorization.what },
              { k: "signed", v: SCOPE.authorization.signed },
              { k: "changes", v: SCOPE.authorization.changes },
            ]}
          />
          <div className="mt-4 pt-4 border-t border-nline">
            <p className="font-mono text-[0.625rem] leading-[1.6] text-cream-3">
              The scope is a versioned, append-only contract in the operational core — sealed with an integrity hash; changes are new versions with the reason on record. The site&apos;s rendering is the demonstration of that object.
            </p>
          </div>
        </div>
      </div>

      {/* ------------------------------------------------- the ceiling, held -- */}
      <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5 mb-5">
        <div className="flex items-center justify-between mb-3">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the ceiling, enforced — 0 drift across {BOUNDARY.requests} requests</p>
          <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-warn-n">held</span>
        </div>
        <SparkCeiling
          points={[9, 14, 11, 18, 15, 22, 19, 26, 24, 31, 27, 34, 30, 37, 33, 40, 38, 44, 41, 47, 45, 52, 49, 55, 53, 58, 56, 59, 57, 54]}
          ceiling={60}
          unit="60"
        />
        <p className="mt-2.5 font-mono text-[0.625rem] leading-[1.5] text-cream-3">
          A persisted token bucket in the core — only authorized traffic spends it; the rate is a rule, not a hope. The F-004 burst stopped at 500 attempts because the harness stops, not the app.
        </p>
      </div>

      {/* ------------------------------------------------ the boundary events -- */}
      <div className="grid lg:grid-cols-2 gap-5 mb-5">
        {BOUNDARY.events.map((e) => (
          <div key={e.id} className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
            <div className="flex items-center justify-between gap-3 mb-2.5">
              <p className="font-mono text-[0.7188rem] text-cream-2">{e.id} — {e.event}</p>
              <span className="chip chip-ok !py-0.5 !px-1.5 !text-[0.5625rem]"><span className="chip-dot" aria-hidden="true" />boundary event</span>
            </div>
            <p className="font-mono text-[0.7188rem] leading-[1.6] text-cream-3">{e.text}</p>
          </div>
        ))}
      </div>

      {/* --------------------------------------------------- the kill switch -- */}
      <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5 mb-5">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the kill switch — the stop, as the core executes it</p>
        <div className="grid sm:grid-cols-3 gap-3">
          {[
            { k: "who", v: "the customer's permission — one action, recorded" },
            { k: "when", v: "checked per action, not per run — the run stops at the next action boundary" },
            { k: "the record", v: "every use lands in the audit log, attributed — the stop itself is evidence" },
          ].map((x) => (
            <div key={x.k} className="border border-nline rounded-[3px] p-3.5">
              <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3 mb-1.5">{x.k}</p>
              <p className="font-mono text-[0.6875rem] leading-[1.5] text-cream-2">{x.v}</p>
            </div>
          ))}
        </div>
      </div>

      {/* ------------------------------------------------- the scope builder -- */}
      <ScopeBuilder />

      {/* ------------------------------------------------- the attestation -- */}
      <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5 mt-5">
        <div className="flex flex-wrap items-center justify-between gap-3 mb-3">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the attestation, summarized — the letter&apos;s own numbers</p>
          <Link href="/desk#attestation" className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 hover:text-cream">
            the full letter — the desk ↗
          </Link>
        </div>
        <KV
          rows={[
            { k: "outcome", v: ATTESTATION.letter.outcome },
            { k: "method", v: ATTESTATION.letter.method },
            { k: "limitations", v: ATTESTATION.letter.limitations },
          ]}
        />
        <p className="mt-4 pt-4 border-t border-nline font-mono text-[0.625rem] leading-[1.6] text-cream-3">
          Sealed attestation objects are real in the core — integrity-sealed, verifiable from the bytes. External anchoring of chain heads is named as the next step, not implied; the site&apos;s letter is the demonstration of the format.
        </p>
      </div>
    </div>
  );
}
