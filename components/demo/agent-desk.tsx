"use client";

/* ============================================================================
   agent-desk.tsx (chantier 173) — the agent's desk.

   The demo's center of gravity: the visitor stops watching and starts
   operating. The instruments the agents deliver — the query grammar, the
   relationship graph, the evidence chain, the severity arithmetic — run for
   real in this tab, over the Meridian corpus (a fictional engagement,
   stated as fiction). The desk's thread: a finding picked anywhere (the
   query line's rows, the graph's readout) lands in the argue station with
   its levers reset to the filing.

   The workbench's engines, re-homed: the URL architecture of chantier 171
   is untouched — this lives at /demo, where a demo belongs.
   ========================================================================== */

import { useState } from "react";
import { SectionHead } from "@/components/page";
import { Glyph } from "@/components/fx/glyphs";
import { ENGAGEMENT, FINDINGS, DROPPED } from "@/components/canon";
import { AGENTS, RUN_INDEX, EVIDENCE_INDEX } from "@/lib/corpus";
import { DeskQuery } from "@/components/demo/desk-query";
import { DeskGraph } from "@/components/demo/desk-graph";
import { DeskChain } from "@/components/demo/desk-chain";
import { DeskSeverity } from "@/components/demo/desk-severity";

/* the station index — four instruments, one desk */
const STATIONS = [
  {
    id: "desk-query",
    n: "01",
    label: "interrogate",
    note: "the query line — a real grammar over the corpus: parsed, evaluated, timed, in this tab",
    glyph: "terminal" as const,
  },
  {
    id: "desk-graph",
    n: "02",
    label: "follow",
    note: "the relationship graph — run → finding → component → line → change, every thread the record holds",
    glyph: "map" as const,
  },
  {
    id: "desk-chain",
    n: "03",
    label: "verify",
    note: "the chain, from the bytes — sha256 through webcrypto, and the forge, caught",
    glyph: "vault" as const,
  },
  {
    id: "desk-argue",
    n: "04",
    label: "argue",
    note: "the severity — cvss 3.1 from the spec's own formula; challenge a leg, watch the delta",
    glyph: "retest" as const,
  },
];

function StationHead({ n, label, note }: { n: string; label: string; note: string }) {
  return (
    <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1.5 mb-3">
      <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">
        station {n} — {label}
      </p>
      <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
        {note}
      </p>
    </div>
  );
}

export function AgentDesk() {
  const [findingId, setFindingId] = useState("F-001");

  /* the desk's thread: a finding picked from the query line's rows or the
     graph's readout lands in the argue station, levers reset to its filing */
  const pick = (id: string) => {
    setFindingId(id);
    const el = document.getElementById("desk-argue");
    if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
  };

  return (
    <section id="desk" className="night bg-night bg-grid-night hairline-b-0 scroll-mt-[72px]">
      <div className="container-h py-section">
        <SectionHead
          night
          kicker="The agent's desk"
          title="Operate"
          accent="the evidence yourself."
          sub="Six agents ran engagement HR-041 — two operators, four harness roles. Everything they produced sits in one corpus, and the instruments that read it are the product's own: the grammar parses in this tab, the digests compute in this tab, the arithmetic runs in this tab. Meridian is a fictional target, stated as fiction — the instruments are not a demonstration."
        />

        {/* the corpus strip — the record you are about to interrogate */}
        <div className="mb-5 border border-nline rounded-[3px] bg-night-2 px-4 py-3.5 cs-stagger">
          <div className="flex flex-wrap items-center gap-x-7 gap-y-2.5">
            <p className="cs-tick">the corpus</p>
            {[
              { k: "engagement", v: `${ENGAGEMENT.id} · ${ENGAGEMENT.target}` },
              { k: "on watch", v: ENGAGEMENT.runId },
              { k: "findings", v: `${FINDINGS.length} filed · ${FINDINGS.filter((f) => f.status === "fixed").length} closed by retest` },
              { k: "evidence", v: `${EVIDENCE_INDEX.length} pairs` },
              { k: "runs", v: `${RUN_INDEX.length} on the ledger` },
              { k: "agents", v: `${AGENTS.length} on roster` },
              { k: "dropped", v: `${DROPPED.length} — never reported` },
            ].map((s) => (
              <p key={s.k} className="font-mono text-[0.625rem] leading-[1.5] text-cream-2">
                <span className="text-cream-3">{s.k} — </span>{s.v}
              </p>
            ))}
          </div>
        </div>

        {/* the roster — who ran this */}
        <div className="mb-5">
          <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1.5 mb-3">
            <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">
              the roster — who ran this
            </p>
            <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
              interrogate them — <span className="text-cream-2">agents</span> is a query domain
            </p>
          </div>
          <div className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3 cs-stagger">
            {AGENTS.map((a, i) => (
              <div
                key={a.id}
                style={{ ["--si" as string]: String(i) }}
                className="group border border-nline rounded-[3px] bg-night-2 px-3.5 py-3 hover:border-nline-2 transition-colors"
              >
                <div className="flex items-center gap-2 mb-1">
                  <i
                    className={`w-1.5 h-1.5 rounded-full flex-none ${
                      a.tonightTone === "ok" ? "bg-ok-n" : a.tonightTone === "err" ? "bg-err-n" : "bg-cream-3"
                    }`}
                    aria-hidden="true"
                  />
                  <p className={`font-mono text-[0.75rem] ${a.kind === "operator" ? "text-cream" : "text-cream-2"}`}>
                    {a.name}
                  </p>
                  <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
                    {a.kind === "operator" ? "operator" : "harness"} · {a.phase}
                  </p>
                </div>
                <p className="font-mono text-[0.625rem] leading-[1.5] text-cream-3">{a.role}</p>
                <p className="mt-1.5 font-mono text-[0.5625rem] tracking-[0.06em] text-cream-3">
                  tonight — {a.tonight}
                  {a.filed.length ? ` · filed ${a.filed.join(", ")}` : ""}
                </p>
              </div>
            ))}
          </div>
        </div>

        {/* the station index */}
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-2 mb-5 cs-stagger">
          {STATIONS.map((s, i) => (
            <a
              key={s.id}
              href={`#${s.id}`}
              style={{ ["--si" as string]: String(i) }}
              className="cs-tile group block"
            >
              <div className="flex items-center gap-2 mb-1.5">
                <Glyph name={s.glyph} size={14} className="text-cream-3 group-hover:text-cream transition-colors" />
                <p className="font-mono text-[0.7188rem] text-cream">{s.n} · {s.label}</p>
              </div>
              <p className="font-mono text-[0.5625rem] leading-[1.45] text-cream-3">{s.note}</p>
            </a>
          ))}
        </div>

        {/* station 01 — interrogate */}
        <div id="desk-query" className="mb-5 scroll-mt-24">
          <StationHead n="01" label="interrogate" note="a real grammar: parsed, evaluated, timed — here" />
          <DeskQuery onFindingPick={pick} />
        </div>

        {/* station 02 — follow */}
        <div id="desk-graph" className="mb-5 scroll-mt-24">
          <StationHead n="02" label="follow" note="follow any thread: run → finding → component → line → change" />
          <DeskGraph onFindingPick={pick} />
        </div>

        {/* station 03 — verify */}
        <div id="desk-chain" className="mb-5 scroll-mt-24">
          <StationHead n="03" label="verify" note="sha256 · webcrypto · the forge, caught" />
          <DeskChain />
        </div>

        {/* station 04 — argue */}
        <div id="desk-argue" className="mb-2 scroll-mt-24">
          <StationHead n="04" label="argue" note="cvss 3.1, from the spec's own formula — challenge a leg" />
          <DeskSeverity selId={findingId} onSelId={setFindingId} />
        </div>

        {/* the honesty note */}
        <div className="mt-6 border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-2">what this desk is</p>
          <p className="font-mono text-[0.6875rem] leading-[1.65] text-cream-2 max-w-4xl">
            The corpus is Meridian&apos;s demonstration record — a fictional engagement, stated as fiction. The instruments are the product&apos;s real behavior:
            the query line parses and executes a real grammar in this tab; the chain&apos;s digests are SHA-256 computed by this browser over the pairs&apos;
            canonical bytes, and the forge is caught by the same arithmetic; the severity is the FIRST spec&apos;s own formula, recomputed as you argue. Nothing
            here claims a live engagement — the live version of this desk runs against your app, in the session below.
          </p>
        </div>
      </div>
    </section>
  );
}
