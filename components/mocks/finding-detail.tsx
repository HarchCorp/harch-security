"use client";

/* FindingDetail 2.0 (chantier 129) — the case file, operable.
   What was a poster becomes a window: a delta ledger (new / fixed / still
   there / came back / dropped) that filters the finding's history, and four
   real tabs — Solution, Reproduction, Network requests, Analysis — the same
   surfaces the shipped product will carry. CVSS dial draws on view; the
   retest chip stays live. Illustrative; Meridian is a fictional target. */

import { useState } from "react";
import { Corners } from "@/components/fx/corners";
import { MockTabs, TabPanel } from "@/components/fx/mock-tabs";
import { Dial } from "@/components/fx/dial";

/* ---------------------------------------------------------------- delta bar */
const DELTAS = [
  { id: "new", label: "New", n: 1 },
  { id: "fixed", label: "Fixed", n: 1 },
  { id: "still", label: "Still there", n: 0 },
  { id: "back", label: "Came back", n: 1 },
  { id: "dropped", label: "Dropped", n: 2 },
] as const;

const DELTA_NOTE: Record<string, string> = {
  new: "First run that reproduced it — 68 days ago, on run 041.",
  fixed: "Closed on Nov 11 by PR #512 (scope the query by orgId) — verified by retest.",
  still: "Nothing here — nothing survived from run to run without a fix landing.",
  back: "A later run found it open again: the orgId check was reverted in a refactor. The chain of custody is kept — both events are cited.",
  dropped: "Two candidates never replayed from a clean session. They are dropped, not reported — you can still read why in the run log.",
};

/* ------------------------------------------------------------------- data -- */
const NET_ROWS = [
  { m: "GET", u: "/api/v1/orders/1043", code: "200", who: "session A — owner", tone: "ok" },
  { m: "GET", u: "/api/v1/orders/1043", code: "200", who: "session B — not the owner", tone: "err" },
  { m: "GET", u: "/api/v1/orders/1044", code: "200", who: "session B — not the owner", tone: "err" },
  { m: "GET", u: "/api/v1/orders/1043", code: "403", who: "after the fix — retest", tone: "ok2" },
] as const;

const ANALYSIS = [
  ["Class", "Broken function-level authorization (CWE-284) — object-level check missing"],
  ["Reach", "Any authenticated session of any tenant — no privilege required"],
  ["Impact", "Read access to other tenants' order history: items, totals, delivery addresses"],
  ["Why scanners miss it", "The endpoint is correctly authenticated; only the object ownership is wrong"],
] as const;

/* ----------------------------------------------------------------- window -- */
export function FindingDetail({ className = "", compact = false }: { className?: string; compact?: boolean }) {
  const [tab, setTab] = useState("repro");
  const [delta, setDelta] = useState("back");

  /* the compact cut — the walk window's edition: the case file's header (the
     dial, the chips) and the reproduction itself. The delta ledger and the
     four surfaces live in the console cut below. */
  if (compact) {
    return (
      <div
        className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)] ${className}`}
      >
        <Corners />
        <div className="px-4 py-2.5 border-b border-nline bg-night flex items-start gap-4">
          <Dial score="8.2" />
          <div className="min-w-0 flex-1">
            <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">Finding 001 · checkout-web</p>
            <p className="font-display text-[1.0625rem] text-cream mt-1 leading-snug">
              IDOR on /api/v1/orders/:id
            </p>
            <div className="mt-2 flex flex-wrap gap-2">
              <span className="chip chip-high !text-[0.5625rem] !py-0.5 !px-1.5">high · 8.2</span>
              <span className="chip chip-proof !text-[0.5625rem] !py-0.5 !px-1.5">reproduced with proof</span>
            </div>
          </div>
        </div>
        <div className="px-4 py-2.5">
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-1.5">
            How the agent reproduced it
          </p>
          <ol className="flex flex-col gap-1.5">
            {[
              "A normal user of tenant A requests tenant B's order.",
              "It comes back — the object check is missing.",
            ].map((s, i) => (
              <li key={i} className="flex gap-3 text-[0.8125rem] text-cream-2 leading-snug">
                <span className="font-mono text-[0.625rem] text-acid-night shrink-0 pt-0.5">{String(i + 1).padStart(2, "0")}</span>
                <span>{s}</span>
              </li>
            ))}
          </ol>
          <pre className="code-block !bg-night !text-[0.6875rem] !p-2.5 !leading-[1.6] mt-2.5">{`$ curl -H "Authorization: Bearer $TENANT_B" \\
    https://checkout.meridian.shop/api/v1/orders/1043
HTTP/1.1 200 OK — tenant B reads tenant A's order`}</pre>
        </div>
      </div>
    );
  }

  return (
    <div
      className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)] ${className}`}
      style={{
        "--sep": "var(--color-nline)",
        "--tab-dim": "var(--color-cream-3)",
        "--tab-lit": "var(--color-cream)",
        "--tab-accent": "var(--color-acid-night)",
        "--tab-hi": "rgba(212,243,74,0.08)",
      } as React.CSSProperties}
    >
      <Corners />
      {/* header */}
      <div className="px-4 sm:px-5 py-4 border-b border-nline bg-night flex items-start gap-4">
        <Dial score="8.2" />
        <div className="min-w-0 flex-1">
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">Finding 001 · checkout-web</p>
          <p className="font-display text-[1.0625rem] text-cream mt-1 leading-snug">
            IDOR on /api/v1/orders/:id
          </p>
          <p className="font-mono text-[0.625rem] text-cream-3 mt-1">
            checkout.meridian.shop · first seen 68d ago
          </p>
          <div className="mt-2.5 flex flex-wrap gap-2">
            <span className="chip chip-high !text-[0.5625rem] !py-0.5 !px-1.5">high · 8.2</span>
            <span className="chip chip-proof !text-[0.5625rem] !py-0.5 !px-1.5">reproduced with proof</span>
            <span className="chip chip-neutral !text-[0.5625rem] !py-0.5 !px-1.5 !gap-1">
              <i className="w-1 h-1 rounded-full bg-acid-night h-blink" aria-hidden="true" />
              retest · 2m
            </span>
          </div>
        </div>
      </div>

      {/* delta ledger — run over run */}
      <div className="px-4 sm:px-5 pt-3.5">
        <div className="deltabar" role="group" aria-label="Finding history across runs">
          {DELTAS.map((d) => (
            <button
              key={d.id}
              type="button"
              className="dchip"
              aria-pressed={delta === d.id}
              onClick={() => setDelta(d.id)}
            >
              {d.label} <b>{String(d.n).padStart(2, "0")}</b>
            </button>
          ))}
        </div>
        <p key={delta} className="mt-2 font-mono text-[0.5625rem] text-cream-3 leading-relaxed mpanel">
          {DELTA_NOTE[delta]}
        </p>
      </div>

      {/* tabs */}
      <div className="px-2 sm:px-3.5 mt-3">
        <MockTabs
          tabs={[
            { id: "solution", label: "Solution" },
            { id: "repro", label: "Reproduction" },
            { id: "net", label: "Network requests", count: 4 },
            { id: "analysis", label: "Analysis" },
          ]}
          active={tab}
          onChange={setTab}
          label="Finding surfaces"
        />
      </div>

      {/* panels */}
      <div className="px-4 sm:px-5 py-4 min-h-[248px]">
        <TabPanel id="repro" active={tab}>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3">
            How the agent reproduced it
          </p>
          <ol className="flex flex-col gap-2.5 mb-4">
            {[
              "Sign in as a normal user of tenant A — no special privileges.",
              "Request the order history of tenant B through the same endpoint.",
              "Tenant B's orders come back in the response — the object check is missing.",
            ].map((s, i) => (
              <li key={i} className="flex gap-3 text-[0.8125rem] text-cream-2 leading-relaxed">
                <span className="font-mono text-[0.625rem] text-acid-night shrink-0 pt-1">{String(i + 1).padStart(2, "0")}</span>
                <span>{s}</span>
              </li>
            ))}
          </ol>
          <pre className="code-block !bg-night !text-[0.6875rem] !p-3.5">{`# replayable — two sessions, one order
$ curl -H "Authorization: Bearer $TENANT_B" \\
    https://checkout.meridian.shop/api/v1/orders/1043

HTTP/1.1 200 OK
{ "id": 1043, "items": [...], "customer_email": "…" }`}</pre>
        </TabPanel>

        <TabPanel id="solution" active={tab}>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3">
            The fix, written by the agent
          </p>
          <div className="border border-nline rounded-[3px] overflow-hidden font-mono text-[0.6875rem]">
            <p className="px-3.5 py-1.5 bg-night text-cream-3 text-[0.5625rem] tracking-[0.1em] uppercase border-b border-nline">
              src/api/orders.ts — line 41
            </p>
            <p className="px-3.5 leading-[2.1] bg-err-n/10 text-err-n">
              <span className="inline-block w-6 text-right mr-3 select-none opacity-60">41</span>
              - const order = await db.order.findUnique({"{"} where: {"{ id }"} {"}"})
            </p>
            <p className="px-3.5 leading-[2.1] bg-ok-n/10 text-ok-n">
              <span className="inline-block w-6 text-right mr-3 select-none opacity-60">41</span>
              + const order = await db.order.findFirst({"{"} where: {"{ id, orgId: session.orgId }"}, null: "reject" {"}"})
            </p>
          </div>
          <p className="mt-3.5 text-[0.8125rem] text-cream-2 leading-relaxed">
            Scope the lookup to the caller&apos;s tenant, then reject instead of returning null — and the retest
            proves the boundary holds before the finding closes.
          </p>
          <div className="mt-3.5 flex flex-wrap gap-2">
            <span className="btn btn-primary !text-[0.5625rem] !py-1.5 !px-2.5 pointer-events-none">Open as a draft PR</span>
            <span className="btn btn-ghost !text-[0.5625rem] !py-1.5 !px-2.5 pointer-events-none !text-cream">Copy agent prompt</span>
          </div>
        </TabPanel>

        <TabPanel id="net" active={tab}>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3">
            The exact requests — as recorded by the harness
          </p>
          <div className="border border-nline rounded-[3px] overflow-hidden font-mono text-[0.625rem]">
            {NET_ROWS.map((r, i) => (
              <p key={i} className={`flex items-center gap-2.5 px-3 py-2 ${i > 0 ? "border-t border-nline" : ""} bg-night-2`}>
                <span className="w-8 shrink-0 text-cream-3">{r.m}</span>
                <span className="min-w-0 flex-1 truncate text-cream-2">{r.u}</span>
                <span className="hidden sm:inline shrink-0 text-cream-3 truncate max-w-[200px]">{r.who}</span>
                <span className={`shrink-0 px-1.5 py-px rounded-[2px] border ${
                  r.tone === "err" ? "text-err-n border-err-n/40" : "text-ok-n border-ok-n/40"
                }`}>{r.code}</span>
              </p>
            ))}
          </div>
          <p className="mt-3 font-mono text-[0.5625rem] text-cream-3 leading-relaxed">
            Session B is not the owner — a 200 here is the finding. After the fix, the same call returns 403.
          </p>
        </TabPanel>

        <TabPanel id="analysis" active={tab}>
          <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3 mb-3">
            Why it counts — the reasoning on record
          </p>
          <dl className="flex flex-col">
            {ANALYSIS.map(([k, v], i) => (
              <div key={k} className={`grid grid-cols-[92px_1fr] gap-3 py-2.5 ${i > 0 ? "border-t border-nline" : ""}`}>
                <dt className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3 pt-0.5">{k}</dt>
                <dd className="text-[0.8125rem] text-cream-2 leading-relaxed">{v}</dd>
              </div>
            ))}
          </dl>
        </TabPanel>
      </div>

      <p className="px-4 sm:px-5 pb-3 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3/70">
        Illustrative — Meridian is a fictional target
      </p>
    </div>
  );
}
