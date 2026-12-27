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
  flows: 3,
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
      "surface mapped — 214 endpoints · 03 flows · 04 repos",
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
  { stamp: "d01 · 02:10", phase: "MAP", text: "surface — 214 endpoints · 03 flows · 04 repos · 03 cloud, read-only" },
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
