"use client";

/* Station 04 — the review. The five findings as the customer's queue:
   review states and owners from the canon, the selected finding's review
   object below, and the challenge workflow — the one act a reviewer has that
   the machine answers with proof. Cross-station links use the desk's own
   hash anchors (#retest, #export) — real deep links. */

import { useState } from "react";
import { FINDINGS, REVIEW_QUEUE, findingById, type Finding } from "@/components/canon";
import { Pane, PaneHead, KV, DeskNote } from "@/components/desk/blocks";

const SEV_TONE: Record<string, "critical" | "high" | "neutral"> = {
  critical: "critical",
  high: "high",
  medium: "neutral",
  low: "neutral",
};

export function ReviewStation() {
  const [sel, setSel] = useState("F-002");
  const [challenging, setChallenging] = useState(false);
  const [reason, setReason] = useState("");
  const [filed, setFiled] = useState(false);
  const f = findingById(sel) ?? FINDINGS[0];
  const row = REVIEW_QUEUE.find((r) => r.id === sel) ?? REVIEW_QUEUE[0];

  const evidenceN = f.evidence.length;

  return (
    <div className="space-y-5">
      {/* the queue */}
      <div>
        <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1 mb-3">
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
            the queue — 05 findings, ordered as the customer works them
          </p>
          <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
            nothing enters on a maybe — admission is the clean replay, twice
          </p>
        </div>
        <div className="border border-white/10 rounded-[3px] bg-night divide-y divide-white/[0.06] overflow-hidden">
          {FINDINGS.map((fd) => {
            const r = REVIEW_QUEUE.find((q) => q.id === fd.id)!;
            const on = fd.id === sel;
            return (
              <button
                key={fd.id}
                type="button"
                onClick={() => {
                  setSel(fd.id);
                  setChallenging(false);
                  setFiled(false);
                }}
                aria-current={on ? "true" : undefined}
                className={`w-full text-left px-4 sm:px-5 py-3.5 transition-colors border-l-2 ${
                  on ? "border-acid-night bg-white/[0.04]" : "border-transparent hover:bg-white/[0.02]"
                }`}
              >
                <div className="flex items-center justify-between gap-3 mb-1.5">
                  <p className={`font-mono text-[0.75rem] ${on ? "text-acid-night" : "text-cream"}`}>{fd.id}</p>
                  <span className={`chip chip-${SEV_TONE[fd.severity]} !text-[0.5625rem] !py-0.5 !px-1.5`}>
                    <span className="chip-dot" aria-hidden="true" />
                    {fd.severity} {fd.cvss}
                  </span>
                </div>
                <p className="text-[0.875rem] text-cream-2 leading-[1.45] mb-1.5">{fd.title}</p>
                <p
                  className={`font-mono text-[0.625rem] leading-[1.5] ${
                    r.tone === "ok" ? "text-ok-n" : r.tone === "err" ? "text-err-n" : "text-warn-n"
                  }`}
                >
                  {r.reviewState}
                </p>
                <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3 mt-1.5">
                  first seen {fd.firstSeen} · owner {r.owner}
                </p>
              </button>
            );
          })}
        </div>
      </div>

      {/* the selected finding's review object */}
      <Pane
        head={
          <div className="flex flex-wrap items-center justify-between gap-3">
            <PaneHead>{f.id} — the review object</PaneHead>
            <span className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
              owner: {row.owner}
            </span>
          </div>
        }
      >
        <KV
          k="the severity"
          v={
            <>
              {f.severity} {f.cvss} · {f.cwe} — the machine&apos;s measurement. Challenge it in writing;
              the challenge goes on the record.
            </>
          }
        />
        <KV
          k="the validation"
          v={
            <>
              {String(evidenceN).padStart(2, "0")} evidence pairs on file — full requests and responses,
              replayable at /demo. The proof is the pair; the pair is the ticket.
            </>
          }
        />
        <KV k="the routing" v={<>routed to {row.owner} — the day after the proof; owners are named, not assumed</>} />
        <KV
          k="the fix"
          v={f.code.fixedIn}
          tone={f.status === "fixed" ? "ok" : undefined}
        />
        <KV
          k="the retest"
          v={f.status === "fixed" ? "passed — the replay fails; closed and staying closed" : "armed — standing, not requested; it fires the day the fix lands"}
          tone={f.status === "fixed" ? "ok" : "acid"}
        />
      </Pane>

      {/* the actions + the challenge workflow */}
      <div className="flex flex-wrap gap-3">
        <button
          type="button"
          onClick={() => setChallenging((v) => !v)}
          aria-expanded={challenging}
          className="font-mono text-[0.625rem] tracking-[0.12em] uppercase border rounded-[2px] px-3 py-2 text-cream-2 border-white/15 hover:text-cream hover:border-cream-2 transition-colors"
        >
          {challenging ? "close the challenge" : "challenge the severity"}
        </button>
        <a
          href="#retest"
          className="font-mono text-[0.625rem] tracking-[0.12em] uppercase border rounded-[2px] px-3 py-2 text-cream-2 border-white/15 hover:text-cream hover:border-cream-2 transition-colors inline-flex items-center"
        >
          the retest, standing →
        </a>
        <a
          href="/console/workbench#wb-severity"
          className="font-mono text-[0.625rem] tracking-[0.12em] uppercase border rounded-[2px] px-3 py-2 text-cream-2 border-white/15 hover:text-cream hover:border-cream-2 transition-colors inline-flex items-center"
        >
          argue it in arithmetic — the workbench →
        </a>
        <a
          href="#export"
          className="font-mono text-[0.625rem] tracking-[0.12em] uppercase border rounded-[2px] px-3 py-2 text-cream-2 border-white/15 hover:text-cream hover:border-cream-2 transition-colors inline-flex items-center"
        >
          export this finding →
        </a>
      </div>

      {challenging && (
        <Pane head={<PaneHead>the challenge — reference implementation</PaneHead>}>
          <div className="px-4 sm:px-5 py-4 space-y-3.5">
            <p className="text-[0.8125rem] text-cream-2 leading-[1.65]">
              A reviewer disputes a severity in writing. The platform&apos;s answer is proof, not
              negotiation: the machine either <span className="text-cream">re-proves with a fresh session
              pair</span> — and the severity stands with new evidence on the record — or{" "}
              <span className="text-cream">re-scores with the reason filed</span> beside it. Either way the
              queue shows the change and the record keeps both readings.
            </p>
            <label htmlFor="challenge-reason" className="block font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
              the reason — as the customer writes it
            </label>
            <textarea
              id="challenge-reason"
              rows={2}
              value={reason}
              onChange={(e) => setReason(e.target.value)}
              placeholder="e.g. the exposed exports are quarterly, not live data — does the reach justify critical?"
              className="w-full bg-night border border-white/15 rounded-[2px] px-3 py-2.5 font-mono text-[0.75rem] text-cream placeholder:text-cream-3/60 focus:outline-none focus:border-acid-night/60"
            />
            <div className="flex flex-wrap items-center gap-4">
              <button
                type="button"
                onClick={() => setFiled(true)}
                disabled={!reason.trim()}
                className="font-mono text-[0.625rem] tracking-[0.12em] uppercase border rounded-[2px] px-3 py-2 disabled:opacity-40 disabled:cursor-not-allowed bg-acid-night text-night border-transparent font-medium hover:opacity-90 transition-opacity"
              >
                file the challenge
              </button>
              <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">
                {filed ? "filed — in the demonstration, nothing is stored" : "demonstration — the form works, nothing is stored"}
              </p>
            </div>
            {filed && (
              <p className="border-l-2 border-acid-night pl-3.5 text-[0.8125rem] text-cream-2 leading-[1.65]">
                In the demonstration corpus no severity was ever challenged — every finding&apos;s score is
                the machine&apos;s, unchallenged, on the record. And the standing proof the machine
                challenges itself: C-017 was its own candidate, and it dropped it when the clean replay
                failed. The pilot&apos;s queue answers challenges with fresh proof — the same standard,
                applied to disagreement.
              </p>
            )}
          </div>
        </Pane>
      )}

      <DeskNote>
        illustrative — Meridian is a fictional target; the queue is the format being built for cohort 01.
      </DeskNote>
    </div>
  );
}
