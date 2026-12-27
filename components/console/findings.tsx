"use client";

/* ============================================================================
   findings.tsx — the working queue. Severity / status / component filters,
   sort by severity or first-seen, live counts, every row navigates into its
   case. The same five findings the report reads and the desk reviews — the
   operator's register.
   ========================================================================== */

import { useMemo, useState } from "react";
import Link from "next/link";
import { FINDINGS, SEVERITY_ORDER, type FindingStatus } from "@/components/canon";
import { ModuleHead } from "@/components/console/blocks";
import { Glyph } from "@/components/fx/glyphs";

const SEV_DOT: Record<string, string> = {
  critical: "bg-err-n",
  high: "bg-warn-n",
  medium: "bg-cream-2",
  low: "bg-cream-3",
};

const STATUS_LABEL: Record<FindingStatus, string> = {
  open: "open — fix awaited",
  "came-back": "came back — reopened",
  fixed: "closed by retest",
};

export function FindingsQueue() {
  const [sev, setSev] = useState<string>("all");
  const [status, setStatus] = useState<string>("all");
  const [component, setComponent] = useState<string>("all");
  const [sort, setSort] = useState<"severity" | "seen">("severity");

  const components = useMemo(() => Array.from(new Set(FINDINGS.map((f) => f.component))), []);

  const rows = useMemo(() => {
    let r = FINDINGS.filter(
      (f) =>
        (sev === "all" || f.severity === sev) &&
        (status === "all" || f.status === status) &&
        (component === "all" || f.component === component)
    );
    r = [...r].sort((a, b) =>
      sort === "severity"
        ? SEVERITY_ORDER.indexOf(a.severity) - SEVERITY_ORDER.indexOf(b.severity) || b.cvss.localeCompare(a.cvss)
        : a.firstSeen.localeCompare(b.firstSeen)
    );
    return r;
  }, [sev, status, component, sort]);

  const count = (fn: (f: (typeof FINDINGS)[number]) => boolean) => FINDINGS.filter(fn).length;

  return (
    <div className="px-4 sm:px-6 lg:px-8 py-7">
      <ModuleHead
        kicker="the console · 03"
        title="The queue, as the operator works it"
        sub="05 finding objects — each with its evidence pairs on file, its replay command, its origin line, and its retest armed. Filter, sort, open a case."
        actions={
          <Link href="/console/evidence" className="btn btn-ghost !py-2 !px-3.5 !text-[0.6875rem] !border-nline-2">
            <Glyph name="vault" size={13} /> the store
          </Link>
        }
      />

      {/* ---------------------------------------------------------- the filters -- */}
      <div className="space-y-2.5 mb-4">
        <div className="flex flex-wrap items-center gap-1.5">
          <p className="cs-tick w-[5.5rem]">severity</p>
          <button type="button" aria-pressed={sev === "all"} onClick={() => setSev("all")} className="cs-filter">
            all <span className="n">{FINDINGS.length}</span>
          </button>
          {SEVERITY_ORDER.map((s) => {
            const n = count((f) => f.severity === s);
            if (!n) return null;
            return (
              <button key={s} type="button" aria-pressed={sev === s} onClick={() => setSev(s)} className="cs-filter">
                <i className={`w-1.5 h-1.5 rounded-[1px] ${SEV_DOT[s]}`} aria-hidden="true" /> {s} <span className="n">{n}</span>
              </button>
            );
          })}
        </div>
        <div className="flex flex-wrap items-center gap-1.5">
          <p className="cs-tick w-[5.5rem]">status</p>
          {(["all", "open", "came-back", "fixed"] as const).map((s) => {
            const n = s === "all" ? FINDINGS.length : count((f) => f.status === s);
            return (
              <button key={s} type="button" aria-pressed={status === s} onClick={() => setStatus(s)} className="cs-filter">
                {s === "all" ? "all" : STATUS_LABEL[s].split(" — ")[0]} <span className="n">{n}</span>
              </button>
            );
          })}
        </div>
        <div className="flex flex-wrap items-center gap-1.5">
          <p className="cs-tick w-[5.5rem]">component</p>
          <button type="button" aria-pressed={component === "all"} onClick={() => setComponent("all")} className="cs-filter">
            all <span className="n">{FINDINGS.length}</span>
          </button>
          {components.map((c) => (
            <button key={c} type="button" aria-pressed={component === c} onClick={() => setComponent(c)} className="cs-filter">
              {c} <span className="n">{count((f) => f.component === c)}</span>
            </button>
          ))}
        </div>
        <div className="flex flex-wrap items-center gap-1.5">
          <p className="cs-tick w-[5.5rem]">sort</p>
          <button type="button" aria-pressed={sort === "severity"} onClick={() => setSort("severity")} className="cs-filter">
            severity
          </button>
          <button type="button" aria-pressed={sort === "seen"} onClick={() => setSort("seen")} className="cs-filter">
            first seen
          </button>
          <p className="ml-auto font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3" aria-live="polite">
            {rows.length} of 05 shown{rows.length !== FINDINGS.length ? " — filtered" : ""}
          </p>
        </div>
      </div>

      {/* ------------------------------------------------------------ the table -- */}
      <div className="border border-nline rounded-[3px] bg-night-2 overflow-hidden">
        <table className="cs-table">
          <thead>
            <tr>
              <th>id</th>
              <th>finding</th>
              <th className="hidden sm:table-cell">sev</th>
              <th className="hidden md:table-cell">component</th>
              <th className="hidden lg:table-cell">first seen</th>
              <th>state</th>
            </tr>
          </thead>
          <tbody>
            {rows.map((f) => (
              <tr key={f.id}>
                <td>
                  <Link href={`/console/findings/${f.id.toLowerCase()}`} className="text-cream hover:underline underline-offset-4 decoration-nline-2">
                    {f.id}
                  </Link>
                </td>
                <td className="max-w-[22rem]">
                  <Link href={`/console/findings/${f.id.toLowerCase()}`} className="block truncate text-cream-2 hover:text-cream transition-colors">
                    {f.title}
                  </Link>
                </td>
                <td className="hidden sm:table-cell">
                  <span className="inline-flex items-center gap-1.5">
                    <i className={`w-1.5 h-1.5 rounded-[1px] ${SEV_DOT[f.severity]}`} aria-hidden="true" />
                    <span className="text-cream-2">{f.severity} {f.cvss}</span>
                  </span>
                </td>
                <td className="hidden md:table-cell text-cream-3">{f.component}</td>
                <td className="hidden lg:table-cell text-cream-3">{f.firstSeen}</td>
                <td>
                  <span className={`font-mono text-[0.625rem] uppercase tracking-[0.08em] ${f.status === "open" ? "text-err-n" : f.status === "came-back" ? "text-warn-n" : "text-ok-n"}`}>
                    {STATUS_LABEL[f.status]}
                  </span>
                </td>
              </tr>
            ))}
            {rows.length === 0 ? (
              <tr>
                <td colSpan={6} className="text-center text-cream-3 py-8">
                  no finding matches every filter at once — loosen one, the corpus is five objects deep.
                </td>
              </tr>
            ) : null}
          </tbody>
        </table>
      </div>

      {/* ------------------------------------------------------- the registers -- */}
      <div className="grid lg:grid-cols-3 gap-5 mt-5">
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the severity split</p>
          <div className="space-y-2.5">
            {SEVERITY_ORDER.map((s) => {
              const n = count((f) => f.severity === s);
              if (!n) return null;
              return (
                <div key={s} className="flex items-center gap-3">
                  <span className="font-mono text-[0.625rem] text-cream-3 w-[4.5rem] shrink-0">{s}</span>
                  <span className="flex-1 h-[6px] rounded-[1px] bg-white/[0.07] overflow-hidden">
                    <span className={`block h-full ${s === "critical" ? "bg-err-n" : s === "high" ? "bg-warn-n" : "bg-cream-2"}`} style={{ width: `${(n / FINDINGS.length) * 100}%` }} />
                  </span>
                  <span className="font-mono text-[0.625rem] text-cream-2 tabular-nums">0{n}</span>
                </div>
              );
            })}
          </div>
        </div>
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the other registers</p>
          <ul className="space-y-2.5 font-mono text-[0.7188rem] leading-[1.5]">
            <li>
              <Link href="/report#f-001" className="text-cream-2 hover:text-cream transition-colors">the report — the reading register</Link>
              <p className="text-cream-3 text-[0.625rem]">the printable object, the same five findings</p>
            </li>
            <li>
              <Link href="/desk#review" className="text-cream-2 hover:text-cream transition-colors">the desk — the customer&apos;s queue</Link>
              <p className="text-cream-3 text-[0.625rem]">review, challenge, owners — the other side of the table</p>
            </li>
            <li>
              <Link href="/console/evidence" className="text-cream-2 hover:text-cream transition-colors">the store — 12 pairs</Link>
              <p className="text-cream-3 text-[0.625rem]">every proof, request and response, one chain</p>
            </li>
          </ul>
        </div>
        <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
          <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-3">the dropped, on record</p>
          <ul className="space-y-2.5 font-mono text-[0.7188rem] leading-[1.5]">
            <li><span className="text-cream-2">C-017 — SSRF candidate</span><p className="text-cream-3 text-[0.625rem]">did not reproduce from a clean session — dropped, never reported</p></li>
            <li><span className="text-cream-2">C-021 — GraphQL introspection</span><p className="text-cream-3 text-[0.625rem]">staging-only, out of written scope — dropped with the citation</p></li>
          </ul>
          <p className="mt-3 pt-3 border-t border-nline font-mono text-[0.625rem] leading-[1.5] text-cream-3">
            07 tested · 05 reported · 02 dropped — the honesty layer, in the queue&apos;s own register.
          </p>
        </div>
      </div>
    </div>
  );
}
