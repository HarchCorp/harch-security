/* Verify every corpus claim the three-lenses article cites — the canon is
   the only source. Exit 1 on any mismatch. (Chantier 175, after the
   verify_cvss_article.ts pattern of 174.) */
import { FINDINGS, RUN_LEDGER, SCOPE } from "../components/canon";

let fails = 0;
const check = (label: string, ok: boolean, detail = "") => {
  console.log(`${ok ? "OK  " : "FAIL"} · ${label}${ok ? "" : ` — ${detail}`}`);
  if (!ok) fails++;
};

const f = (id: string) => FINDINGS.find((x) => x.id === id)!;
const fmt = (n: string) => Number(n).toFixed(1);

console.log("== the five findings: id, title, severity, score, first run ==");
check(
  "F-001 broken object-level authorization · high 8.2 · run 041",
  f("F-001").title === "Broken object-level authorization on /api/v1/orders/:id" &&
    f("F-001").severity === "high" && fmt(f("F-001").cvss) === "8.2" &&
    f("F-001").firstSeen.startsWith("run 041")
);
check(
  "F-002 permissive policy on the exports bucket · critical 9.1 · run 052",
  f("F-002").title === "Permissive policy on the exports bucket" &&
    f("F-002").severity === "critical" && fmt(f("F-002").cvss) === "9.1" &&
    f("F-002").firstSeen.startsWith("run 052")
);
check(
  "F-003 tenant boundary missing on invoice download · high 7.4 · run 041",
  f("F-003").title === "Tenant boundary missing on invoice download" &&
    f("F-003").severity === "high" && fmt(f("F-003").cvss) === "7.4" &&
    f("F-003").firstSeen.startsWith("run 041")
);
check(
  "F-004 no rate limit on the sign-in endpoint · medium 6.5 · run 041",
  f("F-004").title === "No rate limit on the sign-in endpoint" &&
    f("F-004").severity === "medium" && fmt(f("F-004").cvss) === "6.5" &&
    f("F-004").firstSeen.startsWith("run 041")
);
check(
  "F-005 verbose error responses leak stack traces · low 3.1 · run 041",
  f("F-005").title === "Verbose error responses leak stack traces" &&
    f("F-005").severity === "low" && fmt(f("F-005").cvss) === "3.1" &&
    f("F-005").firstSeen.startsWith("run 041")
);

console.log("\n== the outside-lens story (run 041 files the four) ==");
const run41 = RUN_LEDGER.find((r) => r.id === "run 041")!;
check("run 041 is the first sweep", run41.role === "the first sweep");
check(
  "run 041's record carries F-001 investigated and filed, F-003/4/5 after",
  run41.event.includes("F-001 investigated and filed") &&
    run41.event.includes("F-003, F-004, F-005")
);

console.log("\n== F-001: the two-session replay and the code line ==");
const e1 = f("F-001").evidence;
check(
  "evidence: session A owner 200, session B not-owner 200 — the finding",
  e1[0].label.includes("session A") && e1[0].response[0].includes("200") &&
    e1[1].label.includes("session B") && e1[1].response[0].includes("200") &&
    e1[1].note.includes("a 200 here is the finding")
);
check(
  "code: orders.ts:41, findUnique by id → findFirst by id+orgId",
  f("F-001").code.file === "src/api/orders.ts" && f("F-001").code.line === 41 &&
    f("F-001").code.before.includes("findUnique") &&
    f("F-001").code.after.includes("orgId")
);
check(
  "introduced by PR #482, fixed by PR #512",
  f("F-001").code.introducedIn.startsWith("PR #482") &&
    f("F-001").code.fixedIn.startsWith("PR #512")
);
check(
  "the comeback: a refactor reverted the check, reopened, retest armed",
  f("F-001").status === "came-back" &&
    f("F-001").history.some((h) => h.event.includes("refactor reverted the orgId check")) &&
    f("F-001").history.some((h) => h.event.includes("retest passed"))
);
check(
  "the nightly (run 061) replays F-001 and it still opens — 'came back'",
  RUN_LEDGER.find((r) => r.id === "run 061")!.event.includes("F-001's replay still opens")
);

console.log("\n== F-002: the config-lens story (run 052) ==");
const r52 = RUN_LEDGER.find((r) => r.id === "run 052")!;
check("run 052 is the cloud path walk", r52.role === "cloud path walk");
check(
  "F-002 found by resolving the deployed policy through the read-only cloud role",
  f("F-002").repro[0].includes("read-only cloud role") &&
    f("F-002").code.file === "infra/policies/exports.json"
);
check(
  "no Authorization header — served with no credentials",
  f("F-002").evidence[0].request.some((l) => l.includes("no Authorization header")) &&
    f("F-002").evidence[0].response[0].includes("200 OK")
);
check(
  "the object path cited in the article: 2026/10/tenant-a/invoices.csv",
  f("F-002").evidence[0].request.some((l) => l.includes("2026/10/tenant-a/invoices.csv"))
);
check(
  "public-read policy on tenant export files · critical 9.1 · fix awaited",
  f("F-002").summary.includes("public read") &&
    f("F-002").impact.includes("anyone holding the object path")
);

console.log("\n== the scope: declared grey, the numbers the article quotes ==");
check(
  "214 endpoints, 4 flows (register · sign-in · checkout · order history)",
  SCOPE.surface.endpoints.startsWith("214") &&
    SCOPE.surface.flows.startsWith("04") &&
    SCOPE.surface.flows.includes("register") &&
    SCOPE.surface.flows.includes("order history")
);
check(
  "4 repos read access, 3 cloud accounts read-only, write never requested",
  SCOPE.surface.repos.startsWith("04") && SCOPE.surface.repos.includes("read access") &&
    SCOPE.surface.cloud.startsWith("03") && SCOPE.surface.cloud.includes("read-only") &&
    SCOPE.surface.cloud.includes("write access never requested")
);
check(
  "ceiling 60 requests/min, enforced by the harness",
  SCOPE.ceiling.startsWith("60 requests/min") && SCOPE.ceiling.includes("enforced")
);
check(
  "staging excluded in writing — the boundary that stopped C-021",
  SCOPE.exclusions[0].includes("staging") &&
    SCOPE.exclusions[0].includes("stopped C-021")
);

console.log("\n== the drops: what no lens should report ==");
const r44 = RUN_LEDGER.find((r) => r.id === "run 044")!;
const r47 = RUN_LEDGER.find((r) => r.id === "run 047")!;
check(
  "C-017 webhook SSRF — did not reproduce from a clean session, dropped, never reported",
  r44.event.includes("C-017") && r44.event.includes("webhook SSRF") &&
    r44.event.includes("did not reproduce from a clean session") &&
    r44.event.includes("never reported")
);
check(
  "C-021 GraphQL introspection — staging-only, out of written scope, citation attached",
  r47.event.includes("C-021") && r47.event.includes("GraphQL introspection") &&
    r47.event.includes("out of written scope") && r47.event.includes("citation attached")
);
check("five findings, twelve evidence pairs", FINDINGS.length === 5 &&
  FINDINGS.reduce((n, x) => n + x.evidence.length, 0) === 12);

console.log(`\n${fails === 0 ? "ALL CLAIMS VERIFIED — the article may cite the corpus" : `${fails} MISMATCH(ES) — fix before publishing`}`);
process.exit(fails === 0 ? 0 : 1);
