"use client";

/* ============================================================================
   RoleToFix (chantier 190) — /products/cloud-security, the reference's
   "from a read-only role to a merged fix" accordion. Their page walks the
   run as three unfolding steps; ours walks the same three in the honest
   voice — the role connects read-only, the route ranks by reach, the cut
   lands as a merged fix with the path retested dead.

   The mechanics: the house accordion grammar (native <details>, the FaqBlock
   pattern — zero JS, keyboard-native, no animation to break). Each panel
   carries its own night window; the windows render unconditionally so the
   interfaces never depend on an expand transition to be seen.
   Illustrative — Meridian is a fictional target; the graph is planned.
   ========================================================================== */

const STEPS: {
  n: string;
  title: string;
  text: string;
  window: { head: string; rows: { k: string; v: string; tone?: "ok" | "err" | "warn" }[]; foot?: string };
}[] = [
  {
    n: "01",
    title: "The role connects — read-only, in writing",
    text: "One IAM role, read-only, scoped in the engagement letter: it can list and describe, never write, never assume. The graph walk starts from what your estate actually exposes — nothing is deployed into your accounts.",
    window: {
      head: "harch cloud — role assumed",
      rows: [
        { k: "role", v: "arn:aws:iam::…:role/harch-readonly" },
        { k: "grants", v: "List · Describe · Get — no writes" },
        { k: "walk", v: "3 accounts · 117 identities · 9 exposures" },
        { k: "deployed", v: "nothing — the walk is read-only", tone: "ok" },
      ],
    },
  },
  {
    n: "02",
    title: "The route ranks — by what it reaches",
    text: "Exposure, identities and permissions join into one graph, and the routes an attacker could actually walk come out ranked: public API → over-privileged role → exports bucket — four hops, one choke point, ranked above a thousand standalone alerts.",
    window: {
      head: "harch cloud — path ranked 01",
      rows: [
        { k: "path", v: "public api → fn:render → role/exports-rw → bucket", tone: "err" },
        { k: "reach", v: "customer exports · 4 hops · cross-account" },
        { k: "rank", v: "01 of 06 — reach beats count", tone: "warn" },
        { k: "fix at", v: "the role — one policy line kills the route" },
      ],
    },
  },
  {
    n: "03",
    title: "The cut merges — and the path retests dead",
    text: "The fix is the smallest policy change that kills the route, drafted as a PR against your infrastructure code. When it merges, the walk replays the same path — the route dies at the choke point, the finding closes on the retest, not on a click.",
    window: {
      head: "harch cloud — retest after merge",
      rows: [
        { k: "pr", v: "#312 — exports-rw scoped to Get only" },
        { k: "replay", v: "public api → fn:render → DENY", tone: "ok" },
        { k: "route", v: "dead at the choke point — 4 hops → 2", tone: "ok" },
        { k: "finding", v: "closed by retest · waiver: none", tone: "ok" },
      ],
      foot: "the same replay standard that files a finding closes it",
    },
  },
];

export function RoleToFix() {
  return (
    <div>
      <style>{`
        .rtf-q { transition: color var(--dur-move) var(--ease-harch); }
        .rtf-q:hover, .rtf-q:focus-visible { color: var(--color-ink); }
      `}</style>
      <div className="hairline-t">
        {STEPS.map((s, i) => (
          <details key={s.n} className="hairline-b" open={i === 0}>
            <summary className="rtf-q list-none cursor-pointer">
              <span className="flex items-start justify-between gap-4 py-5">
                <span className="flex items-baseline gap-4">
                  <span className="font-mono text-[0.75rem] text-ink-3 shrink-0" aria-hidden="true">
                    {s.n}
                  </span>
                  <span className="font-display text-[1.0625rem] text-ink-2">{s.title}</span>
                </span>
                <span
                  className="text-ink-3 transition-transform duration-200 shrink-0 mt-1 group-open:rotate-45"
                  aria-hidden="true"
                >
                  <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                    <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.4" />
                  </svg>
                </span>
              </span>
            </summary>
            <div className="grid md:grid-cols-[1fr_1.1fr] gap-6 pb-6">
              <p className="text-small muted-2 leading-relaxed">{s.text}</p>
              <div className="min-w-0">
                <div className="border border-nline bg-night-2 rounded-[3px] overflow-hidden font-mono">
                  <div className="flex items-center justify-between px-3 py-2 border-b border-nline">
                    <span className="text-[0.625rem] text-cream-3">{s.window.head}</span>
                    <span className="text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3/70">
                      planned · as designed
                    </span>
                  </div>
                  <div className="px-3 py-3 text-[0.6875rem] leading-[2]">
                    {s.window.rows.map((r) => (
                      <p key={r.k} className="flex flex-wrap items-baseline gap-x-3 gap-y-0.5">
                        <span className="text-cream-3/70 w-[4.5rem] shrink-0">{r.k}</span>
                        <span
                          className={
                            r.tone === "ok" ? "text-ok-n" : r.tone === "err" ? "text-err-n" : r.tone === "warn" ? "text-warn-n" : "text-cream"
                          }
                        >
                          {r.v}
                        </span>
                      </p>
                    ))}
                  </div>
                </div>
                {s.window.foot && (
                  <p className="mt-2 text-[0.625rem] text-cream-3/70 font-mono">{s.window.foot}</p>
                )}
              </div>
            </div>
          </details>
        ))}
      </div>
      <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
        Illustrative — the cloud graph is planned · Meridian is a fictional target
      </p>
    </div>
  );
}
