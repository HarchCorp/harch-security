"use client";

/* Chantier 186 — the PR-review page's living diff. The illustrative PR #488
   block becomes the drag comparison it always was: the line that opens the
   door on one side of the seam, the suggested fix on the other. Both plates
   carry the exact code and chrome the page already shows — nothing invented,
   one line moved across the seam. */

import { BeforeAfter } from "@/components/fx/before-after";

/* the shared chrome — header, code rows, footer — exactly as the static
   block rendered them */
function DiffPlate({ fixed }: { fixed: boolean }) {
  return (
    <div className="absolute inset-0 night border border-nline bg-night rounded-[3px] overflow-hidden font-mono flex flex-col">
      <div className="flex items-center justify-between gap-4 px-4 py-2.5 border-b border-nline">
        <p className="text-[0.6875rem] text-cream-3">PR #488 — fix order lookup</p>
        <p className="text-[0.625rem] text-cream-3">src/api/orders.ts:41</p>
      </div>
      <div className="py-3 text-[0.8125rem] leading-[2]">
        <p className="px-4 text-cream-3">{"const order = await db.findFirst({"}</p>
        {fixed ? (
          <p className="px-4 text-ok-n bg-ok-n/10">+ where: {"{ id, orgId: req.org.id }"}</p>
        ) : (
          <p className="px-4 text-err-n bg-err-n/10">- where: {"{ id: req.params.id }"}</p>
        )}
        <p className="px-4 text-cream-3">{"});"}</p>
      </div>
      <div className="mt-auto flex flex-wrap items-center gap-3 px-4 py-2.5 border-t border-nline">
        <span className="chip chip-proof">✓ harch: re-verified on live app</span>
        <span className="text-[0.625rem] text-cream-3">waiver: none</span>
      </div>
    </div>
  );
}

export function DiffCompare() {
  return (
    <div className="relative min-w-0">
      <BeforeAfter
        before={<DiffPlate fixed={false} />}
        after={<DiffPlate fixed />}
        labelBefore="the finding"
        labelAfter="the suggested fix"
        initial={50}
        className="aspect-[16/10] md:aspect-[16/9]"
      />
    </div>
  );
}
