"use client";

/* Station 05 — the evidence. The professional evidence package: the manifest
   counted, the format's fields, one evidence pair rendered as it files, and
   why the pairs are requests, not screenshots. Everything countable above is
   countable in the corpus — verify by counting. */

import Link from "next/link";
import { PACKAGE, FINDINGS } from "@/components/canon";
import { Pane, PaneHead, KV, DeskNote } from "@/components/desk/blocks";

const f001 = FINDINGS[0];
const pair = f001.evidence[1]; /* session B — the finding, on record */

export function EvidenceStation() {
  return (
    <div className="space-y-5">
      {/* the manifest — counted */}
      <Pane head={<PaneHead>the package manifest — what the customer receives</PaneHead>}>
        <div className="grid sm:grid-cols-2 lg:grid-cols-3">
          {[
            ["05", "finding objects"],
            ["12", "evidence pairs"],
            ["05", "replay commands"],
            ["05", "origin lines"],
            ["05", "remediation scopes"],
            ["12", "retest records — 11 passed"],
            ["02", "dropped candidates"],
            ["01", "coverage statement"],
            ["01", "scope attestation"],
          ].map(([n, k]) => (
            <div key={k} className="px-4 sm:px-5 py-4 border-b border-r border-white/[0.06]">
              <p className="display-2 !text-[1.5rem] leading-none text-cream">{n}</p>
              <p className="mt-2 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 leading-[1.6]">{k}</p>
            </div>
          ))}
        </div>
        <div className="px-4 sm:px-5 py-3 border-t border-white/10">
          <p className="font-mono text-[0.625rem] text-cream-3 leading-[1.6]">
            the package is the deliverable — the dead ends travel with the findings, and the one retest
            that failed is the one that caught the regression: 12 on record, 11 passed, 1 reopened F-001.
          </p>
        </div>
      </Pane>

      {/* the format's fields */}
      <Pane head={<PaneHead>what every finding object carries — the published format</PaneHead>}>
        <KV k="identity" v="id · title · severity · cvss · cwe — the finding names itself precisely" />
        <KV k="the story" v="summary · impact · reach — what it is, what it exposes, who reaches it, in plain words" />
        <KV k="the proof" v="evidence pairs + the replay command — full requests and responses, annotated" />
        <KV k="the origin" v="file:line · the change that introduced it · the PR that fixed it" />
        <KV k="the fix" v="remediation scoped to the change — PR-shaped, not paragraphs of advice" />
        <KV k="the life" v="history + retest ledger — every state change, dated, ending only in a failed replay" />
      </Pane>

      {/* one evidence pair, rendered as it files */}
      <Pane
        head={
          <div className="flex flex-wrap items-center justify-between gap-3">
            <PaneHead>F-001 · evidence pair 02 — the finding, on record</PaneHead>
            <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">session B · not the owner</span>
          </div>
        }
      >
        <div className="grid md:grid-cols-2 divide-y md:divide-y-0 md:divide-x divide-white/[0.06]">
          <div className="px-4 sm:px-5 py-4">
            <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3 mb-2.5">the request</p>
            <pre className="font-mono text-[0.6875rem] leading-[1.6] text-cream-2 whitespace-pre-wrap">{pair.request.join("\n")}</pre>
          </div>
          <div className="px-4 sm:px-5 py-4">
            <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-err-n mb-2.5">the response — a 200 here is the finding</p>
            <pre className="font-mono text-[0.6875rem] leading-[1.6] text-cream-2 whitespace-pre-wrap">{pair.response.join("\n")}</pre>
          </div>
        </div>
        <div className="px-4 sm:px-5 py-3.5 border-t border-white/10">
          <p className="font-mono text-[0.625rem] text-cream-3 leading-[1.6]">{pair.note}</p>
          <p className="mt-2 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">
            the full five findings, evidence first: <Link href="/report" className="text-cream-2 underline underline-offset-4 decoration-nline-2 hover:text-cream">the report reader</Link> · replay them: <Link href="/demo" className="text-cream-2 underline underline-offset-4 decoration-nline-2 hover:text-cream">the instrument</Link>
          </p>
        </div>
      </Pane>

      {/* why requests, not screenshots */}
      <Pane head={<PaneHead>why the evidence is requests, not screenshots</PaneHead>}>
        <div className="px-4 sm:px-5 py-4">
          <p className="text-[0.8125rem] text-cream-2 leading-[1.7]">
            A screenshot is a claim. A request is a fact. The pair above is the entire finding&apos;s
            proof in six lines: you can read it, a tool can parse it, and the machine can replay it
            tomorrow to see if the fix held — none of which a redacted image can do. The package the
            customer receives is built to be re-executed, not admired.
          </p>
        </div>
      </Pane>

      <DeskNote>
        every number in the manifest counts the public corpus — {PACKAGE.retestRecords} among them; verify
        by counting. illustrative — Meridian is a fictional target.
      </DeskNote>
    </div>
  );
}
