"use client";

/* CodeToCloud (chantier 129) — the four-link chain from the written line to
   the machine that runs it: the line → the change → the machine → where it's
   declared. Armed choreography: each card settles, the connector draws, the
   machine pings once. The chain the white-box run will cite end to end.
   Illustrative; Meridian is a fictional target. */

import { Arm, armStyle } from "@/components/fx/arm";
import { Corners } from "@/components/fx/corners";

const LINKS = [
  {
    n: "01",
    kicker: "The line",
    title: "src/api/orders.ts:41",
    rows: [
      ["File", "scanned at 9d8c7b6"],
      ["Last changed", "34d ago · A. Harchel"],
      ["Landed in", "PR #482 · merged 11 days ago"],
    ] as [string, string][],
  },
  {
    n: "02",
    kicker: "The change",
    title: "PR #482 — “relax order lookup”",
    rows: [
      ["The hunk", "- where: { id, orgId }"],
      ["The reason", "support tooling needed raw lookup"],
      ["The cost", "the tenant guard left the code"],
    ] as [string, string][],
  },
  {
    n: "03",
    kicker: "The workload",
    title: "orders-api · task in meridian-prod",
    rows: [
      ["Runs on", "Fargate service · 03 tasks"],
      ["Reachable", "through the public ALB listener"],
      ["Serves", "checkout.meridian.shop/api"],
    ] as [string, string][],
  },
  {
    n: "04",
    kicker: "Where it's declared",
    title: "terraform/services.tf",
    rows: [
      ["Resource", "aws_lb_listener · https :443"],
      ["Declared", "infra repo · meridian/infra"],
      ["Fix lands", "same file the agent proposes to edit"],
    ] as [string, string][],
  },
];

export function CodeToCloud({ className = "" }: { className?: string }) {
  return (
    <Arm className={`relative ${className}`} step={110} threshold={0.3}>
      {/* the chain rail — rides the top edge through the four notch nodes */}
      <div className="hidden lg:block absolute top-[-1px] left-3 right-3 h-[2px] z-10" aria-hidden="true">
        <svg className="absolute inset-0 w-full h-[2px] overflow-visible" preserveAspectRatio="none" viewBox="0 0 100 2">
          <line x1="0" y1="1" x2="100" y2="1" stroke="var(--color-nline-2)" strokeWidth="1" vectorEffect="non-scaling-stroke" />
          <line x1="0" y1="1" x2="100" y2="1" stroke="var(--color-acid-night)" strokeWidth="1.8" vectorEffect="non-scaling-stroke" className="arm-dash" style={{ "--alen": 100, "--ai": 0 } as React.CSSProperties} />
        </svg>
      </div>
      <div className="grid gap-4 lg:grid-cols-4">
        {LINKS.map((l, i) => (
          <div
            key={l.n}
            className="arm-settle relative"
            style={{ ...armStyle(i + 1), "--afrom": "22px" } as React.CSSProperties}
          >
            <div className="night h-full relative rounded-[4px] border border-nline bg-night-2 overflow-hidden">
              <Corners />
              <div className="flex items-center justify-between px-4 py-2.5 border-b border-nline bg-night">
                <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">{l.kicker}</p>
                <p className="font-mono text-[0.5625rem] text-cream-3/60">{l.n}</p>
              </div>
              <div className="px-4 py-3.5">
                <p className="font-mono text-[0.75rem] text-cream leading-snug break-words">{l.title}</p>
                <div className="mt-3 flex flex-col">
                  {l.rows.map(([k, v], j) => (
                    <p key={k} className={`flex flex-col gap-0.5 py-1.5 ${j > 0 ? "border-t border-nline" : ""}`}>
                      <span className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3/70">{k}</span>
                      <span className="font-mono text-[0.625rem] text-cream-2 leading-relaxed">{v}</span>
                    </p>
                  ))}
                </div>
              </div>
              {/* the chain node */}
              <span
                className="hidden lg:grid absolute -top-[5px] left-1/2 -translate-x-1/2 w-[9px] h-[9px] rounded-[2px] bg-night-2 border place-items-center"
                style={{ borderColor: i === 1 ? "var(--color-err-n)" : "var(--color-acid-night)" }}
                aria-hidden="true"
              >
                <i className="w-[3px] h-[3px] arm-lit" style={{ "--ai": i + 1, background: i === 1 ? "var(--color-err-n)" : "var(--color-acid-night)" } as React.CSSProperties} />
              </span>
            </div>
          </div>
        ))}
      </div>
      <p className="mt-5 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3/70">
        Link the repository and each step names its file, commit and machine — the chain reads end to end.
      </p>
    </Arm>
  );
}
