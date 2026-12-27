/* ============================================================================
   canon-console.ts — the console's data layer, derived from the canon.

   Chantier 149 — the workspace reads the same HR-041 every other surface
   tells. Nothing new is invented here: every object is either a re-shape of
   a canon export (rosters, indexes, chains) or a structural count, and the
   derivation ledger below names the source of each. The console is the
   operator-side reference implementation — illustrative, Meridian fictional.
   ========================================================================== */

import {
  ENGAGEMENT,
  FINDINGS,
  DROPPED,
  RUN_LEDGER,
  RUN_RECORD,
  RUN_LOG,
  SCOPE,
  SCOPE_ELEMENTS,
  ATTESTATION,
  FOLLOW,
  RETEST_COUNT,
  PACKAGE,
  type Finding,
  type Severity,
} from "@/components/canon";

/* ---------------------------------------------------------- derivation ledger
   · module counts — ENGAGEMENT + structural counts of FINDINGS/RUN_LEDGER
   · agent roster — RUN_RECORD.operators + RUN_RECORD.roles, verbatim
   · run index — RUN_LEDGER (5 rows) + each run's findings from FINDINGS
     firstSeen stamps + RUN_LOG stamps
   · evidence index — FINDINGS[].evidence flattened (12 pairs, structural)
   · activity strip — F-*.history + RUN_LOG day-stamps + F-002's "34 days ago"
   · tonight — FOLLOW (run 061's own lines) + RETEST_COUNT
   · boundary — SCOPE + ATTESTATION.boundaryEvents, verbatim
   ========================================================================== */

/* ------------------------------------------------------------- the chrome -- */

export const CONSOLE = {
  name: "the console",
  line: "the operator's side of the engagement",
  engagement: ENGAGEMENT.id,
  target: ENGAGEMENT.target,
  state: "watching — the nightly at 06:00",
  honesty:
    "the reference implementation of the product being built — the interfaces work, the generators work, and the workbench's instruments run for real in this browser: the query grammar parses and executes, the chain's digests are computed from the pairs' bytes, the severity arithmetic is the CVSS spec's own formula. The engine underneath (scope enforcement, run journals, the evidence chain) is real, tested in the open-source core — not yet wired to a customer's store. No customer has used this console.",
} as const;

/* ------------------------------------------------------------ the modules -- */

export const MODULES = [
  { id: "overview", label: "overview", href: "/console", glyph: "map", note: "the engagement, alive", count: null },
  { id: "runs", label: "runs", href: "/console/runs", glyph: "route", note: "the operations, night by night", count: "05" },
  { id: "findings", label: "findings", href: "/console/findings", glyph: "hex", note: "the queue, as the operator works it", count: "05" },
  { id: "workbench", label: "workbench", href: "/console/workbench", glyph: "terminal", note: "query the corpus · walk the graph · verify the chain · argue the severity", count: null },
  { id: "evidence", label: "evidence", href: "/console/evidence", glyph: "vault", note: "the store — one chain, twelve pairs", count: "12" },
  { id: "agents", label: "agents", href: "/console/agents", glyph: "users", note: "the roster — who does the work", count: "06" },
  { id: "scope", label: "scope", href: "/console/scope", glyph: "scope", note: "the boundary, written and enforced", count: null },
] as const;

/* --------------------------------------------------------- the workbench -- */
/* Chantier 151 — the four stations' copy, all of it traceable: the corpus
   is the canon's own objects, the arithmetic is the spec's own formula,
   the digests are computed in the browser from the pairs' own bytes. */

export const WORKBENCH = {
  kicker: "the console · 04",
  title: "The workbench — where the operator thinks",
  sub: "four instruments, real in this browser: a query language over the corpus, the relationship graph of the whole engagement, the evidence chain verified from the bytes, and the severity arithmetic argued leg by leg. Nothing on this page is a picture of a capability — each station computes what it shows.",
  honesty:
    "the grammar, the graph, the digests and the CVSS arithmetic all run in this browser over the public demonstration corpus — five findings, five runs, twelve pairs, six agents, two dropped candidates. On a real engagement the same instruments run over the customer's own store, in the core; the corpus is Meridian's, and no customer has used this workbench.",
  stations: [
    { id: "query", label: "the query line", note: "the corpus, on demand" },
    { id: "graph", label: "the relationship graph", note: "the engagement, one connected object" },
    { id: "chain", label: "the chain, verified", note: "sha256 from the bytes — and a forged pair caught" },
    { id: "severity", label: "the severity, argued", note: "CVSS 3.1 arithmetic, leg by leg" },
  ],
} as const;

/* --------------------------------------------------------------- the runs -- */
/* RUN_LEDGER enriched with each run's filed findings and phase shape, all
   traceable: 041 → F-001/3/4/5 (their firstSeen stamps) · 044 → C-017 ·
   047 → C-021 · 052 → F-002 (firstSeen "run 052 · 34 days ago") ·
   061 → the nightly, no new findings, F-001 replay still open. */

export type RunIndex = {
  id: string;
  role: string;
  when: string;
  whenDay: string; /* the day stamp — one unit for the console's roster */
  event: string;
  state: "complete" | "watching";
  filed: string[];
  dropped: string[];
  phases: string[];
  href: string;
};

export const RUN_INDEX: RunIndex[] = [
  {
    id: "run 041",
    role: RUN_LEDGER[0].role,
    when: RUN_LEDGER[0].when,
    whenDay: "day 01",
    event: RUN_LEDGER[0].event,
    state: "complete",
    filed: ["F-001", "F-003", "F-004", "F-005"],
    dropped: [],
    phases: ["MAP", "PROBE", "PROVE", "CHAIN", "FILE"],
    href: "/console/runs/run-041",
  },
  {
    id: "run 044",
    role: RUN_LEDGER[1].role,
    when: RUN_LEDGER[1].when,
    whenDay: "day 03",
    event: RUN_LEDGER[1].event,
    state: "complete",
    filed: [],
    dropped: ["C-017"],
    phases: ["PROBE", "PROVE"],
    href: "/console/runs/run-044",
  },
  {
    id: "run 047",
    role: RUN_LEDGER[2].role,
    when: RUN_LEDGER[2].when,
    whenDay: "—",
    event: RUN_LEDGER[2].event,
    state: "complete",
    filed: [],
    dropped: ["C-021"],
    phases: ["PROBE"],
    href: "/console/runs/run-047",
  },
  {
    id: "run 052",
    role: RUN_LEDGER[3].role,
    when: RUN_LEDGER[3].when,
    whenDay: "day 34",
    event: RUN_LEDGER[3].event,
    state: "watching",
    filed: ["F-002"],
    dropped: [],
    phases: ["MAP", "PROBE", "PROVE", "FILE"],
    href: "/console/runs/run-052",
  },
  {
    id: "run 061",
    role: RUN_LEDGER[4].role,
    when: RUN_LEDGER[4].when,
    whenDay: "day 68 · 06:00",
    event: RUN_LEDGER[4].event,
    state: "watching",
    filed: [],
    dropped: [],
    phases: ["MAP", "PROBE", "PROVE", "RETEST"],
    href: "/console/runs/run-061",
  },
];

/* The journal each run detail renders — run 041 has the canon's own 22-line
   RUN_LOG; the others carry their ledger row's facts as journal lines (the
   events the canon already states, stamped where it states them). */

export const RUN_DETAILS: Record<
  string,
  {
    headline: string;
    requests: string;
    duration: string;
    lines: { stamp: string; phase: string; text: string; tone?: "err" | "acid" | "dim" }[];
  }
> = {
  "run-041": {
    headline: RUN_RECORD.state,
    requests: RUN_RECORD.requests,
    duration: RUN_RECORD.duration,
    lines: RUN_LOG.map((l) => ({ stamp: l.stamp, phase: l.phase, text: l.text, tone: l.tone })),
  },
  "run-044": {
    headline: "candidate sweep — the egress filter held",
    requests: "—",
    duration: "day 03",
    lines: [
      { stamp: "d03 · 00:55", phase: "PROBE", text: "webhook egress probe → candidate C-017" },
      { stamp: "d03 · 01:12", phase: "PROVE", text: "C-017 clean replay ×2 → failed · dropped, never reported", tone: "dim" },
    ],
  },
  "run-047": {
    headline: "surface check — the scope check stopped it",
    requests: "—",
    duration: "—",
    lines: [
      { stamp: "surface", phase: "PROBE", text: "GraphQL introspection on api.meridian.shop — enabled on staging only", tone: "err" },
      { stamp: "surface", phase: "PROBE", text: "out of production scope by the engagement's own rules — dropped with the scope citation attached", tone: "dim" },
    ],
  },
  "run-052": {
    headline: "cloud path walk — critical, on a read-only role",
    requests: "—",
    duration: "34 days ago",
    lines: [
      { stamp: "d34 · 06:00", phase: "MAP", text: "cloud accounts walked — 03 accounts, read-only role, write never requested" },
      { stamp: "d34 · 06:41", phase: "PROBE", text: "exports bucket reachable — public-read policy on /meridian-exports", tone: "err" },
      { stamp: "d34 · 07:02", phase: "PROVE", text: "GET object — no credentials → 200 · the policy is the proof" },
      { stamp: "d34 · 07:04", phase: "FILE", text: "F-002 filed — public-read on the exports bucket · critical 9.1 · fix awaited, retest armed", tone: "acid" },
    ],
  },
  "run-061": {
    headline: "the nightly — the same rules, every night",
    requests: "—",
    duration: "today · 06:00",
    lines: [
      { stamp: "06:00", phase: "MAP", text: "run 061: full sweep — 214 endpoints, 0 scope drift" },
      { stamp: "06:12", phase: "RETEST", text: "replay F-001 proof — 200 OK where 403 held · 21d open", tone: "err" },
      { stamp: "06:19", phase: "RETEST", text: "exports bucket — public read persists · 34d open", tone: "err" },
      { stamp: "06:31", phase: "PROBE", text: "02 open, both cited to owners — retests armed" },
      { stamp: "06:40", phase: "MAP", text: "nightly watch continues — same rules, same ceiling", tone: "dim" },
    ],
  },
};

/* ------------------------------------------------------------ the agents -- */
/* The named pair + the four harness roles, one roster — RUN_RECORD verbatim.
   Tonight's states derive from FOLLOW (run 061's lines); attributed findings
   derive from each finding's firstSeen stamp. */

export type AgentCard = {
  id: string;
  name: string;
  kind: "operator" | "harness";
  role: string;
  phase: string;
  tonight: string;
  tonightTone: "ok" | "err" | "dim";
  filed: string[];
  line: string;
};

export const AGENTS: AgentCard[] = [
  {
    id: "kestrel",
    name: "kestrel",
    kind: "operator",
    role: RUN_RECORD.operators[0].role,
    phase: "MAP · PROBE",
    tonight: "walked 214 endpoints · 0 drift",
    tonightTone: "ok",
    filed: ["F-001", "F-003", "F-004", "F-005"],
    line: "registers, signs in, and walks the real flows — every route it can reach, nothing it can't; the order-history walk that tripped the IDOR was its",
  },
  {
    id: "azim",
    name: "azim",
    kind: "operator",
    role: RUN_RECORD.operators[1].role,
    phase: "PROBE · PROVE",
    tonight: "probes on, scope-checked",
    tonightTone: "ok",
    filed: ["F-001", "F-003", "F-005"],
    line: "the two-session experiment — the same object, two tenants, one response too many — is its instrument; tampering within the written scope, never past it",
  },
  {
    id: "recon",
    name: "recon",
    kind: "harness",
    role: RUN_RECORD.roles[0].role,
    phase: "MAP",
    tonight: "idle — the map holds",
    tonightTone: "dim",
    filed: [],
    line: "walks the surface with a user's eyes — no payload, no privilege, just reach; where the surface answers is its map",
  },
  {
    id: "crawler",
    name: "crawler",
    kind: "harness",
    role: RUN_RECORD.roles[1].role,
    phase: "MAP",
    tonight: "214 routes enumerated",
    tonightTone: "ok",
    filed: [],
    line: "the 214 is its number — every reachable route enumerated under the ceiling; the coverage grid in the overview is its work, dotted",
  },
  {
    id: "fuzzer",
    name: "fuzzer",
    kind: "harness",
    role: RUN_RECORD.roles[2].role,
    phase: "PROBE",
    tonight: "burst stopped at 500",
    tonightTone: "ok",
    filed: ["F-004"],
    line: "the F-004 burst — 500 attempts at the login, no throttle — stopped because the harness stops; the ceiling is where its curiosity ends",
  },
  {
    id: "verifier",
    name: "verifier",
    kind: "harness",
    role: RUN_RECORD.roles[3].role,
    phase: "PROVE · RETEST",
    tonight: "F-001 replay — still open",
    tonightTone: "err",
    filed: [],
    line: "nothing is reported it hasn't reproduced twice from a clean session; and nothing is closed but by its replay — the regression it caught at day 47 is the proof of that",
  },
];

/* ---------------------------------------------------------- the evidence -- */
/* The 12 pairs flattened, each carrying its parent finding. Structural count:
   count the evidence arrays across FINDINGS and this index holds. */

export type EvidenceItem = {
  key: string;
  id: string;
  finding: string;
  findingTitle: string;
  severity: Severity;
  label: string;
  tone: "err" | "ok";
  note: string;
};

export const EVIDENCE_INDEX: EvidenceItem[] = FINDINGS.flatMap((f) =>
  f.evidence.map((e, i) => ({
    key: `${f.id}-${e.id}-${i}`,
    id: e.id,
    finding: f.id,
    findingTitle: f.title,
    severity: f.severity,
    label: e.label,
    tone: e.tone,
    note: e.note,
  }))
);

/* ------------------------------------------------------- the activity map -- */
/* The 68-day strip: intensity marks where the canon has events. Day stamps
   from RUN_LOG (d01–d21), F-002 at day 34 (34 days ago), F-001's reopen 21d
   ago (day 47), the nightly cadence to day 68. Quiet days are honest quiet —
   the watch ran, nothing was filed. */

export const ENGAGEMENT_DAYS = 68;

export type DayMark = {
  day: number; // 1-indexed
  marks: ("map" | "filed" | "dropped" | "retest" | "reopen" | "nightly")[];
  label?: string;
};

const DAY_EVENTS: DayMark[] = [
  { day: 1, marks: ["map", "nightly"], label: "connect · the map · scope on file" },
  { day: 3, marks: ["filed", "dropped"], label: "F-001 filed · C-017 dropped · F-004 candidate" },
  { day: 6, marks: [], label: "F-005 candidate — the malformed cart body" },
  { day: 8, marks: ["filed"], label: "F-003 filed · F-004, F-005 filed" },
  { day: 12, marks: ["filed"], label: "the report object — 05 findings" },
  { day: 21, marks: ["retest"], label: "PR #512 → F-001 closed · nightly begins" },
  { day: 34, marks: ["filed"], label: "run 052 — F-002 filed, critical" },
  { day: 47, marks: ["reopen"], label: "the refactor — F-001 reopened" },
  { day: 68, marks: ["nightly"], label: "today — the nightly holds" },
];

/* strip builder — one cell per day, marks carried from DAY_EVENTS, the
   nightly cadence shaded as the base rhythm after day 21 */
export const DAY_STRIP: { day: number; marks: string[]; label?: string; nightly: boolean }[] = Array.from(
  { length: ENGAGEMENT_DAYS },
  (_, i) => {
    const day = i + 1;
    const ev = DAY_EVENTS.find((d) => d.day === day);
    return {
      day,
      marks: ev ? [...ev.marks].filter((m) => m !== "nightly") : [],
      label: ev?.label,
      nightly: day > 21,
    };
  }
);

/* ------------------------------------------------------- tonight's feed -- */
/* FOLLOW's lines verbatim, stamped as the console's live strip; the ticker
   rotates them. Nothing live is invented — this is the nightly's own replay. */

export const TONIGHT = {
  run: FOLLOW.run,
  stamp: FOLLOW.stamp,
  state: FOLLOW.state,
  lines: FOLLOW.lines,
  counts: {
    requests: RUN_RECORD.requests,
    retests: RETEST_COUNT.run,
    passed: RETEST_COUNT.passed,
  },
} as const;

/* ------------------------------------------------- the coverage grid -- */
/* 214 endpoints as a dot grid: the phases compose — walked (214, all of
   them, crawler's number), probed within scope, the two objects that became
   proofs this engagement (F-001's endpoint, F-003's — per the canon's own
   candidate map). Everything else is honest texture: mapped, not marked. */

export const COVERAGE = {
  endpoints: 214,
  walked: 214,
  hot: [
    { at: 103, id: "F-001", note: "orders/:id — the two-session proof" },
    { at: 61, id: "F-003", note: "invoices/:pdf — tenant A reads tenant B" },
    { at: 14, id: "F-004", note: "auth/login — the unthrottled burst" },
    { at: 190, id: "F-005", note: "cart — the verbose error" },
  ],
} as const;

/* ------------------------------------------------------------ boundary -- */

export const BOUNDARY = {
  ceiling: SCOPE.ceiling,
  events: ATTESTATION.boundaryEvents,
  scopeDrift: ATTESTATION.scopeDrift,
  requests: ATTESTATION.requests,
} as const;

export const SCOPE_ELEMENTS_COPY = SCOPE_ELEMENTS;

/* --------------------------------------------------------- the exports -- */

export const PACKAGE_COPY = PACKAGE;

/* ------------------------------------------------------------ the ticker -- */
/* The status bar's rotating line set — every line is a canon fact. */

export const TICKER_LINES = [
  "run 061 · the nightly — 214 endpoints · 0 scope drift",
  "ceiling 60/min — held on every run since day 01",
  "F-001 · replayed last night — still open, 21 days",
  "12 retests · 11 passed — the one that failed caught the regression",
  "the evidence chain — 12 pairs, hash-linked, verified from the bytes in this browser",
  "02 open · 03 closed · 02 candidates on record, dropped",
] as const;

/* -------------------------------------------------------- finding helper -- */

export function findingSummary(f: Finding) {
  return {
    id: f.id,
    title: f.title,
    severity: f.severity,
    cvss: f.cvss,
    cvssVector: f.cvssVector,
    status: f.status,
    component: f.component,
    endpoint: f.endpoint,
    firstSeen: f.firstSeen,
    pairs: f.evidence.length,
  };
}

export const FINDINGS_SUMMARY = FINDINGS.map(findingSummary);

export const DROPPED_IDS = DROPPED.map((d) => d.id);
