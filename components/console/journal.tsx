"use client";

/* ============================================================================
   journal.tsx (chantier 149) — the run journal as a player. The interactive
   operational console: play / pause / speed / restart, lines landing with
   their stamps and phase tags, the request odometer running beside, phase
   filters over the landed rows. Reduced motion renders the full journal
   statically — the log is never hidden behind motion.
   ========================================================================== */

import { useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { useMotionOK } from "@/components/fx/typewriter";
import { toast } from "@/components/console/shell";
import { FINDINGS } from "@/components/canon";

type JLine = { stamp: string; phase: string; text: string; tone?: "err" | "acid" | "dim" };
const PHASES = ["ALL", "MAP", "PROBE", "PROVE", "CHAIN", "FILE", "RETEST"] as const;

/* the finding a journal line touches — filed (FILE), proven (PROVE) or
   replayed (RETEST) — the line opens its proof inline */
function findingInLine(text: string): string | null {
  const m = text.match(/F-00[1-5]/);
  return m ? m[0] : null;
}

/* the inline proof — the buyer panel's own ask: from a journal row, the raw
   request and response of the finding's first evidence pair, in place */
function InlineProof({ fid }: { fid: string }) {
  const f = FINDINGS.find((x) => x.id === fid);
  if (!f || !f.evidence.length) return null;
  const ev = f.evidence[0];
  return (
    <div className="grid md:grid-cols-2 gap-px bg-nline border border-nline rounded-[3px] overflow-hidden my-1.5">
      <div className="bg-night p-3 min-w-0">
        <p className="cs-tick mb-1.5 text-warn-n">the request — {f.id} · {ev.label.split("—")[0].trim()}</p>
        <pre className="font-mono text-[0.625rem] leading-[1.55] text-cream-2 whitespace-pre-wrap break-all">{ev.request.join("\n")}</pre>
      </div>
      <div className="bg-night p-3 min-w-0">
        <p className="cs-tick mb-1.5 text-ok-n">the response</p>
        <pre className="font-mono text-[0.625rem] leading-[1.55] text-cream-2 whitespace-pre-wrap break-all">{ev.response.join("\n")}</pre>
      </div>
      <div className="md:col-span-2 bg-night px-3 py-2 border-t border-nline flex flex-wrap items-center justify-between gap-2">
        <p className="font-mono text-[0.625rem] text-cream-3">{ev.note}</p>
        <Link href={`/console/findings/${fid.toLowerCase()}`} className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-2 hover:text-cream shrink-0">
          the full case ↗
        </Link>
      </div>
    </div>
  );
}

export function JournalPlayer({
  runId,
  lines,
  requests,
}: {
  runId: string;
  lines: JLine[];
  requests: string;
}) {
  const ok = useMotionOK();
  const [played, setPlayed] = useState(ok ? 0 : lines.length);
  const [playing, setPlaying] = useState(false);
  const [speed, setSpeed] = useState(1);
  const [filter, setFilter] = useState<(typeof PHASES)[number]>("ALL");
  const [proof, setProof] = useState<string | null>(null); /* the finding whose pair is open inline */
  const boxRef = useRef<HTMLDivElement | null>(null);
  const lastRef = useRef<HTMLDivElement | null>(null);
  const doneRef = useRef(false);

  const target = requests.replace(/,/g, "");
  const numeric = /^\d+$/.test(target) ? parseInt(target, 10) : null;
  const progress = played / lines.length;
  const pct = Math.round(progress * 100);

  /* autoplay when the player scrolls into view — the run starts happening */
  useEffect(() => {
    if (!ok) return;
    const el = boxRef.current;
    if (!el) return;
    const io = new IntersectionObserver(
      (es) => es.forEach((e) => e.isIntersecting && setPlaying(true)),
      { threshold: 0.35 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, [ok]);

  /* the ticker — one row lands per beat; 1x is a read-aloud pace */
  useEffect(() => {
    if (!playing || !ok) return;
    if (played >= lines.length) {
      setPlaying(false);
      if (!doneRef.current) {
        doneRef.current = true;
        toast(`${runId} — journal complete, ${lines.length} rows on the record`);
      }
      return;
    }
    const id = window.setTimeout(() => setPlayed((p) => Math.min(p + 1, lines.length)), 950 / speed);
    return () => window.clearTimeout(id);
  }, [playing, played, ok, speed, lines.length, runId]);

  /* keep the newest line in view while playing */
  useEffect(() => {
    if (playing) lastRef.current?.scrollIntoView({ block: "nearest" });
  }, [played, playing]);

  const shown = useMemo(
    () => lines.slice(0, played).filter((l) => filter === "ALL" || l.phase === filter),
    [lines, played, filter]
  );

  const counts = useMemo(() => {
    const m = new Map<string, number>();
    for (const l of lines) m.set(l.phase, (m.get(l.phase) ?? 0) + 1);
    return m;
  }, [lines]);

  return (
    <div ref={boxRef} className="border border-nline rounded-[3px] bg-night-2 overflow-hidden">
      {/* -------------------------------------------------------- the controls -- */}
      <div className="flex flex-wrap items-center gap-x-4 gap-y-2 px-3.5 py-2.5 border-b border-nline bg-night">
        <button
          type="button"
          onClick={() => {
            if (played >= lines.length) {
              setPlayed(0);
              doneRef.current = false;
            }
            setPlaying((p) => !p);
          }}
          className="flex items-center gap-2 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream hover:text-cream border border-nline-2 rounded-[3px] px-2.5 py-1.5 hover:border-cream-3 transition-colors"
        >
          {playing ? (
            <>
              <span aria-hidden="true" className="inline-flex gap-[3px] items-end h-[9px]">
                <i className="w-[3px] h-full bg-cream" /><i className="w-[3px] h-[4px] bg-cream" /><i className="w-[3px] h-full bg-cream" />
              </span>
              pause
            </>
          ) : (
            <>
              <span aria-hidden="true" className="w-0 h-0 border-y-[4px] border-y-transparent border-l-[6px] border-l-cream" />
              {played >= lines.length ? "replay" : played > 0 ? "resume" : "play the journal"}
            </>
          )}
        </button>
        <div className="flex items-center gap-1" role="group" aria-label="Playback speed">
          {[1, 2, 4].map((s) => (
            <button
              key={s}
              type="button"
              aria-pressed={speed === s}
              onClick={() => setSpeed(s)}
              className={`font-mono text-[0.5625rem] tracking-[0.08em] px-1.5 py-1 rounded-[2px] transition-colors ${speed === s ? "text-cream bg-white/[0.08]" : "text-cream-3 hover:text-cream-2"}`}
            >
              {s}×
            </button>
          ))}
        </div>
        <button
          type="button"
          onClick={() => {
            setPlayed(0);
            setPlaying(false);
            doneRef.current = false;
          }}
          className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 hover:text-cream"
        >
          reset
        </button>
        {/* the honesty chip — the panel's ask: replay, never live */}
        <span className="chip chip-neutral !py-0.5 !px-1.5 !text-[0.5625rem] !tracking-[0.1em]">
          <span className="chip-dot" aria-hidden="true" />
          replayed — not live
        </span>
        {/* the odometer — requests as they accumulate (run 041 only) */}
        {numeric !== null ? (
          <p className="ml-auto font-mono text-[0.625rem] text-cream-3 tabular-nums" title={`${pct}% of the journal on screen`}>
            <span className="text-cream">{Math.max(1, Math.round(numeric * progress)).toLocaleString("en-US")}</span> / {requests} requests
          </p>
        ) : (
          <p className="ml-auto font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">
            {played}/{lines.length} rows
          </p>
        )}
      </div>

      {/* the progress rail — how much of the record has landed (chantier 150) */}
      <div className="h-px bg-nline relative overflow-hidden" aria-hidden="true">
        <span
          className="block h-full bg-cream origin-left"
          style={{ transform: `scaleX(${progress})`, transition: "transform .45s var(--ease-harch, ease-out)" }}
        />
      </div>

      {/* --------------------------------------------------------- the filters -- */}
      <div className="flex flex-wrap items-center gap-1.5 px-3.5 py-2.5 border-b border-nline">
        {PHASES.map((p) => {
          const n = p === "ALL" ? lines.length : counts.get(p) ?? 0;
          if (p !== "ALL" && !n) return null;
          return (
            <button key={p} type="button" aria-pressed={filter === p} onClick={() => setFilter(p)} className="cs-filter">
              {p.toLowerCase()}
              <span className="n">{n}</span>
            </button>
          );
        })}
      </div>

      {/* ------------------------------------------------------------ the log -- */}
      <div className="max-h-[26rem] overflow-y-auto py-2 px-1" role="log" aria-label={`${runId} journal`}>
        {shown.map((l, i) => {
          const fid = findingInLine(l.text);
          const canProve = fid !== null && ["FILE", "PROVE", "RETEST"].includes(l.phase);
          return (
            <div key={`${i}-${l.stamp}`} ref={i === shown.length - 1 ? lastRef : undefined}>
              <div className={`cs-jline ${l.tone ?? ""}`}>
                <span className="st">{l.stamp}</span>
                <span className="ph">{l.phase}</span>
                <span className="tx">
                  {l.text}
                  {canProve ? (
                    <button
                      type="button"
                      onClick={() => setProof(proof === fid ? null : fid)}
                      aria-expanded={proof === fid}
                      className="ml-2.5 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-2 hover:text-cream underline underline-offset-2 decoration-nline-2"
                    >
                      {proof === fid ? "close the proof" : "the proof ↓"}
                    </button>
                  ) : null}
                </span>
              </div>
              {canProve && proof === fid ? <InlineProof fid={fid as string} /> : null}
            </div>
          );
        })}
        {played < lines.length ? (
          <div className="cs-jline">
            <span className="st">…</span>
            <span className="ph" />
            <span className="tx text-cream-3">
              {playing ? <span className="caret" aria-hidden="true" /> : "paused — the record is append-only; rows land in order"}
            </span>
          </div>
        ) : (
          <div className="cs-jline dim">
            <span className="st">—</span>
            <span className="ph">END</span>
            <span className="tx">
              journal complete — {lines.length} rows, every line scope-checked before it fired
            </span>
          </div>
        )}
      </div>
    </div>
  );
}
