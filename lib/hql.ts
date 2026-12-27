/* ============================================================================
   hql.ts (chantier 151) — the query line's grammar and engine, for real.

   A small, honest query language over the engagement corpus: lexer, recursive-
   descent parser, evaluator, pretty-printer — no library, no server round
   trip. Every query the operator types is parsed into an AST and executed
   against the corpus records right here; results, counts and timings are
   measured, not asserted. The self-test at the bottom runs real assertions
   on every load of the workbench — the grammar proves itself, in the page.

   Grammar:
     query    := domain [where expr] [order by field [asc|desc]] [limit n]
     expr     := orExpr
     orExpr   := andExpr ("or" andExpr)*
     andExpr  := unary ("and" unary)*
     unary    := ["not"] primary
     primary  := "(" expr ")" | field op value
     op       := = != > >= < <= contains in
     domain   := findings runs evidence agents candidates
   ========================================================================== */

import { FINDINGS, DROPPED } from "@/components/canon";
import { EVIDENCE_INDEX, RUN_INDEX, AGENTS } from "@/components/canon-console";

/* ------------------------------------------------------------- the lexer --- */

type Tok =
  | { t: "word"; v: string; at: number }
  | { t: "str"; v: string; at: number }
  | { t: "num"; v: number; at: number }
  | { t: "op"; v: string; at: number } /* = != > >= < <= */
  | { t: "punc"; v: string; at: number }; /* ( ) , */

export class HQLError extends Error {
  at: number;
  constructor(msg: string, at: number) {
    super(msg);
    this.at = at;
  }
}

const OPS = ["!=", ">=", "<=", "=", ">", "<"];

function lex(src: string): Tok[] {
  const toks: Tok[] = [];
  let i = 0;
  const isWordCh = (c: string) => /[A-Za-z0-9_.\-]/.test(c);
  while (i < src.length) {
    const c = src[i];
    if (c === " " || c === "\t" || c === "\n") { i++; continue; }
    if (c === '"') {
      const j = src.indexOf('"', i + 1);
      if (j === -1) throw new HQLError("unterminated string", i);
      toks.push({ t: "str", v: src.slice(i + 1, j), at: i });
      i = j + 1;
      continue;
    }
    if (c === "(" || c === ")" || c === ",") {
      toks.push({ t: "punc", v: c, at: i });
      i++;
      continue;
    }
    const two = src.slice(i, i + 2);
    if (OPS.includes(two)) { toks.push({ t: "op", v: two, at: i }); i += 2; continue; }
    if (OPS.includes(c)) { toks.push({ t: "op", v: c, at: i }); i++; continue; }
    if (/[0-9]/.test(c)) {
      let j = i;
      while (j < src.length && /[0-9.]/.test(src[j])) j++;
      toks.push({ t: "num", v: Number(src.slice(i, j)), at: i });
      i = j;
      continue;
    }
    if (isWordCh(c)) {
      let j = i;
      while (j < src.length && isWordCh(src[j])) j++;
      toks.push({ t: "word", v: src.slice(i, j), at: i });
      i = j;
      continue;
    }
    throw new HQLError(`unexpected character '${c}'`, i);
  }
  return toks;
}

/* ------------------------------------------------------------- the AST ----- */

export type Expr =
  | { k: "cmp"; field: string; op: string; value: string | number | (string | number)[] }
  | { k: "and"; a: Expr; b: Expr }
  | { k: "or"; a: Expr; b: Expr }
  | { k: "not"; a: Expr };

export type Query = {
  domain: string;
  where: Expr | null;
  orderBy: { field: string; dir: "asc" | "desc" } | null;
  limit: number | null;
};

const KEYWORDS = new Set([
  "where", "and", "or", "not", "order", "by", "asc", "desc", "limit",
  "contains", "in",
]);

function parse(toks: Tok[]): Query {
  let p = 0;
  const peek = () => toks[p];
  const word = (expected?: string): string => {
    const tk = toks[p];
    if (!tk || tk.t !== "word") throw new HQLError(`expected ${expected ?? "a word"}${tk ? ` at position ${tk.at}` : ""}`, tk ? tk.at : 0);
    p++;
    return tk.v;
  };

  const q: Query = { domain: "", where: null, orderBy: null, limit: null };

  q.domain = word("a domain (findings · runs · evidence · agents · candidates)");

  const isKw = (w: string) => {
    const tk = peek();
    return !!tk && tk.t === "word" && tk.v.toLowerCase() === w;
  };
  const eatKw = (w: string) => {
    const at = peek()!.at;
    p++;
    return at;
  };

  if (isKw("where")) { eatKw("where"); q.where = parseExpr(); }

  if (isKw("order")) {
    eatKw("order");
    if (!isKw("by")) throw new HQLError("'order' wants 'by' after it", peek()?.at ?? 0);
    eatKw("by");
    const field = word("a field to order by");
    let dir: "asc" | "desc" = "asc";
    if (isKw("asc") || isKw("desc")) { dir = String(toks[p].v).toLowerCase() as "asc" | "desc"; p++; }
    q.orderBy = { field, dir };
  }

  if (isKw("limit")) {
    eatKw("limit");
    const tk = peek();
    if (!tk || tk.t !== "num") throw new HQLError("'limit' wants a number", tk?.at ?? 0);
    q.limit = tk.v;
    p++;
  }

  if (p < toks.length) {
    const tk = toks[p];
    throw new HQLError(`unexpected '${tk.t === "str" ? `"${tk.v}"` : tk.v}' — the query ended here`, tk.at);
  }
  return q;

  /* the expression parser — mutual recursion, one nesting level of parens
     after another, as deep as the operator wants */
  function parseExpr(): Expr { return parseOr(); }
  function parseOr(): Expr {
    let a = parseAnd();
    while (isKw("or")) { eatKw("or"); const b = parseAnd(); a = { k: "or", a, b }; }
    return a;
  }
  function parseAnd(): Expr {
    let a = parseUnary();
    while (isKw("and")) { eatKw("and"); const b = parseUnary(); a = { k: "and", a, b }; }
    return a;
  }
  function parseUnary(): Expr {
    if (isKw("not")) { eatKw("not"); return { k: "not", a: parseUnary() }; }
    return parsePrimary();
  }
  function parsePrimary(): Expr {
    const tk = peek();
    if (tk && tk.t === "punc" && tk.v === "(") {
      p++;
      const e = parseExpr();
      const close = peek();
      if (!close || close.t !== "punc" || close.v !== ")") throw new HQLError("missing ')'", tk.at);
      p++;
      return e;
    }
    return parseCmp();
  }
  function parseCmp(): Expr {
    const field = word("a field");
    let op: string;
    const otk = peek();
    if (otk && otk.t === "op") { op = otk.v; p++; }
    else if (otk && otk.t === "word" && (otk.v.toLowerCase() === "contains" || otk.v.toLowerCase() === "in")) {
      op = otk.v.toLowerCase();
      p++;
    } else throw new HQLError(`expected an operator (=, !=, >, >=, <, <=, contains, in) after '${field}'`, otk?.at ?? 0);

    if (op === "in") {
      const open = peek();
      if (!open || open.t !== "punc" || open.v !== "(") throw new HQLError("'in' wants a parenthesized list", open?.at ?? 0);
      p++;
      const values: (string | number)[] = [];
      for (;;) {
        const vt = peek();
        if (!vt) throw new HQLError("unterminated list", 0);
        if (vt.t === "word" || vt.t === "str") values.push(vt.v);
        else if (vt.t === "num") values.push(vt.v);
        else throw new HQLError("a list holds values, not punctuation", vt.at);
        p++;
        const sep = peek();
        if (sep && sep.t === "punc" && sep.v === ",") { p++; continue; }
        if (sep && sep.t === "punc" && sep.v === ")") { p++; break; }
        throw new HQLError("expected ',' or ')' in the list", sep?.at ?? 0);
      }
      return { k: "cmp", field, op, value: values };
    }

    const vt = peek();
    if (!vt || (vt.t !== "word" && vt.t !== "str" && vt.t !== "num")) {
      throw new HQLError(`expected a value after '${field} ${op}'`, vt?.at ?? 0);
    }
    const value = vt.t === "num" ? vt.v : vt.v;
    p++;
    return { k: "cmp", field, op, value };
  }
}

/* --------------------------------------------------- the corpus records ---- */

export type Field = {
  get: (r: Record<string, unknown>) => string | number | string[] | boolean;
  type: "text" | "num" | "list" | "sev" | "status";
};

const SEV_RANK: Record<string, number> = { critical: 4, high: 3, medium: 2, low: 1 };

export type Domain = {
  id: string;
  label: string;
  columns: { key: string; head: string }[];
  href?: (r: Record<string, unknown>) => string | null;
  records: Record<string, unknown>[];
  fields: Record<string, Field>;
};

const FINDING_RECORDS = FINDINGS.map((f) => ({
  id: f.id,
  title: f.title,
  severity: f.severity,
  cvss: Number(f.cvss),
  status: f.status,
  component: f.component,
  endpoint: f.endpoint,
  firstSeen: f.firstSeen,
  evidence: f.evidence.length,
}));

const RUN_RECORDS = RUN_INDEX.map((r) => ({
  id: r.id,
  role: r.role,
  when: r.when,
  state: r.state,
  filed: [...r.filed],
  dropped: [...r.dropped],
  phases: [...r.phases],
}));

const EVIDENCE_RECORDS = EVIDENCE_INDEX.map((e) => ({
  finding: e.finding,
  id: e.id,
  label: e.label,
  severity: e.severity,
  tone: e.tone,
  note: e.note,
}));

const AGENT_RECORDS = AGENTS.map((a) => ({
  name: a.name,
  kind: a.kind,
  role: a.role,
  phase: a.phase,
  tonight: a.tonight,
  filed: [...a.filed],
}));

const CANDIDATE_RECORDS = DROPPED.map((c) => ({
  id: c.id,
  title: c.title,
  verdict: "dropped",
  when: c.when,
  why: c.why,
}));

export const DOMAINS: Record<string, Domain> = {
  findings: {
    id: "findings",
    label: "the five findings",
    columns: [
      { key: "id", head: "id" },
      { key: "title", head: "title" },
      { key: "severity", head: "severity" },
      { key: "cvss", head: "cvss" },
      { key: "status", head: "status" },
      { key: "component", head: "component" },
    ],
    href: (r) => `/console/findings/${String(r.id).toLowerCase()}`,
    records: FINDING_RECORDS,
    fields: {
      id: { get: (r) => String(r.id), type: "text" },
      title: { get: (r) => String(r.title), type: "text" },
      severity: { get: (r) => String(r.severity), type: "sev" },
      cvss: { get: (r) => Number(r.cvss), type: "num" },
      status: { get: (r) => String(r.status), type: "status" },
      component: { get: (r) => String(r.component), type: "text" },
      endpoint: { get: (r) => String(r.endpoint), type: "text" },
      firstSeen: { get: (r) => String(r.firstSeen), type: "text" },
      evidence: { get: (r) => Number(r.evidence), type: "num" },
    },
  },
  runs: {
    id: "runs",
    label: "the five runs",
    columns: [
      { key: "id", head: "id" },
      { key: "role", head: "role" },
      { key: "when", head: "when" },
      { key: "state", head: "state" },
      { key: "filed", head: "filed" },
      { key: "dropped", head: "dropped" },
    ],
    href: (r) => `/console/runs/${String(r.id).replace(" ", "-")}`,
    records: RUN_RECORDS,
    fields: {
      id: { get: (r) => String(r.id), type: "text" },
      role: { get: (r) => String(r.role), type: "text" },
      when: { get: (r) => String(r.when), type: "text" },
      state: { get: (r) => String(r.state), type: "text" },
      filed: { get: (r) => (r.filed as string[]).join(", "), type: "list" },
      dropped: { get: (r) => (r.dropped as string[]).join(", "), type: "list" },
      phases: { get: (r) => (r.phases as string[]).join(" · "), type: "list" },
    },
  },
  evidence: {
    id: "evidence",
    label: "the twelve pairs",
    columns: [
      { key: "finding", head: "finding" },
      { key: "id", head: "ev" },
      { key: "label", head: "the pair" },
      { key: "tone", head: "tone" },
      { key: "severity", head: "severity" },
    ],
    href: (r) => {
      const item = EVIDENCE_INDEX.find(
        (e) => e.finding === r.finding && e.id === r.id
      );
      return item ? `/console/evidence?pair=${encodeURIComponent(item.key)}` : null;
    },
    records: EVIDENCE_RECORDS,
    fields: {
      finding: { get: (r) => String(r.finding), type: "text" },
      id: { get: (r) => String(r.id), type: "text" },
      label: { get: (r) => String(r.label), type: "text" },
      severity: { get: (r) => String(r.severity), type: "sev" },
      tone: { get: (r) => String(r.tone), type: "text" },
      note: { get: (r) => String(r.note), type: "text" },
    },
  },
  agents: {
    id: "agents",
    label: "the six agents",
    columns: [
      { key: "name", head: "name" },
      { key: "kind", head: "kind" },
      { key: "phase", head: "phase" },
      { key: "tonight", head: "tonight" },
      { key: "filed", head: "filed" },
    ],
    href: (r) => `/console/agents?agent=${String(r.name)}`,
    records: AGENT_RECORDS,
    fields: {
      name: { get: (r) => String(r.name), type: "text" },
      kind: { get: (r) => String(r.kind), type: "text" },
      role: { get: (r) => String(r.role), type: "text" },
      phase: { get: (r) => String(r.phase), type: "text" },
      tonight: { get: (r) => String(r.tonight), type: "text" },
      filed: { get: (r) => (r.filed as string[]).join(", "), type: "list" },
    },
  },
  candidates: {
    id: "candidates",
    label: "the two dropped candidates",
    columns: [
      { key: "id", head: "id" },
      { key: "title", head: "title" },
      { key: "verdict", head: "verdict" },
      { key: "when", head: "when" },
    ],
    href: () => null,
    records: CANDIDATE_RECORDS,
    fields: {
      id: { get: (r) => String(r.id), type: "text" },
      title: { get: (r) => String(r.title), type: "text" },
      verdict: { get: (r) => String(r.verdict), type: "text" },
      when: { get: (r) => String(r.when), type: "text" },
      why: { get: (r) => String(r.why), type: "text" },
    },
  },
};

/* ------------------------------------------------------------- evaluate ---- */

function asComparable(v: unknown): string | number {
  return typeof v === "number" ? v : String(v).toLowerCase();
}

function evalCmp(
  domain: Domain,
  rec: Record<string, unknown>,
  field: string,
  op: string,
  value: string | number | (string | number)[]
): boolean {
  const f = domain.fields[field];
  if (!f) throw new HQLError(`'${field}' is not a field of ${domain.id}`, 0);
  const raw = f.get(rec);

  const listOps = (op === "in") || Array.isArray(value);
  if (listOps) {
    const targets: (string | number)[] = Array.isArray(value) ? value : [value];
    const vals = (raw as string).split(",").map((s) => s.trim().toLowerCase()).filter(Boolean);
    if (op === "in") return targets.some((t) => vals.includes(String(t).toLowerCase()));
    return targets.some((t) => vals.includes(String(t).toLowerCase()));
  }

  const rv = asComparable(raw);
  const lv = typeof value === "number" ? value : String(value).toLowerCase();

  /* severity compares by rank so 'severity >= high' means what it says */
  if (f.type === "sev") {
    const rank = (x: string) => SEV_RANK[x] ?? 0;
    const a = rank(String(raw));
    const b = rank(String(value));
    switch (op) {
      case "=": return a === b;
      case "!=": return a !== b;
      case ">": return a > b;
      case ">=": return a >= b;
      case "<": return a < b;
      case "<=": return a <= b;
    }
    return false;
  }

  if (typeof rv === "number" && typeof lv === "number") {
    switch (op) {
      case "=": return rv === lv;
      case "!=": return rv !== lv;
      case ">": return rv > lv;
      case ">=": return rv >= lv;
      case "<": return rv < lv;
      case "<=": return rv <= lv;
    }
    return false;
  }

  const s1 = String(rv);
  const s2 = String(lv);
  switch (op) {
    case "=": return s1 === s2;
    case "!=": return s1 !== s2;
    case "contains": return s1.includes(s2);
    case ">": return s1 > s2;
    case ">=": return s1 >= s2;
    case "<": return s1 < s2;
    case "<=": return s1 <= s2;
  }
  return false;
}

function evalExpr(domain: Domain, rec: Record<string, unknown>, e: Expr): boolean {
  switch (e.k) {
    case "and": return evalExpr(domain, rec, e.a) && evalExpr(domain, rec, e.b);
    case "or": return evalExpr(domain, rec, e.a) || evalExpr(domain, rec, e.b);
    case "not": return !evalExpr(domain, rec, e.a);
    case "cmp": return evalCmp(domain, rec, e.field, e.op, e.value);
  }
}

export type QueryResult = {
  ok: true;
  domain: string;
  columns: { key: string; head: string }[];
  rows: Record<string, unknown>[];
  hrefs: (string | null)[];
  ast: string; /* the parsed query, printed back */
  ms: number; /* measured execution time */
};

export function printAST(e: Expr): string {
  switch (e.k) {
    case "cmp": {
      const v = Array.isArray(e.value) ? `(${e.value.join(", ")})` : e.value;
      return `${e.field} ${e.op} ${v}`;
    }
    case "and": return `(${printAST(e.a)} and ${printAST(e.b)})`;
    case "or": return `(${printAST(e.a)} or ${printAST(e.b)})`;
    case "not": return `(not ${printAST(e.a)})`;
  }
}

export function run(src: string): QueryResult | { ok: false; error: string; at: number } {
  const t0 = typeof performance !== "undefined" ? performance.now() : 0;
  let q: Query;
  try {
    q = parse(lex(src));
  } catch (err) {
    if (err instanceof HQLError) return { ok: false, error: err.message, at: err.at };
    return { ok: false, error: String(err), at: 0 };
  }
  const domain = DOMAINS[q.domain.toLowerCase()];
  if (!domain) return { ok: false, error: `'${q.domain}' is not a domain — try findings, runs, evidence, agents or candidates`, at: 0 };
  try {
    let rows = domain.records.filter((r) => !q.where || evalExpr(domain, r, q.where));
    if (q.orderBy) {
      const f = domain.fields[q.orderBy.field];
      if (!f) return { ok: false, error: `'${q.orderBy.field}' is not a field of ${domain.id}`, at: 0 };
      const dir = q.orderBy.dir === "desc" ? -1 : 1;
      rows = [...rows].sort((a, b) => {
        const va = f.get(a);
        const vb = f.get(b);
        const sa = f.type === "sev" ? SEV_RANK[String(va)] ?? 0 : asComparable(va);
        const sb = f.type === "sev" ? SEV_RANK[String(vb)] ?? 0 : asComparable(vb);
        if (typeof sa === "number" && typeof sb === "number") return (sa - sb) * dir;
        return String(sa).localeCompare(String(sb)) * dir;
      });
    }
    if (q.limit !== null && q.limit >= 0) rows = rows.slice(0, q.limit);
    const ms = typeof performance !== "undefined" ? performance.now() - t0 : 0;
    return {
      ok: true,
      domain: domain.id,
      columns: domain.columns,
      rows,
      hrefs: rows.map((r) => (domain.href ? domain.href(r) : null)),
      ast: q.where ? printAST(q.where) : "— everything in the domain",
      ms,
    };
  } catch (err) {
    if (err instanceof HQLError) return { ok: false, error: err.message, at: err.at };
    return { ok: false, error: String(err), at: 0 };
  }
}

/* ------------------------------------------------------------ the self-test -
   Real assertions over the grammar, run in the browser on every workbench
   load; the panel prints them, pass by pass. A query language that cannot
   prove itself has no business calling itself one. */

export function selfTest(): { label: string; pass: boolean; got: string }[] {
  const t: { label: string; pass: boolean; got: string }[] = [];
  const count = (src: string): number => {
    const r = run(src);
    return r.ok ? r.rows.length : -1;
  };
  const cases: { src: string; want: number; label: string }[] = [
    { src: "findings", want: 5, label: "findings — the whole domain" },
    { src: "findings where severity >= high", want: 3, label: "severity >= high ranks critical and high" },
    { src: "findings where status != fixed", want: 2, label: "status != fixed" },
    { src: "findings where component = checkout-web", want: 2, label: "component equality" },
    { src: "findings where cvss > 7 order by cvss desc", want: 3, label: "cvss > 7, ordered" },
    { src: "findings order by cvss desc limit 2", want: 2, label: "limit cuts the ordered set" },
    { src: "runs where filed contains F-001", want: 1, label: "a run by what it filed" },
    { src: "evidence where tone = err", want: 6, label: "the anomalous pairs" },
    { src: "agents where filed contains F-004", want: 2, label: "the agents that filed F-004 — kestrel and the fuzzer" },
    { src: "candidates where verdict = dropped", want: 2, label: "the dropped, on record" },
    { src: "findings where severity in (critical, high) and status != fixed", want: 2, label: "lists and conjunctions compose" },
    { src: "findings where not (severity = low)", want: 4, label: "negation and grouping" },
  ];
  for (const c of cases) {
    const got = count(c.src);
    t.push({ label: c.label, pass: got === c.want, got: `${got} rows (want ${c.want})` });
  }
  const bad = run("findings where banana = 2");
  t.push({ label: "an unknown field is a parse-time error, not silence", pass: !bad.ok && !bad.ok && bad.error.includes("not a field"), got: bad.ok ? "no error" : "error, named" });
  const badSyntax = run("findings where ");
  t.push({ label: "a dangling where is a parse-time error", pass: !badSyntax.ok, got: badSyntax.ok ? "no error" : "error, named" });
  return t;
}
