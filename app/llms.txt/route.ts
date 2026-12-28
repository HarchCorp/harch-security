import { SITE } from "@/lib/site";
import { GUIDES, WRITING } from "@/lib/content/articles";

/* llms.txt — the machine-readable front door for answer engines (GEO).
   v1 served one (chantier 118); the v2 rewrite lost it. Every line below is
   a fact verifiable on the site itself — the honesty rules apply here too.
   v3 (chantier 179): the research section indexes EVERY writing piece and
   field guide, generated from the article data itself — the index can
   never drift from what the site actually serves. */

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
- Source of truth for what exists: https://${SITE.domain}/security

## The standard every finding is held to

- Prove before prioritizing: a finding counts only when reproduced end to end.
- Preserve the path: the chain — how it got in, what it reached — is the deliverable.
- Retest the fix: a finding closes when the replayed proof fails.

## Key pages

- Products — one platform, four ways in: https://${SITE.domain}/products
- Web app & API pentesting — agents attack your live app, every finding proven: https://${SITE.domain}/products/web-app-pentesting
- Black-box pentest — your live app, attacked from the outside: https://${SITE.domain}/products/black-box-pentest
- White-box pentest — your code, read like an attacker: https://${SITE.domain}/products/white-box-pentest
- One-time pentest — one engagement, one report, one retest (the sample report lives here): https://${SITE.domain}/products/pentest
- Cloud security — a read-only check of your cloud, ranked by attack paths: https://${SITE.domain}/products/cloud-security
- PR review — every pull request checked before it ships: https://${SITE.domain}/products/pr-review
- Agents — findings over MCP, fixes drafted where you code: https://${SITE.domain}/products/agents
- Attack — the product family in one page: https://${SITE.domain}/attack
- Defend (preview) — spots AI agents attacking your app: https://${SITE.domain}/defend
- How it works — from a URL to a verified fix: https://${SITE.domain}/how-it-works
- Integrations — GitHub, Slack, Linear, Jira and MCP: https://${SITE.domain}/integrations
- Compare — the four ways to test your security, the seven questions to ask of any test: https://${SITE.domain}/compare
- Solutions — by need, by company, by industry: https://${SITE.domain}/solutions
- Demo — replay one run end to end, then operate the agent's desk yourself: interrogate the corpus with a real query grammar, verify the evidence chain from the bytes (SHA-256, in your browser), argue any finding's CVSS 3.1 severity leg by leg; book the walkthrough: https://${SITE.domain}/demo
- Security & trust — what Harch touches, stores and never does: https://${SITE.domain}/security
- About: https://${SITE.domain}/about
- Enterprise: https://${SITE.domain}/enterprise
- Government: https://${SITE.domain}/government
- Partner program: https://${SITE.domain}/partner

## Research

- The research page — writing, the proof standard v0.1, the finding format, the demonstration corpus: https://${SITE.domain}/blog
- Field guides (vendor-neutral, with primary sources): https://${SITE.domain}/resources
- RSS feed: https://${SITE.domain}/blog/feed.xml

### Notes from the lab — the writing, every piece indexed

${WRITING.map((a) => `- ${a.title} — ${a.dek}: https://${SITE.domain}/blog/${a.slug}`).join("\n")}

### Field guides — vendor-neutral, primary sources attached

${GUIDES.map((a) => `- ${a.title} — ${a.dek}: https://${SITE.domain}/resources/${a.slug}`).join("\n")}

## Open source

- This website is open source, and the demonstration corpus (every illustrative number on the site) lives in the same public repo, versioned in git: ${SITE.repo}
- Contact: ${SITE.email}
`;

  return new Response(body, {
    headers: { "Content-Type": "text/plain; charset=utf-8" },
  });
}
