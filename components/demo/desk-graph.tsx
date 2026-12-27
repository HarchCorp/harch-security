"use client";

/* ============================================================================
   desk-graph.tsx (chantier 173) — station 02 · follow.

   The engagement as one connected object: runs, findings, components,
   origin lines, PRs and the dropped candidates — every node and every edge
   derived from the corpus's own fields (RUN_INDEX.filed, FINDINGS.component /
   code / history, DROPPED), nothing invented. The instrument: hover, click,
   or tab through nodes; the readout tells the object's own story and offers
   its neighbors as the next step. The traces walk the two open findings'
   whole lives, edge by edge. A finding node carries the desk's thread:
   double-purpose click — select here, and the argue station takes it.

   SVG-first by the chantier 150 discipline: hand-drawn, deterministic
   coordinates, real hit targets, keyboard paths, draw-in once on mount —
   no ambient loop, nothing rendered per frame at rest.
   ========================================================================== */

import { useMemo, useState } from "react";
import { FINDINGS, DROPPED } from "@/components/canon";
import { RUN_INDEX } from "@/lib/corpus";

/* ------------------------------------------------------------- the corpus -- */

type Kind = "run" | "finding" | "component" | "origin" | "pr" | "candidate";

type GNode = {
  id: string;
  kind: Kind;
  label: string;
  sub: string;
  desc: string;
  x: number; y: number; w: number;
};

type GEdge = { id: string; from: string; to: string; label: string; via: string };

const H = 54;

/* the components, counted from the findings that live in them */
const COMPONENTS = Array.from(new Set(FINDINGS.map((f) => f.component))).map((name) => {
  const here = FINDINGS.filter((f) => f.component === name);
  return {
    id: `c:${name}`,
    name,
    desc: `${here.map((f) => f.id).join(" · ")} live here — ${here.length} of the five findings, by the corpus's own component field.`,
    count: here.length,
  };
});

/* the change nodes (PRs) the corpus's code/history fields name — the column
   sits past a widened last gap (960→1066) so the "introduced by" label fits
   in open space, never on a box */
const PRS = [
  { id: "pr:482", label: "PR #482", act: "introduced F-001", desc: "relaxed the order lookup 71 days ago — the change that opened the door. Cited by F-001's origin line." },
  { id: "pr:512", label: "PR #512", act: "closed F-001", desc: "scoped the query by orgId — the retest passed and F-001 closed, day 21. Until the refactor." },
  { id: "pr:refactor", label: "the refactor", act: "reopened F-001", desc: "reverted the orgId check — the nightly's replay caught it at day 47 and reopened the finding, cited to the commit. The regression the retest exists to catch." },
  { id: "pr:491", label: "PR #491", act: "closed F-003", desc: "scoped invoice render to the session tenant — the replay fails, the finding closed. The class fixed once, per the remediation's own line." },
  { id: "pr:495", label: "PR #495", act: "closed F-004", desc: "the sliding-window limiter on the auth routes — the 21st attempt in the window now meets a 429." },
  { id: "pr:496", label: "PR #496", act: "closed F-005", desc: "the error envelope — a code and a trace id on the wire, the stack to the log." },
];

const NODES: GNode[] = [
  /* the runs — the ledger, one node each */
  ...RUN_INDEX.map((r, i) => ({
    id: `r:${r.id.replace(" ", "")}`,
    kind: "run" as const,
    label: r.id,
    sub: r.role,
    desc: `${r.role} — ${r.event}. State: ${r.state}. The ledger's own row.`,
    x: 8,
    y: 34 + i * 92,
    w: 120,
  })),
  /* the dropped candidates — the honesty layer, on the graph too */
  ...DROPPED.map((c, i) => ({
    id: `cd:${c.id}`,
    kind: "candidate" as const,
    label: c.id,
    sub: "dropped, never reported",
    desc: `${c.title} — ${c.why} (the corpus's own words, ${c.when}).`,
    x: 8,
    y: 34 + RUN_INDEX.length * 92 + 24 + i * 70,
    w: 120,
  })),
  /* the findings */
  ...FINDINGS.map((f, i) => ({
    id: `f:${f.id}`,
    kind: "finding" as const,
    label: f.id,
    sub: `${f.severity} ${f.cvss} · ${f.status}`,
    desc: `${f.title} — ${f.summary} First seen ${f.firstSeen}; ${f.evidence.length} evidence pairs on file.`,
    x: 258,
    y: 34 + i * 92,
    w: 138,
  })),
  /* the components */
  ...COMPONENTS.map((c, i) => ({
    id: c.id,
    kind: "component" as const,
    label: c.name,
    sub: `${c.count} finding${c.count > 1 ? "s" : ""} live here`,
    desc: c.desc,
    x: 552,
    y: 34 + i * 112 + 18,
    w: 152,
  })),
  /* the origin lines */
  ...FINDINGS.map((f, i) => ({
    id: `o:${f.id}`,
    kind: "origin" as const,
    label: f.code.file.split("/").pop() ?? f.code.file,
    sub: `line ${f.code.line} · ${f.id}'s origin`,
    desc: `${f.code.file}:${f.code.line} — the exact line that opened ${f.id}. Introduced ${f.code.introducedIn}; ${f.code.fixedIn}.`,
    x: 812,
    y: 34 + i * 92,
    w: 148,
  })),
  /* the changes */
  ...PRS.map((p, i) => ({
    id: p.id,
    kind: "pr" as const,
    label: p.label,
    sub: p.act,
    desc: p.desc,
    x: 1066,
    y: 26 + i * 74,
    w: 128,
  })),
];

const NODE: Record<string, GNode> = Object.fromEntries(NODES.map((n) => [n.id, n]));

const EDGES: GEdge[] = [
  /* run —filed→ finding, from RUN_INDEX.filed */
  ...RUN_INDEX.flatMap((r) =>
    r.filed.map((fid) => ({
      id: `e:${r.id}-${fid}`,
      from: `r:${r.id.replace(" ", "")}`,
      to: `f:${fid}`,
      label: "filed",
      via: "run 041 filed F-001/3/4/5 · run 052 filed F-002 — the firstSeen stamps",
    }))
  ),
  /* run —dropped→ candidate */
  { id: "e:044-c017", from: "r:run044", to: "cd:C-017", label: "dropped", via: "C-017 tested on run 044 — clean replay failed" },
  { id: "e:047-c021", from: "r:run047", to: "cd:C-021", label: "stopped", via: "the scope check stopped C-021 — the boundary's own event" },
  /* finding —lives in→ component */
  ...FINDINGS.map((f) => ({
    id: `e:${f.id}-comp`,
    from: `f:${f.id}`,
    to: `c:${f.component}`,
    label: "lives in",
    via: "the corpus's component field",
  })),
  /* finding —origin→ the line */
  ...FINDINGS.map((f) => ({
    id: `e:${f.id}-origin`,
    from: `f:${f.id}`,
    to: `o:${f.id}`,
    label: "the line",
    via: "the code correlation — file and line",
  })),
  /* origin —introduced by→ PR (F-001's PR #482) */
  { id: "e:o482", from: "o:F-001", to: "pr:482", label: "introduced by", via: "introducedIn: PR #482 — relax order lookup" },
  /* finding —closed by→ PR */
  { id: "e:f001-512", from: "f:F-001", to: "pr:512", label: "closed by", via: "fixedIn: PR #512 — the retest passed, day 21" },
  { id: "e:f001-refactor", from: "f:F-001", to: "pr:refactor", label: "reopened by", via: "the refactor reverted the orgId check — reopened, cited to the commit" },
  { id: "e:f003-491", from: "f:F-003", to: "pr:491", label: "closed by", via: "fixedIn: PR #491 — invoice render scoped to tenant" },
  { id: "e:f004-495", from: "f:F-004", to: "pr:495", label: "closed by", via: "fixedIn: PR #495 — the sliding-window limiter" },
  { id: "e:f005-496", from: "f:F-005", to: "pr:496", label: "closed by", via: "fixedIn: PR #496 — the error envelope" },
];

/* the traces — the two open findings' whole lives */
const TRACE_F001 = ["r:run041", "f:F-001", "c:checkout-web", "o:F-001", "pr:482", "pr:512", "pr:refactor"];
const TRACE_F002 = ["r:run052", "f:F-002", "c:cloud · data platform", "o:F-002"];

const KIND_STROKE: Record<Kind, string> = {
  run: "var(--color-nline-2)",
  finding: "var(--color-cream-3)",
  component: "var(--color-nline-2)",
  origin: "var(--color-nline-2)",
  pr: "var(--color-nline-2)",
  candidate: "var(--color-nline-2)",
};
const WIDTH = 1200;
const DEPTH = Math.max(...NODES.map((n) => n.y)) + H + 12;

const KIND_DISPLAY: Record<Kind, string> = {
  run: "the run",
  finding: "the finding",
  component: "the component",
  origin: "the origin line",
  pr: "the change",
  candidate: "the dropped candidate",
};

/* where each verb's label rides its edge — a column gap, always: 128..258
   (runs→findings), 396..552 (findings→components), 704..812 (the long
   finding→origin / finding→change crossings), 960..1066 (origin→change) */
const LABEL_GAP_X: Record<string, number> = {
  filed: 193,
  dropped: 0, /* handled by the loop's apex */
  stopped: 0,
  "lives in": 474,
  "the line": 758,
  "closed by": 758,
  "reopened by": 758,
  "introduced by": 1013,
};

export function DeskGraph({ onFindingPick }: { onFindingPick?: (id: string) => void }) {
  const [sel, setSel] = useState<string>("f:F-001");
  const [hover, setHover] = useState<string | null>(null);
  const [trace, setTrace] = useState<string[] | null>(null);

  const active = hover ?? sel;
  const activeSet = useMemo(() => {
    if (trace) return new Set(trace);
    return new Set([active]);
  }, [active, trace]);

  const activeEdges = useMemo(() => {
    if (trace) return new Set(EDGES.filter((e) => trace.includes(e.from) && trace.includes(e.to)).map((e) => e.id));
    return new Set(EDGES.filter((e) => e.from === active || e.to === active).map((e) => e.id));
  }, [active, trace]);

  const node = NODE[sel];

  /* the readout's neighbor chips — the graph's own edges out and in */
  const neighbors = useMemo(() => {
    const out = EDGES.filter((e) => e.from === sel);
    const inn = EDGES.filter((e) => e.to === sel);
    return [
      ...out.map((e) => ({ id: e.to, label: `${NODE[e.to].label}`, rel: `${e.label} →` })),
      ...inn.map((e) => ({ id: e.from, label: `${NODE[e.from].label}`, rel: `← ${e.label}` })),
    ];
  }, [sel]);

  const pickNode = (id: string) => {
    setSel(id);
    setTrace(null);
  };

  /* the desk's thread: the readout's argue button hands the finding to
     station 04 — a node click explores here, the button argues there */
  const argueFromReadout = () => {
    if (onFindingPick) onFindingPick(node.label);
  };

  const edgePath = (e: GEdge) => {
    const a = NODE[e.from];
    const b = NODE[e.to];
    /* same-column edges (a run dropping a candidate) loop out to the right,
       through the open gap — never through the column's own boxes */
    if (a.x === b.x) {
      const y1 = a.y + H / 2, y2 = b.y + H / 2;
      const bx = a.x + a.w + 40;
      return `M${a.x + a.w} ${y1} C ${bx} ${y1}, ${bx} ${y2}, ${b.x + b.w} ${y2}`;
    }
    const x1 = a.x + a.w, y1 = a.y + H / 2;
    const x2 = b.x, y2 = b.y + H / 2;
    const mx = (x1 + x2) / 2;
    return `M${x1} ${y1} C ${mx} ${y1}, ${mx} ${y2}, ${x2} ${y2}`;
  };

  /* the label sits ON its edge — the bezier's own point at a chosen x, and
     the x is always a column gap, so a label can never land on a node box
     (the chantier-173 probe caught two that did, at the naive midpoints) */
  const edgeLabelPos = (e: GEdge): { x: number; y: number } => {
    const gapX = LABEL_GAP_X[e.label] ?? 0;
    const a = NODE[e.from], b = NODE[e.to];
    if (a.x === b.x) {
      /* the loop's apex is the natural label seat */
      return { x: a.x + a.w + 40, y: (a.y + b.y) / 2 + H / 2 - 6 };
    }
    const x1 = a.x + a.w, y1 = a.y + H / 2;
    const x2 = b.x, y2 = b.y + H / 2;
    const mx = (x1 + x2) / 2;
    const bez = (t: number) => {
      const mt = 1 - t;
      return {
        x: x1 * mt ** 3 + 3 * mx * t * mt ** 2 + 3 * mx * t * t * mt + x2 * t ** 3,
        y: y1 * mt ** 3 + 3 * y1 * t * mt ** 2 + 3 * y2 * t * t * mt + y2 * t ** 3,
      };
    };
    /* x(t) is monotone on forward edges — bisect for the gap crossing */
    let lo = 0, hi = 1;
    for (let i = 0; i < 24; i++) {
      const t = (lo + hi) / 2;
      if (bez(t).x < gapX) lo = t; else hi = t;
    }
    const p = bez((lo + hi) / 2);
    return { x: p.x, y: p.y - 6 };
  };

  return (
    <div className="border border-nline rounded-[3px] bg-night-2 p-4 sm:p-5">
      {/* the trace presets */}
      <div className="flex flex-wrap items-center gap-1.5 mb-3">
        <p className="cs-tick w-[5.5rem]">the trace</p>
        <button type="button" aria-pressed={trace === TRACE_F001} onClick={() => { setTrace(trace === TRACE_F001 ? null : TRACE_F001); setSel("f:F-001"); }} className="cs-filter">
          trace F-001 — the whole life
        </button>
        <button type="button" aria-pressed={trace === TRACE_F002} onClick={() => { setTrace(trace === TRACE_F002 ? null : TRACE_F002); setSel("f:F-002"); }} className="cs-filter">
          trace F-002 — open, critical
        </button>
        {trace ? (
          <button type="button" onClick={() => setTrace(null)} className="cs-filter">
            clear the trace
          </button>
        ) : null}
        <p className="ml-auto font-mono text-[0.5625rem] tracking-[0.08em] uppercase text-cream-3 hidden sm:block">
          {NODES.length} objects · {EDGES.length} edges · every one the corpus&apos;s own
        </p>
      </div>

      {/* the graph */}
      <div className="overflow-x-auto">
        <p className="font-mono text-[0.5625rem] leading-[1.5] text-cream-3 mb-2 lg:hidden">
          the graph is wide on purpose — the pane scrolls sideways; on a phone, walk it node by node from the readout below.
        </p>
        <svg
          viewBox={`0 0 ${WIDTH} ${DEPTH}`}
          width="100%"
          height={DEPTH}
          style={{ minWidth: "980px" }}
          role="img"
          aria-label={`The engagement's relationship graph — ${NODES.length} objects, ${EDGES.length} edges, from the corpus's own fields`}
        >
          {/* the edges */}
          {EDGES.map((e, i) => {
            const on = activeEdges.has(e.id);
            const a = NODE[e.from], b = NODE[e.to];
            return (
              <g key={e.id} className="cs-path-link" style={{ ["--si" as string]: String(Math.min(i, 28)) }}>
                <path
                  d={edgePath(e)}
                  fill="none"
                  stroke={on ? "var(--color-cream)" : "var(--color-nline-2)"}
                  strokeWidth={on ? 1.3 : 1}
                  opacity={on ? 0.95 : 0.75}
                />
                {/* the edge's own label — shown for the active edges only,
                    haloed so it never collides with the strokes it names,
                    seated on the curve at a column gap (never on a box) */}
                {on ? (() => {
                  const lp = edgeLabelPos(e);
                  return (
                    <text
                      x={lp.x}
                      y={lp.y}
                      textAnchor="middle"
                      fontSize="7"
                      letterSpacing="0.1em"
                      fill="var(--color-cream-2)"
                      stroke="var(--color-night-2)"
                      strokeWidth="3"
                      paintOrder="stroke"
                      fontFamily="IBM Plex Mono, monospace"
                    >
                      {e.label}
                    </text>
                  );
                })() : null}
              </g>
            );
          })}

          {/* the nodes — NB: children carry absolute coordinates and the group
              carries NO transform attribute: the cs-path-node animation
              animates CSS transform, which would override it (the chantier
              150 trap — every node would stack at the origin) */}
          {NODES.map((n, i) => {
            const on = activeSet.has(n.id);
            const isActive = n.id === active;
            const tone = n.kind === "finding" && FINDINGS.find((f) => `f:${f.id}` === n.id)?.status !== "fixed" ? "err" : null;
            const sev = FINDINGS.find((f) => `f:${f.id}` === n.id)?.severity;
            return (
              <g
                key={n.id}
                className="cs-path-node"
                style={{ ["--si" as string]: String(Math.min(i, 28)) }}
                opacity={on ? 1 : trace ? 0.5 : 0.85}
                /* the events live on the GROUP — every child (the card, the
                   texts, the hit rect) bubbles here; on the hit rect alone the
                   painted card swallowed every click (the 173 probe caught it) */
                onMouseEnter={() => setHover(n.id)}
                onMouseLeave={() => setHover(null)}
                onClick={() => pickNode(n.id)}
                onKeyDown={(e) => {
                  if (e.key === "Enter" || e.key === " ") {
                    e.preventDefault();
                    pickNode(n.id);
                  }
                }}
                tabIndex={0}
                role="button"
                aria-label={`${n.label} — ${n.sub}`}
              >
                {/* the hit target — guarantees the full box is clickable */}
                <rect x={n.x} y={n.y} width={n.w} height={H} fill="transparent" />
                {/* the card — SOLID: the long finding→origin and finding→change
                    edges pass under it, read as wires under cards, never
                    through them */}
                <rect
                  x={n.x} y={n.y} width={n.w} height={H} rx="2"
                  style={{ fill: isActive ? "var(--color-night-3)" : "var(--color-night-2)" }}
                  stroke={isActive ? "var(--color-cream)" : KIND_STROKE[n.kind]}
                  strokeWidth={isActive ? 1.2 : n.kind === "finding" ? 1.1 : 1}
                  strokeDasharray={n.kind === "candidate" ? "3 2" : undefined}
                />
                {/* the finding's severity dot — err for the open two, ok-dot for closed */}
                {sev ? (
                  <circle
                    cx={n.x + 10} cy={n.y + 12} r="2.5"
                    fill={tone ? (sev === "critical" ? "var(--color-err-n)" : "var(--color-warn-n)") : "var(--color-cream-3)"}
                  />
                ) : null}
                <text x={n.x + (sev ? 18 : 9)} y={n.y + 15} fontSize="9" letterSpacing="0.06em" fill={isActive ? "var(--color-cream)" : "var(--color-cream-2)"} fontFamily="IBM Plex Mono, monospace">
                  {n.label}
                </text>
                <text x={n.x + 9} y={n.y + 30} fontSize="7" letterSpacing="0.04em" fill="var(--color-cream-3)" fontFamily="IBM Plex Mono, monospace">
                  {n.sub.slice(0, Math.floor(n.w / 4.6))}
                </text>
                <rect x={n.x + 6} y={n.y + H - 8} width={n.w - 12} height="1.5" fill={KIND_STROKE[n.kind]} opacity={on ? 0.9 : 0.5} />
              </g>
            );
          })}
        </svg>
      </div>

      {/* the readout — the selected object's own story, and its neighbors */}
      <div className="mt-4 border-t border-nline pt-4" aria-live="polite">
        <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1 mb-1.5">
          <p className={`font-mono text-[0.75rem] ${node.kind === "finding" ? "text-warn-n" : "text-cream"}`}>{node.label}</p>
          <p className="font-mono text-[0.5625rem] tracking-[0.12em] uppercase text-cream-3">{KIND_DISPLAY[node.kind]}</p>
          {node.kind === "finding" && onFindingPick ? (
            <button
              type="button"
              onClick={argueFromReadout}
              className="font-mono text-[0.5625rem] tracking-[0.1em] uppercase text-cream-2 hover:text-cream transition-colors"
            >
              argue its severity ↗
            </button>
          ) : null}
        </div>
        <p className="font-mono text-[0.6875rem] leading-[1.6] text-cream-2 max-w-3xl">{node.desc}</p>
        <div className="flex flex-wrap items-center gap-1.5 mt-3">
          <p className="cs-tick w-[7.5rem]">walk from here</p>
          {neighbors.map((nb) => (
            <button
              key={`${nb.id}-${nb.rel}`}
              type="button"
              onClick={() => { setSel(nb.id); setTrace(null); }}
              className="cs-filter"
              title={`${nb.rel} — ${NODE[nb.id].label}`}
            >
              {nb.rel} {nb.label}
            </button>
          ))}
        </div>
        {trace ? (
          <p className="mt-3 font-mono text-[0.625rem] leading-[1.6] text-cream-3">
            the trace follows {NODE[trace[1]].label}&apos;s whole life: found by {NODE[trace[0]].label}, lived in {NODE[trace[2]].label}, opened at its origin line, closed and — where the story says so — reopened. The edges&apos; labels are the verbs; the readout above is each object&apos;s own words.
          </p>
        ) : null}
      </div>
    </div>
  );
}
