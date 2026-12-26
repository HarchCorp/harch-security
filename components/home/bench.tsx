import { Glyph } from "@/components/fx/glyphs";

/* ============================================================================
   The bench (chantier 143) — the lab's research instrument, the reference's
   bench grammar in Harch's own honest register.

   The reference's bench answers "which configuration confirms the most
   vulnerabilities." Harch cannot publish that comparison — no invented
   performance claims. What the lab DOES own, and can show exactly, is the
   discipline every candidate passes: reproduced from a clean session before
   it counts, dropped when it doesn't, closed only by a failing retest.

   So the bench is the funnel — two tiers off the canon's own arithmetic
   (ENGAGEMENT: 07 candidates = 05 reported + 02 dropped; 05 reported =
   03 fixed + 01 came-back + 01 open; retests 12 run · 11 passed):
   the bar (07 candidates) and the five reported (where they stand now).
   Every number derives from canon.ts; nothing is invented for the table's
   sake. Illustrative — Meridian is a fictional target.
   ========================================================================== */

/* tier one — the bar: what happened to the 07 candidates the runs raised */
const THE_BAR = [
  {
    name: "Reported — reproduced with proof",
    sub: "clean-session replay before it counts",
    count: 5,
    of: 7,
    pct: 71,
    tone: "var(--color-acid-night)",
  },
  {
    name: "Dropped — never reported",
    sub: "never reproduced, never counted",
    count: 2,
    of: 7,
    pct: 29,
    tone: "var(--color-cream-3)",
  },
];

/* tier two — the five reported: where each stands today */
const THE_FIVE = [
  { name: "Closed", note: "fix landed · retest passed", count: 3, chip: "chip chip-ok" },
  { name: "Reopened", note: "a later change undid the fix", count: 1, chip: "chip chip-high" },
  { name: "Open", note: "fix awaited · retest armed", count: 1, chip: "chip chip-critical" },
];

export function TheBench() {
  return (
    <div className="relative !bg-night !border-nline rounded-[2px] p-6 sm:p-7">
      {/* the registration ticks — the bench frame's own cross marks */}
      <span aria-hidden="true" className="absolute font-mono text-[0.75rem] leading-none text-cream-3 select-none -top-2.5 -left-1.5">+</span>
      <span aria-hidden="true" className="absolute font-mono text-[0.75rem] leading-none text-cream-3 select-none -top-2.5 -right-1.5">+</span>
      <span aria-hidden="true" className="absolute font-mono text-[0.75rem] leading-none text-cream-3 select-none -bottom-3 -left-1.5">+</span>
      <span aria-hidden="true" className="absolute font-mono text-[0.75rem] leading-none text-cream-3 select-none -bottom-3 -right-1.5">+</span>

      {/* header */}
      <div className="flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1 mb-4">
        <p className="font-mono text-[0.6875rem] tracking-[0.12em] uppercase text-acid-night flex items-center gap-2">
          <Glyph name="probe" size={13} className="text-acid-night" />
          The bench
        </p>
        <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3">
          how a candidate becomes a finding
        </p>
      </div>

      {/* ---------------------------------------------------------- tier 1 -- */}
      <p className="font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 mb-2">
        The bar — 07 candidates raised
      </p>
      <div className="flex flex-col">
        {THE_BAR.map((r, i) => (
          <div key={r.name} className="py-[9px] border-t border-nline">
            {/* mobile — stacked row */}
            <div className="sm:hidden">
              <p className="flex items-baseline justify-between gap-3 mb-1">
                <span className="font-mono text-[0.6875rem] tracking-[0.05em] min-w-0 truncate"
                  style={{ color: i === 0 ? "var(--color-acid-night)" : "var(--color-cream-2)" }}>
                  {r.name}
                </span>
                <span className="font-mono text-[0.6875rem] text-cream-2 shrink-0">
                  {String(r.count).padStart(2, "0")}/{String(r.of).padStart(2, "0")}
                </span>
              </p>
              <div className="h-[7px] bg-night-3 border border-nline overflow-hidden rounded-[1px]">
                <div
                  className="segbar segfill-segments h-full"
                  style={{ "--w": `${r.pct}%`, transitionDelay: `${i * 130}ms`, color: r.tone } as React.CSSProperties}
                />
              </div>
              <p className="mt-1 font-mono text-[0.5625rem] tracking-[0.06em] uppercase text-cream-3">
                {r.sub} · {r.pct}%
              </p>
            </div>
            {/* sm+ — the table row: name+sub | bar | count | percent */}
            <div className="hidden sm:grid grid-cols-[1fr_96px_54px_44px] items-center gap-3">
              <p className="min-w-0 leading-tight">
                <span className="block font-mono text-[0.6875rem] tracking-[0.05em]"
                  style={{ color: i === 0 ? "var(--color-acid-night)" : "var(--color-cream-2)" }}>
                  {r.name}
                </span>
                <span className="block font-mono text-[0.5625rem] tracking-[0.06em] uppercase text-cream-3 mt-0.5">{r.sub}</span>
              </p>
              <div className="h-[7px] bg-night-3 border border-nline overflow-hidden rounded-[1px]">
                <div
                  className="segbar segfill-segments h-full"
                  style={{ "--w": `${r.pct}%`, transitionDelay: `${i * 130}ms`, color: r.tone } as React.CSSProperties}
                />
              </div>
              <p className="text-right font-mono text-[0.6875rem] text-cream-2">
                {String(r.count).padStart(2, "0")}/{String(r.of).padStart(2, "0")}
              </p>
              <p className="text-right font-mono text-[0.6875rem]" style={{ color: r.tone }}>{r.pct}%</p>
            </div>
          </div>
        ))}
      </div>

      {/* ---------------------------------------------------------- tier 2 -- */}
      <p className="mt-5 mb-2 font-mono text-[0.5625rem] tracking-[0.16em] uppercase text-cream-3 flex items-center gap-2">
        <Glyph name="retest" size={13} className="text-cream-3" />
        The five reported — where they stand
      </p>
      <div className="flex flex-col">
        {THE_FIVE.map((r) => (
          <div key={r.name} className="py-[9px] border-t border-nline flex items-center gap-3">
            <span className="font-mono text-[0.6875rem] tracking-[0.05em] text-cream-2 min-w-0">{r.name}</span>
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] uppercase text-cream-3 truncate hidden sm:inline">{r.note}</span>
            <span className={`${r.chip} !text-[0.5625rem] !py-0.5 !px-1.5 ml-auto shrink-0`}>
              {String(r.count).padStart(2, "0")}
            </span>
          </div>
        ))}
        {/* the five at a glance — one segmented strip, the state grammar the
            console's severity bar already owns */}
        <div className="mt-3 flex h-[7px] rounded-[1px] overflow-hidden border border-nline" aria-hidden="true">
          <span className="bg-ok-n" style={{ flex: 3 }} title="closed" />
          <span className="bg-warn-n" style={{ flex: 1 }} title="reopened" />
          <span className="bg-err-n" style={{ flex: 1 }} title="open" />
        </div>
      </div>

      {/* footer — the retest ledger line + the honesty note */}
      <p className="mt-5 pt-3 border-t border-nline font-mono text-[0.5625rem] tracking-[0.06em] uppercase text-cream-3 leading-relaxed">
        Retests 12 run · 11 passed — the failed replay is the reopen, not a doubt.
      </p>
      <p className="mt-2 font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3/70 leading-relaxed">
        Illustrative — Meridian is a fictional target · the discipline is the product
      </p>
    </div>
  );
}
