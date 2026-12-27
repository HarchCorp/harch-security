/* ============================================================================
   cvss.ts (chantier 151) — the CVSS v3.1 base-score arithmetic, for real.

   The formula is the FIRST specification's own, implemented from the spec
   (not from a library): metric weights, the impact sub-score, the changed-
   scope impact equation, exploitability, and the spec's roundup. The
   severity station computes every number the operator sees from these
   lines — nothing severity-shaped is hardcoded downstream.

   The canon's five filed severities each carry their vector in canon.ts;
   computeBase(vector) reproduces the filed number from the bytes — that
   reproducibility is the station's whole point.
   ========================================================================== */

/* ------------------------------------------------------------ the metrics -- */

export type Metric =
  | "AV" | "AC" | "PR" | "UI" | "S" | "C" | "I" | "A";

export const METRIC_ORDER: Metric[] = ["AV", "AC", "PR", "UI", "S", "C", "I", "A"];

export type Level = string; /* the letter chosen for a metric: N/L/H/R/U/C/P/A */

export type Vector = Record<Metric, Level>;

/* the spec's weights — the only numbers in this file that are data */

export const WEIGHTS: Record<Exclude<Metric, "S">, Record<Level, number>> = {
  AV: { N: 0.85, A: 0.62, L: 0.55, P: 0.2 },
  AC: { L: 0.77, H: 0.44 },
  /* PR depends on S — the two mapped weights are the spec's */
  PR: { N: 0.85, L: 0.62, H: 0.27 },
  UI: { N: 0.85, R: 0.62 },
  C: { H: 0.56, L: 0.22, N: 0 },
  I: { H: 0.56, L: 0.22, N: 0 },
  A: { H: 0.56, L: 0.22, N: 0 },
};

/* PR in a changed-scope context (the spec's second column) */
export const PR_CHANGED: Record<Level, number> = { N: 0.85, L: 0.68, H: 0.5 };

export const METRIC_LEVELS: Record<Metric, Level[]> = {
  AV: ["N", "A", "L", "P"],
  AC: ["L", "H"],
  PR: ["N", "L", "H"],
  UI: ["N", "R"],
  S: ["U", "C"],
  C: ["H", "L", "N"],
  I: ["H", "L", "N"],
  A: ["H", "L", "N"],
};

/* ------------------------------------------------------------ the math ----- */

/* the spec's roundup: the smallest number ≥ x with one decimal place.
   Floating point makes a naive ceil(x*10)/10 wrong on representations
   like 3.1000000000000005 — the epsilon guard keeps it honest. */
export function roundup(x: number): number {
  return Math.ceil(x * 10 - 1e-9) / 10;
}

export type Computed = {
  score: number; /* the base score, one decimal */
  iss: number; /* impact sub-score */
  impact: number; /* impact — 6.42·ISS (unchanged) or the changed-scope curve */
  exploitability: number; /* 8.22·AV·AC·PR·UI */
  scopeChanged: boolean;
};

export function computeBase(v: Vector): Computed {
  const scopeChanged = v.S === "C";
  const pr = scopeChanged ? PR_CHANGED[v.PR] : WEIGHTS.PR[v.PR];

  const iss = 1 - (1 - WEIGHTS.C[v.C]) * (1 - WEIGHTS.I[v.I]) * (1 - WEIGHTS.A[v.A]);

  const impact = scopeChanged
    ? 7.52 * (iss - 0.029) - 3.25 * Math.pow(iss - 0.02, 15)
    : 6.42 * iss;

  const exploitability = 8.22 * WEIGHTS.AV[v.AV] * WEIGHTS.AC[v.AC] * pr * WEIGHTS.UI[v.UI];

  if (impact <= 0) return { score: 0, iss, impact, exploitability, scopeChanged };

  let total = impact + exploitability;
  if (scopeChanged) total = Math.min(total, 10);
  return { score: roundup(total), iss, impact, exploitability, scopeChanged };
}

/* --------------------------------------------------------- the vector I/O -- */

/* "AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N" → the typed record */
export function parseVector(s: string): Vector | null {
  const parts = s.trim().split("/").map((p) => p.split(":"));
  if (parts.length !== 8) return null;
  const out: Partial<Vector> = {};
  for (const [k, val] of parts) {
    const m = k.toUpperCase() as Metric;
    if (!(METRIC_ORDER as string[]).includes(k.toUpperCase())) return null;
    if (!METRIC_LEVELS[m]?.includes(val)) return null;
    out[m] = val;
  }
  for (const m of METRIC_ORDER) if (!out[m]) return null;
  return out as Vector;
}

export function formatVector(v: Vector): string {
  return METRIC_ORDER.map((m) => `${m}:${v[m]}`).join("/");
}

/* the one-line human reading of a metric level — the words the station
   puts under each lever; the spec's own vocabulary, nothing invented */
export function levelGloss(m: Metric, level: Level): string {
  const g: Record<string, Record<Level, string>> = {
    AV: {
      N: "network — exploitable from any network position",
      A: "adjacent — same network or protocol only",
      L: "local — local access or a local account first",
      P: "physical — hands on the machine",
    },
    AC: {
      L: "low — the exploit is reliable, no special conditions",
      H: "high — the exploit needs conditions that may not hold",
    },
    PR: {
      N: "none — no privileges or account needed at all",
      L: "low — any basic account of the system",
      H: "high — administrative or tenant-owner privileges",
    },
    UI: {
      N: "none — no other human needs to do anything",
      R: "required — a human must be tricked into acting",
    },
    S: {
      U: "unchanged — the impact stays inside the component's scope",
      C: "changed — the impact crosses into other tenants or systems",
    },
    C: {
      H: "high — the data's confidentiality is fully lost",
      L: "low — some confidential data is exposed",
      N: "none — no confidentiality loss",
    },
    I: {
      H: "high — data can be broadly modified",
      L: "low — some data can be modified",
      N: "none — no integrity loss",
    },
    A: {
      H: "high — the service can be denied outright",
      L: "low — performance or availability degrades",
      N: "none — no availability loss",
    },
  };
  return g[m]?.[level] ?? "";
}
