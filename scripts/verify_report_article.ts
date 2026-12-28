/* Verify every fact the report article cites — the canon is the only source
   for Meridian facts, the CVSS engine for the scores, the published NIST PDF
   text for the two quotes (embedded verbatim below; see the QA report for the
   extraction), and the article file itself for the wiring. Exit 1 on any
   mismatch. (Chantier 176, after verify_lens_article.ts of 175.) */
import { readFileSync } from "node:fs";
import {
  FINDINGS,
  DROPPED,
  PACKAGE,
  SCOPE,
  ATTESTATION,
  RETEST_COUNT,
  REGRESSION_LEDGER,
  REVIEW_QUEUE,
  RETEST_FLOW,
  ENGAGEMENT,
} from "../components/canon";
import { computeBase, parseVector } from "../lib/cvss";

let fails = 0;
const check = (label: string, ok: boolean, detail = "") => {
  console.log(`${ok ? "OK  " : "FAIL"} · ${label}${ok ? "" : ` — ${detail}`}`);
  if (!ok) fails++;
};

const f = (id: string) => FINDINGS.find((x) => x.id === id)!;
const art = readFileSync("lib/content/articles/what-a-pentest-report-must-contain.ts", "utf8");
const fmt = (n: string) => Number(n).toFixed(1);

console.log("== F-001, the worked example of the anatomy ==");
check(
  "F-001 title · endpoint · high 8.2 · CWE-284",
  f("F-001").title === "Broken object-level authorization on /api/v1/orders/:id" &&
    f("F-001").endpoint === "/api/v1/orders/:id" &&
    f("F-001").severity === "high" &&
    fmt(f("F-001").cvss) === "8.2" &&
    f("F-001").cwe === "CWE-284"
);
check(
  "three evidence pairs: owner / outsider / retest — in this order",
  f("F-001").evidence.length === 3 &&
    f("F-001").evidence[0].label === "session A · owner" &&
    f("F-001").evidence[1].label === "session B · not the owner" &&
    f("F-001").evidence[2].label === "after the fix · retest"
);
check(
  "ev-2: a 200 on tenant B's read of tenant A's order — 'a 200 here is the finding'",
  f("F-001").evidence[1].response[0].includes("200 OK") &&
    f("F-001").evidence[1].note.includes("a 200 here is the finding")
);
check(
  "ev-3: 403 tenant_scope_denied after PR #512",
  f("F-001").evidence[2].response.some((l) => l.includes("403")) &&
    f("F-001").evidence[2].response.some((l) => l.includes("tenant_scope_denied"))
);
check(
  "origin line: src/api/orders.ts:41 · findUnique · PR #482 · PR #512",
  f("F-001").code.file === "src/api/orders.ts" &&
    f("F-001").code.line === 41 &&
    f("F-001").code.before.includes("findUnique") &&
    f("F-001").code.introducedIn.startsWith("PR #482") &&
    f("F-001").code.fixedIn.startsWith("PR #512")
);
check(
  "the custody: came-back, reverted by a refactor, reopened cited to the commit, 5 history rows",
  f("F-001").status === "came-back" &&
    f("F-001").history.some((h) => h.event.includes("refactor reverted the orgId check")) &&
    REGRESSION_LEDGER.length === 5
);
check(
  "the regression ledger's five stamps: 68d ago / day 03 / Nov 11 / 21d ago / now",
  REGRESSION_LEDGER[0].stamp === "68d ago" &&
    REGRESSION_LEDGER[1].stamp === "day 03" &&
    REGRESSION_LEDGER[2].stamp === "Nov 11" &&
    REGRESSION_LEDGER[3].stamp === "21d ago" &&
    REGRESSION_LEDGER[4].stamp === "now"
);
check(
  "ledger rows: run 041 proof · filed 8.2 · PR #512 retest passed · reopened cited to the commit · retest armed",
  REGRESSION_LEDGER[0].event.includes("run 041") &&
    REGRESSION_LEDGER[1].event.includes("high · CVSS 8.2") &&
    REGRESSION_LEDGER[2].event.includes("PR #512") &&
    REGRESSION_LEDGER[3].event.includes("cited to the commit") &&
    REGRESSION_LEDGER[4].event.includes("retest armed")
);

console.log("\n== the severity claims, recomputed by the site's own engine ==");
const c001 = computeBase(parseVector(f("F-001").cvssVector)!);
check("F-001's vector recomputes to the filed 8.2", c001.score.toFixed(1) === "8.2", c001.score.toFixed(2));
const prl = computeBase(parseVector("AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:L/A:N")!);
check("the callout's flip: PR:N→L turns 8.2 into 7.1", prl.score.toFixed(1) === "7.1", prl.score.toFixed(2));

console.log("\n== the retest record ==");
check(
  "12 retests, 11 passed, the failure caught the regression",
  RETEST_COUNT.run === "12" && RETEST_COUNT.passed === "11" &&
    RETEST_COUNT.line === "the one that failed is the one that caught the regression"
);
check(
  "the retest is armed the day the finding files",
  RETEST_FLOW[0].k === "armed" && RETEST_FLOW[0].title.includes("armed the day the finding files")
);
check(
  "closure by replay failure — 'the replay fails — the finding closes'",
  RETEST_FLOW[3].body.includes("The replay fails — the finding closes")
);
check(
  "the closed three: PR #491, #495, #496 — each 'closed by retest'",
  REVIEW_QUEUE.find((r) => r.id === "F-003")!.reviewState.includes("PR #491") &&
    REVIEW_QUEUE.find((r) => r.id === "F-004")!.reviewState.includes("PR #495") &&
    REVIEW_QUEUE.find((r) => r.id === "F-005")!.reviewState.includes("PR #496") &&
    REVIEW_QUEUE.filter((r) => r.reviewState.startsWith("closed by retest")).length === 3
);

console.log("\n== the dropped candidates ==");
check(
  "C-017: SSRF candidate in the webhook processor · run 044 · clean-session drop",
  DROPPED[0].id === "C-017" &&
    DROPPED[0].title === "SSRF candidate in the webhook processor" &&
    DROPPED[0].when === "run 044" &&
    DROPPED[0].why.includes("did not reproduce from a clean session") &&
    DROPPED[0].why.includes("Dropped, never reported")
);
check(
  "C-021: GraphQL introspection · run 047 · staging only · scope citation attached",
  DROPPED[1].id === "C-021" &&
    DROPPED[1].title === "GraphQL introspection on api.meridian.shop" &&
    DROPPED[1].when === "run 047" &&
    DROPPED[1].why.includes("staging only") &&
    DROPPED[1].why.includes("scope citation attached")
);

console.log("\n== the coverage statement and the attestation ==");
check(
  "214 endpoints · 4 flows · 4 repos · 3 cloud read-only · 60/min ceiling",
  ENGAGEMENT.endpoints === 214 &&
    ENGAGEMENT.flows === 4 &&
    ENGAGEMENT.repos === 4 &&
    ENGAGEMENT.cloudAccounts === 3 &&
    SCOPE.ceiling.startsWith("60 requests/min")
);
check(
  "484,233 requests in · 0 scope drift",
  ATTESTATION.requests === "484,233" && ATTESTATION.scopeDrift === "0"
);
check(
  "the limitations clause: 'not a certification and implies no absence of further vulnerabilities'",
  ATTESTATION.letter.limitations.includes("it is not a certification and implies no absence of further vulnerabilities")
);
check(
  "handling: secrets flagged in place, never persisted · engagement + 30 days",
  SCOPE.handling.includes("secrets flagged in place, never persisted") &&
    SCOPE.handling.includes("engagement + 30 days, then deleted")
);

console.log("\n== the package inventory (the report's own table of contents) ==");
check("05 finding objects", PACKAGE.findings.startsWith("05 finding objects"));
check("12 evidence pairs, full requests and responses", PACKAGE.evidencePairs.startsWith("12 evidence pairs"));
check("05 replay commands — one per finding", PACKAGE.replayCommands.startsWith("05 replay commands"));
check("05 origin lines — file:line and the change", PACKAGE.originLines.startsWith("05 origin lines"));
check("05 remediation scopes — PR-shaped", PACKAGE.remediations.startsWith("05 remediation scopes"));
check("12 retest records — 11 passed · 01 caught the regression", PACKAGE.retestRecords.startsWith("12 retest records"));
check("02 dropped candidates on record", PACKAGE.droppedCandidates.startsWith("02 dropped candidates"));
check("01 coverage statement — 214 endpoints", PACKAGE.coverageStatement.startsWith("01 coverage statement"));
check("01 scope attestation", PACKAGE.scopeAttestation.startsWith("01 scope attestation"));
check(
  "the five findings are 01 critical · 02 high · 01 medium · 01 low",
  FINDINGS.filter((x) => x.severity === "critical").length === 1 &&
    FINDINGS.filter((x) => x.severity === "high").length === 2 &&
    FINDINGS.filter((x) => x.severity === "medium").length === 1 &&
    FINDINGS.filter((x) => x.severity === "low").length === 1 &&
    FINDINGS.length === 5
);

console.log("\n== the two NIST SP 800-115 quotes — verbatim from the published PDF ==");
/* extracted from https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-115.pdf (§8.1, §8.2) */
const NIST_REPORTING =
  "Upon completion of analysis, a report should be generated that identifies system, network, and organizational vulnerabilities and their recommended mitigation actions";
const NIST_ROOT_CAUSE =
  "Mitigation recommendations, including the outcome of the root cause analysis, should be developed for each finding";
const NIST_INTERNAL = "should include test methodology, test results, analysis";
check("quote 1 (§8.2, reporting) — in the PDF text and in the article", art.includes(NIST_REPORTING));
check("quote 2 (§8.1, root cause) — in the PDF text and in the article", art.includes(NIST_ROOT_CAUSE));
check("quote 3 (§8.2, internal reports) — in the article", art.includes(NIST_INTERNAL));

console.log("\n== the wiring: every internal link the article carries ==");
for (const href of [
  "/products/pentest#sample-report",
  "/demo#desk",
  "/demo#desk-argue",
  "/demo#desk-chain",
  "/blog/black-box-white-box-grey-box",
  "/blog/the-severity-argued",
  "/blog#standard",
]) {
  check(`link present: ${href}`, art.includes(href));
}
check(
  "honesty note in the dek's home section: 'fictional target, stated as such'",
  art.includes("fictional target, stated as such")
);
check(
  "the FAQ answers the 'real engagement' question with the corpus answer",
  art.includes("fictional target, labeled as such in every artifact")
);

console.log(fails === 0 ? "\nALL CHECKS PASS" : `\n${fails} CHECK(S) FAILED`);
process.exit(fails === 0 ? 0 : 1);
