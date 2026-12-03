# 09 — Engineering Backlog

> Ordered by priority. Nothing here is committed to a date.

## Blocking external dependencies

- [ ] Z.ai contractual clarification answered and reviewed (docs/06) —
      blocks GLM activation, real data, commercial launch.
- [ ] Legal incorporation and hosting/data-residency decisions.

## Platform (near-term, high value)

- [ ] Automated browser end-to-end suite (Playwright) codifying the manual
      golden path verified at delivery.
- [ ] 2FA and password reset flows before any non-developer access.
- [ ] Object storage for evidence binaries (current: hash + description).
- [ ] Durable background task scheduling (operator-triggered today).
- [ ] Report PDF export from FINAL reports.
- [ ] Engagement lifecycle beyond ACTIVE (CLOSED with constraints).
- [ ] Per-engagement model policy editor in the UI (registry exists; CRUD
      is service-level today).
- [ ] Knowledge infrastructure domain (organizational knowledge base).
- [ ] OpenTelemetry instrumentation when hosting lands.

## Model Gateway

- [ ] GLM connector wiring once contractual clearance is established
      (interface exists; enable-flag guard in place).
- [ ] Provider-reported token usage replacing chars/4 estimates.
- [ ] Verified GLM pricing table in the cost model (docs/05).
- [ ] Per-mission minute-level rate limiting if scale demands.

## Security hardening

- [ ] Dependency vulnerability scanning in CI.
- [ ] Session rotation on privilege change.
- [ ] Structured export permissions (controlled exports per docs/03).

## Corporate website

- [ ] EN/FR localization (org flagship is bilingual; content structure
      ready).
- [ ] Real contact channels once the company is formally established.
- [ ] Public deployment decision (explicit founder authorization required).
- [x] Remove the dead Next.js tree (`src/`, `prisma/`, related configs) —
      the live site is the static generator (`site/src/harch/build_v4.py` →
      `dist/`); requires a test/script audit first (tests/, scripts/ and
      workflow files may still reference the tree). (Chantier 33)
      **Fait — Chantier 34** (audit de références complet, suppression
      242 fichiers, `package.json` minimal conservé pour les générateurs
      docx ; voir `docs/34_CHANTIER34_RAPPORT_FINAL.md`).
- [ ] Deferred design items from the Chantier 33 live-audit triage
      (subjective, non-blocking): spacing rhythm standardization, footer
      column balance, hero CTA alignment pattern, mobile text density on
      the crypto-intelligence page. (Chantier 33)

## Explicitly not planned yet

- Microservices extraction, GPU infrastructure, customer-facing access
  (stage 2), PASSI qualification steps, pricing pages.
