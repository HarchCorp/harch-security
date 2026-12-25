"use client";

/* DeliverySurfaces — where findings land for engineers (chantier 130).
   The engineering-team scenario, operable: the same F-001 object delivered
   three ways — on the exact PR line, in the shell as data, in the editor at
   the origin. Three real tabs (MockTabs); the shell tab carries command
   chips that actually run (output swaps); every surface is the same object
   from the sample report — one story, three doors in.

   Illustrative — Meridian is a fictional target. Planned surfaces, honest:
   the core loop ships first; delivery surfaces follow. */

import { useState } from "react";
import { MockTabs, TabPanel } from "@/components/fx/mock-tabs";
import { Corners } from "@/components/fx/corners";

const CMDS = [
  {
    id: "list",
    cmd: "harch findings list",
    out: [
      "F-001  IDOR /api/v1/orders/:id        high 8.2   came-back · retest armed",
      "F-002  exports bucket policy           med  5.3   fixed · retest passed",
      "F-003  invoice tenant scope            high 7.4   fixed · retest passed",
      "F-004  sign-in rate limit              med  6.5   fixed · retest passed",
      "F-005  verbose errors                  low  3.1   fixed · retest passed",
      "",
      "05 findings · 02 candidates dropped · same objects as the report",
    ],
  },
  {
    id: "high",
    cmd: "harch findings list --severity high",
    out: [
      "F-001  IDOR /api/v1/orders/:id        high 8.2   came-back · retest armed",
      "F-003  invoice tenant scope            high 7.4   fixed · retest passed",
      "",
      "02 of 05 · ordered by severity, then by reach",
    ],
  },
  {
    id: "show",
    cmd: "harch finding show F-001 --proof",
    out: [
      "F-001 · broken object-level authorization",
      "where     /api/v1/orders/:id · src/api/orders.ts:41",
      "reach     any tenant's order history — no privilege required",
      "proof     GET /api/v1/orders/1043 → 200 OK (session B, not owner)",
      "fix       scope by orgId — draft PR ready to open",
      "replay    curl -H \"Authorization: Bearer $TENANT_B\" \\",
      "            https://checkout.meridian.shop/api/v1/orders/1043",
    ],
  },
];

export function DeliverySurfaces({ className = "" }: { className?: string }) {
  const [tab, setTab] = useState("review");
  const [cmd, setCmd] = useState("list");

  return (
    <div
      className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_40px_90px_-40px_rgba(21,20,18,0.7)] ${className}`}
      style={{
        "--sep": "var(--color-nline)",
        "--tab-dim": "var(--color-cream-3)",
        "--tab-lit": "var(--color-cream)",
        "--tab-accent": "var(--color-acid-night)",
      } as React.CSSProperties}
    >
      <Corners color="var(--color-acid-night)" />

      {/* window header */}
      <div className="flex flex-wrap items-center justify-between gap-3 px-4 sm:px-5 py-3 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-3 truncate">
          <span className="text-cream">F-001</span> — delivered where your team already works
        </p>
        <span className="chip chip-neutral !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0">
          <span className="chip-dot" aria-hidden="true" />
          planned surfaces — illustrative
        </span>
      </div>

      {/* the tabs */}
      <div className="px-2 sm:px-3.5">
        <MockTabs
          tabs={[
            { id: "review", label: "In the review" },
            { id: "shell", label: "In the shell" },
            { id: "editor", label: "In the editor" },
          ]}
          active={tab}
          onChange={setTab}
          label="Delivery surfaces"
        />
      </div>

      <div className="px-4 sm:px-5 py-5 min-h-[300px]">
        {/* the PR review */}
        <TabPanel id="review" active={tab}>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3">
            PR #512 · src/api/orders.ts · line 41 — the comment on the exact line
          </p>
          <div className="border border-nline rounded-[3px] overflow-hidden">
            <p className="px-3.5 py-2 bg-night border-b border-nline font-mono text-[0.6875rem] text-cream-2">
              <span className="text-acid-night">harch</span>{" "}
              <span className="text-cream-3">commented 21d ago · verified with proof</span>
            </p>
            <p className="px-3.5 py-2.5 bg-night-2 text-[0.8125rem] text-cream-2 leading-relaxed border-b border-nline">
              Any session reads any tenant&apos;s order here — the lookup is authenticated but not
              tenant-scoped. Reproduction and the full exchange are attached to finding F-001.
            </p>
            <div className="font-mono text-[0.6875rem]">
              <p className="px-3.5 leading-[2.1] bg-err-n/10 text-err-n">
                <span className="inline-block w-6 text-right mr-3 select-none opacity-85">41</span>
                - const order = await db.order.findUnique({"{"} where: {"{ id }"} {"}"})
              </p>
              <p className="px-3.5 leading-[2.1] bg-ok-n/10 text-ok-n">
                <span className="inline-block w-6 text-right mr-3 select-none opacity-85">41</span>
                + const order = await db.order.findFirst({"{"} where: {"{ id, orgId: session.orgId }"} {"}"})
              </p>
            </div>
          </div>
          <div className="mt-3 border border-nline rounded-[3px] bg-night-2 px-3.5 py-2.5 font-mono text-[0.625rem] flex flex-wrap items-center justify-between gap-2">
            <span className="text-cream-3">merge gate</span>
            <span className="text-cream-2">
              retest pending — the merge button waits for the replay to fail
            </span>
            <span className="text-warn-n">1 check holding</span>
          </div>
          <div className="mt-3 flex flex-wrap items-center gap-2">
            <span className="btn btn-primary !text-[0.5625rem] !py-1.5 !px-2.5 pointer-events-none opacity-50">Merge — held by the retest</span>
            <span className="btn btn-ghost !text-[0.5625rem] !py-1.5 !px-2.5 !text-cream pointer-events-none">Request changes</span>
            <span className="btn btn-ghost !text-[0.5625rem] !py-1.5 !px-2.5 !text-cream pointer-events-none">Copy suggested diff</span>
          </div>
        </TabPanel>

        {/* the shell */}
        <TabPanel id="shell" active={tab}>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3">
            The same objects, scriptable — pick a command
          </p>
          <div className="flex flex-wrap gap-1.5 mb-3" role="group" aria-label="CLI commands">
            {CMDS.map((c) => (
              <button
                key={c.id}
                type="button"
                className="dchip"
                aria-pressed={cmd === c.id}
                onClick={() => setCmd(c.id)}
              >
                {c.cmd}
              </button>
            ))}
          </div>
          <pre key={cmd} className="h-pop code-block !bg-night !text-[0.6875rem] !p-3.5" style={{ "--d": "40ms" } as React.CSSProperties}>
            <span className="text-acid-night">$</span> {CMDS.find((c) => c.id === cmd)?.cmd}
            {"\n"}
            {CMDS.find((c) => c.id === cmd)?.out.join("\n")}
          </pre>
          <p className="mt-3 font-mono text-[0.625rem] text-cream-3 leading-relaxed">
            Greppable, pipeable, CI-able — findings as data with stable identities, not prose in a
            portal.
          </p>
        </TabPanel>

        {/* the editor */}
        <TabPanel id="editor" active={tab}>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3">
            src/api/orders.ts — the hint where the flaw was written
          </p>
          <div className="border border-nline rounded-[3px] overflow-hidden font-mono text-[0.75rem] leading-[2]">
            {[
              { n: 38, code: "export async function getOrder(req: Request) {" },
              { n: 39, code: "  const session = await auth(req)" },
              { n: 40, code: "  if (!session) return deny()" },
              {
                n: 41,
                code: "  const order = await db.order.findUnique({ where: { id } })",
                flaw: true,
              },
              { n: 42, code: "  if (!order) return notFound()" },
              { n: 43, code: "  return render(order)" },
              { n: 44, code: "}" },
            ].map((l) => (
              <p
                key={l.n}
                className={`px-3.5 relative ${l.flaw ? "bg-err-n/[0.08]" : "bg-night-2"}`}
              >
                <span className="inline-block w-7 text-right mr-3 select-none opacity-50 text-[0.625rem]">{l.n}</span>
                <span className={l.flaw ? "text-cream" : "text-cream-2"}>{l.code}</span>
                {l.flaw && (
                  <span className="absolute left-[4.4rem] right-3 bottom-[6px] h-px bg-err-n/70" aria-hidden="true" />
                )}
              </p>
            ))}
          </div>
          <div className="mt-3 border border-err-n/40 rounded-[3px] bg-err-n/[0.06] px-3.5 py-3 h-pop">
            <p className="font-mono text-[0.625rem] text-err-n">
              F-001 · broken object-level authorization — any session reads any tenant&apos;s order
            </p>
            <p className="font-mono text-[0.625rem] text-cream-3 mt-1.5">
              fix: scope the where clause by orgId · the diff is one line — suggested below
            </p>
          </div>
          <p className="mt-3 font-mono text-[0.625rem] text-cream-3 leading-relaxed">
            While the change is still cheap: the finding appears where it was written, not two
            quarters later in a report.
          </p>
        </TabPanel>
      </div>

      {/* window footer */}
      <div className="border-t border-nline bg-night px-4 sm:px-5 py-3 flex flex-wrap items-center justify-between gap-2">
        <p className="font-mono text-[0.5625rem] text-cream-3">
          three surfaces, one object — the finding carries everything each needs
        </p>
        <a
          href="/report#f-001"
          className="font-mono text-[0.625rem] text-acid-night underline decoration-acid-night/40 underline-offset-4 hover:decoration-acid-night transition-colors"
        >
          read F-001 in the sample report →
        </a>
      </div>
    </div>
  );
}
