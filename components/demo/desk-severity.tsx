"use client";

/* ============================================================================
   desk-severity.tsx (chantier 173) — station 04 · argue.

   The desk takes a severity challenge in writing; this station gives the
   challenge its arithmetic. Every lever of the machine's CVSS 3.1 vector is
   exposed, every level's gloss is the spec's own vocabulary, and the score
   recomputes from the real formula in this page's code as the operator
   argues — the delta against the filing is the argument, quantified.

   The legs where the corpus's own words argue weakest are named out loud:
   a severity that cannot be contested is a severity nobody checked.

   The station is controlled: the desk hands it a finding (from the query
   line's rows or the graph's nodes) and it resets the levers to that
   finding's filing. The dead console links are gone — the case reads in the
   sample report, the challenge goes to the session.
   ========================================================================== */

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { FINDINGS } from "@/components/canon";
import {
  computeBase,
  parseVector,
  METRIC_ORDER,
  METRIC_LEVELS,
  levelGloss,
  type Metric,
  type Level,
  type Vector,
} from "@/lib/cvss";
import { Glyph } from "@/components/fx/glyphs";

/* the per-finding notes on which legs are load-bearing and which are the
   argument — each grounded in the finding's own corpus lines */
const CASE_NOTES: Record<string, { contested: string[]; note: string }> = {
  "F-001": {
    contested: ["PR", "I"],
    note:
      "PR:N reads “any registered session” as no privilege at all — the leg a reviewer contests first (a session is still a credential: flip it, 8.2 falls to 7.1). I:L carries the payment references. Flip both legs to the strictest reading and the filing is 6.5 — the gap between 8.2 and 6.5 is the argument, now in arithmetic.",
  },
  "F-002": {
    contested: ["I"],
    note:
      "PR:N is the corpus's own words — no credentials required. The judgment sits in I:H: the policy was read-only, but what it exposed was every tenant's financial exports. Flip I to N and the critical falls to 7.5 — the operator who challenges that leg is arguing the filing is inflated by a leg the bytes don't show.",
  },
  "F-003": {
    contested: ["AC"],
    note:
      "AC:H reads “the invoice id is sequential” — flip it to L and the filing RISES from 7.4 to 9.1. The vector argues the finding is worth more than it was filed at: challenges cut both ways, and the station does not hide the direction a challenge moves.",
  },
  "F-004": {
    contested: ["C", "I"],
    note:
      "C:L and I:L are the accounts whose passwords are on a list — the corpus's own reach line. A:N: the burst never denied the service; the limiter, not a lockout, was the gap. The comfortable reading — nothing here to contest — is itself the thing to contest.",
  },
  "F-005": {
    contested: ["AC", "PR"],
    note:
      "AC:H and PR:L are the legs the repro's own words contest — “a malformed payload any visitor can craft”. Flip both to that reading and 3.1 rises to 5.3. The lowest-severity filing in the queue is the one whose vector reads furthest from its own repro — which is why challenges exist.",
  },
};

export function DeskSeverity({
  selId,
  onSelId,
}: {
  selId: string;
  onSelId: (id: string) => void;
}) {
  const f = FINDINGS.find((x) => x.id === selId) ?? FINDINGS[0];
  const filed = useMemo(() => parseVector(f.cvssVector)!, [f]);
  const [vector, setVector] = useState<Vector>(filed);

  /* the finding changed — reset the levers to its filing */
  useEffect(() => {
    setVector(parseVector(f.cvssVector)!);
  }, [f]);

  const computed = computeBase(vector);
  const filedScore = Number(f.cvss);
  const delta = Math.round((computed.score - filedScore) * 10) / 10;
  const note = CASE_NOTES[f.id];
  const dirty = delta !== 0;

  const set = (m: Metric, level: Level) => setVector({ ...vector, [m]: level });
  const reset = () => setVector(parseVector(f.cvssVector)!);

  const deltaTone = delta > 0 ? "text-err-n" : delta < 0 ? "text-warn-n" : "text-ok-n";
  const deltaWords =
    delta > 0
      ? `this reading raises the filing by ${Math.abs(delta).toFixed(1)}`
      : delta < 0
        ? `this reading cuts the filing by ${Math.abs(delta).toFixed(1)}`
        : "the filing, reconstructed from the bytes";

  return (
    <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
      {/* the finding selector */}
      <div className="flex flex-wrap items-center gap-1.5 mb-4">
        <p className="cs-tick w-[5.5rem]">the finding</p>
        {FINDINGS.map((x) => (
          <button
            key={x.id}
            type="button"
            aria-pressed={x.id === selId}
            onClick={() => onSelId(x.id)}
            className="cs-filter"
          >
            {x.id} <span className="n">{x.cvss}</span>
          </button>
        ))}
      </div>

      {/* the filing */}
      <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1.5 mb-4">
        <p className="font-mono text-[0.7188rem] text-cream-2">
          <span className={f.severity === "critical" ? "text-err-n" : f.severity === "high" ? "text-warn-n" : "text-cream-2"}>{f.severity} {f.cvss}</span>
          <span className="text-cream-3"> · {f.cwe} · the machine&apos;s measurement, on record — the vector behind it, below, leg by leg</span>
        </p>
        <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">{f.firstSeen}</p>
      </div>

      {/* the levers */}
      <div className="grid md:grid-cols-2 gap-x-8 gap-y-1 mb-4">
        {METRIC_ORDER.map((m) => {
          const levels = METRIC_LEVELS[m];
          const contested = note.contested.includes(m);
          const changed = vector[m] !== filed[m];
          return (
            <div key={m} className="py-2 border-b border-nline">
              <div className="flex items-center gap-2 flex-wrap">
                <p className={`font-mono text-[0.6875rem] w-[2rem] ${contested ? "text-warn-n" : "text-cream-2"}`} title={contested ? "a leg the corpus's own words contest — aim the challenge here" : undefined}>
                  {m}{contested ? " *" : ""}
                </p>
                <div className="flex items-center gap-1 flex-wrap" role="group" aria-label={`${m} lever`}>
                  {levels.map((lv) => {
                    const on = vector[m] === lv;
                    return (
                      <button
                        key={lv}
                        type="button"
                        aria-pressed={on}
                        onClick={() => set(m, lv)}
                        className={`font-mono text-[0.625rem] tracking-[0.08em] px-1.5 py-0.5 rounded-[2px] border transition-colors ${
                          on
                            ? "border-cream text-cream bg-white/[0.06]"
                            : "border-nline-2 text-cream-3 hover:text-cream hover:border-cream-3"
                        }`}
                      >
                        {lv}
                      </button>
                    );
                  })}
                </div>
                {changed ? (
                  <span className="font-mono text-[0.5625rem] uppercase tracking-[0.08em] text-cream-3" title={`the filing reads ${m}:${filed[m]}`}>
                    ({filed[m]})
                  </span>
                ) : null}
              </div>
              <p className="mt-1 font-mono text-[0.5625rem] leading-[1.45] text-cream-3">{levelGloss(m, vector[m])}</p>
            </div>
          );
        })}
      </div>

      {/* the computed readout */}
      <div className="flex flex-wrap items-end justify-between gap-x-8 gap-y-3 mb-4">
        <div className="flex items-baseline gap-3">
          <p className="font-display font-medium text-[2.25rem] leading-none tabular-nums text-cream">
            {computed.score.toFixed(1)}
          </p>
          <p className={`font-mono text-[0.625rem] uppercase tracking-[0.1em] ${deltaTone}`}>{deltaWords}</p>
        </div>
        <div className="flex items-center gap-2 flex-wrap">
          {dirty ? (
            <button type="button" onClick={reset} className="cs-filter">
              <Glyph name="retest" size={11} /> reset to the filing
            </button>
          ) : null}
          <Link href="/products/pentest#sample-report" className="cs-filter">
            <Glyph name="hex" size={11} /> the case — in the sample report
          </Link>
          <Link href="/demo#book" className="cs-filter">
            <Glyph name="lock" size={11} /> take the challenge to the session
          </Link>
        </div>
      </div>

      {/* the arithmetic — the real intermediates, not decoration */}
      <div className="grid grid-cols-3 gap-3 mb-4">
        <div className="border border-nline rounded-[3px] px-3 py-2.5">
          <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3 mb-1">impact</p>
          <p className="font-mono text-[0.875rem] text-cream-2 tabular-nums">{computed.impact.toFixed(2)}</p>
          <p className="font-mono text-[0.5625rem] text-cream-3 mt-1">6.42·ISS{computed.scopeChanged ? " → the changed-scope curve" : ""} · ISS {computed.iss.toFixed(3)}</p>
        </div>
        <div className="border border-nline rounded-[3px] px-3 py-2.5">
          <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3 mb-1">exploitability</p>
          <p className="font-mono text-[0.875rem] text-cream-2 tabular-nums">{computed.exploitability.toFixed(2)}</p>
          <p className="font-mono text-[0.5625rem] text-cream-3 mt-1">8.22 · AV · AC · PR · UI — the four levers above</p>
        </div>
        <div className="border border-nline rounded-[3px] px-3 py-2.5">
          <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3 mb-1">the filed</p>
          <p className="font-mono text-[0.875rem] text-cream-2 tabular-nums">{filedScore.toFixed(1)}</p>
          <p className="font-mono text-[0.5625rem] text-cream-3 mt-1">roundup(impact + exploitability) — the spec&apos;s own last step</p>
        </div>
      </div>

      <p className="font-mono text-[0.6875rem] leading-[1.6] text-cream-3">
        {note.note}
      </p>
      <p className="mt-3 pt-3 border-t border-nline font-mono text-[0.5625rem] leading-[1.5] text-cream-3">
        * the levers whose reading is the argument. the arithmetic is the FIRST spec&apos;s own formula, implemented in this page — not a library&apos;s black box; the levers are the corpus&apos;s own vector, and the delta is the challenge, quantified.
      </p>
    </div>
  );
}
