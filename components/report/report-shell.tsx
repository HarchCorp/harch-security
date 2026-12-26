"use client";

/* ReportShell — the flagship report reader. A full engagement report that
   behaves like a product: sticky contents rail with scroll-spy, severity
   and status filters that actually filter the findings, expandable evidence,
   prev/next navigation between findings (buttons + arrow keys), a reading
   progress bar, print and export-as-data actions that really work.

   Progressive enhancement: without JS the whole report renders in flow —
   every section visible, no filtering, no spy; the buttons simply do nothing.

   Illustrative — Meridian is a fictional target. The report format is the
   product; the data is a demonstration. */

import { useCallback, useEffect, useRef, useState } from "react";
import { FINDINGS, DROPPED, ENGAGEMENT, SEVERITY_ORDER, type Severity } from "@/components/canon";
import { FindingCase } from "@/components/report/finding-case";
import { Corners } from "@/components/fx/corners";

/* ------------------------------------------------------------- sections -- */

const SECTIONS = [
  { id: "summary", n: "01", label: "Executive summary" },
  { id: "coverage", n: "02", label: "Coverage & scope" },
  { id: "findings", n: "03", label: "Findings" },
  { id: "dropped", n: "04", label: "Dropped candidates" },
  { id: "ledger", n: "05", label: "Retest ledger" },
  { id: "method", n: "06", label: "Method & rules" },
] as const;

const SEV_META: Record<Severity, { label: string; color: string }> = {
  critical: { label: "critical", color: "var(--color-err-n)" },
  high: { label: "high", color: "var(--color-warn-n)" },
  medium: { label: "medium", color: "var(--color-warn-n)" },
  low: { label: "low", color: "var(--color-cream-3)" },
};

const STATUS_META: Record<string, { dot: string; label: string }> = {
  open: { dot: "var(--color-warn-n)", label: "open" },
  "came-back": { dot: "var(--color-err-n)", label: "came back" },
  fixed: { dot: "var(--color-ok-n)", label: "fixed" },
};

/* -------------------------------------------------------------- the shell -- */

export function ReportShell() {
  const [active, setActive] = useState("summary");
  const [activeFinding, setActiveFinding] = useState("f-001");
  const [sev, setSev] = useState<"all" | Severity>("all");
  const [status, setStatus] = useState<"all" | "open" | "fixed">("all");
  const [copied, setCopied] = useState(false);
  const [progress, setProgress] = useState(0);
  const bodyRef = useRef<HTMLDivElement | null>(null);

  /* the visible findings, given the filters */
  const visible = FINDINGS.filter(
    (f) =>
      (sev === "all" || f.severity === sev) &&
      (status === "all" ||
        (status === "open" ? f.status !== "fixed" : f.status === "fixed"))
  );

  /* scroll-spy: one observer, middle band — sections first, then findings */
  useEffect(() => {
    const root = bodyRef.current;
    if (!root || typeof IntersectionObserver === "undefined") return;
    const io = new IntersectionObserver(
      (entries) => {
        /* one batch may carry both the section and the finding inside it —
           findings win, so the rail never resets while a case is in band */
        let findingId: string | null = null;
        let sectionId: string | null = null;
        for (const e of entries) {
          if (!e.isIntersecting) continue;
          const id = e.target.getAttribute("data-spy");
          if (!id) continue;
          if (id.startsWith("f-")) findingId = id;
          else sectionId = id;
        }
        if (sectionId) setActive(sectionId);
        if (findingId) setActiveFinding(findingId);
        else if (sectionId) setActiveFinding("");
      },
      { rootMargin: "-35% 0px -55% 0px", threshold: 0 }
    );
    root.querySelectorAll<HTMLElement>("[data-spy]").forEach((el) => io.observe(el));
    return () => io.disconnect();
  }, []);

  /* reading progress across the shell body */
  useEffect(() => {
    const root = bodyRef.current;
    if (!root) return;
    let raf = 0;
    const onScroll = () => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        const rect = root.getBoundingClientRect();
        const total = root.scrollHeight - window.innerHeight;
        const done = Math.min(Math.max(-rect.top, 0), Math.max(total, 1));
        setProgress(total > 0 ? done / total : 0);
      });
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => {
      window.removeEventListener("scroll", onScroll);
      cancelAnimationFrame(raf);
    };
  }, []);

  const goTo = useCallback((id: string) => {
    const el = document.getElementById(id);
    if (!el) return;
    const reduce =
      typeof window.matchMedia === "function" &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    el.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
  }, []);

  /* finding-to-finding navigation */
  const goFinding = useCallback(
    (id: string) => {
      const f = visible.findIndex((x) => x.id === id);
      if (f === -1) return;
      goTo(id.toLowerCase());
    },
    [visible, goTo]
  );

  /* arrow keys walk the filtered findings — only when nothing is focused */
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
      const t = e.target;
      if (
        t instanceof Element &&
        t.closest('button, a, input, textarea, select, [role="tab"], pre')
      )
        return;
      const at = visible.findIndex((f) => f.id.toLowerCase() === activeFinding);
      if (at === -1) {
        /* between findings: → enters at the first case, ← does nothing */
        if (e.key === "ArrowRight" && visible.length > 0) {
          e.preventDefault();
          goTo(visible[0].id.toLowerCase());
        }
        return;
      }
      const next =
        e.key === "ArrowRight"
          ? Math.min(at + 1, visible.length - 1)
          : Math.max(at - 1, 0);
      if (next !== at) {
        e.preventDefault();
        goTo(visible[next].id.toLowerCase());
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [visible, activeFinding, goTo]);

  /* export-as-data: the report IS the object your pipeline would ingest */
  const summaryJSON = JSON.stringify(
    {
      report: ENGAGEMENT.reportId,
      target: ENGAGEMENT.target,
      note: "illustrative — Meridian is a fictional target",
      findings: FINDINGS.map((f) => ({
        id: f.id,
        title: f.title,
        severity: f.severity,
        cvss: f.cvss,
        status: f.status,
        endpoint: f.endpoint,
        component: f.component,
      })),
      dropped: DROPPED.map((d) => ({ id: d.id, title: d.title })),
    },
    null,
    2
  );

  /* severity distribution */
  const sevCount = SEVERITY_ORDER.map((s) => ({
    s,
    n: FINDINGS.filter((f) => f.severity === s).length,
    openN: FINDINGS.filter((f) => f.severity === s && f.status !== "fixed").length,
  }));

  return (
    <div
      className="rp-shell night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_40px_90px_-40px_rgba(21,20,18,0.7)]"
      style={{
        "--sep": "var(--color-nline)",
        "--tab-dim": "var(--color-cream-3)",
        "--tab-lit": "var(--color-cream)",
        "--tab-accent": "var(--color-acid-night)",
        "--tab-hi": "rgba(212,243,74,0.08)",
      } as React.CSSProperties}
    >
      <Corners color="var(--color-acid-night)" />

      {/* toolbar */}
      <div className="rp-toolbar border-b border-nline bg-night">
        <div className="flex flex-wrap items-center justify-between gap-3 px-4 sm:px-6 py-3">
          <div className="flex items-center gap-3 min-w-0">
            <span className="font-mono text-[0.6875rem] text-acid-night shrink-0">{ENGAGEMENT.reportId}</span>
            <span className="font-mono text-[0.6875rem] text-cream-3 truncate">
              {ENGAGEMENT.target} · run 041 → 061 · day 68
            </span>
            <span className="chip chip-neutral !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0 hidden sm:inline-flex">
              <span className="chip-dot" aria-hidden="true" />
              illustrative
            </span>
          </div>
          <div className="rp-no-print flex items-center gap-2">
            <button
              type="button"
              className="btn btn-ghost !text-[0.5625rem] !py-1 !px-2.5 !text-cream hover:!border-acid-night/60 transition-colors"
              onClick={() => {
                const fallback = () => setCopied(true);
                if (navigator.clipboard?.writeText) {
                  navigator.clipboard.writeText(summaryJSON).then(fallback, fallback);
                } else fallback();
                window.setTimeout(() => setCopied(false), 1600);
              }}
            >
              {copied ? "copied ✓" : "copy as JSON"}
            </button>
            <button
              type="button"
              className="btn btn-ghost !text-[0.5625rem] !py-1 !px-2.5 !text-cream hover:!border-acid-night/60 transition-colors"
              onClick={() => window.print()}
            >
              print
            </button>
          </div>
        </div>
        {/* the reading progress */}
        <div className="h-[2px] bg-nline" role="presentation">
          <div
            className="h-full bg-acid-night transition-[width] duration-200 ease-out"
            style={{ width: `${Math.round(progress * 100)}%` }}
          />
        </div>
      </div>

      {/* mobile section strip */}
      <div className="rp-no-print lg:hidden sticky top-[68px] z-10 bg-night/95 backdrop-blur border-b border-nline">
        <div className="flex gap-4 overflow-x-auto px-4 py-2.5 scrollbar-none">
          {SECTIONS.map((s) => (
            <button
              key={s.id}
              type="button"
              onClick={() => goTo(s.id)}
              aria-current={active === s.id ? "true" : undefined}
              className={`font-mono text-[0.625rem] tracking-[0.08em] shrink-0 transition-colors ${
                active === s.id ? "text-acid-night" : "text-cream-3"
              }`}
            >
              {s.n} {s.label}
            </button>
          ))}
        </div>
      </div>

      <div className="lg:grid lg:grid-cols-[240px_1fr]">
        {/* contents rail */}
        <aside className="rp-no-print hidden lg:block border-r border-nline bg-night">
          <div className="sticky top-[88px] max-h-[calc(100vh-120px)] overflow-y-auto px-4 py-6">
            <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-4 px-1">
              contents
            </p>
            <nav aria-label="Report contents" className="flex flex-col gap-0.5">
              {SECTIONS.map((s) => (
                <button
                  key={s.id}
                  type="button"
                  onClick={() => goTo(s.id)}
                  aria-current={active === s.id ? "true" : undefined}
                  className={`text-left font-mono text-[0.6875rem] px-2.5 py-2 rounded-[3px] transition-colors ${
                    active === s.id
                      ? "bg-acid-night/10 text-cream"
                      : "text-cream-3 hover:text-cream-2 hover:bg-night-3"
                  }`}
                >
                  <span className={active === s.id ? "text-acid-night" : "text-cream-3/60"}>{s.n}</span>{" "}
                  {s.label}
                </button>
              ))}
            </nav>

            {/* findings in the rail — severity dot + status */}
            <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mt-6 mb-3 px-1">
              findings · {visible.length}/{FINDINGS.length}
            </p>
            <div className="flex flex-col gap-0.5">
              {visible.map((f) => (
                <button
                  key={f.id}
                  type="button"
                  onClick={() => goFinding(f.id)}
                  aria-current={activeFinding === f.id.toLowerCase() ? "true" : undefined}
                  className={`text-left px-2.5 py-2 rounded-[3px] transition-colors ${
                    activeFinding === f.id.toLowerCase()
                      ? "bg-acid-night/10"
                      : "hover:bg-night-3"
                  }`}
                >
                  <span className="flex items-center gap-2 font-mono text-[0.625rem]">
                    <span
                      className="w-1.5 h-1.5 rounded-full shrink-0"
                      style={{ background: SEV_META[f.severity].color }}
                      aria-hidden="true"
                    />
                    <span className={activeFinding === f.id.toLowerCase() ? "text-cream" : "text-cream-2"}>
                      {f.id}
                    </span>
                    <span className="ml-auto flex items-center gap-1.5">
                      <span
                        className="w-1 h-3 rounded-[1px]"
                        style={{ background: STATUS_META[f.status].dot }}
                        aria-hidden="true"
                      />
                    </span>
                  </span>
                  <span className="block font-mono text-[0.5625rem] text-cream-3 truncate mt-0.5">
                    {f.endpoint}
                  </span>
                </button>
              ))}
              {visible.length === 0 && (
                <p className="px-2.5 font-mono text-[0.625rem] text-cream-3 leading-relaxed">
                  no findings match the filters — widen them to read the cases.
                </p>
              )}
            </div>
          </div>
        </aside>

        {/* the body */}
        <div ref={bodyRef} className="min-w-0">
          {/* 01 — executive summary */}
          <section id="summary" data-spy="summary" className="px-4 sm:px-8 lg:px-10 py-8 lg:py-10 border-b border-nline scroll-mt-[100px]">
            <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
              01 — executive summary
            </p>
            <h2 className="font-display text-[1.375rem] text-cream mt-2.5 leading-snug">
              One target, sixty-eight days, five findings that survived the proof standard.
            </h2>
            <p className="mt-3 text-[0.875rem] text-cream-2 leading-relaxed max-w-2xl">
              Harch mapped {ENGAGEMENT.target}&apos;s live estate from a written scope, attacked it
              like a real adversary, and reported only what reproduced from a clean session. Every
              finding below carries its own evidence; every closure cites a failed replay. This is
              the object a customer reads — the same one their pipeline ingests.
            </p>

            {/* the numbers */}
            <div className="mt-6 grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-px bg-nline border border-nline rounded-[3px] overflow-hidden">
              {[
                ["endpoints", ENGAGEMENT.endpoints],
                ["flows", ENGAGEMENT.flows],
                ["repos", ENGAGEMENT.repos],
                ["cloud accts", ENGAGEMENT.cloudAccounts],
                ["findings", ENGAGEMENT.reported],
                ["dropped", ENGAGEMENT.dropped],
              ].map(([k, v]) => (
                <div key={k} className="bg-night-2 px-3.5 py-4">
                  <p className="font-display text-[1.25rem] text-cream">{v}</p>
                  <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 mt-1">{k}</p>
                </div>
              ))}
            </div>

            {/* severity distribution */}
            <div className="mt-6 grid grid-cols-2 md:grid-cols-4 gap-px bg-nline border border-nline rounded-[3px] overflow-hidden">
              {sevCount.map(({ s, n, openN }) => (
                <div key={s} className="bg-night-2 px-4 py-4">
                  <div className="flex items-center justify-between gap-3">
                    <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">
                      {SEV_META[s].label}
                    </p>
                    <div className="flex items-center gap-2">
                      {openN > 0 && (
                        <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-warn-n border border-warn-n/40 rounded-[2px] px-1 py-px">
                          {openN} open
                        </span>
                      )}
                      <p className="font-display text-[0.9375rem] text-cream">{String(n).padStart(2, "0")}</p>
                    </div>
                  </div>
                  {/* segmented bar: 1 segment per finding, open ones lit */}
                  <div className="mt-3 flex gap-1 h-1.5" aria-hidden="true">
                    {Array.from({ length: n }).map((_, i) => (
                      <span
                        key={i}
                        className="flex-1 rounded-[1px]"
                        style={{
                          background: i < openN ? "var(--color-warn-n)" : SEV_META[s].color,
                          opacity: i < openN ? 1 : 0.4,
                        }}
                      />
                    ))}
                  </div>
                </div>
              ))}
            </div>

            {/* the headline */}
            <div className="mt-6 border border-warn-n/40 rounded-[3px] bg-warn-n/[0.06] px-4 sm:px-5 py-4 flex items-start gap-4">
              <span className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-warn-n shrink-0 pt-1">
                read first
              </span>
              <p className="text-[0.8125rem] text-cream-2 leading-relaxed">
                <a
                  href="#f-001"
                  onClick={(e) => {
                    e.preventDefault();
                    goTo("f-001");
                  }}
                  className="text-acid-night underline decoration-acid-night/40 underline-offset-4 hover:decoration-acid-night"
                >
                  F-001
                </a>{" "}
                came back: a fix held for twenty-five days, then a refactor quietly reverted it — and the
                next run reopened the finding without asking anyone. It is the story this whole
                report tells: doors close when the proof stops working, and not one second before.
              </p>
            </div>
          </section>

          {/* 02 — coverage */}
          <section id="coverage" data-spy="coverage" className="px-4 sm:px-8 lg:px-10 py-8 lg:py-10 border-b border-nline scroll-mt-[100px]">
            <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
              02 — coverage & scope
            </p>
            <h2 className="font-display text-[1.1875rem] text-cream mt-2.5">
              The scope in writing — and what the run actually touched.
            </h2>
            <div className="mt-5 border border-nline rounded-[3px] overflow-hidden font-mono text-[0.6875rem]">
              {[
                { t: "in scope", d: "checkout.meridian.shop · api.meridian.shop — production, on written authorization", tone: "ok" },
                { t: "off scope", d: "staging this engagement · third-party SaaS · anything the DNS didn't own", tone: "dim" },
                { t: "read-only cloud", d: "03 accounts attached through a read-only role — write was never requested", tone: "dim" },
                { t: "harness limits", d: "60 req/min ceiling · destructive actions forbidden · kill switch held by the owner", tone: "dim" },
              ].map((r, i) => (
                <p key={r.t} className={`flex flex-wrap gap-x-3 px-4 py-3 items-baseline ${i > 0 ? "border-t border-nline" : ""} bg-night-2`}>
                  <span className={`shrink-0 ${r.tone === "ok" ? "text-ok-n" : "text-cream-3"}`}>{r.t}</span>
                  <span className="text-cream-2 min-w-0 flex-1">{r.d}</span>
                </p>
              ))}
            </div>
            <p className="mt-3.5 font-mono text-[0.625rem] text-cream-3 leading-relaxed">
              Scope drift is a stop condition, not a debate: a probe outside the line ends the run.
            </p>
          </section>

          {/* 03 — findings */}
          <section id="findings" data-spy="findings" className="px-4 sm:px-8 lg:px-10 py-8 lg:py-10 border-b border-nline scroll-mt-[100px]">
            <div className="flex flex-wrap items-end justify-between gap-4">
              <div>
                <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
                  03 — findings
                </p>
                <h2 className="font-display text-[1.1875rem] text-cream mt-2.5">
                  Five case files, each carrying its own proof.
                </h2>
              </div>
              {/* filters — real: they filter the rail and the flow below */}
              <div className="flex flex-wrap items-center gap-1.5" role="group" aria-label="Filter findings">
                {(["all", "high", "medium", "low"] as const).map((s) => (
                  <button
                    key={s}
                    type="button"
                    className="dchip"
                    aria-pressed={sev === s}
                    onClick={() => setSev(s)}
                  >
                    {s}
                  </button>
                ))}
                <span className="hidden sm:block w-px h-4 bg-nline-2 mx-1" aria-hidden="true" />
                {(["all", "open", "fixed"] as const).map((s) => (
                  <button
                    key={s}
                    type="button"
                    className="dchip"
                    aria-pressed={status === s}
                    onClick={() => setStatus(s)}
                  >
                    {s}
                  </button>
                ))}
              </div>
            </div>
            <p className="rp-no-print mt-2 font-mono text-[0.5625rem] text-cream-3">
              {visible.length} of {FINDINGS.length} shown{sev !== "all" || status !== "all" ? " — filtered" : ""} · arrow keys walk the cases
            </p>

            <div className="mt-5 flex flex-col gap-6">
              {visible.map((f, i) => (
                <div key={f.id} data-spy={f.id.toLowerCase()} className="scroll-mt-[100px]">
                  <FindingCase
                    f={f}
                    prev={i > 0 ? visible[i - 1] : undefined}
                    next={i < visible.length - 1 ? visible[i + 1] : undefined}
                    onGo={goFinding}
                  />
                </div>
              ))}
            </div>
          </section>

          {/* 04 — dropped */}
          <section id="dropped" data-spy="dropped" className="px-4 sm:px-8 lg:px-10 py-8 lg:py-10 border-b border-nline bg-night scroll-mt-[100px]">
            <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
              04 — dropped candidates
            </p>
            <h2 className="font-display text-[1.1875rem] text-cream mt-2.5">
              Two candidates never became findings. On purpose.
            </h2>
            <p className="mt-3 text-[0.8125rem] text-cream-2 leading-relaxed max-w-2xl">
              A candidate that fails a clean-session replay is dropped, not reported. They stay
              visible here — with the reason — because a queue you can audit is the product.
            </p>
            <div className="mt-5 grid md:grid-cols-2 gap-4">
              {DROPPED.map((d) => (
                <div key={d.id} className="border border-nline rounded-[3px] bg-night-2 px-4 py-4">
                  <div className="flex items-center justify-between gap-3">
                    <p className="font-mono text-[0.6875rem] text-cream-2">{d.id} · {d.title}</p>
                  </div>
                  <p className="mt-2 text-[0.8125rem] text-cream-2 leading-relaxed">{d.why}</p>
                  <p className="mt-2.5 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3">
                    dropped on {d.when} · never reported
                  </p>
                </div>
              ))}
            </div>
          </section>

          {/* 05 — retest ledger */}
          <section id="ledger" data-spy="ledger" className="px-4 sm:px-8 lg:px-10 py-8 lg:py-10 border-b border-nline scroll-mt-[100px]">
            <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
              05 — retest ledger
            </p>
            <h2 className="font-display text-[1.1875rem] text-cream mt-2.5">
              Every closure cites the replay that failed.
            </h2>
            <div className="mt-5 border border-nline rounded-[3px] overflow-hidden">
              <table className="w-full font-mono text-[0.625rem] sm:text-[0.6875rem]">
                <thead>
                  <tr className="bg-night text-cream-3 text-left">
                    <th className="px-3.5 py-2.5 font-normal tracking-[0.1em] uppercase">finding</th>
                    <th className="px-3.5 py-2.5 font-normal tracking-[0.1em] uppercase">event</th>
                    <th className="hidden sm:table-cell px-3.5 py-2.5 font-normal tracking-[0.1em] uppercase">when</th>
                  </tr>
                </thead>
                <tbody>
                  {FINDINGS.flatMap((f) =>
                    f.history.map((h, i) => (
                      <tr key={f.id + i} className="bg-night-2 border-t border-nline">
                        <td className="px-3.5 py-2.5 text-acid-night align-top whitespace-nowrap">{f.id}</td>
                        <td className={`px-3.5 py-2.5 leading-relaxed ${TONE_TEXT[h.tone] ?? "text-cream-2"}`}>{h.event}</td>
                        <td className="hidden sm:table-cell px-3.5 py-2.5 text-cream-3 align-top whitespace-nowrap">{h.date}</td>
                      </tr>
                    ))
                  )}
                </tbody>
              </table>
            </div>
            <p className="mt-3.5 font-mono text-[0.625rem] text-cream-3 leading-relaxed">
              12 retests run · 11 passed · 1 reopened the day it stopped passing. The one that came
              back is F-001 — read its History tab for the full custody chain.
            </p>
          </section>

          {/* 06 — method */}
          <section id="method" data-spy="method" className="px-4 sm:px-8 lg:px-10 py-8 lg:py-10 scroll-mt-[100px]">
            <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">
              06 — method & rules
            </p>
            <h2 className="font-display text-[1.1875rem] text-cream mt-2.5">
              The rules the harness enforces — on itself.
            </h2>
            <div className="mt-5 grid sm:grid-cols-2 gap-x-8 gap-y-4">
              {[
                ["Authorized in writing", "The first probe fires only after ownership and scope are confirmed. The scope line lives in the harness."],
                ["Rate ceilings, always", "60 requests per minute per target; destructive actions — delete, mass-modify, encrypt — are forbidden, not discouraged."],
                ["Proof without exfiltration", "Evidence shows a count or a masked field: reachability, never a copy of customer data."],
                ["Reproduce or drop", "A candidate that fails a clean-session replay never reaches the queue — it lands in the dropped section instead."],
                ["Close by replay", "Findings close when the proof stops working, and reopen when it works again. Humans propose; the replay decides."],
                ["Nothing on faith", "Every number in this report was counted by the run, not asserted by a person."],
              ].map(([k, v]) => (
                <div key={k} className="flex gap-3">
                  <span className="mt-1.5 w-1.5 h-1.5 rounded-full bg-acid-night shrink-0" aria-hidden="true" />
                  <div>
                    <p className="font-mono text-[0.625rem] tracking-[0.12em] uppercase text-cream-2">{k}</p>
                    <p className="mt-1 text-[0.8125rem] text-cream-2 leading-relaxed">{v}</p>
                  </div>
                </div>
              ))}
            </div>
            <p className="mt-6 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3/70">
              Illustrative — Meridian is a fictional target · report format as designed for cohort 01
            </p>
          </section>
        </div>
      </div>
    </div>
  );
}

const TONE_TEXT: Record<string, string> = {
  err: "text-err-n",
  ok: "text-ok-n",
  warn: "text-warn-n",
  new: "text-acid-night",
};
