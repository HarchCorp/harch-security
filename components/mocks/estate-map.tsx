"use client";

/* EstateMap — the estate, drawn from reality (chantier 130).
   The enterprise scenario: nobody can draw the estate anymore. The map is
   built from what is actually deployed — every unit carries its endpoints,
   repos, accounts and findings; the rollup panel answers "what does Harch
   know about this part" without a single meeting. Units auto-rotate; a click
   pins and drills. Findings link into the sample report — one estate, one
   story, one source of truth.

   Illustrative — Meridian is a fictional target. */

import { useRef } from "react";
import { Corners } from "@/components/fx/corners";
import { useAutoAdvance, AdvanceBar } from "@/components/fx/auto-advance";

type Unit = {
  id: string;
  name: string;
  endpoints: string;
  repos: string;
  accounts: string;
  coverage: number; /* endpoints walked, % */
  findings: { id: string; state: string; tone: "err" | "ok"; href: string }[];
  lastRun: string;
  note: string;
};

const UNITS: Unit[] = [
  {
    id: "checkout",
    name: "Checkout",
    endpoints: "61",
    repos: "01 watched",
    accounts: "01 read-only",
    coverage: 100,
    findings: [
      { id: "F-001", state: "came back — open", tone: "err", href: "/products/pentest#sample-report#f-001" },
      { id: "F-005", state: "closed by retest", tone: "ok", href: "/products/pentest#sample-report#f-005" },
    ],
    lastRun: "run 061 · today, 06:00",
    note: "The transaction path: checkout-web and the order API. Both findings live here — including the one that came back.",
  },
  {
    id: "billing",
    name: "Billing",
    endpoints: "44",
    repos: "01 watched",
    accounts: "—",
    coverage: 100,
    findings: [
      { id: "F-003", state: "closed by retest", tone: "ok", href: "/products/pentest#sample-report#f-003" },
    ],
    lastRun: "run 061 · today, 06:00",
    note: "Invoices, payments, reconciliation. Its one finding shared the missing-tenancy class with checkout — fixed once, tested twice.",
  },
  {
    id: "identity",
    name: "Identity",
    endpoints: "27",
    repos: "01 watched",
    accounts: "—",
    coverage: 100,
    findings: [
      { id: "F-004", state: "closed by retest", tone: "ok", href: "/products/pentest#sample-report#f-004" },
    ],
    lastRun: "run 061 · today, 06:00",
    note: "Sign-in, sessions, tokens. The rate-limit finding closed here; every identity change still replays the stuffing burst.",
  },
  {
    id: "data",
    name: "Data platform",
    endpoints: "12",
    repos: "01 watched",
    accounts: "02 read-only",
    coverage: 100,
    findings: [
      { id: "F-002", state: "open — critical 9.1", tone: "err", href: "/products/pentest#sample-report#f-002" },
    ],
    lastRun: "run 061 · today, 06:00",
    note: "Exports, warehouse, reporting. The bucket-policy finding is cloud, not code — the walk covers both; its fix is drafted, retest armed.",
  },
  {
    id: "mobile",
    name: "Mobile",
    endpoints: "70",
    repos: "attach pending",
    accounts: "—",
    coverage: 92,
    findings: [],
    lastRun: "run 061 · today, 06:00",
    note: "Walked through the app API like a user. No findings surfaced yet — an empty row here is the truth, not a gap being papered over.",
  },
];

export function EstateMap({ className = "" }: { className?: string }) {
  const hostRef = useRef<HTMLDivElement | null>(null);
  const { index, select, pinned, inView } = useAutoAdvance(UNITS.length, 7000, hostRef);
  const unit = UNITS[index];
  const totalFindings = UNITS.reduce((n, u) => n + u.findings.length, 0);

  return (
    <div
      ref={hostRef}
      className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_40px_90px_-40px_rgba(21,20,18,0.7)] ${className}`}
      style={{ "--sep": "var(--color-nline)" } as React.CSSProperties}
    >
      <Corners color="var(--color-acid-night)" />

      {/* window header */}
      <div className="flex flex-wrap items-center justify-between gap-3 px-4 sm:px-5 py-3 border-b border-nline bg-night">
        <p className="font-mono text-[0.6875rem] text-cream-3 truncate">
          <span className="text-cream">meridian</span> — estate map <span className="hidden sm:inline">· drawn from what&apos;s deployed</span>
        </p>
        <span className="chip chip-neutral !text-[0.5625rem] !py-0.5 !px-1.5 shrink-0">
          <span className="chip-dot" aria-hidden="true" />
          illustrative demo
        </span>
      </div>

      {/* the scope strip */}
      <div className="grid grid-cols-3 sm:grid-cols-6 gap-px bg-nline border-b border-nline">
        {[
          ["endpoints", "214"],
          ["flows", "03"],
          ["repos watched", "04"],
          ["cloud accounts", "03"],
          ["findings", String(totalFindings)],
          ["units", String(UNITS.length)],
        ].map(([k, v]) => (
          <div key={k} className="bg-night-2 px-3.5 py-3 min-w-0">
            <p className="font-display text-[0.9375rem] text-cream truncate">{v}</p>
            <p className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 mt-0.5 truncate">{k}</p>
          </div>
        ))}
      </div>

      <div className="grid lg:grid-cols-[1fr_1.1fr]">
        {/* the units */}
        <div className="border-b lg:border-b-0 lg:border-r border-nline p-4 sm:p-5 grid sm:grid-cols-2 gap-2.5">
          {UNITS.map((u, i) => {
            const on = i === index;
            const open = u.findings.some((f) => f.tone === "err");
            return (
              <button
                key={u.id}
                type="button"
                onClick={() => select(i)}
                aria-pressed={on}
                className={`relative text-left border rounded-[3px] px-3.5 py-3 transition-colors overflow-hidden ${
                  on
                    ? "border-acid-night/50 bg-acid-night/[0.07]"
                    : "border-nline bg-night-3/50 hover:border-nline-2"
                } ${i === UNITS.length - 1 ? "sm:col-span-2" : ""}`}
              >
                <span className="flex items-center gap-2.5">
                  <span
                    className={`w-1.5 h-1.5 rounded-full shrink-0 ${open ? "" : "opacity-60"}`}
                    style={{ background: open ? "var(--color-err-n)" : "var(--color-ok-n)" }}
                    aria-hidden="true"
                  />
                  <span className={`font-display text-[0.9375rem] ${on ? "text-cream" : "text-cream-2"}`}>
                    {u.name}
                  </span>
                  <span className="ml-auto font-mono text-[0.5625rem] text-cream-3">
                    {u.findings.length ? `${u.findings.length} ${u.findings.length === 1 ? "finding" : "findings"}` : "no findings"}
                  </span>
                </span>
                <span className="block mt-1.5 font-mono text-[0.5625rem] text-cream-3 truncate">
                  {u.endpoints} endpoints · {u.repos} {u.accounts !== "—" ? `· ${u.accounts}` : ""}
                </span>
                {/* coverage hairline */}
                <span className="block mt-2.5 mb-1 h-[3px] bg-nline rounded-[1px] overflow-hidden" aria-hidden="true">
                  <span
                    className="block h-full bg-cream-3/50"
                    style={{ width: `${u.coverage}%`, opacity: u.coverage >= 100 ? 0.9 : 0.75 }}
                  />
                </span>
                <AdvanceBar active={on} pinned={pinned} inView={inView} interval={7000} color="var(--color-acid-night)" />
              </button>
            );
          })}
        </div>

        {/* the rollup */}
        <div className="min-w-0 px-4 sm:px-5 py-5">
          <div key={unit.id} className="h-pop">
            <div className="flex items-baseline justify-between gap-3">
              <p className="font-display text-[1.1875rem] text-cream">{unit.name}</p>
              <p className="font-mono text-[0.5625rem] text-cream-3 shrink-0">
                {unit.lastRun}
              </p>
            </div>
            <p className="mt-2.5 text-[0.8125rem] text-cream-2 leading-relaxed">{unit.note}</p>

            {/* findings of this unit */}
            <div className="mt-4 flex flex-col gap-1.5">
              {unit.findings.length === 0 && (
                <p className="border border-nline rounded-[3px] bg-night-3/50 px-3.5 py-2.5 font-mono text-[0.625rem] text-cream-3">
                  no findings on record — walked at 92% and holding
                </p>
              )}
              {unit.findings.map((f) => (
                <a
                  key={f.id}
                  href={f.href}
                  className={`flex items-center gap-3 border rounded-[3px] px-3.5 py-2.5 transition-colors ${
                    f.tone === "err"
                      ? "border-err-n/40 bg-err-n/[0.07] hover:border-err-n/70"
                      : "border-nline bg-night-3/60 hover:border-nline-2"
                  }`}
                >
                  <span className="font-mono text-[0.625rem] text-cream-2 shrink-0">{f.id}</span>
                  <span
                    className={`font-mono text-[0.625rem] min-w-0 flex-1 truncate ${
                      f.tone === "err" ? "text-err-n" : "text-ok-n"
                    }`}
                  >
                    {f.state}
                  </span>
                  <span className="font-mono text-[0.5625rem] text-cream-3 shrink-0">read the case →</span>
                </a>
              ))}
            </div>

            {/* scope rows */}
            <div className="mt-4 border border-nline rounded-[3px] overflow-hidden font-mono text-[0.625rem]">
              {[
                ["endpoints walked", `${unit.endpoints} · ${unit.coverage}%`],
                ["repos", unit.repos],
                ["cloud", unit.accounts === "—" ? "none in this unit" : unit.accounts],
                ["cadence", "on every merge · nightly full walk"],
              ].map(([k, v], i) => (
                <p key={k} className={`flex justify-between gap-3 px-3.5 py-2 ${i > 0 ? "border-t border-nline" : ""} bg-night-2`}>
                  <span className="text-cream-3">{k}</span>
                  <span className="text-cream-2 text-right">{v}</span>
                </p>
              ))}
            </div>
          </div>
        </div>
      </div>

      {/* window footer */}
      <div className="border-t border-nline bg-night px-4 sm:px-5 py-3">
        <p className="font-mono text-[0.5625rem] text-cream-3">
          the map is rebuilt from the run, not from a spreadsheet — scope drift is a stop condition
        </p>
      </div>
    </div>
  );
}
