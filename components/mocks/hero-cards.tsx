"use client";

import { Arm, armStyle } from "@/components/fx/arm";

/* ============================================================================
   hero-cards (chantier 137) — the solutions subpages' fold visuals, built
   at the reference's own hero grammar: a white framed card with a mono
   header pair (label left, caption right), real content in the middle, a
   status line, and a quiet footer caption. One distinct card per page —
   the cadence diagram for startups, the proof ledger for security teams,
   the line comment for engineers, the estate map for enterprise. All
   illustrative; Meridian is a fictional target. The cadence diagram is
   a design target, honestly labeled.
   ========================================================================== */

function CardShell({
  label,
  caption,
  children,
  foot,
}: {
  label: string;
  caption: string;
  children: React.ReactNode;
  foot: string;
}) {
  return (
    <div className="rounded-[6px] border border-hairline-2 bg-white overflow-hidden text-ink shadow-[var(--sh-card)]">
      <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-hairline">
        <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-ink">{label}</p>
        <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3">{caption}</p>
      </div>
      <div className="px-4 py-4">{children}</div>
      <p className="px-4 py-2.5 border-t border-hairline bg-paper-2/60 font-mono text-[0.5625rem] tracking-[0.06em] text-ink-3">
        {foot}
      </p>
    </div>
  );
}

/* -- 01 · startups — the cadence diagram: one year, by week -- */

const MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"];

function WeekStrip({ fill }: { fill: "annual" | "continuous" }) {
  const weeks = Array.from({ length: 52 });
  return (
    <div className="flex items-end gap-[2px] h-[34px]" aria-hidden="true">
      {weeks.map((_, i) => {
        const lit = fill === "annual" ? i === 7 : true;
        return (
          <span
            key={i}
            className={`flex-1 w-[3px] rounded-[1px] ${lit ? (fill === "annual" ? "bg-ink" : "bg-ink-2") : "bg-paper-3"}`}
            style={{ height: lit ? (fill === "annual" ? "100%" : `${68 + ((i * 37) % 32)}%`) : "34%" }}
          />
        );
      })}
    </div>
  );
}

export function CadenceCard() {
  return (
    <Arm threshold={0.2}>
      <CardShell
        label="Testing cadence"
        caption="One year, by week"
        foot="The design target — coverage that follows deploys, not renewal dates."
      >
        <div className="flex flex-col gap-4">
          <div>
            <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-3 mb-1.5">Annual pentest</p>
            <WeekStrip fill="annual" />
          </div>
          <div>
            <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink mb-1.5">
              Harch on every deploy <span className="text-ink-3">· planned</span>
            </p>
            <WeekStrip fill="continuous" />
          </div>
          <p className="flex justify-between font-mono text-[0.5625rem] tracking-[0.06em] text-ink-3 select-none" aria-hidden="true">
            {MONTHS.map((m) => (
              <span key={m}>{m}</span>
            ))}
          </p>
          <div className="border-t border-hairline pt-3 flex items-center gap-2.5">
            <span className="chip chip-high !text-[0.5625rem] !py-0.5 !px-2">high · F-001</span>
            <span className="text-[0.75rem] text-ink-2">Came back on the latest run.</span>
          </div>
        </div>
      </CardShell>
    </Arm>
  );
}

/* -- 02 · security teams — the proof ledger card -- */

const ROWS = [
  { id: "F-001", name: "IDOR on orders", sev: 82, state: "came back" },
  { id: "F-002", name: "Exports bucket", sev: 91, state: "open" },
  { id: "F-003", name: "Invoice download", sev: 74, state: "fixed" },
  { id: "F-004", name: "Sign-in rate limit", sev: 65, state: "fixed" },
  { id: "F-005", name: "Verbose errors", sev: 31, state: "fixed" },
];

export function LedgerCard() {
  return (
    <Arm threshold={0.2}>
      <CardShell
        label="The finding queue"
        caption="Every row keeps its proof"
        foot="Prove it is the only bar that counts — history included."
      >
        <div className="flex flex-col">
          {ROWS.map((r, i) => (
            <div
              key={r.id}
              className={`grid grid-cols-[1fr_92px_84px] items-center gap-3 py-[9px] border-t ${i === 0 ? "border-hairline" : "border-hairline"} ${
                i === 0 ? "bg-paper-2/60 -mx-1.5 px-1.5 border-l-2 border-l-ink" : ""
              }`}
            >
              <p className="min-w-0">
                <span className={`block font-mono text-[0.625rem] ${i === 0 ? "text-ink font-medium" : "text-ink-2"}`}>
                  {r.id} · {r.name}
                </span>
              </p>
              <div className="h-[7px] bg-paper-3 border border-hairline overflow-hidden rounded-[1px]">
                <div
                  className="segbar segfill-segments h-full"
                  style={{ "--w": `${r.sev}%`, transitionDelay: `${i * 120}ms`, color: "var(--color-ink-2)" } as React.CSSProperties}
                />
              </div>
              <p className={`text-right font-mono text-[0.5625rem] uppercase ${i === 0 ? "text-ink" : "text-ink-3"}`}>{r.state}</p>
            </div>
          ))}
        </div>
      </CardShell>
    </Arm>
  );
}

/* -- 03 · engineering teams — the line comment card -- */

export function LineCommentCard() {
  return (
    <Arm threshold={0.2}>
      <CardShell
        label="On the line"
        caption="PR #491 · invoices.ts"
        foot="Findings arrive as reviewable objects — the line, the why, the diff."
      >
        <div className="font-mono text-[0.625rem] leading-[1.9]">
          <p className="px-3 bg-paper-2/70 text-ink-3 text-[0.5625rem]">@@ -0,0 +1,6 @@ getInvoicePdf</p>
          <p className="px-3 bg-ok/8 text-ok flex">
            <span className="w-5 pr-2 select-none text-ink-3/70">5</span>
            <span>+&nbsp;&nbsp;where: {"{ id: req.params.id }"},</span>
          </p>
          <p className="px-3 text-ink-3 flex">
            <span className="w-5 pr-2 select-none text-ink-3/70">6</span>
            <span>&nbsp;&nbsp;{"})"}</span>
          </p>
        </div>
        <div className="mt-3 border border-hairline rounded-[4px] bg-paper/40 overflow-hidden arm-rise" style={armStyle(1)}>
          <div className="flex items-center gap-2 px-3 py-1.5 border-b border-hairline bg-paper-2/50">
            <span className="w-3.5 h-3.5 rounded-[3px] bg-ink grid place-items-center shrink-0" aria-hidden="true">
              <svg width="8" height="8" viewBox="0 0 12 12" fill="none"><rect x="2" y="5" width="8" height="6.5" rx="1" stroke="#fff" strokeWidth="1.2" /><path d="M4 5V3.8a2 2 0 1 1 4 0V5" stroke="#fff" strokeWidth="1.2" /></svg>
            </span>
            <span className="font-mono text-[0.5625rem] text-ink truncate">harch-agent <span className="bg-paper-3 rounded-[2px] px-1 text-[0.5625rem] text-ink-2">bot</span> <span className="text-ink-3">· on line 5</span></span>
            <span className="chip chip-high !text-[0.5625rem] !py-0 !px-1.5 shrink-0">high</span>
          </div>
          <p className="px-3 py-2.5 text-[0.75rem] text-ink-2 leading-relaxed">
            Lookup by <span className="code-inline">id</span> alone — any signed-in user reads another
            tenant&apos;s invoice. Reproduced from a clean session.
          </p>
        </div>
      </CardShell>
    </Arm>
  );
}

/* -- 04 · enterprise — the estate map card -- */

const UNITS = [
  { name: "payments", reach: "2 tenants", hot: true },
  { name: "billing", reach: "3 hops", hot: true },
  { name: "identity", reach: "read-only", hot: false },
  { name: "exports", reach: "public bucket", hot: true },
  { name: "reports", reach: "1 hop", hot: false },
  { name: "mobile", reach: "no route", hot: false },
];

export function EstateCard() {
  return (
    <Arm threshold={0.2}>
      <CardShell
        label="The estate, redrawn"
        caption="Reach, verified hop by hop"
        foot="One picture for a hundred accounts — drawn by proof, not by PDF."
      >
        <div className="grid grid-cols-3 gap-2">
          {UNITS.map((u, i) => (
            <div
              key={u.name}
              className={`rounded-[3px] border px-2.5 py-3 ${
                u.hot ? "border-ink/40 bg-paper-2/70" : "border-hairline bg-paper/50"
              }`}
            >
              <span className={`block w-[6px] h-[6px] mb-2 ${u.hot ? "bg-ink" : "bg-hairline-2"}`} aria-hidden="true" />
              <p className={`font-mono text-[0.5625rem] ${u.hot ? "text-ink" : "text-ink-3"}`}>{u.name}</p>
              <p className="font-mono text-[0.5625rem] text-ink-3 mt-1 uppercase tracking-[0.06em]">{u.reach}</p>
              {u.hot && <p className="mt-1.5 font-mono text-[0.5625rem] text-ok">route verified</p>}
            </div>
          ))}
        </div>
        <p className="mt-3 font-mono text-[0.5625rem] text-ink-3">
          3 units reachable from outside · 2 verified multi-hop routes
        </p>
      </CardShell>
    </Arm>
  );
}
