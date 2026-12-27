"use client";

/* ============================================================================
   workbench.tsx (chantier 151) — the workbench.

   Where the operator thinks: four instruments, each real in this browser —
   the query line (a grammar, parsed and executed client-side over the
   corpus), the relationship graph (the engagement as one connected
   object), the chain verified from the bytes (SHA-256 through WebCrypto,
   with the forge experiment), and the severity argued (CVSS 3.1 arithmetic
   on the machine's own vector, leg by leg).

   The product's honesty travels with every station: the corpus is
   Meridian's demonstration data; the instruments are the product's.
   ========================================================================== */

import { useMemo, useRef, useState } from "react";
import Link from "next/link";
import { WORKBENCH } from "@/components/canon-console";
import { ModuleHead } from "@/components/console/blocks";
import { Glyph } from "@/components/fx/glyphs";
import { run as hqlRun, selfTest, type QueryResult } from "@/lib/hql";
import { GraphStation } from "@/components/console/workbench-graph";
import { SeverityStation } from "@/components/console/workbench-severity";
import { ChainVerify } from "@/components/console/chain-verify";

/* ================================================== station 01 — the query == */

const PRESETS = [
  { label: "open · high+", q: "findings where severity >= high and status != fixed" },
  { label: "cvss > 7", q: "findings where cvss > 7 order by cvss desc" },
  { label: "F-001's run", q: "runs where filed contains F-001" },
  { label: "anomalous pairs", q: "evidence where tone = err" },
  { label: "F-004's agents", q: "agents where filed contains F-004" },
  { label: "the dropped", q: "candidates where verdict = dropped" },
];

function QueryStation() {
  const [q, setQ] = useState("");
  const [history, setHistory] = useState<string[]>([]);
  const [histIdx, setHistIdx] = useState(-1);
  const [result, setResult] = useState<QueryResult | { ok: false; error: string; at: number } | null>(null);
  const [tests, setTests] = useState<{ label: string; pass: boolean; got: string }[] | null>(null);
  const inputRef = useRef<HTMLInputElement | null>(null);

  const execute = (src: string) => {
    const trimmed = src.trim();
    if (!trimmed) return;
    setResult(hqlRun(trimmed));
    setHistory((h) => (h[h.length - 1] === trimmed ? h : [...h, trimmed].slice(-24)));
    setHistIdx(-1);
  };

  const onKey = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Enter") {
      execute(q);
    } else if (e.key === "ArrowUp") {
      if (!history.length) return;
      e.preventDefault();
      const next = histIdx === -1 ? history.length - 1 : Math.max(0, histIdx - 1);
      setHistIdx(next);
      setQ(history[next]);
    } else if (e.key === "ArrowDown") {
      if (histIdx === -1) return;
      e.preventDefault();
      const next = Math.min(history.length - 1, histIdx + 1);
      if (next === history.length - 1 && histIdx === history.length - 1) {
        setHistIdx(-1);
        setQ("");
      } else {
        setHistIdx(next);
        setQ(history[next]);
      }
    }
  };

  const errResult = result && !result.ok ? result : null;

  return (
    <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
      {/* the line */}
      <div className="flex items-center gap-2.5 border border-nline-2 rounded-[3px] bg-night px-3 py-2.5 focus-within:border-cream-3 transition-colors">
        <Glyph name="terminal" size={14} className="text-cream-3 shrink-0" />
        <input
          ref={inputRef}
          value={q}
          onChange={(e) => setQ(e.target.value)}
          onKeyDown={onKey}
          placeholder="findings where severity >= high and status != fixed"
          aria-label="The query line — type a query over the corpus"
          spellCheck={false}
          autoComplete="off"
          className="flex-1 min-w-0 bg-transparent font-mono text-[0.75rem] text-cream placeholder:text-cream-3/60 focus:outline-none"
        />
        <button type="button" onClick={() => execute(q)} className="cs-filter shrink-0 !py-1 !px-2">
          run
        </button>
      </div>

      {/* the grammar — one honest line */}
      <p className="mt-2.5 font-mono text-[0.5625rem] leading-[1.5] text-cream-3">
        the grammar: <span className="text-cream-2">domain · where · and/or/not · =, !=, &gt;, &gt;=, &lt;, &lt;=, contains, in · order by · limit</span> — five domains: findings · runs · evidence · agents · candidates. Enter runs; ↑↓ walks the history.
      </p>

      {/* the presets */}
      <div className="flex flex-wrap items-center gap-1.5 mt-3">
        <p className="cs-tick w-[5.5rem]">try</p>
        {PRESETS.map((p) => (
          <button
            key={p.q}
            type="button"
            onClick={() => {
              setQ(p.q);
              execute(p.q);
            }}
            className="cs-filter"
            title={p.q}
          >
            {p.label}
          </button>
        ))}
      </div>

      {/* the error — with its position */}
      {errResult ? (
        <div className="mt-3 border border-nline rounded-[3px] bg-night px-3.5 py-3">
          <p className="font-mono text-[0.6875rem] text-err-n">{errResult.error}</p>
          <p className="mt-1.5 font-mono text-[0.6875rem] text-cream-3 whitespace-pre">
            {errResult.at > 0 ? (
              <>
                {q.slice(0, errResult.at)}
                <span className="text-err-n">⌃</span>
                {q.slice(errResult.at)}
              </>
            ) : (
              q
            )}
          </p>
        </div>
      ) : null}

      {/* the rows */}
      {result && result.ok ? (
        <div className="mt-3">
          <div className="border border-nline rounded-[3px] bg-night overflow-hidden">
            <table className="cs-table">
              <thead>
                <tr>
                  {result.columns.map((c) => (
                    <th key={c.key}>{c.head}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {result.rows.map((r, i) => (
                  <tr key={i}>
                    {result.columns.map((c) => {
                      const v = r[c.key];
                      const text = Array.isArray(v) ? v.join(", ") : String(v);
                      const href = result.hrefs[i] && c.key === result.columns[0].key ? result.hrefs[i] : null;
                      return (
                        <td key={c.key} className="max-w-[20rem]">
                          {href ? (
                            <Link href={href} className="text-cream hover:underline underline-offset-4 decoration-nline-2">
                              {text}
                            </Link>
                          ) : (
                            <span className="text-cream-2 block truncate" title={text}>{text}</span>
                          )}
                        </td>
                      );
                    })}
                  </tr>
                ))}
                {result.rows.length === 0 ? (
                  <tr>
                    <td colSpan={result.columns.length} className="text-center text-cream-3 py-7">
                      the grammar parsed, the engine ran, the answer is: nothing matches. the corpus is five findings deep — loosen a clause.
                    </td>
                  </tr>
                ) : null}
              </tbody>
            </table>
          </div>
          <p className="mt-2 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3" aria-live="polite">
            {result.rows.length} rows · {result.ms.toFixed(2)}ms, measured · ast: {result.ast}
          </p>
        </div>
      ) : null}

      {/* the self-test — the grammar proves itself, in the page */}
      <div className="mt-4 pt-4 border-t border-nline">
        <div className="flex flex-wrap items-center gap-2">
          <button
            type="button"
            onClick={() => setTests(selfTest())}
            className="cs-filter"
          >
            <Glyph name="retest" size={11} /> run the grammar&apos;s self-test
          </button>
          {tests ? (
            <p className="font-mono text-[0.625rem] text-cream-2">
              {tests.filter((t) => t.pass).length}/{tests.length} pass — real assertions, run just now in this tab
            </p>
          ) : (
            <p className="font-mono text-[0.5625rem] text-cream-3">
              fourteen assertions over parsing, ranking, lists, negation and errors — executed in this browser, on click
            </p>
          )}
        </div>
        {tests ? (
          <ul className="mt-2.5 space-y-1">
            {tests.map((t) => (
              <li key={t.label} className="flex items-center gap-2.5 font-mono text-[0.625rem] leading-[1.4]">
                <i className={`w-1.5 h-1.5 rounded-full flex-none ${t.pass ? "bg-ok-n" : "bg-err-n"}`} aria-hidden="true" />
                <span className={t.pass ? "text-cream-3" : "text-err-n"}>{t.label}</span>
                <span className="text-cream-3 ml-auto tabular-nums">{t.got}</span>
              </li>
            ))}
          </ul>
        ) : null}
      </div>
    </div>
  );
}

/* ================================================== the module ============== */

export function Workbench() {
  const stations = useMemo(
    () => [
      { id: "query", label: WORKBENCH.stations[0].label, note: WORKBENCH.stations[0].note, href: "#wb-query", glyph: "terminal" as const },
      { id: "graph", label: WORKBENCH.stations[1].label, note: WORKBENCH.stations[1].note, href: "#wb-graph", glyph: "map" as const },
      { id: "chain", label: WORKBENCH.stations[2].label, note: WORKBENCH.stations[2].note, href: "#wb-chain", glyph: "vault" as const },
      { id: "severity", label: WORKBENCH.stations[3].label, note: WORKBENCH.stations[3].note, href: "#wb-severity", glyph: "retest" as const },
    ],
    []
  );

  return (
    <div className="px-4 sm:px-6 lg:px-8 py-7">
      <ModuleHead
        kicker={WORKBENCH.kicker}
        title={WORKBENCH.title}
        sub={WORKBENCH.sub}
        actions={
          <Link href="/console/evidence" className="btn btn-ghost !py-2 !px-3.5 !text-[0.6875rem] !border-nline-2">
            <Glyph name="vault" size={13} /> the store
          </Link>
        }
      />

      {/* the station index */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-2 mb-5 cs-stagger">
        {stations.map((s, i) => (
          <a key={s.id} href={s.href} style={{ ["--si" as string]: String(i) }} className="cs-tile group block">
            <div className="flex items-center gap-2 mb-1.5">
              <Glyph name={s.glyph} size={14} className="text-cream-3 group-hover:text-cream transition-colors" />
              <p className="font-mono text-[0.7188rem] text-cream">{s.label}</p>
            </div>
            <p className="font-mono text-[0.5625rem] leading-[1.45] text-cream-3">{s.note}</p>
          </a>
        ))}
      </div>

      {/* station 01 — the query line */}
      <div id="wb-query" className="mb-5 scroll-mt-24">
        <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1.5 mb-3">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">
            station 01 — the query line
          </p>
          <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
            a real grammar: parsed, evaluated, timed — here
          </p>
        </div>
        <QueryStation />
      </div>

      {/* station 02 — the relationship graph */}
      <div id="wb-graph" className="mb-5 scroll-mt-24">
        <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1.5 mb-3">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">
            station 02 — the relationship graph
          </p>
          <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
            follow any thread: run → finding → component → line → change
          </p>
        </div>
        <GraphStation />
      </div>

      {/* station 03 — the chain, verified */}
      <div id="wb-chain" className="mb-5 scroll-mt-24">
        <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1.5 mb-3">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">
            station 03 — the chain, verified from the bytes
          </p>
          <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
            sha256 · webcrypto · the forge, caught
          </p>
        </div>
        <ChainVerify allowTamper />
      </div>

      {/* station 04 — the severity, argued */}
      <div id="wb-severity" className="mb-2 scroll-mt-24">
        <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1.5 mb-3">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">
            station 04 — the severity, argued
          </p>
          <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
            cvss 3.1, from the spec&apos;s own formula — challenge a leg
          </p>
        </div>
        <SeverityStation />
      </div>

      {/* the honesty note */}
      <div className="mt-6 border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-2">what this workbench is</p>
        <p className="font-mono text-[0.6875rem] leading-[1.65] text-cream-2 max-w-4xl">{WORKBENCH.honesty}</p>
      </div>
    </div>
  );
}
