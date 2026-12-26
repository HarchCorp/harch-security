"use client";

/* RedTeamOps — the queue that arrives pre-verified (chantier 130).
   The security-team scenario: not a longer queue — a triage surface where
   every row already carries proof, and verification is the machine's job, not
   yours. Filters actually filter; selecting a row opens its case summary
   (severity, proof, custody, the read-the-case link into the sample report —
   one story, two surfaces). The dropped candidates stay visible on purpose:
   a queue you can audit is the product.

   Illustrative — Meridian is a fictional target. */

import { useState } from "react";
import { FINDINGS, DROPPED } from "@/components/canon";
import { Corners } from "@/components/fx/corners";

const SEV_COLOR: Record<string, string> = {
  critical: "var(--color-err-n)",
  high: "var(--color-warn-n)",
  medium: "var(--color-warn-n)",
  low: "var(--color-cream-3)",
};

type Row = {
  id: string;
  title: string;
  severity: "critical" | "high" | "medium" | "low";
  status: "open" | "fixed" | "came-back" | "dropped";
  endpoint: string;
  state: string;
  note: string;
  link?: string;
};

const ROWS: Row[] = [
  ...FINDINGS.map((f): Row => ({
    id: f.id,
    title: f.title,
    severity: f.severity,
    status: f.status,
    endpoint: f.endpoint,
    state: f.status === "fixed" ? "closed by retest" : f.status === "came-back" ? "reopened by the run" : "open",
    note: f.impact,
    link: `/report#${f.id.toLowerCase()}`,
  })),
  ...DROPPED.map((d): Row => ({
    id: d.id,
    title: d.title,
    severity: "low",
    status: "dropped",
    endpoint: "candidate — never reported",
    state: "dropped",
    note: d.why,
    link: "/report#dropped",
  })),
];

const FILTERS = [
  { id: "all", label: "all", match: () => true },
  { id: "open", label: "open", match: (r: Row) => r.status === "open" || r.status === "came-back" },
  { id: "fixed", label: "closed", match: (r: Row) => r.status === "fixed" },
  { id: "dropped", label: "dropped", match: (r: Row) => r.status === "dropped" },
] as const;

const STATUS_TEXT: Record<string, string> = {
  open: "text-warn-n",
  "came-back": "text-err-n",
  fixed: "text-ok-n",
  dropped: "text-cream-3/70",
};

export function RedTeamOps({ className = "" }: { className?: string }) {
  const [filter, setFilter] = useState<string>("all");
  const [sel, setSel] = useState<string>("F-001");
  const rows = ROWS.filter((r) => FILTERS.find((f) => f.id === filter)?.match(r) ?? true);
  const selected = ROWS.find((r) => r.id === sel);

  return (
    <div
      className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_40px_90px_-40px_rgba(21,20,18,0.7)] ${className}`}
      style={{
        "--sep": "var(--color-nline)",
        "--tab-dim": "var(--color-cream-3)",
        "--tab-lit": "var(--color-cream)",
        "--tab-accent": "var(--color-acid-night)",
      } as React.CSSProperties}
    >
      <Corners color="var(--color-acid-night)" />

      {/* window header */}
      <div className="flex flex-wrap items-center justify-between gap-3 px-4 sm:px-5 py-3 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-3 truncate">
          <span className="text-cream">meridian</span> — findings · triage <span className="hidden sm:inline">· verified before you see them</span>
        </p>
        <span className="chip chip-neutral !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0">
          <span className="chip-dot" aria-hidden="true" />
          illustrative demo
        </span>
      </div>

      {/* the metric strip — what the program is measured on */}
      <div className="grid grid-cols-3 gap-px bg-nline border-b border-nline">
        {[
          ["time-to-proof", "same run", "candidates verified the run they appear in"],
          ["reproduction rate", "100%", "of what reaches your queue — or it's dropped"],
          ["reopen rate", "1 of 12 retests", "F-001 — reopened by the run, evidence cited"],
        ].map(([k, v, note]) => (
          <div key={k} className="bg-night-2 px-3.5 sm:px-4 py-3 min-w-0">
            <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 truncate">{k}</p>
            <p className="font-display text-[0.75rem] sm:text-[1rem] text-cream mt-1 truncate">{v}</p>
            <p className="font-mono text-[0.5625rem] text-cream-3 leading-snug mt-1 line-clamp-2">{note}</p>
          </div>
        ))}
      </div>

      {/* filter chips */}
      <div className="px-4 sm:px-5 pt-3.5">
        <div className="deltabar" role="group" aria-label="Filter findings">
          {FILTERS.map((f) => {
            const n = ROWS.filter(f.match).length;
            return (
              <button
                key={f.id}
                type="button"
                className="dchip"
                aria-pressed={filter === f.id}
                onClick={() => setFilter(f.id)}
              >
                {f.label} <b>{String(n).padStart(2, "0")}</b>
              </button>
            );
          })}
        </div>
      </div>

      <div className="grid lg:grid-cols-[1.25fr_1fr]">
        {/* the queue */}
        <div className="px-4 sm:px-5 pt-3 pb-5 min-w-0">
          <div className="flex flex-col gap-1.5">
            {rows.map((r) => {
              const on = r.id === sel && r.status !== "dropped";
              return (
                <button
                  key={r.id}
                  type="button"
                  onClick={() => setSel(r.id)}
                  aria-pressed={on}
                  className={`text-left px-3 py-2.5 rounded-[3px] border transition-colors ${
                    on
                      ? r.status === "came-back"
                        ? "border-err-n/50 bg-err-n/[0.08]"
                        : "border-acid-night/40 bg-acid-night/[0.06]"
                      : r.status === "dropped"
                        ? "border-nline/50 bg-night-3/30 opacity-75 hover:opacity-100"
                        : "border-nline bg-night-3/60 hover:border-nline-2"
                  }`}
                >
                  <span className="flex items-center gap-2.5">
                    <span className="font-mono text-[0.625rem] text-cream-2 shrink-0">{r.id}</span>
                    <span
                      className="w-1.5 h-1.5 rounded-full shrink-0"
                      style={{ background: r.status === "dropped" ? "var(--color-nline-2)" : SEV_COLOR[r.severity] }}
                      aria-hidden="true"
                    />
                    <span className={`font-mono text-[0.5625rem] tracking-[0.08em] uppercase shrink-0 ${STATUS_TEXT[r.status]}`}>
                      {r.state}
                    </span>
                    <span className="font-mono text-[0.625rem] text-cream-3 min-w-0 flex-1 truncate text-right hidden sm:block">
                      {r.endpoint}
                    </span>
                  </span>
                  <span className={`block font-mono text-[0.6875rem] mt-1 truncate ${r.status === "dropped" ? "text-cream-3" : "text-cream"}`}>
                    {r.title}
                  </span>
                </button>
              );
            })}
            {rows.length === 0 && (
              <p className="font-mono text-[0.6875rem] text-cream-3 py-4">
                nothing in this state — the queue is honest about being empty.
              </p>
            )}
          </div>
        </div>

        {/* the selected case — its summary + custody */}
        <div className="border-t lg:border-t-0 lg:border-l border-nline px-4 sm:px-5 py-5 lg:py-8 bg-night-2/60 min-w-0 lg:self-center">
          {selected && (
            <div key={selected.id} className="h-pop">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
                {selected.id} · case summary
              </p>
              <p className="font-display text-[1rem] text-cream mt-2 leading-snug">
                {selected.title}
              </p>
              <p className="font-mono text-[0.625rem] text-cream-3 mt-1.5">{selected.endpoint}</p>
              <p className="text-[0.8125rem] text-cream-2 leading-relaxed mt-3.5">{selected.note}</p>
              <div className="mt-4 flex flex-col gap-1.5 font-mono text-[0.625rem]">
                {selected.status === "dropped" ? (
                  <>
                    <p className="text-cream-3">proof    never replayed from a clean session</p>
                    <p className="text-cream-3">queue    never entered — you can still read why</p>
                  </>
                ) : (
                  <>
                    <p className="text-acid-night">proof    on file · replayable</p>
                    <p className={STATUS_TEXT[selected.status]}>
                      state    {selected.state}
                    </p>
                    <p className="text-cream-3">custody  every state change cited — history on record</p>
                  </>
                )}
              </div>
              {selected.link && (
                <a
                  href={selected.link}
                  className="inline-block mt-4 font-mono text-[0.625rem] text-acid-night underline decoration-acid-night/40 underline-offset-4 hover:decoration-acid-night transition-colors"
                >
                  read the case file in the sample report →
                </a>
              )}
            </div>
          )}
        </div>
      </div>

      {/* window footer */}
      <div className="border-t border-nline bg-night px-4 sm:px-5 py-3">
        <p className="font-mono text-[0.5625rem] text-cream-3">
          triage is for priorities, not for verification — the machine proves before you read
        </p>
      </div>
    </div>
  );
}
