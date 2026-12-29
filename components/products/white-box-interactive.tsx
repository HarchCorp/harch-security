"use client";

/* Chantier 186 — the white-box page's living comparison. The section's own
   words promise the seam: "Real paths, not a wall of SAST warnings." The
   plates are typographic skeletons built only from the page's copy — the
   guesswork wall on one side, the trace through the source on the other
   (the report-compare grammar). No invented data, no fake tool output. */

import { BeforeAfter } from "@/components/fx/before-after";

function WarningsPlate() {
  const widths = [88, 72, 94, 66, 82, 58, 90, 76];
  return (
    <div className="absolute inset-0 bg-paper-3 p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">
          the SAST dump
        </span>
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-err-n/70">
          a wall of warnings
        </span>
      </div>
      <div className="mt-2 space-y-2.5">
        {widths.map((w, i) => (
          <div key={i} className="flex items-center gap-3">
            <span className="font-mono text-[0.5625rem] text-ink-3">{String(i + 1).padStart(2, "0")}</span>
            <div className="h-2.5 rounded-sm bg-ink/15" style={{ width: `${w}%` }} />
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        patterns flagged · ranked by guesswork
      </p>
    </div>
  );
}

function TracePlate() {
  const TRACE = [
    "who can reach this code",
    "what it controls",
    "whether the live app actually behaves that way",
  ];
  return (
    <div className="absolute inset-0 bg-paper p-6 md:p-10 flex flex-col gap-3" aria-hidden="true">
      <div className="flex items-center justify-between gap-4">
        <span className="font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-2">
          the trace through the source
        </span>
        <span className="inline-flex items-center gap-1.5 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ok">
          <span className="inline-block h-1.5 w-1.5 rounded-full bg-ok" /> reachable and real
        </span>
      </div>
      <div className="mt-2 space-y-2.5">
        {TRACE.map((t, i) => (
          <div key={t} className="flex items-center gap-3">
            <span className="font-mono text-[0.5625rem] text-ink-3">0{i + 1}</span>
            <div className="h-2.5 rounded-sm bg-ink" style={{ width: `${[58, 74, 66][i]}%` }} />
            <span className="font-mono text-[0.5625rem] tracking-[0.06em] text-ink-2">{t}</span>
          </div>
        ))}
      </div>
      <div className="mt-4 grid grid-cols-3 gap-2.5">
        {["file", "line", "the change that introduced it"].map((t) => (
          <div key={t} className="rounded-md border border-hairline bg-paper-2 px-3 py-2.5">
            <span className="font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-ink-2">{t}</span>
          </div>
        ))}
      </div>
      <p className="mt-auto font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        reachable and real, or dropped
      </p>
    </div>
  );
}

export function SastCompare() {
  return (
    <div className="relative max-w-4xl mx-auto min-w-0">
      <BeforeAfter
        before={<WarningsPlate />}
        after={<TracePlate />}
        labelBefore="the wall of warnings"
        labelAfter="real paths"
        initial={42}
        className="aspect-[16/10] md:aspect-[16/8]"
      />
      <p className="mt-3 text-center font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3/70">
        typographic plates — drag the seam between the guesswork and the trace
      </p>
    </div>
  );
}
