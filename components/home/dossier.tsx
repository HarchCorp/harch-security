import Link from "next/link";
import { Reveal } from "@/components/reveal";
import { Btn } from "@/components/ui";
import { Corners } from "@/components/fx/corners";
import { findingById } from "@/components/canon";

/* Chantier 145 — « The finding, filed. » The kill chain tells F-001's story
   in four steps; this band closes the section with the artifact that story
   ends in: the filed dossier, on paper, dense, every claim a record.

   This is the money shot the reference class leads with — XBOW's "every
   finding is a working exploit" evidence card, Trident's attack-path card
   with the PoC and the exact line of code. Harch's version, honest by
   design: the evidence pairs are the canon's own (F-001, IDOR 8.2), the
   custody chain is kept (found → fixed → came back → retest), and the
   standard strip says out loud what makes a finding a finding.

   All data from components/canon.ts — the single source of truth. */

const F = findingById("F-001")!;

/* paper-side chips — the dossier sits inside the night kill-chain section,
   so the .night chip overrides would wash out on paper; these carry the
   paper-side tokens explicitly (chantier 145 fix) */
function PChip({ tone, children }: { tone: "warn" | "neutral" | "acid"; children: React.ReactNode }) {
  const style: React.CSSProperties =
    tone === "warn"
      ? { color: "var(--color-warn)", borderColor: "color-mix(in srgb, var(--color-warn) 45%, transparent)", background: "color-mix(in srgb, var(--color-warn) 10%, transparent)" }
      : tone === "acid"
        ? { color: "#fff", borderColor: "var(--color-acid)", background: "var(--color-acid)" }
        : { color: "var(--color-ink-2)", borderColor: "var(--color-hairline-2)", background: "color-mix(in srgb, var(--color-ink-3) 6%, transparent)" };
  return (
    <span className="chip !text-[0.5625rem] !py-0.5 !px-1.5" style={style}>
      {children}
    </span>
  );
}

/* the five clauses of the proof standard */
const STANDARD = [
  "the exploit worked",
  "two sessions reproduced it",
  "the origin line is named",
  "the fix is one line",
  "the retest says so",
];

/* the custody chain — the life of the finding, kept honest */
const CUSTODY = [
  { k: "found", v: "run 041 · 68 days ago", tone: "err" },
  { k: "fixed", v: "PR #512 · Nov 11 — scope by orgId", tone: "ok" },
  { k: "came back", v: "the check was reverted in a refactor", tone: "err" },
  { k: "retest", v: "today · 2m — replaying the proof", tone: "live" },
] as const;

export function Dossier() {
  return (
    <Reveal delay={140} className="mt-14 lg:mt-20">
      {/* the band's header — one line, two tones, the artifact claim */}
      <div className="grid lg:grid-cols-[1.75fr_1fr] gap-6 lg:gap-14 items-end mb-8">
        <h3 className="display-3 !text-[clamp(1.5rem,2.6vw,2.125rem)] !tracking-[-0.02em] text-cream">
          The finding, <span className="text-cream-2">filed.</span>
        </h3>
        <p className="text-small text-cream-3 leading-relaxed max-w-[26rem]">
          The story above ends as a record in your queue — evidence pairs, the
          origin line, the custody chain, the retest verdict. Nothing here is a
          claim you have to trust.
        </p>
      </div>

      {/* the dossier — a paper artifact on the night field */}
      <div className="relative rounded-[5px] border border-white/10 bg-paper text-ink shadow-[0_40px_90px_-36px_rgba(0,0,0,0.55)] overflow-hidden">
        <Corners color="var(--color-hairline-2)" />
        <div className="grid lg:grid-cols-[1.25fr_1fr]">
          {/* ------------------------------------------------ the evidence -- */}
          <div className="border-b lg:border-b-0 lg:border-r border-hairline px-5 sm:px-7 py-6 sm:py-7">
            <p className="font-mono text-[0.625rem] tracking-[0.16em] uppercase text-ink-3 mb-4 flex items-center justify-between gap-3">
              <span>Evidence — two sessions, four requests</span>
              <span className="text-ink-2 border border-hairline rounded-[2px] px-1.5 py-px whitespace-nowrap shrink-0">F-001</span>
            </p>
            {F.evidence.slice(0, 2).map((ev, i) => (
              <div key={ev.id} className={i > 0 ? "mt-5 pt-5 border-t border-hairline" : ""}>
                <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase mb-2 flex items-center gap-2">
                  <span
                    className={`inline-block w-[6px] h-[6px] rounded-[1px] ${ev.tone === "err" ? "bg-err" : "bg-ok"}`}
                    aria-hidden="true"
                  />
                  <span className={ev.tone === "err" ? "text-err" : "text-ink-2"}>{ev.label}</span>
                </p>
                <pre className="font-mono text-[0.6875rem] leading-[1.75] text-ink-2 whitespace-pre overflow-x-auto break-normal">
                  {ev.request.join("\n")}
                  {"\n"}
                  <span className={ev.tone === "err" ? "text-err" : "text-ok"}>
                    {ev.response.slice(0, 1)}
                  </span>
                  {"\n"}
                  <span className="text-ink-3">{ev.response.slice(1).join("\n")}</span>
                </pre>
                <p className="mt-2.5 font-mono text-[0.625rem] leading-relaxed text-ink-3">
                  {ev.note}
                </p>
              </div>
            ))}
            {/* the one-line replay — the finding in a single curl */}
            <div className="mt-5 pt-4 border-t border-hairline">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3 mb-1.5">
                Replay it — one line
              </p>
              <pre className="font-mono text-[0.6875rem] leading-[1.7] text-ink-2 whitespace-pre overflow-x-auto break-normal">{F.replayCmd}</pre>
            </div>
          </div>

          {/* ------------------------------------------------- the record -- */}
          <div className="px-5 sm:px-7 py-6 sm:py-7">
            <p className="font-mono text-[0.625rem] tracking-[0.16em] uppercase text-ink-3 mb-4">The record</p>
            <p className="font-display text-[1.0625rem] leading-snug text-ink">
              {F.title}
            </p>
            <div className="mt-3 flex flex-wrap gap-2">
              <PChip tone="warn">high · 8.2</PChip>
              <PChip tone="neutral">{F.cwe}</PChip>
              <PChip tone="neutral">came back</PChip>
            </div>

            {/* the origin — the exact line */}
            <div className="mt-5 border border-hairline rounded-[2px] bg-paper-2/70 px-3.5 py-3">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3 mb-1.5">Origin</p>
              <p className="font-mono text-[0.6875rem] text-ink">
                {F.code.file}<span className="text-ink-2">:{F.code.line}</span>
              </p>
              <p className="font-mono text-[0.5625rem] text-ink-3 mt-1.5">
                introduced by <span className="text-ink-2">{F.code.introducedIn}</span> · the object check, missing
              </p>
            </div>

            {/* the custody chain */}
            <div className="mt-5">
              <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3 mb-2.5">Custody — the chain is kept</p>
              <ul className="font-mono text-[0.6875rem] leading-[2]">
                {CUSTODY.map((c) => (
                  <li key={c.k} className="flex gap-3">
                    <span className="w-[5.5rem] shrink-0 text-ink-3">{c.k}</span>
                    <span className={c.tone === "err" ? "text-err" : c.tone === "live" ? "text-ink-2" : "text-ink-2"}>
                      {c.tone === "live" && (
                        <i className="w-1.5 h-1.5 rounded-full bg-acid h-blink inline-block mr-1.5 -mt-px" aria-hidden="true" />
                      )}
                      {c.v}
                    </span>
                  </li>
                ))}
              </ul>
            </div>

            {/* the verdict */}
            <div className="mt-5 pt-4 border-t border-hairline flex items-center justify-between gap-3 flex-wrap">
              <p className="font-mono text-[0.6875rem] text-ink">
                verdict <span className="text-err">stays open</span>
              </p>
              <PChip tone="acid">evidence · reproducible</PChip>
            </div>
          </div>
        </div>

        {/* the proof standard — what makes a finding a finding */}
        <div className="border-t border-hairline bg-paper-2/60 px-5 sm:px-7 py-4">
          <div className="flex flex-wrap items-center gap-x-2 gap-y-2">
            <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-ink-3 mr-2 shrink-0">
              A finding counts when
            </p>
            {STANDARD.map((s, i) => (
              <span key={s} className="font-mono text-[0.625rem] text-ink-2 flex items-center gap-1.5">
                <span className="w-[5px] h-[5px] bg-acid inline-block" aria-hidden="true" />
                {s}
                {i < STANDARD.length - 1 && <span className="text-hairline-2 ml-1.5" aria-hidden="true">·</span>}
              </span>
            ))}
          </div>
        </div>
      </div>

      {/* the replay CTA — chantier 144's instrument, one click away */}
      <div className="mt-6 flex flex-wrap items-center justify-between gap-4">
        <Btn href="/demo" variant="primary">
          Replay this proof yourself
        </Btn>
        <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
          The walkthrough — the same finding, step by step, on /demo
        </p>
      </div>
    </Reveal>
  );
}
