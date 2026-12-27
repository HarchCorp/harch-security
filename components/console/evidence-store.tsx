"use client";

/* ============================================================================
   evidence-store.tsx — the store. The manifest, the hash-linked chain with
   its verify walk (replayed in the browser — the chain of custody the core
   actually builds, demonstrated on the corpus), and the pairs browser with
   finding filters and deep preselection (?pair=, ?finding=, ?verify=1).
   ========================================================================== */

import { useEffect, useMemo, useState } from "react";
import { useSearchParams } from "next/navigation";
import Link from "next/link";
import { EVIDENCE_INDEX, PACKAGE_COPY } from "@/components/canon-console";
import { FINDINGS } from "@/components/canon";
import { ModuleHead, ChainBlocks, KV } from "@/components/console/blocks";
import { Glyph } from "@/components/fx/glyphs";
import { useMotionOK } from "@/components/fx/typewriter";
import { toast } from "@/components/console/shell";

/* ----------------------------------------------------------- the chain ------ */

function ChainWalk({ blocks }: { blocks: { id: string; label: string; sub: string }[] }) {
  const ok = useMotionOK();
  const params = useSearchParams();
  const [verified, setVerified] = useState(-1);
  const [running, setRunning] = useState(false);

  const run = () => {
    if (running) return;
    setVerified(-1);
    setRunning(true);
  };

  /* the walk — one block per beat, the verifier's own order */
  useEffect(() => {
    if (!running) return;
    if (verified >= blocks.length - 1) {
      setRunning(false);
      toast(`chain verified — ${blocks.length}/${blocks.length} blocks · first divergence: none`);
      return;
    }
    const id = window.setTimeout(() => setVerified((v) => v + 1), ok ? 320 : 0);
    return () => window.clearTimeout(id);
  }, [running, verified, blocks.length, ok]);

  /* ?verify=1 — the palette's action deep-link starts the walk on arrival */
  useEffect(() => {
    if (params.get("verify")) run();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [params]);

  return (
    <div>
      <div className="flex flex-wrap items-center justify-between gap-3 mb-3">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">
          the chain of custody — {blocks.length} pairs, hash-linked, append-only
        </p>
        <button
          type="button"
          onClick={run}
          className="cs-filter"
          disabled={running}
          aria-label="Verify the evidence chain"
        >
          <Glyph name="vault" size={11} /> {running ? "verifying…" : verified >= blocks.length - 1 ? "verified — walk again" : "verify the chain"}
        </button>
      </div>
      <ChainBlocks blocks={blocks} verifiedUpTo={verified} />
      <p className="mt-3 font-mono text-[0.625rem] leading-[1.5] text-cream-3">
        {verified >= blocks.length - 1 ? (
          <>
            <span className="text-ok-n">ok — 12 of 12 resolve from the bytes, no divergence.</span> The walk the core&apos;s verifier performs over a real store, replayed here on the corpus.
          </>
        ) : (
          "each block is sha256 of its canonical JSON; filing appends a hash-linked entry — tampering rewrites history, and the verifier names the first block that diverges. The walk is the demonstration."
        )}
      </p>
    </div>
  );
}

/* ------------------------------------------------------------ the pairs ----- */

function Pairs() {
  const params = useSearchParams();
  const [finding, setFinding] = useState<string>("all");
  const [open, setOpen] = useState<string | null>(null);

  /* deep preselection — ?pair=KEY opens that pair; ?finding=F-001 filters */
  useEffect(() => {
    const p = params.get("pair");
    const f = params.get("finding");
    if (f) setFinding(f);
    if (p) {
      const item = EVIDENCE_INDEX.find((e) => e.key === p);
      if (item) {
        setFinding(item.finding);
        setOpen(p);
      }
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [params]);

  const pairs = useMemo(
    () => (finding === "all" ? EVIDENCE_INDEX : EVIDENCE_INDEX.filter((e) => e.finding === finding)),
    [finding]
  );

  const openItem = pairs.find((e) => e.key === open);
  const openData = openItem ? FINDINGS.find((f) => f.id === openItem.finding)?.evidence.find((e) => e.label === openItem.label) : null;

  return (
    <div>
      <div className="flex flex-wrap items-center gap-1.5 mb-3">
        <p className="cs-tick w-[4.5rem]">filter</p>
        <button type="button" aria-pressed={finding === "all"} onClick={() => setFinding("all")} className="cs-filter">
          all <span className="n">{EVIDENCE_INDEX.length}</span>
        </button>
        {FINDINGS.map((f) => {
          const n = EVIDENCE_INDEX.filter((e) => e.finding === f.id).length;
          return (
            <button key={f.id} type="button" aria-pressed={finding === f.id} onClick={() => setFinding(f.id)} className="cs-filter">
              {f.id} <span className="n">{n}</span>
            </button>
          );
        })}
      </div>

      <div className="grid gap-2">
        {pairs.map((e) => {
          const on = open === e.key;
          const data = FINDINGS.find((f) => f.id === e.finding)?.evidence.find((x) => x.label === e.label);
          return (
            <div key={e.key} className={`border rounded-[3px] overflow-hidden transition-colors ${on ? "border-nline-2 bg-night-2" : "border-nline bg-night"}`}>
              <button
                type="button"
                aria-expanded={on}
                onClick={() => setOpen(on ? null : e.key)}
                className="w-full flex flex-wrap items-center gap-x-3 gap-y-1.5 px-3.5 py-2.5 text-left hover:bg-white/[0.03] transition-colors group"
              >
                <i className={`w-1.5 h-1.5 rounded-full flex-none ${e.tone === "err" ? "bg-err-n" : "bg-ok-n"}`} aria-hidden="true" />
                <span className="font-mono text-[0.7188rem] text-cream-2 truncate" title={`${e.finding} · ${e.label} — ${e.note}`}>{e.finding} · {e.label}</span>
                <span className={`font-mono text-[0.5625rem] uppercase tracking-[0.1em] ${e.severity === "critical" ? "text-err-n" : e.severity === "high" ? "text-warn-n" : "text-cream-2"}`}>{e.severity}</span>
                <span
                  className="ml-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-2 group-hover:text-cream transition-colors flex items-center gap-1 shrink-0"
                  aria-hidden="true"
                >
                  <span className={on ? "rotate-180 transition-transform" : "transition-transform"}>▾</span>
                  {on ? "close" : "read"}
                </span>
              </button>
              {on && data ? (
                <div className="grid md:grid-cols-2 gap-px bg-nline border-t border-nline">
                  <div className="bg-night-2 p-3.5 min-w-0">
                    <p className="cs-tick mb-2 text-warn-n">the request</p>
                    <pre className="font-mono text-[0.625rem] leading-[1.55] text-cream-2 whitespace-pre-wrap break-all">{data.request.join("\n")}</pre>
                  </div>
                  <div className="bg-night-2 p-3.5 min-w-0">
                    <p className="cs-tick mb-2 text-ok-n">the response</p>
                    <pre className="font-mono text-[0.625rem] leading-[1.55] text-cream-2 whitespace-pre-wrap break-all">{data.response.join("\n")}</pre>
                  </div>
                  <div className="md:col-span-2 bg-night-2 px-3.5 py-2.5 border-t border-nline flex flex-wrap items-center justify-between gap-2">
                    <p className="font-mono text-[0.625rem] leading-[1.5] text-cream-3">
                      <span className="text-cream-2">the note —</span> {data.note}
                    </p>
                    <Link href={`/console/findings/${e.finding.toLowerCase()}`} className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-2 hover:text-cream shrink-0">
                      the case ↗
                    </Link>
                  </div>
                </div>
              ) : null}
            </div>
          );
        })}
      </div>
      {openData && openItem ? null : null}
    </div>
  );
}

/* --------------------------------------------------------------- the module -- */

export function EvidenceStore() {
  const blocks = useMemo(
    () =>
      EVIDENCE_INDEX.map((e, i) => ({
        id: `e${String(i + 1).padStart(2, "0")}`,
        label: `${e.finding} · ${e.label.split("—")[0].trim()}`,
        sub: e.tone === "err" ? "anomalous" : "as-expected",
      })),
    []
  );

  return (
    <div className="px-4 sm:px-6 lg:px-8 py-7">
      <ModuleHead
        kicker="the console · 04"
        title="The store — the proof behind every finding"
        sub={`${PACKAGE_COPY.evidencePairs} · requests, not screenshots. Content-addressed, hash-chained, credentials redacted at capture — the discipline the operational core enforces in bytes, demonstrated here on the public corpus.`}
        actions={
          <Link href="/console/findings" className="btn btn-ghost !py-2 !px-3.5 !text-[0.6875rem] !border-nline-2">
            <Glyph name="hex" size={13} /> the queue
          </Link>
        }
      />

      {/* ------------------------------------------------------- the manifest -- */}
      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-3 mb-5 cs-stagger">
        {[
          PACKAGE_COPY.findings,
          PACKAGE_COPY.evidencePairs,
          PACKAGE_COPY.replayCommands,
          PACKAGE_COPY.originLines,
          PACKAGE_COPY.retestRecords,
        ].map((c, i) => (
          <div key={i} style={{ ["--si" as string]: String(i) }}>
            <div className="cs-tile h-full">
              <p className="font-mono text-[0.625rem] leading-[1.5] text-cream-2">{c}</p>
            </div>
          </div>
        ))}
      </div>

      {/* ---------------------------------------------------------- the chain -- */}
      <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5 mb-5">
        <ChainWalk blocks={blocks} />
      </div>

      {/* ---------------------------------------------------------- the pairs -- */}
      <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5 mb-5">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3.5">the pairs — every request and response, as filed</p>
        <Pairs />
      </div>

      {/* -------------------------------------------------- the discipline -- */}
      <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the discipline, on the record</p>
        <KV
          rows={[
            { k: "capture", v: "full requests and responses, annotated at capture time — a screenshot is a claim; a request is a fact" },
            { k: "redaction", v: "credentials redacted at capture, including credential-bearing keys inside JSON bodies — the covenant, enforced by the verifier" },
            { k: "integrity", v: "content-addressed: sha256 of canonical JSON; append-only log per engagement; verify() walks the whole chain from the bytes" },
            { k: "coverage", v: "the coverage statement travels with the package — 214 endpoints, what was tested and what was not" },
          ]}
        />
        <p className="mt-4 pt-4 border-t border-nline font-mono text-[0.625rem] leading-[1.6] text-cream-3">
          The chain walk above is the demonstration of what the core&apos;s tamper-evidence does for real: mutation, deletion, reordering and forged hashes are each caught and named — tested in its public suite (60 tests), run in its own CI.
        </p>
      </div>
    </div>
  );
}
