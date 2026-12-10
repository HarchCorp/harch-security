# 00 — Founder Context and Decision Register

> Single source of truth for strategic decisions. Confirmed items are founder
> decisions; open items must not be invented. Update only with real evidence.

## The company

Harch Security is the first business of HarchCorp: an AI-native cybersecurity
company initially operating from Morocco, with international ambitions
(Europe, Middle East, North America — long term).

Strategic principle: **GLM-first. Harch-owned infrastructure. Controlled
provider independence.**

The company is not a conventional consultancy with AI tooling: the AI workforce
is the operational workforce, running inside Harch-owned software. Customers
purchase cybersecurity outcomes, not access to agents.

## Confirmed founder decisions (must be preserved)

| Dimension | Decision |
|---|---|
| Parent organization | HarchCorp |
| First business | Harch Security |
| Company identity | AI-native cybersecurity company |
| Intelligence foundation | GLM-first (subject to contractual validation) |
| Operational workforce | Specialized AI-agent organization inside the platform |
| Core software asset | Proprietary Harch Platform |
| Customer proposition | Concrete cybersecurity outcomes |
| Initial geography | Morocco |
| Long-term ambition | International |
| Platform stage 1 | Internal production infrastructure (this release) |
| Platform stage 2 | Controlled customer-facing functionality |
| Platform stage 3 | Proprietary commercial security products |
| Model independence | Harch-owned gateway abstraction; no uncontrolled switching |
| Model failover | Never without explicit policy authorization |
| Client isolation | Foundational requirement |
| Evidence | Traceable and verifiable |
| Quality | Independent validation; separation of duties |
| Commercial model | Services first, products progressively |

## Open decisions (do not invent answers)

- Exact first commercial service and initial pricing
- Final first customer segment
- Legal incorporation and ownership structure; initial capital
- Final hosting and data-residency strategy
- PASSI qualification strategy
- Commercial launch date
- Alternative model providers (none selected; none added)
- Enterprise contractual arrangements

## Mandatory engineering constraints (this phase)

1. No real customer data in any system — synthetic fixtures only.
2. No production GLM API calls; the GLM connector is disabled by default.
3. No alternative providers. No automatic failover — operations pause safely.
4. Agent permissions enforced by infrastructure, never by prompts.
5. Model outputs are drafts until human validation.
6. No commercial claims of capabilities that do not exist.
7. Purchases, public deployment and contractual commitments require explicit
   founder authorization (out of scope for engineering).

## Z.ai contractual dependency

The consolidated Z.ai contractual inquiry (permitted defensive security use
cases, qualification restrictions, decision-making restrictions, disclosure,
international transfer, retention, SLAs, model continuity, binding
clarification) is a **blocking dependency for commercial activation** of the
GLM connector. Engineering proceeds with the mock provider. See
`docs/06_ZAI_DEPENDENCY_REGISTER.md`.

## Site workstream — v3 market-parity build (2026-11-29)

Decision: the public site (harchsecurity.tech) moves from the v1 one-pager to
the full market-parity corporate site — 216 pages, EN/FR with strict 1:1
parity, deployed on Vercel from `main`.

- Information architecture merged from reverse-engineering the public sites of
  Palo Alto Networks, CrowdStrike and Cloudflare
  (docs/ia-research-three-leaders.md), normalized into the Harch URL system
  (docs/architecture.md).
- URL system: `/en` + `/fr` · products (7 groups, 31 capabilities) · solutions
  (8) · industries (9) · services (9) · resources + glossary (26 terms) ·
  partners (3) · company (4) · legal (2) · get-started. Vercel `cleanUrls`;
  sitemap with EN/FR alternates and `x-default` → EN.
- Generator ships in-repo at `site/src/harch/` (deterministic data modules):
  `python3 build_site.py` rebuilds the tree, `python3 build_dictionary.py`
  regenerates docs/en-fr-dictionary.md (160-entry EN/FR register).
- Content policy unchanged: no invented customers, prices, certifications,
  partners or press anywhere on the site (engineering constraint 6 above).
