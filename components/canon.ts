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
