"use client";

/* FindingDetail — the black-box mock: one finding opened like a case file.
   CVSS dial, first-seen, a reproduction written as steps a human can follow,
   and the curl proof block. Illustrative; Meridian is a fictional target. */

import { useEffect, useRef } from "react";
import { Corners } from "@/components/fx/corners";

function Dial() {
  const ref = useRef<HTMLDivElement | null>(null);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const io = new IntersectionObserver(
      (es) => es.forEach((e) => e.isIntersecting && el.classList.add("is-in")),
      { threshold: 0.4 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);
  const C = 2 * Math.PI * 26;
  return (
    <div ref={ref} className="relative w-[64px] h-[64px] shrink-0">
      <svg viewBox="0 0 64 64" className="w-full h-full" role="img" aria-label="CVSS 8.2 of 10">
        <circle cx="32" cy="32" r="26" fill="none" stroke="var(--color-nline-2)" strokeWidth="4" />
        <circle
          cx="32" cy="32" r="26" fill="none" stroke="var(--color-warn-n)" strokeWidth="4"
          strokeDasharray={C} strokeDashoffset={C}
          className="draw-line"
          style={{ "--len": C, transform: "rotate(-90deg)", transformOrigin: "center" } as React.CSSProperties}
        />
      </svg>
      <span className="absolute inset-0 grid place-items-center font-display font-medium text-[0.9375rem] text-cream">8.2</span>
    </div>
  );
}

export function FindingDetail({ className = "" }: { className?: string }) {
  return (
    <div className={`night relative rounded-[4px] border border-nline bg-night-2 overflow-hidden shadow-[0_28px_60px_-30px_rgba(21,20,18,0.55)] ${className}`}>
      <Corners />
      {/* header */}
      <div className="px-4 sm:px-5 py-4 border-b border-nline bg-night flex items-start gap-4">
        <Dial />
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
          </div>
        </div>
      </div>

      {/* reproduction */}
      <div className="px-4 sm:px-5 py-4">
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
      </div>
    </div>
  );
}
