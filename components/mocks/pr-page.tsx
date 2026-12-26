"use client";

/* PrPage (chantier 137) — the code-review hero window, rebuilt at the
   reference's own grammar: the full pull-request page as a light
   replica — browser chrome, repo tab row, PR header with the Open pill
   and the merge line, the Files-changed tab row with diff stats, the
   file tree rail, and the unified diff carrying the flaw with the
   agent's inline comment anchored to its line. All illustrative;
   Meridian is a fictional target. Light-surface tokens throughout;
   ok/err appear only as the diff's own semantic colors. */

import { Arm, armStyle } from "@/components/fx/arm";

const TREE = [
  { name: "src", depth: 0, open: true },
  { name: "routes", depth: 1, open: true },
  { name: "invoices.ts", depth: 2, active: true, stat: "+6 −0" },
  { name: "invoices.test.ts", depth: 2, stat: "+12 −0" },
  { name: "middleware", depth: 1, open: false },
  { name: "package.json", depth: 0, stat: "+1 −0" },
] as const;

const DIFF: { t: "ctx" | "add" | "hunk"; a?: number; b?: number; text: string; flaw?: boolean }[] = [
  { t: "ctx", a: 1, b: 1, text: "import { Router } from \"express\";" },
  { t: "ctx", a: 2, b: 2, text: "import { db } from \"../db\"" },
  { t: "hunk", text: "@@ -0,0 +1,6 @@ export async function getInvoicePdf" },
  { t: "add", b: 3, text: "export async function getInvoicePdf(req, res) {" },
  { t: "add", b: 4, text: "  const invoice = await db.invoice.findUnique({" },
  { t: "add", b: 5, text: "    where: { id: req.params.id },", flaw: true },
  { t: "add", b: 6, text: "  })" },
  { t: "add", b: 7, text: "  if (!invoice) return res.status(404).end()" },
  { t: "add", b: 8, text: "  res.pdf(await render(invoice))" },
];

export function PrPage({ className = "" }: { className?: string }) {
  return (
    <Arm className={className} threshold={0.2}>
      <div className="relative rounded-[6px] border border-hairline bg-white overflow-hidden shadow-[0_28px_60px_-30px_rgba(16,16,20,0.35)] text-ink">
        {/* browser chrome — the reference's top bar: mark, breadcrumb,
            search, the right icon cluster and the avatar chip */}
        <div className="flex items-center gap-3 px-4 h-10 border-b border-hairline bg-paper-2/60">
          <span className="grid place-items-center w-5 h-5" aria-hidden="true">
            <svg width="14" height="14" viewBox="0 0 14 14" fill="none">
              <rect x="1" y="1" width="4.5" height="4.5" fill="#101014" />
              <rect x="8.5" y="1" width="4.5" height="4.5" fill="#101014" fillOpacity=".45" />
              <rect x="1" y="8.5" width="4.5" height="4.5" fill="#101014" fillOpacity=".75" />
              <rect x="8.5" y="8.5" width="4.5" height="4.5" fill="#101014" fillOpacity=".45" />
            </svg>
          </span>
          <p className="font-mono text-[0.6875rem] text-ink-2 truncate min-w-0">
            <span className="text-ink font-medium">meridian</span>
            <span className="text-ink-3"> / </span>
            <span className="text-ink font-medium">billing</span>
          </p>
          <div className="ml-auto hidden sm:flex items-center gap-2.5">
            <span className="flex items-center gap-1.5 border border-hairline rounded-[3px] px-2 py-[3px] font-mono text-[0.5625rem] text-ink-3 w-[110px]">
              <svg width="8" height="8" viewBox="0 0 12 12" fill="none" aria-hidden="true"><circle cx="5" cy="5" r="3.4" stroke="currentColor" strokeWidth="1.3" /><path d="M7.6 7.6 10.4 10.4" stroke="currentColor" strokeWidth="1.3" /></svg>
              Type / to search
            </span>
            <span className="w-4 h-4 grid place-items-center rounded-[2px] border border-hairline font-mono text-[0.5625rem] text-ink-2" aria-hidden="true">d</span>
          </div>
        </div>

        {/* repo tab row — the reference's repository navigation */}
        <div className="flex items-center gap-5 px-4 border-b border-hairline overflow-x-auto no-scrollbar">
          {[
            ["Code", ""],
            ["Issues", "12"],
            ["Pull requests", "3"],
            ["Actions", ""],
            ["Security", "2"],
            ["Insights", ""],
          ].map(([label, n]) => {
            const active = label === "Pull requests";
            return (
              <span
                key={label}
                className={`relative shrink-0 py-2.5 font-mono text-[0.625rem] tracking-[0.04em] ${
                  active ? "text-ink font-medium" : "text-ink-3"
                }`}
              >
                {label}
                {n && <span className="ml-1.5 text-[0.5625rem] bg-paper-3 rounded-full px-1.5 py-px text-ink-2">{n}</span>}
                {active && <span className="absolute left-0 right-0 -bottom-px h-[2px] bg-ink" aria-hidden="true" />}
              </span>
            );
          })}
        </div>

        {/* PR header — the title, the Open pill, the merge line */}
        <div className="px-4 pt-4 pb-3 border-b border-hairline bg-paper/40">
          <div className="flex flex-wrap items-center gap-x-3 gap-y-1">
            <p className="text-[1rem] font-medium text-ink min-w-0 truncate">
              Add invoice PDF download
              <span className="ml-1.5 font-normal text-ink-3">#491</span>
            </p>
            <span className="chip chip-high !text-[0.5625rem] !py-0.5 !px-2 shrink-0">merge held</span>
          </div>
          <div className="mt-2.5 flex flex-wrap items-center gap-x-2 gap-y-1.5 font-mono text-[0.625rem] text-ink-3">
            <span className="flex items-center gap-1 border border-ok/40 rounded-full px-2 py-[2px] text-ok">
              <span className="w-[6px] h-[6px] rounded-full bg-ok inline-block" aria-hidden="true" />
              Open
            </span>
            <span className="flex items-center gap-1.5">
              <span className="w-[15px] h-[15px] rounded-[3px] border border-hairline-2 bg-paper-3 grid place-items-center" aria-hidden="true">
                <svg width="8" height="8" viewBox="0 0 12 12" fill="none"><rect x="2" y="5" width="8" height="6.5" rx="1" stroke="#101014" strokeWidth="1.2" /><path d="M4 5V3.8a2 2 0 1 1 4 0V5" stroke="#101014" strokeWidth="1.2" /></svg>
              </span>
              <span className="text-ink-2">harch-agent</span>
              <span className="bg-paper-3 rounded-[2px] px-1 py-px text-[0.5625rem] text-ink-2">bot</span>
            </span>
            <span>wants to merge 1 commit into</span>
            <span className="border border-hairline-2 rounded-[3px] px-1.5 py-[1px] text-ink-2">main</span>
            <span>from</span>
            <span className="border border-hairline-2 rounded-[3px] px-1.5 py-[1px] text-ink-2">harch/review-491</span>
          </div>
        </div>

        {/* the tab row — Conversation … Files changed (active) + the diff
            stats and the review button, exactly the reference's strip */}
        <div className="flex items-center gap-4 px-4 border-b border-hairline overflow-x-auto no-scrollbar">
          {[
            ["Conversation", "3"],
            ["Commits", "1"],
            ["Checks", "4"],
            ["Files changed", "2"],
          ].map(([label, n]) => {
            const active = label === "Files changed";
            return (
              <span key={label} className={`relative shrink-0 py-2 font-mono text-[0.625rem] ${active ? "text-ink font-medium border-b-[2px] border-ink -mb-px" : "text-ink-3"}`}>
                {label} <span className="text-ink-3">{n}</span>
              </span>
            );
          })}
          <span className="ml-auto hidden md:flex items-center gap-2 font-mono text-[0.625rem] shrink-0">
            <span className="text-ok">+19</span>
            <span className="text-err">−0</span>
            <span className="btn btn-primary !text-[0.5625rem] !py-1.5 !px-2.5 pointer-events-none">Review changes</span>
          </span>
        </div>

        {/* the diff area — file tree rail + the unified diff with the
            agent's inline comment anchored to the flaw line */}
        <div className="grid grid-cols-[minmax(0,1fr)] sm:grid-cols-[168px_minmax(0,1fr)]">
          <div className="hidden sm:block border-r border-hairline px-3 py-3 font-mono text-[0.5625rem] leading-[2.1] text-ink-3">
            <p className="mb-1.5 text-ink-2">All commits ⌄</p>
            <p className="border border-hairline rounded-[3px] px-1.5 py-[3px] mb-2 text-ink-3">Filter files</p>
            {TREE.map((f) => (
              <p
                key={f.name}
                className={`flex items-center justify-between gap-2 truncate ${
                  "active" in f && (f as { active?: boolean }).active
                    ? "bg-paper-2 border-l-2 border-l-ink pl-1.5 text-ink font-medium"
                    : "pl-1.5"
                }`}
                style={{ paddingLeft: `${("depth" in f ? f.depth : 0) * 10 + 6}px` }}
              >
                <span className="truncate">{f.name}</span>
                {"stat" in f && <span className="shrink-0"><span className="text-ok">+{f.stat?.split(" ")[0]?.slice(1)}</span></span>}
              </p>
            ))}
          </div>

          <div className="min-w-0">
            {/* file header */}
            <div className="flex items-center gap-2.5 px-3 py-2 border-b border-hairline bg-paper-2/50 font-mono text-[0.5625rem] text-ink-2">
              <span aria-hidden="true">▾</span>
              <span className="truncate">src/routes/invoices.ts</span>
              <span className="ml-auto shrink-0 flex gap-1.5">
                <span className="text-ok">+6</span>
                <span className="text-ink-3">−0</span>
              </span>
              <span className="w-3.5 h-3.5 border border-hairline-2 rounded-[2px]" aria-hidden="true" />
            </div>

            {/* the unified diff */}
            <div className="font-mono text-[0.625rem] leading-[1.9]">
              {DIFF.map((l, i) => {
                if (l.t === "hunk") {
                  return (
                    <p key={i} className="px-3 bg-paper-2/70 text-ink-3 text-[0.5625rem] tracking-wide">
                      {l.text}
                    </p>
                  );
                }
                const added = l.t === "add";
                const flaw = l.flaw === true;
                return (
                  <p key={i} className={`flex px-3 ${added ? "bg-ok/8 text-ok" : "text-ink-2"}`}>
                    <span className="w-6 shrink-0 select-none text-right pr-2 text-ink-3/70">{l.a ?? ""}</span>
                    <span className="w-6 shrink-0 select-none pr-2 text-ink-3/70">{l.b ?? ""}</span>
                    <span className="w-3 shrink-0 select-none" aria-hidden="true">{added ? "+" : " "}</span>
                    <span className={`min-w-0 ${flaw ? "font-medium" : ""} truncate`}>{l.text}</span>
                  </p>
                );
              })}
            </div>

            {/* the inline agent comment — anchored under the flaw line,
                the reference's inline comment grammar */}
            <div className="px-3 sm:px-8 py-3 border-t border-hairline bg-paper/60 arm-rise" style={armStyle(1)}>
              <div className="border border-hairline rounded-[4px] bg-white overflow-hidden shadow-[0_10px_28px_-18px_rgba(16,16,20,0.4)]">
                <div className="flex items-center gap-2.5 px-3 py-2 border-b border-hairline bg-paper-2/50">
                  <span className="w-4 h-4 rounded-[3px] bg-ink grid place-items-center shrink-0" aria-hidden="true">
                    <svg width="9" height="9" viewBox="0 0 12 12" fill="none"><rect x="2" y="5" width="8" height="6.5" rx="1" stroke="#fff" strokeWidth="1.2" /><path d="M4 5V3.8a2 2 0 1 1 4 0V5" stroke="#fff" strokeWidth="1.2" /></svg>
                  </span>
                  <span className="font-mono text-[0.625rem] text-ink truncate">
                    harch-agent <span className="bg-paper-3 rounded-[2px] px-1 text-[0.5625rem] text-ink-2">bot</span>
                    <span className="text-ink-3"> · on line 5</span>
                  </span>
                  <span className="chip chip-high !text-[0.5625rem] !py-0 !px-1.5 shrink-0">high</span>
                </div>
                <div className="px-3 py-2.5">
                  <p className="text-[0.75rem] text-ink-2 leading-relaxed">
                    The invoice is looked up by <span className="code-inline">id</span> alone — any
                    signed-in user can read another tenant&apos;s invoice. Reproduced from a clean
                    session: two sessions, one invoice, <span className="code-inline">200 OK</span>{" "}
                    for the wrong tenant.
                  </p>
                  <div className="mt-2.5 flex flex-wrap gap-2">
                    <span className="btn btn-primary !text-[0.5625rem] !py-1.5 !px-2.5 pointer-events-none">Commit suggestion</span>
                    <span className="btn btn-ghost !text-[0.5625rem] !py-1.5 !px-2.5 pointer-events-none">Open the finding</span>
                  </div>
                </div>
              </div>
            </div>

            {/* checks summary strip — the gate that waits */}
            <div className="px-3 py-2.5 border-t border-hairline flex flex-wrap items-center gap-x-4 gap-y-1 font-mono text-[0.5625rem] text-ink-3">
              <span className="flex items-center gap-1.5">
                <span className="w-[6px] h-[6px] rounded-full bg-ok inline-block" aria-hidden="true" />
                unit tests — 214 passed
              </span>
              <span className="flex items-center gap-1.5">
                <span className="w-[6px] h-[6px] rounded-full bg-warn inline-block" aria-hidden="true" />
                tenant retest — replaying
              </span>
              <span className="flex items-center gap-1.5">
                <span className="w-[6px] h-[6px] rounded-full bg-err inline-block" aria-hidden="true" />
                harch gate — merge held
              </span>
            </div>
          </div>
        </div>
      </div>
    </Arm>
  );
}
