"use client";

/* Dial — a CVSS score ring that draws itself once on view. Shared by the
   finding mocks and the report reader. `tone` picks the severity color. */

import { useEffect, useRef } from "react";

export function Dial({
  score,
  size = 64,
  tone = "var(--color-warn-n)",
  label,
}: {
  score: string;
  size?: number;
  tone?: string;
  label?: string;
}) {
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
  const r = size === 64 ? 26 : size * 0.4;
  const C = 2 * Math.PI * r;
  return (
    <div
      ref={ref}
      className={`relative shrink-0 grid place-items-center`}
      style={{ width: size, height: size }}
    >
      <svg
        viewBox={`0 0 ${size} ${size}`}
        className="w-full h-full"
        role="img"
        aria-label={label ?? `CVSS ${score} of 10`}
      >
        <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="var(--color-nline-2)" strokeWidth="4" />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={r}
          fill="none"
          stroke={tone}
          strokeWidth="4"
          strokeDasharray={C}
          strokeDashoffset={C}
          className="draw-line"
          style={{ "--len": C, transform: "rotate(-90deg)", transformOrigin: "center" } as React.CSSProperties}
        />
      </svg>
      <span
        className="absolute inset-0 grid place-items-center font-display font-medium text-cream"
        style={{ fontSize: size === 64 ? "0.9375rem" : "0.75rem" }}
      >
        {score}
      </span>
    </div>
  );
}
