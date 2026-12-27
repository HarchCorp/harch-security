import type { ArticleData } from "@/lib/types";

const article: ArticleData = {
  slug: "ssrf-the-door-to-your-cloud",
  kind: "writing",
  category: "NOTES FROM THE LAB / SSRF",
  title: "SSRF: the door that opens onto your cloud.",
  dek: "A single unvalidated URL fetch can quietly hand an attacker the keys to your metadata, and from there, your data.",
  date: "2026-12-15",
  readingMinutes: 10,
  keyPoints: [
    "SSRF is a borrowed network position. The fetch itself is valid behavior; the damage comes from everything your server can reach that the attacker cannot.",
    "The cloud metadata endpoint turned SSRF from a recon bug into an identity bug: instance credentials sit one hop from any server-side fetch primitive.",
    "IMDSv2 — PUT a session token first, honor a hop limit — breaks the bare-GET primitive. It does not touch an SSRF with request-write control. It is a seatbelt, not a brake.",
    "The ethical proof of a metadata SSRF is the credential **name**, never the credential. An agent that exfiltrates live keys has failed at security, not succeeded at testing.",
    "No single control fixes SSRF. The stack: egress deny-by-default, a fetch tier with no credentials, IMDSv2 required, resolve-then-pin URL validation at the network layer.",
  ],
  sections: [
    { type: "h2", text: "The feature that fetches" },
    {
      type: "p",
      text: "Server-side request forgery — [CWE-918](https://cwe.mitre.org/data/definitions/918.html) — is what happens when your backend fetches a URL that the request controls. Webhooks, URL previews, PDF renderers, image importers, `import from URL` buttons: every one of them is a fetch primitive handed to whoever can reach the endpoint.",
    },
    {
      type: "p",
      text: "The harm is not the fetch. The harm is the network position it borrows. Your application server can reach things an internet attacker cannot: internal admin panels, databases without public endpoints, and — the one that changed the economics of the whole class — the cloud instance metadata service.",
    },
    {
      type: "p",
      text: "That is the mental model worth keeping: **the internet-facing feature is a door, and SSRF is what happens when the door opens onto your interior network.** The question for every feature that fetches is not **will users abuse this** — it is **what does the fetching box sit next to**.",
    },
    { type: "h2", text: "One illustrative webhook" },
    {
      type: "p",
      text: "Our fictional demo target again: Meridian, a checkout service at `checkout.meridian.shop` that exists only in these notes. The service exposes `POST /api/v1/webhooks` so merchants can register a delivery callback. It takes a `url` field and fetches it server-side to confirm the endpoint answers. There is no allowlist on the host and no scheme restriction — a webhook has to work with whatever URL the merchant supplies, after all.",
    },
    {
      type: "code",
      lang: "http",
      code: `POST /api/v1/webhooks HTTP/1.1
Host: checkout.meridian.shop
Cookie: session=<attacker-owned-test-account>
Content-Type: application/json

{ "url": "http://169.254.169.254/latest/meta-data/iam/security-credentials/" }

HTTP/1.1 200 OK
{ "registered": true, "probe_status": 200,
  "probe_body": "checkout-task-role" }`,
      caption: "Illustrative only — fictional service. The webhook handler helpfully echoes what it fetched; the echo is a convenience, not a requirement.",
    },
    {
      type: "p",
      text: "Read what came back. `169.254.169.254` is the link-local address of the EC2 instance metadata service, and the response body — `checkout-task-role` — is the name of the IAM role attached to the instance. One more fetch, the same path plus the role name, returns live temporary credentials: an access key, a secret key, a session token, and an expiration measured in hours.",
    },
    {
      type: "p",
      text: "The echo makes the primitive comfortable, but it is not required. In a blind variant the attacker registers two webhooks: one pointing at the metadata path, one pointing at a host they control, and the interior fetch's effect is confirmed out-of-band — by timing, by error messages, by whether the second callback fires. **Blind is not safe**; it is only quieter.",
    },
    {
      type: "p",
      text: "Note the escalation shape, because it is the shape that matters: an unauthenticated-or-low-privilege request becomes network position, network position becomes cloud identity, and identity becomes data. The SSRF was the only bug. Everything after it was configuration waiting to be borrowed.",
    },
    { type: "h2", text: "Why 169.254.169.254 changed everything" },
    {
      type: "p",
      text: "Before cloud metadata, SSRF was mostly a reconnaissance bug: scan interior ports, read interior services, maybe pivot. The metadata service changed the math because it sits on every EC2 instance, answers without authentication under IMDSv1, and — critically — hands out the credentials of the instance's IAM role to anyone who can issue a GET. **Before metadata, SSRF was a recon bug. After metadata, SSRF became an identity bug.**",
    },
    {
      type: "ul",
      items: [
        "**IAM role credentials.** The attached instance profile's access key, secret key and session token — the keys your application uses for S3, KMS, DynamoDB, everything the role allows.",
        "**User data.** The instance's startup script, which too often contains bootstrap secrets that were supposed to be temporary.",
        "**Network topology.** MAC addresses, subnet IDs, local IPv4s — the map an attacker needs to make the next hop count.",
        "**Instance identity documents.** Signed descriptions of the instance, useful for forging provenance against APIs that trust them.",
      ],
    },
    {
      type: "p",
      text: "So the severity of any SSRF is now a function of what identity sits within one hop of the fetch primitive. A URL-preview feature on a box with an over-privileged role is not a low-severity nuisance; it is unauthenticated role assumption with extra steps.",
    },
    { type: "h2", text: "IMDSv2, the seatbelt" },
    {
      type: "p",
      text: "AWS's answer is IMDSv2: a session-oriented metadata service. No more bare GETs — you mint a token first, with a PUT and a TTL header, and every metadata request has to carry it. The exchange looks like this:",
    },
    {
      type: "code",
      lang: "http",
      code: `# Step 1 — mint a session token (PUT, with a TTL header)
PUT /latest/api/token HTTP/1.1
Host: 169.254.169.254
X-aws-ec2-metadata-token-ttl-seconds: 21600

HTTP/1.1 200 OK
<session-token>

# Step 2 — the metadata request must now carry it
GET /latest/meta-data/iam/security-credentials/ HTTP/1.1
Host: 169.254.169.254
X-aws-ec2-metadata-token: <session-token>`,
      caption: "The IMDSv2 handshake. The token response also honors a hop limit — one by default — so tokens do not survive being relayed from another host.",
    },
    {
      type: "p",
      text: "Why does this break the naive SSRF? Because the typical fetch primitive issues a bare GET: a `fetch(url)` where the attacker controls the URL but not the method or headers. It cannot mint the token, so every metadata request dies at the token check. The hop limit adds a second wall — a token relayed through the attacker's own server does not arrive with enough hops left.",
    },
    {
      type: "p",
      text: "Now the limits. If the primitive gives the attacker **request-write control** — control over the method, the headers, or the ability to steer the request through redirects that preserve both (a `307` carries method and headers along) — they can mint the token and replay it. IMDSv2 raises the bar for the common case; it does not repair the fetch primitive, and it does nothing about every other interior service the primitive can still reach.",
    },
    {
      type: "callout",
      tone: "warn",
      title: "Required, not sufficient",
      text: "Set `HttpTokens: required` and a hop limit of 1 on every instance — [AWS documents](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html) this as the mitigation for exactly the chain above. Then keep going: the SSRF still exists, and the fetch box can still reach everything its security groups allow. IMDSv2 is the seatbelt. You still need the brake — fix the fetch.",
    },
    { type: "h2", text: "The reasoning we are encoding" },
    {
      type: "p",
      text: "Here is how we are teaching Harch's agents to approach SSRF — the procedure we are encoding, stated as direction rather than shipped capability. The discipline is the same one a careful human tester follows, made repeatable:",
    },
    {
      type: "steps",
      title: "How an agent should prove an SSRF",
      steps: [
        {
          title: "Inventory the fetch primitives",
          text: "Find every feature where the request influences a server-side fetch — URL fields, importers, renderers, proxy endpoints. The primitive is the capability; everything else is consequences. One endpoint with method-and-header control outranks ten bare-GET preview features.",
        },
        {
          title: "Characterize the control surface",
          text: "Before firing anything: what schemes does the primitive accept, does it follow redirects, can the request influence method or headers? Request-write control changes the severity math completely — it is the difference between an SSRF and an SSRF that defeats IMDSv2.",
        },
        {
          title: "Probe the interior without side effects",
          text: "Use targets that answer and change nothing: a canary host the agent owns, an internal health endpoint that returns a status and an empty body. Never point the primitive at anything stateful — the point is reach, not interaction.",
        },
        {
          title: "Prove reach, not loot",
          text: "For the metadata service, the ethical proof is the role **name**, never the role's credentials. If the primitive returns `checkout-task-role`, the finding is fully proven: name disclosure demonstrates the exact hop that matters, without moving live keys across a boundary.",
        },
        {
          title: "Report the chain, not the request",
          text: "An SSRF's severity is the chain it unlocks. The report is the fetch primitive, what it reached, and what identity sits one hop beyond it — so the reader can prioritize by consequence, not by endpoint count.",
        },
      ],
    },
    {
      type: "callout",
      tone: "acid",
      title: "Proof without exfiltration",
      text: "An agent that returns live credentials to its operator has already failed at security, no matter what it found. The credential itself is radioactive: copying it out multiplies the blast radius of the very bug you are reporting. We encode this as a hard rule for our own agents — **display the role name, never the secret** — and we intend to be held to it.",
    },
    { type: "h2", text: "Defense in depth, in order of leverage" },
    {
      type: "p",
      text: "No single control fixes SSRF, because the fetch is a feature. You stack controls until the primitive starves. Roughly in order of leverage:",
    },
    {
      type: "ul",
      items: [
        "**Egress deny-by-default.** Security groups and NACLs that allow only what the service actually calls. A webhook tier has no business reaching arbitrary interior services — or the internet directly.",
        "**A fetch tier with no credentials.** Put URL-fetching features on instances or containers with no instance profile at all. The most reliable way to keep an SSRF away from credentials is for the fetching box to have none.",
        "**IMDSv2 required, hop limit 1, everywhere.** Cheap, uniform, and it closes the one-GET pattern even where the fetch tier's design fails later.",
        "**Validate at the network layer, not just the app layer.** App-layer URL parsing is famously bypassable: redirects, alternative IP encodings (`0xA9FEA9FE` is the metadata address in hexadecimal), and DNS tricks all get around naive string checks.",
        "**Resolve, check, then pin.** Parse the URL, resolve DNS yourself, reject link-local (`169.254.0.0/16`), loopback and RFC 1918 addresses, then fetch the resolved IP — or use a proxy that does this in one step. Resolving twice — validate one answer, fetch another — is the DNS rebinding trap: the attacker's name server answers your validation with a safe IP and your fetch with the metadata address.",
        "**Allow-lists over deny-lists.** If the feature only ever calls a handful of webhook providers, egress should allow exactly those hosts and nothing else.",
      ],
    },
    {
      type: "p",
      text: "The [OWASP SSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) catalogs the full set, and [PortSwigger's SSRF materials](https://portswigger.net/web-security/ssrf) are the best structured walk-through of the bypass techniques. The short version is the one principle from the top of this note: a feature that fetches is a door, and the design question is what the door opens onto.",
    },
    { type: "h2", text: "The door is a feature" },
    {
      type: "p",
      text: "SSRF is not exotic; it is a feature-shaped bug. Every `paste a URL here` is a bet that your interior network is unreachable from the fetching box, and the metadata service quietly raised the stakes of that bet to **your cloud identity**. Nothing in this note is novel, and the Meridian story is fiction — the failure pattern it illustrates is the standard, public one from every cloud security curriculum.",
    },
    {
      type: "p",
      text: "The reasoning we are encoding is the tester's sequence: find the primitive, characterize its control, prove reach with the least evidence necessary, and report the chain rather than the endpoint. An agent that can do that against a fictional target like Meridian — and that refuses, by construction, to ever copy a credential — is doing SSRF testing the way it should be done. That is the bar we are building toward.",
    },
  ],
  sources: [
    { label: "CWE-918: Server-Side Request Forgery (SSRF)", href: "https://cwe.mitre.org/data/definitions/918.html" },
    {
      label: "AWS — Instance metadata and IMDSv2",
      href: "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html",
    },
    {
      label: "OWASP — SSRF Prevention Cheat Sheet",
      href: "https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html",
    },
    { label: "PortSwigger Web Security Academy — SSRF", href: "https://portswigger.net/web-security/ssrf" },
  ],
  faq: [
    {
      q: "Does IMDSv2 fix SSRF?",
      a: "No. It removes the metadata service as a cheap target for the common bare-GET pattern, by requiring a PUT-minted token and honoring a hop limit. The SSRF itself still exists and still reaches interior services — and this defense still loses to an attacker with method-and-header control. IMDSv2 closes one route to one target; fix the fetch primitive too.",
    },
    {
      q: "What is DNS rebinding, and do I need to care?",
      a: "It is the gap between validating a URL and fetching it. If your code resolves the hostname once to check the IP, then fetches by hostname again, the attacker's DNS server can answer the first query with a safe address and the second with `169.254.169.254`. If your SSRF validation resolves-then-fetches in two steps, you are exposed — resolve once, validate the IP, and pin the fetch to that IP, or use an egress proxy that does it atomically.",
    },
    {
      q: "If the response never reaches the attacker, is blind SSRF still dangerous?",
      a: "Yes. Blind SSRF still touches interior endpoints, and interior endpoints are frequently stateful — reset paths, admin actions, unauthenticated internal APIs. Out-of-band callbacks and timing differences also confirm reach without a returned body. Treat blind SSRF as a lower-bandwidth channel into your interior network, not as a non-finding.",
    },
  ],
  related: [
    {
      href: "/blog/anatomy-of-an-idor",
      label: "Anatomy of an IDOR",
      note: "The other bug that hides behind a valid request",
    },
    {
      href: "/blog/dependency-confusion",
      label: "Dependency confusion",
      note: "Trust resolved by name — this time in your build",
    },
    {
      href: "/products/cloud-security",
      label: "Harch cloud attack paths",
      note: "Where a proven SSRF fits in the route to data",
    },
  ],
};

export default article;
