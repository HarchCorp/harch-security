"use client";

/* ============================================================================
   run-detail.tsx — one run as a workspace module. The journal player is the
   console's flagship interaction; the panes around it are the run's own
   facts (candidates, filing, operators), derived from the canon.
   ========================================================================== */

import Link from "next/link";
import { RUN_DETAILS, RUN_INDEX } from "@/components/canon-console";
import { RUN_RECORD, CANDIDATE_LEDGER } from "@/components/canon";
import { JournalPlayer } from "@/components/console/journal";
import { ModuleHead, PhaseBar } from "@/components/console/blocks";
import { Glyph } from "@/components/fx/glyphs";

const LINKS: Record<string, { label: string; href: string; note: string }[]> = {
  "run-041": [
    { label: "the run record — long form", href: "/runs/run-041", note: "the reading register: the map, the investigation, the filing" },
    { label: "the filing — five findings", href: "/console/findings", note: "F-001 · F-003 · F-004 · F-005, the objects this run put on the record" },
    { label: "the scope that held it", href: "/console/scope", note: "214 endpoints · 60/min · the written boundary" },
  ],
  "run-052": [
    { label: "F-002 — the exports bucket", href: "/console/findings/f-002", note: "critical 9.1 · public-read policy · fix awaited, retest armed" },
    { label: "the cloud path it walked", href: "/console/scope", note: "03 accounts, read-only role — write never requested" },
  ],
  "run-061": [
    { label: "the retest state — F-001", href: "/console/findings/f-001", note: "replayed last night: 200 where 403 held · 21 days open" },
    { label: "the customer's view of this run", href: "/desk#follow", note: "watch, not steer — the desk's follow station" },
  ],
  "run-044": [
    { label: "the evidence store", href: "/console/evidence", note: "why C-017 never became a finding — no reproduction, no pair" },
  ],
  "run-047": [
    { label: "the boundary object", href: "/console/scope", note: "the staging exclusion that stopped this probe" },
  ],
};

export function RunDetail({ id }: { id: string }) {
  const d = RUN_DETAILS[id];
  const row = RUN_INDEX.find((r) => r.href.endsWith(id)) ?? RUN_INDEX[0];
  const links = LINKS[id] ?? [];
  return (
    <div className="px-4 sm:px-6 lg:px-8 py-7">
      <ModuleHead
        kicker={`the console · runs / ${id.replace("run-", "run ")}`}
        title={d.headline}
        sub={`${row.role} — ${row.event}`}
        actions={
          <Link href="/console/runs" className="btn btn-ghost !py-2 !px-3.5 !text-[0.6875rem] !border-nline-2">
            <Glyph name="route" size={13} /> all runs
          </Link>
        }
      />

      {/* ------------------------------------------------------------- the head -- */}
      <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-3 mb-5 cs-stagger">
        {[
          { l: "state", v: row.state, tone: row.state === "watching" ? "err" : "ok" },
          { l: "requests", v: d.requests },
          { l: "duration", v: d.duration },
          { l: "phases", v: <PhaseBar phases={row.phases} /> },
        ].map((t, i) => (
          <div key={t.l} style={{ ["--si" as string]: String(i) }}>
            <div className="cs-tile h-full">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">{t.l}</p>
              <p className={`font-mono text-[0.875rem] tabular-nums ${t.tone === "err" ? "text-err-n" : t.tone === "ok" ? "text-ok-n" : "text-cream"}`}>{t.v}</p>
            </div>
          </div>
        ))}
      </div>

      {/* --------------------------------------------------------- the journal -- */}
      <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the journal — replayed, row by row</p>
      <JournalPlayer runId={id} lines={d.lines} requests={d.requests} />

      {/* ---------------------------------------- run-041's own record panes ---- */}
      {id === "run-041" ? (
        <div className="grid lg:grid-cols-2 gap-5 mt-5">
          <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
            <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">
              the operators — {RUN_RECORD.operators.map((o) => o.name).join(" · ")}
            </p>
            <ul className="space-y-2">
              {RUN_RECORD.operators.map((o) => (
                <li key={o.name} className="font-mono text-[0.7188rem] leading-[1.5] text-cream-2">
                  <Link href={`/console/agents?agent=${o.name}`} className="hover:underline underline-offset-4 decoration-nline-2">
                    {o.name}
                  </Link>
                  <span className="text-cream-3"> — {o.role}</span>
                </li>
              ))}
            </ul>
            <p className="mt-4 pt-3 border-t border-nline font-mono text-[0.625rem] leading-[1.5] text-cream-3">
              plus the four harness roles — {RUN_RECORD.roles.map((r) => r.name).join(" · ")} — the roster carries all six.
            </p>
          </div>
          <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
            <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">
              the candidates — {RUN_RECORD.candidates.tested} tested · {RUN_RECORD.candidates.reported} reported · {RUN_RECORD.candidates.dropped} dropped
            </p>
            <ul className="space-y-2.5">
              {CANDIDATE_LEDGER.map((c) => (
                <li key={c.id} className="font-mono text-[0.7188rem] leading-[1.5]">
                  <span className="text-cream-2">{c.id} — {c.title}</span>
                  <p className="text-[0.625rem] text-cream-3 mt-0.5">{c.why}</p>
                </li>
              ))}
            </ul>
            <p className="mt-3 pt-3 border-t border-nline font-mono text-[0.625rem] leading-[1.5] text-cream-3">
              the dead ends are part of the record — a finding that survives the clean-session replay earns a file; these did not.
            </p>
          </div>
        </div>
      ) : null}

      {/* ------------------------------------------------------- the cross-links */}
      <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5 mt-5">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">where this run connects</p>
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-3">
          {links.map((l) => (
            <Link key={l.href + l.label} href={l.href} className="group border border-nline rounded-[3px] p-3.5 hover:border-nline-2 transition-colors">
              <p className="font-mono text-[0.7188rem] text-cream-2 group-hover:text-cream transition-colors">{l.label}</p>
              <p className="font-mono text-[0.625rem] text-cream-3 mt-1.5 leading-[1.5]">{l.note}</p>
            </Link>
          ))}
        </div>
      </div>
    </div>
  );
}
