"use client";

/* Station 06 — the export. Real, working: three registers, three files,
   generated in your browser from the public corpus (canon.ts) and downloaded
   as real files. JSON — the machine file. CSV — the triage import, the
   industry's generic finding shape. Markdown — the human read. The raw view
   shows F-001 exactly as it travels. Honest by construction: the generators
   are real, the data is Meridian's, labeled illustrative in every file. */

import { useState } from "react";
import Link from "next/link";
import { ENGAGEMENT, FINDINGS, DROPPED, SCOPE, ATTESTATION, EXPORTS } from "@/components/canon";
import { Pane, PaneHead, DeskNote } from "@/components/desk/blocks";

/* --------------------------------------------------------- the generators -- */

function stamp() {
  return new Date().toISOString().slice(0, 10);
}

function buildJSON(): string {
  return JSON.stringify(
    {
      format: "harch/finding-package@0.1",
      nature: "demonstration corpus — illustrative; Meridian is a fictional target; generated from the public canon",
      generated: stamp(),
      engagement: {
        id: ENGAGEMENT.id,
        report: ENGAGEMENT.reportId,
        target: ENGAGEMENT.target,
        targets: ENGAGEMENT.targets,
        day: 68,
        requests: ENGAGEMENT ? "484,233" : "",
        findings: { reported: 5, open: 2, fixed: 3, dropped: 2 },
      },
      scope: {
        targets: SCOPE.targets,
        ceiling: SCOPE.ceiling,
        exclusions: SCOPE.exclusions,
        window: SCOPE.window,
        kill_switch: SCOPE.killSwitch,
        data_handling: SCOPE.handling,
      },
      attestation: {
        requests: ATTESTATION.requests,
        scope_drift: ATTESTATION.scopeDrift,
        boundary_events: ATTESTATION.boundaryEvents.map((e) => ({ id: e.id, event: e.event })),
      },
      findings: FINDINGS,
      dropped_candidates: DROPPED,
    },
    null,
    2
  );
}

function csvCell(v: string): string {
  return /[",\n]/.test(v) ? `"${v.replace(/"/g, '""')}"` : v;
}

function buildCSV(): string {
  const head = "id,title,severity,cvss,cwe,status,endpoint,component,first_seen";
  const rows = FINDINGS.map((f) =>
    [f.id, f.title, f.severity, f.cvss, f.cwe, f.status, f.endpoint, f.component, f.firstSeen]
      .map((c) => csvCell(String(c)))
      .join(",")
  );
  return [`# harch — meridian demonstration findings — illustrative, fictional target — generated ${stamp()}`, head, ...rows].join("\n");
}

function buildMD(): string {
  const lines: string[] = [];
  lines.push("# Harch — Meridian demonstration package index");
  lines.push("");
  lines.push("> Illustrative — Meridian is a fictional target. The format is the product being built for cohort 01.");
  lines.push("> Generated " + stamp() + " from the public demonstration corpus (canon.ts).");
  lines.push("");
  lines.push(`Engagement ${ENGAGEMENT.id} · ${ENGAGEMENT.target} · day 68 · 05 findings · 02 open · 03 closed`);
  lines.push("");
  lines.push("## Findings");
  for (const f of FINDINGS) {
    lines.push("");
    lines.push(`### ${f.id} — ${f.title}`);
    lines.push(`- severity ${f.severity} · CVSS ${f.cvss} · ${f.cwe} · status ${f.status}`);
    lines.push(`- endpoint ${f.endpoint} · component ${f.component} · first seen ${f.firstSeen}`);
    lines.push(`- ${f.summary}`);
    lines.push(`- origin: ${f.code.file}:${f.code.line} — introduced ${f.code.introducedIn}`);
    lines.push(`- fix: ${f.code.fixedIn}`);
  }
  lines.push("");
  lines.push("## Dropped candidates");
  for (const d of DROPPED) {
    lines.push(`- ${d.id} — ${d.title}: ${d.why} (${d.when})`);
  }
  lines.push("");
  lines.push("## Scope attestation");
  lines.push(`- ${ATTESTATION.requests} requests · ${ATTESTATION.scopeDrift} scope drift · ceiling 60/min enforced`);
  lines.push(`- boundary events: C-017 egress filter held · C-021 stopped by the written scope`);
  lines.push("");
  return lines.join("\n");
}

function download(name: string, content: string, mime: string) {
  const blob = new Blob([content], { type: mime });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = name;
  document.body.appendChild(a);
  a.click();
  a.remove();
  window.setTimeout(() => URL.revokeObjectURL(url), 4000);
}

/* ------------------------------------------------------------------ view -- */

const f001Raw = JSON.stringify(
  {
    ...(() => {
      const { history, ...rest } = FINDINGS[0];
      return { ...rest, history_count: history.length };
    })(),
  },
  null,
  2
);

export function ExportStation() {
  const [done, setDone] = useState<string | null>(null);

  const dl = (kind: string, name: string, content: string, mime: string) => {
    download(name, content, mime);
    setDone(kind);
    window.setTimeout(() => setDone(null), 4000);
  };

  return (
    <div className="space-y-5">
      <div className="grid md:grid-cols-3 gap-5">
        {[
          { k: EXPORTS.json, kind: "json", mime: "application/json", build: buildJSON, ext: "json" },
          { k: EXPORTS.csv, kind: "csv", mime: "text/csv", build: buildCSV, ext: "csv" },
          { k: EXPORTS.md, kind: "md", mime: "text/markdown", build: buildMD, ext: "md" },
        ].map((r) => (
          <Pane key={r.kind} head={<PaneHead>{r.k.label}</PaneHead>} className="flex flex-col">
            <div className="px-4 sm:px-5 py-4 flex flex-col h-full">
              <p className="text-[0.8125rem] text-cream-2 leading-[1.65] mb-4">{r.k.note}</p>
              <div className="mt-auto">
                <button
                  type="button"
                  onClick={() => dl(r.kind, r.k.file, r.build(), r.mime)}
                  className="w-full font-mono text-[0.625rem] tracking-[0.12em] uppercase border rounded-[2px] px-3 py-2.5 bg-acid-night text-night border-transparent font-medium hover:opacity-90 transition-opacity"
                >
                  {done === r.kind ? "generated ✓ (in your downloads)" : `download the ${r.ext}`}
                </button>
                <p className="mt-2 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3 truncate">
                  {r.k.file}
                </p>
              </div>
            </div>
          </Pane>
        ))}
      </div>

      <DeskNote>{EXPORTS.generatorNote}.</DeskNote>

      {/* the raw view — one finding, exactly as it travels */}
      <details className="group border border-white/10 rounded-[3px] bg-night overflow-hidden">
        <summary className="px-4 sm:px-5 py-3 cursor-pointer list-none border-b border-white/10 bg-white/[0.02] flex items-center justify-between gap-3">
          <PaneHead>the raw view — F-001 exactly as it travels (history elided)</PaneHead>
          <span className="font-mono text-[0.625rem] text-cream-3 group-open:hidden">open ↓</span>
          <span className="font-mono text-[0.625rem] text-cream-3 hidden group-open:inline">close ↑</span>
        </summary>
        <div className="px-4 sm:px-5 py-4">
          <pre className="font-mono text-[0.625rem] leading-[1.7] text-cream-2 whitespace-pre-wrap break-words max-h-72 overflow-y-auto">{f001Raw}</pre>
        </div>
      </details>

      {/* the share model — designed, stated as designed */}
      <Pane head={<PaneHead>the share model — designed for cohort 01, stated honestly</PaneHead>}>
        <div className="px-4 sm:px-5 py-4 space-y-3.5">
          <p className="text-[0.8125rem] text-cream-2 leading-[1.65]">
            Three audiences, three artifacts, one record: the <span className="text-cream">machine file</span>{" "}
            for the pipeline, the <span className="text-cream">triage import</span> for the vulnerability
            tracker your team already runs, the <span className="text-cream">letter</span> for the auditors
            — and the full report only where the full report belongs.
          </p>
          <p className="text-[0.8125rem] text-cream-2 leading-[1.65]">
            Designed for the pilot, not yet built: scoped share links with expiry, per-engagement export
            rules, and direct Jira/ServiceNow sync — the CSV above already speaks the industry&apos;s import
            shape, so the bridge works today. What exists today is what you are holding: this page, the{" "}
            <Link href="/report" className="text-cream-2 underline underline-offset-4 decoration-nline-2 hover:text-cream">report reader</Link>, and the{" "}
            <Link href="/runs/run-041" className="text-cream-2 underline underline-offset-4 decoration-nline-2 hover:text-cream">run record</Link> —
            all public, all one corpus.
          </p>
        </div>
      </Pane>
    </div>
  );
}
