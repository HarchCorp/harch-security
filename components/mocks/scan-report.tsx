"use client";

/* ScanReport 2.0 (chantier 129) — the source scan, operable.
   Report / Trace tabs: the report carries the delta ledger and the findings
   table; the trace shows the route→query path through the source with line
   numbers. A blame popover names the line that introduced the flaw — the
   file, the commit, the PR — exactly what the white-box run will cite.
   Illustrative; Meridian is a fictional target. */

import { useState } from "react";
import { Corners } from "@/components/fx/corners";
import { MockTabs, TabPanel } from "@/components/fx/mock-tabs";

const FINDINGS = [
  { title: "SQL built from the raw query string in order search", where: "src/search/orders.ts:88", state: "Came back", tone: "critical" },
  { title: "IDOR on /api/v1/orders/:id", where: "src/api/orders.ts:41", state: "New", tone: "high" },
  { title: "Verbose stack traces on unhandled errors", where: "middleware/error.ts:19", state: "New", tone: "neutral" },
] as const;

const TILES: [string, string, string][] = [
  ["New", "02", "text-ink"],
  ["Fixed", "00", "text-ink-3"],
  ["Still there", "01", "text-ink-2"],
  ["Came back", "01", "text-err"],
];

const TRACE_STEPS = [
  { file: "src/routes/orders.ts", line: 12, code: "router.get('/orders/:id', requireSession, getOrder)", note: "the route — session required, tenant not" },
  { file: "src/api/orders.ts", line: 41, code: "const order = await db.order.findUnique({ where: { id: req.params.id } })", note: "the flaw — lookup by id alone" },
  { file: "src/db/schema/order.ts", line: 9, code: "orgId String // tenant boundary lives in this column", note: "the boundary — present in the schema, never consulted" },
] as const;

export function ScanReport({ className = "" }: { className?: string }) {
  const [tab, setTab] = useState<"report" | "trace">("report");
  const [blame, setBlame] = useState(false);

  return (
    <div
      className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)] ${className}`}
      style={{
        "--sep": "var(--color-nline)",
        "--tab-dim": "var(--color-cream-3)",
        "--tab-lit": "var(--color-cream)",
        "--tab-accent": "var(--color-acid-night)",
      } as React.CSSProperties}
    >
      <Corners />
      {/* header */}
      <div className="flex flex-wrap items-center justify-between gap-3 px-4 py-2.5 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-2 truncate flex items-center gap-2">
          <span className="w-3.5 h-3.5 rounded-[2px] border border-nline-2 grid place-items-center shrink-0" aria-hidden="true">
            <i className="w-1.5 h-1.5 bg-cream-3" />
          </span>
          meridian/payments-api
          <span className="text-cream-3 border border-nline-2 rounded-[2px] px-1.5 py-px text-[0.5625rem]">main</span>
          <span className="chip chip-ok !text-[0.5625rem] !py-0.5 !px-1.5 !gap-1">
            <i className="w-1 h-1 rounded-full bg-ok-n" aria-hidden="true" /> completed · 28m
          </span>
        </p>
        <span className="font-mono text-[0.5625rem] text-cream-3 shrink-0 hidden sm:block">findable · 03</span>
      </div>

      {/* tabs */}
      <div className="px-2">
        <MockTabs
          tabs={[
            { id: "report", label: "Report", count: 3 },
            { id: "trace", label: "Trace" },
          ]}
          active={tab}
          onChange={(id) => setTab(id as "report" | "trace")}
          label="Scan surfaces"
        />
      </div>

      <div className="px-4 py-4 flex flex-col gap-4 min-h-[300px]">
        <TabPanel id="report" active={tab} className="flex flex-col gap-4">
          {/* confirmed line */}
          <div>
            <p className="font-display text-[1.0625rem] text-cream">
              03 confirmed <span className="text-cream-3 font-normal text-[0.8125rem]">— each traced through the source</span>
            </p>
            <div className="mt-2 flex items-center gap-3">
              <div className="flex h-[6px] rounded-[2px] overflow-hidden w-[140px] border border-nline">
                <span className="bg-err-n" style={{ flex: 1 }} />
                <span className="bg-warn-n" style={{ flex: 1 }} />
                <span className="bg-nline-2" style={{ flex: 1 }} />
              </div>
              <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">critical 01 · high 01 · medium 01</span>
            </div>
          </div>

          {/* delta tiles */}
          <div>
            <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">Since the last scan</p>
            <div className="grid grid-cols-4 gap-px border border-nline rounded-[3px] overflow-hidden bg-nline">
              {TILES.map(([label, value, tone]) => (
                <div key={label} className="bg-night-2 px-2.5 py-2.5">
                  <p className={`font-display font-medium text-[1.25rem] leading-none ${tone}`}>{value}</p>
                  <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 mt-1.5">{label}</p>
                </div>
              ))}
            </div>
          </div>

          {/* findings table — hover reveals the trace affordance */}
          <div className="border border-nline rounded-[3px] overflow-hidden">
            {FINDINGS.map((f, i) => (
              <div key={f.title} className={`group flex items-center justify-between gap-3 px-3 py-2.5 ${i > 0 ? "border-t border-nline" : ""} bg-night-2 hover:bg-night-3 transition-colors`}>
                <span className="min-w-0">
                  <span className="block font-mono text-[0.6875rem] text-cream truncate">{f.title}</span>
                  <span className="block font-mono text-[0.5625rem] text-cream-3 mt-0.5 truncate">{f.where}</span>
                </span>
                <span className="flex items-center gap-2 shrink-0">
                  <span className={`chip chip-${f.tone === "neutral" ? "neutral" : f.tone} !text-[0.5625rem] !py-0 !px-1.5`}>{f.state}</span>
                  <button
                    type="button"
                    onClick={() => {
                      setTab("trace");
                      setBlame(true);
                    }}
                    className="font-mono text-[0.5625rem] text-cream-3 group-hover:text-acid-night transition-colors"
                    aria-label={`Trace ${f.title} through the source`}
                  >
                    trace ›
                  </button>
                </span>
              </div>
            ))}
          </div>
          <p className="font-mono text-[0.5625rem] text-cream-3 leading-relaxed">
            Every candidate was replayed before it counted — traced from the route to the query that made it real.
          </p>
        </TabPanel>

        <TabPanel id="trace" active={tab} className="flex flex-col gap-3">
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
            IDOR on /api/v1/orders/:id — the path through the source
          </p>
          <div className="flex flex-col gap-2">
            {TRACE_STEPS.map((s, i) => (
              <div key={s.file} className={`border rounded-[3px] overflow-hidden ${i === 1 ? "border-err-n/40" : "border-nline"}`}>
                <div className={`flex items-center justify-between gap-2 px-3 py-1.5 ${i === 1 ? "bg-err-n/10" : "bg-night"}`}>
                  <p className="font-mono text-[0.5625rem] text-cream-2 truncate">{s.file}:{s.line}</p>
                  {i === 1 && (
                    <button
                      type="button"
                      onClick={() => setBlame((b) => !b)}
                      aria-expanded={blame}
                      className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-warn-n shrink-0 hover:text-cream transition-colors"
                    >
                      {blame ? "hide blame" : "who wrote this line? ▾"}
                    </button>
                  )}
                </div>
                <pre className="px-3 py-2 overflow-x-auto font-mono text-[0.625rem] text-cream-2 leading-relaxed bg-night-2">{s.code}</pre>
                <p className="px-3 py-1.5 font-mono text-[0.5625rem] text-cream-3 bg-night border-t border-nline">{s.note}</p>
              </div>
            ))}
          </div>

          {/* blame popover — the line's chain of custody */}
          {blame && (
            <div className="mpanel border border-nline rounded-[3px] overflow-hidden">
              <p className="px-3 py-1.5 bg-night border-b border-nline font-mono text-[0.5625rem] text-cream-2">
                src/api/orders.ts:41 <span className="text-cream-3">· last changed 34d ago</span>
              </p>
              {[
                ["Author", "A. Harchel (git blame) — commit 4f2e9c1"],
                ["Landed in", "PR #482 · “relax order lookup for support tooling”"],
                ["Reviewer", "unreviewed — merged by author"],
                ["Flag", "the orgId guard was dropped in this hunk"],
              ].map(([k, v], i) => (
                <p key={k} className={`flex gap-3 px-3 py-1.5 font-mono text-[0.5625rem] ${i > 0 ? "border-t border-nline" : ""} bg-night-2`}>
                  <span className="w-16 shrink-0 text-cream-3 uppercase tracking-[0.08em]">{k}</span>
                  <span className="text-cream-2">{v}</span>
                </p>
              ))}
            </div>
          )}
        </TabPanel>
      </div>
    </div>
  );
}
