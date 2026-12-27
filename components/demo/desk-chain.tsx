"use client";

/* ============================================================================
   desk-chain.tsx (chantier 173) — station 03 · verify.

   The chain, verified from the bytes: the twelve pairs are serialized
   canonically, digested with SHA-256 through WebCrypto, each block sealing
   its predecessor's digest. The verify button recomputes everything from
   the bytes in this browser and walks the result; the tamper editor forges
   one pair's bytes and the verifier names the first divergence — and the
   cascade after it.

   The walk's pacing is presentation; the verdict never is. Where WebCrypto
   is unavailable the station says so instead of pretending. The console's
   toast is gone with its shell — the verdict reads inline, where it happened.
   ========================================================================== */

import { useEffect, useMemo, useRef, useState } from "react";
import { ENGAGEMENT, FINDINGS } from "@/components/canon";
import {
  buildChain,
  verifyChain,
  webcryptoOK,
  type ChainPair,
  type ChainBlock,
  type VerifyResult,
} from "@/lib/chain";
import { Glyph } from "@/components/fx/glyphs";
import { useMotionOK } from "@/components/fx/typewriter";

/* the twelve pairs as the chain seals them, from the corpus's own bytes */
function chainPairs(): ChainPair[] {
  return FINDINGS.flatMap((f) =>
    f.evidence.map((e) => ({
      finding: f.id,
      evidence: e.id,
      label: e.label,
      tone: e.tone,
      request: [...e.request],
      response: [...e.response],
      note: e.note,
    }))
  );
}

const BW = 62, GAP = 10, BH = 52;

export function DeskChain() {
  const ok = useMotionOK();
  const pairs = useMemo(chainPairs, []);
  const [sealed, setSealed] = useState<ChainBlock[] | null>(null);
  const [working, setWorking] = useState<ChainPair[]>(pairs);
  const [forgedAt, setForgedAt] = useState<number | null>(null);
  const [editIdx, setEditIdx] = useState<number | null>(null);
  const [editText, setEditText] = useState("");
  const [result, setResult] = useState<VerifyResult | null>(null);
  const [walkTo, setWalkTo] = useState(-1);
  const [running, setRunning] = useState(false);
  const [status, setStatus] = useState<{ text: string; tone: "ok" | "err" | "warn" } | null>(null);
  const timer = useRef<number | null>(null);

  /* seal the chain once, on mount — the digests the bytes are held to */
  useEffect(() => {
    let live = true;
    if (!webcryptoOK()) return;
    buildChain(pairs, ENGAGEMENT.id).then((blocks) => {
      if (live) setSealed(blocks);
    });
    return () => {
      live = false;
    };
  }, [pairs]);

  const verify = async () => {
    if (!sealed || running) return;
    setRunning(true);
    setResult(null);
    setWalkTo(-1);
    const res = await verifyChain(sealed, working, ENGAGEMENT.id);
    setResult(res);
    /* the walk — revealing the real result block by block; the pacing is
       presentation of a verdict already computed, never the verdict */
    const step = (i: number) => {
      setWalkTo(i);
      if (i < res.perBlock.length - 1) {
        timer.current = window.setTimeout(() => step(i + 1), ok ? 260 : 0);
      } else {
        timer.current = window.setTimeout(() => {
          setRunning(false);
          if (res.firstDivergence === null) {
            setStatus({
              text: `chain verified — ${res.perBlock.length}/${res.perBlock.length} resolve from the bytes · first divergence: none`,
              tone: "ok",
            });
          } else {
            setStatus({
              text: `first divergence: e${String(res.firstDivergence + 1).padStart(2, "0")} — the forged pair, and everything sealed after it`,
              tone: "err",
            });
          }
        }, ok ? 420 : 0);
      }
    };
    step(0);
  };

  /* clean any pending walk timer */
  useEffect(() => () => {
    if (timer.current) window.clearTimeout(timer.current);
  }, []);

  const canHash = webcryptoOK();

  const openEditor = (i: number) => {
    setEditIdx(i);
    setEditText(working[i].response.join("\n"));
  };

  const forge = () => {
    if (editIdx === null) return;
    const next = working.map((p, i) =>
      i === editIdx ? { ...p, response: editText.split("\n") } : p
    );
    setWorking(next);
    setForgedAt(editIdx);
    setResult(null);
    setWalkTo(-1);
    setStatus({
      text: `e${String(editIdx + 1).padStart(2, "0")} forged — its bytes no longer match the seal; verify again and the walk will name it`,
      tone: "warn",
    });
  };

  const restore = () => {
    setWorking(pairs);
    setForgedAt(null);
    setEditIdx(null);
    setResult(null);
    setWalkTo(-1);
    setStatus({
      text: "the filed bytes restored — the chain should verify clean",
      tone: "ok",
    });
  };

  const head = sealed ? sealed[sealed.length - 1].digest : null;
  const W = pairs.length * (BW + GAP) - GAP;

  return (
    <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
      {/* the controls */}
      <div className="flex flex-wrap items-center justify-between gap-x-4 gap-y-2 mb-3">
        <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">
          the chain of custody — {pairs.length} pairs, each sha256 of its canonical bytes, each sealing the last
        </p>
        <div className="flex items-center gap-2">
          {forgedAt !== null ? (
            <button type="button" onClick={restore} className="cs-filter">
              <Glyph name="retest" size={11} /> restore the filed bytes
            </button>
          ) : null}
          <button
            type="button"
            onClick={verify}
            className="cs-filter"
            disabled={running || !sealed}
            aria-label="Verify the evidence chain from the bytes"
          >
            <Glyph name="vault" size={11} />
            {running ? "verifying…" : result && walkTo >= pairs.length - 1 ? "verified — walk again" : "verify from the bytes"}
          </button>
        </div>
      </div>

      {!canHash ? (
        <p className="font-mono text-[0.625rem] leading-[1.6] text-warn-n">
          this context has no WebCrypto — the digests cannot be computed here, and the station will not pretend they were.
        </p>
      ) : (
        <>
          {/* the blocks — real digests under every one */}
          <div className="overflow-x-auto">
            <svg
              viewBox={`0 0 ${W} ${BH + 8}`}
              width="100%"
              height={BH + 8}
              style={{ minWidth: `${W}px` }}
              role="img"
              aria-label={`The evidence chain — ${pairs.length} hash-linked blocks${result ? result.firstDivergence === null ? ", verified from the bytes" : `, first divergence at block ${result.firstDivergence + 1}` : ""}`}
              className="block"
            >
              {/* the links — each seals the previous digest */}
              {pairs.slice(0, -1).map((p, i) => {
                const shown = walkTo >= i + 1;
                const broken = result ? !result.perBlock[i] || !result.perBlock[i + 1] : false;
                const lx = i * (BW + GAP) + BW;
                return (
                  <g key={i}>
                    <line
                      x1={lx} y1={BH / 2} x2={lx + GAP} y2={BH / 2}
                      stroke={broken && shown ? "var(--color-err-n)" : shown ? "var(--color-ok-n)" : "var(--color-nline-2)"}
                      strokeWidth="1.2"
                      strokeDasharray={shown ? "none" : "2 2"}
                    />
                  </g>
                );
              })}
              {pairs.map((p, i) => {
                const shown = walkTo >= i;
                const blockOk = result ? result.perBlock[i] : null;
                const forged = forgedAt === i;
                const x = i * (BW + GAP);
                const isDiv = result?.firstDivergence === i;
                return (
                  <g
                    key={i}
                    transform={`translate(${x},0)`}
                    className="cursor-pointer"
                    onClick={() => openEditor(i)}
                  >
                    <title>{`e${String(i + 1).padStart(2, "0")} — ${p.finding} · ${p.label} · ${sealed ? sealed[i].digest.slice(0, 16) : "…"}${forged ? " · FORGED" : ""}`}</title>
                    {/* the hit target spans the whole block */}
                    <rect x="0" y="0" width={BW} height={BH} fill="transparent" />
                    <rect
                      x="0" y="0" width={BW} height={BH} rx="2"
                      fill={forged ? "rgba(255,176,132,.06)" : shown ? "rgba(241,241,243,.05)" : "transparent"}
                      stroke={forged ? "var(--color-warn-n)" : blockOk === false && shown ? "var(--color-err-n)" : shown ? "var(--color-cream)" : "var(--color-nline)"}
                      strokeWidth="1"
                    />
                    <text x={BW / 2} y={13} textAnchor="middle" fontSize="8" letterSpacing="0.12em" fill="var(--color-cream-2)" fontFamily="IBM Plex Mono, monospace">
                      e{String(i + 1).padStart(2, "0")}
                    </text>
                    {/* the digest — the block's own identity, real */}
                    <text x={BW / 2} y={24} textAnchor="middle" fontSize="7.5" letterSpacing="0.02em" fill="var(--color-cream-3)" fontFamily="IBM Plex Mono, monospace">
                      {sealed ? sealed[i].digest.slice(0, 8) : "computing"}
                    </text>
                    <text x={BW / 2} y={36} textAnchor="middle" fontSize="7" letterSpacing="0.06em" fill="var(--color-cream-3)" fontFamily="IBM Plex Mono, monospace">
                      {p.finding}
                    </text>
                    {/* the verdict rule */}
                    <rect
                      x="5" y={BH - 5} width={BW - 10} height="2"
                      fill={blockOk === false && shown ? "var(--color-err-n)" : shown && blockOk ? "var(--color-ok-n)" : forged ? "var(--color-warn-n)" : "var(--color-nline-2)"}
                      opacity={shown || forged ? 0.9 : 1}
                    />
                    {isDiv && shown ? (
                      <circle cx={BW - 6} cy={7} r="2.4" fill="var(--color-err-n)" />
                    ) : blockOk && shown ? (
                      <path d={`M${BW - 8} 5.5 l1.6 1.6 l3.2 -3.4`} fill="none" stroke="var(--color-ok-n)" strokeWidth="1.1" />
                    ) : null}
                  </g>
                );
              })}
            </svg>
          </div>

          {/* the head — what an external anchor would notarize */}
          <p className="mt-2 font-mono text-[0.625rem] leading-[1.5] text-cream-3">
            {head ? (
              <>the chain head — <span className="text-cream-2">{head.slice(0, 24)}…</span> — the digest an external anchor would notarize. {result ? (
                result.firstDivergence === null ? (
                  <span className="text-ok-n">verified: every digest resolves from the bytes, no divergence.</span>
                ) : (
                  <span className="text-err-n">
                    first divergence: e{String(result.firstDivergence + 1).padStart(2, "0")} — {pairs[result.firstDivergence].finding} · {pairs[result.firstDivergence].label}
                    {result.verifiedCount < pairs.length ? ` — ${result.verifiedCount} of ${pairs.length} resolve; the rest carry the break forward.` : ""}
                  </span>
                )
              ) : (
                "each block seals the previous digest — the verify walk recomputes all of it from the bytes, here."
              )}</>
            ) : (
              "sealing the chain…"
            )}
          </p>

          {/* the inline status — where the verdict reads */}
          {status ? (
            <p
              className={`mt-2 font-mono text-[0.6875rem] leading-[1.5] ${status.tone === "ok" ? "text-ok-n" : status.tone === "err" ? "text-err-n" : "text-warn-n"}`}
              aria-live="polite"
            >
              {status.text}
            </p>
          ) : null}

          {/* the tamper editor — the integrity argument, answered by experiment */}
          <div className="mt-4 border border-nline rounded-[3px] bg-night-2 p-4">
            <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-2">
              the forge — the integrity argument, answered by experiment
            </p>
            {editIdx === null ? (
              <p className="font-mono text-[0.6875rem] leading-[1.6] text-cream-3">
                click any block above to open its response bytes in an editor. forge one — change a 200 to a 403, move a line — and verify again: the walk will name
                that block as the first divergence, and every block sealed after it breaks with it, because each seals its predecessor&apos;s digest. tampering with
                history is detectable; that is the whole claim, demonstrated rather than asserted.
              </p>
            ) : (
              <div className="space-y-2.5">
                <p className="font-mono text-[0.625rem] text-cream-2">
                  e{String(editIdx + 1).padStart(2, "0")} — {working[editIdx].finding} · {working[editIdx].label} — the response bytes, editable
                </p>
                <textarea
                  value={editText}
                  onChange={(e) => setEditText(e.target.value)}
                  rows={Math.min(8, Math.max(3, editText.split("\n").length))}
                  spellCheck={false}
                  className="w-full font-mono text-[0.6875rem] leading-[1.55] text-cream-2 bg-night border border-nline-2 rounded-[3px] p-3 focus:outline-none focus-visible:border-cream-3"
                  aria-label="The selected pair's response bytes, editable"
                />
                <div className="flex flex-wrap items-center gap-2">
                  <button type="button" onClick={forge} className="cs-filter">forge this pair</button>
                  <button type="button" onClick={() => setEditIdx(null)} className="cs-filter">close the editor</button>
                  <span className="font-mono text-[0.5625rem] uppercase tracking-[0.1em] text-cream-3">
                    the canonical form seals {working[editIdx].request.length} request lines + these + the note — every byte counts
                  </span>
                </div>
              </div>
            )}
            <p className="mt-3 font-mono text-[0.5625rem] leading-[1.5] text-cream-3">
              the editor runs on a working copy in this browser — the sealed digests above stay the filed ones, exactly as a store would hold them.
            </p>
          </div>
        </>
      )}
    </div>
  );
}
