"use client";

/* The hero's floating evidence cards — the reference grammar: floating
   objects on multiple depth planes around the product window, each with
   the reference's own shadow families (chantier 142, B1-02): a cut-line
   ring + a moderate 18px/40px drop on the cards (never the old 0.8-alpha
   slab), micro-elevation 1px shadows on the small chips, and a low
   polygon cluster drifting BELOW the window plane.
   Data canon (B3-05, directive §10): the engagement holds exactly 02 open
   findings — IDOR 8.2 (the finding card) and the exports bucket 9.1 (the
   score badge) — with 12 closed over the last 30 days. */

import { useMotionOK } from "@/components/fx/typewriter";

function CvssDonut() {
  /* chantier 157: the ring must tell the score — 8.2 of 10 is 82% of the
     circumference (2π×18.5 ≈ 116.2), never a full circle */
  const C = 2 * Math.PI * 18.5;
  const score = 8.2;
  const dash = (score / 10) * C;
  return (
    <svg viewBox="0 0 44 44" className="w-[44px] h-[44px] shrink-0" role="img" aria-label="CVSS 8.2 of 10">
      <circle cx="22" cy="22" r="18.5" fill="none" stroke="#2b2d33" strokeWidth="4" />
      <circle
        cx="22"
        cy="22"
        r="18.5"
        fill="none"
        stroke="#f1f1f3"
        strokeWidth="4"
        strokeLinecap="butt"
        strokeDasharray={`${dash.toFixed(1)} ${C.toFixed(1)}`}
        transform="rotate(-90 22 22)"
      />
      <text x="22" y="21" textAnchor="middle" fontSize="13" fontWeight="600" fill="#f1f1f3" fontFamily="var(--font-mono)">
        8.2
      </text>
      <text x="22" y="32" textAnchor="middle" fontSize="7.5" fill="#a1a1aa" fontFamily="var(--font-mono)" letterSpacing="1">
        CVSS
      </text>
    </svg>
  );
}

function SeverityBar() {
  return (
    <svg viewBox="0 0 120 6" className="w-[120px] h-1.5" aria-hidden="true">
      <rect width="120" height="6" fill="#2b2d33" />
      <rect x="0" width="9" height="6" fill="#e08585" />
      <rect x="10" width="14" height="6" fill="#e08585" opacity=".55" />
      <rect x="25" width="8" height="6" fill="#e0a35c" opacity=".85" />
      <rect x="34" width="12" height="6" fill="#e0a35c" opacity=".45" />
      <rect x="47" width="10" height="6" fill="#7dcaa1" opacity=".7" />
      <rect x="58" width="6" height="6" fill="#7dcaa1" opacity=".35" />
    </svg>
  );
}

/* the low plane's drifting polygons — decorative graphite shapes at the
   window's depth horizon (the reference's z-−10 cluster, in ink tones) */
function PolygonCluster() {
  return (
    <svg
      aria-hidden="true"
      className="w-[172px] h-[128px] opacity-50"
      viewBox="0 0 172 128"
      fill="none"
    >
      <polygon points="30,6 78,22 62,64 14,48" stroke="rgba(241,241,243,0.16)" strokeWidth="1" fill="rgba(241,241,243,0.05)" />
      <polygon points="96,54 152,40 168,88 112,104" stroke="rgba(241,241,243,0.12)" strokeWidth="1" fill="rgba(241,241,243,0.035)" />
      <circle cx="42" cy="96" r="10" stroke="rgba(241,241,243,0.1)" strokeWidth="1" />
      <path d="M84 74 L104 86 L96 108" stroke="rgba(241,241,243,0.12)" strokeWidth="1" fill="none" />
    </svg>
  );
}

export function HeroCards() {
  const motionOK = useMotionOK();
  const bob = (phase: number) =>
    motionOK
      ? ({
          animation: `h-bob-a 7s ease-in-out infinite`,
          animationDelay: `${phase}s`,
        } as React.CSSProperties)
      : undefined;
  const bobSlow = (phase: number) =>
    motionOK
      ? ({
          animation: `h-bob-a 11s ease-in-out infinite`,
          animationDelay: `${phase}s`,
        } as React.CSSProperties)
      : undefined;
  return (
    <>
      {/* plane 3 — the finding card rides the window's top-right, above it
          (desktop only; at mobile one card — plane 2 below — carries the
          fold). Reference shadow grammar: cut-line ring + 18/40 drop. */}
      <div
        aria-hidden="true"
        className="absolute right-[30px] top-[-44px] z-20 hidden xl:block w-[270px] rounded-[4px] border border-[#26262b] bg-[#0a0a0c] backdrop-blur-sm p-4 shadow-[0_0_0_2px_rgba(241,241,243,0.05),0_18px_40px_-8px_rgba(0,0,0,0.38)]"
        style={bob(0)}
      >
        <div className="flex items-start gap-3.5">
          <CvssDonut />
          <div className="min-w-0">
            <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-[#e08585]">
              Finding — reproduced
            </p>
            <p className="mt-1.5 text-[0.8125rem] leading-snug font-medium text-[#f1f1f3]">
              IDOR on /api/v1/orders/:id
            </p>
            <p className="mt-1.5 font-mono text-[0.5625rem] text-[#a1a1aa] leading-relaxed">
              Any session reads any tenant — replayed with two accounts
            </p>
          </div>
        </div>
      </div>

      {/* plane 2 — the open-findings card. Chantier 142 (B2-02): it stays
          on the fold at EVERY viewport — at mobile it rides the glimpse
          strip's right edge (the reference keeps floating planes at 390);
          at xl it hangs off the window's left edge. Canon data: 02 open,
          12 closed in 30 days. */}
      <div
        aria-hidden="true"
        className="absolute z-20 right-[10px] -top-[30px] w-[186px] xl:right-auto xl:left-[-46px] xl:top-[70px] xl:w-[218px] rounded-[4px] border border-[#26262b] bg-[#0a0a0c] backdrop-blur-sm p-4 shadow-[0_0_0_2px_rgba(241,241,243,0.05),0_18px_40px_-8px_rgba(0,0,0,0.38)]"
        style={bob(2.6)}
      >
        <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-[#a1a1aa]">
          Open findings
        </p>
        <p className="mt-1.5 flex items-baseline gap-2">
          <span className="text-[1.75rem] leading-none font-medium text-[#f1f1f3] font-[var(--font-display)]">02</span>
          <span className="font-mono text-[0.625rem] text-[#7dcaa1]">↓ 12 · 30 days</span>
        </p>
        <div className="mt-3">
          <SeverityBar />
        </div>
        <p className="mt-2.5 font-mono text-[0.5625rem] text-[#71717a] leading-relaxed">
          Ranked by reach, not by count
        </p>
      </div>

      {/* plane 1 — the score badge (the 9.1 critical — the engagement's
          other open finding, cohering with the console queue), riding the
          window's top-left corner */}
      <div
        aria-hidden="true"
        className="absolute left-[2%] -top-[38px] z-20 hidden lg:block rounded-[4px] border border-[#26262b] bg-[#0a0a0c] px-4 py-2.5 shadow-[0_0_0_2px_rgba(241,241,243,0.05),0_18px_40px_-8px_rgba(0,0,0,0.38)]"
        style={bobSlow(1.4)}
      >
        <div className="flex items-center gap-3">
          <span className="grid place-items-center w-[52px] h-[52px] rounded-[4px] border border-[#26262b] bg-night-3 shrink-0">
            <svg viewBox="0 0 24 24" className="w-7 h-7" fill="none" aria-hidden="true">
              <path d="M6.5 16.5h11l1.9-7.3-3.6 2.4-2.8-5.1-2.8 5.1-3.6-2.4 1.9 7.3Z" fill="#e08585" opacity="0.9" />
              <path d="M7 19h10" stroke="#a1a1aa" strokeWidth="1.4" />
            </svg>
          </span>
          <div>
            <p className="font-display font-medium text-[1.25rem] leading-none text-[#f1f1f3]">9.1</p>
            <p className="mt-1.5 font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-[#e08585]">
              critical · cloud
            </p>
          </div>
        </div>
      </div>

      {/* plane 0 — the low drifting polygons below the window's depth
          horizon (negative z — behind the window plane itself) */}
      <div
        aria-hidden="true"
        className="absolute left-[2%] bottom-[-62px] -z-10 hidden md:block"
        style={bobSlow(3.8)}
      >
        <PolygonCluster />
      </div>

      {/* the flanking micro-chips at the headline midline — the reference's
          two narrow mono chips riding the display's sides (micro-elevation
          shadows, desktop only) */}
      <div
        aria-hidden="true"
        className="absolute -top-[300px] left-[7%] z-20 hidden xl:block rounded-[3px] border border-[#26262b] bg-[#0a0a0c]/90 px-2.5 py-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-[#a1a1aa] shadow-[0_1px_2px_-1px_rgba(0,0,0,0.4),0_1px_1px_rgba(0,0,0,0.16)]"
        style={bobSlow(0.8)}
      >
        <span className="text-[#7dcaa1]">●</span> agent · live
      </div>
      <div
        aria-hidden="true"
        className="absolute -top-[260px] right-[7%] z-20 hidden xl:block rounded-[3px] border border-[#26262b] bg-[#0a0a0c]/90 px-2.5 py-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-[#a1a1aa] shadow-[0_1px_2px_-1px_rgba(0,0,0,0.4),0_1px_1px_rgba(0,0,0,0.16)]"
        style={bobSlow(5.2)}
      >
        authz · probing
      </div>
    </>
  );
}
