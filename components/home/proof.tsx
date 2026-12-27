"use client";

import { useState } from "react";
import { Reveal } from "@/components/reveal";
import { Chip } from "@/components/ui";
import { Glyph, type GlyphName } from "@/components/fx/glyphs";

/* The finding-detail mock: an accordion of proof artifacts. */

const ROWS: { title: string; body: string; text: string; glyph: GlyphName }[] = [
  {
    title: "See the reproduction",
    body: "panel-curl",
    glyph: "probe",
    text: "The exact requests that make this real — replayable with two sessions, copyable as a script. If it can't be replayed, it isn't in your queue.",
  },
  {
    title: "Where it was written",
    body: "panel-origin",
    glyph: "git",
    text: "The line that introduced the flaw, the commit that merged it, the infrastructure that serves it, and the infrastructure-as-code file that declared it.",
  },
  {
    title: "The fix, ready to hand off",
    body: "panel-fix",
    glyph: "branch",
    text: "A scoped diff your engineer can review — or a draft prompt for the coding agent that made the change in the first place.",
  },
  {
    title: "Retest in one click",
    body: "panel-retest",
    glyph: "retest",
    text: "The proof replays after every fix attempt. The finding closes when the replay fails — never because someone clicked 'resolved'.",
  },
];

function Panel({ kind }: { kind: (typeof ROWS)[number]["body"] }) {
  if (kind === "panel-curl") {
    return (
      <pre className="code-block !bg-night-3 text-[0.75rem]">{`# two sessions, one order — the object-level check is missing
$ curl -H "Authorization: Bearer $TENANT_A" \\
    https://checkout.meridian.shop/api/v1/orders/1043
HTTP/1.1 200 OK

$ curl -H "Authorization: Bearer $TENANT_B" \\
    https://checkout.meridian.shop/api/v1/orders/1043
HTTP/1.1 200 OK        # tenant B reads tenant A's order`}</pre>
    );
  }
  if (kind === "panel-origin") {
    return (
      <div className="grid grid-cols-2 gap-px bg-nline border border-nline rounded-[3px] overflow-hidden font-mono text-[0.75rem]">
        {[
          ["Written in", "src/api/orders.ts:41"],
          ["Merged in", "PR #482 · 71 days ago"],
          ["Served by", "ECS task checkout-7f3b"],
          ["Declared in", "terraform/checkout.tf"],
        ].map(([k, v]) => (
          <div key={k} className="bg-night-2 px-4 py-3.5">
            <p className="text-[0.625rem] tracking-[0.12em] uppercase text-cream-3">{k}</p>
            <p className="text-cream mt-1.5 break-words">{v}</p>
          </div>
        ))}
      </div>
    );
  }
  if (kind === "panel-fix") {
    return (
      <pre className="code-block !bg-night-3 text-[0.75rem]">{`- const order = await db.order.findUnique({
-   where: { id: req.params.id },
- })
+ const order = await db.order.findUnique({
+   where: { id: req.params.id, orgId: req.org.id },
+ })`}</pre>
    );
  }
  return (
    <div className="border border-nline rounded-[3px] bg-night-2 px-4 py-4 font-mono text-[0.75rem] text-cream-2 flex flex-col gap-2.5">
      <p className="flex justify-between">
        <span className="text-cream-3">retest 03</span>
        <span className="text-acid-night">replaying the proof… 2m</span>
      </p>
      <p className="flex justify-between">
        <span className="text-cream-3">retest 02</span>
        <span className="text-warn-n">still reproduces — fix incomplete</span>
      </p>
      <p className="flex justify-between">
        <span className="text-cream-3">last full run</span>
        <span className="text-cream">1h 4m</span>
      </p>
      <p className="text-cream-3 pt-2 border-t border-nline">
        status: open until the replay fails
      </p>
    </div>
  );
}

export function ProofSection() {
  const [open, setOpen] = useState(0);
  return (
    <section className="night bg-night bg-dots-night relative hairline-b-0">
      <div className="container-h py-section">
        <Reveal className="max-w-3xl">
          <p className="kicker kicker-acid mb-5">The standard of proof</p>
          <h2 className="display-2 text-cream">
            Evidence is the product.
            <br />
            <span className="text-cream-2">Everything else is commentary.</span>
          </h2>
          <p className="mt-6 text-body muted-2 max-w-2xl">
            A finding without proof is a rumor. Every Harch finding carries its own reproduction —
            the requests, the impact, the origin line, the fix, and the retest that will close it.
          </p>
        </Reveal>

        <Reveal delay={120} className="mt-10 max-w-5xl grid lg:grid-cols-[1.6fr_1fr] gap-8 items-start">
          {/* finding header */}
          <div>
            <div className="panel !bg-night-2 !border-nline rounded-t-[4px] px-5 sm:px-7 py-5 flex flex-wrap items-center justify-between gap-4">
            <div>
              <p className="font-mono text-[0.625rem] tracking-[0.14em] uppercase text-cream-3 mb-1.5">
                Finding 001 — checkout-web
              </p>
              <p className="font-display text-[1.1875rem] text-cream">
                IDOR on /api/v1/orders/:id
              </p>
              <p className="font-mono text-[0.75rem] text-cream-3 mt-1">
                any session reads any tenant&apos;s order
              </p>
            </div>
            <div className="flex gap-2 flex-wrap">
              <Chip tone="critical">cvss 8.2 · high</Chip>
              <Chip tone="proof">reproduced with proof</Chip>
            </div>
          </div>

          {/* accordion */}
          <div className="panel !bg-night-2 !border-nline !border-t-0 rounded-b-[4px]">
            {ROWS.map((r, i) => (
              <div key={r.title} className={i > 0 ? "border-t border-nline" : ""}>
                <button
                  aria-expanded={open === i}
                  onClick={() => setOpen(open === i ? -1 : i)}
                  className="w-full flex items-center justify-between gap-4 px-5 sm:px-7 py-4 text-left"
                >
                  <span className="flex items-center gap-4">
                    <span className="font-mono text-[0.75rem] text-cream-3">{String(i + 1).padStart(2, "0")}</span>
                    <Glyph name={r.glyph} size={14} className={`shrink-0 transition-colors ${open === i ? "text-acid-night" : "text-cream-3/70"}`} />
                    <span className="font-display text-[1rem] text-cream">{r.title}</span>
                  </span>
                  <span
                    className={`text-cream-3 transition-transform duration-300 mt-[2px] ${open === i ? "rotate-45" : ""}`}
                    aria-hidden="true"
                  >
                    <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                      <path d="M6 1v10M1 6h10" stroke="currentColor" strokeWidth="1.3" />
                    </svg>
                  </span>
                </button>
                <div className="acc-panel" data-open={open === i}>
                  <div>
                    <div className="px-5 sm:px-7 pb-6">
                      <p className="text-small muted-2 mb-4 max-w-xl">{r.text}</p>
                      <Panel kind={r.body} />
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>
          </div>

          {/* what every finding carries — each row its own technical mark
              (chantier 143): the requests are probed, the impact is the
              vault it reaches, the origin is the git commit, the fix the
              branch, the retest the loop that closes */}
          <div className="panel !bg-night-2/60 !border-nline rounded-[4px] p-6 lg:sticky lg:top-24">
            <p className="kicker kicker-acid mb-4">What every finding carries</p>
            <div className="flex flex-col">
              {[
                ["The requests", "replayable — two sessions, one order", "probe"],
                ["The impact", "in plain words, with reach", "vault"],
                ["The origin", "file:line · PR # · workload", "git"],
                ["The fix", "a scoped diff, ready to review", "branch"],
                ["The retest", "closes it — or it stays open", "retest"],
              ].map(([k, v, g], j) => (
                <div key={k} className={`flex gap-4 py-3 ${j > 0 ? "border-t border-nline" : ""}`}>
                  <Glyph name={g as GlyphName} size={15} className="text-acid-night/80 shrink-0 mt-0.5" />
                  <span>
                    <span className="block font-mono text-[0.8125rem] text-cream">{k}</span>
                    <span className="block font-mono text-[0.6875rem] text-cream-3 mt-1">{v}</span>
                  </span>
                </div>
              ))}
            </div>
            <a
              href="/products/pentest#sample-report"
              className="mt-6 inline-block font-mono text-[0.6875rem] text-acid-night underline decoration-acid-night/40 underline-offset-4 hover:decoration-acid-night transition-colors"
            >
              Read the whole sample report →
            </a>
          </div>
        </Reveal>

        {/* dropped row */}
        <Reveal delay={200} className="mt-6 max-w-5xl">
          <div className="flex flex-wrap items-center justify-between gap-4 border border-nline rounded-[3px] bg-night px-5 py-4">
            <p className="font-mono text-[0.75rem] text-cream-3 line-through decoration-cream-3/50">
              coupon applied twice at checkout
            </p>
            <Chip tone="dropped" dot={false}>dropped — didn&apos;t reproduce</Chip>
          </div>
          <p className="mt-4 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-cream-3">
            No maybes in your queue · illustrative — Meridian is a fictional target
          </p>
        </Reveal>
      </div>
    </section>
  );
}
