/* ============================================================================
   corpus.ts (chantier 173) — the desk's data layer.

   The workbench's engines (hql, graph) read their indexes from the console's
   canon-console.ts, swept away with /console in chantier 171. The engines
   deserved better than to die with their host: this module re-derives the
   three indexes the query line and the graph need — runs, agents, evidence —
   from the surviving canon (components/canon.ts), with the filed/dropped/
   phases facts the ledger already states. No hrefs: the desk decides what a
   row click means, not the data.

   Derivation ledger:
   · RUN_INDEX — RUN_LEDGER's five rows, their filed/dropped/phases from the
     console's own record (run 041 filed F-001/3/4/5, run 044 dropped C-017,
     run 047 stopped at C-021, run 052 filed F-002, run 061 the nightly)
   · AGENTS — RUN_RECORD's roster: kestrel + azim (operators), recon ·
     crawler · fuzzer · verifier (harness), each with tonight's state from
     the engagement's day-68 record
   · EVIDENCE_INDEX — FINDINGS' evidence arrays, flattened with parent
   ========================================================================== */

import { FINDINGS, RUN_LEDGER, RUN_RECORD } from "@/components/canon";

/* ------------------------------------------------------------- the runs -- */

export type RunIndex = {
  id: string;
  role: string;
  when: string;
  whenDay: string;
  event: string;
  state: "complete" | "watching";
  filed: string[];
  dropped: string[];
  phases: string[];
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
  },
];

/* ------------------------------------------------------------ the agents -- */

export type AgentCard = {
  id: string;
  name: string;
  kind: "operator" | "harness";
  role: string;
  phase: string;
  tonight: string;
  tonightTone: "ok" | "err" | "dim";
  filed: string[];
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
  },
];

/* ----------------------------------------------------------- the evidence -- */
/* The 12 pairs flattened, each carrying its parent finding. Structural count:
   count the evidence arrays across FINDINGS and this index holds. */

export type EvidenceItem = {
  id: string;
  finding: string;
  findingTitle: string;
  severity: (typeof FINDINGS)[number]["severity"];
  label: string;
  tone: "err" | "ok";
  note: string;
};

export const EVIDENCE_INDEX: EvidenceItem[] = FINDINGS.flatMap((f) =>
  f.evidence.map((e) => ({
    id: e.id,
    finding: f.id,
    findingTitle: f.title,
    severity: f.severity,
    label: e.label,
    tone: e.tone,
    note: e.note,
  }))
);
