"use client";

/* PrReview 2.0 (chantier 129) — the merge gate, operable.
   The diff plus what a review actually feels like: the bot's line comment,
   the author's reply, the agent's answer with the finding link, the checks
   panel (tests · retest · gate), and the review pipeline as a SMIL-pulsing
   diagram. Merge stays held until the flaw is fixed.
   Illustrative; Meridian is a fictional target. */

import { Corners } from "@/components/fx/corners";
import { Arm, armStyle } from "@/components/fx/arm";

const CHECKS = [
  { name: "unit tests", note: "214 passed", state: "ok" },
  { name: "tenant-boundary retest", note: "finding 001 · replayed", state: "live" },
  { name: "harch gate", note: "merge held — flaw on line 42", state: "warn" },
] as const;

/* the review pipeline — five nodes, SMIL pulse travels the line */
function Pipeline() {
  const NODES = [
    { x: 20, label: "PR opened", note: "#491" },
    { x: 190, label: "Agent reads", note: "diff + context" },
    { x: 360, label: "Flaw proven", note: "session replay" },
    { x: 530, label: "Fix pushed", note: "line comment" },
    { x: 700, label: "Retest", note: "gate decides" },
  ] as const;
  return (
    <div className="mt-5">
      <svg viewBox="0 0 740 74" className="w-full h-auto" role="img" aria-label="Review pipeline: PR opened, agent reads the diff, flaw proven by session replay, fix pushed, retest decides the merge gate">
        <line x1="20" y1="26" x2="700" y2="26" stroke="var(--color-nline-2)" strokeWidth="1.2" />
        <line x1="20" y1="26" x2="700" y2="26" stroke="var(--color-acid-night)" strokeWidth="1.2" strokeDasharray="4 736">
          <animate attributeName="stroke-dashoffset" values="740;0" dur="5.2s" repeatCount="indefinite" />
        </line>
        {NODES.map((n, i) => (
          <g key={n.label}>
            <circle cx={n.x} cy="26" r="5.5" fill="var(--color-night-2)" stroke={i === 4 ? "var(--color-warn-n)" : "var(--color-acid-night)"} strokeWidth="1.4" />
            <circle cx={n.x} cy="26" r="5.5" fill="none" stroke={i === 4 ? "var(--color-warn-n)" : "var(--color-acid-night)"} strokeWidth="1">
              <animate attributeName="r" values="5.5;15" dur="2.6s" begin={`${i * 0.5}s`} repeatCount="indefinite" />
              <animate attributeName="opacity" values=".7;0" dur="2.6s" begin={`${i * 0.5}s`} repeatCount="indefinite" />
            </circle>
            <text x={n.x} y="12" textAnchor="middle" fontSize="9" fill="var(--color-cream-2)" fontFamily="var(--font-mono)">{n.label}</text>
            <text x={n.x} y="50" textAnchor="middle" fontSize="9" fill="var(--color-cream-3)" fontFamily="var(--font-mono)">{n.note}</text>
          </g>
        ))}
      </svg>
    </div>
  );
}

export function PrReview({ className = "", compact = false }: { className?: string; compact?: boolean }) {
  /* the compact cut — the walk window's edition: the header, the flaw on the
     line, the bot's word, the held gate. The full thread and pipeline live in
     the console cut below (and on the platform page). */
  if (compact) {
    return (
      <Arm className={className} threshold={0.25}>
        <div className="night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)]">
          <Corners />
          <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-nline bg-night">
            <p className="font-mono text-[0.6875rem] text-cream-2 truncate min-w-0">
              meridian/billing <span className="text-nline-2">›</span> <span className="text-cream">Add invoice PDF download</span>
              <span className="text-cream-3"> #491</span>
            </p>
            <span className="chip chip-high !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0">merge held</span>
          </div>
          <div className="font-mono text-[0.6875rem] leading-[2]">
            <p className="px-4 py-1.5 border-y border-nline bg-night text-cream-3 text-[0.625rem] tracking-[0.1em] uppercase">
              src/routes/invoices.ts
            </p>
            <p className="px-4 text-cream-3/60">
              <span className="inline-block w-7 text-right mr-3 select-none">41</span>
              <span className="text-cream-2">{"  "}const invoice = await db.invoice.findUnique({"{"})</span>
            </p>
            <p className="px-4 bg-err-n/10 text-err-n">
              <span className="inline-block w-7 text-right mr-3 select-none text-cream-3/60">42</span>
              <span>-   {"  "}where: {"{ id: req.params.id }"},{"}"}</span>
            </p>
            <p className="px-4 bg-ok-n/10 text-ok-n">
              <span className="inline-block w-7 text-right mr-3 select-none text-cream-3/60">42</span>
              <span>+   {"  "}where: {"{ id: req.params.id, orgId: req.org.id }"},{"}"}</span>
            </p>
          </div>
          <div className="px-4 py-3 border-t border-nline bg-night">
            <div className="flex items-center gap-2.5 px-3.5 py-2 border border-nline rounded-[3px] bg-night-2 border-b">
              <span className="w-4 h-4 rounded-[2px] bg-acid-night/20 border border-acid-night/50 grid place-items-center shrink-0" aria-hidden="true">
                <i className="w-1 h-1 rounded-full bg-acid-night" />
              </span>
              <span className="font-mono text-[0.625rem] text-cream-2 truncate">harch-agent <span className="text-cream-3">[bot] · on line 42</span></span>
              <span className="chip chip-high !text-[0.5625rem] !py-0 !px-1.5 shrink-0">high</span>
            </div>
            <p className="px-3.5 pt-2.5 text-[0.8125rem] text-cream-2 leading-relaxed">
              Any signed-in user can pull another tenant&apos;s invoice.
            </p>
          </div>
          <p className="px-4 pb-3 pt-1 flex items-center gap-2 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-warn-n">
            <i className="w-1.5 h-1.5 rounded-full bg-warn-n h-blink" aria-hidden="true" />
            gate: merge waits until the flaw is fixed
          </p>
        </div>
      </Arm>
    );
  }
  return (
    <Arm className={className} threshold={0.25}>
      <div className="night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)]">
        <Corners />
        {/* repo header */}
        <div className="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-nline bg-night">
          <p className="font-mono text-[0.6875rem] text-cream-2 truncate min-w-0">
            meridian/billing <span className="text-nline-2">›</span> <span className="text-cream">Add invoice PDF download</span>
            <span className="text-cream-3"> #491</span>
          </p>
          <span className="chip chip-high !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0">merge held</span>
        </div>

        {/* the diff */}
        <div className="font-mono text-[0.6875rem] leading-[2]">
          <p className="px-4 py-1.5 border-y border-nline bg-night text-cream-3 text-[0.625rem] tracking-[0.1em] uppercase">
            src/routes/invoices.ts
          </p>
          <p className="px-4 text-cream-3/60">
            <span className="inline-block w-7 text-right mr-3 select-none">40</span>
            <span className="text-cream-2">export async function getInvoicePdf(req, res) {"{"}</span>
          </p>
          <p className="px-4 text-cream-3/60">
            <span className="inline-block w-7 text-right mr-3 select-none">41</span>
            <span className="text-cream-2">{"  "}const invoice = await db.invoice.findUnique({"{"}</span>
          </p>
          <p className="px-4 bg-err-n/10 text-err-n">
            <span className="inline-block w-7 text-right mr-3 select-none text-cream-3/60">42</span>
            <span>-   {"  "}where: {"{ id: req.params.id }"},{"}"}</span>
          </p>
          <p className="px-4 bg-ok-n/10 text-ok-n">
            <span className="inline-block w-7 text-right mr-3 select-none text-cream-3/60">42</span>
            <span>+   {"  "}where: {"{ id: req.params.id, orgId: req.org.id }"},{"}"}</span>
          </p>
          <p className="px-4 text-cream-3/60">
            <span className="inline-block w-7 text-right mr-3 select-none">43</span>
            <span className="text-cream-2">{"  "})</span>
          </p>
        </div>

        {/* comment thread — agent, author, agent */}
        <div className="px-4 py-4 border-t border-nline bg-night flex flex-col gap-3">
          {/* bot line comment */}
          <div className="border border-nline rounded-[3px] bg-night-2 overflow-hidden arm-rise" style={armStyle(1)}>
            <div className="flex items-center gap-2.5 px-3.5 py-2 border-b border-nline bg-night">
              <span className="w-4 h-4 rounded-[2px] bg-acid-night/20 border border-acid-night/50 grid place-items-center shrink-0" aria-hidden="true">
                <i className="w-1 h-1 rounded-full bg-acid-night" />
              </span>
              <span className="font-mono text-[0.625rem] text-cream-2 truncate">harch-agent <span className="text-cream-3">[bot] · on line 42</span></span>
              <span className="chip chip-high !text-[0.5625rem] !py-0 !px-1.5 shrink-0">high</span>
            </div>
            <div className="px-3.5 py-3">
              <p className="text-[0.8125rem] text-cream-2 leading-relaxed">
                The invoice is looked up by <span className="code-inline">id</span> alone, so any signed-in
                user can download another tenant&apos;s invoice. Reproduced from a clean session —
                two sessions, one invoice, <span className="code-inline">200 OK</span> for the wrong tenant.
              </p>
              <div className="mt-3 flex flex-wrap gap-2">
                <span className="btn btn-primary !text-[0.5625rem] !py-1.5 !px-2.5 !gap-1.5 pointer-events-none">Commit suggestion</span>
                <span className="btn btn-ghost !text-[0.5625rem] !py-1.5 !px-2.5 !gap-1.5 pointer-events-none">Add to batch</span>
              </div>
            </div>
          </div>

          {/* author reply */}
          <div className="border border-nline rounded-[3px] bg-night-2 overflow-hidden arm-rise" style={armStyle(2)}>
            <div className="flex items-center gap-2.5 px-3.5 py-2 border-b border-nline bg-night">
              <span className="w-4 h-4 rounded-full bg-cream-3/20 border border-nline-2 grid place-items-center shrink-0 font-mono text-[0.5625rem] text-cream-2" aria-hidden="true">d</span>
              <span className="font-mono text-[0.625rem] text-cream-2 truncate">dana <span className="text-cream-3">· author · 4h ago</span></span>
            </div>
            <div className="px-3.5 py-3">
              <p className="text-[0.8125rem] text-cream-2 leading-relaxed">
                Pushed the orgId guard. How do I know the retest actually replays the attack?
              </p>
            </div>
          </div>

          {/* agent answer */}
          <div className="border border-acid-night/40 rounded-[3px] bg-acid-night/[0.04] overflow-hidden arm-rise" style={armStyle(3)}>
            <div className="flex items-center gap-2.5 px-3.5 py-2 border-b border-nline bg-night">
              <span className="w-4 h-4 rounded-[2px] bg-acid-night/20 border border-acid-night/50 grid place-items-center shrink-0" aria-hidden="true">
                <i className="w-1 h-1 rounded-full bg-acid-night" />
              </span>
              <span className="font-mono text-[0.625rem] text-cream-2 truncate">harch-agent <span className="text-cream-3">[bot] · now</span></span>
            </div>
            <div className="px-3.5 py-3">
              <p className="text-[0.8125rem] text-cream-2 leading-relaxed">
                The retest signs in as two tenants and requests the same invoice both ways.
                It passes only when the owner reads <span className="code-inline">200</span> and the stranger reads{" "}
                <span className="code-inline">403</span> — the same proof that opened the finding, replayed.
              </p>
              <p className="mt-2.5 font-mono text-[0.5625rem] text-acid-night">
                → evidence linked: finding 001 · run 041 · retest 03
              </p>
            </div>
          </div>
        </div>

        {/* checks panel */}
        <div className="px-4 pb-4">
          <div className="border border-nline rounded-[3px] overflow-hidden font-mono text-[0.625rem]">
            {CHECKS.map((c, i) => (
              <div key={c.name} className={`flex items-center gap-2.5 px-3 py-2 ${i > 0 ? "border-t border-nline" : ""} bg-night-2`}>
                <span className={`w-1.5 h-1.5 rounded-full shrink-0 ${
                  c.state === "ok" ? "bg-ok-n" : c.state === "live" ? "bg-acid-night h-blink" : "bg-warn-n"
                }`} />
                <span className="text-cream-2 min-w-0 flex-1 truncate">{c.name}</span>
                <span className={`shrink-0 ${c.state === "warn" ? "text-warn-n" : "text-cream-3"}`}>{c.note}</span>
              </div>
            ))}
          </div>
          <p className="mt-3 flex items-center gap-2 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-warn-n">
            <i className="w-1.5 h-1.5 rounded-full bg-warn-n h-blink" aria-hidden="true" />
            gate: merge waits until the flaw is fixed — then the retest flips it
          </p>
        </div>

        {/* the pipeline */}
        <div className="px-4 pb-4 pt-1 border-t border-nline bg-night">
          <Pipeline />
        </div>

        <p className="px-4 pb-3 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3/70">
          Illustrative — Meridian is a fictional target
        </p>
      </div>
    </Arm>
  );
}
