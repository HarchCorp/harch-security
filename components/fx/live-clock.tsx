"use client";

/* Chantier 186 — LiveClock: the UTC beat in the footer — a mono clock that
   ticks every second (H:MM:SS), the ops-room's quiet metronome. Hydration-
   safe: SSR renders a static 00:00:00 UTC label, the live value only
   appears after mount. */

import { useEffect, useState } from "react";

function fmt(d: Date) {
  const p = (n: number) => String(n).padStart(2, "0");
  return `${p(d.getUTCHours())}:${p(d.getUTCMinutes())}:${p(d.getUTCSeconds())}`;
}

export function LiveClock({ className = "" }: { className?: string }) {
  const [t, setT] = useState<string | null>(null);
  useEffect(() => {
    setT(fmt(new Date()));
    const id = setInterval(() => setT(fmt(new Date())), 1000);
    return () => clearInterval(id);
  }, []);
  return (
    <span className={`live-clock ${className}`} suppressHydrationWarning>
      {t ?? "00:00:00"} UTC
    </span>
  );
}
