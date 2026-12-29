"use client";

import { useState } from "react";

/* ============================================================================
   RepoRoom (chantier 190) — /products/white-box-pentest, the reference's
   "one place for everything in the repository". Their page parks the code,
   the finding and the fix in one browser frame; ours parks the same three
   honestly: the tree, the origin line inked, the finding riding the line —
   and files without findings say so.

   The mechanics, from the score:
     — file selection swaps the code pane with the house crossfade (0.24s
       --ease-harch, rise 8px; nothing slides more than it must);
     — the finding chip rides the origin line — it belongs to the line, not
       to the page chrome, so it moves with the file that owns it;
     — the "walked, nothing filed" state is a first-class state, not an
       empty panel: the honest answer for clean files;
     — reduced motion: panes swap instantly.
   Illustrative — Meridian is a fictional target.
   ========================================================================== */

type FileKey = "orders" | "invoices" | "auth";

const FILES: {
  key: FileKey;
  path: string;
  findings: number;
  lines: { n: number; code: string; bad?: boolean }[];
  finding?: { id: string; title: string; sev: string; proof: string };
}[] = [
  {
    key: "orders",
    path: "src/api/orders.ts",
    findings: 1,
    lines: [
      { n: 38, code: "router.get(\"/api/v1/orders/:id\", requireSession, async (req, res) => {" },
      { n: 39, code: "  const order = await db.findFirst({" },
      { n: 40, code: "    where: { id: req.params.id }," },
      { n: 41, code: "    // owner never consulted — any tenant reads any order", bad: true },
      { n: 42, code: "  });" },
      { n: 43, code: "  res.json(order);" },
      { n: 44, code: "});" },
    ],
    finding: { id: "F-001", title: "IDOR — order fetched by id, owner never checked", sev: "high", proof: "replayed on the live app · 200" },
  },
  {
    key: "invoices",
    path: "src/routes/invoices.ts",
    findings: 1,
    lines: [
      { n: 39, code: "router.get(\"/invoices/:id/pdf\", requireSession, async (req, res) => {" },
      { n: 40, code: "  const invoice = await db.invoice.findUnique({" },
      { n: 41, code: "    where: { id: req.params.id },", bad: true },
      { n: 42, code: "    // orgId never in the query — tenant boundary crossed" },
      { n: 43, code: "  });" },
      { n: 44, code: "  res.send(invoice.pdf);" },
    ],
    finding: { id: "F-002", title: "Tenant boundary — invoice pdf without an org check", sev: "high", proof: "replayed on the live app · 200" },
  },
  {
    key: "auth",
    path: "src/lib/auth.ts",
    findings: 0,
    lines: [
      { n: 12, code: "export function requireSession(req, res, next) {" },
      { n: 13, code: "  const token = parseBearer(req.headers.authorization);" },
      { n: 14, code: "  if (!token) return res.status(401).end();" },
      { n: 15, code: "  req.session = verify(token);" },
      { n: 16, code: "  next();" },
      { n: 17, code: "}" },
    ],
  },
];

export function RepoRoom() {
  const [file, setFile] = useState<FileKey>("orders");

  const current = FILES.find((f) => f.key === file) ?? FILES[0];

  return (
    <div>
      <style>{`
        .rr-in { animation: rr-rise .24s var(--ease-harch) both; }
        @keyframes rr-rise { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
        @media (prefers-reduced-motion: reduce) { .rr-in { animation: none; } }
      `}</style>

      <div className="night relative" aria-label="Illustrative — the repository in one place">
        <div className="border border-nline bg-night rounded-[3px] overflow-hidden font-mono">
          <div className="flex items-center gap-1.5 px-3 py-2 border-b border-nline">
            <i className="w-2 h-2 rounded-full bg-nline-2" />
            <i className="w-2 h-2 rounded-full bg-nline-2" />
            <i className="w-2 h-2 rounded-full bg-nline-2" />
            <span className="ml-2 text-[0.625rem] text-cream-3">meridian/payments-api — read-only</span>
            <span className="ml-auto text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3">scan #14</span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-[11rem_1fr]">
            {/* the tree — every file a stop, findings marked */}
            <div className="border-b md:border-b-0 md:border-r border-nline py-2" role="group" aria-label="Repository files">
              {FILES.map((f) => {
                const on = file === f.key;
                return (
                  <button
                    key={f.key}
                    type="button"
                    aria-pressed={on}
                    onClick={() => setFile(f.key)}
                    className={`w-full flex items-center gap-2 px-3 py-1.5 text-left text-[0.6875rem] transition-colors duration-150 ${
                      on ? "bg-night-3 text-cream" : "text-cream-3 hover:text-cream-2"
                    }`}
                  >
                    <span className={f.findings ? "text-err-n" : "text-nline-2"} aria-hidden="true">
                      {f.findings ? "●" : "○"}
                    </span>
                    <span className="truncate">{f.path}</span>
                    {f.findings > 0 && (
                      <span className="ml-auto shrink-0 rounded-[2px] border border-err-n/40 px-1 text-[0.5625rem] text-err-n">
                        {f.findings}
                      </span>
                    )}
                  </button>
                );
              })}
              <p className="px-3 pt-2 pb-1 text-[0.5625rem] tracking-[0.1em] uppercase text-cream-3/70">
                214 endpoints · 4 flows walked
              </p>
            </div>

            {/* the code — the origin line inked, the finding riding it */}
            <div className="min-w-0">
              <div key={file} className="rr-in py-2 text-[0.6875rem] sm:text-[0.75rem] leading-[1.9]">
                {current.lines.map((l) => (
                  <p
                    key={l.n}
                    className={`flex gap-3 px-3 ${l.bad ? "bg-err-n/10 text-cream" : "text-cream-3/90"}`}
                  >
                    <span className="w-6 shrink-0 text-right text-cream-3/50 select-none" aria-hidden="true">
                      {l.n}
                    </span>
                    <span className="min-w-0 break-words">{l.code}</span>
                  </p>
                ))}
              </div>

              {/* the finding rail — on the file that owns it, or the honest clean */}
              <div key={`${file}-f`} className="rr-in border-t border-nline px-3 py-2.5">
                {current.finding ? (
                  <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1 text-[0.6875rem]">
                    <span className="text-err-n">{current.finding.id}</span>
                    <span className="text-cream">{current.finding.title}</span>
                    <span className="text-warn-n">{current.finding.sev}</span>
                    <span className="text-ok-n">proof ✓</span>
                    <span className="text-cream-3">{current.finding.proof}</span>
                  </div>
                ) : (
                  <p className="text-[0.6875rem] text-cream-3">
                    walked — nothing filed: this file&apos;s findings did not survive the replay.
                  </p>
                )}
              </div>
            </div>
          </div>
        </div>
        <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
          Illustrative — Meridian is a fictional target · the repo stays read-only
        </p>
      </div>
    </div>
  );
}
