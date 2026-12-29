"use client";

/* AccessLog (chantier 193-a) — the security page's "spot every probe" panel.
   The reference's grammar: an example access-log terminal where the vendor's
   request-id header is highlighted and every row is a real, attributable
   request. Harch's voice: the rows are the target's own log — what a Meridian
   operator would grep the night run 041 walked the estate. The rows ink in
   one by one (340ms, once, IO-gated); under reduced motion every row rests
   lit. One row is the future finding F-001; one is the dropped candidate —
   the drop list, visible from the outside too. */

import { useEffect, useRef, useState } from "react";

/* the slice — run 041, day 9, 02:14 → 03:07, plus the retest 49 days later.
   RFC 5737 documentation addresses (203.0.113.0/24) — honest by construction. */
const ROWS: { dt: string; method: string; path: string; status: string; ok: boolean; rid: string; note?: string }[] = [
  { dt: "2027-02-14 02:14:07", method: "GET", path: "/login", status: "200", ok: true, rid: "hr-041-7c1a" },
  { dt: "2027-02-14 02:14:31", method: "POST", path: "/api/v1/auth/login", status: "200", ok: true, rid: "hr-041-7c2b" },
  {
    dt: "2027-02-14 02:19:44",
    method: "GET",
    path: "/api/v1/orders/1043",
    status: "200",
    ok: true,
    rid: "hr-041-a3f9",
    note: "session B, tenant A's order — this row became finding F-001",
  },
  { dt: "2027-02-14 02:19:52", method: "GET", path: "/api/v1/orders/1043", status: "200", ok: true, rid: "hr-041-a401", note: "the replay — clean session, reproduced" },
  { dt: "2027-02-14 02:31:10", method: "GET", path: "/api/v1/invoices/889", status: "200", ok: true, rid: "hr-041-b6d2", note: "did not reproduce from clean — dropped, never reported" },
  { dt: "2027-02-14 02:44:02", method: "GET", path: "/.well-known/security.txt", status: "200", ok: true, rid: "hr-041-c08e" },
  { dt: "2027-02-14 03:07:55", method: "GET", path: "/api/v1/orders/1099", status: "200", ok: true, rid: "hr-041-c91d" },
  { dt: "2027-04-04 16:22:41", method: "GET", path: "/api/v1/orders/1043", status: "403", ok: false, rid: "hr-118-e2f7", note: "the retest, 49 days later — the replayed proof failed, F-001 closed" },
];

const EGRESS = "203.0.113.10";

export function AccessLog() {
  const hostRef = useRef<HTMLDivElement>(null);
  const [lit, setLit] = useState(0); /* how many rows are inked */
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    const el = hostRef.current;
    if (!el || typeof IntersectionObserver === "undefined") return;
    const io = new IntersectionObserver(
      (entries) => {
        if (!entries[0].isIntersecting) return;
        io.disconnect();
        if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
          setLit(ROWS.length);
          return;
        }
        /* the ink: one row at a time, 340ms apart, once — then it rests lit.
           threshold 0.12, not the kit's 0.3: on mobile the panel is taller
           than the viewport (measured 1529px at 390px width), so a 0.3 ratio
           never fires until the reader is 200px deep — a dead zone. 0.12
           lights the ink as the panel arrives. */
        const ids = ROWS.map((_, k) => window.setTimeout(() => setLit(k + 1), 380 + 340 * k));
        return () => ids.forEach((id) => window.clearTimeout(id));
      },
      { threshold: 0.12 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);

  async function copyRid() {
    try {
      await navigator.clipboard.writeText("x-harch-request-id: hr-041-a3f9");
      setCopied(true);
      window.setTimeout(() => setCopied(false), 1100);
    } catch {
      /* clipboard unavailable — the chip stays what it is, no feedback */
    }
  }

  return (
    <div ref={hostRef}>
      <style>{`
        .al-row { opacity: 0; transform: translateY(4px); }
        .al-row.al-lit { opacity: 1; transform: none; transition: opacity .26s var(--ease-harch), transform .26s var(--ease-harch); }
        .al-note { opacity: 0; }
        .al-note.al-lit { opacity: 1; transition: opacity .3s var(--ease-harch) .12s; }
        .al-copy { transition: color .18s var(--ease-harch); cursor: pointer; }
        .al-copy:hover { color: var(--color-acid-night); }
        @media (prefers-reduced-motion: reduce) {
          .al-row, .al-note { opacity: 1 !important; transform: none !important; transition: none; }
        }
      `}</style>

      <div
        className="night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_40px_90px_-40px_rgba(21,20,18,0.7)]"
        aria-label="Example access log — what a Harch run looks like from the target side"
      >
        {/* window header — the log's identity + the header your SIEM can key on */}
        <div className="flex flex-wrap items-center justify-between gap-x-4 gap-y-2 px-4 sm:px-5 py-3 border-b border-nline bg-night">
          <p className="font-mono text-[0.6875rem] text-cream-3 truncate">
            <span className="text-cream">meridian-logs</span> — access log{" "}
            <span className="hidden sm:inline">· what the target saw, run 041</span>
          </p>
          <button
            type="button"
            onClick={copyRid}
            className="al-copy font-mono text-[0.625rem] tracking-[0.06em] text-cream-2 border border-nline-2 bg-night rounded-[2px] px-2 py-1 shrink-0"
            aria-label="Copy the request-id header"
          >
            {copied ? (
              <span className="text-acid-night">copied ✓</span>
            ) : (
              <span>
                x-harch-request-id: <span className="text-acid-night">hr-041-a3f9</span> ⧉
              </span>
            )}
          </button>
        </div>

        {/* the column head */}
        <div className="hidden md:grid grid-cols-[10.5rem_3.2rem_1fr_3.2rem_8.5rem_6.5rem] gap-x-4 px-4 sm:px-5 py-2 border-b border-nline bg-night/60 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-cream-3/70">
          <span>timestamp</span>
          <span>method</span>
          <span>path</span>
          <span>status</span>
          <span>source</span>
          <span>request-id</span>
        </div>

        {/* the rows — one per request, each attributable */}
        <div>
          {ROWS.map((r, i) => (
            <div key={r.rid} className={`${i > 0 ? "border-t border-nline" : ""}`}>
              <div
                className={`al-row ${lit > i ? "al-lit" : ""} grid md:grid-cols-[10.5rem_3.2rem_1fr_3.2rem_8.5rem_6.5rem] gap-x-4 gap-y-1 px-4 sm:px-5 py-2.5 font-mono text-[0.6875rem] leading-relaxed`}
              >
                <span className="text-cream-3 whitespace-nowrap">{r.dt}</span>
                <span className={r.method === "GET" ? "text-cream-2" : "text-cream"}>{r.method}</span>
                <span className="text-cream-2 break-all">{r.path}</span>
                <span className={r.ok ? "text-ok-n" : "text-err-n"}>{r.status}</span>
                <span className="text-cream-3 whitespace-nowrap">{EGRESS}</span>
                <span className={r.rid === "hr-041-a3f9" ? "text-acid-night" : "text-cream-3"}>{r.rid}</span>
              </div>
              {r.note && (
                <p
                  className={`al-note ${lit > i ? "al-lit" : ""} px-4 sm:px-5 pb-2.5 md:pl-[17.9rem] font-mono text-[0.5625rem] tracking-[0.08em] uppercase ${
                    r.rid === "hr-041-a3f9" ? "text-acid-night/90" : "text-cream-3/70"
                  }`}
                >
                  ↑ {r.note}
                </p>
              )}
            </div>
          ))}
        </div>

        {/* window footer — the grep hint */}
        <div className="border-t border-nline bg-night px-4 sm:px-5 py-3 flex flex-wrap items-center justify-between gap-x-4 gap-y-1">
          <p className="font-mono text-[0.5625rem] text-cream-3">
            $ grep <span className="text-acid-night">hr-041</span> access.log — every request of the run, one column over
          </p>
          <p className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3/70 shrink-0">
            user-agent: HarchAgent/0.1
          </p>
        </div>
      </div>

      <p className="mt-3 font-mono text-[0.625rem] tracking-[0.1em] uppercase text-ink-3">
        Example — the format pilot runs will emit · Meridian is a fictional target, the addresses are RFC 5737 documentation ranges
      </p>
    </div>
  );
}
