"use client";

/* ============================================================================
   agents.tsx — the roster. The two named operators and the four harness
   roles, one workspace: the card grid is the master, the inspector pane is
   the detail — kestrel, azim, recon, crawler, fuzzer, verifier. State-driven
   (?agent=), not routed: the roster is one screen, not six.
   ========================================================================== */

import { useEffect, useMemo, useState } from "react";
import { useSearchParams } from "next/navigation";
import Link from "next/link";
import { AGENTS } from "@/components/canon-console";
import { FINDINGS } from "@/components/canon";
import { ModuleHead, KV } from "@/components/console/blocks";
import { Glyph } from "@/components/fx/glyphs";

/* ------------------------------------------------------------ the inspector -- */

function Inspector({ agent }: { agent: (typeof AGENTS)[number] }) {
  const filed = useMemo(() => FINDINGS.filter((f) => agent.filed.includes(f.id)), [agent]);
  return (
    <div className="cs-inspector bg-night-2 border border-nline rounded-[3px] p-4 sm:p-5 sticky top-[7.25rem]">
      <div className="flex items-center justify-between gap-3 mb-3">
        <p className="font-mono text-[0.6875rem] tracking-[0.08em] text-cream">{agent.name}</p>
        <span className={`chip !py-0.5 !px-1.5 !text-[0.5625rem] ${agent.kind === "operator" ? "chip-proof" : "chip-neutral"}`}>
          <span className="chip-dot" aria-hidden="true" />
          {agent.kind === "operator" ? "named operator" : "harness role"}
        </span>
      </div>
      <p className="font-mono text-[0.7188rem] leading-[1.6] text-cream-2 mb-3">{agent.role}</p>
      <p className="font-mono text-[0.7188rem] leading-[1.6] text-cream-3 mb-4">{agent.line}</p>
      <KV
        rows={[
          { k: "phases", v: agent.phase },
          {
            k: "tonight",
            v: (
              <span className={agent.tonightTone === "err" ? "text-err-n" : agent.tonightTone === "dim" ? "text-cream-3" : "text-ok-n"}>
                {agent.tonight}
              </span>
            ),
          },
          {
            k: "filed",
            v: filed.length ? (
              <span className="flex flex-wrap gap-1.5">
                {filed.map((f) => (
                  <Link key={f.id} href={`/console/findings/${f.id.toLowerCase()}`} className="chip chip-proof !py-0.5 !px-1.5 !text-[0.5625rem] hover:opacity-80">
                    {f.id} · {f.severity} {f.cvss}
                  </Link>
                ))}
              </span>
            ) : (
              "— a role on the machine, not a name on a finding"
            ),
          },
          {
            k: "the boundary",
            v: "every probe scope-checked before it fires — the machine's curiosity never exceeds the written scope (the two boundary events are on the record)",
          },
        ]}
      />
    </div>
  );
}

/* ---------------------------------------------------------------- the module -- */

export function AgentsRoster() {
  const params = useSearchParams();
  const [sel, setSel] = useState<string>(AGENTS[0].id);

  useEffect(() => {
    const a = params.get("agent");
    if (a && AGENTS.some((x) => x.id === a)) setSel(a);
  }, [params]);

  const agent = AGENTS.find((a) => a.id === sel) ?? AGENTS[0];

  return (
    <div className="px-4 sm:px-6 lg:px-8 py-7">
      <ModuleHead
        kicker="the console · 05"
        title="The roster — who does the work"
        sub="Two named operators, four harness roles — the same six every grammar of the site carries. Select one: its phase, its state tonight, the findings that carry its name."
        actions={
          <Link href="/console/runs/run-041" className="btn btn-ghost !py-2 !px-3.5 !text-[0.6875rem] !border-nline-2">
            <Glyph name="route" size={13} /> their run
          </Link>
        }
      />

      <div className="grid lg:grid-cols-[1fr_23rem] gap-5 items-start">
        {/* ------------------------------------------------------- the grid -- */}
        <div className="grid sm:grid-cols-2 gap-3 cs-stagger">
          {AGENTS.map((a, i) => {
            const on = a.id === sel;
            return (
              <button
                key={a.id}
                type="button"
                onClick={() => setSel(a.id)}
                aria-pressed={on}
                style={{ ["--si" as string]: String(i) }}
                className={`text-left border rounded-[3px] p-4 transition-colors ${
                  on ? "border-cream/60 bg-white/[0.05]" : "border-nline bg-night-2 hover:border-nline-2"
                }`}
              >
                <div className="flex items-center justify-between gap-3 mb-2.5">
                  <p className="font-mono text-[0.8125rem] tracking-[0.04em] text-cream flex items-center gap-2.5">
                    <i className={`w-1.5 h-1.5 rounded-full flex-none ${a.tonightTone === "err" ? "bg-err-n" : a.tonightTone === "dim" ? "bg-cream-3" : "bg-ok-n"} h-blink`} aria-hidden="true" />
                    {a.name}
                  </p>
                  <span className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">{a.phase}</span>
                </div>
                <p className="font-mono text-[0.6875rem] leading-[1.5] text-cream-3">{a.role.split(" — ")[1] ?? a.role}</p>
                <p className="mt-3 flex items-center gap-2 font-mono text-[0.625rem] text-cream-3">
                  <span className={a.tonightTone === "err" ? "text-err-n" : a.tonightTone === "dim" ? "text-cream-3" : "text-ok-n"}>tonight —</span>
                  <span className="truncate">{a.tonight}</span>
                </p>
              </button>
            );
          })}
        </div>

        {/* ---------------------------------------------------- the inspector -- */}
        <Inspector agent={agent} />
      </div>

      <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5 mt-5">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">what a roster is not</p>
        <p className="font-mono text-[0.75rem] leading-[1.65] text-cream-3">
          These six are the demonstration&apos;s grammar — the named pair and the four roles the canon carries. The reference agent in the open-source core is deterministic and signature-based: visible code, stated as a reference implementation. The autonomous offensive engine — agents that plan, adapt and chain — is being built, and nothing on this screen implies otherwise.
        </p>
        <Link href="/status" className="inline-flex items-center gap-2 mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-2 hover:text-cream">
          platform status — what is real today <Glyph name="endpoint" size={12} />
        </Link>
      </div>
    </div>
  );
}
