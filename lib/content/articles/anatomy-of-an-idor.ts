import type { ArticleData } from "@/lib/types";

const article: ArticleData = {
  slug: "anatomy-of-an-idor",
  kind: "writing",
  category: "NOTES FROM THE LAB / ACCESS CONTROL",
  title: "Anatomy of an IDOR: the vulnerability that hides in plain URLs.",
  dek: "Why the most expensive bug on your bug bounty board is usually a missing authorization check, not a clever exploit chain.",
  date: "2026-12-10",
  readingMinutes: 9,
  keyPoints: [
    "An IDOR request is perfectly valid HTTP. The violation is of the app's intent — which is why signature-based scanners stay silent, and why the fix is an authorization check, not input validation.",
    "Authentication answers **who are you**; authorization answers **are you allowed**. An IDOR is what you get when the first question is answered and the second is never asked.",
    "The proof is always a pair: one request, two sessions. A single 200 response proves nothing — the object's owner, not the response code, is the evidence.",
    "UUIDs are an obscurity control, not an authorization control. They leak through exports, referral links, logs and partner integrations; they belong in the URL, not in the trust model.",
    "The fix belongs inside the query: **where: { id, orgId }** — ownership bound to the session at the data layer, on every read and every write.",
  ],
  sections: [
    { type: "h2", text: "The request that did nothing wrong" },
    {
      type: "p",
      text: "Start with the request itself: `GET /api/v1/orders/1043`, sent with a valid session cookie. There is no payload, no encoder trickery, no injection — nothing a WAF would flag. It is byte-for-byte the request the app issues every time a customer opens an order. The bug is not in the request. It is in the question the server never asked: **who owns order 1043, and is it the person asking?**",
    },
    {
      type: "p",
      text: "That is an insecure direct object reference, filed as [CWE-639, Authorization Bypass Through User-Controlled Key](https://cwe.mitre.org/data/definitions/639.html). The app uses an attacker-controllable key to select an object and skips the check that ties the object to the requester. In the [OWASP API Security Top 10](https://owasp.org/API-Security/) the same defect sits at **API1:2023, Broken Object Level Authorization** — the number-one slot, because APIs expose object references by design.",
    },
    {
      type: "p",
      text: "The distinction doing all the work here is authentication versus authorization. **Authentication answers who you are; authorization answers what you are allowed.** An IDOR is a server that answered the first question, saw a perfectly good session, and never asked the second. The session was real; the access was theft.",
    },
    { type: "h2", text: "Two sessions, one request" },
    {
      type: "p",
      text: "Everything below is illustrative, built on our fictional demo target: Meridian, a checkout service at `checkout.meridian.shop` that exists only in these notes. Order 1043 belongs to Ana. Ben is a second account on the same app, with no relationship to Ana. The test is one request, replayed under both sessions.",
    },
    {
      type: "code",
      lang: "http",
      code: `# Session A — Ana, who placed order 1043
GET /api/v1/orders/1043 HTTP/1.1
Host: checkout.meridian.shop
Cookie: session=<ana-session>

HTTP/1.1 200 OK
{ "id": 1043, "orgId": "org_ana",
  "total": "129.00", "items": [{"sku": "MRD-113", "qty": 1}] }

# ---- identical request, Ben's credentials ----

# Session B — Ben, a different account on the same app
GET /api/v1/orders/1043 HTTP/1.1
Host: checkout.meridian.shop
Cookie: session=<ben-session>

HTTP/1.1 200 OK
{ "id": 1043, "orgId": "org_ana",
  "total": "129.00", "items": [{"sku": "MRD-113", "qty": 1}] }`,
      caption: "Illustrative only — fictional service. Identical bytes returned to a session that does not own the object: that is the entire finding.",
    },
    {
      type: "p",
      text: "The second response is the proof. Same status code, same body, Ana's `orgId` included — served to Ben. No error, no redirect, no challenge. The server authenticated Ben correctly and then handed him Ana's order without ever asking whether it was his to read.",
    },
    {
      type: "p",
      text: "There is no exploit chain here, and that is the point. **The most expensive bug on the board is usually the boring one**, not the clever one: no browser, no payload, no chaining. What makes an IDOR expensive is blast radius, not difficulty — change 1043 to 1042 and you are reading someone else's life one digit at a time, and the log entry says the app did it.",
    },
    { type: "h2", text: "How attackers actually find them" },
    {
      type: "p",
      text: "Nobody finds an IDOR by reading your API docs. They find it by enumeration plus a second identity. The workflow is mechanical, which is exactly why it automates well:",
    },
    {
      type: "ul",
      items: [
        "**Identifier harvesting.** Every reference the app ever shows you — in URLs, JSON bodies, hidden form fields, JavaScript bundles — is a candidate. Sequential integers go first (`1042`, `1041`, `1043` on the next account), because they walk.",
        "**Parameter tampering at scale.** Replay the request across a range of identifiers and diff the responses. The interesting signals are status flips (`403` to `200`), body diffs, and fields that appear for some owners but not others.",
        "**Cross-identity replay.** The same request under a second account. If sessions A and B get identical answers for an object only A owns, the check is missing — this step is what separates a real finding from a guess.",
        "**UUID false comfort.** Teams ship UUIDs believing unguessable means unauthorized-access-proof. UUIDs are an obscurity control, not an authorization control — they leak through exports, emailed links, partner integrations and neighboring API responses, and then they are just strings.",
      ],
    },
    {
      type: "p",
      text: "The same procedure finds both flavors. Replaying against another user of equal privilege is **horizontal** access control failure; replaying against an admin-owned object — an internal note, another tenant's admin record — is **vertical**. The mechanism does not change; only the second identity does.",
    },
    { type: "h2", text: "Why your scanner stays silent" },
    {
      type: "p",
      text: "Compare IDOR with the vulnerabilities scanners are good at. Reflected XSS has a signature: your payload comes back. Error-based SQL injection has an oracle: the database complains in the response. An IDOR has neither. **The request is valid and the response is valid; only the app's intent is violated** — and intent lives nowhere in the HTTP traffic.",
    },
    {
      type: "p",
      text: "So a generic scanner would need two things it does not have: a second identity, and a belief about ownership. It does not know that Ben should not see `org_ana`, because nothing in the response says so. That is the gap we are trying to close with agents: hand the verifier two accounts it controls, teach it the invariant `objects created by A must not be readable by B`, and the diff becomes mechanical instead of impossible.",
    },
    {
      type: "callout",
      tone: "warn",
      title: "A 200 is not a proof",
      text: "A single response proves nothing. Maybe Ben is an admin; maybe order 1043 is intentionally public; maybe it is seeded test data. A reportable finding requires the pair — the object created under session A, read under session B — plus a statement of both accounts' privilege levels. We encode this as a hard rule for our agents: **never report an IDOR from one session.** An unproven access claim is noise wearing a severity label.",
    },
    { type: "h2", text: "The reasoning we are encoding" },
    {
      type: "p",
      text: "This is the procedure we are teaching Harch's agents for object-level authorization — the reasoning we are encoding, described as direction, not as a shipped capability. The shape of it:",
    },
    {
      type: "steps",
      title: "From identifier to proven finding",
      steps: [
        {
          title: "Build ground truth, don't guess it",
          text: "Before probing, the agent creates objects under accounts it owns. An order created by test account A is **known** to be A's — ownership learned by construction, not inferred from response fields.",
        },
        {
          title: "Enumerate the references",
          text: "Collect every object reference the app exposes to session A: paths, body fields, linked IDs inside JSON. Each one is a candidate probe, and the cheapest probes are the ones the app volunteers.",
        },
        {
          title: "Replay across identities",
          text: "Issue each request under session B — same method, same path, same headers; only the credential differs. The credential is the experiment's only variable.",
        },
        {
          title: "Diff, then decide",
          text: "Identical body, or owner fields leaking across tenants, is a candidate. A `403` or `404` is a pass — record it, because negative results are how the agent learns where checks exist.",
        },
        {
          title: "Prove, then report",
          text: "Re-run the pair to rule out flukes, then report both requests, both responses, and the ownership fact that makes B's read unauthorized. The report is the replay, not the conclusion.",
        },
      ],
    },
    {
      type: "p",
      text: "Severity thinking follows the same evidence. In CVSS terms an IDOR is low attack complexity, low privileges, no user interaction, high confidentiality impact — and because the identifier space is walkable, one finding usually means many records, not one. The math that pushes real IDORs into the high ranges is reach times record count, not cleverness of exploit.",
    },
    { type: "h2", text: "The fix is a where clause" },
    {
      type: "p",
      text: "Do not reach for input validation; `1043` is a perfectly good order ID. The fix is to bind the object to the requester inside the query, so there is no code path that can forget the check later:",
    },
    {
      type: "code",
      lang: "ts",
      code: `// Before: any authenticated session can read any order
const order = await prisma.order.findFirst({
  where: { id: req.params.id },
});

// After: ownership is part of the query, not an afterthought
const order = await prisma.order.findFirst({
  where: { id: req.params.id, orgId: session.orgId },
});
if (!order) {
  // 404, not 403 — do not confirm the object exists to a stranger
  throw new NotFound();
}`,
      caption: "Illustrative fix. The tenant check rides the same query as the lookup, so a new route inherits it or inherits nothing at all.",
    },
    {
      type: "p",
      text: "Prefer the check inside the query over a post-fetch `if`, because post-fetch checks rot the first time someone adds a code path that forgets them. Centralize the pattern — one `requireOwnership(object, session)` helper beats per-route discipline. And keep the check on the server: the client that only sends its own IDs is a hope, not a control.",
    },
    {
      type: "callout",
      tone: "acid",
      title: "The cousin: mass assignment",
      text: "If the read path checks ownership but the write path accepts `orgId` straight from the request body, you have rebuilt the IDOR one level up. That is [CWE-915](https://cwe.mitre.org/data/definitions/915.html) — mass assignment, the IDOR's cousin: what happens when the request can decide ownership. Never spread `req.body` into a create or update. Allow-list fields explicitly, and treat ownership fields as server-derived, always.",
    },
    { type: "h2", text: "Nothing here is novel — that is the point" },
    {
      type: "p",
      text: "IDOR is one of the oldest, best-cataloged vulnerabilities in the field — CWE, OWASP and [PortSwigger's Web Security Academy](https://portswigger.net/web-security/access-control) document it exhaustively. That is precisely why an autonomous agent should be held to a high bar on it: the knowledge is public, the detection procedure is mechanical, and the proof format is unambiguous.",
    },
    {
      type: "p",
      text: "The engineering problem we are working on is not discovering IDORs — it is turning `check that B cannot read A's objects` into a procedure a machine can run safely, evidence-first, with a fictional target like Meridian as the rehearsal stage before it ever touches a customer's environment. Two sessions, one request, one diff. That is the whole discipline, and most of the work is refusing to skip the second session.",
    },
  ],
  sources: [
    {
      label: "CWE-639: Authorization Bypass Through User-Controlled Key",
      href: "https://cwe.mitre.org/data/definitions/639.html",
    },
    {
      label: "OWASP API Security Top 10",
      href: "https://owasp.org/API-Security/",
    },
    {
      label: "OWASP — API1:2023 Broken Object Level Authorization",
      href: "https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/",
    },
    {
      label: "PortSwigger Web Security Academy — Access control",
      href: "https://portswigger.net/web-security/access-control",
    },
    {
      label: "PortSwigger Web Security Academy — IDOR",
      href: "https://portswigger.net/web-security/access-control/idor",
    },
    {
      label: "CWE-915: Improperly Controlled Modification of Dynamically-Determined Object Attributes",
      href: "https://cwe.mitre.org/data/definitions/915.html",
    },
  ],
  faq: [
    {
      q: "Are UUIDs a mitigation for IDOR?",
      a: "No. UUIDs make identifiers unguessable, which slows blind enumeration — they do not authorize anything. A UUID that leaks once, through an export, an emailed link or a partner API, is then a permanent credential-free read if the ownership check is missing. Keep UUIDs for collision-free references; add the `where: { id, orgId }` check for authorization.",
    },
    {
      q: "How do you test for IDOR without reading real customers' data?",
      a: "You test with two accounts you own. Create the object under account A, probe it with account B, and read only objects you created yourself. In our fictional Meridian walkthrough the agent never pages through records it did not create — the pair of requests is the finding, and touching other people's data to produce it would be a method bug, not a thoroughness win.",
    },
    {
      q: "Is IDOR the same thing as BOLA?",
      a: "They are the same defect class under different names. OWASP's API Top 10 uses Broken Object Level Authorization because the reference does not have to look like an ID — an invoice number, a filename, a claim inside a JWT all work as user-controlled keys. CWE-639 covers the underlying pattern: authorization bypass through a key the requester controls.",
    },
  ],
  related: [
    {
      href: "/blog/ssrf-the-door-to-your-cloud",
      label: "SSRF: the door that opens onto your cloud",
      note: "The other bug that hides behind a valid request",
    },
    {
      href: "/blog/dependency-confusion",
      label: "Dependency confusion",
      note: "When trust is resolved by name, not intent",
    },
    {
      href: "/products/black-box-pentest",
      label: "Harch black-box testing",
      note: "How we probe without seeing your source",
    },
  ],
};

export default article;
