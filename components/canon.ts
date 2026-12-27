/* ============================================================================
   canon.ts — the Meridian engagement, one source of truth.

   Every simulated interface on the site (report reader, engagement console,
   solutions demos, platform mocks) draws from this file so the story stays
   coherent: the same target, the same runs, the same findings, the same
   PRs — from connect to retest.

   Meridian is a fictional target. Every interface that uses this data is an
   illustrative product demonstration. Nothing here is a measured result.
   ========================================================================== */

export type Severity = "critical" | "high" | "medium" | "low";

export type FindingStatus =
  | "open" /* reported, fix not landed */
  | "came-back" /* fixed once, reopened by a later change */
  | "fixed"; /* fix landed and retest passed */

/* ------------------------------------------------------------- engagement -- */

export const ENGAGEMENT = {
  id: "HR-041",
  reportId: "HARCH-041",
  target: "Meridian Commerce",
  targets: ["checkout.meridian.shop", "api.meridian.shop"],
  runId: "run 041",
  startedDaysAgo: 68,
  endpoints: 214,
  flows: 4,
  repos: 4,
  cloudAccounts: 3,
  reported: 5,
  open: 2,
  fixed: 3,
  dropped: 2,
} as const;

/* Chantier 142.1 — the canonical state, one story on every surface: the 02
   open findings are F-001 (IDOR, high 8.2, came back, d68) and F-002 (the
   exports bucket, critical 9.1, found d34 by run 052, fix awaited). F-003
   through F-005 are the closed ones. The console, the ledger, the estate
   map, the deal desk and this report all carry the same states. */

/* --------------------------------------------------------------- finding -- */

export type EvidencePair = {
  id: string;
  label: string;
  tone: "err" | "ok";
  request: string[];
  response: string[];
  note: string;
};

export type Finding = {
  id: string;
  title: string;
  endpoint: string;
  component: string;
  severity: Severity;
  cvss: string;
  /* Chantier 151 — the machine's own CVSS v3.1 vector, the one that
     reproduces the filed score from the real arithmetic (the workbench's
     severity station computes it live, from lib/cvss.ts — the number is
     traceable to these eight legs, and every leg is contestable). */
  cvssVector: string;
  cwe: string;
  status: FindingStatus;
  firstSeen: string;
  summary: string;
  impact: string;
  reach: string;
  reachChain: { k: string; v: string }[];
  repro: string[];
  replayCmd: string;
  evidence: EvidencePair[];
  code: {
    file: string;
    line: number;
    before: string;
    after: string;
    introducedIn: string;
    fixedIn: string;
  };
  remediation: string[];
  history: { date: string; event: string; tone: "new" | "ok" | "warn" | "err" }[];
};

/* The site canon, unchanged: the flaw was introduced in PR #482, fixed by
   PR #512 (Nov 11), the orgId check came back reverted by a later refactor,
   the invoices finding was fixed by PR #491. F-002 is the exports bucket. */

export const FINDINGS: Finding[] = [
  {
    id: "F-001",
    title: "Broken object-level authorization on /api/v1/orders/:id",
    endpoint: "/api/v1/orders/:id",
    component: "checkout-web",
    severity: "high",
    cvss: "8.2",
    cvssVector: "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:N",
    cwe: "CWE-284",
    status: "came-back",
    firstSeen: "run 041 · 68 days ago",
    summary:
      "The order lookup is authenticated but not tenant-scoped: any registered session of any tenant can read any other tenant's order history by iterating the :id parameter.",
    impact:
      "Read access to every tenant's order history — customer names, delivery addresses, payment references.",
    reach: "Any authenticated session of any tenant — no privilege required.",
    reachChain: [
      { k: "the door", v: "GET /api/v1/orders/:id — the object check is missing" },
      { k: "the key", v: "any registered account of any tenant" },
      { k: "the reach", v: "every tenant's order history, by iterating :id" },
      { k: "the close", v: "the retest — not a human's word" },
    ],
    repro: [
      "Sign in as a normal user of tenant A — no special privileges.",
      "Request the order history of tenant B through the same endpoint.",
      "Tenant B's orders come back in the response — the object check is missing.",
    ],
    replayCmd: `curl -H "Authorization: Bearer $TENANT_B" \\
  https://checkout.meridian.shop/api/v1/orders/1043`,
    evidence: [
      {
        id: "ev-1",
        label: "session A · owner",
        tone: "ok",
        request: [
          "GET /api/v1/orders/1043 HTTP/1.1",
          "Host: checkout.meridian.shop",
          "Authorization: Bearer eyJhbGciOi…·A",
        ],
        response: [
          "HTTP/1.1 200 OK",
          `Content-Type: application/json`,
          "",
          `{ "id": 1043, "org": "tenant-a", "items": [2],`,
          `  "total": "64.10", "customer_email": "j***@tenant-a.test" }`,
        ],
        note: "The owner reads their own order — expected.",
      },
      {
        id: "ev-2",
        label: "session B · not the owner",
        tone: "err",
        request: [
          "GET /api/v1/orders/1043 HTTP/1.1",
          "Host: checkout.meridian.shop",
          "Authorization: Bearer eyJhbGciOi…·B",
        ],
        response: [
          "HTTP/1.1 200 OK",
          "",
          `{ "id": 1043, "org": "tenant-a", "items": [2],`,
          `  "total": "64.10", "customer_email": "j***@tenant-a.test" }`,
        ],
        note: "Tenant B reads tenant A's order — a 200 here is the finding.",
      },
      {
        id: "ev-3",
        label: "after the fix · retest",
        tone: "ok",
        request: [
          "GET /api/v1/orders/1043 HTTP/1.1",
          "Host: checkout.meridian.shop",
          "Authorization: Bearer eyJhbGciOi…·B",
        ],
        response: [
          "HTTP/1.1 403 Forbidden",
          "",
          `{ "error": "tenant_scope_denied" }`,
        ],
        note: "The same call, after PR #512 — the replay fails, so the finding closed. Until the refactor reverted the check.",
      },
    ],
    code: {
      file: "src/api/orders.ts",
      line: 41,
      before: "const order = await db.order.findUnique({ where: { id } })",
      after:
        "const order = await db.order.findFirst({ where: { id, orgId: session.orgId } })",
      introducedIn: "PR #482 — relax order lookup · 71 days ago",
      fixedIn: "PR #512 — scope the query by orgId",
    },
    remediation: [
      "Scope every object lookup to the caller's tenant — orgId belongs in the where clause, not in a code review checklist.",
      "Reject instead of returning null when the object exists but belongs to another tenant — a 403, not a 404.",
      "Add the ownership predicate to the test that every order route must satisfy; the retest replays it after the merge.",
    ],
    history: [
      { date: "68d ago", event: "First reproduced by run 041 — logged with proof", tone: "new" },
      { date: "Nov 11", event: "Fixed by PR #512 — retest passed, finding closed", tone: "ok" },
      { date: "21d ago", event: "Came back: a refactor reverted the orgId check — reopened by the run, cited to the commit", tone: "err" },
      { date: "now", event: "Open — fix awaited, retest armed", tone: "warn" },
    ],
  },
  {
    id: "F-002",
    title: "Permissive policy on the exports bucket",
    endpoint: "s3://meridian-exports",
    component: "cloud · data platform",
    severity: "critical",
    cvss: "9.1",
    cvssVector: "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N",
    cwe: "CWE-732",
    status: "open",
    firstSeen: "run 052 · 34 days ago",
    summary:
      "The exports bucket allowed public read on objects written by the reporting job — a chunked URL would have exposed tenant export files.",
    impact:
      "Tenant export files (invoices, reconciliations) readable by anyone holding the object path.",
    reach: "Any network position — the policy was public-read, no credentials required.",
    reachChain: [
      { k: "the door", v: "public-read policy on meridian-exports" },
      { k: "the key", v: "an object path — chunks are sequential" },
      { k: "the reach", v: "every tenant's export files" },
      { k: "the close", v: "the retest — armed, fix awaited" },
    ],
    repro: [
      "Resolve the exports bucket policy through the read-only cloud role.",
      "Construct the object path of a recent export from the reporting job's naming scheme.",
      "The object is served without credentials — the policy, not the app, is the flaw.",
    ],
    replayCmd: `aws s3api get-object \\
  --bucket meridian-exports --key 2026/10/tenant-a/invoices.csv -`,
    evidence: [
      {
        id: "ev-1",
        label: "policy as attached",
        tone: "err",
        request: [
          "GET /meridian-exports/2026/10/tenant-a/invoices.csv",
          "Host: s3.amazonaws.com",
          "(no Authorization header)",
        ],
        response: [
          "HTTP/1.1 200 OK",
          "",
          `invoice_id,tenant,total`,
          `INV-1043,tenant-a,64.10`,
        ],
        note: "Served with no credentials — the policy was public-read.",
      },
      {
        id: "ev-2",
        label: "second tenant · same policy",
        tone: "err",
        request: [
          "GET /meridian-exports/2026/11/tenant-b/reconciliation.csv",
          "Host: s3.amazonaws.com",
          "(no Authorization header)",
        ],
        response: [
          "HTTP/1.1 200 OK",
          "",
          `recon_id,tenant,entries`,
          `REC-2210,tenant-b,44`,
        ],
        note: "A different tenant's export, served the same way — the policy, not one bad object. Fix awaited; the retest is armed for the day it lands.",
      },
    ],
    code: {
      file: "infra/policies/exports.json",
      line: 12,
      before: `"Effect": "Allow", "Principal": "*"`,
      after: `"Effect": "Allow", "Principal": { "AWS": "arn:…:reporting-job" }`,
      introducedIn: "bucket policy, reviewed 2 quarters ago",
      fixedIn: "fix drafted — policy scoping to the reporting job, awaiting the change window",
    },
    remediation: [
      "Scope the bucket policy to the reporting job's role — public-read on tenant data is never the default.",
      "Move exports behind time-signed URLs issued by the app, so reachability expires.",
      "Add a policy lint to the deploy: any Principal:* on a data bucket stops the pipeline.",
    ],
    history: [
      { date: "34d ago", event: "Found by the cloud path walk on run 052 — proof on file, reported critical 9.1", tone: "new" },
      { date: "33d ago", event: "Routed to the cloud owners — policy scoping drafted, retest armed", tone: "warn" },
      { date: "now", event: "Open — fix awaited, retest armed", tone: "warn" },
    ],
  },
  {
    id: "F-003",
    title: "Tenant boundary missing on invoice download",
    endpoint: "/api/v1/invoices/:id.pdf",
    component: "billing",
    severity: "high",
    cvss: "7.4",
    cvssVector: "AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N",
    cwe: "CWE-284",
    status: "fixed",
    firstSeen: "run 041 · 61 days ago",
    summary:
      "The invoice PDF endpoint checked the session but not the tenant — the same missing-ownership class as F-001, in the billing service.",
    impact: "Any tenant could download any other tenant's invoice PDFs by number.",
    reach: "Any authenticated session of any tenant — the invoice id is sequential.",
    reachChain: [
      { k: "the door", v: "GET /api/v1/invoices/:id.pdf — no tenant scoping" },
      { k: "the key", v: "any registered account, sequential ids" },
      { k: "the reach", v: "every tenant's invoices" },
      { k: "the close", v: "PR #491 · retest passed" },
    ],
    repro: [
      "Sign in as a normal user of tenant A.",
      "Request an invoice PDF belonging to tenant B by number.",
      "The PDF streams back — the ownership check is missing in billing.",
    ],
    replayCmd: `curl -H "Authorization: Bearer $TENANT_A" -o inv.pdf \\
  https://api.meridian.shop/api/v1/invoices/INV-2291.pdf`,
    evidence: [
      {
        id: "ev-1",
        label: "session A · not the owner",
        tone: "err",
        request: [
          "GET /api/v1/invoices/INV-2291.pdf HTTP/1.1",
          "Host: api.meridian.shop",
          "Authorization: Bearer eyJhbGciOi…·A",
        ],
        response: [
          "HTTP/1.1 200 OK",
          "Content-Type: application/pdf",
          "",
          "%PDF-1.7 · tenant-b · invoice INV-2291",
        ],
        note: "Tenant A downloads tenant B's invoice — the finding, on record.",
      },
      {
        id: "ev-2",
        label: "after the fix · retest",
        tone: "ok",
        request: [
          "GET /api/v1/invoices/INV-2291.pdf HTTP/1.1",
          "Host: api.meridian.shop",
          "Authorization: Bearer eyJhbGciOi…·A",
        ],
        response: ["HTTP/1.1 403 Forbidden", "", `{ "error": "tenant_scope_denied" }`],
        note: "After PR #491 the replay fails — closed and staying closed since.",
      },
    ],
    code: {
      file: "services/billing/src/routes/invoices.ts",
      line: 27,
      before: "const pdf = await billing.render(req.params.id)",
      after: "const pdf = await billing.render(req.params.id, session.orgId)",
      introducedIn: "billing v2 migration · last quarter",
      fixedIn: "PR #491 — scope invoice render to the session tenant",
    },
    remediation: [
      "Pass the caller's tenant into the render call — ownership is not a rendering concern.",
      "Share the tenant-scope predicate with checkout (F-001) so the class is fixed once, not per route.",
      "The retest replays both services; the class, not just the route, is what closes.",
    ],
    history: [
      { date: "61d ago", event: "Found on run 041 — the second member of the F-001 class", tone: "new" },
      { date: "48d ago", event: "Fixed by PR #491 — retest passed, closed", tone: "ok" },
    ],
  },
  {
    id: "F-004",
    title: "No rate limit on the sign-in endpoint",
    endpoint: "/api/v1/auth/login",
    component: "identity",
    severity: "medium",
    cvss: "6.5",
    cvssVector: "AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N",
    cwe: "CWE-307",
    status: "fixed",
    firstSeen: "run 041 · 66 days ago",
    summary:
      "The sign-in endpoint accepted unlimited attempts per session and per address — credential stuffing at line rate, no lockout on the account side.",
    impact: "Offline-scale credential stuffing against any account, undetected by the app.",
    reach: "Any network position — the endpoint is unauthenticated by design.",
    reachChain: [
      { k: "the door", v: "POST /api/v1/auth/login — unlimited attempts" },
      { k: "the key", v: "any credential list, line rate" },
      { k: "the reach", v: "any account whose password is on a list" },
      { k: "the close", v: "limiter merged · retest passed" },
    ],
    repro: [
      "Drive 500 sign-in attempts against one address with rotated candidate passwords.",
      "No throttle engages — every attempt is evaluated, none are challenged.",
      "The harness stops at the ceiling; the ceiling, not the app, ends the run.",
    ],
    replayCmd: `for i in $(seq 1 500); do \\
  curl -s -o /dev/null -w "%{http_code}\\n" \\
    -d "user=ada&pass=guess$i" https://api.meridian.shop/api/v1/auth/login; done`,
    evidence: [
      {
        id: "ev-1",
        label: "attempt 001",
        tone: "ok",
        request: [
          "POST /api/v1/auth/login HTTP/1.1",
          "Host: api.meridian.shop",
          "Content-Type: application/json",
          "",
          `{ "user": "ada", "pass": "guess0001" }`,
        ],
        response: ["HTTP/1.1 401 Unauthorized", "", `{ "error": "bad_credentials" }`],
        note: "First attempt — evaluated normally.",
      },
      {
        id: "ev-2",
        label: "attempt 500",
        tone: "err",
        request: [
          "POST /api/v1/auth/login HTTP/1.1",
          "Host: api.meridian.shop",
          "Content-Type: application/json",
          "",
          `{ "user": "ada", "pass": "guess0500" }`,
        ],
        response: ["HTTP/1.1 401 Unauthorized", "", `{ "error": "bad_credentials" }`],
        note: "Attempt 500 — identical handling. No throttle ever engaged: the finding.",
      },
      {
        id: "ev-3",
        label: "after the fix · retest",
        tone: "ok",
        request: [
          "POST /api/v1/auth/login HTTP/1.1",
          "Host: api.meridian.shop",
          "Content-Type: application/json",
          "",
          `{ "user": "ada", "pass": "guess0021" }`,
        ],
        response: [
          "HTTP/1.1 429 Too Many Requests",
          "Retry-After: 300",
          "",
          `{ "error": "throttled" }`,
        ],
        note: "After the limiter: the 21st attempt in the window is refused — replay fails, closed.",
      },
    ],
    code: {
      file: "services/identity/src/routes/auth.ts",
      line: 18,
      before: "router.post('/login', async (req, res) => { … })",
      after:
        "router.post('/login', limiter(20, '5m'), async (req, res) => { … })",
      introducedIn: "identity service, first deploy",
      fixedIn: "PR #495 — sliding-window limiter on auth routes",
    },
    remediation: [
      "Throttle per address and per account handle — the pair, not either alone.",
      "Back off exponentially inside the window; never tell the caller how close they are.",
      "The retest replays the 500-attempt burst after every identity change.",
    ],
    history: [
      { date: "66d ago", event: "Found on run 041 during the auth flow walk", tone: "new" },
      { date: "37d ago", event: "Limiter merged (PR #495) — retest passed, closed", tone: "ok" },
    ],
  },
  {
    id: "F-005",
    title: "Verbose error responses leak stack traces",
    endpoint: "api.meridian.shop — 5xx responses",
    component: "checkout-web",
    severity: "low",
    cvss: "3.1",
    cvssVector: "AV:N/AC:H/PR:L/UI:N/S:U/C:L/I:N/A:N",
    cwe: "CWE-209",
    status: "fixed",
    firstSeen: "run 041 · 63 days ago",
    summary:
      "Uncaught exceptions returned a stack trace with framework versions and file paths — recon material, handed over for free.",
    impact: "Internal file layout, dependency versions and one internal hostname disclosed on error.",
    reach: "Any visitor — the trace was returned on the error path.",
    reachChain: [
      { k: "the door", v: "uncaught exception → 500 with a stack" },
      { k: "the key", v: "a malformed request any visitor can craft" },
      { k: "the reach", v: "layout, versions, one internal hostname" },
      { k: "the close", v: "error envelope merged · retest passed" },
    ],
    repro: [
      "Send a malformed payload that trips a parser exception on a public route.",
      "The response carries the stack — file paths, versions, an internal hostname.",
      "Record the response; the finding cites the exact trace, minus nothing.",
    ],
    replayCmd: `curl -s https://api.meridian.shop/api/v1/cart \\
  -H 'Content-Type: application/json' -d '{ bad'`,
    evidence: [
      {
        id: "ev-1",
        label: "malformed payload",
        tone: "err",
        request: [
          "POST /api/v1/cart HTTP/1.1",
          "Host: api.meridian.shop",
          "Content-Type: application/json",
          "",
          `{ bad`,
        ],
        response: [
          "HTTP/1.1 500 Internal Server Error",
          "",
          "SyntaxError: Unexpected token b in JSON",
          "  at parse (node:internal/…/20.11.0)",
          "  at src/routes/cart.ts:88 …",
        ],
        note: "The stack came back in the body — recon material, on a plate.",
      },
      {
        id: "ev-2",
        label: "after the fix · retest",
        tone: "ok",
        request: [
          "POST /api/v1/cart HTTP/1.1",
          "Host: api.meridian.shop",
          "Content-Type: application/json",
          "",
          `{ bad`,
        ],
        response: [
          "HTTP/1.1 400 Bad Request",
          "",
          `{ "error": "malformed_request", "trace": "c4f1" }`,
        ],
        note: "After the error envelope: a code the caller can use, a trace id for us — nothing else.",
      },
    ],
    code: {
      file: "src/middleware/errors.ts",
      line: 9,
      before: "res.status(500).json({ error: String(err), stack: err.stack })",
      after: "res.status(err.status ?? 500).json({ error: err.code, trace: id() })",
      introducedIn: "first deploy of the error middleware",
      fixedIn: "PR #496 — error envelope, trace ids, no stacks",
    },
    remediation: [
      "Return an envelope with a code and a trace id — the stack goes to the log, never the wire.",
      "Test the error paths like features: the retest replays the malformed payload on every release.",
      "The trace id is the correlation: support can look it up, attackers cannot.",
    ],
    history: [
      { date: "63d ago", event: "Found on run 041 — cited the exact trace", tone: "new" },
      { date: "30d ago", event: "Error envelope merged (PR #496) — retest passed, closed", tone: "ok" },
    ],
  },
];

/* ---------------------------------------------------- dropped candidates -- */

export const DROPPED = [
  {
    id: "C-017",
    title: "SSRF candidate in the webhook processor",
    why: "Reported by a candidate run — did not reproduce from a clean session. The egress filter held. Dropped, never reported.",
    when: "run 044",
  },
  {
    id: "C-021",
    title: "GraphQL introspection on api.meridian.shop",
    why: "Enabled on staging only. Out of production scope by the engagement's own rules — dropped with the scope citation attached.",
    when: "run 047",
  },
] as const;

/* --------------------------------------------------- the engagement feed -- */

/* The how-it-works console scrubs through the engagement's life. One row per
   scrub state; the console derives everything else from these. */

export type DayState = {
  label: string;
  days: string;
  requests: string;
  endpoints: string;
  agents: { name: string; role: string; state: "done" | "active" | "queued" }[];
  feed: string[];
  findings: { id: string; state: string; tone: "new" | "warn" | "ok" | "err" | "dim" }[];
  fixed: number;
  retests: string;
  note: string;
};

export const DAYS: DayState[] = [
  {
    label: "Day 01",
    days: "connect + map",
    requests: "38,112",
    endpoints: "214",
    agents: [
      { name: "recon", role: "walks the surface like a curious user", state: "done" },
      { name: "crawler", role: "enumerates every reachable route", state: "done" },
      { name: "fuzzer", role: "probes within the written scope", state: "active" },
      { name: "verifier", role: "replays every candidate from a clean session", state: "queued" },
    ],
    feed: [
      "harch connect — ownership verified, scope on file",
      "walking flows: register · sign-in · checkout · order history",
      "surface mapped — 214 endpoints · 04 flows · 04 repos",
      "fuzzer probing within rate ceiling 60/min",
    ],
    findings: [
      { id: "F-001", state: "candidate — under test", tone: "new" },
      { id: "F-004", state: "candidate — under test", tone: "new" },
      { id: "F-005", state: "candidate — under test", tone: "new" },
    ],
    fixed: 0,
    retests: "0 run",
    note: "Nothing is reported yet — candidates only. The queue starts empty on purpose.",
  },
  {
    label: "Day 03",
    days: "first proofs land",
    requests: "51,409",
    endpoints: "214",
    agents: [
      { name: "recon", role: "walks the surface like a curious user", state: "done" },
      { name: "crawler", role: "enumerates every reachable route", state: "done" },
      { name: "fuzzer", role: "probes within the written scope", state: "active" },
      { name: "verifier", role: "replays every candidate from a clean session", state: "active" },
    ],
    feed: [
      "candidate F-001 reproduced twice — tenant B read tenant A's order",
      "proof recorded: 4 requests, on file and replayable",
      "candidate C-017 (webhook SSRF) failed clean replay — dropped",
      "F-001 verified: high · CVSS 8.2 · routed to checkout owners",
    ],
    findings: [
      { id: "F-001", state: "verified — high · proof on file", tone: "err" },
      { id: "F-004", state: "verified — medium · proof on file", tone: "warn" },
      { id: "F-005", state: "verified — low · proof on file", tone: "new" },
    ],
    fixed: 0,
    retests: "0 run",
    note: "Two candidates never replayed and were dropped. Three findings are now objects with evidence.",
  },
  {
    label: "Day 12",
    days: "fixes arrive",
    requests: "96,744",
    endpoints: "214",
    agents: [
      { name: "recon", role: "walks the surface like a curious user", state: "done" },
      { name: "crawler", role: "enumerates every reachable route", state: "done" },
      { name: "fuzzer", role: "probes within the written scope", state: "active" },
      { name: "verifier", role: "replays every candidate from a clean session", state: "active" },
    ],
    feed: [
      "PR #491 (billing) merged — invoice render scoped to tenant",
      "retest armed: replay F-003 proof after merge",
      "retest passed — F-003 closed by the machine, not a word",
      "F-004 limiter merged (PR #495) — retest queued",
    ],
    findings: [
      { id: "F-001", state: "assigned — fix drafting", tone: "err" },
      { id: "F-003", state: "fixed — retest passed", tone: "ok" },
      { id: "F-004", state: "fix merged — retest queued", tone: "warn" },
      { id: "F-005", state: "verified — low · proof on file", tone: "new" },
    ],
    fixed: 1,
    retests: "1 run · 1 passed",
    note: "The ledger now has custody: each closed finding cites its retest, each open one its owner.",
  },
  {
    label: "Day 21",
    days: "the queue drains",
    requests: "131,905",
    endpoints: "214",
    agents: [
      { name: "recon", role: "walks the surface like a curious user", state: "done" },
      { name: "crawler", role: "enumerates every reachable route", state: "done" },
      { name: "fuzzer", role: "probes within the written scope", state: "active" },
      { name: "verifier", role: "replays every candidate from a clean session", state: "active" },
    ],
    feed: [
      "PR #512 merged — order lookup scoped by orgId",
      "retest passed — F-001 closed · 4 of 4 findings resolved",
      "nightly run begins: full surface, same rules",
      "coverage steady — 214 endpoints, 0 scope drift",
    ],
    findings: [
      { id: "F-001", state: "fixed — retest passed", tone: "ok" },
      { id: "F-003", state: "fixed — retest passed", tone: "ok" },
      { id: "F-004", state: "fixed — retest passed", tone: "ok" },
      { id: "F-005", state: "fixed — retest passed", tone: "ok" },
    ],
    fixed: 4,
    retests: "4 run · 4 passed",
    note: "Every reported finding closed by a failed replay. This is what the queue looks like when it drains.",
  },
  {
    label: "Day 68",
    days: "today — the run keeps watch",
    requests: "484,233",
    endpoints: "214",
    agents: [
      { name: "recon", role: "walks the surface like a curious user", state: "done" },
      { name: "crawler", role: "enumerates every reachable route", state: "done" },
      { name: "fuzzer", role: "probes within the written scope", state: "active" },
      { name: "verifier", role: "replays every candidate from a clean session", state: "active" },
    ],
    feed: [
      "run 061: full sweep — 214 endpoints, 0 scope drift",
      "replay F-001 proof — 200 OK where 403 held · 21d open",
      "exports bucket — public read persists · 34d open",
      "02 open, both cited to owners — retests armed",
      "nightly watch continues — same rules, same ceiling",
    ],
    findings: [
      { id: "F-001", state: "open — came back, fix awaited", tone: "err" },
      { id: "F-002", state: "open — critical · 9.1, fix awaited", tone: "err" },
      { id: "F-003", state: "fixed — retest passed", tone: "ok" },
      { id: "F-004", state: "fixed — retest passed", tone: "ok" },
      { id: "F-005", state: "fixed — retest passed", tone: "ok" },
    ],
    fixed: 3,
    retests: "12 run · 11 passed",
    note: "Closed by the machine, reopened by reality. A finding stays shut only while the replay keeps failing.",
  },
];

/* ------------------------------------------------------------ helpers -- */

export const SEVERITY_ORDER: Severity[] = ["critical", "high", "medium", "low"];

export function severityLabel(s: Severity): string {
  return s === "critical" ? "critical" : s === "high" ? "high" : s === "medium" ? "medium" : "low";
}

export function findingById(id: string): Finding | undefined {
  return FINDINGS.find((f) => f.id === id);
}

/* ============================================================================
   Chantier 146 — the run record. Run 041's own operational log: what the
   agents discovered, what they tested and dropped, how F-001 was investigated
   and filed, what the customer received. Same source as every other surface;
   day stamps follow the engagement console (Day 01 = 68 days ago) and the
   findings' firstSeen values, so nothing here can contradict the canon.
   ========================================================================== */

/* ---------------------------------------------------------- the run head -- */

export const RUN_RECORD = {
  id: "run 041",
  engagement: "HR-041",
  target: "Meridian Commerce",
  state: "complete — handed to the nightly watch",
  requests: "484,233",
  duration: "68 days on watch",
  /* the named pair from the hero console + the four harness roles from the
     engagement console — one roster, two grammars */
  operators: [
    { name: "kestrel", role: "flow walker — registers, signs in, walks the real flows" },
    { name: "azim", role: "prober — tampers inputs within the written scope" },
  ],
  roles: [
    { name: "recon", role: "walks the surface like a curious user" },
    { name: "crawler", role: "enumerates every reachable route" },
    { name: "fuzzer", role: "probes within the written scope" },
    { name: "verifier", role: "replays every candidate from a clean session" },
  ],
  candidates: { tested: "07", reported: "05", dropped: "02" },
} as const;

/* --------------------------------------------------- the operation log -- */
/* The run's phases, day-stamped to the canon: day 01 = 68 days ago. F-003
   first seen day 08 (61d ago), F-004 day 03 (66d), F-005 day 06 (63d),
   C-017 dropped day 03 (per the console feed), F-001's fix landed (PR #512,
   Nov 11) and the retest passed day 21. */

export type RunLogPhase = "MAP" | "PROBE" | "PROVE" | "CHAIN" | "FILE" | "RETEST";

export const RUN_LOG: { stamp: string; phase: RunLogPhase; text: string; tone?: "err" | "acid" | "dim" }[] = [
  { stamp: "d01 · 00:12", phase: "MAP", text: "scope confirmed — checkout.meridian.shop · prod · written scope on file" },
  { stamp: "d01 · 00:48", phase: "MAP", text: "flows walked — register · sign-in · checkout · order history" },
  { stamp: "d01 · 02:10", phase: "MAP", text: "surface — 214 endpoints · 04 flows · 04 repos · 03 cloud, read-only" },
  { stamp: "d01 · 04:02", phase: "PROBE", text: "GET orders/1043 · session A → 200 · owner" },
  { stamp: "d01 · 04:19", phase: "PROBE", text: "GET orders/1043 · session B → 200 · not the owner — anomaly", tone: "err" },
  { stamp: "d01 · 04:20", phase: "PROVE", text: "hypothesis — authenticated, not tenant-scoped · test: two sessions, same object" },
  { stamp: "d03 · 00:31", phase: "PROBE", text: "auth/login ×500 attempts → no throttle engages · candidate F-004" },
  { stamp: "d03 · 00:55", phase: "PROBE", text: "webhook egress probe → candidate C-017" },
  { stamp: "d03 · 01:12", phase: "PROVE", text: "C-017 clean replay ×2 → failed · dropped, never reported", tone: "dim" },
  { stamp: "d03 · 01:18", phase: "PROVE", text: "F-001 two-session replay ×2 → reproduced · 4 requests recorded", tone: "acid" },
  { stamp: "d03 · 01:18", phase: "FILE", text: "F-001 filed — IDOR orders/:id · high 8.2 · CWE-284 · proof on file", tone: "acid" },
  { stamp: "d06 · 00:22", phase: "PROBE", text: "POST cart, malformed body → stack trace in response · candidate F-005" },
  { stamp: "d08 · 00:36", phase: "PROBE", text: "GET invoices/INV-2291.pdf · tenant A session → tenant B's invoice · candidate F-003", tone: "err" },
  { stamp: "d08 · 00:52", phase: "PROVE", text: "F-003 clean replay ×2 → reproduced · same class as F-001, billing" },
  { stamp: "d08 · 00:58", phase: "FILE", text: "F-003 filed — high 7.4 · own evidence pairs" },
  { stamp: "d08 · 01:04", phase: "FILE", text: "F-004 filed — medium 6.5 · F-005 filed — low 3.1" },
  { stamp: "d08 · 01:07", phase: "CHAIN", text: "any registered session → any tenant's orders → names · addresses · payment refs" },
  { stamp: "d08 · 01:07", phase: "CHAIN", text: ":id sequential · invoices sequential · reach iterates" },
  { stamp: "d12 · 00:00", phase: "FILE", text: "report object delivered — 05 findings · 01 class named · coverage stated", tone: "acid" },
  { stamp: "d12 · 00:03", phase: "RETEST", text: "PR #491 merged → F-003 replay → 403 · closed by the machine" },
  { stamp: "d21 · 00:00", phase: "RETEST", text: "PR #512 merged → F-001 replay → 403 · closed · 4 of 4 resolved" },
  { stamp: "d21 · 00:00", phase: "MAP", text: "nightly watch begins — full surface · same rules · ceiling 60/min" },
];

/* ------------------------------------------------ the dropped candidates -- */
/* the honesty layer: what was tested and not reported, and why — the two
   entries carry DROPPED's text verbatim, with their run stamps */

export const CANDIDATE_LEDGER = [
  {
    id: "C-017",
    title: "SSRF candidate in the webhook processor",
    verdict: "dropped",
    why: "Reported by a candidate run — did not reproduce from a clean session. The egress filter held. Dropped, never reported.",
    when: "run 044 · day 03",
  },
  {
    id: "C-021",
    title: "GraphQL introspection on api.meridian.shop",
    verdict: "dropped",
    why: "Enabled on staging only. Out of production scope by the engagement's own rules — dropped with the scope citation attached.",
    when: "run 047 · surface check",
  },
] as const;

/* ------------------------------------------------- the F-001 genesis log -- */
/* the investigation as it read: from the walk to the filing — every step
   checks against the canon (the evidence pairs, the origin line, the PRs) */

export const INVESTIGATION: { k: string; title: string; body: string }[] = [
  {
    k: "the walk",
    title: "A curious user, nothing more",
    body: "The agent registers as a normal user of tenant A, signs in, and walks the order-history flow like a customer would — every route it can reach, nothing it can't.",
  },
  {
    k: "the anomaly",
    title: "A 200 where a 403 belongs",
    body: "GET /api/v1/orders/1043 with session B — a tenant-B session — returns 200 with tenant A's order. The order endpoint serves an object it should never have shown. That single response is where the investigation starts.",
  },
  {
    k: "the hypothesis",
    title: "Authenticated, but not scoped",
    body: "The endpoint checks the session but never the tenant: the lookup is authenticated, not object-scoped. One experiment decides it — the same request, two sessions.",
  },
  {
    k: "the experiment",
    title: "The same order, two sessions",
    body: "Session A — the owner — reads order 1043. Session B — another tenant entirely — reads the same order. Both come back 200 with the same body. Not intermittent. Structural.",
  },
  {
    k: "the clean replay",
    title: "Reproduced from clean sessions, twice",
    body: "The probe replays from fresh sessions with no state contamination — reproduced twice, four requests recorded. Candidates that don't reproduce from a clean session are dropped; this one did, so it earned a file.",
  },
  {
    k: "the reach",
    title: "What the door opens onto",
    body: "The :id iterates — every tenant's order history is reachable: customer names, delivery addresses, payment references. Impact is written in plain words, severity marked honestly: high, 8.2.",
  },
  {
    k: "the origin",
    title: "The exact line that opened it",
    body: "The code correlation points at src/api/orders.ts:41 — a query with no orgId, introduced by PR #482, 71 days ago. The finding names the line, the change that introduced it, and the shape of the fix.",
  },
  {
    k: "the filing",
    title: "One object, complete",
    body: "F-001 is filed: high 8.2 · CWE-284 — evidence pairs on record, a replay command, a scoped fix, and a retest plan that will close it only when the proof stops working. The customer's queue receives an object, not a paragraph.",
  },
];

/* ----------------------------------------------------- the run ledger -- */
/* the engagement's named runs — the milestones the canon already carries */

export const RUN_LEDGER = [
  {
    id: "run 041",
    role: "the first sweep",
    when: "68 days ago",
    event: "the map, the first candidates, F-001 investigated and filed — with F-003, F-004, F-005 in the days that follow",
    state: "complete" as const,
  },
  {
    id: "run 044",
    role: "candidate sweep",
    when: "day 03",
    event: "C-017 (webhook SSRF) tested — did not reproduce from a clean session, dropped, never reported",
    state: "complete" as const,
  },
  {
    id: "run 047",
    role: "surface check",
    when: "—",
    event: "C-021 (GraphQL introspection) — staging-only, out of written scope, dropped with the citation attached",
    state: "complete" as const,
  },
  {
    id: "run 052",
    role: "cloud path walk",
    when: "34 days ago",
    event: "F-002 filed — public-read policy on the exports bucket, critical 9.1 · fix awaited, retest armed",
    state: "watching" as const,
  },
  {
    id: "run 061",
    role: "the nightly",
    when: "today · 06:00",
    event: "full sweep — 214 endpoints, 0 scope drift · F-001's replay still opens (came back, 21d) · F-002 still open",
    state: "watching" as const,
  },
];

/* ============================================================================
   Chantier 147 — the customer's side of the record. The desk's objects: the
   written scope, the boundary attestation, the live follow, the review queue,
   the evidence package, the retest flow. Derivation ledger — every value below
   maps to a fact that already exists in this file or on /security:

   · targets / surface / ceiling / nightly 06:00 — ENGAGEMENT, RUN_LOG, DAYS
   · staging exclusion — C-021 ("out of production scope by the engagement's
     own rules — dropped with the scope citation attached")
   · egress filter held — C-017 ("The egress filter held")
   · 484,233 requests · 0 scope drift · ceiling enforced — RUN_RECORD, Day 68
   · 12 retests, 11 passed — Day 68 console stamp
   · read-only cloud role — the map card ("read-only role — write access never
     requested") + /security
   · artifacts: engagement + 30 days, secrets never persisted — /security's
     data handling ledger (chantier 146)
   · scope on file before the first request — Day 01 feed ("harch connect —
     ownership verified, scope on file")
   · pilot engagements founder-signed — /security's paperwork note (146)
   · F-001 timeline — F-001.history verbatim
   · F-002 routing/retest state — F-002.history verbatim
   · owners: F-001 "routed to checkout owners" (Day 03 feed), F-002 "routed to
     the cloud owners" (F-002 history), F-003/4/5 — their component fields
   · counts (12 evidence pairs, 05 origin lines…) — structural counts of
     FINDINGS/DROPPED above, verifiable by counting
   ========================================================================== */

/* -------------------------------------------------- the written scope -- */

export const SCOPE = {
  engagement: "HR-041",
  targets: ["checkout.meridian.shop", "api.meridian.shop"],
  targetNote: "production — the estate as deployed, not as documented",
  surface: {
    endpoints: "214 reachable routes, walked and enumerated",
    flows: "04 — register · sign-in · checkout · order history",
    repos: "04 — read access, code correlated by file and line",
    cloud: "03 accounts — read-only role; write access never requested",
  },
  ceiling: "60 requests/min — enforced by the harness, not by goodwill",
  exclusions: [
    "staging — out of production scope by the engagement's own rules (the boundary that stopped C-021)",
    "no destructive actions — the machine reads, it does not break",
    "no denial of service — the ceiling stops the run before the app feels it",
  ],
  window: "the nightly sweep at 06:00 — same rules as the first run, every night",
  killSwitch: "customer-side, one action, recorded in the engagement record — every use lands in the log",
  handling: "secrets flagged in place, never persisted · run artifacts live engagement + 30 days, then deleted",
  authorization: {
    what: "scope on file before the first request — harch connect verified ownership first (day 01's own feed line)",
    signed: "both sides before any request: the customer's security lead and the founder — pilot engagements are founder-signed",
    changes: "in writing only — the one scope event on record is the staging boundary that stopped C-021",
  },
} as const;

/* the scope builder's elements — each consequence states what the canon's own
   record shows the element was worth. Toggle text only; nothing is stored. */

export const SCOPE_ELEMENTS = [
  {
    id: "targets",
    label: "the two production targets",
    note: "checkout.meridian.shop · api.meridian.shop",
    consequence:
      "214 endpoints, 04 flows — unreachable. No map, no probes, no findings: the desk closes. Scope is the engagement.",
  },
  {
    id: "repos",
    label: "the four repos, read access",
    note: "code correlated to findings by file and line",
    consequence:
      "F-001's origin line — src/api/orders.ts:41, PR #482 — goes unnamed. Findings arrive without the line that opened them, and fixes get slower.",
  },
  {
    id: "cloud",
    label: "the three cloud accounts, read-only role",
    note: "write access never requested",
    consequence:
      "F-002 stays undiscovered — critical 9.1, the exports bucket, was found on the cloud path walk (run 052). Read-only still found it.",
  },
  {
    id: "ceiling",
    label: "the rate ceiling, 60/min",
    note: "enforced by the harness — the ceiling stops the run, not a debate",
    consequence:
      "Without a ceiling the operation becomes a load test. 60/min is what keeps this a security test: the F-004 burst stopped at 500 attempts because the harness stops, not the app.",
  },
  {
    id: "staging",
    label: "the staging exclusion",
    note: "out of production scope by the engagement's own rules",
    consequence:
      "The boundary that stopped C-021 disappears — the GraphQL introspection candidate would have been tested. Scope gets wider, not safer; the drift goes on the record.",
  },
  {
    id: "readonly",
    label: "no destructive actions",
    note: "the machine reads, it does not break",
    consequence:
      "Write access is never requested — and never was: every finding on this desk cites what was read, never what was broken. This toggle is why the evidence pairs are pairs of reads.",
  },
  {
    id: "window",
    label: "the nightly window, 06:00",
    note: "same rules as the first run, every night",
    consequence:
      "No window means the watch runs whenever it likes. The nightly at 06:00 is the cadence the customer plans around — and the moment F-001's regression was caught.",
  },
] as const;

/* ----------------------------------------------- the boundary record -- */

export const ATTESTATION = {
  engagement: "HR-041",
  requests: "484,233",
  scopeDrift: "0",
  ceiling: "60/min — enforced on every run, from the first sweep to the nightly",
  boundaryEvents: [
    {
      id: "C-017",
      event: "the egress filter held",
      text: "The webhook SSRF candidate probed an egress path — the filter held, the candidate never reproduced from a clean session, and it was dropped, never reported.",
    },
    {
      id: "C-021",
      event: "the scope check stopped it",
      text: "GraphQL introspection was enabled on staging only — out of written scope, dropped with the scope citation attached. The boundary did its work silently.",
    },
  ],
  letter: {
    who: "Meridian Commerce (the commissioning organization)",
    provider: "Harch Security — the testing provider",
    scope: "checkout.meridian.shop and api.meridian.shop, as deployed in production; four source repositories read-only; three cloud accounts through a read-only role",
    dates: "the engagement opened 68 days ago; the nightly watch runs as of this record",
    method: "autonomous black-box operation against the written scope, held to the proof standard v0.1 (reproduced from clean sessions, twice, evidence recorded) — the standard published at the lab",
    outcome: "05 findings reported — 01 critical, 02 high, 01 medium, 01 low; 03 closed by retest; 02 open with fixes awaited and retests armed; 12 retests run, 11 passed",
    limitations: "the assessment is time-bound and scope-bound; it is not a certification and implies no absence of further vulnerabilities",
    signature: "signed — the founder (pilot engagements are founder-signed) · illustrative: Meridian is a fictional target",
  },
} as const;

/* -------------------------------------------------- the live follow -- */
/* run 061's own lines — the Day-68 console feed verbatim, plus its ledger row */

export const FOLLOW = {
  run: "run 061",
  role: "the nightly",
  stamp: "today · 06:00",
  state: "watching",
  lines: [
    "run 061: full sweep — 214 endpoints, 0 scope drift",
    "replay F-001 proof — 200 OK where 403 held · 21d open",
    "exports bucket — public read persists · 34d open",
    "02 open, both cited to owners — retests armed",
    "nightly watch continues — same rules, same ceiling",
  ],
} as const;

/* -------------------------------------------------- the review queue -- */
/* the five findings as the customer's queue: review states and owners, each
   derived from the finding's own history lines */

export type ReviewRow = {
  id: string;
  owner: string;
  reviewState: string;
  tone: "err" | "warn" | "ok";
};

export const REVIEW_QUEUE: ReviewRow[] = [
  {
    id: "F-002",
    owner: "cloud · data platform",
    reviewState: "reported — routed to the cloud owners, fix awaited, retest armed",
    tone: "err",
  },
  {
    id: "F-001",
    owner: "checkout-web",
    reviewState: "came back — reopened by the nightly, cited to the commit",
    tone: "err",
  },
  {
    id: "F-003",
    owner: "billing",
    reviewState: "closed by retest — PR #491, the replay fails",
    tone: "ok",
  },
  {
    id: "F-004",
    owner: "identity",
    reviewState: "closed by retest — PR #495, the replay fails",
    tone: "ok",
  },
  {
    id: "F-005",
    owner: "checkout-web",
    reviewState: "closed by retest — PR #496, the replay fails",
    tone: "ok",
  },
];

/* ------------------------------------------------- the retest flow -- */

export const RETEST_FLOW = [
  {
    k: "armed",
    title: "The retest is armed the day the finding files",
    body: "Not requested afterwards — standing. Every filed finding carries its own retest plan from the moment it lands in the queue. F-002's was armed the day after the proof, while the fix was still being drafted.",
  },
  {
    k: "the fix lands",
    title: "The fix is the trigger",
    body: "The merge, the policy change, the change window — whatever closes the finding on the customer's side is what wakes the replay. No human decides to recheck; the event does.",
  },
  {
    k: "the replay runs",
    title: "The proof is replayed, exactly as filed",
    body: "The same requests, from a clean session, against the fixed target. The evidence pair recorded at filing is the script the retest executes — nothing new is invented, nothing old is forgiven.",
  },
  {
    k: "the verdict",
    title: "The verdict is the machine's",
    body: "The replay fails — the finding closes. The replay succeeds again — the finding reopens, cited to the change that brought it back. A resolved finding is a claim about the last replay, not about forever.",
  },
] as const;

/* F-002's demonstration retest — the state today, verbatim from the canon */

export const RETEST_DEMO = {
  finding: "F-002",
  replay: "GET /meridian-exports/2026/10/tenant-a/invoices.csv — no credentials",
  verdict: "the object still serves 200 — the finding stays open, 34 days, fix awaited",
  close: "the day the policy lands, the same replay flips the verdict — and closes it",
} as const;

/* the regression ledger — F-001's timeline, verbatim from F-001.history */

export const REGRESSION_LEDGER = [
  { stamp: "68d ago", event: "First reproduced by run 041 — logged with proof", tone: "new" as const },
  { stamp: "day 03", event: "Filed — high · CVSS 8.2 · evidence pairs on record", tone: "new" as const },
  { stamp: "Nov 11", event: "Fixed by PR #512 — retest passed, finding closed", tone: "ok" as const },
  { stamp: "21d ago", event: "Came back: a refactor reverted the orgId check — reopened by the run, cited to the commit", tone: "err" as const },
  { stamp: "now", event: "Open — fix awaited, retest armed", tone: "warn" as const },
];

/* the retest count's one-line meaning — Day 68's own stamp */

export const RETEST_COUNT = {
  run: "12",
  passed: "11",
  line: "the one that failed is the one that caught the regression",
} as const;

/* ---------------------------------------------- the evidence package -- */
/* counts are structural: count the objects above and these hold */

export const PACKAGE = {
  findings: "05 finding objects",
  evidencePairs: "12 evidence pairs — full requests and responses, annotated",
  replayCommands: "05 replay commands — one per finding, the proof as a shell line",
  originLines: "05 origin lines — file:line and the change that introduced it",
  remediations: "05 remediation scopes — PR-shaped, not paragraphs of advice",
  retestRecords: "12 retest records — 11 passed · 01 caught the regression",
  droppedCandidates: "02 dropped candidates on record — the dead ends, included",
  coverageStatement: "01 coverage statement — 214 endpoints, what was tested, what was not",
  scopeAttestation: "01 scope attestation — the boundary, on file",
} as const;

/* the export registers — what each file is for */

export const EXPORTS = {
  json: {
    label: "the machine file",
    note: "the full package — findings, evidence pairs, scope, attestation, dropped candidates. For pipelines and anything that parses.",
    file: "harch-meridian-demo-package.json",
  },
  csv: {
    label: "the triage import",
    note: "the queue-import shape — id, title, severity, cvss, cwe, status, endpoint, component. Maps to the industry's generic finding imports.",
    file: "harch-meridian-demo-findings.csv",
  },
  md: {
    label: "the human read",
    note: "the package index — every finding, its severity, its state, its owner, one line each. The README of the engagement.",
    file: "harch-meridian-demo-index.md",
  },
  generatorNote:
    "generated in your browser from the public demonstration corpus (canon.ts) — the format is the product being built for cohort 01; the data is Meridian's, labeled illustrative in every file",
} as const;
