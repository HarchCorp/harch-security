"use client";

/* The hero's floating evidence cards — the reference grammar: two black cards
   floating beside the product window, each with a strong drop shadow, a
   slight tilt and a slow bob. One carries the finding with its CVSS donut,
   the other the open-findings count with the severity bar. */

import { useMotionOK } from "@/components/fx/typewriter";

function CvssDonut() {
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
        strokeDasharray="116 58"
        transform="rotate(-90 22 22)"
      />
      <text x="22" y="21" textAnchor="middle" fontSize="12.5" fontWeight="600" fill="#f1f1f3" fontFamily="var(--font-mono)">
        8.2
      </text>
      <text x="22" y="32" textAnchor="middle" fontSize="6.5" fill="#a1a1aa" fontFamily="var(--font-mono)" letterSpacing="1">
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

export function HeroCards() {
  const motionOK = useMotionOK();
  const bob = (phase: number) =>
    motionOK
      ? ({
          animation: `h-bob-a 7s ease-in-out infinite`,
          animationDelay: `${phase}s`,
        } as React.CSSProperties)
      : undefined;
  return (
    <>
      {/* the finding card — rides the window's top-right, rising above it */}
      <div
        aria-hidden="true"
        className="absolute right-[30px] top-[-44px] z-20 hidden xl:block w-[270px] rounded-[4px] border border-[#26262b] bg-[#0a0a0c]/95 backdrop-blur-sm p-4 shadow-[0_38px_80px_-16px_rgba(0,0,0,0.8)]"
        style={bob(0)}
      >
        <div className="flex items-start gap-3.5">
          <CvssDonut />
          <div className="min-w-0">
            <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-[#e08585]">
              Finding — reproduced
            </p>
            <p className="mt-1.5 text-[0.8125rem] leading-snug font-medium text-[#f1f1f3]">
              IDOR on /api/orgs/:id/members
            </p>
            <p className="mt-1.5 font-mono text-[0.5625rem] text-[#a1a1aa] leading-relaxed">
              Any session reads any tenant — replayed with two accounts
            </p>
          </div>
        </div>
      </div>

      {/* the open-findings card — hangs off the window's left edge */}
      <div
        aria-hidden="true"
        className="absolute left-[-46px] top-[70px] z-20 hidden xl:block w-[218px] rounded-[4px] border border-[#26262b] bg-[#0a0a0c]/95 backdrop-blur-sm p-4 shadow-[0_32px_70px_-18px_rgba(0,0,0,0.7)]"
        style={bob(2.6)}
      >
        <p className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-[#a1a1aa]">
          Open findings
        </p>
        <p className="mt-1.5 flex items-baseline gap-2">
          <span className="text-[1.75rem] leading-none font-medium text-[#f1f1f3] font-[var(--font-display)]">14</span>
          <span className="font-mono text-[0.625rem] text-[#7dcaa1]">↓ 37 · 30 days</span>
        </p>
        <div className="mt-3">
          <SeverityBar />
        </div>
        <p className="mt-2.5 font-mono text-[0.5625rem] text-[#71717a] leading-relaxed">
          Ranked by reach, not by count
        </p>
      </div>
    </>
  );
}
