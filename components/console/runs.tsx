"use client";

/* ============================================================================
   runs.tsx — the run roster. The ledger's five runs as a working table: phase
   composition, findings filed, state — every row navigates into the run's
   own module. RUN_INDEX is derived (ledger + firstSeen stamps), nothing new.
   ========================================================================== */

import Link from "next/link";
import { RUN_INDEX } from "@/components/canon-console";
import { RUN_RECORD } from "@/components/canon";
import { ModuleHead, PhaseBar } from "@/components/console/blocks";
import { Glyph } from "@/components/fx/glyphs";

export function RunsRoster() {
  return (
    <div className="px-4 sm:px-6 lg:px-8 py-7">
      <ModuleHead
        kicker="the console · 02"
        title="The operations, night by night"
        sub={`${RUN_RECORD.candidates.tested} candidates tested · ${RUN_RECORD.candidates.reported} reported · ${RUN_RECORD.candidates.dropped} dropped, on record — every run is the engagement's own ledger row, walked in the nightly window at 06:00.`}
        actions={
          <Link href="/console/runs/run-061" className="btn btn-primary !py-2 !px-3.5 !text-[0.6875rem]">
            <Glyph name="terminal" size={13} /> replay the nightly
          </Link>
        }
      />

      <div className="border border-nline rounded-[3px] bg-night-2 overflow-hidden">
        <table className="cs-table">
          <thead>
            <tr>
              <th>run</th>
              <th className="hidden sm:table-cell">role</th>
              <th>phases</th>
              <th className="hidden md:table-cell">filed</th>
              <th className="hidden lg:table-cell">dropped</th>
              <th>when</th>
              <th>state</th>
            </tr>
          </thead>
          <tbody>
            {RUN_INDEX.map((r) => (
              <tr key={r.id}>
                <td>
                  <Link href={r.href} className="text-cream hover:underline underline-offset-4 decoration-nline-2">
                    {r.id}
                  </Link>
                </td>
                <td className="hidden sm:table-cell text-cream-3">{r.role}</td>
                <td>
                  <PhaseBar phases={r.phases} />
                </td>
                <td className="hidden md:table-cell">
                  {r.filed.length ? (
                    <span className="flex flex-wrap gap-1.5">
                      {r.filed.map((f) => (
                        <Link
                          key={f}
                          href={`/console/findings/${f.toLowerCase()}`}
                          className="chip chip-proof !py-0.5 !px-1.5 !text-[0.5625rem] hover:opacity-80"
                        >
                          {f}
                        </Link>
                      ))}
                    </span>
                  ) : (
                    <span className="text-cream-3">—</span>
                  )}
                </td>
                <td className="hidden lg:table-cell text-cream-3">{r.dropped.length ? r.dropped.join(" · ") : "—"}</td>
                <td className="text-cream-3">{r.whenDay}</td>
                <td>
                  <span className={`chip !py-0.5 !px-1.5 !text-[0.5625rem] ${r.state === "watching" ? "chip-high" : "chip-ok"}`}>
                    <span className="chip-dot" aria-hidden="true" />
                    {r.state}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="grid lg:grid-cols-3 gap-5 mt-5">
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the nightly, explained</p>
          <p className="font-mono text-[0.75rem] leading-[1.6] text-cream-3">
            After the first sweep files its report object, the watch begins: every night at 06:00 the same rules, the same ceiling, the full surface — retest replays included. Run 061 is last night&apos;s.
          </p>
        </div>
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the record, long-form</p>
          <p className="font-mono text-[0.75rem] leading-[1.6] text-cream-3">
            Run 041 has a reading register too — the map, the log, the candidates, the investigation, the filing — as one long page.
          </p>
          <Link href="/runs/run-041" className="inline-flex items-center gap-2 mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-2 hover:text-cream">
            read the run record <Glyph name="window" size={12} />
          </Link>
        </div>
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the safety model</p>
          <p className="font-mono text-[0.75rem] leading-[1.6] text-cream-3">
            Every line in every journal was scope-checked before it fired — the enforcement decisions, the denials and their rules, are part of the record in the operational core.
          </p>
          <Link href="/console/scope" className="inline-flex items-center gap-2 mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-2 hover:text-cream">
            the boundary <Glyph name="scope" size={12} />
          </Link>
        </div>
      </div>
    </div>
  );
}
