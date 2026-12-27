import type { ArticleData } from "@/lib/types";

const article: ArticleData = {
  slug: "cloud-attack-path-analysis",
  kind: "guide",
  category: "FIELD GUIDE / CLOUD",
  title: "Cloud attack paths: map the route, not the alert count.",
  dek: "Thousands of disconnected misconfiguration alerts change no decisions; the same facts, joined into routes an attacker can actually walk, tell you exactly what to fix first.",
  date: "2026-12-16",
  readingMinutes: 9,
  keyPoints: [
    "A standalone alert — public bucket, over-privileged role, open port — carries almost no risk information until you know what can reach it and what it reaches.",
    "An attack path is a chain of nodes (exposure → identity → permission → data) joined by edges (trust relationships, network reachability, credential availability).",
    "Graph joins are hypotheses. A path becomes a finding only when every hop is verified with evidence you can replay.",
    "Rank paths by external reachability and by cost of the cut: one fix at a choke point beats forty fixes that sever one route each.",
    "The durable cuts are structural: short-lived credentials, IMDSv2 required, permission boundaries, explicit denies on crown jewels.",
  ],
  sections: [
    { type: "h2", text: "The alert that tells you nothing" },
    {
      type: "p",
      text: "**A public S3 bucket alert means almost nothing on its own.** It becomes a decision only when you know what the bucket holds, which identities can write to it, and what an attacker can use to reach them.",
    },
    {
      type: "p",
      text: "Your dashboards count findings; attackers follow routes. A counter tells you how many doors are unlocked, not which unlocked door leads to the vault. Cloud programs fail quietly in that gap: teams triage by severity score while the route that matters is split across four tools that never talk to each other.",
    },
    {
      type: "p",
      text: "Picture a quarterly review you have probably sat through: a four-digit count of open findings, a few dozen closed last quarter, no one able to say whether the finding on a route to production data was ever ranked. The numbers are illustrative; the shape is not. The unit of work is wrong, so the effort does not compound.",
    },
    {
      type: "p",
      text: "No matter how precisely an alert fires, it cannot tell you:",
    },
    {
      type: "ul",
      items: [
        "**Reachability** — whether anything an attacker actually controls can touch the exposure, or whether it sits behind authentication, network boundaries, or both.",
        "**Blast radius** — which identities, roles and services the exposure puts within reach, and what those can do once reached.",
        "**Target value** — what data or systems sit at the end of the chain the exposure starts.",
        "**Fix leverage** — whether closing it breaks one route or three hundred.",
      ],
    },
    { type: "h2", text: "Anatomy of an attack path" },
    {
      type: "p",
      text: "An attack path is a chain of nodes joined by edges, and in cloud environments it almost always reads the same direction: exposure → identity → permission → data. The nodes are things that exist in your account. The edges are the relationships between them, and the edges are where the interesting work lives: a trust policy that says who may call `sts:AssumeRole` on a role, a security group that says what may talk to what, a metadata service that says where credentials are available.",
    },
    {
      type: "p",
      text: "Two properties make the representation useful. It is joinable: exposures, roles, network rules and data become nodes in one graph, regardless of which tool found them. And it is directional: a path reads from the attacker's side — something they control, through what they can reach, to what they can take.",
    },
    {
      type: "table",
      head: ["Node", "Examples", "How you observe it"],
      rows: [
        ["Exposure", "Unauthenticated API route, SSRF-capable endpoint, public load balancer, world-readable bucket", "External scanning, config inventory, live probing"],
        ["Identity", "EC2 instance profile, ECS task role, CI role via OIDC, long-lived IAM user", "IAM listings, IAM Access Analyzer findings, CloudTrail role usage"],
        ["Permission", "`s3:GetObject`, `sts:AssumeRole`, `secretsmanager:GetSecretValue`", "Policy documents, IAM Access Analyzer policy evaluation"],
        ["Data", "Customer export bucket, secrets in Parameter Store, production database credentials", "Data classification, resource tags, where the application actually reads"],
      ],
      caption: "Four node types account for nearly every cloud attack path; the edges are what turn them into a path.",
    },
    { type: "h3", text: "One fictional service, four quiet alerts" },
    {
      type: "p",
      text: "What follows is a fictional checkout service, invented for this guide and labeled as such — assembled from failure patterns that recur in real environments. It exposes `POST /api/v1/webhooks`, unauthenticated, which fetches a URL supplied in the request body. It runs on EC2 under an instance profile whose role carries `s3:GetObject` on a bucket of customer export files. The instance still answers IMDSv1. Its security group allows all egress, which nobody flagged because unrestricted egress is the default, not the exception.",
    },
    {
      type: "p",
      text: "Read each alert on its own and you get four moderate tickets: an SSRF in a webhook handler, an over-broad role, IMDSv1 still enabled, unrestricted egress. Read the chain and you get one incident: an unauthenticated request to a single endpoint returns temporary credentials for a role that can read your customers' exports. The chain is the finding. The alerts were only its parts.",
    },
    {
      type: "ul",
      items: [
        "**Exposure.** `POST /api/v1/webhooks` accepts any URL and fetches it — no authentication, no allowlist on the host.",
        "**Traversal.** The fetch reaches the instance metadata service at `169.254.169.254`, because IMDSv1 answers a plain GET.",
        "**Identity.** The metadata service hands back the instance profile's temporary credentials: an access key, a secret key, a session token.",
        "**Permission.** The role carries `s3:GetObject` on the exports bucket, granted years ago by a policy nobody has re-read.",
        "**Data.** The attacker reads customer exports from anywhere on the internet — and the logs record the role, not the attacker.",
      ],
    },
    {
      type: "code",
      lang: "http",
      code: `POST /api/v1/webhooks HTTP/1.1
Host: checkout.acme.example
Content-Type: application/json

{"callback_url": "http://169.254.169.254/latest/meta-data/iam/security-credentials/checkout-role"}`,
      caption: "Illustrative only — the request that turns a webhook into a role. Fictional service, real technique.",
    },
    {
      type: "callout",
      tone: "acid",
      title: "Paths are hypotheses until verified",
      text: "A graph join says this route should work. It becomes a finding only when each hop is proven: the endpoint really answers unauthenticated, the metadata service really returns live credentials, the role really can call `s3:GetObject` on that bucket. An unverified path is a lead; a verified path is evidence. We're building Harch so that every path we report ships with the request and response that prove each hop — and a lead we cannot prove gets labeled as one, not promoted.",
    },
    { type: "h2", text: "Ranking: what is reachable, and how cheap is the cut" },
    {
      type: "p",
      text: "Once paths exist as first-class objects, ranking stops being a severity ritual. Two questions carry nearly all the weight, and neither of them appears on a standard dashboard.",
    },
    {
      type: "ul",
      items: [
        "**Reachability from outside.** Does the first hop start at something an unauthenticated attacker can touch — a public hostname, an open bucket, an unauthenticated route? A path that begins inside a private subnet is a different risk than one that begins at the internet, even if both end at the same bucket.",
        "**Cost of the cut.** What happens to the route if you fix one node? A single change — a hop limit, a role split, an explicit deny — that severs forty verified routes beats forty fixes that sever one each.",
      ],
    },
    {
      type: "p",
      text: "**A choke point is where the graph narrows, not where the alert count peaks.** Shared roles assumed by thirty services, flat security groups, a CI role that can deploy to every environment — these nodes have the highest fan-in and fan-out, so cutting them changes the most routes per unit of work. They are also the fixes that require coordination, which is why nobody touches them until a path makes the cost visible.",
    },
    { type: "h2", text: "The graph mindset, as a process" },
    {
      type: "p",
      text: "You can run this discipline with a spreadsheet and a weekend, or with tooling that never sleeps. The order matters more than the tooling.",
    },
    {
      type: "steps",
      title: "From alerts to cuts, in six moves",
      steps: [
        {
          title: "Attach a read-only role",
          text: "Create an audit role with read-only visibility into IAM, network and resource metadata — an AWS `SecurityAudit`-style managed policy is a reasonable template. No write actions, no data reads: you are mapping topology, not mining contents.",
        },
        {
          title: "Build the graph",
          text: "Ingest accounts, roles, trust policies, security groups, endpoints, buckets and the policies that bind them. Edges come from trust (who can assume what), routing (what can reach what) and credential availability (where tokens live and for how long).",
        },
        {
          title: "Correlate with live findings",
          text: "Overlay what scanners and live tests tell you: which exposures are reachable today, which endpoints answer unauthenticated, which SSRF primitives exist. A graph without live findings is a map of doors; you want the ones that open.",
        },
        {
          title: "Rank the paths",
          text: "Order by external reachability first, data value second, hop count third. Fewer hops means less that has to go right for the attacker, so short paths to valuable data lead the list.",
        },
        {
          title: "Cut at choke points",
          text: "Choose the fixes that sever the most verified routes for the least blast radius: one permission boundary, one explicit deny, one role split. Sequence them so each cut is measurable.",
        },
        {
          title: "Retest, then keep the graph current",
          text: "Re-run the verification after the fix lands. If the chain still completes, the cut was cosmetic; if it fails at the expected hop, you have proof, not opinion, that the fix worked.",
        },
      ],
    },
    {
      type: "table",
      head: ["", "Counter dashboard", "Ranked paths"],
      rows: [
        ["Unit of work", "One finding at a time", "One route at a time"],
        ["Question it answers", "How many open issues do we have?", "Which live routes reach data, and in what order do we cut them?"],
        ["Prioritization logic", "Severity of each alert in isolation", "Reachability and cost of the cut"],
        ["Typical failure", "Backlog fatigue; the critical chain hides inside the count", "Stale graph; unverified edges presented as fact"],
        ["Serves best", "Compliance and audit reporting", "Engineering and risk decisions"],
      ],
      caption: "Counting and routing are different jobs; only one of them produces a fix order.",
    },
    { type: "h2", text: "Hardening the choke points" },
    {
      type: "p",
      text: "You do not need to close every alert to break the routes. Cloud attack paths funnel through a small set of structural narrows, and hardening those narrows is cheap relative to what it severs.",
    },
    {
      type: "ul",
      items: [
        "**Short-lived credentials.** Instance roles and OIDC sessions measured in hours, not long-lived access keys in environment variables or CI secrets that outlive the engineer who created them. A leaked token then has an expiry, not a pension.",
        "**Require IMDSv2 everywhere.** `HttpTokens: required`, hop limit 1. A plain GET from an SSRF no longer reaches the metadata service — this is the mitigation AWS documents for exactly the chain above. It closes the route; it does not fix the SSRF, so fix the SSRF too.",
        "**Permission boundaries and SCPs.** Cap what any role can ever do, regardless of what its inline policies say. Effective permission is the intersection of policy and boundary, so a generous `s3:GetObject` grant stops mattering when the boundary omits the bucket — the alert stays, the path dies.",
        "**Explicit denies on crown jewels.** IAM is deny-by-default; the move is adding `Deny` statements that survive future over-broad allows. An explicit deny overrides an allow, so one well-scoped deny on the resource that matters most is a permanent cut.",
        "**One role per workload, scoped to one prefix.** Shared `developer` and `app-readonly` roles are choke points you built and handed over. An `GetObject` scoped to the prefix the service actually reads shrinks every path that ends at data.",
      ],
    },
    {
      type: "code",
      lang: "json",
      code: `{
  "Sid": "DenyAllExceptExportsWorker",
  "Effect": "Deny",
  "Principal": "*",
  "Action": "s3:GetObject",
  "Resource": "arn:aws:s3:::acme-customer-exports/*",
  "Condition": {
    "ArnNotEquals": {
      "aws:PrincipalArn": "arn:aws:iam::123456789012:role/exports-worker"
    }
  }
}`,
      caption: "A bucket-policy deny that only the exports-worker role survives. Future over-broad allows die here.",
    },
    {
      type: "p",
      text: "None of this is new knowledge. The attacker's side of the ledger is cataloged in [MITRE ATT&CK](https://attack.mitre.org/) — harvesting credentials from the cloud instance metadata API is `T1552.005`, and abuse of valid accounts is `T1078`. The defender's side maps to the [CIS Controls](https://www.cisecurity.org/controls) — Control 3, data protection; Control 6, access control management — and the IMDSv2 specifics are in [AWS's documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html). Path mapping is the discipline of reading known techniques against your actual topology, not against a checklist.",
    },
    {
      type: "p",
      text: "Start smaller than you think: one account, one read-only role, the identity and trust graph, and a single question — which of these routes can an outsider actually walk? We're building Harch to answer that continuously, with every hop proven by evidence. The graph mindset costs nothing to adopt, and it pays the first time a medium-severity SSRF turns out to sit on a route to customer data.",
    },
  ],
  sources: [
    {
      label: "AWS — Configure instance metadata service for EC2 (IMDSv2)",
      href: "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html",
    },
    {
      label: "AWS — Permissions boundaries for IAM entities",
      href: "https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html",
    },
    {
      label: "AWS — STS AssumeRole API reference",
      href: "https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html",
    },
    { label: "MITRE — ATT&CK knowledge base", href: "https://attack.mitre.org/" },
    { label: "CIS — CIS Controls", href: "https://www.cisecurity.org/controls" },
  ],
  faq: [
    {
      q: "Is this just CSPM with a graph view?",
      a: "Most CSPM products evaluate resources against benchmark checks; a path engine joins reachability, identity, permissions and data into routes, then verifies them. The unit of output is different: a check that failed, versus a route that was proven walkable. Some CSPMs are adding path features — ask whether the result is a verified chain or two correlated alerts.",
    },
    {
      q: "Do I need to grant write access to build the graph?",
      a: "No. A read-only audit role with view permissions on IAM and resource metadata is enough to map topology. Proving live routes touches your application endpoints — an unauthenticated request, a metadata fetch — never your cloud control plane. If a tool asks for write permissions to map your estate, ask what it plans to change.",
    },
    {
      q: "Does IMDSv2 fix SSRF?",
      a: "No. It removes the metadata service as a cheap target for the common SSRF pattern, by requiring a PUT-based token and honoring a hop limit of one. The SSRF itself still exists and still needs a fix — you have closed one route, not the vulnerability. Anyone implying otherwise is overselling a mitigation.",
    },
    {
      q: "How often should the graph be rebuilt?",
      a: "Whenever topology can have changed — continuously, in a normal engineering organization. Roles, trust policies, endpoints and buckets drift with every deploy. A quarterly graph is a screenshot of an estate that no longer exists; the value is in the diff between today and yesterday.",
    },
  ],
  related: [
    {
      href: "/resources/choosing-an-ai-pentesting-platform",
      label: "How to evaluate an AI pentesting vendor",
      note: "The same skepticism, pointed at sellers",
    },
    {
      href: "/resources/continuous-penetration-testing",
      label: "Continuous pentesting",
      note: "Why an annual test is a snapshot, not a posture",
    },
    {
      href: "/products/cloud-security",
      label: "Cloud attack paths in Harch",
      note: "What we're building toward — and what it isn't",
    },
  ],
};

export default article;
