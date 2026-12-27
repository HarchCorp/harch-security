import type { ArticleData } from "@/lib/types";

const article: ArticleData = {
  slug: "continuous-penetration-testing",
  kind: "guide",
  category: "FIELD GUIDE / OPERATING MODEL",
  title: "Continuous security, proven by retesting.",
  dek: "The annual pentest made sense when the attack surface changed once a year; here is the operating model that replaces a snapshot with a state.",
  date: "2026-12-12",
  readingMinutes: 9,
  keyPoints: [
    "**An annual pentest certifies a moment your next deploy erases.** The engagement is sound — scoped, authorized, evidence-producing — the interval is not.",
    "**'Continuous' means trigger-based, not merely scheduled.** A weekly run is a faster snapshot; the honest model starts a run when the surface changes — new deploy, new domain, new cloud role, merged PR, new dependency.",
    "**A finding closes when the replayed chain fails — never by a human's word.** Fix merged, original request replayed, response changed. Everything else is status theater.",
    "**Time-to-proof, reproduction rate and reopen rate are the metrics that matter.** Raw open-finding counts measure your backlog's mood, not your security's state.",
    "**Compliance keeps its point-in-time tests.** Continuous testing raises the floor the assessor walks in on; it does not dissolve the report your auditor files.",
    "**Roll out on one service first.** A model that floods twenty engineers with findings in week one gets muted in week two — and muted-but-installed feels like coverage while providing none.",
  ],
  sections: [
    { type: "h2", text: "A report ages like milk, not wine" },
    {
      type: "p",
      text: "**The annual pentest is not a bad test; it is a bad interval.** The engagement itself — scoped, authorized, evidence-producing, in the shape of [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) — is sound. What fails is time: the report certifies a moment, and the moment ends with the next deploy.",
    },
    {
      type: "p",
      text: "Inventory what changes in a normal engineering week at your company: deploys, new endpoints, IAM role changes, dependency bumps, DNS entries. Every one of them adds a door or moves a lock. A report from March describes a surface that, by May, only partially exists — and the delta in between was tested by nothing that thinks like an attacker.",
    },
    {
      type: "p",
      text: "**The findings decay too, not just the coverage.** The issue fixed in April sits in the PDF next to the one nobody got to, both equally open, neither wired to current state. A report is a snapshot; a posture is a state. You cannot store a state in a document — you can only keep re-measuring it.",
    },
    {
      type: "p",
      text: "**The annual loop is also slow at the only step that matters: the fix.** A finding arrives weeks after the code shipped, the author has moved on, and remediation becomes archaeology — reconstructing intent from a diff. An annual report optimizes for the audit conversation, not for the moment when the engineer could have fixed the bug while the code was still warm. Timing is not a nicety of testing; it is half the value.",
    },
    { type: "h2", text: "What 'continuous' actually has to mean" },
    {
      type: "p",
      text: "**The label is drifting toward 'a scanner that runs on Fridays.'** A scheduled run is a faster snapshot, not a different operating model. The word earns its keep only when testing is triggered by the same events that change your risk.",
    },
    {
      type: "ul",
      items: [
        "**New deploy.** New code is the most predictable source of new vulnerabilities. A run on every deploy to staging — and to production, once you trust the tooling — catches the issue while the author still remembers writing it.",
        "**New domain or subdomain.** A staging environment that grew a public hostname, an internal tool behind a wildcard record, a marketing microsite: new DNS is new attack surface that nobody scoped.",
        "**New cloud role or policy change.** A new IAM role, a broadened trust policy, an edited bucket policy. Each changes the graph an attacker walks; this is where cloud attack paths are born.",
        "**Merged PR touching security-relevant surface.** Authentication logic, file handling, request parsing, anything that moves money. Not every PR warrants a run — a filter that cannot tell the difference will either drown the team or teach them to ignore it.",
        "**New dependency.** A new package in the lockfile is code nobody on your team reviewed. Trigger on the diff, not on a quarterly audit.",
      ],
    },
    {
      type: "p",
      text: "**A scheduled baseline still earns its slot.** A weekly pass over the whole surface catches drift that no event announced — the certificate renewed with the wrong hostname, the bucket policy someone edited by hand. The schedule is the floor; the triggers are the model. Continuous means your testing cadence matches your change cadence, not your procurement cadence.",
    },
    { type: "h2", text: "The three models, compared" },
    {
      type: "table",
      head: ["", "Annual pentest", "Continuous scanner", "Continuous agentic pentest"],
      rows: [
        [
          "Cadence",
          "Once a year, booked weeks out",
          "Daily or weekly, on a cron",
          "On change triggers, plus a scheduled baseline",
        ],
        [
          "Coverage",
          "Deep and sampled; strong on chaining and logic where the tester is strong",
          "Known signatures against known surface, every pass",
          "Known and derived issues, chained, weighted toward what changed",
        ],
        [
          "Proof",
          "Narrative report with curated evidence",
          "Signature match",
          "Replayable request and response per finding",
        ],
        [
          "Cost profile",
          "High and lumpy; procurement-heavy",
          "Flat license",
          "Software; the marginal cost of one more run should be near zero",
        ],
        [
          "Retest",
          "Next year — or an email saying it looks fixed",
          "Signature no longer matches; a cosmetic fix can pass",
          "The original chain is replayed; closure requires the chain to fail",
        ],
        [
          "Failure mode",
          "Coverage decays the day the report ships",
          "Floods the backlog; cannot reason about the app",
          "Narrower than a strong human tester; automation inherits its own blind spots",
        ],
      ],
      caption:
        "Read the retest row twice. A retest that checks a signature will certify a cosmetic fix; a retest that replays a chain will not.",
    },
    {
      type: "p",
      text: "**Cost is where this comparison goes dishonest fastest.** An annual engagement prices per test, so every extra run is a procurement conversation; a scanner prices flat, so extra runs are free but shallow; an agentic model only pays off if the marginal run is cheap enough to fire on every trigger. Ask the question the invoice hides: what does the hundredth run of the year cost, and what triggered it? If the answer involves a contract amendment, the product is an annual engagement in a continuous costume.",
    },
    { type: "h2", text: "The evidence lifecycle" },
    {
      type: "p",
      text: "**One rule carries the whole model: no finding closes without a replayed chain.** Not a reply-all. Not a ticket dragged to Done. The original request, against the new build, failing at the hop where it used to succeed.",
    },
    {
      type: "steps",
      title: "Finding raised to finding closed",
      steps: [
        {
          title: "Finding raised",
          text: "A claim plus evidence: the request, the response, and why the response proves the claim. If a claim has no replayable evidence it is a lead, and it is labeled one — leads get investigated, not fixed.",
        },
        {
          title: "Proof captured",
          text: "The evidence is stored with the finding, versioned and access-controlled: full request, full response, environment, timestamp, scope. This artifact is what every later step keys off — treat it like a contract, because it is.",
        },
        {
          title: "Fix merged",
          text: "The fix lands in a PR that references the finding — a ticket ID in the description, a tag the pipeline can read. The link is mechanical, not narrative: the next step is triggered by it.",
        },
        {
          title: "Retest run",
          text: "The stored chain replays automatically against the build that contains the fix. A pass means the confirming request now fails — a `403`, a filtered response, an empty set where the data used to be — and the retest output is attached to the finding as its own evidence.",
        },
        {
          title: "Finding closed",
          text: "Closure is written by the retest, not by the engineer who merged the fix. If the chain still completes, the finding reopens with the new proof attached — no debate, no archaeology, no memory contests.",
        },
      ],
    },
    {
      type: "code",
      lang: "http",
      code: `GET /api/v1/orders/8f3a2 HTTP/1.1
Host: checkout.meridian.shop
Authorization: Bearer <user-a-session-token>

HTTP/1.1 403 Forbidden
Content-Type: application/json

{"error": "order does not belong to the authenticated user"}`,
      caption:
        "Fictional target, real shape of a passed retest: the same request that once returned user B's order now fails at the first hop. This response closes a finding — not a comment saying LGTM.",
    },
    {
      type: "callout",
      tone: "acid",
      title: "Closure by committee is how bugs come back from the dead",
      text: "If a human's word can close a finding, you will eventually ship a fix that does not fix, and the argument about whose memory is right will cost more than the retest ever would. The replay costs a machine one request. Make it the only path to closed.",
    },
    { type: "h2", text: "Metrics that matter, and metrics that lie" },
    {
      type: "p",
      text: "**A vendor's default dashboard is selected to flatter the tool; choose metrics that would embarrass it.** The honest ones all measure the same two things: how fast change becomes proof, and how often proof sticks.",
    },
    {
      type: "table",
      head: ["Metric", "What it measures", "How it lies when gamed"],
      rows: [
        [
          "Time-to-proof",
          "From surface change — deploy, role change, new host — to a verified finding with evidence. The direct measure of whether testing actually tracks change.",
          "Clock starts when the tool run starts, not when the change shipped; dead time disappears.",
        ],
        [
          "Reproduction rate",
          "The share of findings you can replay yourself with the attached evidence. The number that catches inflation.",
          "The denominator quietly swells with informational noise to pad the rate.",
        ],
        [
          "Reopen rate",
          "The share of closed findings that reproduce again. The direct measure of whether closure is honest.",
          "A failed retest gets filed as a brand-new finding, so nothing ever reopens.",
        ],
        [
          "Coverage of changes",
          "The share of security-relevant changes that actually triggered a run.",
          "Scheduled runs counted as triggered runs; nobody checks the trigger log.",
        ],
        [
          "Time-to-fix",
          "From finding raised to retest passed. The only number that reflects your team rather than the tool.",
          "Measured to 'fix merged,' skipping whether the retest ever passed.",
        ],
      ],
      caption:
        "Open-finding counts appear nowhere on this list. They measure your backlog's mood, not your security's state — trend them if you must, never target them.",
    },
    {
      type: "p",
      text: "Expect the open count to rise when you start — that is the model surfacing what the annual cadence buried, not the tool inventing work. If the only number on the dashboard is the one that must never grow, the dashboard is training your team to stop looking.",
    },
    { type: "h2", text: "Rolling it out with twenty engineers" },
    {
      type: "p",
      text: "**Do not convert the whole surface in one motion.** A model that floods twenty engineers with findings in week one gets its notifications muted in week two — and muted-but-installed feels like coverage while providing none. Sequence it instead:",
    },
    {
      type: "ol",
      items: [
        "**Start with one service — the one that touches money or authentication.** Run the full lifecycle against it: deploy-triggered runs, findings raised with proof, fixes merged, chains replayed. Nothing else changes until one finding has closed the honest way.",
        "**Wire the triggers before the volume.** Deploy webhook to run; a scope document per environment, staging first; rate limits and a kill switch before the first production run. The plumbing is the product.",
        "**Write the closure rule down.** One paragraph: no finding closes without a replayed chain. Get the tech leads to agree before the first finding, not after the first argument.",
        "**Add the surfaces that change fastest.** The API gateway, the auth service, cloud role and policy changes. Expect the first sweep to surface a host or two nobody remembered creating — put them in scope or delete them.",
        "**Set the metrics before the backlog exists.** Time-to-proof, reproduction rate, reopen rate, time-to-fix — visible weekly. Metrics chosen after the backlog appears will be the ones that flatter the backlog.",
        "**Budget intake explicitly.** Decide how many findings per week the team will actually fix, and tune severity thresholds to that number. A queue that grows faster than the team clears it is a morale problem wearing a security badge.",
        "**Keep the annual test.** Compliance still wants it, and depth still needs it — but it walks into a surface that has been tested all year, so its human hours go to business logic and novel chains instead of rediscovery.",
      ],
    },
    {
      type: "p",
      text: "The annual pentest answers a real question once a year. Continuous pentesting answers a better one every day: what is true about our surface right now, and how do we know? The answer is only as good as its proof discipline — which is why the retest, not the run, is the load-bearing wall of the whole model. We're building Harch around exactly that: trigger on change, prove every finding, close nothing on a promise.",
    },
  ],
  sources: [
    {
      label: "NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment",
      href: "https://csrc.nist.gov/pubs/sp/800/115/final",
    },
    {
      label: "OWASP — Web Security Testing Guide (WSTG)",
      href: "https://owasp.org/www-project-web-security-testing-guide/",
    },
  ],
  faq: [
    {
      q: "Does continuous pentesting replace compliance-mandated annual tests?",
      a: "No — treat them as complements. Frameworks and customer contracts commonly require point-in-time penetration tests on a defined cadence, and several require retesting after significant change. A continuous program helps you satisfy the second condition and keeps the surface sharp for the assessor, but it does not dissolve their report. Ask your auditor how continuous evidence maps to your specific framework; requirements differ and we won't pretend to know yours.",
    },
    {
      q: "Isn't this just a scanner on a schedule?",
      a: "A scanner on a schedule is part of the model — the baseline. The difference is the unit of work: signature matches versus chained, proven findings, and the closure rule — a replayed chain versus a disappearing signature. If your tool cannot show you the request that proves a finding and the request that closes it, it is a scanner with better branding.",
    },
    {
      q: "How many findings should we expect per week?",
      a: "Unknowable in advance, and anyone quoting a number is inventing it — it depends on your surface, your history and your filters. What you can control is intake: severity thresholds tuned to the fixes your team can actually absorb. Start on one service, watch a month of real data, then set the budget.",
    },
    {
      q: "Does this work for a team of twenty, or is it for big platforms?",
      a: "It compounds hardest for small teams, because small teams have no dedicated security person to remember what changed. Twenty engineers is plenty. The failure mode is not team size; it is intake volume you never triage and a closure rule nobody enforced.",
    },
  ],
  related: [
    {
      href: "/resources/ai-penetration-testing",
      label: "AI penetration testing, without the magic tricks",
      note: "The methodology this model runs on",
    },
    {
      href: "/resources/cloud-attack-path-analysis",
      label: "Cloud attack paths",
      note: "The triggers you cannot see from the app",
    },
    {
      href: "/products/pr-review",
      label: "Continuous code review",
      note: "The same lifecycle, applied at merge time",
    },
  ],
};

export default article;
