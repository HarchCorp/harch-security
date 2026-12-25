"use client";

/* PrReview — a code-hosting style pull-request mock: file header, line-numbered
   diff, and a review comment left by the agent on the exact line, with the fix
   ready to commit. The merge-held banner explains the gate. Illustrative only;
   Meridian is a fictional target. */

import { Corners } from "@/components/fx/corners";

export function PrReview({ className = "" }: { className?: string }) {
  return (
    <div className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)] ${className}`}>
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

      {/* agent comment on the line */}
      <div className="px-4 py-3.5 border-t border-nline bg-night">
        <div className="border border-nline rounded-[3px] bg-night-2 overflow-hidden h-pop" style={{ "--d": "260ms" } as React.CSSProperties}>
          <div className="flex items-center gap-2.5 px-3.5 py-2 border-b border-nline bg-night">
            <span className="w-4 h-4 rounded-[2px] bg-acid-night/20 border border-acid-night/50 grid place-items-center shrink-0" aria-hidden="true">
              <i className="w-1 h-1 rounded-full bg-acid-night" />
            </span>
            <span className="font-mono text-[0.625rem] text-cream-2 truncate">harch-agent <span className="text-cream-3">[bot]</span></span>
            <span className="chip chip-high !text-[0.5rem] !py-0 !px-1.5 !gap-1 shrink-0">high · line 42</span>
          </div>
          <div className="px-3.5 py-3">
            <p className="text-[0.8125rem] text-cream-2 leading-relaxed">
              The invoice is looked up by <span className="code-inline">id</span> alone, so any signed-in
              user can download another tenant&apos;s invoice. Reproduced from a clean session.
            </p>
            <div className="mt-3 flex flex-wrap gap-2">
              <span className="btn btn-primary !text-[0.5625rem] !py-1.5 !px-2.5 !gap-1.5 pointer-events-none">Commit suggestion</span>
              <span className="btn btn-ghost !text-[0.5625rem] !py-1.5 !px-2.5 !gap-1.5 pointer-events-none">Add to batch</span>
            </div>
          </div>
        </div>
        <p className="mt-3 flex items-center gap-2 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-warn-n">
          <i className="w-1.5 h-1.5 rounded-full bg-warn-n h-blink" aria-hidden="true" />
          gate: merge waits until the flaw is fixed
        </p>
      </div>
    </div>
  );
}
