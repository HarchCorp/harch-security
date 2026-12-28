import type { ArticleData } from "@/lib/types";

/* ============================================================================
   The three lenses (chantier 175) — the money-path comparison piece.

   Every Meridian fact below is verifiable against components/canon.ts —
   scripts/verify_lens_article.ts re-derives each one before the build.
   ========================================================================== */

const article: ArticleData = {
  slug: "black-box-white-box-grey-box",
  kind: "writing",
  category: "NOTES FROM THE LAB / METHODOLOGY",
  title: "Black box, white box, grey box: what each pentest finds — and what it misses.",
  dek: "The three names describe one variable: what the tester knows walking in. That variable does not change how deep the test goes — it changes which findings exist to be found. Here is one engagement read through each lens, with the blind spots counted.",
  date: "2026-12-28",
  readingMinutes: 10,
  keyPoints: [
    "Black, white and grey are not quality tiers or price tiers — they are knowledge states. Black box: the tester holds nothing but the URL. White box: source, architecture, deployment. Grey box: partial knowledge, which is where most real engagements quietly live — NIST SP 800-115 calls the combination \"gray box testing\" outright.",
    "The lens decides what can be found, not just how fast. In our demonstration engagement, the outside walk found four findings — and could not, even in principle, have found the fifth: a public-read bucket policy that no application flow ever returns on the wire.",
    "Internal knowledge finds what the outside cannot, but proves less by itself. The repository shows the flaw; the replay proves it. Code is a claim about the system — the running app is the fact, which is why our white-box page says the repository alone never has the final word.",
    "The blind spot that hurts most is temporal, not spatial. F-001 was found, fixed, retested and closed — then came back when a refactor quietly reverted the fix. Any lens applied once is a snapshot; the retest is the lens that keeps the others honest.",
    "Choose the lens by risk, not by the invoice. The outside lens is the attacker's own starting lens; the repository lens catches the missing check at file:line; the config lens reads the estate behind the app. Since real fears arrive in combination, the honest answer is a declared grey engagement — scope in writing before the first request.",
  ],
  sections: [
    { type: "h2", text: "One variable, three names" },
    {
      type: "p",
      text: "Buyers meet the three names as if they were a menu of products at three price points. They are not. They are three values of one variable — the knowledge the tester carries through the door — and the security literature has said so for decades. [OWASP's testing guide](https://wstg.owasp.org/v4.2/2-Introduction) defines penetration testing as testing a system remotely \"without knowing the inner workings of the target itself\" — that is black box. White box inverts the knowledge: the tester reads the source. And the grey box in between is not a compromise brand; [NIST SP 800-115](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-115.pdf) describes it plainly: \"Many tests use both white box and black box techniques — this combination is known as gray box testing.\"",
    },
    {
      type: "p",
      text: "Why does one variable deserve its own vocabulary? Because knowledge does not merely make a test faster or cheaper — it changes **the set of findings that exist for the tester at all**. A flaw the lens cannot observe is not found later. It is not found. Every lens is also a blind spot, and the blind spot is the part that never reaches the report because it never reached the tester.",
    },
    {
      type: "table",
      head: ["The lens", "The tester holds", "Finds best", "Cannot see"],
      rows: [
        [
          "**Black box**",
          "Nothing but the URL and the flows any user can walk",
          "What an attacker can actually reach: broken authorization on real objects, runtime behavior as deployed, the app's own answers",
          "Everything the wire never shows: cloud policies, provider config, dead code, secrets, dependency trees",
        ],
        [
          "**White box**",
          "Source, architecture, deployment configuration",
          "The missing check at file:line, the dangerous default, the change that introduced it",
          "Behavior as actually deployed; reachability — code that looks broken but holds in production",
        ],
        [
          "**Grey box**",
          "Partial knowledge: a credential, a document, a read-only role, a repository",
          "The union of both lenses, bounded by what the written scope grants",
          "Whatever the \"partial\" left out — the blind spot is now a scope decision, made in writing",
        ],
      ],
      caption: "The three lenses. The third row is the honest description of most engagements on the market — the question is whether the grey is declared or accidental.",
    },
    {
      type: "p",
      text: "The rest of this piece walks one engagement through each lens and counts what each could and could not see. The engagement is Meridian, our published demonstration corpus — a fictional target, stated as such. The findings, the severities and the run record are the ones the corpus actually carries, and [the desk](/demo#desk) exposes every one of them for you to interrogate yourself.",
    },
    { type: "h2", text: "The outside lens at work: four findings, zero internals" },
    {
      type: "p",
      text: "The first sweep — run 041 in the corpus — began the way an attacker begins: no credentials, no architecture diagram, no repository. The agent walked the four flows any customer walks (register, sign-in, checkout, order history), then walked *past* the user. Its first finding, F-001, is the classic outside-lens discovery: two sessions, one order.",
    },
    {
      type: "code",
      lang: "text",
      code: `session A · tenant-a (the owner)
GET /api/v1/orders/1043
  → 200 OK   { "org": "tenant-a", … }

session B · tenant-b (not the owner)
GET /api/v1/orders/1043
  → 200 OK   { "org": "tenant-a", … }

  ← the second 200 is the finding`,
      caption: "F-001, broken object-level authorization: the second 200 is the finding. Two owned accounts, one request each — the evidence is the response itself.",
    },
    {
      type: "p",
      text: "The class generalized fast. F-003: the invoice download endpoint checked the session but not the tenant — same missing-ownership defect, in the billing service, exploitable with sequential invoice numbers. F-004: the sign-in endpoint accepted unlimited attempts per session and per address — observable by counting, unauthenticated by design. F-005: uncaught exceptions handed out stack traces with framework versions and internal paths to any visitor. Four findings, and the lens needed nothing the application did not volunteer.",
    },
    {
      type: "p",
      text: "Notice what these four have in common: **they all live on the wire.** A 200 that should be a 403, a login that never locks, a 500 that answers a malformed request with a stack trace — the app's own responses carry the evidence. That is the outside lens at its best: it finds what the system does, not what the system's authors meant.",
    },
    { type: "h2", text: "What the outside lens cannot see" },
    {
      type: "p",
      text: "The fifth finding, F-002, is the one no walked flow could ever have returned: the exports bucket allowed public read on objects written by the reporting job. No page, no API route, no error message shows a bucket policy. The application could have been flawless — and the data platform one hop behind it was serving every tenant's export files to anyone holding an object path.",
    },
    {
      type: "code",
      lang: "text",
      code: `no session at all
GET s3.amazonaws.com/meridian-exports
  /2026/10/tenant-a/invoices.csv
→ 200 OK   invoice_id,tenant,total …

  ← the policy, not the app`,
      caption: "F-002, found by the cloud path walk (run 052) through the engagement's read-only cloud role — a knowledge grant, not a walked flow. Filed critical 9.1.",
    },
    {
      type: "p",
      text: "F-002 was found by run 052, the cloud path walk, which resolved the deployed policy through the read-only cloud role the engagement's scope granted. That grant is the whole story: the finding **required knowledge the outside lens does not have.** IAM policies, provider-side configuration, dependency trees, dead code behind feature flags, secrets — all of it is invisible from outside, by definition, no matter how long the walk lasts.",
    },
    {
      type: "p",
      text: "\"But attackers are black box\" is the comfortable myth, and it is half true: they *start* black box. They do not stay there. They earn internal knowledge the moment you leak it — F-005's stack traces are recon material, a public-read bucket is a self-service API. The outside lens matters precisely because it is the attacker's own starting lens; assuming the attacker never upgrades is assuming the recon fails.",
    },
    { type: "h2", text: "What reading alone misses" },
    {
      type: "p",
      text: "The inverse blind spot is quieter. A repository shows the flaw; it does not show the exploit. Meridian's F-001 exists as a one-line diff — `src/api/orders.ts:41`, introduced by PR #482, where the order lookup queried by id alone instead of id plus tenant — but plenty of code that looks broken holds in production, and plenty of code that looks safe isn't. Reachability is a property of the deployment, not the repo. That is why [our own white-box page](/products/white-box-pentest) states the rule as a product constraint: a code path that can't be reached, or a check that actually holds, is dropped — *the repository alone never has the final word.* The two-session replay above is the fact the diff only explains.",
    },
    {
      type: "p",
      text: "And the repo drifts from the deployment the moment a refactor lands. The corpus carries the exact cautionary tale: F-001 was fixed by PR #512, the retest passed, the finding closed. Twenty-one days before this writing, a later refactor reverted the orgId check — and what re-opened the finding was not a code read but the nightly replay, which ran the same two requests and got the same wrong 200. The repository said *fixed*. The application said *open*. The running app is the fact.",
    },
    {
      type: "table",
      head: ["The lens, applied", "What it found", "What it missed"],
      rows: [
        [
          "The outside walk · run 041",
          "F-001 high 8.2 · F-003 high 7.4 · F-004 medium 6.5 · F-005 low 3.1",
          "F-002 — no flow returns a policy",
        ],
        [
          "The config read · run 052, read-only cloud role",
          "F-002 critical 9.1",
          "The four the walk had already filed",
        ],
        [
          "The nightly retest · run 061",
          "F-001's comeback — a refactor had reverted the fix",
          "— the lens that audits the other two",
        ],
      ],
      caption: "The same engagement, three readouts. No single row contains the truth; the union does.",
    },
    { type: "h2", text: "The grey middle is where engagements actually live" },
    {
      type: "p",
      text: "Here is the honest description of the market: most \"black box\" tests are quietly grey. A credential pair shared \"just for the authenticated area\", an architecture document attached to the email, a staging environment that mirrors production — each one is internal knowledge, undeclared, unaudited. The choice is not between grey and pure. The choice is between **declared grey** and **accidental grey**.",
    },
    {
      type: "p",
      text: "The Meridian engagement is declared grey, and the declaration is the scope document: production targets walked from the outside — 214 endpoints, the four customer flows — plus read access to four repositories, plus a read-only role on three cloud accounts (write access never requested), under a 60-requests-per-minute ceiling, with staging excluded in writing. That last clause is not decoration: it is the boundary that stopped C-021.",
    },
    {
      type: "p",
      text: "Declared grey buys three things accidental grey cannot: the client controls what the lens sees, the scope is auditable after the fact, and the union of lenses is *deliberate* — the outside walk for what an attacker reaches, the config read for what the estate allows, each one chosen because a risk was named, not because a document happened to be attached.",
    },
    { type: "h2", text: "What no lens should report" },
    {
      type: "p",
      text: "The corpus files five findings. It also drops two candidates, and the drops are as much the product as the filings. C-017, a webhook SSRF candidate: tested from a clean session, did not reproduce, dropped, never reported. A candidate that will not reproduce is not a finding — it is a hypothesis, and reporting hypotheses is how pentest reports earn the wall-of-maybes reputation they suffer under.",
    },
    {
      type: "p",
      text: "C-021, GraphQL introspection enabled on staging: a real observation, accurate and verifiable — and outside the written scope, which excludes staging. Dropped, with the scope citation attached. Scope discipline is a lens too, and it cuts both ways: it protects the client's boundary, and it keeps the report's every claim inside something both parties signed.",
    },
    { type: "h2", text: "Choosing the lens: follow the risk" },
    {
      type: "p",
      text: "The pricing folklore says black box is the cheap tier and white box the premium one. The honest arithmetic says each lens costs **blind spots**, and blind spots are priced at the breach, not at the invoice. So choose by what keeps you up, not by what the quote comparison sorts on:",
    },
    {
      type: "ul",
      items: [
        "**If the fear is what an attacker reaches from the internet** — the outside lens first ([black-box pentest](/products/black-box-pentest)). It is the attacker's own starting lens; it finds what your app actually does to a stranger with two accounts.",
        "**If the fear is what shipped in the code** — the repository lens ([white-box analysis](/products/white-box-pentest)). The missing check at file:line, the dangerous default, the PR that introduced it: triage without archaeology.",
        "**If the fear is the estate behind the app** — the config lens: roles, policies, the data plane one hop behind your flows. F-002 lived here, critical 9.1, invisible to every browser.",
        "**If the fears arrive together** — which is the normal case — the declared grey engagement: all lenses, one scope, one report ([the pentest](/products/pentest)).",
      ],
    },
    {
      type: "callout",
      tone: "acid",
      title: "All three lenses, one corpus, your browser",
      text: "The demonstration desk behind every quote in this piece is operable: interrogate the five findings in the query line, follow F-001 from its origin line to the PR that introduced it to the run that filed it in the graph, and verify the twelve-pair evidence chain from the bytes yourself. [Sit at the desk →](/demo#desk)",
    },
    {
      type: "p",
      text: "The names on the invoice matter less than the blind spots you accepted. A pentest is a claim about what an attacker can do to you; the lens decides which claims you get to test. Ask any vendor the question that separates the lenses from the labels: *what can this test not see* — and then ask for the answer in writing, in the scope, before the first request fires.",
    },
  ],
  sources: [
    { label: "OWASP Web Security Testing Guide (WSTG) — the testing vocabulary", href: "https://wstg.owasp.org/" },
    {
      label: "NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment (the gray-box definition)",
      href: "https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-115.pdf",
    },
  ],
  faq: [
    {
      q: "Is white box better than black box?",
      a: "Neither subsumes the other — they have different blind spots, not different depths. In the demonstration corpus above, the white-box lens is the one that can see the bucket policy (F-002, critical 9.1), and the black-box lens is the one that proved the order lookup open to any session (F-001, high 8.2) with a two-request replay. If you must sequence them, start where your attackers start — outside — and add internal lenses as the written scope allows.",
    },
    {
      q: "Is grey box a compromise — the tier you take when the budget is short?",
      a: "No — per NIST SP 800-115, the combination of white-box and black-box techniques simply *is* gray box testing, and most engagements on the market run that way whether they admit it or not. The real choice is declared grey versus accidental grey: a written scope that says exactly what knowledge the tester holds (which credentials, which repositories, which roles) versus internal knowledge drifting in through side channels that nobody audited.",
    },
    {
      q: "Do attackers really stay black box?",
      a: "They start black box and immediately begin earning internal knowledge: reconnaissance, leaked tokens, verbose errors, public storage. In the corpus, F-005's stack traces hand an attacker framework versions and internal hostnames, and F-002's public-read bucket is a self-service data API — both are examples of the target upgrading its own attackers. Running the outside lens yourself is how you see the app the way they do, before they do.",
    },
    {
      q: "What was the dropped candidate in the demonstration corpus?",
      a: "Two, in fact. C-017, a webhook SSRF candidate, was tested from a clean session, did not reproduce, and was dropped — never reported. C-021, GraphQL introspection on staging, was a real observation outside the written scope, and was dropped with the scope citation attached. A corpus that only ever files findings is not evidence of thoroughness; the disciplined drops are.",
    },
  ],
  related: [
    {
      href: "/blog/anatomy-of-an-idor",
      label: "Anatomy of an IDOR",
      note: "The vulnerability class F-001 and F-003 belong to, dissected",
    },
    {
      href: "/blog/the-severity-argued",
      label: "The severity, argued",
      note: "How every score quoted here is computed — and contested",
    },
    {
      href: "/products/pentest",
      label: "The combined engagement",
      note: "Experts and agents, all three lenses, one report",
    },
  ],
};

export default article;
