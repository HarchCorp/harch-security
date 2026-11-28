# 07 — Wave-1 Page Specifications (Research / Content Architecture)

> Specification for the first 27 public pages of the Harch Security website
> (EN at root, FR mirrored at `/fr`). This document is **research and content
> architecture only** — it prescribes no changes to application source code.
> Every factual statement below is traceable to the repository's own records:
> `docs/00_FOUNDER_CONTEXT.md`, `docs/02_ARCHITECTURE.md`,
> `docs/03_SECURITY_DESIGN.md`, `docs/04_MODEL_GATEWAY.md`,
> `docs/07_TEST_REPORT.md`, `docs/08_DESIGN_SYSTEM.md`, `docs/10_DELIVERY_REPORT.md`,
> and the implemented platform code (`src/`).

## 0.1 Shared conventions (referenced as "shared conventions" by every page below)

**Origin placeholder.** The production origin is an open founder decision
(`docs/00_FOUNDER_CONTEXT.md`). This document uses `https://harch.example` as a
stand-in. At implementation time, substitute the confirmed origin in every
canonical URL and hreflang pair. Nothing else in these specs depends on it.

**Bilingual routing.** EN lives at the root (`/capabilities`); FR is a full
mirror (`/fr/capabilities`). Every page ships a hreflang trio:
`en` → `{origin}{path}`, `fr` → `{origin}/fr{path}`, `x-default` → `en`.
Each page exposes a language switch linking its own counterpart (and for the
404, both languages on one page).

**Honesty label system (exact strings, site-wide).**
- EN: `Implemented` · `In development` · `Long-term objective`
- FR: `Implémenté` · `En développement` · `Objectif à long terme`
- Visual mapping (within the existing brand palette only): `Implemented` →
  emerald-bordered chip (current `built` style); `In development` → sky-bordered
  chip; `Long-term objective` → neutral-bordered chip. The existing
  `StatusChip` vocabulary (`built`/`planned`/`external`) must be extended or
  aliased to these three labels; the label text is the source of truth.

**Real-facts register (use freely; these exist today).**
- Platform "R1" foundation: mission workflow **state machine**
  `PLANNING → EXECUTING → VALIDATION → REPORTING → COMPLETED` with `PAUSED`
  branch; illegal transitions rejected in the service layer (tested).
- Domain model: `Client`, `Engagement`, `AuthorizationRecord`, `Mission`,
  `MissionTask`, `Finding`, `Evidence` (content hash), `Report`, `CostRecord`,
  `AgentRole`, `AuditLog`.
- Four logical agent roles: **Mission Coordinator** (`mission:plan`,
  `task:assign`), **Security Analyst** (`finding:propose`), **Independent
  Validator** (`finding:check`), **Reporting Specialist** (`report:draft`).
  Permissions enforced in code, never by prompts.
- Human validation gates: findings stay `PROPOSED` (drafts) until a human
  validator decides; separation of duties enforced by comparing task executor
  to validating user; report finalization blocked while any finding is
  unvalidated; mission `COMPLETED` only with a `FINAL` report.
- **Harch Model Gateway**: provider registry, per-engagement policy precedence,
  data-classification allow-list (`SYNTHETIC` only by default), per-mission
  token + cost budgets, org hourly rate limit, usage accounting
  (`ModelInvocation` row for **every** call including refusals), structured
  output validation (Zod), audit entries for completions and refusals.
  Mock provider enabled (deterministic, sha256-seeded, 15–55 ms simulated
  latency, tokens = chars/4, zero cost). GLM connector implemented but
  **disabled**; enabling requires OWNER role + `HARCH_GLM_CONTRACTUAL_CLEARANCE`
  env flag. **No-failover guarantee**: requesting `glm/*` with only mock
  enabled yields status `PAUSED`, recorded against `glm` — never rerouted
  (integration-tested).
- Security: RBAC (OWNER / ADMIN / ANALYST / VALIDATOR / VIEWER), tenant
  isolation (tested), scrypt-based DB sessions with HttpOnly cookies,
  append-only audit trail (actor, action, entity, metadata).
- Engineering record: **22 automated tests** (unit + integration),
  **10 engineering docs**, **6 ADRs** (modular monolith; stack; SQLite dev →
  PostgreSQL-ready; Model Gateway; sky-500 security accent; auth + RBAC),
  modular monolith on Next.js 16 + TypeScript, Prisma 6.

**Forbidden claims (must appear nowhere; verified by grep at review).**
Operating commercial services; customers; testimonials; case studies;
incidents handled; certifications; PASSI qualification; partnerships;
operational statistics; completed engagements; employees; any production AI
provider "in use"; any real customer data ever processed. Services are
honest `In development` directions until launch.

**Shared visual language (from `docs/08_DESIGN_SYSTEM.md`).**
Surfaces `neutral-950 / white / neutral-50 / neutral-900`; Inter (display,
body) + Space Mono (data, numbers, code); primary CTA always
`bg-emerald-500`, secondary outline neutral; security accent `sky-500` for
labels, stats, icons, hovers only; cards `rounded-2xl border p-8`;
alternating dark/light sections; `py-20 md:py-32` minimum section rhythm;
container `mx-auto max-w-6xl px-6`; crosshair-grid SVG is the Harch Security
signature; Tesla-style interactive stage mandate honored on the homepage.

**Shared a11y / performance baseline.** One `h1` per page; landmark order
`header → nav → main → footer`; skip-to-content link; visible
`focus-visible` rings; decorative SVGs `aria-hidden`; all interactive modules
keyboard-operable with `aria-live` regions where content switches; LCP budget
and font strategy specified per page; Inter + Space Mono via `next/font`
(self-hosted, `display: swap`, preload); no third-party request in the
critical path; client-interactive modules dynamically imported below the fold.

## 0.2 Quality gates referenced in field 17 (apply to every page)

- **G1 Brand** — only the neutral/white/emerald/sky token set; alternating
  section rhythm ≥ `py-20 md:py-32`; cards `rounded-2xl p-8`; crosshair-grid
  signature present where the spec calls for it; Space Mono for all data.
- **G2 Geometric** — crosshair grid aligned to the layout grid (not floating);
  stat bands flush to container edges; no ad-hoc hex values.
- **G3 UX** — every primary CTA reachable without scrolling past one screen;
  every module has default, hover, focus, active and empty/error states.
- **G4 Content factual** — every claim maps to the real-facts register; the
  forbidden-claims list greps to zero matches (EN and FR).
- **G5 SEO** — title ≤ 60 chars, meta description ≤ 155 chars (EN + FR),
  canonical present, hreflang trio present, one H1, JSON-LD validates.
- **G6 Localization** — FR is a full transposition (not a stub); honesty
  labels carry the exact FR strings; FR copy runs 10–20% longer without
  breaking any fixed-height layout.
- **G7 A11y** — axe-clean; heading levels never skip; landmarks present;
  reduced-motion honored for every animation/scrubber/auto-advance.
- **G8 Performance** — page LCP budget met in lab; CLS < 0.05; below-fold
  client modules lazy-loaded; no layout shift on module state changes.
- **G9 Responsive** — verified at 375 / 768 / 1024 / 1280 with the
  collapses specified in field 14.
- **G10 Honesty labels** — every capability/status statement carries one of
  the three exact labels, in both languages.

## 0.3 Interactive module ownership across Wave-1

| Module | Type | Home page |
|---|---|---|
| Tesla-style Mission Stage (6 phases) | major | `/` (platform story section) |
| Engagement Discovery (guided needs → entry point) | major | `/contact` (full, 4 steps); compact 1-question router on `/` audience section — labeled "Guidance, not an assessment" |
| Cybersecurity Capability Explorer (need-based discovery) | major | `/capabilities` |
| Mission Lifecycle (animated state machine) | major | `/methodology` |
| Harch Architecture Explorer (layer stack) | major | `/platform` |
| Role Board + separation-of-duties check | major | `/platform/ai-workforce` |
| Model Gateway policy ladder (diagram) | major | `/platform/model-gateway` |
| Evidence & Validation Explorer (timeline) | major | `/platform/evidence-validation` |
| Anatomy of a Finding (stepper) | micro | `/capabilities/security-assessments` |
| Finding Lifecycle Loop | micro | `/capabilities/vulnerability-management` |
| Authorization Ladder | micro | `/capabilities/application-security` |
| Control Coverage Map | micro | `/capabilities/infrastructure-cloud-security` |
| AI Posture Checklist | micro | `/capabilities/ai-security-posture` |
| Regulator's Ledger (synthetic excerpt) | micro | `/industries/financial-services` |
| Tenant Isolation Panes | micro | `/industries/saas-digital` |
| Authorization Boundary (passive/active toggle) | micro | `/industries/industrial-ot` |
| Vendor Question Checklist | micro | `/audiences/business-leaders` |
| Claim → Proof table | micro | `/audiences/security-professionals` |
| ADR Trail | micro | `/audiences/developers-engineering` |
| Decision Register tabs | micro | `/company` |
| Glossary letter rail + live filter | micro | `/knowledge/glossary` |
| Status timeline (phase markers) | micro | `/company` |
| 404 coordinate map | micro | `/404` |

## 0.4 Page register (27 pages; FR mirror under `/fr` in same order)

| # | Path (EN) | Pattern family | Signature module |
|---|---|---|---|
| 1 | `/` | Cinematic statement scroll | Mission Stage + honesty ledger |
| 2 | `/capabilities` | Explorer-driven index | Capability Explorer |
| 3 | `/capabilities/security-assessments` | Case-file editorial | Anatomy of a Finding |
| 4 | `/capabilities/vulnerability-management` | Lifecycle loop | Finding Lifecycle Loop |
| 5 | `/capabilities/application-security` | Code/fixture review page | Authorization Ladder |
| 6 | `/capabilities/infrastructure-cloud-security` | Control-coverage map | Control Coverage Map |
| 7 | `/capabilities/ai-security-posture` | Discipline-mirror page | AI Posture Checklist |
| 8 | `/methodology` | Chapter ledger, big numerals | Mission Lifecycle |
| 9 | `/industries` | Editorial index | Constant/variable expanders |
| 10 | `/industries/financial-services` | Traceability ledger | Regulator's Ledger |
| 11 | `/industries/saas-digital` | Split-screen paired composition | Tenant Isolation Panes |
| 12 | `/industries/industrial-ot` | Blueprint/plan view | Authorization Boundary |
| 13 | `/platform` | Layered architecture canvas | Harch Architecture Explorer |
| 14 | `/platform/ai-workforce` | Role board grid | Separation-of-duties check |
| 15 | `/platform/model-gateway` | Decision ladder diagram | Gateway policy ladder |
| 16 | `/platform/evidence-validation` | Evidence timeline | Evidence & Validation Explorer |
| 17 | `/audiences` | Editorial index + reading map | "Start here" routing cards |
| 18 | `/audiences/business-leaders` | Decision-support page | Vendor Question Checklist |
| 19 | `/audiences/security-professionals` | Proof table page | Claim → Proof table |
| 20 | `/audiences/developers-engineering` | Engineering record page | ADR Trail |
| 21 | `/company` | Vision ledger + register | Decision Register tabs |
| 22 | `/contact` | Form-forward + guided discovery | Engagement Discovery |
| 23 | `/knowledge` | Three-lane index | Lane status cards |
| 24 | `/knowledge/glossary` | A–Z reference | Letter rail + live filter |
| 25 | `/legal/privacy` | Marked skeleton | — (pending verification banners) |
| 26 | `/legal/terms` | Marked skeleton | — (pending verification banners) |
| 27 | `/404` | Bilingual coordinate map | 404 coordinate map |

---

## Page 1 — `/` (Home) · FR mirror `/fr`

**Distinct pattern:** cinematic statement scroll — the only page that must
synthesize the entire site in one pass; honesty ledger as a designed centerpiece.

**1. Page purpose.** Make one cinematic, honest statement of what Harch Security
is (a development-stage AI-native cybersecurity company built by HarchCorp,
rooted in Morocco, international ambition), route each of the three audiences
to its entry point, preview the capability directions with status labels, tell
the platform story through the mandated Tesla-style interactive stage, and hand
off to industries, knowledge and contact. It is the site's thesis, not a
features grid.

**2. Intended visitor.** Primary: technical decision-makers (CTO / engineering
lead / founder) early in a vendor relationship, evaluating whether the company
is worth following. Secondary: security professionals and developers who will
stress-test the honesty of the claims; French-speaking equivalents of both via
`/fr`.

**3. Search intent targeted.** "AI-native cybersecurity company"; "AI security
company Morocco"; "AI agents for security operations"; "what is AI-native
security"; "cybersecurity startup Morocco"; "AI workforce security platform";
"evidence-backed security findings".

**4. Main subject and angle.** The angle: **an operating narrative instead of a
promise** — every module pairs a claim with its exact status label
(`Implemented` / `In development` / `Long-term objective`). The page's one
memorable idea: "outcomes produced by a controlled pipeline, stated plainly."
No other section of the site does full synthesis; this page owns it.

**5. Information hierarchy.**
- **H1** `Cybersecurity outcomes, produced by an AI-native operating platform.`
  - badge row: `Harch Security` · `Development-stage` · `Built by HarchCorp`
  - statement paragraph (2 sentences) + status stat band (5 mono cells)
- **H2** `Start where you stand` — audience entry points
  - H3 ×3: `I lead an organization` / `I defend one` / `I build the software`
    (one-line "what you'll find" each; cards link to the three audience pages)
- **H2** `Where the platform is aimed` — capability preview
  - H3 ×5: the five capability directions, one line each + `In development` chip
- **H2** `The platform` — platform story
  - H3 (inside stage screen): per-phase title, 4 mono fact lines + 1 note
- **H2** `Industries` — strip intro + three sector entries + all-sectors note
  - H3 not needed; three ledger rows (sector · what changes · link)
- **H2** `What exists today — stated plainly` — honesty ledger
  - H3 ×3: `Implemented` / `In development` / `Long-term objective` columns
- **H2** `Knowledge` — teaser with glossary + engineering notes cards
  - H3 ×2: `The vocabulary` / `The engineering record`
- **H2** `Talk to the engineering project` — final CTA block

**6. Original content outline.**
- *Hero statement* (after H1): "Harch Security is a development-stage,
  AI-native cybersecurity company built by HarchCorp. We are engineering an
  operating platform — authorized missions, a controlled AI workforce,
  hash-verified evidence and independent human validation — that produces
  security outcomes rather than selling access to tools." Honesty sub-line:
  "No commercial service is operating today. This page says what exists and
  what does not."
- *Status stat band* (Space Mono, 5 cells): `PHASE → Engineering`,
  `ROOTED IN → Morocco`, `AMBITION → International`, `DATA MODE → Synthetic
  only`, `PRODUCTION AI → Disabled by default`.
- *Audience cards*: one sentence each — leaders get risk language and the
  honesty ledger; security professionals get the proof table; developers get
  the ADR trail and stack. Under the triptych, the compact router question:
  "Which describes you?" → highlights the matching card + a `Recommended path`
  chip. Labeled: `Guidance, not an assessment`.
- *Capability preview intro*: "These are the directions the engineering program
  is aimed at. Each is an honest planned capability — none is offered
  commercially today." Five rows: security assessments; vulnerability
  management; application security; infrastructure & cloud security; AI
  security posture — each one line, each with the `In development` label.
- *Platform stage* (six phases, Tesla-style screen; all lines real facts):
  1. `INTAKE` — client recorded; engagement scope + authorization; data
     classification `SYNTHETIC` enforced at entry; tenant-scoped from the
     first record. Note: nothing runs without a written scope.
  2. `PLAN` — mission objective registered; plan drafted by the coordinator
     role (≥ 3 steps, reviewable record); token + cost budgets set.
  3. `EXECUTION` — tasks assigned to logical agent roles; every model call
     passes the Model Gateway (policy, budgets, rate limits); agents hold no
     credentials.
  4. `ANALYSIS` — findings proposed as drafts; evidence records with content
     hashes; severity classification; refusals recorded too.
  5. `VALIDATION` — a human decides on every finding; the proposer can never
     be the validator (enforced in code); rejected findings stay recorded.
  6. `DELIVERY` — report finalized from validated findings only; cost records
     per mission; complete audit trace; mission `COMPLETED`.
- *Industries strip*: one line each — financial services (oversight needs the
  audit trail), SaaS & digital (multi-tenant discipline), industrial & OT
  (authorization-first restraint); plus the fixed note: "Harch Security serves
  all sectors and audiences — never one market."
- *Honesty ledger columns (exact contents)*:
  `Implemented` — mission workflow state machine with tested legal
  transitions; engagement/mission/task domain model; evidence records with
  hash verification; human validation gates with separation of duties; report
  finalization rule; Model Gateway (registry, policy evaluation, budgets,
  usage accounting, mock provider); RBAC; tenant isolation; scrypt sessions;
  audit trails; 22 automated tests; 10 engineering docs + 6 ADRs.
  `In development` — GLM connector (implemented, disabled — awaiting
  contractual clearance); commercial activation of any service capability;
  customer-facing platform access (stage 2).
  `Long-term objective` — international expansion (Europe, Middle East,
  North America); proprietary commercial security products (stage 3);
  continuous posture programs.
- *Knowledge teaser*: glossary ("the platform's vocabulary, defined the way we
  use it") + engineering record ("10 docs and 6 ADRs, the actual decisions").
- *Final CTA*: "If you engineer software and care about how it is secured, we
  would like to hear from you." + footer line: "Harch Security is a
  development-stage project of HarchCorp."
- *FR:* full transposition of EN. FR-specific: labels
  «Implémenté / En développement / Objectif à long terme»; hero reads
  «Résultats de sécurité, produits par une plateforme opérationnelle à
  l'architecture IA-native»; register «vous»; keep "Model Gateway",
  "Harch Platform" as EN product names in FR; «conçu au Maroc, ambition
  internationale» phrasing for rootedness.

**7. Unique visual concept.** Full-viewport dark hero (`neutral-950`,
`min-h-[92vh]`) with the CrosshairGrid occupying the right half at 60%
opacity, statement set left-aligned in Inter bold; the mono stat band sits
under the hero text on a hairline top border (5 columns flush to the
container). Section rhythm strictly alternates: hero `neutral-950` → audience
`white` → capability `neutral-50` → platform stage `neutral-950` → industries
`white` (ledger rows with mono keys) → honesty ledger `neutral-50` (three
columns, sticky labels) → knowledge `white` → CTA `neutral-950`. The honesty
ledger is a paired composition: three equal columns with the label chips
repeated as column headers — the page's signature image.

**8. Interactive components.**
- **Tesla-style Mission Stage** (primary): six phase buttons (`Intake / Plan /
  Execution / Analysis / Validation / Delivery`) switch the large screen
  (mono chrome header `harch://platform`, `synthetic mode` emerald dot).
  Screen states: per-phase title + 4 mono fact lines + note line. Buttons
  carry `aria-pressed`, arrow-key navigation, `aria-live="polite"` on the
  screen body. Screen container has a fixed min-height to prevent CLS.
- **Compact audience router** (micro): selecting one of the three audience
  cards highlights it and reveals a `Recommended path →` chip-link; keyboard
  operable; persistent label `Guidance, not an assessment`.
- Both modules: default / hover / focus-visible / active states; no
  auto-advance.

**9. Media and animation opportunities.** Future (marked `Future — not
available in Wave-1`): a 20–30 s hero film of crosshairs tracking onto a
mission ledger; slow scroll-linked stage transitions for the six phases;
per-phase micro-videos on `/platform` deep pages. Wave-1 ships CSS-only
fades (300 ms, respects `prefers-reduced-motion`) and the existing SVG
crosshair signature.

**10. Primary and secondary actions.** Primary (hero, emerald):
`Explore capabilities → /capabilities`. Secondary (hero, outline):
`The platform → /platform`. In knowledge teaser: `Open the glossary →
/knowledge/glossary`. Final CTA: primary `Get in touch → /contact`,
secondary `About the company → /company`.

**11. Internal linking strategy.**
- `/capabilities` (hero + preview cards) — the natural first hop from the
  capability preview; passes "what are you building" intent.
- `/platform` (hero secondary + stage outro link) — the story the stage
  tells deserves its home; deepest technical payoff.
- `/methodology` (stage outro: "See the six gates") — converts stage
  curiosity into the disciplined methodology.
- `/audiences/*` ×3 (triptych) — audience routing, the section's purpose.
- `/industries` (strip header "All sectors") — breadth statement link.
- `/company` (honesty ledger outro) — the register behind the honesty.
- `/knowledge` + `/knowledge/glossary` (teaser) — vocabulary support.
- `/contact` (final CTA) — conversion, framed as engineering dialogue.

**12. EN/FR content requirements.** Full transposition (no FR-only
sections). Length tolerance: FR +10–20%; stat band cells and stage fact lines
must not wrap differently (allow two lines; never truncate). Locale wording:
"built by HarchCorp" → «conçu par HarchCorp»; "synthetic" → «synthétique»;
"state machine" → «machine à états»; honesty labels exactly as in §0.1.

**13. SEO metadata.**
- Title EN: `Harch Security — AI-Native Cybersecurity, Built in Morocco` (58).
- Description EN: `Development-stage AI-native security company by HarchCorp. Platform R1: mission workflow, Model Gateway, hash-verified evidence, human validation gates.` (152)
- Title FR: `Harch Security — Cybersécurité native IA, conçue au Maroc` (57).
- Description FR: `Société de cybersécurité native IA en phase de développement. Plateforme R1 : workflow de mission, Model Gateway, preuves hachées, validation humaine.` (150)
- Canonical `https://harch.example/`; hreflang `en` → `/`, `fr` → `/fr/`,
  `x-default` → `en`.
- Primary keyword: `AI-native cybersecurity company`. Secondary: `AI security
  platform`, `AI workforce cybersecurity`, `cybersecurity company Morocco`,
  `evidence-backed security findings`, `security outcomes`.
- JSON-LD: `Organization` (name Harch Security; parentOrganization HarchCorp;
  description carries the development-stage honesty sentence; no founding
  date, no address invented — omit both) + `WebSite` (inLanguage `en`, alternate
  `fr`).

**14. Responsive behavior.** Hero crosshair: right half → full-bleed at ≤768
at reduced opacity behind text; stat band 5 cols → 2 cols (375) / 3 cols
(768). Audience triptych stacks vertically with router chips wrapping. Stage
screen fact lines 2-col grid → 1-col; stage buttons wrap into a 3×2 grid.
Industries ledger rows collapse to cards. Honesty ledger 3 columns →
stacked with the column chip repeated before each list. CTA block centers
text at all sizes.

**15. Accessibility.** One H1; section H2s in DOM order; skip link; nav
landmark; stage region `role="group"` + `aria-live="polite"`; router cards
are buttons that become links (actionable `<a>` with button semantics
preserved via `role`); contrast: `neutral-400` on `neutral-950` ≥ 7:1, stat
labels `neutral-600` on `neutral-950` acceptable at large size but bump to
`neutral-500` in implementation; `prefers-reduced-motion` disables fades
and any crosshair drift.

**16. Performance.** LCP = the H1 statement (text) — target ≤ 2.0 s lab /
≤ 2.5 s field. Hero is text + inline SVG only; stage and router are client
components dynamically imported at first intersection; fonts via
`next/font` (Inter + Space Mono, self-hosted, swap, preload critical);
CLS < 0.05 (fixed stage min-height, stat band reserved rows); no
third-party requests anywhere on the page.

**17. Verification criteria.** G1–G10 all pass, plus: hero renders full
viewport with crosshair aligned to the 12-col grid; six stage phases each
show 4 mono fact lines + note (diff against field 6 copy verbatim);
honesty ledger contents match the real-facts register exactly (cross-check
`docs/10_DELIVERY_REPORT.md`); forbidden-claims grep returns zero on both
locales; hreflang trio present in head; Organization JSON-LD contains no
invented address/date/employee fields; Lighthouse ≥ 95 (mobile);
`/fr` mirrors every section 1:1 with FR labels.
---

## Page 2 — `/capabilities` (index) · FR mirror `/fr/capabilities`

**Distinct pattern:** explorer-driven index — the page *is* the discovery
tool; cards are secondary to the Cybersecurity Capability Explorer.

**1. Page purpose.** Present the five Wave-1 capability directions as one
honest portfolio, let visitors filter by need rather than by service name, and
separate two different statuses explicitly: the commercial services are
`In development`, while the mission workflow substrate beneath them is
`Implemented` and tested. Routes visitors to the deep pages.

**2. Intended visitor.** Primary: a visitor who knows what problem they have
("exposure inventory", "secure a deployment", "we're adopting AI") but not the
service vocabulary. Secondary: returning visitors comparing the five
directions at a glance.

**3. Search intent targeted.** "cybersecurity capabilities list";
"security assessment vs vulnerability management"; "AI security services";
"infrastructure security services"; "what security services does a startup
need"; FR: "services cybersécurité".

**4. Main subject and angle.** Angle: **need-based discovery, not a service
catalog** — every card answers "which need does this serve, and what is its
real status today". The two-chip status pair (service `In development` /
substrate `Implemented`) is the page's signature honesty device, imported from
the existing implementation but made the organizing principle.

**5. Information hierarchy.**
- **H1** `Security outcomes, delivered through one pipeline.`
  - intro paragraph + two status chips (`Service areas — In development`,
    `Underlying workflow — Implemented & tested`)
- **H2** `Find the direction that matches your need` — Capability Explorer
  - H3 ×6 need filters (need statements), H3 ×6 capability cards below
- **H2** `The five directions, in detail` — link ledger to deep pages
- **H2** `What we will not claim` — boundaries statement

**6. Original content outline.**
- *Intro*: "Customers should buy concrete outcomes — verified findings,
  managed exposures, improved posture — not access to AI agents. The set
  below is where the platform is aimed: planned services, stated honestly,
  on top of a workflow substrate that is implemented and tested today."
- *Explorer needs (6)*: `I need to know my exposure` → security assessments;
  `I live with findings over time` → vulnerability management (+ remediation
  guidance note); `I ship code` → application security; `I run infrastructure
  and cloud` → infrastructure & cloud security; `we are adopting AI` → AI
  security posture; `I want the vocabulary first` → knowledge/glossary (honest
  detour, no service). Selecting a need filters/highlights cards; selecting
  none shows all.
- *Cards (5 + 1 adjacent)*: each card = icon, title, one-sentence body, one
  `what exists today` line, `In development` chip. Adjacent card:
  `Remediation assistance` — "guidance derived from validated findings only,
  sequenced with the evidence that produced them" (links to
  `/capabilities/vulnerability-management` — its natural home).
- *Deep-page ledger*: five rows (title · one-line differentiator · arrow) to
  the detail pages.
- *Boundaries*: retain and tighten the existing statement: no references,
  certifications, PASSI, partnerships or operational history — none exist;
  "objectives anchored to an engineering program, not a service catalog";
  when a capability becomes operational the page will say so with evidence.
- *FR:* full transposition; needs phrased naturally («Je veux connaître mon
  exposition », « Je livre du code »); two-chip pair
  «Axes de service — En développement» / «Workflow sous-jacent — Implémenté
  et testé».

**7. Unique visual concept.** Dark editorial hero with the two status chips
as the first thing after the H1 (the "honesty header"). The explorer section
switches to white with need-filters as full-width toggle rows (not pills) in
a left rail on desktop (asymmetric 4/8 grid: rail + cards), the crosshair
grid faintly behind the rail only. Deep-page ledger in `neutral-50` with mono
row indices 01–05. Boundaries section closes dark — the alternation pattern
differs from home (dark hero → white → light → dark footer band).

**8. Interactive components.** **Cybersecurity Capability Explorer**: six
need statements as toggle buttons; selection dims non-matching cards
(`opacity` + border emphasis) and prepends a mono result line
`3 directions match` — no page reload, no URL change required (optionally
`?need=` for shareability). States: default / hovered / selected / focused /
no-match (empty state: "No direction matches this need yet — that is honest,
not an error", linking to `/contact`). Keyboard: buttons in a `group` with
arrow-key traversal; `aria-pressed`.

**9. Media and animation opportunities.** Future: a need→direction map with
animated routing lines over the crosshair grid; cinematic capability intro
loops on each deep page (marked `Future — Wave-2`). Wave-1: card emphasis is
a 200 ms color/border transition only.

**10. Primary and secondary actions.** Primary: `Explore by need` (anchor to
the explorer section, emerald, in hero). Secondary: `See the methodology →
/methodology`. Per-card: `Read the direction → /capabilities/<slug>`.
Boundaries outro: `About the company → /company`.

**11. Internal linking strategy.** Five deep pages (one per direction — the
page's core job); `/methodology` (the substrate that makes the honesty
credible); `/platform` (where the "Implemented & tested" claim is proven);
`/knowledge/glossary` (the "vocabulary first" detour); `/company`
(boundaries → decision register); `/contact` (no-match empty state);
`/industries` (cross-link strip: "same directions, sector lenses").

**12. EN/FR content requirements.** Full transposition; need statements are
the only sentence-level copy that must be re-authored (not literally
translated) for FR naturalness; length tolerance +15%; result line
`3 axes correspondent` — plural/singular agreement handled in code copy, not
string-concatenation.

**13. SEO metadata.**
- Title EN: `Capabilities — Planned Security Service Areas | Harch` (53).
- Description EN: `Five planned directions: assessments, vulnerability management, application, infrastructure and AI security — on an implemented, tested mission workflow.` (153)
- Title FR: `Capacités — Axes de sécurité planifiés | Harch` (46).
- Description FR: `Cinq axes planifiés : évaluations, gestion des vulnérabilités, sécurité applicative, infrastructure et IA — sur un workflow de mission implémenté et testé.` (155)
- Canonical `https://harch.example/capabilities`; hreflang trio to
  `/capabilities` + `/fr/capabilities`.
- Primary keyword: `cybersecurity capabilities`. Secondary: `security
  assessment services`, `vulnerability management`, `application security
  review`, `AI security posture`, `planned security services`.
- JSON-LD: `CollectionPage` + `ItemList` (the five directions as entries,
  each with the honesty sentence in its description).

**14. Responsive behavior.** Explorer rail moves above cards at ≤ 1024
(becomes horizontally scrollable chips at ≤ 768 with snap); cards 3-col →
2-col → 1-col; deep-page ledger rows wrap to two lines (index + title /
differentiator); boundaries paragraph stays single column.

**15. Accessibility.** Explorer buttons expose `aria-pressed`; filtered
cards keep tab order (focus not trapped by dimming — dimming is visual only,
aria-hidden never applied to actionable cards); result line is
`aria-live="polite"`; one H1; H2 per section; ledger rows are links with
visible focus; reduced-motion: no emphasis transitions.

**16. Performance.** LCP = H1 ≤ 2.5 s lab. Explorer is a client component
below the fold — dynamically imported; cards are server-rendered static
markup (no JS needed without the explorer); fonts per shared baseline;
CLS < 0.05 (result line reserves height).

**17. Verification criteria.** G1–G10 plus: each of the five cards links to
the correct deep page; the two chips use exact label strings; explorer
keyboard walkthrough passes (Tab, arrows, Enter); no-match empty state
renders with the honest sentence; `/fr` mirrors needs with re-authored
phrasing; ItemList JSON-LD validates with 5 entries; grep for "customer",
"client success", "certified" (outside the honest boundaries sentence)
returns zero.
---

## Page 3 — `/capabilities/security-assessments` · FR mirror `/fr/capabilities/security-assessments`

**Distinct pattern:** case-file editorial — the page reads like one
assessment dossier; dark "file tab" rail + light content, Anatomy of a
Finding stepper as centerpiece.

**1. Page purpose.** Explain what a Harch security assessment *is* when it
becomes commercial: an authorized mission with scoping, structured execution,
hash-verified evidence and independent human validation — not an interview
and a slide deck. Establish the vocabulary that the four sibling pages
reuse, and be explicit that this is a planned capability on an implemented
substrate.

**2. Intended visitor.** Primary: an engineering leader planning their first
third-party security review. Secondary: a security professional evaluating
assessment methodology quality before any engagement conversation.

**3. Search intent targeted.** "what is a security assessment"; "security
assessment methodology"; "evidence-based security assessment";
"how are security findings validated"; "security assessment vs pentest";
FR: "évaluation de sécurité".

**4. Main subject and angle.** Angle: **anatomy over promises** — the page
dissects one finding's life (draft → evidence → validation → report) rather
than listing assessment types. Distinct because every other capability page
shows a lifecycle or a map; this one shows a *dissection*.

**5. Information hierarchy.**
- **H1** `A security assessment, run as an authorized mission.`
  - status chip pair: `Capability — In development` / `Workflow — Implemented & tested`
- **H2** `Why assessments need a pipeline` — argument paragraph
- **H2** `Anatomy of a finding` — the stepper module
  - H3 ×5 step titles (Draft → Evidence → Validation → Report → Closure)
- **H2** `What the substrate already enforces` — four ledger rows
- **H2** `Scoping, in writing` — authorization record explanation
- **H2** `Boundaries today` — honesty statement + next steps

**6. Original content outline.**
- *Intro argument*: most assessment failures are process failures — unclear
  scope, unverifiable findings, conclusions that arrive as assertions. The
  platform was therefore designed so that an assessment is a mission with a
  state machine (`PLANNING → EXECUTING → VALIDATION → REPORTING → COMPLETED`),
  and a finding is a record with a lifecycle, not a sentence in a document.
- *Anatomy stepper (5 steps, all real)*: (1) **Draft** — analysis proposes a
  finding, status `PROPOSED`; a draft is a candidate observation, never a
  determination. (2) **Evidence** — the finding attaches evidence records,
  each carrying a content hash, so the claim can be re-checked later.
  (3) **Validation** — a human validator approves or rejects with a recorded
  decision; the platform bars the proposer from validating their own finding
  (enforced in code, tested). (4) **Report** — reports assemble from
  validated findings only; finalization is blocked while anything is
  unvalidated. (5) **Closure** — the mission can only reach `COMPLETED` with
  a `FINAL` report; every state change lands in the audit trail.
- *Substrate ledger rows (4)*: authorization records gate every mission;
  per-finding evidence hashes; separation of duties; report finalization
  rule. Each row: mono key + one-line value, `Implemented` chips.
- *Scoping section*: an engagement exists only with a recorded authorization
  — explicit scope, constraints, data classification; missions inherit it;
  nothing runs outside a written scope. Data classification allow-list
  currently `SYNTHETIC` only by default (the honest boundary of the
  engineering phase).
- *Boundaries*: this capability is not offered commercially today; no
  assessments have been delivered; no incidents, clients, or statistics
  exist. When the first commercial mission runs, this section will say so
  with evidence.
- *FR*: full transposition; «Dossier d'une découverte» for anatomy;
  «séparation des tâches» for separation of duties; «preuve hachée» for
  hash-verified evidence.

**7. Unique visual concept.** Editorial "case file": light page overall, but a
dark left rail (fixed on desktop) carries mono file-tab labels
(`CASE / MISSION-101 / SYNTHETIC` — explicitly labeled as illustrative
sample). The stepper is a horizontal dissection bench on
`neutral-50` — five connected stations with a finding "specimen" chip that
moves along the rail as steps are selected; crosshair grid appears only
behind the stepper (the "examination table" metaphor). Wide canvas, generous
whitespace, H2s with mono index prefixes (`02 /`).

**8. Interactive components.** **Anatomy of a Finding** (micro-module):
five station buttons; selection slides the specimen chip and reveals the
step's detail card (title, 3 mono fact lines, one-sentence note).
States: default / hover / selected / focus; `aria-pressed` buttons,
`aria-live` detail card; keyboard arrows along the stations. Optional
`auto-advance` toggle defaults OFF (must not play automatically under
`prefers-reduced-motion`).

**9. Media and animation opportunities.** Future: a filmed "finding
dissection" — specimen chip traveling the bench with evidence hash
verification shown as scanlines (marked `Future`). Wave-1: CSS-only slide,
200 ms, reduced-motion safe.

**10. Primary and secondary actions.** Primary: `See the methodology →
/methodology`. Secondary: `Vulnerability management →
/capabilities/vulnerability-management` (the natural next direction).
Tertiary (rail): `The platform → /platform`.

**11. Internal linking strategy.** `/methodology` (six gates — the process
this page previews); `/platform/evidence-validation` (evidence and validation
deep dive — the anatomy's home); `/capabilities` (portfolio context);
`/capabilities/vulnerability-management` (sibling continuity);
`/knowledge/glossary` (terms: finding, evidence, validation gate);
`/industries` (sector lenses on the same discipline); `/contact`.

**12. EN/FR content requirements.** Full transposition; the file-tab rail
labels stay mono/EN codes (`CASE`, `SYNTHETIC`) in both locales (they are
platform constants); body copy +15% tolerance FR.

**13. SEO metadata.**
- Title EN: `Security Assessments — Evidence-Backed Missions | Harch` (55).
- Description EN: `Planned security assessments as authorized missions: intake, scoping, execution, hash-verified evidence, human validation, final report.` (136)
- Title FR: `Évaluations de sécurité — missions fondées sur preuves` (54).
- Description FR: `Évaluation de sécurité planifiée : mission autorisée, périmètre écrit, preuves hachées, validation humaine indépendante, rapport final.` (135)
- Canonical `https://harch.example/capabilities/security-assessments`; hreflang
  trio both locales.
- Primary keyword: `security assessment methodology`. Secondary:
  `evidence-based assessment`, `findings validation`, `authorized security
  testing scope`, `security assessment vs penetration testing`.
- JSON-LD: `Service` (name; description carrying the full honesty sentence
  "planned capability — in development"; provider → Organization Harch
  Security; areaServed omitted — no market claims; no offers attached).

**14. Responsive behavior.** Left rail becomes a top file-tab bar at ≤ 1024
(horizontal scroll, snap); stepper stations 5-across → vertical stations with
the rail on the left of each detail card at ≤ 768; specimen chip animation
simplifies to border highlight; ledger rows stack.

**15. Accessibility.** Stations are buttons with `aria-pressed`; detail card
`aria-live`; H2→H3 order preserved (stations are H3s); rail is
`aria-hidden` decorative except its sample-status text (marked "illustrative
sample" — also carried as visually-hidden text); reduced-motion kills the
specimen slide.

**16. Performance.** LCP = H1 ≤ 2.5 s lab. Stepper is client-side,
dynamically imported; page is otherwise static server-rendered; fonts per
baseline; CLS < 0.05 (detail card min-height reserved).

**17. Verification criteria.** G1–G10 plus: stepper copy matches field 6
verbatim (5 steps, each 3 facts + note); every substrate ledger row maps to
the real-facts register; Service JSON-LD description contains the honesty
sentence; the illustrative sample label `MISSION-101 / SYNTHETIC` is visibly
marked illustrative; `/fr` rail constants unchanged, body fully translated.
---

## Page 4 — `/capabilities/vulnerability-management` · FR mirror `/fr/capabilities/vulnerability-management`

**Distinct pattern:** lifecycle loop — a circular SVG diagram of the finding
states is the page's spine; text orbits it. The only Wave-1 page built around
a closed loop (recurring discipline, not one-shot review).

**1. Page purpose.** Define vulnerability management as the continuous
discipline it must be: every exposure a tracked finding with an audited
lifecycle (proposed → validated or rejected), severity and evidence attached,
recurring on repeatable missions. Establish honestly that commercial
continuous delivery is `In development` while the per-finding lifecycle
machinery is `Implemented`.

**2. Intended visitor.** Primary: an engineering or ops lead drowning in
scanner output who wants disciplined triage instead of alerts. Secondary:
security professionals evaluating whether a development-stage vendor's process
discipline is real.

**3. Search intent targeted.** "vulnerability management process";
"vulnerability lifecycle states"; "finding triage workflow";
"continuous vulnerability management"; "vulnerability tracking audit trail";
FR: "gestion des vulnérabilités".

**4. Main subject and angle.** Angle: **the lifecycle is the service** —
findings are records with state, evidence, and an audit trail; rejected
findings are kept, not deleted. Distinct from assessments (one mission
dissected) by being explicitly circular and recurring.

**5. Information hierarchy.**
- **H1** `Every exposure becomes a tracked, audited record.`
  - chip pair: `Capability — In development` / `Finding lifecycle — Implemented & tested`
- **H2** `The loop a finding travels` — the loop module + state list
  - H3 ×4: `PROPOSED` / `VALIDATED` / `REJECTED` / `PAUSED overlay`
- **H2** `Why rejected findings still matter` — argument
- **H2** `Recurring missions, comparable results` — posture over time
- **H2** `Evidence attached to every state` — ledger rows
- **H2** `Status today` — honesty block

**6. Original content outline.**
- *Loop states (real platform vocabulary)*: `PROPOSED` — analysis drafts the
  finding with evidence and hashes; `VALIDATED` — a human validator (never
  the proposer — enforced in code) approves with a recorded decision;
  `REJECTED` — declined with the decision recorded, the record retained;
  overlay `PAUSED` — missions pause safely (a state any active mission can
  enter; the operator walks it back one legal step at a time). Every
  transition writes an audit entry (actor, action, entity, metadata).
- *Rejected-findings argument*: a rejected finding is not noise — it is a
  decision with an author and a timestamp, reusable when the same observation
  reappears. Programs that delete their rejections forget; the platform
  keeps them.
- *Recurring missions*: the mission pipeline is designed for repeatable
  execution — recurring evaluation of an environment's control state
  producing comparable snapshots over time (posture trend as a
  `Long-term objective` label here, honestly).
- *Evidence ledger rows*: content-hash evidence per finding; severity
  classification; per-mission cost and usage records (token and cost
  budgets enforced at the gateway).
- *Status today*: no customer environments are connected; no vulnerability
  data beyond synthetic fixtures exists; continuous commercial delivery is
  `In development`; the lifecycle machinery (states, validation, audit) is
  implemented and covered by automated tests.
- *FR*: full transposition; « boucle du cycle de vie »; states kept as mono
  EN constants (`PROPOSED`, `VALIDATED`…) with FR explanation lines beside
  them.

**7. Unique visual concept.** Dark page (the loop reads best on
`neutral-950`). Center: circular SVG loop with four nodes on a crosshair
polar grid (the crosshairs sit at the node positions — grid as content, not
decoration). Right rail on desktop: state list with mono labels. Text
sections below alternate `white` / `neutral-50`; ledger rows are hairline
tables with mono keys. The `PAUSED` overlay renders as a dashed outer ring
around the loop.

**8. Interactive components.** **Finding Lifecycle Loop** (micro): click /
keyboard-select a node → the node's card (3 mono facts + note) opens beside
the loop; the node highlights sky; an outer "paused" toggle button overlays
the dashed ring and shows the pause card ("operations pause safely; no
automatic failover anywhere in the platform"). States: default / hover /
selected / paused-overlay; `aria-pressed` nodes, `aria-live` card.

**9. Media and animation opportunities.** Future: animated loop sequence
showing a finding traveling states with audit lines stamping underneath
(marked `Future`). Wave-1: 200 ms node highlight only, reduced-motion safe.

**10. Primary and secondary actions.** Primary: `Read the methodology →
/methodology`. Secondary: `Security assessments →
/capabilities/security-assessments`. Loop outro: `Evidence & validation →
/platform/evidence-validation`.

**11. Internal linking strategy.** `/methodology` (the gates that produce the
loop); `/platform/evidence-validation` (evidence deep dive);
`/capabilities/security-assessments` (one-shot vs recurring contrast);
`/capabilities` (portfolio); `/knowledge/glossary` (finding, evidence, audit
trail entries); `/industries/saas-digital` (multi-tenant continuity);
`/contact`.

**12. EN/FR content requirements.** Full transposition; loop node labels
remain EN mono constants; FR explanation strings alongside; +15% length
tolerance.

**13. SEO metadata.**
- Title EN: `Vulnerability Management — Audited Finding Lifecycle` (52).
- Description EN: `Every exposure a tracked finding — proposed, validated or rejected — with hash-verified evidence and a full audit trail. Pipeline implemented and tested.` (153)
- Title FR: `Gestion des vulnérabilités — cycle de vie audité` (48).
- Description FR: `Chaque exposition devient un constat suivi : proposé, validé ou rejeté, preuve hachée et piste d'audit complète. Pipeline implémenté et testé.` (142)
- Canonical `https://harch.example/capabilities/vulnerability-management`;
  hreflang trio.
- Primary keyword: `vulnerability management process`. Secondary:
  `vulnerability lifecycle`, `finding triage`, `continuous vulnerability
  management`, `vulnerability audit trail`.
- JSON-LD: `Service` with honesty-laden description (as page 3 pattern).

**14. Responsive behavior.** Loop SVG scales to full width at ≤ 768 with
cards below; state rail becomes horizontal chips; dashed pause ring remains
visible; ledger tables stack to definition lists on mobile.

**15. Accessibility.** Loop nodes are buttons with `aria-pressed` +
`aria-label` (state name + one-word gist); card `aria-live`; SVG itself
`role="presentation"` with an off-screen ordered-list equivalent of the
states for screen readers; H3 state names in DOM order matching the visual
clockwise order; reduced-motion disables node transitions.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; loop module client-side,
dynamically imported; SVG inline and light (< 15 KB); otherwise static;
CLS < 0.05.

**17. Verification criteria.** G1–G10 plus: loop shows exactly four nodes +
pause overlay; node facts match real-facts register (state machine, audit
entry fields, separation of duties); "no customer data" honesty block
present in both locales; the rejected-findings argument is intact in FR;
Service JSON-LD description contains "planned capability — in development".
---

## Page 5 — `/capabilities/application-security` · FR mirror `/fr/capabilities/application-security`

**Distinct pattern:** code/fixture review page — Space Mono-forward, the only
capability page showing illustrative (clearly-labeled) code specimens and an
Authorization Ladder of what may be analyzed, when.

**1. Page purpose.** Position application security review as code-level,
configuration-level analysis performed strictly inside authorized scopes —
engineered fixture-first during the development phase, expanding to authorized
test environments and, as a long-term objective, production code paths with
change tracking. Show the discipline ladder rather than promising a
"pentest today".

**2. Intended visitor.** Primary: developers and engineering leads who want
their codebases reviewed without security theater. Secondary: platform /
DevOps engineers curious how scope and authorization are actually enforced.

**3. Search intent targeted.** "application security review";
"secure code review methodology"; "fixture-based testing security";
"authorized code analysis"; "devseclops early stage"; FR: "sécurité
applicative".

**4. Main subject and angle.** Angle: **fixture-first honesty** — the
discipline of proving analysis machinery on synthetic specimens before any
customer code is ever touched. Distinct from siblings: it is the only page
whose hero visual is a code specimen, and whose central module is a ladder of
authorization levels rather than a lifecycle or map.

**5. Information hierarchy.**
- **H1** `Code-level review, earned scope by scope.`
  - chip pair: `Capability — In development` / `Analysis machinery — Implemented on fixtures`
- **H2** `Fixture-first engineering` — argument + specimen block
- **H2** `The authorization ladder` — the module
  - H3 ×3: `Rung 1 — Fixtures` / `Rung 2 — Authorized test environments` / `Rung 3 — Production paths`
- **H2** `What analysis records look like` — ledger rows
- **H2** `What we do not do` — hard boundaries
- **H2** `Status today` — honesty block

**6. Original content outline.**
- *Fixture-first argument*: the platform's own analysis pipeline was proven
  on synthetic fixtures (deterministic mock provider output; every finding
  obviously synthetic) before anything else. That is not a limitation being
  hidden — it is the method: analysis machinery is validated where mistakes
  cost nothing, then authorized scope by scope.
- *Specimen block* (mono, illustrative label mandatory): an 8–10 line
  snippet labeled `SAMPLE — synthetic fixture, not customer code` showing a
  hardcoded-secret-style observation with the draft finding the platform
  would propose: status `PROPOSED`, evidence hash chip, severity tag.
- *Authorization ladder (3 rungs, honest)*: Rung 1 `Fixtures` — today's
  reality, implemented and tested on synthetic content. Rung 2 `Authorized
  test environments` — planned capability: customer-owned test scopes with
  recorded authorization records (`In development`). Rung 3 `Production code
  paths with change-tracking` — `Long-term objective`, explicitly not
  promised.
- *Analysis records ledger*: findings carry evidence hashes; tasks record
  their executor for separation of duties; every model call is accounted at
  the gateway (usage rows, refusals included).
- *Hard boundaries*: no active testing against third-party systems; no
  unsupervised changes; machine outputs are drafts until human validation;
  no customer repositories are connected today — none has ever been.
- *FR*: full transposition; specimen stays as-is with FR caption «Exemple —
  contenu synthétique, pas du code client »; ladder rung titles translated,
  labels exact FR strings.

**7. Unique visual concept.** Dark hero with a two-panel "IDE" composition:
left = statement text; right = the specimen block in a bordered mono window
with a title bar (`specimen / synthetic / illustrative`). Ladder section on
`white` is literally a 3-rung ladder (stacked wide rows with increasing
indent and rail lines), each rung width mapping to scope breadth. Ledger in
`neutral-50`; boundaries close dark. Crosshair grid sits behind the ladder —
rungs align to crosshair rows.

**8. Interactive components.** **Authorization Ladder** (micro): three rung
buttons; selecting a rung slides its detail panel (what is analyzed, which
authorization record governs it, current status chip). A "climb" animation
moves a cursor up/down the rail — disabled under reduced-motion. States:
default / hover / selected / focus; `aria-pressed`, `aria-live` panel.

**9. Media and animation opportunities.** Future: a scroll-through of a
synthetic repository being analyzed — hash chips stamping onto files
(marked `Future`). Wave-1: static specimen + ladder module only.

**10. Primary and secondary actions.** Primary: `The methodology →
/methodology`. Secondary: `Developers' entry → /audiences/developers-engineering`.
Ladder outro: `Model Gateway → /platform/model-gateway`.

**11. Internal linking strategy.** `/methodology` (scope-in-writing gates);
`/audiences/developers-engineering` (this page's natural audience);
`/platform/model-gateway` (where analysis calls are policed);
`/capabilities/security-assessments` (assessments as missions);
`/capabilities` (portfolio); `/knowledge/glossary` (authorization record,
synthetic data); `/contact`.

**12. EN/FR content requirements.** Full transposition; code specimen
untranslated with FR caption; ladder rungs re-authored for FR brevity
(«Palier 1 — Fixtures» etc.); +15% tolerance.

**13. SEO metadata.**
- Title EN: `Application Security — Fixture-First Review | Harch` (51).
- Description EN: `Planned application security: code-level review in authorized scopes — fixture-first today, authorized test environments next, production later.` (144)
- Title FR: `Sécurité applicative — revue « fixtures d'abord »` (49).
- Description FR: `Revue applicative planifiée : analyse de code dans des périmètres autorisés — fixtures aujourd'hui, environnements de test ensuite, production plus tard.` (153)
- Canonical `https://harch.example/capabilities/application-security`;
  hreflang trio.
- Primary keyword: `application security review`. Secondary: `secure code
  review`, `fixture-based security analysis`, `authorized scope security
  testing`, `devseclops`.
- JSON-LD: `Service` (honesty description pattern).

**14. Responsive behavior.** Hero IDE composition stacks (statement above
specimen window; specimen full-width, horizontally scrollable if needed);
ladder rows full-width with indent removed at ≤ 768; detail panel below the
ladder; ledger stacks.

**15. Accessibility.** Specimen block is `<pre>` with `aria-label`
describing it (code shown for illustration, synthetic); ladder buttons with
`aria-pressed` + visible focus; H3 rungs in DOM order bottom-up matching
visual ladder order (note in implementation: order the DOM rung 1→3);
reduced-motion disables the cursor climb.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; specimen is text (zero images);
ladder module client-side dynamically imported; CLS < 0.05.

**17. Verification criteria.** G1–G10 plus: specimen block carries the
"synthetic, illustrative" label in both locales; ladder rung chips exactly
`Implemented` / `In development` / `Long-term objective`; boundaries section
contains all four "do-not" statements; no claim of any analyzed customer
repository anywhere; FR ladder copy is re-authored, not literal.
---

## Page 6 — `/capabilities/infrastructure-cloud-security` · FR mirror `/fr/capabilities/infrastructure-cloud-security`

**Distinct pattern:** control-coverage map — a grid of control domains where
each cell reveals the control Harch runs on itself; the "we run what we'd
review" page.

**1. Page purpose.** Frame infrastructure and cloud security as recurring,
comparable posture evaluation of environments — identity, network,
configuration, secrets, workloads, logging — and prove the seriousness of
that discipline by showing the equivalent controls the Harch Platform
already runs on itself (RBAC, tenant isolation, classification checks,
budget enforcement, append-only audit). Honest: the commercial offering is
`In development`; the controls listed are `Implemented`.

**2. Intended visitor.** Primary: platform / infrastructure owners (SRE,
cloud lead) considering continuous posture review. Secondary: auditors and
risk officers assessing whether the vendor's own control discipline is
credible.

**3. Search intent targeted.** "cloud security posture review";
"infrastructure security assessment"; "CSPM methodology"; "identity and
access review"; "configuration security baseline"; FR: "sécurité
infrastructure et cloud".

**4. Main subject and angle.** Angle: **controls first, claims later** — six
control domains, each answered by a control Harch operates in production code
today. No other page is structured as a map of paired
(domain → self-applied control).

**5. Information hierarchy.**
- **H1** `Reviewing environments the way we govern our own platform.`
  - chip pair: `Capability — In development` / `Our own controls — Implemented`
- **H2** `Six domains, one discipline` — the map module
  - H3 ×6: `Identity & access` / `Network & segmentation` /
    `Configuration` / `Secrets & data` / `Workloads & execution` /
    `Logging & audit`
- **H2** `Posture as a time series` — comparable snapshots argument
- **H2** `The controls we run on ourselves` — ledger table
- **H2** `Status today` — honesty block

**6. Original content outline.**
- *Intro*: posture is not a snapshot report that ages in a drawer; it is a
  time series of comparable evaluations. The mission pipeline was built for
  repeatable execution so that recurring reviews can be compared run over
  run (commercial delivery: `In development`).
- *Map cells (domain → our own control, all real)*:
  Identity & access → RBAC with five roles (OWNER/ADMIN/ANALYST/VALIDATOR/
  VIEWER) enforced server-side. Network & segmentation → tenant isolation
  between organizations, verified by automated tests. Configuration →
  provider registry + policy precedence (org default vs engagement-scoped).
  Secrets & data → data-classification allow-list (`SYNTHETIC` only by
  default; agents hold no credentials). Workloads & execution → Model
  Gateway budgets + no automatic failover (operations pause safely).
  Logging & audit → append-only audit trail: actor, action, entity,
  metadata for every state change.
- *Time-series argument*: repeated missions on the same scope produce
  comparable records; trend claims will only be made once real customer
  missions exist (labeled honestly).
- *Controls ledger*: the same six rows in mono table form with `Implemented`
  chips — the at-a-glance credibility artifact.
- *Status today*: no customer environments connected; no cloud accounts
  integrated; everything above describes the platform's own governance and
  the planned capability direction.
- *FR*: full transposition; domains re-authored («Identité et accès »,
  « Journalisation et audit »); the self-applied control names stay exact
  (RBAC, Model Gateway).

**7. Unique visual concept.** Light hero with a blueprint feel: the
Control Coverage Map is a 3×2 grid of cells aligned precisely onto a
crosshair grid (crosshairs at cell corners — the signature used as literal
scaffolding). Cells are `white` cards on `neutral-50` background. The
self-controls ledger below is dark (`neutral-950`) with hairline mono
table — the inversion (map light / proof dark) distinguishes it from
page 4.

**8. Interactive components.** **Control Coverage Map** (micro): each cell
is a button; activating a cell flips it to reveal the self-applied control
(flip = cross-fade of two layers, 200 ms). A `Show all controls` toggle
flips every cell at once. States: default / hover / flipped / focus;
`aria-pressed`, `aria-live` off-screen summary line
(`6 of 6 domains revealed`).

**9. Media and animation opportunities.** Future: an animated "control
sweep" — a scan line sweeping the grid leaving checks (marked `Future`).
Wave-1: cross-fade flips only.

**10. Primary and secondary actions.** Primary: `See the methodology →
/methodology`. Secondary: `Our platform's controls → /platform`.
Map outro: `AI security posture → /capabilities/ai-security-posture`.

**11. Internal linking strategy.** `/platform` (where the six controls live
in code); `/methodology` (recurring missions discipline);
`/capabilities/ai-security-posture` (sibling continuity);
`/capabilities/security-assessments` (one-shot vs recurring);
`/industries/saas-digital` (tenant isolation for SaaS);
`/audiences/security-professionals` (proof-minded readers);
`/knowledge/glossary` (RBAC, tenant isolation, audit trail);
`/contact`.

**12. EN/FR content requirements.** Full transposition; domain titles
re-authored for FR naturalness; control descriptions translated with
product names preserved; +15% tolerance.

**13. SEO metadata.**
- Title EN: `Infrastructure & Cloud Security — Posture Over Time | Harch` (59).
- Description EN: `Planned infrastructure and cloud security: repeatable, comparable posture snapshots per environment — on a pipeline built for recurring execution.` (146)
- Title FR: `Sécurité infrastructure & cloud — posture dans le temps` (55).
- Description FR: `Sécurité infrastructure et cloud planifiée : évaluations récurrentes et comparables par environnement, sur un pipeline d'exécution contrôlé.` (140)
- Canonical `https://harch.example/capabilities/infrastructure-cloud-security`;
  hreflang trio.
- Primary keyword: `cloud security posture`. Secondary: `infrastructure
  security review`, `CSPM methodology`, `identity access review`,
  `configuration baseline`.
- JSON-LD: `Service` (honesty pattern).

**14. Responsive behavior.** Map 3×2 → 2×3 at ≤ 1024 → 1×6 stacked at ≤ 768
with flip behavior preserved; ledger table → definition list; hero statement
full width.

**15. Accessibility.** Cells are buttons with `aria-pressed` and
descriptive names; flip layers both present to AT (no content hidden solely
by animation); map has an off-screen list equivalent; H3s per cell in DOM
order; reduced-motion → instant swap.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; map module client-side
dynamically imported; page otherwise static; CLS < 0.05 (cells fixed
aspect).

**17. Verification criteria.** G1–G10 plus: the six self-applied controls
match the real-facts register exactly (RBAC roles list, `SYNTHETIC`
allow-list, no-failover, audit fields); flip reveal works keyboard-only;
"no customer environments connected" honesty block present both locales;
grid crosshairs align to cell corners at all breakpoints.
---

## Page 7 — `/capabilities/ai-security-posture` · FR mirror `/fr/capabilities/ai-security-posture`

**Distinct pattern:** discipline-mirror page — "the controls we impose on our
own AI" turned outward; the checklist is self-referential by design.

**1. Page purpose.** Address organizations adopting AI (models, agents,
copilots) who now face an AI security posture question. Harch's authority to
review AI adoption comes from imposing exactly these disciplines on itself:
gateway-controlled model access, data classification, budgets and usage
accounting, output validation, audit. Honest: as a customer service this is
`In development`; the disciplines themselves are `Implemented` in the
platform.

**2. Intended visitor.** Primary: CTO / AI program lead preparing governance
before AI rollout. Secondary: security teams drafting AI usage policy who
need a control vocabulary.

**3. Search intent targeted.** "AI security posture"; "AI governance
controls"; "securing LLM adoption"; "model access control policy";
"AI usage accounting"; FR: "sécurité de l'IA".

**4. Main subject and angle.** Angle: **a mirror, not a lecture** — every
checklist item is a control the company runs on itself first, each linked to
the platform fact. This is what differentiates Harch from generic AI
governance advice, and it is the most self-demonstrative page of the wave.

**5. Information hierarchy.**
- **H1** `We review AI adoption the way we police our own.`
  - chip pair: `Capability — In development` / `Our own disciplines — Implemented`
- **H2** `The posture question` — 2-paragraph framing
- **H2** `The five disciplines` — the checklist module
  - H3 ×5: `Model access control` / `Data classification` / `Spend and usage
    accounting` / `Output validation` / `Traceability`
- **H2** `How we run each one ourselves` — mirror ledger
- **H2** `Guidance, not assessment` — module framing + honesty block

**6. Original content outline.**
- *Framing*: adopting AI quietly builds a new attack surface: who can call
  which model, with what data, at whose budget, whose decision approves
  output, and what the record shows afterward. Most organizations discover
  these questions after rollout. The checklist below is the order we ask
  them in — because we had to answer them for our own platform first.
- *Five disciplines (each: question → our own answer)*:
  (1) Model access control — can any component call any model? Ours: agents
  hold no credentials; every call passes the Harch Model Gateway with a
  provider registry and policy evaluation before invocation.
  (2) Data classification — what data may reach a model? Ours: an
  allow-list checked before any invocation (`SYNTHETIC` only by default).
  (3) Spend and usage accounting — do you know cost per task? Ours:
  per-mission token and cost budgets checked pre-invoke, a usage record for
  every call — refusals included.
  (4) Output validation — who signs machine output? Ours: findings remain
  drafts until a human validator decides; separation of duties enforced in
  code.
  (5) Traceability — can you reconstruct what happened? Ours: an
  append-only audit trail (actor, action, entity, metadata) plus evidence
  hashes.
- *Mirror ledger*: the five rows in mono with `Implemented` chips.
- *Honesty block*: as a service for customer environments this is `In
  development`; the checklist on this page is guidance material — it is not
  an assessment of your environment and produces no findings.
- *FR*: full transposition; « Nous auditing l'adoption de l'IA comme nous
  police la nôtre » — re-authored to `Nous évaluons l'adoption de l'IA comme
  nous contrôlons la nôtre` (natural); discipline names re-authored.

**7. Unique visual concept.** Split-mirror composition: left column (on
`neutral-950`, dark) asks the five questions in large Inter; right column
(white, hairline-bordered) answers each with our own control in mono —
visually two facing pages. Between them a vertical crosshair line (the
mirror axis — crosshair used as a seam, unique to this page). Below, the
checklist module runs on `neutral-50`; honesty block closes dark.

**8. Interactive components.** **AI Posture Checklist** (micro): five
checklist items; toggling an item marks it "asked" and reveals the paired
discipline card (our own answer). A mono progress line `3 / 5 questions
asked`. `Guidance, not an assessment` label is pinned above the module —
never dismissible. States: default / checked / focused; checkbox semantics
(`role="checkbox"`, `aria-checked`), `aria-live` progress.

**9. Media and animation opportunities.** Future: a "day in the gateway"
animation — five calls visibly classified, budgeted, recorded (marked
`Future` — the full cinematic version belongs to `/platform/model-gateway`).
Wave-1: checklist reveals only.

**10. Primary and secondary actions.** Primary: `Model Gateway →
/platform/model-gateway` (the disciplines in code). Secondary: `Talk to the
project → /contact`. Checklist outro: `The methodology → /methodology`.

**11. Internal linking strategy.** `/platform/model-gateway` (where every
discipline is enforced — the proof); `/platform/evidence-validation`
(validation + traceability deep dive); `/methodology` (discipline context);
`/industries/financial-services` (governance-heavy adopters);
`/audiences/business-leaders` (AI program owners);
`/capabilities` (portfolio); `/knowledge/glossary` (classification,
gateway, audit terms); `/contact`.

**12. EN/FR content requirements.** Full transposition; the mirror column
structure demands equal column heights — FR +15% risk handled by
auto-height rows, never truncation; discipline names re-authored for FR.

**13. SEO metadata.**
- Title EN: `AI Security Posture — Review Your AI Adoption | Harch` (53).
- Description EN: `Planned capability: reviewing customers' AI adoption with the controls we run on ourselves — gateway policies, classification, budgets, validation, audit.` (154)
- Title FR: `Posture de sécurité IA — votre adoption sous revue` (50).
- Description FR: `Axe planifié : évaluer l'adoption de l'IA avec les contrôles que nous appliquons à nous-mêmes — passerelle, classification, budgets, validation, audit.` (151)
- Canonical `https://harch.example/capabilities/ai-security-posture`;
  hreflang trio.
- Primary keyword: `AI security posture`. Secondary: `AI governance
  controls`, `LLM adoption security`, `model access control`, `AI usage
  accounting`.
- JSON-LD: `Service` (honesty pattern) — plus `FAQPage` optional on the five
  questions (only if the five are rendered as literal question headings;
  keep optional and consistent across locales).

**14. Responsive behavior.** Mirror columns stack (questions above answers,
seam line becomes a horizontal rule); checklist full width; progress line
below items; honesty block unchanged.

**15. Accessibility.** Checklist items are real checkboxes
(`role="checkbox"`, space to toggle); paired cards `aria-live`; the mirror
seam is decorative `aria-hidden`; H3 discipline names in both columns share
identical text so screen-reader order reads question→answer cleanly;
reduced-motion honored (no reveals animated).

**16. Performance.** LCP = H1 ≤ 2.5 s lab; checklist client-side
dynamically imported; static otherwise; CLS < 0.05 (progress line height
reserved).

**17. Verification criteria.** G1–G10 plus: each of the five answers maps
1:1 to the real-facts register; "guidance, not an assessment" label present
in both locales and unremovable; mirror columns contain no invented claims
(only self-applied controls); FR re-authored headings match EN one-to-one.
---

## Page 8 — `/methodology` (Engagement methodology) · FR mirror `/fr/methodology`

**Distinct pattern:** chapter ledger with oversized mono numerals and the
animated Mission Lifecycle state machine as the page's engine.

**1. Page purpose.** Set out the six-gate engagement methodology —
authorization → scoping → execution → evidence → validation → delivery —
and show that it is not documentation but enforcement: a tested mission
state machine with legal transitions, permission checks and audit entries.
This is the discipline page every other page cites.

**2. Intended visitor.** Primary: security professionals and engineering
leads deciding whether the process is real. Secondary: procurement / risk
reviewers who need a describable methodology, in writing, before any future
engagement.

**3. Search intent targeted.** "security engagement methodology";
"rules of engagement cybersecurity"; "authorized scope testing";
"evidence-based findings process"; "human validation security findings";
FR: "méthodologie d'intervention cybersécurité".

**4. Main subject and angle.** Angle: **the methodology is code** — six gates,
each stating what the platform enforces (not what people are asked to do)
and what record it leaves. Distinct from capability pages: no service is
being previewed here; the machine itself is the subject.

**5. Information hierarchy.**
- **H1** `Machine speed, human judgment, written evidence.`
  - sub-statement + `Implemented & tested` chip (the whole page describes what exists)
- **H2** `The six gates` — gate ledger
  - H3 ×6: `01 Authorization` / `02 Scoping` / `03 Execution` /
    `04 Evidence` / `05 Validation` / `06 Delivery` — each with two H4-level
    mono rows: `ENFORCED` and `RECORDED`
- **H2** `The state machine behind it` — Mission Lifecycle module
  - H3 ×2: `Legal transitions only` / `Pause, safely`
- **H2** `Assurance principles` — four dark cards (separation of duties,
  evidence integrity, no unsupervised impact, cost visibility)
- **H2** `Read the gates as a story` — one-paragraph narrative + links

**6. Original content outline.**
- *Gate 01 Authorization*: ENFORCED — an engagement exists only with a
  recorded `AuthorizationRecord`: scope, constraints, data classification;
  missions inherit it. RECORDED — the authorization itself is an auditable
  entity. Nothing runs outside a written scope.
- *Gate 02 Scoping*: ENFORCED — mission objective + coordinator-drafted plan
  (reviewable record, ≥ 3 steps); token and cost budgets set per mission.
  RECORDED — plan and budget are queryable history, not hidden prompts.
- *Gate 03 Execution*: ENFORCED — tasks assigned to logical agent roles;
  every model call passes the Model Gateway (provider registry, policy,
  classification, budgets, rate limits); agents hold no credentials.
  RECORDED — an invocation row for every call, refusals included.
- *Gate 04 Evidence*: ENFORCED — findings attach evidence records with
  content hashes; severity classification. RECORDED — the hash makes the
  claim re-checkable later; assertions never travel without artifacts.
- *Gate 05 Validation*: ENFORCED — findings stay `PROPOSED` until a human
  validator decides; the proposer cannot validate their own finding
  (compared in code). RECORDED — decision, validator, timestamp.
- *Gate 06 Delivery*: ENFORCED — reports assemble from validated findings
  only; finalization blocked while anything is unvalidated; mission
  `COMPLETED` only with a `FINAL` report. RECORDED — cost records per
  mission; complete audit trace of every state change.
- *State machine section*: statuses `PLANNING → EXECUTING → VALIDATION →
  REPORTING → COMPLETED` with `PAUSED` reachable from any active state;
  illegal transitions rejected in the service layer — covered by automated
  tests. A mission cannot skip a gate; there is no path to delivery that
  bypasses validation.
- *Assurance principles*: keep and tighten the four existing cards
  (separation of duties in code; evidence integrity via hashes; no
  unsupervised impact — no production changes, no autonomous decisions, no
  active testing against third-party systems; cost visibility — measured
  economics, synthetic fixtures carrying zero real cost in this phase).
- *Narrative*: one paragraph walking a mission through all six gates in
  sequence, ending on the audit trail.
- *FR*: full transposition; gate names «Autorisation / Cadrage /
  Exécution / Preuves / Validation / Livraison »; `ENFORCED/RECORDED` rows
  become «APPLIQUÉ» / «ENREGISTRÉ».

**7. Unique visual concept.** Ledger chapters: six full-width horizontal
rows on `white`, each led by an oversized Space Mono numeral (`01`–`06`,
~`text-6xl`, `neutral-200` ghosted) with the gate name in Inter bold
overlapping the numeral's baseline. Each row's two mono sub-rows sit right.
The state machine section flips to `neutral-950` with the diagram centered
on a crosshair grid; assurance principles are four dark cards
(`neutral-900`) on the same dark band — the page's rhythm is
light-light-light-dark-dark, breaking the strict alternation deliberately
(one exception, documented).

**8. Interactive components.** **Mission Lifecycle** (major module):
horizontal state-track diagram with five state nodes + `PAUSED` node below;
(1) click/keyboard-walk states to see the transition table row
(`PLANNING → EXECUTING ✓ legal`, `PLANNING → VALIDATION ✗ rejected`);
(2) `Run a mission` button animates the walk `PLANNING → … → COMPLETED`
(~4 s, cancelable, reduced-motion → static highlight stepping);
(3) `Try an illegal jump` button attempts `PLANNING → VALIDATION` and shows
  the rejection note verbatim from the service-layer rule (tested). States:
  idle / walking / paused / rejected / completed; `aria-live="polite"` on the
  transcript line; every state change announced.

**9. Media and animation opportunities.** Future: cinematic gate-walk film
(one continuous shot through the six gates with audit lines stamping);
marked `Future — Wave-2 cinematic`. Wave-1: the lifecycle walk is the
animation.

**10. Primary and secondary actions.** Primary: `See it in the platform →
/platform`. Secondary: `Evidence & validation → /platform/evidence-validation`.
Gate 01 outro: `Authorization records → /platform`. Final: `Talk to the
project → /contact`.

**11. Internal linking strategy.** `/platform` (the machine's home);
`/platform/evidence-validation` (gates 04–06 deep dive);
`/platform/model-gateway` (gate 03's enforcement point);
`/platform/ai-workforce` (who executes — roles);
`/capabilities` (the directions this method serves); `/company` (why: the
founder's separation-of-duties decision); `/contact`.

**12. EN/FR content requirements.** Full transposition; numerals and state
constants (`PLANNING`…) stay EN mono; gate titles translated; the illegal-
jump rejection message is a quoted platform behavior — translate the
explanation, keep the mono command form in EN with FR gloss.

**13. SEO metadata.**
- Title EN: `Methodology — Authorization to Delivery | Harch` (47).
- Description EN: `Six enforced gates: authorization, scoping, execution, evidence, validation, delivery — encoded in a tested state machine, not in guidelines.` (141)
- Title FR: `Méthodologie — de l'autorisation à la livraison | Harch` (55).
- Description FR: `Six portes appliquées : autorisation, cadrage, exécution, preuves, validation, livraison — encodées dans une machine à états testée.` (132)
- Canonical `https://harch.example/methodology`; hreflang trio.
- Primary keyword: `security engagement methodology`. Secondary: `rules of
  engagement security testing`, `authorized scope`, `evidence-based
  findings`, `human validation gates`, `mission state machine`.
- JSON-LD: `HowTo` (name = the six-gate methodology; 6 `HowToStep`s named
  after the gates; description honest "implemented and enforced in the
  platform, covered by automated tests").

**14. Responsive behavior.** Gate rows: numeral shrinks to `text-4xl` and
sits inline with the title at ≤ 768; ENFORCED/RECORDED rows stack; state
track becomes vertical rail with `PAUSED` to the right; walk button full
width; assurance cards 2-col → 1-col.

**15. Accessibility.** Lifecycle module: nodes are buttons in DOM order
matching visual left-right; transcript `aria-live="polite"`; the walk
animation respects `prefers-reduced-motion` (static step highlighting);
rejection demo is a button, not auto-playing; H3 gate names sequential
`01`–`06`; landmarks per shared baseline.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; lifecycle module client-side
dynamically imported; gate ledger is pure static text (server-rendered);
CLS < 0.05 (transcript line height reserved).

**17. Verification criteria.** G1–G10 plus: transition table matches
`MISSION_TRANSITIONS` in `src/lib/domain.ts` exactly; the illegal-jump demo
rejection text matches the service-layer rule; six HowToSteps present in
JSON-LD; numerals `01`–`06` render in Space Mono; FR gate titles are
re-authored; the one documented alternation break (double dark band) is
present and intentional.
---

## Page 9 — `/industries` (index) · FR mirror `/fr/industries`

**Distinct pattern:** editorial index built on a constant/variable argument —
what is identical across sectors vs what genuinely changes; expanders instead
of the explorer used on `/capabilities`.

**1. Page purpose.** State the company's breadth principle (all sectors,
never one market; Morocco-rooted, international ambition) and open the three
sector entries by showing what actually differs per sector — vocabulary,
compliance context, risk tolerance — while the discipline (authorization,
evidence, validation) stays constant. Route to the three sector pages.

**2. Intended visitor.** Primary: an executive scanning whether their sector
is served at all. Secondary: content-landers from search who need the "one
discipline, every sector" thesis in one read.

**3. Search intent targeted.** "cybersecurity by industry";
"financial services security"; "SaaS security"; "OT / industrial
cybersecurity"; "sector-specific security programs"; FR: "cybersécurité par
secteur".

**4. Main subject and angle.** Angle: **constant / variable** — the only
index organized as a two-column thesis (what never changes vs what changes)
with the sector entries as the "variable" evidence. Avoids template feel by
being an argument, not a menu.

**5. Information hierarchy.**
- **H1** `One discipline. Every sector.`
  - sub-statement + `Sector programs — In development` chip
- **H2** `What stays constant` — five mono rows (the non-negotiables)
- **H2** `What genuinely changes` — three expanders
  - H3 ×3: `The vocabulary` / `The oversight context` / `The blast radius`
- **H2** `Three entries, open today` — sector cards ×3
  - H3 ×3: `Financial services` / `SaaS & digital` / `Industrial & OT`
- **H2** `Not on this list yet` — honest breadth statement

**6. Original content outline.**
- *Sub-statement*: Harch Security serves all audiences and sectors, from a
  Morocco-rooted engineering base with international ambition; it will not
  become a single-market shop. Sector entries below are planned capability
  directions — `In development` — until launch.
- *Constants (5 rows)*: recorded authorization before any work; written
  scope inherited by every mission; hash-verified evidence; human validation
  with separation of duties; a complete audit trail. These do not bend for
  any sector.
- *Variables (3 expanders)*: **Vocabulary** — a bank speaks to its
  supervisor, a SaaS to its tenants, a plant to its safety engineers; the
  same findings are framed differently. **Oversight context** — regulatory
  intensity and documentation expectations differ; the platform's audit
  trail covers all of them equally. **Blast radius** — the consequence of a
  mistake differs from transaction to outage to physical process; restraint
  (passive-first, no unsupervised impact) scales with it.
- *Sector cards*: one honest line each + status chips:
  financial services — oversight-grade traceability (`In development`);
  SaaS & digital — multi-tenant discipline (`In development`);
  industrial & OT — authorization-first restraint (`In development`).
- *Breadth statement*: sectors not listed (health, public sector,
  telecom…) are not unserved — they are simply not yet written up; nothing
  about them will be claimed until a program exists.
- *FR*: full transposition; «Une discipline. Tous les secteurs.»

**7. Unique visual concept.** Two-column ledger hero: left column (dark
panel) lists the five constants as mono rows; right column (light) holds the
three expanders — the constant/variable thesis literally drawn. Sector
cards below as three wide horizontal rows (not a 3-col grid — avoids the
"index template" look), each row: sector glyph, name, one line, arrow.
Crosshair grid appears once, behind the constants panel only. Rhythm: dark
panel band → white expanders → `neutral-50` rows → dark closing statement.

**8. Interactive components.** **Constant/variable expanders** (micro): the
three `What changes` items expand one-at-a-time (accordion, `aria-expanded`,
keyboard operable, no auto-open). Sector rows are links (not buttons).
Optional mono counter `2 / 3 open` — decorative, `aria-hidden`.

**9. Media and animation opportunities.** Future: a slow panning "sector
strip" film (office tower → cloud console → plant floor) crossfading over
the crosshair grid (marked `Future`). Wave-1: expanders only.

**10. Primary and secondary actions.** Primary: `Financial services →
/industries/financial-services`. Secondary: `All capabilities →
/capabilities`. Per-row CTAs to the two other sector pages.

**11. Internal linking strategy.** The three sector pages (the page's job);
`/capabilities` (what the discipline produces); `/methodology` (the
constants in detail); `/platform` (the machine behind the constants);
`/company` (the breadth principle as a founder decision); `/contact`.

**12. EN/FR content requirements.** Full transposition; expander titles
re-authored; constants keep platform vocabulary with FR glosses; +15%
tolerance; sector names use French market conventions («Services
financiers», «SaaS & digital», «Industriel & OT»).

**13. SEO metadata.**
- Title EN: `Industries — One Discipline, Every Sector | Harch` (49).
- Description EN: `Sector entries: financial services, SaaS and digital, industrial and OT — one authorization-first discipline across all of them, never one market.` (146)
- Title FR: `Secteurs — une discipline, tous les secteurs | Harch` (52).
- Description FR: `Entrées sectorielles : services financiers, SaaS et digital, industriel et OT — une discipline fondée sur l'autorisation, jamais un seul marché.` (144)
- Canonical `https://harch.example/industries`; hreflang trio.
- Primary keyword: `cybersecurity by industry`. Secondary: `financial
  services security`, `SaaS security`, `OT security`, `industrial
  cybersecurity`, `sector security programs`.
- JSON-LD: `CollectionPage` + `ItemList` (three entries).

**14. Responsive behavior.** Two-column hero stacks (constants above
variables); expanders full width; sector rows keep horizontal shape but wrap
to two lines; breadth statement unchanged.

**15. Accessibility.** Accordion buttons with `aria-expanded` +
`aria-controls`; panels not focusable when closed; one H1; H3s in order;
constants panel is a list with `aria-label` "constant disciplines";
reduced-motion: no height animations (snap open).

**16. Performance.** LCP = H1 ≤ 2.5 s lab; expanders are client-side
details/summary or minimal JS (prefers native `<details>` styling);
otherwise static; CLS < 0.05 (panels animate height only with
reduced-motion off — reserve min-heights).

**17. Verification criteria.** G1–G10 plus: five constants match the
real-facts register; all three sector rows link correctly with
`In development` chips; the breadth statement includes the explicit "not
claimed until a program exists" sentence in both locales; accordion
keyboard walkthrough passes.
---

## Page 10 — `/industries/financial-services` · FR mirror `/fr/industries/financial-services`

**Distinct pattern:** traceability ledger — the sector page whose centerpiece
is a (clearly synthetic) regulator's ledger excerpt; light, formal, quiet.

**1. Page purpose.** Show why financial institutions are a natural first
audience for this platform: oversight expects traceable, verifiable records —
and the platform produces hash-verified evidence, human validation with
separation of duties, and an append-only audit trail **by construction**, not
as report packaging. Honest: sector program `In development`; no financial
client exists.

**2. Intended visitor.** Primary: CISO / risk officer at a bank, insurer or
fintech evaluating early-stage vendors. Secondary: compliance staff seeking
documentation discipline they can defend to a supervisor.

**3. Search intent targeted.** "financial services cybersecurity";
"audit-ready security findings"; "evidence chain of custody security";
"regulator-ready security documentation"; FR: "cybersécurité services
financiers".

**4. Main subject and angle.** Angle: **audit-grade by construction** — the
evidence chain (hash → validation decision → final report → audit entry) is
the product for this audience, shown as a ledger excerpt. Distinct: the only
page displaying a tabular "regulator's view" of platform records.

**5. Information hierarchy.**
- **H1** `Oversight expects records. The platform produces them natively.`
  - chip pair: `Sector program — In development` / `Traceability machinery — Implemented`
- **H2** `What oversight actually asks for` — three mono rows
- **H2** `A finding's paper trail` — Regulator's Ledger module
  - H3 ×4: `Draft` / `Evidence & hash` / `Validation decision` / `Report & audit`
- **H2** `What the trail proves` — argument
- **H2** `Separation of duties as a control` — paragraph
- **H2** `Status today` — honesty block

**6. Original content outline.**
- *What oversight asks (3 rows)*: who did what and when (audit trail:
  actor, action, entity, metadata); on what basis (evidence records with
  content hashes); under whose decision (recorded validation decisions —
  findings remain drafts until a human validator decides).
- *Ledger excerpt (module content — all rows marked `SYNTHETIC SAMPLE`)*:
  rows like: `2026-…-… · MISSION-101 · FINDING proposed · actor: analyst-role
  · evidence hash: sha256:…9f3c`; `… · FINDING validated · actor:
  validator-role · decision: approve (executor ≠ validator enforced)`;
  `… · REPORT finalized · zero unvalidated findings`; `… · MISSION completed
  · final report exists`. A mono table with hairline rows; each row
  expandable to its explanation.
- *What the trail proves*: reports reference verifiable artifacts rather
  than assertions; a supervisor's question ("show me the basis for finding
  14") is answered by hash, not by email archaeology.
- *Separation of duties paragraph*: the validator cannot be the proposer —
  enforced by code comparing task executor to validating user — the exact
  control structure auditors try to establish in organizations, already
  machine-enforced here.
- *Status*: no financial-services engagement has ever run; no client
  exists; the direction is `In development`. No compliance mapping (no
  certifications, no PASSI) will be claimed until real.
- *FR*: full transposition — strong FR localization expected (French
  financial readers); «piste d'audit», «séparation des tâches», register
  formal «vous».

**7. Unique visual concept.** Light, formal page: generous margins, mono
ledger table as the centerpiece on `neutral-50`, single accent — the sky
hashes. The ledger table mimics an audit journal (hairline borders,
right-aligned timestamps in Space Mono, `SHA-256` chips). Dark closing band
with the honesty block. Crosshair grid minimal — only at the ledger's
header row corners. No card grid anywhere (distinct from every other page).

**8. Interactive components.** **Regulator's Ledger** (micro): a mono table
of 5–6 synthetic rows; each row expands (accordion) to an explanation card
(what this record type proves). A `SYNTHETIC SAMPLE` banner is pinned above
the table — non-dismissible. Keyboard: rows are buttons with `aria-expanded`;
the banner is `aria-hidden` for visual, plus visible text.

**9. Media and animation opportunities.** Future: a "chain of custody" film
— one finding's records linking end-to-end (marked `Future`). Wave-1:
expansion only.

**10. Primary and secondary actions.** Primary: `The evidence machinery →
/platform/evidence-validation`. Secondary: `Talk to the project → /contact`.
Ledger outro: `Methodology → /methodology`.

**11. Internal linking strategy.** `/platform/evidence-validation` (the
machinery this page previews); `/methodology` (gates as a compliance
narrative); `/platform` (architecture credibility); `/capabilities`
(direction context); `/industries` (sibling sectors); `/company` (founder
decision on evidence); `/contact`.

**12. EN/FR content requirements.** Full transposition with priority
quality bar (expected first real FR audience); ledger rows keep EN mono
commands (platform constants) with FR explanation cards; dates locale
format `JJ/MM/AAAA` in FR rendering; +15% tolerance.

**13. SEO metadata.**
- Title EN: `Financial Services — Audit-Grade Traceability | Harch` (53).
- Description EN: `Planned sector direction: hash-verified evidence, append-only audit logs and human validation gates — oversight-grade traceability by construction.` (147)
- Title FR: `Services financiers — traçabilité de niveau audit | Harch` (57).
- Description FR: `Axe sectoriel planifié : preuves hachées, journaux d'audit en append-only et validation humaine — la traçabilité qu'attend la supervision.` (138)
- Canonical `https://harch.example/industries/financial-services`; hreflang
  trio.
- Primary keyword: `financial services cybersecurity`. Secondary: `audit
  trail security findings`, `evidence chain of custody`, `separation of
  duties control`, `regulator-ready documentation`.
- JSON-LD: `WebPage` + `BreadcrumbList` (Industries → Financial Services;
  `about` → the sector).

**14. Responsive behavior.** Ledger table → stacked row-cards at ≤ 768 with
timestamp above content; expansions keep accordion behavior; three mono
"asks" rows stack.

**15. Accessibility.** Table uses `role="table"` semantics or is
re-structured as a list at mobile with the same labels; expanded panels
`aria-live` polite; one H1; banners are text (not color-only); hash chips
are text with `aria-hidden` decorative brackets only.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; ledger module is light client
JS; static otherwise; CLS < 0.05 (expansion height reserved per row
min-height).

**17. Verification criteria.** G1–G10 plus: every ledger row is
machine-plausible against the real record types (`AuditLog`, `Evidence`,
`Finding`, `Report`) — no invented field names; `SYNTHETIC SAMPLE` banner
present both locales; no certification/PASSI/compliance-mapping claims
anywhere; separation-of-duties statement matches the code-enforced rule.
---

## Page 11 — `/industries/saas-digital` · FR mirror `/fr/industries/saas-digital`

**Distinct pattern:** split-screen paired composition — two tenant panes and
a wall; the page's argument is drawn literally as its layout.

**1. Page purpose.** Address SaaS and digital product companies on the one
control they cannot get wrong: tenant isolation — and prove Harch takes it
seriously by running and testing tenant separation on its own platform
before reviewing anyone else's. Honest: sector program `In development`;
multi-tenant review experience to be earned, not claimed.

**2. Intended visitor.** Primary: SaaS CTO / platform lead designing or
defending multi-tenant architecture. Secondary: product security owners
thinking about per-tenant data scoping.

**3. Search intent targeted.** "SaaS security"; "multi-tenant isolation
review"; "tenant data isolation verification"; "per-tenant access control";
FR: "sécurité SaaS".

**4. Main subject and angle.** Angle: **we test our own wall** — tenant
isolation is verified by automated tests in the platform today; the
sector's core concern is answered by a control we run on ourselves, then
would review for customers. The split-screen page draws tenants as panes.

**5. Information hierarchy.**
- **H1** `Multi-tenant is a discipline. We run one ourselves.`
  - chip pair: `Sector program — In development` / `Tenant isolation — Implemented & tested`
- **H2** `The one control that cannot slip` — argument
- **H2** `The wall, in practice` — Tenant Isolation Panes module
  - H3 ×2: `Inside tenant A` / `Inside tenant B`
- **H2** `How the platform keeps the wall` — three ledger rows
- **H2** `From running it to reviewing it` — transition paragraph
- **H2** `Status today` — honesty block

**6. Original content outline.**
- *Argument*: a SaaS product's trust is concentrated in one control —
  no tenant ever sees another's records. It fails silently when it fails;
  therefore it must be enforced structurally and tested continuously, not
  reviewed once.
- *Panes module*: two side-by-side panes (tenant A / tenant B) each listing
  the same synthetic record types (clients, missions, findings); a
  cross-tenant request toggle demonstrates the wall: requesting tenant B's
  data from tenant A's session returns nothing — the pane flashes the mono
  response `EMPTY — tenant scope enforced`, with a note that exactly this
  behavior is covered by an automated test.
- *Wall ledger (3 rows)*: tenant-scoped queries from the first record
  onward; RBAC roles bounded within tenant scope; audit entries carrying
  the actor and entity so cross-tenant attempts are visible afterward.
- *Transition paragraph*: running isolation in-house is the floor; the
  sector program (`In development`) turns the same discipline outward —
  reviewing customers' isolation designs, or providing per-tenant evidence
  of separation.
- *Status*: no SaaS customer, no tenant review delivered, no SaaS-specific
  program beyond direction; the facts above describe Harch's own platform.
- *FR*: full transposition; « cloisonnement des locataires » (tenant
  isolation), register formal.

**7. Unique visual concept.** The split-screen is the layout: hero splits
into two panes divided by a vertical hairline "wall" (with a small
crosshair marking the seam — the only crosshair on the page); left pane
dark `neutral-900`, right pane light `neutral-50` — literally different
surfaces to make the same records. Below, standard alternation resumes
(`white` ledger → `neutral-950` closing). This page's hero is a diagram,
not a statement block — unique among sector pages.

**8. Interactive components.** **Tenant Isolation Panes** (micro): the
cross-tenant request toggle (a single button `Request tenant B data from
tenant A session`); on activation the right pane empties to the mono
response and an audit row stamps beneath (`tenant scope enforced —
recorded`); a `reset` returns both panes. States: idle / requesting /
blocked / reset; `aria-live` on both panes and the audit line; keyboard
operable; no timing dependence.

**9. Media and animation opportunities.** Future: a two-pane film where a
request visibly hits the wall and returns empty, with the audit entry
stamping (marked `Future`). Wave-1: pane swap animation, 200 ms,
reduced-motion safe.

**10. Primary and secondary actions.** Primary: `The architecture →
/platform` (where isolation lives). Secondary: `SaaS-capability context →
/capabilities`. Panes outro: `Talk to the project → /contact`.

**11. Internal linking strategy.** `/platform` (architecture — isolation in
code); `/platform/evidence-validation` (records that prove separation);
`/capabilities/application-security` (SaaS codebases);
`/capabilities` (portfolio); `/industries` (siblings);
`/audiences/developers-engineering` (build audience);
`/knowledge/glossary` (tenant isolation, RBAC); `/contact`.

**12. EN/FR content requirements.** Full transposition; pane labels
(`TENANT A / TENANT B`) stay EN mono; body +15%; «locataire» used
consistently for tenant.

**13. SEO metadata.**
- Title EN: `SaaS & Digital — Tenant Isolation Discipline | Harch` (52).
- Description EN: `Planned sector direction: multi-tenant products demand isolation — we run and test tenant separation on our own platform before reviewing anyone else's.` (152)
- Title FR: `SaaS & digital — discipline de cloisonnement | Harch` (52).
- Description FR: `Axe planifié : les produits multi-locataires exigent l'isolation — nous testons le cloisonnement sur notre propre plateforme avant de le reviewer ailleurs.` (155)
- Canonical `https://harch.example/industries/saas-digital`; hreflang trio.
- Primary keyword: `SaaS security`. Secondary: `multi-tenant isolation`,
  `tenant data separation`, `per-tenant access control`, `SaaS platform
  security review`.
- JSON-LD: `WebPage` + `BreadcrumbList` (Industries → SaaS & digital).

**14. Responsive behavior.** Panes stack vertically (A above B) at ≤ 768;
the "wall" becomes a horizontal rule between them; toggle stays full width;
ledger rows stack.

**15. Accessibility.** Panes are regions with `aria-label` (`Tenant A
records`, `Tenant B records`); toggle is a button with result announced via
`aria-live`; the wall is decorative; H1/H2/H3 order clean; reduced-motion
disables pane swap animation.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; panes module client-side
dynamically imported; static otherwise; CLS < 0.05 (pane min-height
reserved).

**17. Verification criteria.** G1–G10 plus: pane records use only real
record types; the blocked response matches the tested tenant-isolation
behavior (empty result, audit recorded); "no SaaS customer" honesty block
in both locales; panes visually distinct surfaces in both themes.
---

## Page 12 — `/industries/industrial-ot` · FR mirror `/fr/industries/industrial-ot`

**Distinct pattern:** blueprint/plan view — the page is composed like an
engineering plan sheet with title block; the Authorization Boundary module
is the drawing.

**1. Page purpose.** Address industrial and OT operators with the one
message that matters: restraint as a control. In environments where a
mistake can stop a physical process, the platform's discipline — explicit
written authorization, no unsupervised impact, no active testing against
third-party systems, passive-first review — is the credible posture.
Honest: sector program `In development`; no OT environment has ever been
touched.

**2. Intended visitor.** Primary: OT / ICS security lead or plant
engineering manager. Secondary: corporate risk with industrial sites in
scope, checking vendor restraint claims.

**3. Search intent targeted.** "OT cybersecurity"; "industrial control
system security review"; "ICS passive assessment"; "OT rules of
engagement"; FR: "cybersécurité industrielle OT".

**4. Main subject and angle.** Angle: **restraint, drawn as a boundary** —
the page's central drawing is an authorization boundary: inside (passive
review) vs outside (active probing — explicitly blocked without recorded
authorization). For OT the restraint *is* the qualification argument.

**5. Information hierarchy.**
- **H1** `In environments that can break, restraint is the control.`
  - chip pair: `Sector program — In development` / `Authorization discipline — Implemented`
- **H2** `Why passive-first is non-negotiable here` — argument
- **H2** `The boundary, drawn` — Authorization Boundary module
  - H3 ×2: `Inside the perimeter — passive review` / `Outside — requires recorded authorization`
- **H2** `What passive review still delivers` — ledger rows
- **H2** `Where active work would begin` — honest future statement
- **H2** `Status today` — honesty block

**6. Original content outline.**
- *Argument*: active scanning has no place on a process network without
  explicit, written, per-scope authorization — in OT even "read-only"
  probes can disturb fragile protocols. The platform's answer is the
  authorization record: scope, constraints and classification in writing
  before anything exists; missions inherit it and cannot exceed it.
- *Boundary module content*: inside the perimeter — documentation review,
  configuration and architecture analysis, passive observation data the
  customer supplies, findings drafted from it (evidence still
  hash-verified, still human-validated). Outside — active probing,
  performance testing, exploitation: each shown as blocked with the mono
  note `requires recorded authorization — none may be assumed`. The
  platform-level rule displayed: no active testing against third-party
  systems; no unsupervised impact; operations pause safely rather than
  improvising.
- *Passive ledger rows*: authorization records as the gate; scoping with
  constraints carried per mission; evidence and validation unchanged by
  the environment; audit trail of every step.
- *Future statement*: OT-specific program maturity (passive monitoring
  integrations, segmented review methods) is `Long-term objective` — not
  promised.
- *Status*: no industrial or OT environment has been reviewed; no OT
  customer exists; the direction is `In development`.
- *FR*: full transposition; «périmètre», «relevés passifs»,
  «aucune improvisation»; OT kept as-is ("OT" is standard usage).

**7. Unique visual concept.** A plan sheet: light `neutral-50` page framed
by a thin border with a mono **title block** in the corner (like an
engineering drawing: `HARCH SECURITY / SECTOR ENTRY / INDUSTRIAL & OT /
STATUS: IN DEVELOPMENT`). The Authorization Boundary is drawn as a large
blueprint-style rectangle on the crosshair grid — the grid is the drawing
paper (densest crosshair usage of the wave, still sky-20%). Inside the
rectangle: passive activities; outside: blocked probes drawn as crossed
lines. Dark closing band for status.

**8. Interactive components.** **Authorization Boundary** (micro): toggle
`Active probing` → when engaged it is refused: the outside elements stay
crossed and a mono note appears `OUTSIDE SCOPE — requires recorded
authorization (none exists in this sample)`. A second toggle `Passive review`
engages normally. States: default / engaged / refused / focus; toggles are
switches with `role="switch"`, `aria-checked`, refusal note `aria-live`.

**9. Media and animation opportunities.** Future: plan-sheet film zooming
from title block to perimeter with probes stopped at the line (marked
`Future`). Wave-1: toggle refusal animation only.

**10. Primary and secondary actions.** Primary: `Authorization in the
methodology → /methodology` (gate 01). Secondary: `Talk to the project →
/contact`. Boundary outro: `Sectors → /industries`.

**11. Internal linking strategy.** `/methodology` (authorization gate —
this page's backbone); `/platform` (the machinery enforcing scope);
`/capabilities/security-assessments` (assessments as authorized missions);
`/industries` (siblings); `/capabilities` (portfolio);
`/company` (restraint as founder principle); `/contact`.

**12. EN/FR content requirements.** Full transposition; title block fields
keep EN mono constants; boundary labels bilingual FR; +15% tolerance.

**13. SEO metadata.**
- Title EN: `Industrial & OT — Authorization-First Review | Harch` (52).
- Description EN: `Planned sector direction for industrial environments: no unsupervised impact, passive-first review, active probing only with recorded authorization.` (148)
- Title FR: `Industriel & OT — revue « autorisation d'abord »` (48).
- Description FR: `Axe planifié pour les environnements industriels : aucun impact non supervisé, revue passive d'abord, tests actifs sur autorisation enregistrée.` (144)
- Canonical `https://harch.example/industries/industrial-ot`; hreflang trio.
- Primary keyword: `OT cybersecurity`. Secondary: `ICS security review`,
  `passive OT assessment`, `OT rules of engagement`, `industrial security
  program`.
- JSON-LD: `WebPage` + `BreadcrumbList` (Industries → Industrial & OT).

**14. Responsive behavior.** Plan sheet border drops at ≤ 768 (content
full-bleed with a small title strip pinned top); boundary drawing scales
to width; toggles stack full width; ledger rows stack.

**15. Accessibility.** Title block text is real text (not image);
boundary drawing has a text alternative (ordered list of inside/outside
items, visually hidden but present); switches `role="switch"` +
`aria-checked`; refusal announced; reduced-motion honored.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; boundary module client-side,
dynamically imported; SVG inline < 15 KB; otherwise static; CLS < 0.05.

**17. Verification criteria.** G1–G10 plus: refusal message states "none
exists in this sample" (honesty even in illustration); no claim of any OT
review ever conducted; passive ledger rows match platform facts;
title-block `STATUS: IN DEVELOPMENT` present in both locales.
---

## Page 13 — `/platform` (index — the Harch Platform story) · FR mirror `/fr/platform`

**Distinct pattern:** layered architecture canvas — the page *is* the
architecture diagram; the Harch Architecture Explorer is its body.

**1. Page purpose.** Tell the platform story: a proprietary, Harch-owned
operating system for security work (mission orchestration, an AI workforce
on a leash, a Model Gateway, evidence and validation machinery) — implemented
and tested today, with honest markers on what is disabled or pending. This
is where the homepage's stage claim is proven in depth.

**2. Intended visitor.** Primary: technical evaluators (engineers, security
architects) who want the system's shape. Secondary: business readers
following the homepage's "The platform" CTA seeking substance behind the
honesty.

**3. Search intent targeted.** "AI security platform architecture";
"AI agent orchestration platform"; "model gateway"; "security operations
platform"; "Harch Platform"; FR: "plateforme de sécurité IA".

**4. Main subject and angle.** Angle: **the architecture is the argument** —
five stacked layers, each clickable, each stating what it does and its exact
status; the drawing doubles as the table of contents for the three platform
deep pages.

**5. Information hierarchy.**
- **H1** `A platform, not a wrapper.`
  - sub-statement + status chips (`Core — Implemented & tested` /
    `Production AI — Disabled, awaiting clearance`)
- **H2** `The five layers` — Architecture Explorer
  - H3 ×5: `Site & operator app` / `API layer` / `Domain services` /
    `Harch Model Gateway` / `Data & audit`
- **H2** `The engineering record` — stat band (tests, docs, ADRs)
- **H2** `Three stories, told in depth` — link cards to the deep pages
  - H3 ×3: `The AI workforce` / `The Model Gateway` / `Evidence & validation`
- **H2** `What is deliberately not built yet` — extension-point honesty list

**6. Original content outline.**
- *Sub-statement*: "The Harch Platform is proprietary software built by
  HarchCorp: one modular monolith holding the site, the operator app, the
  API, the domain services and the Model Gateway. The company is never a
  thin interface around a model API — the operating system is the asset."
- *Explorer layers (facts per layer)*:
  (1) Site & operator app — corporate website plus a server-guarded
  operator application; sessions via scrypt-hashed credentials and
  HttpOnly cookies.
  (2) API layer — JSON routes for auth, catalog, workflow and gateway;
  every mutating action RBAC-checked.
  (3) Domain services — mission workflow with an enforced state machine;
  engagement/mission/task domain model; catalog of clients, engagements,
  authorizations.
  (4) Harch Model Gateway — provider registry, policy evaluation,
  budgets, usage accounting; mock provider enabled; GLM connector
  implemented but disabled (production use awaits contractual clearance).
  (5) Data & audit — Prisma over SQLite (dev, PostgreSQL-ready);
  append-only audit log; evidence content hashes.
- *Stat band (Space Mono, 6 cells)*: `22 automated tests`, `10 engineering
  docs`, `6 ADRs`, `4 logical agent roles`, `6 mission states`, `2 model
  providers (1 enabled · 1 disabled)`.
- *Deep-page cards*: three cards with one-line teasers and arrows to
  `/platform/ai-workforce`, `/platform/model-gateway`,
  `/platform/evidence-validation`.
- *Not-built-yet list (from the architecture doc, verbatim facts)*:
  customer-facing access (stage 2); GLM activation (awaiting clearance);
  evidence object storage (hashes + descriptions today); durable job
  queue (tasks are operator-triggered; background scheduling is backlog).
- *FR*: full transposition; layer names translated («Passerelle de modèles»
  keeps "Harch Model Gateway" as product name in parens); stat cells keep
  numerals.

**7. Unique visual concept.** Full-bleed dark canvas: the explorer is a
stacked layer diagram (five horizontal slabs, widest at bottom — data; the
gateway slab highlighted with sky edge as the crown piece). Layers sit on
the crosshair grid (register marks at layer corners, blueprint style).
Stat band below on `white` with 6 mono cells; deep-page cards `neutral-50`;
not-built-yet list closes dark. This is the most diagram-led page of the
site.

**8. Interactive components.** **Harch Architecture Explorer** (major):
each layer slab is a button; selecting a slab slides it open (a panel
inside the slab expands) revealing the layer's fact list + status chip;
only one slab open at a time; the gateway slab's panel also embeds a
`Deep dive →` link to `/platform/model-gateway`. States: closed / open /
hover / focus; `aria-pressed` per slab; expanded content `aria-live`;
keyboard up/down traverses slabs, Enter toggles.

**9. Media and animation opportunities.** Future: a cinematic "walk the
stack" video — camera descending layer by layer with callouts (marked
`Future — Wave-2 cinematic`). Wave-1: slab expansion animation, 250 ms,
reduced-motion → instant.

**10. Primary and secondary actions.** Primary: `The Model Gateway →
/platform/model-gateway` (most distinctive layer). Secondary: `AI workforce
→ /platform/ai-workforce`. Tertiary: `Evidence & validation →
/platform/evidence-validation`. Footer: `Engineering record →
/audiences/developers-engineering`.

**11. Internal linking strategy.** The three deep pages (the explorer
routes to all three); `/methodology` (the discipline the layers enforce);
`/audiences/developers-engineering` (the stack page); `/company` (founder's
platform-ownership decision); `/capabilities` (what the platform will be
aimed at commercially); `/contact`.

**12. EN/FR content requirements.** Full transposition; layer fact lists
+15% tolerance; product names preserved in FR with FR glosses
(« la passerelle de modèles » on first mention).

**13. SEO metadata.**
- Title EN: `The Harch Platform — AI-Native Security Operations` (50).
- Description EN: `The platform behind the company: mission orchestration, four agent roles, Model Gateway, evidence, human validation, audit — implemented and tested.` (148)
- Title FR: `La plateforme Harch — opérations de sécurité natives IA` (55).
- Description FR: `La plateforme derrière l'entreprise : orchestration des missions, quatre rôles d'agents, Model Gateway, preuves, validation humaine, audit.` (139)
- Canonical `https://harch.example/platform`; hreflang trio.
- Primary keyword: `AI security platform`. Secondary: `model gateway`,
  `AI agent orchestration`, `security operations platform`, `mission state
  machine`, `Harch Platform`.
- JSON-LD: `SoftwareApplication` (name "Harch Platform"; applicationCategory
  `SecurityApplication`; operatingSystem "Web"; description carrying the
  development-stage honesty sentence; NO aggregateRating, NO offers — none
  exist).

**14. Responsive behavior.** Layer diagram becomes a vertical stack of
accordion slabs at ≤ 768 (full width, expansion preserved); stat band
6 → 3 → 2 cells; deep cards 3-col → 1-col stack.

**15. Accessibility.** Slabs are buttons with `aria-pressed` and
`aria-controls`; expanded region `role="region"`; diagram has an off-screen
equivalent list of layers; H3s = layer names in DOM order top-to-bottom
matching visual; reduced-motion honored.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; explorer client-side
dynamically imported; layers are inline SVG + text; stat band static;
CLS < 0.05 (slab expansion reserves height via min-height per slab).

**17. Verification criteria.** G1–G10 plus: layer facts match
`docs/02_ARCHITECTURE.md` (route groups, service modules, storage);
not-built-yet list matches the documented extension points exactly; stat
band numbers = 22 / 10 / 6 / 4 / 6 / 2; SoftwareApplication JSON-LD has
zero rating/offer fields; the disabled-GLM statement includes "awaiting
contractual clearance" in both locales.
---

## Page 14 — `/platform/ai-workforce` · FR mirror `/fr/platform/ai-workforce`

**Distinct pattern:** role board — four role cards on a grid with permission
chips, plus a live separation-of-duties check demo; mono-permission
aesthetic.

**1. Page purpose.** Explain the AI workforce as it actually exists: four
**logical agent roles** (coordinator, analyst, validator, reporter) whose
permissions are enforced in code — never by prompts — and whose outputs are
drafts until a human decides. Demonstrate the separation-of-duties rule
interactively, because it is the control that makes an AI workforce
defensible.

**2. Intended visitor.** Primary: security professionals and AI-curious
engineers assessing "agents doing security work" claims. Secondary:
leaders wanting to understand what "AI workforce" concretely means here.

**3. Search intent targeted.** "AI agents for security operations";
"agent permissions enforcement"; "human in the loop AI security";
"separation of duties AI"; "AI workforce platform"; FR: "main-d'œuvre IA".

**4. Main subject and angle.** Angle: **roles on a leash** — a role board
with explicit permission keys, and the refusal demo: try to let the
proposer validate their own finding — the platform refuses, in code. No
other page lets the visitor trigger a refusal that mirrors a tested rule.

**5. Information hierarchy.**
- **H1** `Four roles. Permissions in code, not in prompts.`
  - status chips: `Role model — Implemented` / `Autonomy — Deliberately absent`
- **H2** `The board` — role cards
  - H3 ×4: `Mission Coordinator` / `Security Analyst` / `Independent
    Validator` / `Reporting Specialist`
- **H2** `Try to break the rule` — separation-of-duties demo
- **H2** `Why humans stay in the loop` — argument
- **H2** `What the workforce is not` — honest limits list

**6. Original content outline.**
- *Role cards (exact platform facts)*:
  Mission Coordinator — organizes missions, drafts plans, tracks workflow
  state; permissions `mission:plan`, `task:assign`.
  Security Analyst — analyzes synthetic technical fixtures and drafts
  findings; permission `finding:propose`.
  Independent Validator — checks consistency of findings and evidence;
  permission `finding:check`; **never validates its own proposals**.
  Reporting Specialist — produces structured draft reports from validated
  findings; permission `report:draft`.
- *Demo content*: two selects (executor role: `analyst`; validating user:
  same person vs a different person). Selecting "same person" renders the
  refusal card: mono line `REJECTED — separation of duties: the task
  executor may not be the validating user (enforced in code, covered by
  automated tests)`. Selecting "different person" renders the approval
  path. Framing text: "Machine outputs are drafts until human validation —
  and the validator cannot be the proposer."
- *Humans-in-the-loop argument*: model output never becomes a professional
  determination by itself; validators bring judgment the machine does not
  have; the platform records their decision rather than replacing it.
- *Honest limits*: the workforce runs on the mock inference provider today
  (deterministic, synthetic outputs); no production AI provider is
  activated; agents are roles in Harch-owned code, not autonomous
  employees; no customer data has ever entered the platform.
- *FR*: full transposition; permission keys stay EN mono; role names
  translated («Coordinateur de mission», «Analyste sécurité»,
  «Validateur indépendant», «Spécialiste reporting»).

**7. Unique visual concept.** Dark role board: 2×2 grid of role cards
(`neutral-900`, rounded-2xl p-8) each with a mono permission chip row and
a sky role glyph; the validator card is outlined differently (sky border)
as the separation-of-duties protagonist. The demo section is a
"workbench" panel on `white` with two mono selects and a verdict panel
that flips red-less: refusal shown in neutral/emerald/sky only (no red in
brand palette — refusal is stated, not alarmed). Crosshair grid behind the
board once.

**8. Interactive components.** **Role Board + separation-of-duties check**
(major): role cards are informational (hover lifts); the demo is two
`<select>`s or segmented controls + verdict panel; states: untouched /
same-person / different-person / reset; verdict `aria-live="assertive"` on
change; keyboard fully operable; no timing dependence.

**9. Media and animation opportunities.** Future: a "day of the four roles"
animated sequence showing a task passing coordinator → analyst → (blocked
self-validation) → validator → reporter (marked `Future`). Wave-1: verdict
panel flip only.

**10. Primary and secondary actions.** Primary: `The Model Gateway →
/platform/model-gateway` (how their calls are policed). Secondary:
`Evidence & validation → /platform/evidence-validation`. Tertiary:
`Methodology → /methodology`.

**11. Internal linking strategy.** `/platform` (architecture context);
`/platform/model-gateway` (the leash for their model calls);
`/platform/evidence-validation` (where their drafts go);
`/methodology` (gates); `/capabilities` (what they will eventually deliver);
`/audiences/security-professionals` (this story's audience);
`/company` (the "AI workforce is the operational workforce" decision);
`/contact`.

**12. EN/FR content requirements.** Full transposition; permission keys and
verdict mono strings EN with FR explanation sentence; role names
translated once + EN key in parens; +15% tolerance.

**13. SEO metadata.**
- Title EN: `AI Workforce — Roles With Code-Enforced Permissions` (51).
- Description EN: `Four logical agent roles — coordinator, analyst, validator, reporter — permissions enforced in code. Output stays a draft until a human decides.` (144)
- Title FR: `Main-d'œuvre IA — permissions appliquées dans le code` (53).
- Description FR: `Quatre rôles logiques d'agents — coordinateur, analyste, validateur, rapporteur — permissions appliquées dans le code. Brouillons jusqu'à décision humaine.` (155)
- Canonical `https://harch.example/platform/ai-workforce`; hreflang trio.
- Primary keyword: `AI agents security operations`. Secondary: `agent
  permission enforcement`, `human in the loop`, `separation of duties AI`,
  `AI workforce platform`.
- JSON-LD: `TechArticle` (headline; about the implemented role model;
  honest scope note) + `BreadcrumbList`.

**14. Responsive behavior.** Role board 2×2 → 1-col stack at ≤ 768
(validator card last for demo continuity or explicitly ordered); demo
selects stack; verdict panel full width; argument text single column.

**15. Accessibility.** Selects are native `<select>` (or buttons group with
`aria-pressed`); verdict announced `aria-live`; role cards are static
article-like regions with headings; refusal text is not color-only
(neutral + emerald + text); reduced-motion honors panel flip.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; demo client-side dynamically
imported; role board static; CLS < 0.05 (verdict panel min-height).

**17. Verification criteria.** G1–G10 plus: permission chips match the
seed register exactly (`mission:plan`, `task:assign`, `finding:propose`,
`finding:check`, `report:draft`); refusal copy matches the enforced rule
(executor ≠ validator); "mock inference provider" honesty sentence present
both locales; role board shows 4 roles — no invented fifth.
---

## Page 15 — `/platform/model-gateway` · FR mirror `/fr/platform/model-gateway`

**Distinct pattern:** decision-ladder diagram — the page is the seven-rung
enforcement order of the Harch Model Gateway, plus the no-failover demo;
the most "protocol document" page of the site.

**1. Page purpose.** Give the Model Gateway its full treatment: every model
call passes a Harch-owned enforcement ladder — provider registry, policy,
data classification, budgets, rate limits, invocation, accounting — and
nothing reroutes silently. Demonstrate the no-failover guarantee
interactively (requesting a disabled provider yields `PAUSED`, recorded).
State exactly why the GLM connector is disabled (contractual clearance
pending) and what the mock provider is for.

**2. Intended visitor.** Primary: security engineers and architects
evaluating AI infrastructure discipline. Secondary: platform builders
designing their own gateway who want a reference pattern.

**3. Search intent targeted.** "model gateway"; "LLM API governance";
"AI provider failover policy"; "model budget enforcement"; "AI usage
accounting"; FR: "passerelle de modèles".

**4. Main subject and angle.** Angle: **policy before every call** — the
ladder is the page; each rung is a gate with a refusal mode, and the
`PAUSED` outcome (never silent rerouting) is the signature fact. Unique:
the only page where "disabled" is a feature.

**5. Information hierarchy.**
- **H1** `Policy stands between every agent and every model.`
  - chips: `Gateway — Implemented & tested` / `Production AI — Disabled by default`
- **H2** `The enforcement ladder` — the ladder module
  - H3 ×7 rungs: `1 Provider exists` / `2 Provider enabled` / `3 Model
    allowed by policy` / `4 Data classification` / `5 Mission budgets` /
    `6 Rate limit` / `7 Invoke & validate`
- **H2** `The refusal that proves the design` — no-failover demo
- **H2** `Two providers, honestly stated` — provider ledger
- **H2** `Accounting for every call` — usage rows
- **H2** `Why GLM is disabled` — contractual paragraph

**6. Original content outline.**
- *Ladder rungs (facts, each with refusal mode)*:
  1 Provider exists in registry — else `DENIED: unknown provider`.
  2 Provider enabled — else `PAUSED`: disabled-by-default, **no rerouting**.
  3 Model allowed by policy (org default; engagement-scoped takes
  precedence) — else `DENIED`.
  4 Data classification allowed (allow-list; `SYNTHETIC` only by default) —
  else `DENIED`.
  5 Mission token + cost budgets not exhausted — else `DENIED`.
  6 Org hourly rate limit not exceeded — else `DENIED`.
  7 Invoke; on adapter failure or schema-invalid structured output →
  `FAILED` (recorded). Timeouts parameterized; retries are not automatic.
- *No-failover demo copy*: request `glm/5.3` while only the mock provider
  is enabled → the gateway returns `PAUSED`, records the invocation against
  provider `glm`, and never silently reroutes to mock. Operations pause
  safely rather than improvise. This exact behavior is covered by an
  automated integration test.
- *Provider ledger*: `mock` — enabled; deterministic (sha256 of
  purpose+role+prompt as seed), 15–55 ms simulated latency, token estimate
  = chars/4, cost units 0; output types: planning steps, finding drafts,
  validation checklists, report drafts — all obviously synthetic.
  `glm` — interface implemented, `invoke` refuses while
  `enabled === false`; enabling requires OWNER role +
  `HARCH_GLM_CONTRACTUAL_CLEARANCE`; no credentials exist anywhere in the
  codebase.
- *Usage accounting rows*: a `ModelInvocation` row for **every** call —
  completions, refusals and failures alike; normalized responses (text,
  structured, tokens, latency); audit entries for completions and refusals.
- *Why-disabled paragraph*: the Z.ai contractual inquiry (permitted
  defensive security use cases, qualification and decision-making
  restrictions, disclosure, international transfer, retention, SLAs, model
  continuity) is a blocking dependency for commercial activation of the
  GLM connector; engineering proceeds with the mock provider. No
  production AI provider is activated; no customer data has ever entered
  the platform.
- *FR*: full transposition; statuses (`DENIED`, `PAUSED`, `FAILED`) stay
  EN mono constants with FR gloss lines; «échelle d'application» for
  enforcement ladder.

**7. Unique visual concept.** The ladder is the composition: seven rungs
rendered as stacked horizontal bars descending the page (like a protocol
state diagram), each bar split into `CHECK` (sky mono) and `REFUSAL`
(neutral mono outcome chip) cells; rung 2 is visually distinct (dashed
border — the PAUSED rung). Provider ledger as two wide paired rows (dark
enabled / light disabled — the paired composition carries the honesty).
Crosshair grid behind the ladder at low opacity. Alternation: dark hero
and ladder → white provider ledger → `neutral-50` usage rows → dark close.

**8. Interactive components.** **Model Gateway policy ladder** (major):
click/keyboard-walk the seven rungs; a detail panel under the ladder
shows the rung's rule + refusal mode + example (e.g. rung 4:
`classification: SYNTHETIC-only allow-list`). Plus **no-failover demo**:
a button `Request glm/5.3 (mock only enabled)` → animated transcript:
`provider glm → status PAUSED → recorded, not rerouted` with the audit
line stamping. States: idle / rung-selected / demo-run / demo-done;
`aria-pressed` rungs, transcript `aria-live="polite"`.

**9. Media and animation opportunities.** Future: cinematic "call through
the ladder" — one request descending seven rungs, refused at 2, stamped
`PAUSED` (marked `Future`; the Wave-1 transcript is the dry-run).
Wave-1: rung selection + demo transcript only.

**10. Primary and secondary actions.** Primary: `Evidence & validation →
/platform/evidence-validation`. Secondary: `The architecture → /platform`.
Ladder outro: `AI workforce → /platform/ai-workforce`.

**11. Internal linking strategy.** `/platform` (architecture home);
`/platform/ai-workforce` (who makes the calls); `/platform/evidence-validation`
(next layer of proof); `/capabilities/ai-security-posture` (the disciplines
turned outward); `/audiences/developers-engineering` (the ADR trail behind
the gateway); `/methodology` (gate 03); `/company` (controlled provider
independence as founder decision); `/contact`.

**12. EN/FR content requirements.** Full transposition; mono status
constants EN in both; FR glosses mandatory after each constant's first
use per page; +15% tolerance; env-flag name verbatim.

**13. SEO metadata.**
- Title EN: `Model Gateway — Policy Before Every Call | Harch` (48).
- Description EN: `Provider registry, policy evaluation, classification, budgets, rate limits, usage accounting — enforced before any model call. No silent failover.` (146)
- Title FR: `Model Gateway — la politique avant chaque appel | Harch` (55).
- Description FR: `Registre de fournisseurs, évaluation de politique, classification, budgets, limites et comptabilisation — avant chaque appel, sans basculement silencieux.` (154)
- Canonical `https://harch.example/platform/model-gateway`; hreflang trio.
- Primary keyword: `model gateway`. Secondary: `LLM API governance`,
  `AI provider policy enforcement`, `model budget`, `no failover policy`,
  `AI usage accounting`.
- JSON-LD: `TechArticle` + `BreadcrumbList`.

**14. Responsive behavior.** Ladder bars full width with CHECK/REFUSAL
cells stacking inside; detail panel below ladder; provider ledger rows
stack; demo button full width; transcript lines wrap mono (no
truncation).

**15. Accessibility.** Rungs are buttons with `aria-pressed` and rung
number + name as accessible name; transcript `aria-live`; ladder has an
off-screen ordered list equivalent; statuses not color-only (text
labels); reduced-motion disables demo animation (instant transcript).

**16. Performance.** LCP = H1 ≤ 2.5 s lab; ladder + demo client-side
dynamically imported; ladder is CSS/SVG (no images); CLS < 0.05 (detail
panel and transcript min-heights reserved).

**17. Verification criteria.** G1–G10 plus: rung order and refusal modes
match `docs/04_MODEL_GATEWAY.md` §Enforcement order verbatim; demo
transcript matches the tested `PAUSED` behavior; provider ledger contains
the exact mock facts (sha256 seed, 15–55 ms, chars/4, cost 0) and the
exact GLM enable condition; the contractual-clearance paragraph present
in both locales with no claim of any active production provider.
---

## Page 16 — `/platform/evidence-validation` · FR mirror `/fr/platform/evidence-validation`

**Distinct pattern:** evidence timeline — one finding's life told along a
horizontal rail with hash chips; the page is a single narrative object
(the deepest "story" page of the platform section).

**1. Page purpose.** Show the evidence-and-validation machinery in one
contiguous story: a draft finding, its evidence records with content
hashes, the human validation gate (with separation of duties), the rule
that report finalization is blocked while anything is unvalidated, and the
`FINAL`-report precondition for mission completion. This page is the
payoff of the honesty claims made everywhere else.

**2. Intended visitor.** Primary: security professionals who need the
guaranteis stated precisely. Secondary: quality-minded engineers
comparing this model to their own review pipelines.

**3. Search intent targeted.** "evidence verification security findings";
"human validation gates AI"; "findings draft approval workflow";
"report finalization rule"; FR: "preuves et validation".

**4. Main subject and angle.** Angle: **one specimen, end to end** — not
explanations but a single walk-through timeline of one (synthetic) finding
from `PROPOSED` to report-inclusion, with the attempted early-finalization
rejection as the dramatic beat. The only page whose module is a timeline
scrubber.

**5. Information hierarchy.**
- **H1** `Drafts, evidence, a human decision — in that order.`
  - chips: `Machinery — Implemented & tested` / `Specimen — synthetic, illustrative`
- **H2** `The finding's timeline` — Evidence & Validation Explorer
  - H3 ×5 stations: `PROPOSED` / `EVIDENCE` / `HUMAN VALIDATION` /
    `REPORT ASSEMBLY` / `FINAL`
- **H2** `The rule that cannot be argued with` — finalization block
- **H2** `Hashes, and why they matter` — argument
- **H2** `Separation of duties, again` — cross-link paragraph
- **H2** `Status today` — honesty block

**6. Original content outline.**
- *Timeline stations (specimen = `F-101`, synthetic)*:
  (1) `PROPOSED` — the analyst role drafts the finding; status `PROPOSED`;
  a draft is a candidate observation, never a determination.
  (2) `EVIDENCE` — evidence records attach, each carrying a content hash
  (`sha256:…`); the claim now travels with its artifact.
  (3) `HUMAN VALIDATION` — a human validator approves or rejects with a
  recorded decision; the proposer cannot be the validator (enforced in
  code, tested).
  (4) `REPORT ASSEMBLY` — draft reports assemble from validated findings
  only; the module's beat: an attempted finalization with one unvalidated
  finding is refused — mono verdict `FINALIZATION BLOCKED — 1 finding
  unvalidated`.
  (5) `FINAL` — after the decision, finalization succeeds; the mission can
  only reach `COMPLETED` with a `FINAL` report; every step left an audit
  entry.
- *Finalization rule paragraph*: the block is structural, not procedural —
  the report state cannot be finalized while any finding remains
  unvalidated, exactly as the state machine cannot skip states.
- *Hashes argument*: hashes let any later reader re-verify the artifact
  under the claim — reports reference verifiable records rather than
  assertions; that is what makes "evidence-backed" a property of the
  data, not of the wording.
- *Separation-of-duties cross-link paragraph* pointing to the ai-workforce
  demo and the methodology gates.
- *Status today*: all specimens synthetic; no customer finding, report or
  mission exists; the machinery is implemented and covered by automated
  tests (workflow, validation, tenant isolation, gateway enforcement).
- *FR*: full transposition; statuses stay EN mono constants; «relevé»
  for timeline.

**7. Unique visual concept.** Horizontal timeline on a dark band: a rail
with five stations left-to-right, a traveling specimen chip (`F-101`) with a
small hash chip; station 4 shows a small crossed gate icon (the blocked
finalization beat). Below the rail, the specimen's record card updates per
station — a paired composition (rail above, record card below). Light
sections after: rule paragraph, hash argument. Crosshair marks at station
positions. This is the wave's only scrubber-timeline page.

**8. Interactive components.** **Evidence & Validation Explorer** (major):
station buttons + a `Play sequence` control that walks the specimen
(~5 s, skippable, reduced-motion → stepped highlighting only). At station
4 the module inserts the refusal verdict (blocked finalization) before
advancing. Scrub: clicking any station jumps the specimen. States: idle /
playing / paused / verdict / done; stations `aria-pressed`; record card
`aria-live="polite"`; play/pause buttons with labels; keyboard: arrows
between stations, Enter selects.

**9. Media and animation opportunities.** Future: full cinematic of the
specimen's journey (this module is explicitly the storyboard for it;
marked `Future — Wave-2 cinematic`). Wave-1: the scrubber walk.

**10. Primary and secondary actions.** Primary: `The methodology →
/methodology`. Secondary: `Model Gateway → /platform/model-gateway`.
Tertiary: `Assessments direction → /capabilities/security-assessments`.

**11. Internal linking strategy.** `/methodology` (gates 04–06);
`/platform` (architecture context); `/platform/ai-workforce` (the
validator's constraint); `/capabilities/security-assessments` (where
findings come from); `/capabilities/vulnerability-management` (lifecycle
sibling); `/industries/financial-services` (audit-grade trail);
`/knowledge/glossary` (evidence, validation gate terms); `/contact`.

**12. EN/FR content requirements.** Full transposition; station constants
EN mono + FR gloss; refusal verdict translated with EN mono command kept;
+15% tolerance.

**13. SEO metadata.**
- Title EN: `Evidence & Validation — Drafts Until Humans Decide` (50).
- Description EN: `Hash-verified evidence records, human validation gates, separation of duties, report finalization blocked until every finding is decided.` (137)
- Title FR: `Preuves & validation — des brouillons jusqu'à la décision` (57).
- Description FR: `Preuves hachées, portes de validation humaine, séparation des tâches, finalisation bloquée jusqu'à ce que chaque constat soit tranché.` (134)
- Canonical `https://harch.example/platform/evidence-validation`; hreflang
  trio.
- Primary keyword: `evidence verification security findings`. Secondary:
  `human validation gates`, `draft approval workflow`, `report
  finalization rule`, `finding evidence hash`.
- JSON-LD: `TechArticle` + `BreadcrumbList`.

**14. Responsive behavior.** Rail becomes vertical at ≤ 768 (stations
top-to-bottom, specimen chip beside each); record card sticky below;
play control full width; refusal verdict card full width.

**15. Accessibility.** Stations buttons with `aria-pressed`; record card
and verdict `aria-live`; the play sequence respects
`prefers-reduced-motion` (auto-advance disabled, manual stepping only);
rail has off-screen ordered-list equivalent; hashes rendered as text (not
color-only identifiers).

**16. Performance.** LCP = H1 ≤ 2.5 s lab; explorer client-side
dynamically imported; rail is inline SVG; CLS < 0.05 (record card
min-height).

**17. Verification criteria.** G1–G10 plus: five stations in the exact
order; refusal verdict text matches the finalization rule; hash chips use
`sha256:` format; "all specimens synthetic" honesty line present both
locales; play/auto-advance absent under reduced-motion.
---

## Page 17 — `/audiences` (index) · FR mirror `/fr/audiences`

**Distinct pattern:** editorial index with a reading map — three deep
audience cards plus a "how to read this site" route table; deliberately the
quietest page of the wave (a waypoint, not a showcase).

**1. Page purpose.** Route every visitor type to the pages written for
them: business leaders get risk language and honest status; security
professionals get claims with proof; developers and engineering teams get
the actual stack and decisions. State plainly that the three audiences are
equally served — never one market, never one persona.

**2. Intended visitor.** Primary: any first-time visitor unsure where to
enter. Secondary: returning visitors using the page as a directory.

**3. Search intent targeted.** "cybersecurity for business leaders";
"security resources for engineers"; "security professionals vendor
evaluation"; "who is this for"; FR: "pour qui".

**4. Main subject and angle.** Angle: **a reading map, not a funnel** — the
page's signature element is a small route table ("if you are X, start at A,
then B, then C") that treats audiences as reading paths rather than
segments. No other page does navigation as content.

**5. Information hierarchy.**
- **H1** `Written for whoever you are in the room.`
  - sub-statement + honesty chip (`All audiences — by design`)
- **H2** `Three ways in` — audience cards
  - H3 ×3: `Business leaders` / `Security professionals` /
    `Developers & engineering teams`
- **H2** `How to read this site` — the route table
  - H3 ×3 routes: `If you decide` / `If you defend` / `If you build`
- **H2** `The honest part` — status statement + links

**6. Original content outline.**
- *Sub-statement*: Harch Security is built to serve all audiences and
  sectors — one discipline, several vocabularies. These pages restate the
  same facts in the language each room needs.
- *Audience cards*: one honest line each: business leaders — what a
  development-stage AI-native vendor means for your risk decisions, and
  the questions to ask any vendor (including us); security professionals —
  every claim on this site mapped to implemented, tested machinery;
  developers — the stack, the tests, the ADRs, the actual engineering
  record.
- *Route table rows (with page paths)*:
  `If you decide` → `/` → `/capabilities` → `/company` → `/contact`.
  `If you defend` → `/methodology` → `/platform` →
  `/audiences/security-professionals`.
  `If you build` → `/platform` → `/audiences/developers-engineering` →
  `/knowledge/glossary`.
- *Honest part*: every audience page carries the same status statement —
  development-stage, no services operating, no invented history — because
  the honesty is the same fact seen from three angles.
- *FR*: full transposition; «Selon votre place dans la pièce.» as H1.

**7. Unique visual concept.** Quiet light page: three wide audience rows
(icon + title + line + arrow) rather than cards; the route table rendered
as a mono timetable (three rows × four columns of paths, hairline rules) —
the timetable look is the page's signature. One crosshair grid pass behind
the timetable. Dark footer band with the honest part. Alternation:
white → neutral-50 → dark close. No interactive module — the page is
deliberately the wave's still point (contrast with every other index,
which carries a module).

**8. Interactive components.** None beyond links and hover states
(documented as a decision: the page's function is orientation; adding a
module would duplicate the homepage router). Route table rows are links
with visible focus; each cell wraps on mobile.

**9. Media and animation opportunities.** Future: none planned (keep the
quiet waypoint). Optional later: subtle arrow animation on row hover —
motion budget intentionally spent elsewhere.

**10. Primary and secondary actions.** Primary: `For business leaders →
/audiences/business-leaders` (first row CTA). Secondary per row: the other
two audience pages. Timetable cells link their targets.

**11. Internal linking strategy.** The three audience pages (the job);
`/capabilities`, `/company`, `/contact`, `/methodology`, `/platform`,
`/knowledge/glossary` via the route table (nine working links); `/`
breadcrumb home. Reason: the page exists to distribute intent across the
site's spine.

**12. EN/FR content requirements.** Full transposition; route table verbs
re-authored («Si vous décidez», «Si vous défendez», «Si vous construisez»);
timetable paths unchanged (URLs identical in FR).

**13. SEO metadata.**
- Title EN: `Audiences — Start Where You Stand | Harch` (41).
- Description EN: `Three ways in: business leaders, security professionals, developers and engineering teams — each with the pages, language and proof suited to them.` (147)
- Title FR: `Audiences — commencez où vous êtes | Harch` (42).
- Description FR: `Trois entrées : dirigeants, professionnels de la sécurité, développeurs et équipes d'ingénierie — chacun avec les pages et la preuve qui lui conviennent.` (153)
- Canonical `https://harch.example/audiences`; hreflang trio.
- Primary keyword: `cybersecurity for business leaders`. Secondary:
  `security content for engineers`, `security professional resources`,
  `vendor evaluation checklist`.
- JSON-LD: `CollectionPage` + `ItemList` (three audience entries).

**14. Responsive behavior.** Audience rows keep shape (wrap to two lines);
timetable becomes a stacked list of route cards (one row per audience,
chips of page names) at ≤ 768; dark close unchanged.

**15. Accessibility.** Timetable is a real `<table>` with scope headers OR
list-of-links structure with `aria-label` — implementation chooses one and
keeps it consistent; links have descriptive accessible names; H3s in order;
focus states visible across all nine links.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; fully static, zero client JS;
the wave's cheapest page — a deliberate respite between module-heavy
neighbors (platform pages before, contact after).

**17. Verification criteria.** G1–G10 plus: all route-table links resolve
(9 of 9); zero client JavaScript shipped; the "same facts, three
vocabularies" statement present both locales; no module present (decision
respected).
---

## Page 18 — `/audiences/business-leaders` · FR mirror `/fr/audiences/business-leaders`

**Distinct pattern:** decision-support page — risk framing first, proof
second; the vendor-question checklist is the practical takeaway.

**1. Page purpose.** Translate the platform into executive terms: what
"AI-native security outcomes" means for risk decisions, what
development-stage honestly implies for a buyer, and the exact questions a
leader should ask *any* AI-security vendor (including Harch itself — with
the current answers). No sales funnel; a diligence page.

**2. Intended visitor.** Primary: CEO / CFO / risk owner evaluating
emerging vendors and AI claims. Secondary: board members and investors
scoping the space.

**3. Search intent targeted.** "buying security services checklist";
"questions to ask security vendor"; "AI security vendor evaluation";
"development stage vendor risk"; FR: "évaluation fournisseur sécurité IA".

**4. Main subject and angle.** Angle: **the buyer's side of the honesty**
— the page arms the visitor against the whole category, Harch included.
Each checklist item has "Harch's current answer" — turning the honesty
ledger into a competitive position rather than a disclaimer.

**5. Information hierarchy.**
- **H1** `What to ask before anyone sells you AI security.`
  - chip: `Diligence page — all facts current`
- **H2** `What "AI-native" should mean to you` — three mono rows
- **H2** `What development-stage really implies` — honest paragraph
- **H2** `Seven questions for any vendor` — checklist module
  - H3 ×7 question titles
- **H2** `Our own answers, today` — answer ledger
- **H2** `Where we are going` — long-term direction statement

**6. Original content outline.**
- *Three rows ("should mean")*: outcomes priced, not tools rented;
  machine work separated from human judgment by design; evidence you can
  re-verify, not summaries you must trust.
- *Development-stage paragraph*: this company sells nothing today; its
  platform exists, is tested, and its AI production providers are disabled
  pending contractual clearance. For a buyer that means: diligence now,
  engagement later — and any vendor that blurs that line deserves the
  seventh question below.
- *Seven questions (with Harch's answers)*:
  1 "Where does machine output end and human judgment begin?" — Harch:
  findings are drafts until a human validator decides; separation of
  duties enforced in code.
  2 "Show me one piece of verifiable evidence." — Harch: every finding
  attaches evidence records with content hashes.
  3 "What happens when your model provider is unavailable?" — Harch:
  operations pause safely; no automatic failover — ever.
  4 "Who can call which model, at whose budget?" — Harch: agents hold no
  credentials; a gateway enforces policy, budgets and rate limits before
  every call.
  5 "What have you actually delivered?" — Harch: a tested platform
  foundation, 22 automated tests, engineering documentation — no
  engagements, no customers, no history.
  6 "What do you not have yet?" — Harch: production AI activation,
  commercial services, certifications, customers.
  7 "Which claims will you put in writing?" — Harch: this page, and every
  page on this site, is the writing.
- *Answer ledger*: the seven answers in mono rows (compact restatement of
  the checklist's Harch column).
- *Long-term direction*: services then products, international expansion —
  labeled `Long-term objective`, never promised as dates.
- *FR*: full transposition; formal register throughout; the seven
  questions re-authored for French business phrasing (not literal).

**7. Unique visual concept.** Light, executive-quiet page: the checklist
renders as a printed-looking questionnaire block (numbered rows, generous
leading, hairline separators — like a diligence memo); each row expands to
Harch's answer in a right-aligned sub-block (paired composition:
question left, answer right). Dark band for "Our own answers" ledger.
Crosshair grid appears once, small, in the memo header corner (a stamp
mark). No icons on questions — typography carries it.

**8. Interactive components.** **Vendor Question Checklist** (micro): seven
numbered question rows; clicking a row toggles its answer block (accordion,
`aria-expanded`); a mono progress line `4 / 7 questions opened` (decorative,
`aria-hidden`); a `Open all` control. Keyboard operable; no auto-advance.

**9. Media and animation opportunities.** Future: a printable "diligence
memo" PDF export of the seven questions + answers (marked `Future` — only
after legal confirms nothing implies advice). Wave-1: accordion only.

**10. Primary and secondary actions.** Primary: `The company behind this →
/company`. Secondary: `All capabilities → /capabilities`. Checklist outro:
`Contact → /contact` (framed as "ask us these directly").

**11. Internal linking strategy.** `/company` (decision register — the
leader's diligence target); `/platform` (substance behind answers);
`/methodology` (questions 1–2 answered in depth);
`/platform/model-gateway` (questions 3–4); `/capabilities` (direction
context); `/industries/financial-services` (oversight-minded readers);
`/contact`; `/audiences` (sibling routes).

**12. EN/FR content requirements.** Full transposition; questions are
re-authored for locale business idiom; answers keep platform constants EN
mono with FR glosses; +15% tolerance; memo aesthetic identical.

**13. SEO metadata.**
- Title EN: `For Business Leaders — Outcomes, Not Tools` (42).
- Description EN: `What a development-stage AI-native security company means for risk decisions — plus the questions to ask any vendor, including us.` (130)
- Title FR: `Pour dirigeants — des résultats, pas des outils` (47).
- Description FR: `Ce qu'une société de sécurité native IA en développement implique pour vos décisions — et les questions à poser à tout fournisseur, nous inclus.` (144)
- Canonical `https://harch.example/audiences/business-leaders`; hreflang
  trio.
- Primary keyword: `AI security vendor evaluation`. Secondary: `questions
  to ask security vendors`, `buying security services`, `development stage
  vendor`, `AI-native security company`.
- JSON-LD: `WebPage` + `BreadcrumbList` + `FAQPage` over the seven
  questions with Harch's answers (natural fit; both locales).

**13a. JSON-LD note.** FAQPage answers must mirror on-page answers
verbatim; if implementation drops any question, drop it from JSON-LD too.

**14. Responsive behavior.** Question/answer pairing stacks (answer below
question); memo margins shrink; numbered rows keep numerals inline;
progress line under the block.

**15. Accessibility.** Accordion buttons with `aria-expanded` +
`aria-controls`; answers focusable when open; seven H3s sequential;
`prefers-reduced-motion`: no height animation (snap); FAQ JSON-LD matches
DOM order.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; accordion is minimal client JS
(or native `<details>`); otherwise static; CLS < 0.05 (answer blocks
min-height).

**17. Verification criteria.** G1–G10 plus: all seven answers match the
real-facts register (esp. no-failover, hash evidence, drafts-until-human);
question 5's answer contains the full "not yet" list; FR questions
re-authored not literal; FAQ JSON-LD validates and mirrors on-page Q/A
1:1; no sales-urgency language anywhere (grep "act now", "limited").
---

## Page 19 — `/audiences/security-professionals` · FR mirror `/fr/audiences/security-professionals`

**Distinct pattern:** proof table page — every claim on the site, one table,
each row's proof; the densest mono data page of the wave.

**1. Page purpose.** Give the people who will stress-test every sentence a
single page mapping each site claim to the implemented, tested machinery
behind it — no-failover, separation of duties, tenant isolation, scrypt
sessions, audit completeness. Then invite them to attack the claims
(literally: to the contact form).

**2. Intended visitor.** Primary: security engineers / SOC leads /
appsec reviewers doing vendor technical diligence. Secondary: skeptics of
"AI-native" claims deciding whether the discipline is real.

**3. Search intent targeted.** "security vendor claims verification";
"no failover policy"; "separation of duties enforcement";
"tenant isolation testing"; "scrypt session storage"; FR: "vérification
des affirmations".

**4. Main subject and angle.** Angle: **claim → proof, in a table** — the
page's only rhetorical device. It is deliberately unmarketing-like: rows,
evidence, and where each is tested. Differentiated by density, not by
layout novelty.

**5. Information hierarchy.**
- **H1** `Every claim, with the machinery behind it.`
  - chips: `Claims — from this site` / `Proof — implemented & tested`
- **H2** `The proof table` — the module
  - H3 ×2: `Claims of control` / `Claims of honesty`
- **H2** `What we would stress-test first` — candid paragraph
- **H2** `The tests behind the table` — test inventory rows
- **H2** `Come break our claims` — invitation + links

**6. Original content outline.**
- *Claims of control rows (claim → where it is enforced → what proves it)*:
  `Agents hold no credentials` → gateway invocation path → agents call the
  gateway, never providers; credentials exist only in gateway-managed
  adapters.
  `No silent failover` → gateway enforcement order step 2 → disabled
  provider yields `PAUSED`, recorded against the provider; the no-failover
  guarantee is covered by an integration test.
  `Separation of duties` → validation service → the validating user is
  compared to the task executor in code; covered by tests.
  `Tenant isolation` → data layer scoping → tenant-scoped queries from the
  first record; verified by automated tests.
  `Sessions` → auth service → scrypt password verification, DB-backed
  sessions, HttpOnly cookies.
  `Audit completeness` → append-only audit log → every state change writes
  actor, action, entity, metadata.
  `Evidence integrity` → evidence records → content hashes attached to
  findings.
- *Claims of honesty rows*: `No commercial service operates` → the site
  itself states it → no offer exists anywhere on the site.
  `No production AI provider` → GLM connector disabled; enabling gated by
  OWNER + contractual-clearance flag → no credentials in the codebase.
  `No customer data ever` → classification allow-list `SYNTHETIC` only by
  default → fixtures are synthetic by construction.
  `No certifications / PASSI / references` → none claimed anywhere →
  founder decision register records these as open items, not
  accomplishments.
- *Stress-test paragraph (candid)*: where a professional should push
  first — the boundary between "implemented" and "operational": the
  platform is real, the operations are not; the honest answer to "show me
  it working at a customer" is "no customer exists yet".
- *Test inventory rows*: 22 automated tests total — unit: state machine
  legal transitions, RBAC, fixtures; integration: full workflow, tenant
  isolation, gateway enforcement, no-failover guarantee.
- *Invitation*: "If a claim above reads wrong, write to the project —
  corrections are public and welcome."
- *FR*: full transposition; claims table rows keep EN mono claims with FR
  proof text.

**7. Unique visual concept.** A dark, dense table page — the mono table
with hairline rows is the page (three columns: CLAIM / ENFORCED AT / PROOF).
Two grouped sections (control / honesty) with H3 group headers. Light band
for the candid stress-test paragraph (the one soft moment). Crosshair grid
only in the table's header row. Alternation: dark table → white candid →
neutral-50 inventory → dark invitation. Resembles a verification report —
deliberately.

**8. Interactive components.** **Claim → Proof table** (micro): rows
expand on activation (accordion rows) revealing the proof paragraph and a
`See the machinery →` link; `Expand all` control; sticky group headers
(control / honesty) on scroll. States: collapsed / expanded / hover /
focus; `aria-expanded` per row; `aria-live` count `4 rows expanded`
(decorative).

**9. Media and animation opportunities.** Future: a "read the tests"
schematic showing the 22 tests by category (marked `Future` — could become
a real diagram from the test files). Wave-1: row expansion only.

**10. Primary and secondary actions.** Primary: `The Model Gateway →
/platform/model-gateway` (the proof heart). Secondary: `Break our claims →
/contact`. Table outro: `Evidence & validation → /platform/evidence-validation`.

**11. Internal linking strategy.** `/platform/model-gateway` and
`/platform/evidence-validation` (proof sources for most rows);
`/platform` (architecture); `/platform/ai-workforce` (separation of duties
demo); `/audiences/developers-engineering` (the test inventory's home);
`/methodology` (the gates the table restates); `/company` (open decisions
register); `/contact`.

**12. EN/FR content requirements.** Full transposition; CLAIM cells stay
EN mono (site strings); ENFORCED AT / PROOF fully translated; +15%
tolerance; table may transpose to stacked cards at mobile in both locales
identically.

**13. SEO metadata.**
- Title EN: `For Security Professionals — Claims With Proof` (46).
- Description EN: `Every claim mapped to what is implemented and tested: no-failover, separation of duties, tenant isolation, scrypt sessions, audit trails.` (137)
- Title FR: `Pour professionnels de la sécurité — des preuves` (48).
- Description FR: `Chaque affirmation reliée à ce qui est implémenté et testé : non-basculement, séparation des tâches, isolation des locataires, audit complet.` (141)
- Canonical `https://harch.example/audiences/security-professionals`;
  hreflang trio.
- Primary keyword: `security vendor claims verification`. Secondary:
  `no failover policy`, `separation of duties enforcement`, `tenant
  isolation testing`, `scrypt session authentication`.
- JSON-LD: `WebPage` + `BreadcrumbList`.

**14. Responsive behavior.** Table → stacked expandable cards at ≤ 768
(claim as card title, proof below); sticky headers drop; candid paragraph
single column; inventory rows stack.

**15. Accessibility.** Table semantics: real `<table>` on desktop with
`scope` headers; mobile card structure keeps `role="list"`; accordion rows
are buttons; expanded content `aria-live` polite; claims not color-only
(text chips); reduced-motion honored.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; the table is static
server-rendered with minimal client JS for expansion; CLS < 0.05
(row min-heights reserved).

**17. Verification criteria.** G1–G10 plus: every proof sentence
cross-checks against the real-facts register (esp. test inventory exactly
22 tests with the four integration categories named); the candid
paragraph exists in both locales; "no customer exists yet" appears
verbatim; zero marketing adjectives in the table (grep pass).
---

## Page 20 — `/audiences/developers-engineering` · FR mirror `/fr/audiences/developers-engineering`

**Distinct pattern:** engineering record page — stack, tests, docs, ADR
trail; Space Mono-forward, the "show your work" page.

**1. Page purpose.** Show developers how the platform is actually built:
the stack decisions, the test record, the documentation discipline (10
engineering docs + 6 ADRs) — and the deliberate constraints (no customer
data, no production model calls) honored in engineering, not in prose.
This is the audience page with the least marketing and the most
substance.

**2. Intended visitor.** Primary: engineers evaluating the platform's
craft, or evaluating Harch as a place to follow/build with. Secondary:
architects comparing modular-monolith patterns for AI platforms.

**3. Search intent targeted.** "Next.js security platform architecture";
"modular monolith AI platform"; "ADR documentation examples";
"Prisma SQLite to PostgreSQL"; "engineering transparency security
startup"; FR: "stack technique".

**4. Main subject and angle.** Angle: **decisions as content** — the ADR
trail is the page: six real decisions with their consequences. No other
page presents the company's judgment as a public trail of records.

**5. Information hierarchy.**
- **H1** `The stack, the tests, and the decisions behind both.`
  - chips: `Record — public by choice` / `Status — engineering phase`
- **H2** `What it is built on` — stack rows (mono)
- **H2** `The engineering record` — stat band (22 tests · 10 docs · 6 ADRs)
- **H2** `Six decisions, written down` — ADR Trail module
  - H3 ×6: the ADR titles
- **H2** `Constraints honored in code` — the five engineering constraints
- **H2** `Read the record` — links onward

**6. Original content outline.**
- *Stack rows*: one modular monolith (one codebase, no microservices, no
  GPU infrastructure); Next.js 16 App Router + TypeScript; Prisma 6 over
  SQLite in development, PostgreSQL-ready for production; scrypt
  verification + DB-backed sessions; append-only audit log; Zod schema
  validation for model outputs.
- *Stat band*: `22 automated tests` / `10 engineering docs` / `6 ADRs` /
  `0 customer records` (the last cell is the honesty beat — Space Mono
  `0`).
- *ADR trail (the six, with one-line gist + consequence each)*:
  ADR-001 modular monolith — one deployable, domain services inside;
  consequence: operational simplicity over distributed fashion.
  ADR-002 stack — Next.js 16 + TypeScript + Prisma; consequence: one
  language across site and platform.
  ADR-003 SQLite dev, PostgreSQL-ready — cheap local truth, one migration
  path to production.
  ADR-004 Model Gateway — model access behind one Harch-owned chokepoint;
  consequence: policy, budgets and accounting in one place.
  ADR-005 security accent sky-500 — the subsidiary's visual signature
  decision; consequence: no other accent hues anywhere.
  ADR-006 auth + RBAC — server-side guards and role checks; consequence:
  every route resolves its session.
  (Names per repository `docs/adr/`; gist phrasing may be edited, facts
  may not.)
- *Constraints in code (the five, verbatim from the founder context)*:
  synthetic fixtures only — no real customer data; GLM connector disabled
  by default; no alternative providers, no automatic failover; agent
  permissions enforced by infrastructure, not prompts; model outputs are
  drafts until human validation.
- *Read the record*: pointer that the repository's docs describe what
  exists, not what is intended — the same discipline this site follows.
- *FR*: full transposition; stack names untranslated; ADR titles kept EN
  with FR gists.

**7. Unique visual concept.** Mono-forward light page: stack rows as a
left-aligned code manifest (Space Mono keys, Inter values); the ADR trail
renders as six vertical ledger entries (numbered `ADR-00X` mono tabs on
the left edge — like a filing spine). Dark band for the constraints (the
five as mono commandments, one per line). Crosshair grid behind the stat
band only. Resembles a repository README more than a marketing page —
deliberate.

**8. Interactive components.** **ADR Trail** (micro): six ledger entries;
each expands to gist + consequence + `Docs context` one-liner; a
`Filter: architecture | product | visual` chip row filters the six
(categories: 001–004 architecture, none product… actually: architecture
[001,003,004], stack [002], security/visual [005,006] — define filter
labels as `Architecture` / `Stack` / `Security & brand`). States:
collapsed / expanded / filtered-out (dimmed but still tab-reachable);
`aria-expanded`; count line `6 decisions shown`.

**9. Media and animation opportunities.** Future: a "repo wall" cinematic
— the docs and ADRs as a wall of spines in Space Mono (marked `Future`).
Wave-1: expansion + filter only.

**10. Primary and secondary actions.** Primary: `The platform →
/platform`. Secondary: `Model Gateway → /platform/model-gateway`.
Constraints outro: `Contact → /contact`.

**11. Internal linking strategy.** `/platform` (the architecture the ADRs
produced); `/platform/model-gateway` (ADR-004's subject);
`/platform/ai-workforce` (ADR-006's guards in action);
`/audiences/security-professionals` (the proof table sibling);
`/methodology` (discipline); `/company` (decision register);
`/knowledge` (where public notes will live); `/contact`.

**12. EN/FR content requirements.** Full transposition; ADR identifiers
and stack names EN mono; gists/consequences fully translated; +15%
tolerance.

**13. SEO metadata.**
- Title EN: `For Developers — How We Build | Harch` (37).
- Description EN: `Modular monolith, Next.js 16 and TypeScript, Prisma with SQLite-to-PostgreSQL path, 22 automated tests, 10 engineering docs, 6 ADRs — the actual stack.` (151)
- Title FR: `Pour développeurs — comment nous construisons | Harch` (53).
- Description FR: `Monolithe modulaire, Next.js 16 et TypeScript, Prisma de SQLite vers PostgreSQL, 22 tests automatisés, 10 documents, 6 ADR — la stack réelle.` (141)
- Canonical `https://harch.example/audiences/developers-engineering`;
  hreflang trio.
- Primary keyword: `Next.js security platform`. Secondary: `modular
  monolith architecture`, `ADR documentation`, `Prisma PostgreSQL`,
  `engineering record`.
- JSON-LD: `WebPage` + `BreadcrumbList` (audience breadcrumb).

**14. Responsive behavior.** Stack manifest wraps to key-above-value; ADR
tabs sit above their entries; constraints list one per line; stat band
4 → 2 cells.

**15. Accessibility.** ADR entries are buttons with `aria-expanded` and
`aria-controls`; filter chips are `aria-pressed` toggles; filtered-out
entries remain in tab order (dimmed visually only); H3s sequential
ADR-001–006; reduced-motion honored.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; ADR trail minimal client JS,
dynamically imported; page static otherwise; CLS < 0.05.

**17. Verification criteria.** G1–G10 plus: six ADR entries exactly match
repository `docs/adr/` titles; stack rows contain no invented tooling
(grep for technologies not in the repo = zero); the `0 customer records`
stat cell present; five constraints verbatim both locales.
---

## Page 21 — `/company` (vision, mission, principles, honest status) · FR mirror `/fr/company`

**Distinct pattern:** vision ledger + decision register — the company page
as a register of confirmed decisions vs open questions; no team photos, no
office, no history.

**1. Page purpose.** State what Harch Security is and intends: an
AI-native cybersecurity company, first business of HarchCorp, Morocco-rooted
with international ambition, selling outcomes produced by Harch-owned
software with an AI workforce as the operational workforce. Present the
principles and the honest status — including what is deliberately undecided.
This page is the reference every "about" question resolves to.

**2. Intended visitor.** Primary: any visitor (all audiences) seeking who
is behind the claims. Secondary: journalists / researchers verifying the
company's actual stage.

**3. Search intent targeted.** "Harch Security"; "HarchCorp"; "AI-native
cybersecurity company"; "cybersecurity company Morocco"; "about Harch";
FR: "à propos Harch Security".

**4. Main subject and angle.** Angle: **a company page with a decision
register** — confirmed decisions in one table, open decisions in another,
both real (from the founder context). The absence of invented history is
the design. Distinct: the only page whose centerpiece includes a list of
questions the company does not yet answer.

**5. Information hierarchy.**
- **H1** `Harch Security. First business of HarchCorp.`
  - sub-statement + `Development-stage` chip
- **H2** `Vision` — the outcome sentence
- **H2** `Mission` — the path sentence
- **H2** `Principles` — five principle rows
- **H2** `Where we actually stand` — status timeline module
  - H3 ×3: `Stage 1 — Foundation (done facts)` / `Stage 2 — Controlled
    customer-facing functionality` / `Stage 3 — Commercial security
    products`
- **H2** `The decision register` — tabs module
  - H3 ×2: `Confirmed` / `Open questions`
- **H2** `Reach the project` — closing CTA

**6. Original content outline.**
- *Vision sentence*: customers purchase cybersecurity outcomes, not access
  to agents or models — the AI workforce is the operational workforce,
  running inside Harch-owned software, with human judgment structurally
  preserved.
- *Mission sentence*: build the platform that makes that model of delivery
  disciplined — authorized missions, controlled model access, evidence and
  independent validation — then operate security services from it,
  Morocco-rooted, internationally ambitious.
- *Principles (five rows, from the founder register)*: Harch-owned
  infrastructure; controlled model access with no uncontrolled switching;
  traceable and verifiable evidence; independent validation and separation
  of duties; client isolation as a foundational requirement.
- *Status timeline (real)*: Stage 1 — the foundation exists: platform
  `Implemented` facts (mission workflow, evidence, validation, gateway
  with mock provider, RBAC, isolation, audit, 22 tests, 10 docs, 6 ADRs).
  Stage 2 — controlled customer-facing functionality: `In development`
  direction. Stage 3 — proprietary commercial security products:
  `Long-term objective`.
- *Decision register — Confirmed (from `docs/00`, abridged)*: parent
  HarchCorp; first business Harch Security; AI-native identity; GLM-first
  intelligence foundation (subject to contractual validation);
  Harch-owned gateway abstraction; no uncontrolled model switching;
  services-first commercial model; Morocco initial geography;
  international long-term ambition.
- *Decision register — Open questions (from `docs/00`, verbatim topics)*:
  first commercial service and pricing; first customer segment; legal
  incorporation and ownership; hosting and data-residency; PASSI
  qualification strategy; commercial launch date; alternative model
  providers (none selected); enterprise contractual arrangements. Framing
  sentence: "Open questions are listed as questions — not answered with
  marketing."
- *FR*: full transposition; register tables bilingual; stage labels exact
  FR strings.

**7. Unique visual concept.** Ledger page: vision/mission/principles as
full-width statements on alternating bands, generous scale (vision is
display-size type — the largest statement type of the wave after the home
H1). The register is a two-tab table block (mono rows, hairline rules).
The timeline is a horizontal three-stop rail. Crosshair grid behind the
vision statement only. Closes dark with the CTA.

**8. Interactive components.** **Decision Register tabs** (micro):
`Confirmed` / `Open questions` tab panels (keyboard, `role="tablist"`,
arrow keys); each row hover-lifts. Plus **status timeline** (micro): three
stops; the Stage 1 stop expands to the implemented-facts list (accordion
within the timeline). States: default / open / hover / focus; `aria-live`
on panel change.

**9. Media and animation opportunities.** Future: a founder-letter film
(text-as-cinematic — the vision sentence set to slow crosshair motion;
marked `Future — requires founder's written approval, no invented
voice-over). Wave-1: timeline expansion only.

**10. Primary and secondary actions.** Primary: `Talk to the project →
/contact`. Secondary: `The platform → /platform`. Register outro:
`Legal skeletons → /legal/privacy` (transparency handoff).

**11. Internal linking strategy.** `/platform` (what Stage 1 built);
`/methodology` (principles operationalized); `/company` ↔ `/` breadcrumb;
`/audiences` (the three vocabularies of the same vision);
`/capabilities` (services-first direction); `/industries` (geography
breadth statement); `/legal/privacy` + `/legal/terms` (honest skeletons);
`/contact`.

**12. EN/FR content requirements.** Full transposition; the open-questions
list must remain a list of open questions in FR (no answers smuggled in);
+15% tolerance; «société sœur / société mère» conventions: HarchCorp =
«la société mère».

**13. SEO metadata.**
- Title EN: `Company — Vision, Mission, Honest Status | Harch` (48).
- Description EN: `Harch Security — first business of HarchCorp. Vision, principles, and a decision register separating confirmed facts from open questions.` (137)
- Title FR: `Société — vision, mission et état réel | Harch` (46).
- Description FR: `Harch Security, première société de HarchCorp. Vision, principes et registre de décisions séparant les faits confirmés des questions ouvertes.` (142)
- Canonical `https://harch.example/company`; hreflang trio.
- Primary keyword: `Harch Security`. Secondary: `HarchCorp`, `AI-native
  cybersecurity company`, `cybersecurity company Morocco`, `about Harch
  Security`.
- JSON-LD: `AboutPage` (mainEntity → Organization Harch Security with
  parentOrganization HarchCorp; no address, no founder birthdate, no
  foundingDate — all open decisions; description carries honesty sentence).

**14. Responsive behavior.** Vision display type scales down
(`text-4xl` at mobile); register table → stacked cards per row with
Confirmed/Open chips repeated; timeline rail becomes vertical; tabs
remain side-by-side or stack with segmented control.

**15. Accessibility.** Tabs use `role="tablist"/"tab"/"tabpanel"` +
arrow keys; timeline accordion `aria-expanded`; one H1; register tables
have `aria-label` ("Confirmed decisions", "Open questions"); reduced-
motion honored.

**16. Performance.** LCP = the vision statement ≤ 2.5 s lab (it is the
H1-adjacent display block — mark LCP element explicitly); register +
timeline minimal client JS dynamically imported; otherwise static; CLS <
0.05.

**17. Verification criteria.** G1–G10 plus: confirmed table matches
`docs/00` decisions and open table matches the open-decision list (all
eight topics present); no address, no team, no history invented anywhere
(grep "founded in", "our team", "employees"); stage labels exact; AboutPage
JSON-LD contains zero invented properties.
---

## Page 22 — `/contact` · FR mirror `/fr/contact`

**Distinct pattern:** form-forward page preceded by the full Engagement
Discovery module — the only page whose interactivity leads the form, plus
brutal expectation-setting.

**1. Page purpose.** Give a single honest channel to the engineering
project: the guided discovery (needs → suggested entry pages, clearly
labeled guidance, not an assessment), a compact form, and explicit
expectations — development-stage, no services on sale, replies from the
people building it, not a sales desk.

**2. Intended visitor.** Primary: anyone converting from any page (the
wave's conversion endpoint). Secondary: researchers / engineers /
collaborators initiating contact.

**3. Search intent targeted.** "contact cybersecurity company Morocco";
"talk to AI security startup"; "Harch Security contact"; FR:
"contact cybersécurité".

**4. Main subject and angle.** Angle: **the form is honest by design** —
interest options exclude anything that implies buying services today; the
expectation panel states what happens next; the discovery module
pre-states what the visitor is and is not getting (guidance, not
assessment).

**5. Information hierarchy.**
- **H1** `Talk to the engineering project.`
  - sub-statement + `Development-stage` chip
- **H2** `Find your angle first` — Engagement Discovery module (4 steps)
- **H2** `What to expect` — expectation ledger (honest)
- **H2** `Send a message` — the form
- **H2** `Language` — bilingual note (EN/FR both read)

**6. Original content outline.**
- *Sub-statement*: "This reaches the people building the platform — there
  is no sales desk because there are no services on sale yet."
- *Engagement Discovery (4 steps, single-select each)*:
  (1) `Who are you?` — leader / security professional / developer / other.
  (2) `What is on your mind?` — understanding the approach / a capability
  direction / AI adoption governance / collaboration / feedback on the
  site.
  (3) `When?` — now (exchange only) / when services launch / long term.
  (4) `Sector?` — financial / SaaS / industrial / other / prefer not to
  say.
  Result panel: recommended 2 pages (e.g. developer + capability →
  `/platform` and `/capabilities/application-security`) + suggested
  message intent line + `Continue to the form` (scrolls). Persistent
  label: `Guidance, not an assessment — this produces no findings and
  stores nothing`.
- *Expectation ledger (4 rows)*: no commercial offer exists to discuss
  yet; replies are written by the engineering project, and may not be
  immediate; questions that need legal or contractual answers stay open
  until those decisions are made; the platform holds no customer data —
  nothing you type here becomes a finding.
- *Form fields*: name; email; organization (optional); sector (select,
  mirrors discovery); interest (select: `general exchange`,
  `following the program`, `potential collaboration`,
  `site feedback` — deliberately no "request a service"); message
  (textarea); consent checkbox linking `/legal/privacy` (skeleton
  disclosure: legal text pending verification — state it inline:
  "privacy details pending legal verification; nothing here is a final
  policy").
- *Bilingual note*: messages in English or French both read and answered
  in kind.
- *FR*: full transposition; interest options re-authored («échange
  général», «suivre le programme», «collaboration potentielle», «retour
  sur le site»).

**7. Unique visual concept.** Two-column page (asymmetric 5/7): left rail
holds the discovery module (dark card stack, step chips vertical); right
column the expectation ledger + form (light, generous). The form itself is
the wave's most understated: hairline inputs, mono labels, emerald submit
(`Send message`). Crosshair grid behind the left rail. Single long page —
no alternation gymnastics (a focused utility page; documented deviation:
two surfaces only, dark rail + light column).

**8. Interactive components.** **Engagement Discovery** (major): 4 steps,
each an exclusive-choice list (radio semantics); result panel renders
2 recommended page links + intent line; `Start over` resets. States:
untouched / answered / result / reset; radios `role="radiogroup"`/`role="radio"`;
result `aria-live`. Form: client-side required validation + success state
(`Message recorded — thank you. If a reply is needed, it will come from
the project.` — honest: no promise of timing); error states per field;
server submission route out of scope for this spec (implementer: store or
forward per engineering decision — note that no customer-portal claims
exist yet).

**9. Media and animation opportunities.** None needed (utility page) —
intentionally the quietest interactive page after `/audiences`. Future:
none planned.

**10. Primary and secondary actions.** Primary: form submit
`Send message`. Secondary: `Read the methodology → /methodology`
(post-form context). Discovery result: two deep links. Tertiary:
`/legal/privacy` from consent line.

**11. Internal linking strategy.** `/legal/privacy` (consent — mandatory
link); `/methodology` (post-submit context); `/company` (who answers);
`/platform` + capability pages via discovery results; `/capabilities`;
`/audiences/*` via discovery step 1; `/knowledge/glossary` (vocabulary
before writing).

**12. EN/FR content requirements.** Full transposition including discovery
options and result intents; form validation messages localized; consent
line carries the pending-verification disclosure in both locales; +15%
tolerance; result-intent strings must not vary per locale in meaning
(equivalence check at review).

**13. SEO metadata.**
- Title EN: `Contact — Talk to the Engineering Project` (41).
- Description EN: `Reach the people building it. No services on sale, no sales team — a direct line to the engineering project and its roadmap.` (124)
- Title FR: `Contact — écrire au projet d'ingénierie` (39).
- Description FR: `Écrivez à ceux qui construisent la plateforme. Aucun service en vente, pas d'équipe commerciale — une ligne directe vers le projet.` (131)
- Canonical `https://harch.example/contact`; hreflang trio.
- Primary keyword: `contact cybersecurity company`. Secondary: `AI
  security startup contact`, `Harch Security contact`, `contact
  cybersécurité Maroc`.
- JSON-LD: `ContactPage` (name, description with honesty sentence; NO
  `ContactPoint` with invented phone/hours — only a `URL` to the form
  mechanism; `availableLanguage` `en`, `fr`).

**14. Responsive behavior.** Two columns stack (discovery above
expectations, form last); radios wrap; result panel full width; form
inputs full width; submit full width at ≤ 768.

**15. Accessibility.** Discovery uses real radio inputs (or
`role="radio"` buttons) in groups with legends; result `aria-live`;
form labels explicit (`<label for>`); consent checkbox real checkbox with
link; errors announced (`aria-live` + `aria-invalid` per field); focus
order: discovery → expectations → form.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; discovery + form are client
components — the form loads eagerly (it is the page's purpose), discovery
lazy-below-first-viewport on mobile; CLS < 0.05 (result panel min-height
reserved).

**17. Verification criteria.** G1–G10 plus: interest options contain no
service-purchase phrasing (grep "request service", "buy", "quote" =
zero); expectation ledger's four rows present both locales; consent links
`/legal/privacy` and discloses pending verification; discovery label
"Guidance, not an assessment" visible; ContactPage JSON-LD has no
invented phone/available-hours.
---

## Page 23 — `/knowledge` (index) · FR mirror `/fr/knowledge`

**Distinct pattern:** three-lane index — glossary (live), engineering notes
(`In development`), essays/research (`Long-term objective`); a promise
about future content that refuses to fake present content.

**1. Page purpose.** Open the public knowledge base with what exists today
(the glossary of platform terms) and state honestly what will follow —
public engineering notes and longer essays — with status labels so nothing
future is presented as present. Routes to the glossary.

**2. Intended visitor.** Primary: visitors decoding the site's vocabulary
(mission, finding, evidence, gateway) before deeper reading. Secondary:
repeat visitors checking whether the knowledge base has grown.

**3. Search intent targeted.** "security glossary"; "AI security
terminology"; "what is a model gateway"; "cybersecurity knowledge base";
FR: "glossaire cybersécurité".

**4. Main subject and angle.** Angle: **a library that admits its size** —
three lanes, one open, two marked; the page's proof of seriousness is the
absence of filler articles. Distinct: the only index whose empty lanes are
content.

**5. Information hierarchy.**
- **H1** `Knowledge, published when it is real.`
  - sub-statement + chips per lane
- **H2** `Three lanes` — lane cards
  - H3 ×3: `Glossary — available now` / `Engineering notes — In
    development` / `Essays & research — Long-term objective`
- **H2** `Why so small` — honesty paragraph
- **H2** `Open the glossary` — CTA band

**6. Original content outline.**
- *Sub-statement*: the knowledge base grows at the speed of the program —
  nothing is published before it is real.
- *Lane cards*:
  Glossary — available now — plain definitions for the vocabulary this
  site uses: missions, engagements, evidence, validation gates, Model
  Gateway, tenant isolation (link to `/knowledge/glossary`).
  Engineering notes — `In development` — public write-ups of how the
  platform is built, derived from the 10 engineering docs and 6 ADRs, as
  they are cleared for publication.
  Essays & research — `Long-term objective` — longer positions on
  AI-native security operations, published only when the company has
  earned the right to hold them (operational history).
- *Why-so-small paragraph*: many knowledge bases open with borrowed
  articles; this one opens with one real artifact and two labeled lanes.
  When a lane gains its first entry, the label changes and the page says
  so — the same rule as every other status statement on this site.
- *FR*: full transposition; «trois voies» for lanes.

**7. Unique visual concept.** A quiet light index with one dark lane card
(the glossary — the open one) against two outlined ghost cards (the
marked lanes rendered as dashed-border placeholders with their chips) —
the visual asymmetry *is* the honesty. Lane cards are wide horizontal rows,
not a grid. Crosshair grid passes once behind the H1. Alternation:
white → neutral-50 → dark CTA band.

**8. Interactive components.** None beyond the lane links (deliberate —
see `/audiences` rationale); the ghost lanes have `cursor: default` and
their chips act as tooltips (hover/focus reveals one line: what the lane
will contain). Keyboard focusable, `aria-describedby` for the tooltip text.

**9. Media and animation opportunities.** Future: none planned for the
index; the glossary carries the interactive budget (see page 24).
Deliberate respite page before the glossary.

**10. Primary and secondary actions.** Primary: `Open the glossary →
/knowledge/glossary`. Secondary: `The engineering record →
/audiences/developers-engineering` (the closest existing content to the
notes lane). Ghost lanes: no CTAs (honesty).

**11. Internal linking strategy.** `/knowledge/glossary` (the one live
lane — primary job); `/audiences/developers-engineering` (present-day
engineering content); `/platform` (where terms live in code);
`/methodology` (vocabulary in action); `/company` (the publication rule as
principle); `/contact`.

**12. EN/FR content requirements.** Full transposition; lane names
re-authored («Glossaire — disponible», «Notes d'ingénierie — en
développement», «Essais et recherche — objectif à long terme»); +15%
tolerance.

**13. SEO metadata.**
- Title EN: `Knowledge — Glossary and Engineering Notes` (42).
- Description EN: `The knowledge base opens with a glossary of platform terms; engineering notes and essays follow as the program matures — nothing before it is real.` (147)
- Title FR: `Connaissances — glossaire et notes d'ingénierie` (47).
- Description FR: `La base ouvre avec un glossaire des termes de la plateforme ; notes et essais suivront à mesure — rien avant d'être réel.` (121)
- Canonical `https://harch.example/knowledge`; hreflang trio.
- Primary keyword: `security knowledge base`. Secondary: `security
  glossary`, `AI security terminology`, `cybersecurity definitions`.
- JSON-LD: `CollectionPage` + `ItemList` (one entry today: the glossary —
  the list's honest length).

**14. Responsive behavior.** Lane rows keep shape (wrap to two lines);
ghost lanes stack; CTA band unchanged; tooltip text becomes visible text
on mobile (no hover dependency).

**15. Accessibility.** Ghost-lane tooltips also available on focus with
`aria-describedby`; chips are text (status labels readable); one H1; H3s
sequential; no interactive dead-ends (ghost lanes explain themselves in
text).

**16. Performance.** LCP = H1 ≤ 2.5 s lab; fully static, zero client JS;
the wave's second-cheapest page (deliberate).

**17. Verification criteria.** G1–G10 plus: exactly one lane links out
(glossary) — the two marked lanes link nowhere; lane chips use exact
label strings in both locales; ItemList contains exactly 1 entry; the
why-so-small paragraph present both locales.
---

## Page 24 — `/knowledge/glossary` (index) · FR mirror `/fr/knowledge/glossary`

**Distinct pattern:** A–Z reference — letter rail + live filter; the
wave's only dictionary-style page and the deepest text inventory.

**1. Page purpose.** Define the platform's working vocabulary precisely —
every term the site uses, defined the way the platform actually uses it,
each cross-linked to the page where it appears. Serve as the site-wide
decoding layer and the honest answer to "what exactly do you mean by X".

**2. Intended visitor.** Primary: any reader decoding a term mid-read
(deep-linkable entries). Secondary: writers/evaluators checking that the
company uses standard terminology honestly.

**3. Search intent targeted.** "what is a model gateway"; "evidence hash
security"; "finding vs vulnerability definition"; "tenant isolation
definition"; "synthetic data security testing"; FR: «définition
validation».

**4. Main subject and angle.** Angle: **a glossary that quotes its own
implementation** — each definition ends with where the term lives in the
platform ("where you see it"). Distinct: the only page where definitions
are anchored to code reality and to on-site deep links.

**5. Information hierarchy.**
- **H1** `The vocabulary, defined as we use it.`
  - sub-statement + `23 terms` mono counter
- **H2** `A–Z` — the letter rail + term index
  - H3 per term (23 terms, letter-grouped)
- **H2** `How definitions are maintained` — maintenance note
- **H2** `Beyond the glossary` — lane teaser links

**6. Original content outline.**
- *Sub-statement*: 23 terms (count locked at implementation; adjust
counter to actual), each with a one-paragraph definition and a
"where you see it" link. Wave-1 term set (with definition gist):
`AI-native` — security work organized around AI as the operational
workforce inside owned software, with human judgment structurally
preserved (→ `/platform`).
`Agent role` — one of four logical roles (coordinator, analyst,
validator, reporter) with code-enforced permissions (→
`/platform/ai-workforce`).
`Append-only audit log` — records that only grow; every state change
writes actor, action, entity, metadata (→ `/platform`).
`Authorization record` — the written scope, constraints and data
classification that must exist before any mission (→ `/methodology`).
`Budget enforcement` — token and cost budgets checked before any model
invocation (→ `/platform/model-gateway`).
`Data classification` — allow-list of what may reach a model
(`SYNTHETIC` only by default) (→ `/platform/model-gateway`).
`Engagement` — the commercial container: client + scope + authorization,
from which missions inherit (→ `/methodology`).
`Evidence record` — an artifact attached to a finding, carrying a
content hash (→ `/platform/evidence-validation`).
`Finding` — a security observation as a first-class record with status
`PROPOSED` → validated/rejected (→ `/capabilities/vulnerability-management`).
`Human validation gate` — the structural rule that findings remain
drafts until an authorized human decides (→ `/platform/evidence-validation`).
`Mission` — a unit of security work with an enforced state machine
(→ `/methodology`).
`Model Gateway` — the Harch-owned chokepoint enforcing policy, budgets
and accounting on every model call (→ `/platform/model-gateway`).
`Mock inference provider` — the deterministic, synthetic provider used
while production AI is contractually pending (→ `/platform/model-gateway`).
`No-failover guarantee` — a disabled provider yields `PAUSED`, never
silent rerouting (→ `/platform/model-gateway`).
`RBAC` — five roles (OWNER/ADMIN/ANALYST/VALIDATOR/VIEWER) checked
server-side (→ `/platform`).
`Scrypt` — the password-verification scheme for operator credentials
(→ `/audiences/security-professionals`).
`Separation of duties` — the proposer of a finding cannot validate it;
compared in code (→ `/platform/ai-workforce`).
`State machine` — the mission lifecycle with legal transitions only
(→ `/methodology`).
`Synthetic data` — fabricated fixtures; the only data mode the platform
has ever held (→ `/company`).
`Tenant isolation` — organization-scoped data visibility, tested
(→ `/industries/saas-digital`).
`Usage accounting` — a record per model invocation, refusals included
(→ `/platform/model-gateway`).
`Validated finding` — a finding with a recorded human decision
(→ `/platform/evidence-validation`).
`Report (draft / FINAL)` — assembled from validated findings only;
`FINAL` requires zero unvalidated (→ `/platform/evidence-validation`).
- *Maintenance note*: definitions change only when the platform changes;
  the term count is stated, not padded.
- *FR*: full transposition — definitions fully rewritten in French with
  the same code anchors; EN term strings shown as mono aliases beside FR
  headwords («Porte de validation (validation gate)»).

**7. Unique visual concept.** Dictionary page: two-column layout on
light — a sticky letter rail (A–Z, mono, small) on the left; term
entries on the right as hairline-separated blocks with headword (Inter
bold) + alias (mono, sky) + definition paragraph + "where you see it →"
link. Dark band closes (lane teaser). Crosshair grid: one small pass in
the rail header. The most typographic page of the wave.

**8. Interactive components.** **Glossary letter rail + live filter**
(micro): letter anchors jump/scroll (with `scroll-margin-top` for the
sticky header); a filter input above the rail live-filters entries
(matches headword + alias + definition text), with mono result counter
`7 terms shown` and an honest empty state (`No term matches — try
"gateway" or "evidence"`). States: filtering / empty / reset; input has
`role="searchbox"`-like semantics (`type="search"` + `aria-label`);
results region `aria-live="polite"`.

**9. Media and animation opportunities.** None — a reference page; the
interactive budget is the filter. Future: term-of-the-site link
deep-linking with highlighted target entry (via `#term-` anchors —
implement in Wave-1 as hash support, marked as an interaction not
media).

**10. Primary and secondary actions.** Primary: `Filter terms` is the
in-page interaction; page CTA: `Apply this vocabulary → /methodology`.
Secondary: `The platform → /platform`. Lane teaser links at the close.

**11. Internal linking strategy.** Each term's "where you see it" link
(23 outbound links, distributed across `/methodology`, `/platform/*`,
`/capabilities/*`, `/industries/saas-digital`, `/audiences/*`, `/company`)
— the glossary doubles as a site map of concepts; maintenance note links
`/company`; lane teaser links `/knowledge`.

**12. EN/FR content requirements.** Full transposition with FR headwords +
EN mono aliases (both searchable by the filter); definitions re-authored
not literal; letter rail becomes the French alphabet with the same
behavior; +20% tolerance (definitions are prose).

**13. SEO metadata.**
- Title EN: `Glossary — Platform Terms, Defined Honestly` (43).
- Description EN: `Plain definitions for the vocabulary used across this site: missions, engagements, evidence, validation gates, Model Gateway, tenant isolation.` (143)
- Title FR: `Glossaire — les termes de la plateforme, définis` (48).
- Description FR: `Définitions claires du vocabulaire du site : missions, engagements, preuves, portes de validation, Model Gateway, isolation des locataires.` (139)
- Canonical `https://harch.example/knowledge/glossary`; hreflang trio.
- Primary keyword: `security glossary`. Secondary: `model gateway
  definition`, `finding definition`, `tenant isolation definition`,
  `synthetic data`, `human validation gate`.
- JSON-LD: `DefinedTermSet` with `DefinedTerm` per entry (termCode
  optional; each `DefinedTerm` name + description matching on-page text
  exactly; generate for all 23 terms in both locales on the respective
  canonical pages).

**14. Responsive behavior.** Letter rail becomes a horizontal scrollable
strip above entries at ≤ 768; entries full width; sticky rail drops
stickiness; filter input remains above entries; counter inline.

**15. Accessibility.** Filter input labeled; results `aria-live`;
entries are `<article>` with `aria-labelledby` to headword ids; letter
anchors are real in-page links with `:target` focus support (add
`tabindex="-1"` on targets); hash `#term-x` entry deep-link sets focus;
one H1; definition order = DOM order.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; 23 static entries
server-rendered; filter is the only client JS (small, dynamically
imported); DefinedTermSet JSON-LD is the largest block on the page —
generate server-side, keep gzipped (< 8 KB); CLS < 0.05.

**17. Verification criteria.** G1–G10 plus: term count in the counter
equals rendered entries equals DefinedTerm count; every entry has a
working "where you see it" link; filter empty-state copy present; FR
headwords carry EN aliases; definitions contain zero invented
mechanics (reviewer cross-checks each against the real-facts register).
---

## Page 25 — `/legal/privacy` (skeleton) · FR mirror `/fr/legal/privacy`

**Distinct pattern:** marked skeleton — a legal page whose primary component
is the "pending verification" apparatus; structure without unverified
assertions.

**1. Page purpose.** Hold the privacy page's place honestly: define its
complete structure (what data the site's forms could involve, what the
platform holds today — synthetic fixtures only), and mark every legal
statement as pending verification by qualified counsel. It exists so the
consent checkbox on `/contact` and the footer link land somewhere true.

**2. Intended visitor.** Primary: a contact-form user reaching the consent
link. Secondary: diligence readers checking data-handling claims.

**3. Search intent targeted.** "Harch Security privacy"; "privacy policy
security company"; FR: «confidentialité». (Low volume; the page serves
diligence more than search.)

**4. Main subject and angle.** Angle: **a skeleton that refuses to
speculate** — every section header is real, every section body is either a
current verifiable fact or a `[PENDING LEGAL VERIFICATION]` placeholder.
No invented controller entity, no invented retention periods, no invented
jurisdiction claims (all open decisions in `docs/00`).

**5. Information hierarchy.**
- **H1** `Privacy — details pending verification.`
  - pending banner (persistent)
- **H2** `What is final today` — the three current facts
- **H2** `What this page will cover` — skeleton sections
  - H3 ×6: `Data we may process` / `Purpose and legal basis` / `Retention` /
    `Your rights` / `International considerations` / `Contact`
- **H2** `How this page will be finalized` — process note

**6. Original content outline.**
- *Pending banner*: "This page is a structural skeleton. Legal statements
  are pending verification by qualified counsel — nothing here is final
  policy or legal advice. Status: `In development`."
- *What is final today (three facts, verifiable)*: (1) the public site is
  static content; it does not require an account and sets no tracking
  cookies; (2) the Harch Platform contains no personal data of customers —
  no customer data has ever entered the platform (synthetic fixtures
  only); (3) legal incorporation, hosting and data-residency strategy are
  open founder decisions, not yet determined.
- *Skeleton sections (each: intent + `[PENDING LEGAL VERIFICATION]`)*:
  Data we may process — will state what the contact form collects and any
  future customer-portal data; Purpose and legal basis — pending;
  Retention — pending; Your rights — pending (will follow applicable law
  once counsel confirms applicability); International considerations —
  pending (the company is Morocco-rooted with international ambition);
  Contact — will state the verified channel once legal structure is
  decided.
- *Process note*: this page becomes final when legal verification
  completes; the status chip changes from `In development` to a dated
  final version; interim changes are logged.
- *FR*: full transposition; `[VÉRIFICATION JURIDIQUE EN ATTENTE]`
  placeholder marker; the three current facts translated exactly.

**7. Unique visual concept.** Document skeleton: light page, wide single
column, mono section numbering (01, 02…), and the pending banner as a
persistent bordered strip under the H1. Placeholder bodies render as
dashed-outline blocks with the marker in mono sky text — the page's
signature look (visible scaffolding). One crosshair pass behind the H1.
Dark closing band with the process note.

**8. Interactive components.** None (deliberate — a legal skeleton must
not gamify). The only interaction: a details/summary "What is final
today" expander (optional, default open). Keyboard accessible native
element.

**9. Media and animation opportunities.** None. Future: none planned —
final policy will remain a document page.

**10. Primary and secondary actions.** Primary: `Contact → /contact`.
Secondary: `Terms → /legal/terms`. No other CTAs (skeleton discipline).

**11. Internal linking strategy.** `/legal/terms` (sibling skeleton);
`/contact` (the channel); `/company` (open-decisions register — the
reason this page is a skeleton); `/platform` (the no-customer-data fact's
context). Four links only — restraint is the point.

**12. EN/FR content requirements.** Full transposition with identical
skeleton; the three current facts must be translated exactly, not
re-authored (they are factual statements); FR placeholder marker
`[VÉRIFICATION JURIDIQUE EN ATTENTE]`; +10% tolerance only (skeletons are
short).

**13. SEO metadata.**
- Title EN: `Privacy — Legal Details Pending Verification` (44).
- Description EN: `Structural skeleton of the privacy page. Every legal statement is pending verification — marked accordingly, nothing asserted prematurely.` (138)
- Title FR: `Confidentialité — détails juridiques en vérification` (52).
- Description FR: `Squelette structurel de la page de confidentialité. Chaque énoncé juridique est en attente de vérification — signalé comme tel, rien d'affirmé.` (143)
- Canonical `https://harch.example/legal/privacy`; hreflang trio.
- Primary keyword: `privacy policy`. Secondary: `Harch Security privacy`,
  `data protection`, `privacy policy pending`.
- JSON-LD: `WebPage` (name + description with the pending sentence) —
  minimal; no `PrivacyPolicy` type (does not exist as final).

**14. Responsive behavior.** Single column throughout; pending banner
full width; placeholder blocks full width; numbering stays inline.

**15. Accessibility.** Pending banner is real text (announce-able);
placeholders are text blocks (not color-only); H1 → H2 → H3 clean; the
`details` expander is native; one H1; no focus traps.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; fully static; the wave's
lightest legal page (target: zero client JS).

**17. Verification criteria.** G1–G10 plus: zero legal assertions beyond
the three current facts (grep for "we retain", "we may share", "GDPR",
"consent to process" as assertions = zero; mentions inside pending
markers only); the three current facts match `docs/00` and `docs/03`
statements exactly; placeholder count ≥ 6 in both locales; no invented
entity names.
---

## Page 26 — `/legal/terms` (skeleton) · FR mirror `/fr/legal/terms`

**Distinct pattern:** marked skeleton, terms edition — same apparatus as
privacy, structured around "what the site is and is not" while the real
terms await legal verification.

**1. Page purpose.** Hold the terms page's place honestly: state what the
site itself is (informational content about a development-stage project)
and what it is not (an offer of services, professional advice, or a
contract), while every binding term is marked pending verification. Exists
so footer and legal references land somewhere true.

**2. Intended visitor.** Primary: diligence readers and future
counterparties checking whether claims are contractual. Secondary: any
visitor clicking the footer link.

**3. Search intent targeted.** "Harch Security terms"; "terms of use
security company"; FR: «conditions d'utilisation». Low volume; diligence
purpose.

**4. Main subject and angle.** Angle: **disclaimers as the only final
content** — the site is honest about being pre-commercial; the skeleton's
final sections (future service terms, liability, warranties) are visibly
not yet writable.

**5. Information hierarchy.**
- **H1** `Terms — details pending verification.`
  - pending banner (persistent)
- **H2** `What is final today` — four current facts
- **H2** `What this page will cover` — skeleton sections
  - H3 ×5: `Scope of this site` / `Future service terms` / `Intellectual
    property` / `Liability and warranties` / `Changes to this page`
- **H2** `How this page will be finalized` — process note

**6. Original content outline.**
- *Pending banner*: same apparatus as privacy — skeleton, counsel
  pending, nothing binding, status `In development`.
- *What is final today (four facts)*: (1) the site presents informational
  content about a development-stage project of HarchCorp; (2) no
  commercial security service is offered or implied — nothing on the site
  is an offer or a contract; (3) the platform described exists as
  engineering and holds no customer data; (4) the repository and site
  content are proprietary to HarchCorp (all rights reserved — the one
  verifiable legal fact from the license line).
- *Skeleton sections (intent + `[PENDING LEGAL VERIFICATION]`)*:
  Scope of this site — partially drafted: informational only, no advice;
  professional advice disclaimers pending counsel wording. Future service
  terms — any future engagement terms (scope, deliverables, liability)
  will be defined when services launch; none exist today. Intellectual
  property — the IP statement is the current fact above; detailed
  enforcement terms pending. Liability and warranties — pending.
  Changes to this page — will state the versioning rule once final.
- *Process note*: identical apparatus to privacy (dated final version,
  logged interim changes).
- *FR*: full transposition; `[VÉRIFICATION JURIDIQUE EN ATTENTE]`; the
  four current facts translated exactly.

**7. Unique visual concept.** Same skeleton apparatus as privacy (page 25)
— the two legal pages are deliberate twins (consistent legal identity),
differing only in section numbering and the dark/light order of their
process bands (privacy closes dark; terms closes light then a slim dark
strip — a small asymmetry so the twins are distinguishable at a glance).

**8. Interactive components.** None (deliberate — same rule as privacy).
Optional native `details` expander for "What is final today".

**9. Media and animation opportunities.** None. Future: none.

**10. Primary and secondary actions.** Primary: `Privacy →
/legal/privacy`. Secondary: `Contact → /contact`. No other CTAs.

**11. Internal linking strategy.** `/legal/privacy` (twin);
`/contact` (channel); `/company` (open decisions, the reason for the
skeleton); `/platform` (the "exists as engineering" fact's context). Four
links only.

**12. EN/FR content requirements.** Full transposition with identical
skeleton; the four current facts exact translations; +10% tolerance;
«Conditions d'utilisation» as the FR headword.

**13. SEO metadata.**
- Title EN: `Terms — Legal Details Pending Verification` (42).
- Description EN: `Skeleton of the terms page: scope, disclaimers, intellectual property, changes — all pending legal verification. Nothing final or binding.` (138)
- Title FR: `Conditions — détails juridiques en vérification` (47).
- Description FR: `Squelette de la page des conditions : périmètre, avertissements, propriété intellectuelle, modifications — en attente de vérification juridique.` (144)
- Canonical `https://harch.example/legal/terms`; hreflang trio.
- Primary keyword: `terms of use`. Secondary: `Harch Security terms`,
  `terms pending verification`.
- JSON-LD: `WebPage` minimal — no service/offer entities.

**14. Responsive behavior.** Identical to privacy (single column,
full-width banner, inline numbering).

**15. Accessibility.** Identical apparatus to privacy; H1 → H2 → H3
clean; placeholders text not color-only; no focus traps; zero client JS
target.

**16. Performance.** LCP = H1 ≤ 2.5 s lab; fully static; zero client JS.

**17. Verification criteria.** G1–G10 plus: "no offer, no contract"
statement present verbatim both locales; the IP line matches the
repository license statement (proprietary, HarchCorp, all rights
reserved); placeholder count ≥ 5 both locales; zero invented liability
positions; twins' apparatus rendered consistently (banner, numbering,
marker).
---

## Page 27 — `/404` (bilingual not-found) · single page serving both locales

**Distinct pattern:** coordinate map — a mono "no record at this
coordinate" aesthetic; both languages on one page; noindex utility page
with the wave's smallest footprint.

**1. Page purpose.** Turn a dead URL into a useful, on-brand moment: state
that nothing exists at this coordinate (in EN and FR, since locale is
unknown for an arbitrary URL), offer the six real destinations, and keep
the site's honesty intact even in its error state.

**2. Intended visitor.** Primary: anyone hitting a mistyped or dead link
(locale unknown). Secondary: crawlers (must not index).

**3. Search intent targeted.** None (utility page; `noindex`). The page
must simply never trap a lost visitor.

**4. Main subject and angle.** Angle: **"no record found" as a platform
concept** — the error borrows the platform's own vocabulary: a coordinate
with no record. It makes the 404 the smallest expression of the brand.

**5. Information hierarchy.**
- **H1** `404 — No record at this coordinate.`
  - FR statement line directly below (not a separate H1): «404 — Aucun
    enregistrement à cette coordonnée.»
- **H2** `Where you can go` — destination map (6 links)
  - H3 ×2: `English paths` / `Chemins français`
- **H2** `Search is not available yet` — honest utility note

**6. Original content outline.**
- *Statement*: EN line + FR line rendered as paired statements (same
typographic scale, FR line in a slightly muted weight so both are primary
but distinguishable). Sub-line: "The platform records what exists; this
URL is not among it." / «La plateforme enregistre ce qui existe ; cette
adresse n'en fait pas partie.»
- *Destination map (6 links)*: EN column: Home `/`, Capabilities
`/capabilities`, Methodology `/methodology`, Platform `/platform`,
Glossary `/knowledge/glossary`, Contact `/contact`. FR column: the same
six under `/fr/…` with FR labels («Accueil», «Capacités», «Méthodologie»,
«Plateforme», «Glossaire», «Contact»).
- *Honest utility note*: site search is not available yet — `In
  development` (the knowledge lanes will eventually cover it); meanwhile
  the six paths above cover every live page family.
- *Footer line*: "Harch Security — development-stage project of
  HarchCorp." / FR equivalent inline.

**7. Unique visual concept.** Full-viewport dark canvas (`neutral-950`)
with a large CrosshairGrid centered behind the 404 numeral block — the
coordinate metaphor drawn literally: crosshairs converging on an empty
point where a record should be. The numeral `404` in Space Mono, large
(`text-7xl`), neutral-200; statement lines beneath in Inter. Two columns
of destination links (mono, hairline separators). No light section — a
single-surface page (documented deviation: error pages do not alternate).

**8. Interactive components.** **404 coordinate map** (micro): the two link
columns with hover states that nudge a small crosshair marker next to the
hovered link (reduced-motion: static). No other interaction. Links are
real anchors; language is chosen by the visitor by picking a column (both
always visible — no detection dependency).

**9. Media and animation opportunities.** Future: a brief crosshair
"scan" animation on load (one sweep, 800 ms, once — marked `Future`,
respecting reduced-motion even then). Wave-1: static grid + hover nudge.

**10. Primary and secondary actions.** Primary: `Home /` and
`Accueil /fr` (both marked visually primary — emerald). Secondary: the
other ten destination links.

**11. Internal linking strategy.** Six EN + six FR links (the page's full
job — every live page family represented: home, capabilities,
methodology, platform, glossary, contact). Rationale: minimal but complete
coverage; no deep links (deep pages are reachable from the families).

**12. EN/FR content requirements.** Both languages co-present by design
(no `/fr/404` separate page — one page serves both; document this routing
decision for the implementer: a single `not-found.tsx` at root renders
both, and `/fr/*` misses render the same component). Statements paired as
in field 6; destination labels localized per column.

**13. SEO metadata.** `noindex` (`follow` allowed); no canonical; no
hreflang (self-serving would be wrong); title (in-document only):
`Page not found — Harch Security` (31). Description: none required (never
served as a snippet target). JSON-LD: none.

**14. Responsive behavior.** Two link columns stack (EN above FR); numeral
scales `text-5xl` at ≤ 768; grid stays centered behind; statement lines
wrap.

**15. Accessibility.** One H1 (the EN line; the FR line is a `p` with
`lang="fr"` and `aria-hidden="false"` — visible text, properly tagged for
screen readers); links descriptive; numeral decorative (aria-hidden);
landmarks: header + main + footer minimal; skip-link unnecessary (single
purpose page); focus visible on all 12 links; reduced-motion kills the
hover nudge.

**16. Performance.** LCP = the `404` numeral block (text) — target ≤ 1.0 s
(inline SVG grid only, no fonts fetched beyond the shared bundle); zero
client JS required (hover nudge is optional progressive enhancement);
CLS 0 (static layout).

**17. Verification criteria.** G1–G10 (adapted: no canonical/JSON-LD
expected) plus: `noindex` present in the served header/meta; both language
statements render; 12 working links, 6 EN + 6 FR, all resolving; layout
never traps at 375; grid is decorative `aria-hidden`; the "search not
available yet" note is labeled `In development` in both languages.

---

## Appendix A — Wave-1 cross-page consistency contract

1. **Label strings** are global constants (EN/FR) reused on every page —
   never re-phrased per page.
2. **StatusChip vocabulary** in code (`built`/`planned`/`external`) maps
   to the honesty labels as: `built`→`Implemented`, `external`→
   `In development` (sky), `planned`→`Long-term objective` (neutral) —
   implement as one shared component to avoid drift.
3. **Facts register** (§0.1) is the only source for numbers (22 tests,
   10 docs, 6 ADRs, 4 roles, 6 states, 2 providers) — pages must agree.
4. **Module names** (§0.3) are component-level contracts: one
   implementation per module, reused where referenced.
5. **Sitemap** must list all 27 EN pages + 27 FR pages with the hreflang
   trios specified in each field 13.
6. **404** is a single bilingual page serving both locales (page 27).
7. **Forbidden claims** grep list runs as a CI check over all rendered
   content in both locales before any Wave-1 page ships.
