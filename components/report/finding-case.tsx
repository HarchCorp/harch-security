"use client";

/* FindingCase — one finding of the sample report, as a full case file.
   What a professional report carries, operable:
   - Reproduction: the exact steps + the replay command (copyable).
   - Evidence: request/response pairs as recorded by the harness — every
     pair expands to the full exchange.
   - Attack path: the reach chain, drawn — the door, the key, the reach, the close.
   - Solution: the origin line, the scoped diff, the remediation guidance.
   - History: the chain of custody — first seen, fixes, retests, reopens.
   Plus prev/next navigation between findings (buttons + arrow keys), so the
   report reads like a product, not a PDF.

   Illustrative — Meridian is a fictional target. */

import { useState } from "react";
import { MockTabs, TabPanel } from "@/components/fx/mock-tabs";
import { Dial } from "@/components/fx/dial";
import type { Finding } from "@/components/canon";

/* ------------------------------------------------------------------ bits -- */

function CopyBtn({ text, label, className = "" }: { text: string; label: string; className?: string }) {
  const [done, setDone] = useState(false);
  return (
    <button
      type="button"
      className={`btn btn-ghost !text-[0.5625rem] !py-1 !px-2 !text-cream hover:!border-acid-night/60 transition-colors ${className}`}
      onClick={() => {
        const fallback = () => setDone(true);
        if (navigator.clipboard?.writeText) {
          navigator.clipboard.writeText(text).then(fallback, fallback);
        } else fallback();
        window.setTimeout(() => setDone(false), 1600);
      }}
    >
      {done ? "copied ✓" : label}
    </button>
  );
}

const TONE_TEXT: Record<string, string> = {
  err: "text-err-n",
  ok: "text-ok-n",
  warn: "text-warn-n",
  new: "text-acid-night",
};

/* one request/response pair, expandable */
function EvidencePairRow({ ev, idx }: { ev: Finding["evidence"][number]; idx: number }) {
  const [open, setOpen] = useState(idx === 1);
  return (
    <div className="border border-nline rounded-[3px] overflow-hidden bg-night-2">
      <button
        type="button"
        onClick={() => setOpen(!open)}
        aria-expanded={open}
        className="w-full flex items-center gap-3 px-3.5 py-2.5 text-left hover:bg-night-3/60 transition-colors"
      >
        <span className={`font-mono text-[0.625rem] px-1.5 py-px rounded-[2px] border shrink-0 ${
          ev.tone === "err" ? "text-err-n border-err-n/40" : "text-ok-n border-ok-n/40"
        }`}>
          {ev.tone === "err" ? "proof" : "control"}
        </span>
        <span className="font-mono text-[0.75rem] text-cream-2 min-w-0 flex-1 truncate">{ev.label}</span>
        <span
          className="font-mono text-[0.625rem] text-cream-3 shrink-0 transition-transform duration-300"
          style={{ transform: open ? "rotate(90deg)" : "none" }}
          aria-hidden="true"
        >
          ▸
        </span>
      </button>
      {open && (
        <div className="border-t border-nline">
          <div className="grid md:grid-cols-2 md:divide-x md:divide-nline">
            <pre className="code-block !bg-night !text-[0.6875rem] !p-3.5 !rounded-none !border-0 !border-b md:!border-b-0 !m-0 !whitespace-pre-wrap !break-all">{ev.request.join("\n")}</pre>
            <pre className="code-block !bg-night !text-[0.6875rem] !p-3.5 !rounded-none !border-0 !m-0 !whitespace-pre-wrap !break-all">{ev.response.join("\n")}</pre>
          </div>
          <p className="px-3.5 py-2.5 font-mono text-[0.625rem] text-cream-3 leading-relaxed border-t border-nline">
            {ev.note}
          </p>
        </div>
      )}
    </div>
  );
}

const STATUS_CHIP: Record<string, { cls: string; label: string }> = {
  open: { cls: "chip-high", label: "open" },
  "came-back": { cls: "chip-high", label: "came back · open" },
  fixed: { cls: "chip-ok", label: "fixed · retest passed" },
};

const SEV_COLOR: Record<string, string> = {
  critical: "var(--color-err-n)",
  high: "var(--color-warn-n)",
  medium: "var(--color-warn-n)",
  low: "var(--color-cream-3)",
};

/* ------------------------------------------------------------------- case -- */

export function FindingCase({
  f,
  prev,
  next,
  onGo,
}: {
  f: Finding;
  prev?: Finding;
  next?: Finding;
  onGo?: (id: string) => void;
}) {
  const [tab, setTab] = useState("repro");
  const status = STATUS_CHIP[f.status];

  return (
    <article
      id={f.id.toLowerCase()}
      data-finding={f.id}
      className="relative border border-nline rounded-[4px] bg-night-2 overflow-hidden scroll-mt-[100px]"
      style={{
        "--sep": "var(--color-nline)",
        "--tab-dim": "var(--color-cream-3)",
        "--tab-lit": "var(--color-cream)",
        "--tab-accent": "var(--color-acid-night)",
        "--tab-hi": "rgba(212,243,74,0.08)",
      } as React.CSSProperties}
    >
      {/* header */}
      <div className="px-4 sm:px-6 py-5 border-b border-nline bg-night flex items-start gap-4 sm:gap-5">
        <Dial score={f.cvss} tone={SEV_COLOR[f.severity]} />
        <div className="min-w-0 flex-1">
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
            <span className="text-acid-night">{f.id}</span> · {f.component} · first seen {f.firstSeen}
          </p>
          <h3 className="font-display text-[1.0625rem] sm:text-[1.1875rem] text-cream mt-1.5 leading-snug">
            {f.title}
          </h3>
          <p className="mt-1.5 font-mono text-[0.6875rem] text-cream-3 truncate">
            {f.endpoint} · {f.cwe}
          </p>
          <div className="mt-3 flex flex-wrap gap-2">
            <span className={`chip chip-${f.severity === "low" ? "ok" : "high"} !text-[0.5625rem] !py-0.5 !px-1.5`}>
              {f.severity} · {f.cvss}
            </span>
            <span className={`chip ${status.cls} !text-[0.5625rem] !py-0.5 !px-1.5`}>{status.label}</span>
            <span className="chip chip-proof !text-[0.5625rem] !py-0.5 !px-1.5">proof on file · replayable</span>
          </div>
        </div>
      </div>

      {/* tabs */}
      <div className="px-2 sm:px-3 mt-0">
        <MockTabs
          tabs={[
            { id: "repro", label: "Repro" },
            { id: "evidence", label: "Evidence", count: f.evidence.length },
            { id: "path", label: "Path" },
            { id: "solution", label: "Solution" },
            { id: "history", label: "History" },
          ]}
          active={tab}
          onChange={setTab}
          label={`${f.id} surfaces`}
        />
      </div>

      {/* panels */}
      <div className="px-4 sm:px-6 py-5 min-h-[280px]">
        {/* reproduction */}
        <TabPanel id="repro" active={tab}>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3.5">
            How the agent reproduced it — from a clean session
          </p>
          <ol className="flex flex-col gap-2.5 mb-5">
            {f.repro.map((s, i) => (
              <li key={i} className="flex gap-3 text-[0.8125rem] text-cream-2 leading-relaxed">
                <span className="font-mono text-[0.625rem] text-acid-night shrink-0 pt-1">
                  {String(i + 1).padStart(2, "0")}
                </span>
                <span>{s}</span>
              </li>
            ))}
          </ol>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">
            Replay it yourself — same requests, same expectations
          </p>
          <div className="relative">
            <pre className="code-block !bg-night !text-[0.6875rem] !p-3.5 overflow-x-auto">{f.replayCmd}</pre>
            <CopyBtn text={f.replayCmd} label="copy replay" className="mt-2" />
          </div>
          <p className="mt-3 text-[0.8125rem] text-cream-2 leading-relaxed">
            If it doesn&apos;t reproduce from a clean session, it doesn&apos;t ship to your queue —
            that standard is what every reported finding here survived.
          </p>
        </TabPanel>

        {/* evidence */}
        <TabPanel id="evidence" active={tab}>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3.5">
            The exact exchanges — recorded by the run harness, expand each pair
          </p>
          <div className="flex flex-col gap-2.5">
            {f.evidence.map((ev, i) => (
              <EvidencePairRow key={ev.id} ev={ev} idx={i} />
            ))}
          </div>
          <p className="mt-3.5 font-mono text-[0.625rem] text-cream-3 leading-relaxed">
            Reachability is shown, never customer data: a count, a masked field — evidence of the
            boundary, not a copy of what&apos;s behind it.
          </p>
        </TabPanel>

        {/* attack path */}
        <TabPanel id="path" active={tab}>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3.5">
            Followed to the end — the chain from door to close
          </p>
          <div className="relative pl-5">
            <span className="absolute left-[3px] top-2 bottom-2 w-px bg-nline-2" aria-hidden="true" />
            {f.reachChain.map((c, i) => (
              <div key={c.k} className="relative py-2.5 first:pt-1 last:pb-1">
                <span
                  className="absolute -left-5 top-[1.05rem] w-[7px] h-[7px] rounded-full border"
                  style={{
                    borderColor: i === 0 ? "var(--color-err-n)" : i === f.reachChain.length - 1 ? "var(--color-ok-n)" : "var(--color-cream-3)",
                    background: i === 0 ? "var(--color-err-n)" : "var(--color-night-2)",
                  }}
                  aria-hidden="true"
                />
                <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">{c.k}</p>
                <p className="mt-1 text-[0.8125rem] text-cream-2 leading-relaxed">{c.v}</p>
              </div>
            ))}
          </div>
          <div className="mt-5 border border-nline rounded-[3px] bg-night px-3.5 py-3">
            <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3 mb-1.5">The reach, in one line</p>
            <p className="text-[0.8125rem] text-acid-night leading-relaxed">{f.impact}</p>
          </div>
        </TabPanel>

        {/* solution */}
        <TabPanel id="solution" active={tab}>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3.5">
            The origin, the fix, the guidance
          </p>
          <div className="border border-nline rounded-[3px] overflow-hidden font-mono text-[0.6875rem]">
            <p className="px-3.5 py-1.5 bg-night text-cream-3 text-[0.5625rem] tracking-[0.1em] uppercase border-b border-nline flex flex-wrap justify-between gap-x-3">
              <span>{f.code.file} — line {f.code.line}</span>
              <span className="text-cream-3/70">introduced: {f.code.introducedIn}</span>
            </p>
            <p className="px-3.5 leading-[2.1] bg-err-n/10 text-err-n">
              <span className="inline-block w-6 text-right mr-3 select-none opacity-60">{f.code.line}</span>
              - {f.code.before}
            </p>
            <p className="px-3.5 leading-[2.1] bg-ok-n/10 text-ok-n">
              <span className="inline-block w-6 text-right mr-3 select-none opacity-60">{f.code.line}</span>
              + {f.code.after}
            </p>
          </div>
          {/* chantier 142.1: an open finding has no landed fix to cite — the
              label follows the status (F-002 fix is drafted, awaiting) */}
          <p className="mt-3.5 font-mono text-[0.5625rem] text-cream-3">
            {f.status === "open" ? "fix: " : "fix landed: "}{f.code.fixedIn}
          </p>
          <ol className="mt-4 flex flex-col gap-2.5">
            {f.remediation.map((s, i) => (
              <li key={i} className="flex gap-3 text-[0.8125rem] text-cream-2 leading-relaxed">
                <span className="font-mono text-[0.625rem] text-acid-night shrink-0 pt-1">
                  {String(i + 1).padStart(2, "0")}
                </span>
                <span>{s}</span>
              </li>
            ))}
          </ol>
          <div className="mt-4 flex flex-wrap gap-2">
            <CopyBtn
              text={`diff --git a/${f.code.file} b/${f.code.file}\n@@ -${f.code.line} @@\n-  ${f.code.before}\n+  ${f.code.after}`}
              label="copy the patch"
            />
            <CopyBtn
              text={`harch finding show ${f.id} --proof`}
              label="copy CLI lookup"
            />
          </div>
        </TabPanel>

        {/* history */}
        <TabPanel id="history" active={tab}>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3.5">
            The chain of custody — every state change, cited
          </p>
          <div className="relative pl-5">
            <span className="absolute left-[3px] top-2 bottom-2 w-px bg-nline-2" aria-hidden="true" />
            {f.history.map((h, i) => (
              <div key={i} className="relative py-2.5 first:pt-1 last:pb-1">
                <span
                  className="absolute -left-5 top-[0.95rem] w-[7px] h-[7px] rounded-full"
                  style={{
                    background:
                      h.tone === "ok" ? "var(--color-ok-n)" :
                      h.tone === "err" ? "var(--color-err-n)" :
                      h.tone === "warn" ? "var(--color-warn-n)" : "var(--color-acid-night)",
                  }}
                  aria-hidden="true"
                />
                <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">{h.date}</p>
                <p className={`mt-1 text-[0.8125rem] leading-relaxed ${TONE_TEXT[h.tone] ?? "text-cream-2"}`}>{h.event}</p>
              </div>
            ))}
          </div>
          <p className="mt-4 font-mono text-[0.625rem] text-cream-3 leading-relaxed">
            A finding closes when the replayed proof fails — and reopens only when the replay
            succeeds again. No state in this ledger was set by a human&apos;s word.
          </p>
        </TabPanel>
      </div>

      {/* prev / next */}
      <nav className="border-t border-nline bg-night px-4 sm:px-6 py-3 flex items-center justify-between gap-3" aria-label="Findings navigation">
        {prev ? (
          <button
            type="button"
            onClick={() => onGo?.(prev.id)}
            className="group font-mono text-[0.6875rem] text-cream-3 hover:text-cream transition-colors min-w-0 text-left"
          >
            <span className="block text-[0.5625rem] tracking-[0.1em] uppercase opacity-70 mb-0.5">← previous</span>
            <span className="block truncate">{prev.id} · {prev.endpoint}</span>
          </button>
        ) : (
          <span className="font-mono text-[0.5625rem] text-cream-3/50 tracking-[0.1em] uppercase">first finding</span>
        )}
        {next ? (
          <button
            type="button"
            onClick={() => onGo?.(next.id)}
            className="group font-mono text-[0.6875rem] text-cream-3 hover:text-cream transition-colors min-w-0 text-right"
          >
            <span className="block text-[0.5625rem] tracking-[0.1em] uppercase opacity-70 mb-0.5">next →</span>
            <span className="block truncate">{next.id} · {next.endpoint}</span>
          </button>
        ) : (
          <span className="font-mono text-[0.5625rem] text-cream-3/50 tracking-[0.1em] uppercase ml-auto">last finding</span>
        )}
      </nav>
    </article>
  );
}
