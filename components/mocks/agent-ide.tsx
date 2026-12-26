"use client";

/* AgentIde (chantier 129) — the MCP conversation, sequenced.
   A generic editor window (no third-party chrome): file tree, the code pane
   with the fix diff, and the agent panel where the tool calls check off in
   order — list findings, pull the proof, edit the line, run the tests, open
   the draft PR. The sequence plays when scrolled into view and rests.
   Status stays honest: the MCP surface is in the lab. */

import { Arm, armStyle } from "@/components/fx/arm";
import { Corners } from "@/components/fx/corners";

const CALLS = [
  { tool: "list_findings", args: "{ severity: high }", out: "02 open · checkout-web" },
  { tool: "get_finding", args: "{ id: 001 }", out: "IDOR orders · proof of concept attached" },
  { tool: "edit", args: "src/api/orders.ts:41", out: "+4 −1 · scope lookup by orgId" },
  { tool: "run_tests", args: "tenant suite", out: "14 passed · the boundary holds" },
  { tool: "draft_pr", args: "meridian/checkout", out: "opened · retest attached to the PR" },
] as const;

const TREE = [
  "src/",
  "  api/",
  "    orders.ts",
  "    invoices.ts",
  "  auth/",
  "    session.ts",
  "tests/",
  "  tenant.spec.ts",
] as const;

export function AgentIde({ className = "" }: { className?: string }) {
  return (
    <Arm className={className} threshold={0.25} step={190}>
      <div className="night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)]">
        <Corners />
        {/* chrome */}
        <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-nline bg-night">
          <p className="font-mono text-[0.6875rem] text-cream-2 truncate">
            <span className="text-cream-3">editor —</span> meridian/checkout
            <span className="text-cream-3"> · mcp: harch</span>
          </p>
          <span className="chip chip-neutral !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0 !gap-1">
            <i className="w-1 h-1 rounded-full bg-acid-night h-blink" aria-hidden="true" /> in the lab
          </span>
        </div>

        <div className="grid md:grid-cols-[150px_1fr_1.05fr]">
          {/* file tree */}
          <div className="hidden md:block border-r border-nline bg-night px-3 py-3 font-mono text-[0.5625rem] leading-[2.1] text-cream-3/80">
            {TREE.map((t) => (
              <p key={t} className={`truncate ${t.trim().startsWith("orders") ? "text-cream" : ""}`}>{t}</p>
            ))}
          </div>

          {/* code pane with the fix diff */}
          <div className="border-r border-nline font-mono text-[0.625rem] leading-[2] min-w-0">
            <p className="px-3 py-1.5 border-b border-nline bg-night text-cream-3 text-[0.5625rem] tracking-[0.1em] uppercase truncate">
              src/api/orders.ts
            </p>
            <p className="px-3 text-cream-3/60">
              <span className="inline-block w-6 text-right mr-2.5 select-none">39</span>
              <span className="text-cream-2">async function getOrder(req, res) {"{"}</span>
            </p>
            <p className="px-3 text-cream-3/60">
              <span className="inline-block w-6 text-right mr-2.5 select-none">40</span>
              <span className="text-cream-2">{"  "}const id = req.params.id</span>
            </p>
            <p className="px-3 bg-err-n/10 text-err-n">
              <span className="inline-block w-6 text-right mr-2.5 select-none text-cream-3/60">41</span>
              <span>- db.order.findUnique({"{"} where: {"{ id: req.params.id }"} {"}"})</span>
            </p>
            <p className="px-3 bg-ok-n/10 text-ok-n">
              <span className="inline-block w-6 text-right mr-2.5 select-none text-cream-3/60">41</span>
              <span>+ db.order.findFirst({"{"}</span>
            </p>
            <p className="px-3 bg-ok-n/10 text-ok-n">
              <span className="inline-block w-6 text-right mr-2.5 select-none">42</span>
              <span>+   {"  "}where: {"{ id: req.params.id, orgId: req.org.id }"},{"}"})</span>
            </p>
            <p className="px-3 text-cream-3/60">
              <span className="inline-block w-6 text-right mr-2.5 select-none">43</span>
              <span className="text-cream-2">{"  "})</span>
            </p>
            <p className="mt-2 px-3 py-2 border-t border-nline bg-night font-mono text-[0.5625rem] text-cream-3">
              the fix lands where the flaw was written — same file, same line
            </p>
          </div>

          {/* agent panel — the sequenced tool calls */}
          <div className="min-w-0 bg-night-2">
            <p className="px-3.5 py-2 border-b border-nline bg-night font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">
              agent — fix finding 001
            </p>
            <div className="flex flex-col gap-px">
              {CALLS.map((c, i) => (
                <div key={c.tool} className="arm-settle px-3.5 py-2.5 bg-night-2" style={{ ...armStyle(i + 1), "--afrom": "12px" } as React.CSSProperties}>
                  <p className="flex items-center gap-2 font-mono text-[0.625rem]">
                    <i className="w-1.5 h-1.5 rounded-[1px] bg-acid-night shrink-0 arm-lit" style={armStyle(i + 2)} aria-hidden="true" />
                    <span className="text-cream-2 truncate">{c.tool}</span>
                    <span className="text-cream-3/70 truncate hidden sm:inline">{c.args}</span>
                  </p>
                  <p className="mt-1 pl-3.5 font-mono text-[0.5625rem] text-cream-3 truncate">{c.out}</p>
                </div>
              ))}
              <div className="px-3.5 py-3 arm-lit" style={armStyle(7)}>
                <p className="text-[0.75rem] text-cream-2 leading-relaxed">
                  The proof runs as a test before the PR opens — the draft only lands when the stranger
                  reads <span className="code-inline">403</span>.
                </p>
                <div className="mt-2.5 flex gap-2">
                  <span className="btn btn-primary !text-[0.5625rem] !py-1.5 !px-2.5 pointer-events-none">Open the draft PR</span>
                  <span className="btn btn-ghost !text-[0.5625rem] !py-1.5 !px-2.5 pointer-events-none !text-cream">Copy the run</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <p className="px-4 py-2.5 border-t border-nline bg-night font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3/70">
          Illustrative — the MCP surface as designed; Meridian is a fictional target
        </p>
      </div>
    </Arm>
  );
}
