"use client";

/* Station 02 — the attestation. The machine's boundary record — what was
   authorized, proven after the fact — and the attestation letter as the
   industry's object: scope, dates, method, outcome, limitations, signed; and
   what it deliberately does not contain. Illustrative, labeled: Meridian is
   fictional; the letter is the format. */

import { ATTESTATION } from "@/components/canon";
import { Pane, PaneHead, KV, DeskNote } from "@/components/desk/blocks";

export function AttestationStation() {
  return (
    <div className="space-y-5">
      {/* the machine's boundary record */}
      <Pane head={<PaneHead>the boundary record — the machine&apos;s own count</PaneHead>}>
        <div className="grid sm:grid-cols-3 divide-y sm:divide-y-0 sm:divide-x divide-white/10">
          {[
            ["requests served", ATTESTATION.requests],
            ["scope drift", ATTESTATION.scopeDrift],
            ["the ceiling", "60/min — enforced on every run"],
          ].map(([k, v]) => (
            <div key={k} className="px-4 sm:px-5 py-4 text-center sm:text-left">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-1.5">{k}</p>
              <p className="font-mono text-[1rem] text-cream leading-[1.4]">{v}</p>
            </div>
          ))}
        </div>
        <div className="px-4 sm:px-5 py-3.5 border-t border-white/10">
          <p className="font-mono text-[0.6875rem] text-cream-2 leading-[1.7]">
            every request, scope-checked before it fired — from the first sweep to the nightly. Zero drift
            is the machine&apos;s own line, on the record of run 061.
          </p>
        </div>
      </Pane>

      {/* the two boundary events */}
      <div className="grid md:grid-cols-2 gap-5">
        {ATTESTATION.boundaryEvents.map((e) => (
          <Pane key={e.id} head={<PaneHead>{e.id} — {e.event}</PaneHead>}>
            <div className="px-4 sm:px-5 py-4">
              <p className="text-[0.8125rem] text-cream-2 leading-[1.65]">{e.text}</p>
            </div>
          </Pane>
        ))}
      </div>

      {/* the attestation letter */}
      <Pane
        head={
          <div className="flex flex-wrap items-center justify-between gap-3">
            <PaneHead>the attestation letter — the shareable object</PaneHead>
            <span className="chip chip-neutral !text-[0.5625rem] !py-0.5 !px-1.5">
              <span className="chip-dot" aria-hidden="true" />
              illustrative
            </span>
          </div>
        }
      >
        <KV k="commissioned by" v={ATTESTATION.letter.who} />
        <KV k="performed by" v={ATTESTATION.letter.provider} />
        <KV k="the scope" v={ATTESTATION.letter.scope} />
        <KV k="the dates" v={ATTESTATION.letter.dates} />
        <KV k="the method" v={ATTESTATION.letter.method} />
        <KV k="the outcome" v={ATTESTATION.letter.outcome} />
        <KV k="the limits" v={ATTESTATION.letter.limitations} />
        <KV k="the signature" v={ATTESTATION.letter.signature} tone="acid" />
      </Pane>

      {/* the deliberate omissions */}
      <Pane head={<PaneHead>what this letter never contains — on purpose</PaneHead>}>
        <div className="px-4 sm:px-5 py-4">
          <p className="text-[0.8125rem] text-cream-2 leading-[1.7]">
            No finding titles. No endpoints. No proof-of-concept. No architecture, no credentials, no
            screenshots. The letter is built to travel where the full report must not — procurement,
            auditors, cyber-insurance questionnaires — without handing the reader a map of the attack
            surface. It confirms the testing happened, states exactly what was tested, and stops there:
            shareable evidence that implies nothing about what was found.
          </p>
          <DeskNote>
            in the pilot, the letter exports signed; today it is the format, rendered — the boundary
            between the two is the pilot&apos;s to close.
          </DeskNote>
        </div>
      </Pane>
    </div>
  );
}
