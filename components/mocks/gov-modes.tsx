"use client";

import { useState } from "react";

/* ============================================================================
   GovModes (chantier 189) — the /defend preview on /government, made
   operable. One shared address on a base: two households and one attacker
   session. Four modes, four outcomes — and the page's argument ("stop one
   session, not the whole base") is the last button's fault.

   The math: paths redraw their state in 0.24s (--ease-harch, DUR.panel);
   the live session flows as a 4px dash running the path at constant speed
   (1.6s linear, three passes, then rests) — data moves at data speed, not
   emotion speed. Reduced motion: states swap instantly, no flow.
   Illustrative — Defend is in design (preview); Meridian is fictional.
   ========================================================================== */

type Mode = "monitor" | "maze" | "session" | "address";

const MODES: { key: Mode; label: string }[] = [
  { key: "monitor", label: "Monitor" },
  { key: "maze", label: "Maze" },
  { key: "session", label: "Block session" },
  { key: "address", label: "Block address" },
];

/* per mode: what each of the three sessions does, and the count that
   reaches the portal — arithmetic you can check against the diagram */
const OUTCOMES: Record<Mode, { agent: string; a: string; b: string; reached: string; note: string }> = {
  monitor: {
    agent: "passes · verdict recorded",
    a: "reaches the portal",
    b: "reaches the portal",
    reached: "3 / 3 sessions reach the portal",
    note: "Everything passes. The gateway classifies and keeps the transcript — you watch, the portal works, nothing changes.",
  },
  maze: {
    agent: "diverted · in the decoy",
    a: "reaches the portal",
    b: "reaches the portal",
    reached: "2 / 3 reach the portal · 1 in the maze",
    note: "The agent's session is answered by the decoy company. Both households keep filing — the attacker maps a place that does not exist.",
  },
  session: {
    agent: "refused · session closed",
    a: "reaches the portal",
    b: "reaches the portal",
    reached: "2 / 3 reach the portal · 1 refused",
    note: "The one hostile session is refused at the gateway. No one else shares its fate — the household next door never hears about it.",
  },
  address: {
    agent: "refused · address blocked",
    a: "blocked with it",
    b: "blocked with it",
    reached: "0 / 3 reach the portal",
    note: "The blunt instrument: block the shared address, and the two families go down with the attacker. This is the outcome the other modes exist to avoid.",
  },
};

export function GovModes() {
  const [mode, setMode] = useState<Mode>("maze");
  const o = OUTCOMES[mode];

  /* path states by mode — people A/B stay alive unless the address dies */
  const personAlive = mode !== "address";
  const agentAlive = mode === "monitor";
  const agentDiverted = mode === "maze";

  const strokeFor = (alive: boolean, diverted = false) =>
    diverted ? "var(--color-warn)" : alive ? "var(--color-ok)" : "var(--color-err)";

  return (
    <div className="panel bg-paper p-5 sm:p-6">
      <style>{`
        .gm-path { fill: none; stroke-width: 1.5; transition: stroke .24s var(--ease-harch), opacity .24s var(--ease-harch); }
        .gm-flow { stroke-dasharray: 4 14; animation: gm-run 1.6s linear 3; }
        @keyframes gm-run { from { stroke-dashoffset: 72; } to { stroke-dashoffset: 0; } }
        @media (prefers-reduced-motion: reduce) { .gm-flow { animation: none; stroke-dasharray: none; } }
      `}</style>

      {/* the mode bar — one choice at a time, the active state inks */}
      <div className="flex flex-wrap gap-1.5" role="group" aria-label="Gateway mode">
        {MODES.map((m) => {
          const on = mode === m.key;
          return (
            <button
              key={m.key}
              type="button"
              aria-pressed={on}
              onClick={() => setMode(m.key)}
              className={`rounded-full border px-3 py-1.5 font-mono text-[0.625rem] tracking-[0.08em] uppercase transition-colors duration-150 ${
                on ? "border-ink bg-ink text-paper" : "border-hairline-2 text-ink-2 hover:border-ink/40 hover:text-ink"
              }`}
            >
              {m.label}
            </button>
          );
        })}
        <span className="ml-auto hidden sm:flex items-center gap-2 font-mono text-[0.5625rem] tracking-[0.14em] uppercase text-ink-3">
          <span className="rounded-[2px] border border-hairline-2 px-1.5 py-0.5">Defend · preview</span>
        </span>
      </div>

      {/* the diagram — two households, one agent, the gate, the portal */}
      <svg viewBox="0 0 640 300" className="mt-5 w-full" role="img" aria-label={`Diagram, ${mode} mode: ${o.reached}`}>
        {/* nodes */}
        {[
          { x: 12, y: 60, label: "HOUSEHOLD A", sub: "view a claim" },
          { x: 12, y: 150, label: "HOUSEHOLD B", sub: "file a form" },
          { x: 12, y: 240, label: "AGENT SESSION", sub: "replaying a canary" },
        ].map((n) => (
          <g key={n.label}>
            <rect x={n.x} y={n.y - 22} width="132" height="44" fill="var(--color-paper-2)" stroke="var(--color-hairline-2)" />
            <text x={n.x + 10} y={n.y - 5} fontSize="10" fontFamily="ui-monospace, monospace" fill="var(--color-ink)" letterSpacing="1">
              {n.label}
            </text>
            <text x={n.x + 10} y={n.y + 10} fontSize="9" fontFamily="ui-monospace, monospace" fill="var(--color-ink-3)">
              {n.sub}
            </text>
          </g>
        ))}

        {/* the gateway */}
        <rect x="290" y="130" width="96" height="40" fill="var(--color-paper-2)" stroke="var(--color-ink-2)" />
        <text x="302" y="146" fontSize="10" fontFamily="ui-monospace, monospace" fill="var(--color-ink)" letterSpacing="1">
          THE GATEWAY
        </text>
        <text x="302" y="160" fontSize="8" fontFamily="ui-monospace, monospace" fill="var(--color-ink-3)">
          one seam, in front
        </text>

        {/* the portal */}
        <rect x="520" y="118" width="108" height="64" fill="var(--color-paper-2)" stroke="var(--color-hairline-2)" />
        <text x="534" y="144" fontSize="10" fontFamily="ui-monospace, monospace" fill="var(--color-ink)" letterSpacing="1">
          THE PORTAL
        </text>
        <text x="534" y="159" fontSize="8" fontFamily="ui-monospace, monospace" fill="var(--color-ink-3)">
          {mode === "address" ? "dark for everyone" : "serving the public"}
        </text>

        {/* the maze node — only speaks in maze mode */}
        <g style={{ opacity: agentDiverted ? 1 : 0.25, transition: "opacity .24s var(--ease-harch)" }}>
          <rect x="290" y="226" width="96" height="40" fill="var(--color-paper-2)" stroke="var(--color-warn)" />
          <text x="306" y="243" fontSize="10" fontFamily="ui-monospace, monospace" fill="var(--color-warn)" letterSpacing="1">
            THE MAZE
          </text>
          <text x="306" y="257" fontSize="8" fontFamily="ui-monospace, monospace" fill="var(--color-ink-3)">
            decoy company
          </text>
        </g>

        {/* household A → portal */}
        <path d="M144 60 C 320 60, 460 118, 520 134" className="gm-path" style={{ stroke: strokeFor(personAlive), opacity: personAlive ? 1 : 0.35 }} />
        {/* household B → portal */}
        <path d="M144 150 C 240 150, 460 142, 520 146" className="gm-path" style={{ stroke: strokeFor(personAlive), opacity: personAlive ? 1 : 0.35 }} />
        {/* agent → gateway */}
        <path d="M144 240 C 200 240, 240 168, 290 158" className="gm-path" style={{ stroke: strokeFor(agentAlive), opacity: mode === "address" ? 0.35 : 1 }} />
        {/* gateway → portal (the pass-through, alive in monitor) */}
        <path
          d="M386 150 C 440 150, 480 148, 520 148"
          className={`gm-path ${mode === "monitor" ? "gm-flow" : ""}`}
          style={{ stroke: strokeFor(agentAlive && mode === "monitor"), opacity: mode === "monitor" ? 1 : 0.2 }}
        />
        {/* gateway → maze (the diversion) */}
        <path
          d="M338 170 C 338 196, 338 200, 338 226"
          className={`gm-path ${agentDiverted ? "gm-flow" : ""}`}
          style={{ stroke: "var(--color-warn)", opacity: agentDiverted ? 1 : 0.15 }}
        />
      </svg>

      {/* the outcome — copy and count swap with the mode, 0.24s */}
      <div key={mode} style={{ animation: "none" }}>
        <p className="mt-2 font-mono text-[0.6875rem] tracking-[0.06em] uppercase text-ink">
          {o.reached}
        </p>
        <p className="mt-2 max-w-2xl text-small leading-relaxed text-ink-2">{o.note}</p>
        <dl className="mt-4 grid gap-1.5 sm:grid-cols-3">
          {[
            { k: "household a", v: o.a },
            { k: "household b", v: o.b },
            { k: "agent session", v: o.agent },
          ].map((r) => (
            <div key={r.k} className="border border-hairline bg-paper-2 px-3 py-2">
              <dt className="font-mono text-[0.5rem] tracking-[0.12em] uppercase text-ink-3">{r.k}</dt>
              <dd className="mt-1 font-mono text-[0.625rem] uppercase tracking-[0.06em] text-ink">{r.v}</dd>
            </div>
          ))}
        </dl>
      </div>

      <p className="mt-4 font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-ink-3">
        Illustrative — Defend is in design (preview) · the shared-address scenario is fictional
      </p>
    </div>
  );
}
