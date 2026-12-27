import { SITE } from "@/lib/site";

/* llms.txt — the machine-readable front door for answer engines (GEO).
   v1 served one (chantier 118); the v2 rewrite lost it. Every line below is
   a fact verifiable on the site itself — the honesty rules apply here too. */

export const dynamic = "force-static";

export function GET() {
  const body = `# Harch Security

> Autonomous offensive security agents: they attack your applications, APIs,
> code and cloud like a real adversary, chain findings into attack paths, and
> prove every finding with evidence you can replay yourself.

Harch Security is an AI-native offensive security company operated by ${SITE.operator}
and founded by Amine Harchelkorane — global from day one: offense is universal,
and so is the standard of proof.
The company is pre-pilot and says so in writing. Facts on this site are
verifiable; nothing here claims a capability that does not exist yet.

## Current state (honest)

- Pre-pilot: the attack engine and the proof format are in active development.
- Pilot cohort 01 opens early 2027 — engagements are read-only and scoped in writing.
- Certifications: none yet. Announced the day they hold, not before.
- No invented customers, benchmarks or integrations. Mocks are labeled illustrative.
- Source of truth for what exists: https://${SITE.domain}/status

## The standard every finding is held to

- Prove before prioritizing: a finding counts only when reproduced end to end.
- Preserve the path: the chain — how it got in, what it reached — is the deliverable.
- Retest the fix: a finding closes when the replayed proof fails.

## Key pages

- Platform — one platform, four ways in: https://${SITE.domain}/platform
- The console — the operator's workspace: the engagement alive at a glance, the runs with their journal player, the findings queue with its filters, the evidence store with its verify walk, the agent roster, the boundary object. A working reference implementation — Meridian is fictional, the engine underneath is real and open source: https://${SITE.domain}/console
- The walkthrough — the demo: replay one finding's evidence, read the console, book a live session: https://${SITE.domain}/demo
- The run record — one autonomous operation end to end: the map, the probe log, the dropped candidates, the investigation, the filing, the watch: https://${SITE.domain}/runs/run-041
- The engagement desk — the customer's side of the record, a working reference implementation: define and authorize the scope, follow the operation, review and challenge findings, receive the evidence package, export it, watch every retest. Meridian is fictional; the workflow is the format being built for cohort 01: https://${SITE.domain}/desk
- The lab — the published foundations: the proof standard v0.1, the finding format, the demonstration corpus: https://${SITE.domain}/lab
- Compare — the four ways to test your security, the seven questions to ask of any test: https://${SITE.domain}/compare
- How it works — from a URL to a verified fix: https://${SITE.domain}/how-it-works
- Solutions — startups, security teams, engineering teams, enterprise: https://${SITE.domain}/solutions
- Security & trust — what Harch touches, stores and never does: https://${SITE.domain}/security
- Platform status — what exists, what's next, what's planned: https://${SITE.domain}/status
- About: https://${SITE.domain}/about
- Contact — the founder reads everything: https://${SITE.domain}/contact

## Writing

- Essays and field guides: https://${SITE.domain}/writing
- Field guides (vendor-neutral, with primary sources): https://${SITE.domain}/guides
- RSS feed: https://${SITE.domain}/writing/feed.xml

## Open source

- This website is open source, and the demonstration corpus (every illustrative number on the site) lives in the same public repo, versioned in git: ${SITE.repo}
- Contact: ${SITE.email}
`;

  return new Response(body, {
    headers: { "Content-Type": "text/plain; charset=utf-8" },
  });
}
