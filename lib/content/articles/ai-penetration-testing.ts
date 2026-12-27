import type { ArticleData } from "@/lib/types";

const article: ArticleData = {
  slug: "ai-penetration-testing",
  kind: "guide",
  category: "FIELD GUIDE / METHODOLOGY",
  title: "AI penetration testing, without the magic tricks.",
  dek: "What the term should actually mean — what a machine can legitimately do to your web app and API today, and where it stops and a human has to start.",
  date: "2026-12-08",
  readingMinutes: 10,
  keyPoints: [
    "**A penetration test is a defined activity, not a vibe.** [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) describes it as an authorized, goal-oriented attempt to circumvent an organization's security controls, run through planning, discovery, attack and reporting. AI changes who executes — not what the activity is.",
    "**Two different tests share the name.** Attacking your app with an AI agent and attacking the AI inside your app are different engagements with different standards. Ask which one a proposal is selling.",
    "**Chaining is what separates a pentest from a scan.** A list of independent findings is enumeration; following one finding into the next hop is testing.",
    "**Evidence is the deliverable.** A finding without a replayable request and response is a hypothesis with a severity label.",
    "**The line between machine and human runs through judgment, not difficulty.** Repetitive probing, evidence capture and retesting automate well; business logic, intent and novel exploitation do not — yet.",
    "**Evaluate at the unit of one finding.** Ask any vendor — us included, we're pre-launch — to walk a single finding end to end, raw request to raw response.",
  ],
  sections: [
    { type: "h2", text: "Start with what a penetration test is" },
    {
      type: "p",
      text: "**A penetration test is an authorized, goal-oriented attempt to circumvent an organization's security controls — not a mood, and not a scan.** [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final), the US technical guide to security testing and assessment, frames the work in four phases: planning, discovery, attack, reporting. Notice what the definition demands: authorization before anything runs, a method during, documentation that stands on evidence after.",
    },
    {
      type: "p",
      text: "**'AI penetration testing' changes the executor, not the activity.** It is still that same scoped, authorized, evidence-producing process — except a system chooses the next probe instead of a person, which changes the cadence and the cost per run. What it does not change is the standard the output has to meet, and that standard is where most of the marketing evaporates.",
    },
    {
      type: "p",
      text: "The claim is checkable, which is the useful part. When a vendor says AI, ask which decisions the system makes on its own: which endpoint to probe next, whether a response indicates an authentication bypass, whether to attempt the second hop. If none of those decisions belong to the machine, you are looking at a scanner with a language model in the README.",
    },
    {
      type: "callout",
      tone: "acid",
      title: "The definition is the defense",
      text: "Every inflated claim in this market dies against one question: which phase of the process does your AI actually perform? Autonomy lives in discovery and attack — choosing targets, chaining steps, verifying success. 'We summarize scan output in fluent prose' is not a phase; it is a thesaurus.",
    },
    { type: "h2", text: "Two tests that share one name" },
    {
      type: "p",
      text: "**Before anything else, split the two things people call AI pentesting.** The phrase gets attached both to attacking your application with an AI agent and to attacking the AI features inside your application. They are different engagements, with different targets, different methods and different reference standards — and conflating them is how a team ends up with a ninety-page LLM risk assessment and no answer on whether its checkout flow can be manipulated.",
    },
    {
      type: "p",
      text: "The first is the subject of this guide: point a system at a scoped target such as `https://staging.example.com`, let it discover, chain and prove, and hold it to the same standards as a human engagement. The second treats your model-backed features as the target — prompt injection against the support assistant, leakage of retrieval context, an agent with permissions it should never have had. That discipline is real and worth doing; the [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) catalogs it. It is just not the same job.",
    },
    {
      type: "table",
      head: ["", "Attacking the app with AI", "Attacking the AI in the app"],
      rows: [
        [
          "What is tested",
          "Your web app, API or cloud environment — the surface a human pentester would take",
          "Your LLM-backed features: assistants, agents, summarization, retrieval pipelines",
        ],
        [
          "Example question",
          "Can user A read user B's records on `GET /api/v1/orders/:id`?",
          "Can a user's prompt make the assistant leak another customer's data from its context?",
        ],
        [
          "Reference standards",
          "NIST SP 800-115, OWASP WSTG, OWASP API Security Top 10",
          "OWASP Top 10 for LLM Applications, plus your existing app-testing discipline",
        ],
        [
          "Typical findings",
          "IDOR, broken authentication, SSRF, injection, misconfiguration",
          "Prompt injection, context and data leakage, excessive agency, insecure output handling",
        ],
        [
          "Evidence that proves a finding",
          "Raw HTTP request and response, replayable",
          "The full prompt, the full model output, and the tool state before and after",
        ],
      ],
      caption:
        "Same label, different engagement. Ask a proposal which one it is selling before you discuss scope or price.",
    },
    { type: "h2", text: "A workflow you can defend" },
    {
      type: "p",
      text: "**A defensible AI pentest is the four phases of SP 800-115 with two additions the standard's authors would not object to: hard constraint, and a retest.** Authorization is not a signature on a PDF; it is a boundary the system is structurally unable to cross. Here is the shape we would hold any run against — human or machine.",
    },
    {
      type: "steps",
      title: "Six phases, in order",
      steps: [
        {
          title: "Authorize and constrain",
          text: "Scope exists before anything runs: in-scope hosts and paths, out-of-scope actions — no destructive writes, no denial of service, no social engineering — plus rate limits and a time window. In an agentic run this is enforced in code, so the tool is incapable of attacking what the scope omits rather than merely discouraged.",
        },
        {
          title: "Discover",
          text: "Map the surface the way an attacker reads it: hosts, JavaScript bundles and the endpoints hiding in them, API routes, authentication boundaries, forgotten debug paths. The [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/) information-gathering categories are the honest checklist. The goal is a map of what answers, not a count of what exists.",
        },
        {
          title: "Chain",
          text: "Probe, then follow. A reflected parameter is a lead, not a finding; the finding starts when the system pushes — can the reflection execute, does the leaked credential reach `sts:AssumeRole`, does the IDOR on one object generalize to the collection? Chaining is the difference between a scan and a pentest, and it is exactly the step signature-based tools cannot take.",
        },
        {
          title: "Prove",
          text: "Every finding ships with the request that produced it and the response that confirms it: verb, path, headers, parameters, body. A finding that cannot be replayed goes back to the previous step or gets labeled a lead. Severity without evidence is decoration.",
        },
        {
          title: "Report",
          text: "Write for the engineer who will fix it, not the auditor who will file it: the affected endpoint or configuration, a concrete remediation, the raw evidence attached. The [OWASP API Security Top 10](https://owasp.org/API-Security/) and WSTG give the report vocabulary; evidence gives it credibility.",
        },
        {
          title: "Retest",
          text: "After the fix merges, replay the original chain against the new build. The finding closes when the chain fails at the hop it used to succeed at — not when someone replies to the thread saying it looks fixed. A pentest without a retest was a delivery, not a process.",
        },
      ],
    },
    {
      type: "code",
      lang: "http",
      code: `GET /api/v1/orders/8f3a2 HTTP/1.1
Host: checkout.meridian.shop
Authorization: Bearer <user-a-session-token>

HTTP/1.1 200 OK
Content-Type: application/json

{"order_id": "8f3a2", "customer_email": "user-b@example.com", "total": 4199}`,
      caption:
        "Fictional target, real shape. User A's token, user B's order, one request: this pair — not prose — is the finding.",
    },
    { type: "h2", text: "What you are actually comparing" },
    {
      type: "p",
      text: "**Most AI-versus-human arguments compare the wrong three products.** A vulnerability scanner, an agentic pentest and a human-led engagement are different tools with different honest strengths. The market's bad habit is selling the first as the third, or pricing the second as the first.",
    },
    {
      type: "table",
      head: ["", "Vulnerability scanner", "Agentic AI pentest", "Human-led pentest"],
      rows: [
        [
          "Core act",
          "Matches known signatures against known surface",
          "Selects the next action under uncertainty, within scope",
          "An expert selects the next action under uncertainty",
        ],
        [
          "Cadence",
          "Scheduled",
          "Triggered by change — deploys, roles, domains",
          "Booked weeks out; annual or quarterly",
        ],
        [
          "Chaining",
          "None; each check is independent",
          "Yes, within the limits of its reasoning",
          "The best available, including improvised pivots",
        ],
        [
          "Business logic",
          "Not applicable",
          "Partial; can generalize a pattern across endpoints, but cannot know what the app intended",
          "Strong; a human can ask what the product is supposed to do",
        ],
        [
          "Evidence",
          "Signature match",
          "Replayable request and response per finding",
          "Curated narrative plus evidence",
        ],
        [
          "Cost profile",
          "Flat license",
          "Software; cheap enough to run per change",
          "High, per engagement",
        ],
        [
          "Honest limit",
          "Cannot reason about your application at all",
          "Narrower and stranger than a strong human today; fails in its own ways",
          "Capacity-bound; coverage decays between engagements",
        ],
      ],
      caption:
        "Three products, three honest uses. The failure mode is tier confusion: scanner output at pentest prices, or pentest expectations of a machine that cannot hold them yet.",
    },
    { type: "h2", text: "Where AI helps, and where it stops" },
    {
      type: "p",
      text: "**The line between automatable and human-judgment runs through ambiguity, not difficulty.** Some of the hardest-looking work in a pentest is pure mechanics once a decision is made; some of the easiest-looking work is all judgment. Sorting work along that line tells you what an agent should be doing today.",
    },
    {
      type: "ul",
      items: [
        "**Automatable: repetitive probing.** Testing three hundred endpoints for IDOR by swapping object identifiers in an authenticated request is hours of human tedium and a natural machine task — capture the request, substitute the identifier, compare the response.",
        "**Automatable: evidence capture.** Recording the exact request, response and timestamp for every probe. Machines do this consistently; humans do it inconsistently, precisely when the engagement is long and the findings feel obvious.",
        "**Automatable: verification and retest.** Replaying a stored request against a new build is deterministic work. Adding a human to it contributes nothing except the willingness to actually do it — the part that decays by the end of a long engagement.",
        "**Automatable: first-pass reporting.** Assembling findings, endpoints and evidence into a report structure. Editing remains human; assembly should not be.",
        "**Judgment: business logic.** An agent can detect that `POST /api/v1/orders` accepts a negative quantity. Whether that is an intentional bulk mechanism or a revenue bug requires knowing the business — the one thing the HTTP response never contains.",
        "**Judgment: novelty.** Writing a new exploit for a zero-day in a niche dependency is research, not testing. Agents recombine known techniques against new surfaces; humans invent techniques. Assume the former in a product; budget the latter separately.",
        "**Judgment: scope calls under pressure.** The probe that would answer the question is one step outside scope, or one `UPDATE` away from corrupting data. The correct machine behavior is to stop and ask. A good human tester also stops — but can negotiate the boundary intelligently while the run is live.",
        "**Judgment: reading intent.** Security is deviation from intent, and intent lives in product decisions, not in response bodies. A machine infers intent from patterns; a human can go ask the person who wrote the feature.",
      ],
    },
    {
      type: "p",
      text: "None of this is a prediction about where the line sits in two years, and you should distrust anyone selling certainty about it. The honest pitch today is a division of labor: mechanized coverage of everything automatable, retesting that actually happens, human attention reserved for judgment. That is the split we're building Harch around — the agent does what agents do well, and it marks what it refuses to guess.",
    },
    { type: "h2", text: "Safeguards: what the machine must not be able to do" },
    {
      type: "p",
      text: "**An autonomous attacker is a tool you point at yourself; the controls matter more than the capability.** Before any agent touches your environment, ask what it is structurally incapable of. A policy document is a promise, not a control.",
    },
    {
      type: "ul",
      items: [
        "**Scope enforcement in code.** The scope document should compile into constraints the runtime cannot bypass: host allowlists, path prefixes, prohibited actions. An out-of-scope request should be unsendable, not merely logged as regretted.",
        "**Rate limits and blast caps.** A discovering agent should look like an impatient user, not a flood: caps on requests per second and per run, hard refusals on destructive operations — `DROP`, `TRUNCATE`, unbounded `DELETE` — unless explicitly allowed in writing.",
        "**Isolated, expiring credentials.** Whatever identity the run uses should exist for the run, expire with it, and have no path to your cloud control plane. A testing tool with persistent admin credentials is a liability with a license.",
        "**Evidence retention with access control.** Every stored response is proof and also potentially sensitive — session tokens, personal data from an exposure finding. Retain long enough to retest, short enough to be defensible, and restrict reads to the people fixing or verifying.",
        "**A kill switch a human can pull.** One command stops every probe, everywhere, immediately. If stopping a run requires opening a ticket with the vendor, you do not have a kill switch; you have a suggestion box.",
      ],
    },
    { type: "h2", text: "The evidence checklist for buyers" },
    {
      type: "p",
      text: "**Evaluate any platform — ours included — at the unit of a single finding.** Demos are stagecraft; one finding walked end to end is a unit test of the entire pipeline. Take the best finding in a report and demand all seven of these:",
    },
    {
      type: "ul",
      items: [
        "**The trigger.** What made the system look here — a link in the site map, a pattern from an earlier finding, a response anomaly? If nobody can answer, the finding may be real but the process is not.",
        "**The raw request.** Full verb, path, headers and body — not a paraphrase. You should be able to paste it into an HTTP client and get the same response.",
        "**The raw response.** The exact bytes that convinced the system the claim is true, with the confirming part identified.",
        "**The chain, if there is one.** How finding A enabled finding B, each hop with its own request and response. A chain described only in prose is a story.",
        "**The blast radius.** What the finding reaches — which data, which roles, which environments — and how the system knows. Radius asserted without evidence is a severity score with adjectives.",
        "**The fix, concretely.** A remediation phrased as a change to a file, a configuration or a dependency. Prose that says `Severity: High` is work you still have to do.",
        "**The retest definition.** The exact replay that would close the finding, agreed before the fix merges. Closure without a defined replay is a closing argument, not a process.",
      ],
    },
    {
      type: "callout",
      tone: "acid",
      title: "The one-question vendor test",
      text: "Ask the vendor to walk one finding end to end, live, on a target you control — raw request to raw response, including why the response proves the claim. If the walkthrough cannot do that, nothing else in the deck matters. We're pre-launch: we're building Harch to pass that walk, and until we can, we won't pretend we already have.",
    },
    {
      type: "p",
      text: "The term will get muddier before it gets clearer, because it sells. Your defense is definitional: penetration testing has a published meaning — scoped, authorized, evidence-producing — and a system either performs that activity or it does not. Demand the walkthrough. Count only what reproduces. And when you evaluate vendors, hold us to it too — our [guide to evaluating AI pentesting vendors](/resources/choosing-an-ai-pentesting-platform) was written to be used against us.",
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
    {
      label: "OWASP — API Security Top 10",
      href: "https://owasp.org/API-Security/",
    },
    {
      label: "OWASP — Top 10 for LLM Applications",
      href: "https://owasp.org/www-project-top-10-for-large-language-model-applications/",
    },
  ],
  faq: [
    {
      q: "Is AI pentesting the same as vulnerability scanning?",
      a: "No. A scanner matches known signatures against known surface and cannot decide to follow a lead; an agentic pentest selects its next action under uncertainty within the scope you authorize. If a tool cannot explain why it probed what it probed, it is a scanner regardless of what the label says.",
    },
    {
      q: "Can it replace human pentesters?",
      a: "It replaces human hours on the automatable half — repetitive probing, evidence capture, retesting — not human judgment on business logic, intent or novel exploitation. Treat any full-replacement claim as a prompt for the walkthrough above: one finding, end to end, plus the question of what the system does not do yet.",
    },
    {
      q: "Does running an AI pentest put my data at risk?",
      a: "Any pentest touches data — that is the point of the exercise. What makes it defensible is the control set: scope enforced in code, rate limits, isolated expiring credentials, controlled evidence retention, a kill switch. Demand the mechanism behind each one, not the policy document.",
    },
    {
      q: "What is the difference between AI pentesting and AI security testing?",
      a: "AI pentesting attacks your application with an AI agent. AI security testing attacks the AI inside your application — prompt injection, context leakage, excessive agency in your LLM features. Both matter; they are different engagements with different evidence. See the table above before you read a proposal either way.",
    },
  ],
  related: [
    {
      href: "/resources/continuous-penetration-testing",
      label: "Continuous pentesting, proven by retesting",
      note: "The operating model this unlocks",
    },
    {
      href: "/resources/choosing-an-ai-pentesting-platform",
      label: "How to evaluate an AI pentesting vendor",
      note: "Questions to ask, us included",
    },
    {
      href: "/products/black-box-pentest",
      label: "Black-box pentest",
      note: "How Harch applies this",
    },
  ],
};

export default article;
