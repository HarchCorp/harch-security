"use client";

/* ============================================================================
   The engagement desk (chantier 147) — the customer's side of the record.

   One working surface, seven stations, hash-routed: scope · attestation ·
   follow · review · evidence · export · retest. The same HR-041 every other
   surface tells, seen from the other side of the table. The rail is the field
   manual's sticky-index grammar; the panels are the platform's ruled panes.
   Illustrative — Meridian is a fictional target; the workflow is the format
   being built for cohort 01.
   ========================================================================== */

import { useCallback, useEffect, useState } from "react";
import { ENGAGEMENT } from "@/components/canon";
import { ScopeStation } from "@/components/desk/scope-station";
import { AttestationStation } from "@/components/desk/attestation-station";
import { FollowStation } from "@/components/desk/follow-station";
import { ReviewStation } from "@/components/desk/review-station";
import { EvidenceStation } from "@/components/desk/evidence-station";
import { ExportStation } from "@/components/desk/export-station";
import { RetestStation } from "@/components/desk/retest-station";

const STATIONS = [
  { id: "scope", n: "01", label: "the scope", title: "What the customer puts in writing", Station: ScopeStation },
  { id: "attestation", n: "02", label: "the attestation", title: "What was authorized — proven", Station: AttestationStation },
  { id: "follow", n: "03", label: "the follow", title: "The operation, while it runs", Station: FollowStation },
  { id: "review", n: "04", label: "the review", title: "The findings, worked as a queue", Station: ReviewStation },
  { id: "evidence", n: "05", label: "the evidence", title: "The package a professional receives", Station: EvidenceStation },
  { id: "export", n: "06", label: "the export", title: "Out of the desk, into the pipeline", Station: ExportStation },
  { id: "retest", n: "07", label: "the retest", title: "Closed only by the replay", Station: RetestStation },
] as const;

type StationId = (typeof STATIONS)[number]["id"];

export function DeskShell() {
  const [station, setStation] = useState<StationId>("scope");

  /* hash routing — /desk#review is the desk's own deep link. replaceState
     keeps the address bar honest without jumping the page. */
  useEffect(() => {
    const apply = () => {
      const h = window.location.hash.replace(/^#/, "");
      if (STATIONS.some((s) => s.id === h)) setStation(h as StationId);
    };
    apply();
    window.addEventListener("hashchange", apply);
    return () => window.removeEventListener("hashchange", apply);
  }, []);

  const go = useCallback((id: StationId) => {
    setStation(id);
    try {
      window.history.replaceState(null, "", id === "scope" ? window.location.pathname : `#${id}`);
    } catch {
      /* replaceState unavailable — the station still switches */
    }
  }, []);

  const active = STATIONS.find((s) => s.id === station) ?? STATIONS[0];

  return (
    <div className="night bg-night-2 rounded-[5px] border border-white/10 overflow-hidden shadow-[0_40px_80px_-32px_rgba(0,0,0,0.45)] relative">
      {/* ------------------------------------------------ the engagement strip --
          the desk's status bar: which engagement, what state, what's open */}
      <div className="flex flex-wrap items-center justify-between gap-x-6 gap-y-2 px-4 sm:px-5 py-3 border-b border-white/10 bg-night">
        <p className="flex items-center gap-2.5 font-mono text-[0.6875rem] tracking-[0.1em] text-cream-2 min-w-0">
          <i className="w-1.5 h-1.5 rounded-full bg-ok-n shrink-0 h-blink" aria-hidden="true" />
          <span className="truncate">
            the engagement desk <span className="text-cream-3">·</span> {ENGAGEMENT.id}{" "}
            <span className="text-cream-3">·</span> {ENGAGEMENT.target}
          </span>
        </p>
        <div className="flex items-center gap-4 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
          <span className="hidden sm:inline">day 68 · watching</span>
          <span className="text-err-n">02 open</span>
          <span className="text-ok-n">03 closed</span>
          <span className="chip chip-neutral !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0">
            <span className="chip-dot" aria-hidden="true" />
            demo
          </span>
        </div>
      </div>

      {/* ------------------------------------------- the rail and the pane --
          desktop: a true left rail (the platform workspace grammar) with the
          pane beside it; mobile: the chip row above the pane */}
      <div className="lg:grid lg:grid-cols-[14.5rem_1fr]">
        <nav aria-label="The desk's stations" className="border-b border-white/10 bg-night lg:border-b-0 lg:border-r">
          <p className="hidden lg:block px-5 pt-3.5 pb-1 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
            the stations
          </p>
        <ul className="flex lg:flex-col overflow-x-auto lg:overflow-visible relative">
          <div
            aria-hidden="true"
            className="lg:hidden absolute right-0 top-0 bottom-0 w-8 pointer-events-none bg-gradient-to-l from-night to-transparent"
          />
          {STATIONS.map((s) => {
            const on = s.id === station;
            return (
              <li key={s.id} className="shrink-0 lg:shrink lg:border-b-0 lg:w-full">
                <button
                  type="button"
                  onClick={() => go(s.id)}
                  aria-current={on ? "true" : undefined}
                  className={`group flex items-center gap-3 px-4 sm:px-5 lg:py-3 py-3 lg:justify-start lg:border-l-2 transition-colors whitespace-nowrap lg:whitespace-normal lg:text-left ${
                    on
                      ? "border-acid-night bg-white/[0.06] text-cream"
                      : "border-transparent text-cream-3 hover:text-cream-2 hover:bg-white/[0.02]"
                  }`}
                >
                  <span className={`font-mono text-[0.5625rem] tracking-[0.14em] ${on ? "text-acid-night" : ""}`}>
                    {s.n}
                  </span>
                  <span className={`font-mono ${on ? "text-[0.8125rem]" : "text-[0.75rem]"} tracking-[0.06em]`}>{s.label}</span>
                </button>
              </li>
            );
          })}
          </ul>
        </nav>

        {/* the station pane — each station mounts when called; the note
            beneath the rail announces the switch (the log filter's aria grammar) */}
        <div className="bg-night-2">
          <p className="sr-only" aria-live="polite">
            {active.n} — {active.label}: {active.title}
          </p>
          <div className="px-4 sm:px-6 lg:px-8 py-8 lg:py-10">
            <div className="mb-6 lg:mb-8">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2.5">
                {active.n} · {active.label}
              </p>
              <h2 className="text-[1.25rem] sm:text-[1.5rem] text-cream leading-[1.25]">{active.title}</h2>
            </div>
            <active.Station />
          </div>
        </div>
      </div>
    </div>
  );
}
