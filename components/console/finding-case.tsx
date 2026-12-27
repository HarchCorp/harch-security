"use client";

/* ============================================================================
   finding-case.tsx — the case as the operator works it: the queue stays in
   the master column, the case mounts beside it — the mail-app grammar. The
   case itself is the finding object in full: the proof, the path, the fix,
   the custody — every cross-link wired (the run that filed it, the evidence
   it rests on, the desk&apos;s review of it).
   ========================================================================== */

import { useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { FINDINGS, type Finding } from "@/components/canon";
import { toast } from "@/components/console/shell";

const SEV_DOT: Record<string, string> = { critical: "bg-err-n", high: "bg-warn-n", medium: "bg-cream-2", low: "bg-cream-3" };
const SEV_TEXT: Record<string, string> = { critical: "text-err-n", high: "text-warn-n", medium: "text-cream-2", low: "text-cream-3" };

/* ------------------------------------------------------------- master list -- */

function Master({ current }: { current: string }) {
  const router = useRouter();
  return (
    <div className="hidden lg:flex flex-col w-[16rem] shrink-0 border-r border-nline">
      <p className="px-4 pt-4 pb-2 font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the queue</p>
      <ul className="flex-1 overflow-y-auto max-h-[70vh]">
        {FINDINGS.map((f) => {
          const on = f.id.toLowerCase() === current;
          return (
            <li key={f.id}>
              <button
                type="button"
                onClick={() => router.push(`/console/findings/${f.id.toLowerCase()}`)}
                aria-current={on ? "true" : undefined}
                className={`w-full text-left px-4 py-3 border-l-2 transition-colors group ${
                  on ? "border-acid-night bg-white/[0.06]" : "border-transparent hover:bg-white/[0.035]"
                }`}
              >
                <p className="flex items-center gap-2 font-mono text-[0.6875rem]">
                  <i className={`w-1.5 h-1.5 rounded-[1px] flex-none ${SEV_DOT[f.severity]}`} aria-hidden="true" />
                  <span className={on ? "text-cream" : "text-cream-2 group-hover:text-cream transition-colors"}>{f.id}</span>
                  <span className={`text-[0.5625rem] uppercase tracking-[0.1em] ${f.status === "open" ? "text-err-n" : f.status === "came-back" ? "text-warn-n" : "text-ok-n"}`}>
                    {f.status}
                  </span>
                </p>
                <p className={`mt-1.5 font-mono text-[0.625rem] leading-[1.4] line-clamp-2 ${on ? "text-cream-2" : "text-cream-3 group-hover:text-cream-2 transition-colors"}`}>{f.title}</p>
              </button>
            </li>
          );
        })}
      </ul>
      <div className="px-4 py-3 border-t border-nline">
        <Link
          href="/console/findings"
          className="inline-flex items-center gap-2 border border-nline rounded-[3px] px-2.5 py-1.5 font-mono text-[0.625rem] tracking-[0.08em] uppercase text-cream-2 hover:text-cream hover:border-nline-2 transition-colors"
        >
          ← the full queue — the filters live there
        </Link>
      </div>
    </div>
  );
}

/* ------------------------------------------------------------ evidence pair -- */

function PairView({ ev, fid }: { ev: Finding["evidence"][number]; fid: string }) {
  const [open, setOpen] = useState(false);
  return (
    <div className="border border-nline rounded-[3px] overflow-hidden bg-night">
      <button
        type="button"
        onClick={() => setOpen((o) => !o)}
        aria-expanded={open}
        className="w-full flex items-center justify-between gap-3 px-3.5 py-2.5 text-left hover:bg-white/[0.02] transition-colors"
      >
        <span className="flex items-center gap-2.5 font-mono text-[0.7188rem] min-w-0">
          <i className={`w-1.5 h-1.5 rounded-full flex-none ${ev.tone === "err" ? "bg-err-n" : "bg-ok-n"}`} aria-hidden="true" />
          <span className="text-cream-2 truncate">{ev.label}</span>
        </span>
        <span className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 shrink-0">{open ? "close" : "read the pair"}</span>
      </button>
      {open ? (
        <div className="grid md:grid-cols-2 gap-px bg-nline border-t border-nline">
          <div className="bg-night-2 p-3.5 min-w-0">
            <p className="cs-tick mb-2 text-warn-n">the request</p>
            <pre className="font-mono text-[0.625rem] leading-[1.55] text-cream-2 whitespace-pre-wrap break-all">{ev.request.join("\n")}</pre>
          </div>
          <div className="bg-night-2 p-3.5 min-w-0">
            <p className="cs-tick mb-2 text-ok-n">the response</p>
            <pre className="font-mono text-[0.625rem] leading-[1.55] text-cream-2 whitespace-pre-wrap break-all">{ev.response.join("\n")}</pre>
          </div>
          <div className="md:col-span-2 bg-night-2 px-3.5 py-2.5 border-t border-nline">
            <p className="font-mono text-[0.625rem] leading-[1.5] text-cream-3">
              <span className="text-cream-2">the note —</span> {ev.note}
            </p>
          </div>
        </div>
      ) : null}
    </div>
  );
}

/* ---------------------------------------------------------------- the case -- */

const TABS = ["the proof", "the path", "the fix", "the custody"] as const;

export function FindingCase({ id }: { id: string }) {
  const f = FINDINGS.find((x) => x.id.toLowerCase() === id);
  const [tab, setTab] = useState<(typeof TABS)[number]>("the proof");
  if (!f) {
    return (
      <div className="px-6 py-10">
        <p className="font-mono text-[0.75rem] text-cream-3">no such finding — {id} is not in the corpus.</p>
        <Link href="/console/findings" className="btn btn-ghost mt-4">back to the queue</Link>
      </div>
    );
  }

  const filedBy = f.firstSeen.split("·")[0].trim(); // "run 041" / "run 052"

  return (
    <div className="flex min-h-0">
      <Master current={id} />
      <div className="flex-1 min-w-0 px-4 sm:px-6 lg:px-7 py-6">
        {/* ---------------------------------------------------------- the head -- */}
        <div className="mb-5">
          <div className="flex flex-wrap items-start justify-between gap-x-8 gap-y-3">
            <div className="min-w-0">
              <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-2">
                {f.id} · filed by {filedBy} · {f.firstSeen.split("·")[1]?.trim() ?? f.firstSeen}
              </p>
              <h1 className="font-display font-medium text-[1.25rem] sm:text-[1.5rem] leading-[1.2] text-cream text-wrap:balance">{f.title}</h1>
            </div>
            <div className="flex flex-wrap items-center gap-2">
              <span className={`chip ${f.severity === "critical" ? "chip-critical" : f.severity === "high" ? "chip-high" : "chip-neutral"} !text-[0.625rem]`}>
                <span className="chip-dot" aria-hidden="true" /> {f.severity} · cvss {f.cvss}
              </span>
              <span className="chip chip-neutral !text-[0.625rem]">{f.cwe}</span>
              <span className={`chip ${f.status === "open" ? "chip-critical" : f.status === "came-back" ? "chip-high" : "chip-ok"} !text-[0.625rem]`}>
                <span className="chip-dot" aria-hidden="true" /> {f.status === "came-back" ? "came back" : f.status}
              </span>
            </div>
          </div>
          <p className="mt-3 font-mono text-[0.75rem] leading-[1.6] text-cream-3">{f.summary}</p>
        </div>

        {/* ------------------------------------------------------- the object -- */}
        <div className="grid sm:grid-cols-2 xl:grid-cols-4 gap-3 mb-5 cs-stagger">
          {[
            { l: "endpoint", v: f.endpoint },
            { l: "component", v: f.component },
            { l: "evidence pairs", v: `${String(f.evidence.length).padStart(2, "0")} on file` },
            { l: "origin", v: `${f.code.file}:${f.code.line}` },
          ].map((t, i) => (
            <div key={t.l} style={{ ["--si" as string]: String(i) }}>
              <div className="cs-tile h-full">
                <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-2">{t.l}</p>
                <p className="font-mono text-[0.75rem] leading-[1.4] text-cream-2 break-all">{t.v}</p>
              </div>
            </div>
          ))}
        </div>

        {/* ---------------------------------------------------------- the tabs -- */}
        <div className="flex flex-wrap items-center gap-1.5 border-b border-nline pb-3 mb-5" role="tablist" aria-label="The case's registers">
          {TABS.map((t) => (
            <button key={t} type="button" role="tab" aria-selected={tab === t} onClick={() => setTab(t)} className="cs-filter">
              {t}
            </button>
          ))}
          <button
            type="button"
            onClick={() => {
              void navigator.clipboard?.writeText(f.replayCmd).then(
                () => toast(`${f.id} — replay command copied`),
                () => toast("clipboard unavailable in this context", "warn")
              );
            }}
            className="cs-filter !border-cream/50 !text-cream ml-auto hover:!border-cream"
          >
            <span aria-hidden="true">⧉</span> copy the replay
          </button>
        </div>

        {/* --------------------------------------------------------- the body -- */}
        <div className="space-y-5" role="tabpanel">
          {tab === "the proof" ? (
            <>
              <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
                <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the reproduction — three steps, no special privileges</p>
                <ol className="space-y-2.5">
                  {f.repro.map((r, i) => (
                    <li key={i} className="flex gap-3 font-mono text-[0.7188rem] leading-[1.5] text-cream-2">
                      <span className="text-cream-3 shrink-0">{String(i + 1).padStart(2, "0")}</span>
                      {r}
                    </li>
                  ))}
                </ol>
              </div>
              <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
                <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the replay command — the proof as a shell line</p>
                <pre className="font-mono text-[0.6875rem] leading-[1.6] text-cream-2 whitespace-pre-wrap break-all bg-night border border-nline rounded-[3px] p-3.5">{f.replayCmd}</pre>
                <p className="mt-3 font-mono text-[0.625rem] leading-[1.5] text-cream-3">
                  a screenshot is a claim; a request is a fact — the same line the retest replays, from a clean session.
                </p>
              </div>
              <div className="space-y-2.5">
                <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">the pairs — {String(f.evidence.length).padStart(2, "0")} on file</p>
                {f.evidence.map((ev) => (
                  <PairView key={ev.id + ev.label} ev={ev} fid={f.id} />
                ))}
              </div>
            </>
          ) : null}

          {tab === "the path" ? (
            <>
              <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
                <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the reach — in the machine&apos;s own words</p>
                <p className="font-mono text-[0.75rem] leading-[1.6] text-cream-2">{f.reach}</p>
                <p className="mt-3 pt-3 border-t border-nline font-mono text-[0.7188rem] leading-[1.6] text-cream-3">{f.impact}</p>
              </div>
              <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
                <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the chain — door · key · reach · close</p>
                <ol className="relative space-y-0">
                  {f.reachChain.map((c, i) => (
                    <li key={c.k} className="relative pl-8 pb-5 last:pb-0">
                      <span className={`absolute left-0 top-0.5 w-[18px] h-[18px] border border-nline-2 rounded-full grid place-items-center font-mono text-[0.5625rem] ${SEV_TEXT[f.severity]}`}>
                        {String(i + 1).padStart(2, "0")}
                      </span>
                      {i < f.reachChain.length - 1 ? <span className="absolute left-[9px] top-[18px] bottom-0 w-px bg-nline" aria-hidden="true" /> : null}
                      <p className="font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">{c.k}</p>
                      <p className="mt-1 font-mono text-[0.75rem] leading-[1.5] text-cream-2">{c.v}</p>
                    </li>
                  ))}
                </ol>
              </div>
            </>
          ) : null}

          {tab === "the fix" ? (
            <>
              <div className="border border-nline rounded-[3px] bg-night-2 overflow-hidden">
                <div className="px-4 py-2.5 border-b border-nline">
                  <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3">
                    the origin — {f.code.file}:{f.code.line} · {f.code.introducedIn}
                  </p>
                </div>
                <div className="grid md:grid-cols-2 gap-px bg-nline">
                  <div className="bg-night-2 p-4 min-w-0">
                    <p className="cs-tick mb-2 text-err-n">before</p>
                    <pre className="font-mono text-[0.6875rem] leading-[1.6] text-cream-3 whitespace-pre-wrap break-all">{f.code.before}</pre>
                  </div>
                  <div className="bg-night-2 p-4 min-w-0">
                    <p className="cs-tick mb-2 text-ok-n">after — {f.code.fixedIn}</p>
                    <pre className="font-mono text-[0.6875rem] leading-[1.6] text-cream-2 whitespace-pre-wrap break-all">{f.code.after}</pre>
                  </div>
                </div>
              </div>
              <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
                <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the remediation — scoped, not advice</p>
                <ul className="space-y-2">
                  {f.remediation.map((r, i) => (
                    <li key={i} className="flex gap-3 font-mono text-[0.7188rem] leading-[1.5] text-cream-2">
                      <span className="text-cream-3 shrink-0">—</span>
                      {r}
                    </li>
                  ))}
                </ul>
              </div>
            </>
          ) : null}

          {tab === "the custody" ? (
            <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
              <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the custody — every transition on the record</p>
              <ol className="relative">
                {f.history.map((h, i) => (
                  <li key={i} className="relative pl-7 pb-4 last:pb-0">
                    <span className={`absolute left-0 top-1 w-[10px] h-[10px] rounded-full ${h.tone === "new" ? "bg-cream-2" : h.tone === "ok" ? "bg-ok-n" : h.tone === "warn" ? "bg-warn-n" : "bg-err-n"}`} aria-hidden="true" />
                    {i < f.history.length - 1 ? <span className="absolute left-[4.5px] top-[12px] bottom-0 w-px bg-nline" aria-hidden="true" /> : null}
                    <p className="font-mono text-[0.625rem] tracking-[0.08em] uppercase text-cream-3">{h.date}</p>
                    <p className="mt-0.5 font-mono text-[0.75rem] leading-[1.5] text-cream-2">{h.event}</p>
                  </li>
                ))}
              </ol>
            </div>
          ) : null}
        </div>

        {/* ---------------------------------------------------- the cross-links -- */}
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-3 mt-6 pt-5 border-t border-nline">
          {[
            { href: `/console/runs/${filedBy.replace("run ", "run-")}`, k: "the run that filed it", v: `${filedBy} — the journal, replayed` },
            { href: `/console/evidence?finding=${f.id}`, k: "the proof's home", v: `${String(f.evidence.length).padStart(2, "0")} pairs in the store — the chain` },
            { href: `/desk#review`, k: "the customer's review", v: "the desk — the same object, other side of the table" },
            { href: `/report#${f.id}`, k: "the report register", v: "the printable object, the same case" },
          ].map((l) => (
            <Link key={l.href} href={l.href} className="group border border-nline rounded-[3px] p-3.5 hover:border-cream/40 transition-colors">
              <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">{l.k}</p>
              <p className="font-mono text-[0.7188rem] text-cream-2 mt-1.5 group-hover:text-cream transition-colors">{l.v}</p>
              <p className="mt-3 font-mono text-[0.625rem] text-cream-3 group-hover:text-cream-2 transition-colors">open ↗</p>
            </Link>
          ))}
        </div>
      </div>
    </div>
  );
}
