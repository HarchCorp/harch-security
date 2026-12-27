# Chantier 146 — « The operation, on the record »

**Date**: 2026-12-27 · **Commits**: `6e7e4d2` (feat) + `e75bffa` (r2 fix) + `cd085bd`/`e9f36c1` (process artifact — see §8), all GPG-signed, pushed, Vercel-deployed, production-verified.
**Mandate**: Harch must start feeling like a real, established, world-class offensive security company — not an exceptionally designed website. Three strategic directions: (1) product depth — the Runs experience substantially richer; (2) research and technical credibility — a serious lab identity, without inventing anything; (3) trust and company maturity — how serious international buyers are spoken to. One hard principle: **Harch earns its credibility; never manufacture proof.**

---

## 1. The spine (how the three directions became one experience)

> A real security company is one whose **operations are readable** (the run), whose **standards are published** (the lab), and whose **conduct is a contract** (the covenant).

Not three isolated pages — one corpus, one story, one cross-linked web. The new routes are `/runs/run-041` (the operation) and `/lab` (the published foundations), wired into nav, footer, sitemap, llms.txt, and cross-linked from home, /how-it-works, /report, /demo and /status; `/security` deepened in place. Route count: 33 → 35.

**References re-studied this chantier** (live, beyond Trident): **Trail of Bits** — "security work that outlasts the engagement; every engagement leaves something behind on purpose"; public-by-default reports; "every finding is human-validated — we do not forward tool output"; the "anatomy of a report" as a public artifact. **XBOW** — 104 validation benchmarks published "so other security products, tools, and researchers can use and explore them". **Project Zero** — the disclosure policy as a precise, numbered, public document: the policy itself is the credibility. **Bishop Fox Labs** — tools + research + insights under one Labs identity. The common pattern: **technical authority = published, versioned, verifiable artifacts.** Harch's pre-pilot honest equivalents already existed — the open repo, the proof standard, the canon — and only needed to be made first-class.

## 2. W1 — THE RUN: `/runs/run-041` (product depth, the flagship)

The first sweep of the Meridian engagement, readable end to end like a platform's run-detail:

1. **The run header** (night hero, the demo page's grammar): `run 041 · HR-041 · Meridian` with state / requests (484,233 · ceiling 60/min enforced) / duration / candidates (07 tested · 05 reported · 02 dropped), and the named pair — `kestrel`, flow walker; `azim`, prober.
2. **The map**: 214 endpoints · 03 flows · 04 repos · 03 cloud accounts (read-only), each with its meaning, plus the four-role harness roster — "the ceiling stops the run, not a debate."
3. **The operation log** — the page's heart: 22 terse, timestamped, tokenized lines (`d01 · 04:19 · PROBE · GET orders/1043 · session B → 200 · not the owner — anomaly`), phase-tagged `MAP/PROBE/PROVE/CHAIN/FILE/RETEST`, filterable by phase chip (22 → 6 → 22 verified at the interaction level, `aria-live` announces the phase note), landing in sequence on scroll-in, static under reduced motion.
4. **The candidates ledger** — the honesty layer no competitor shows: `07 tested → 05 reported → 02 dropped`, with C-017 (SSRF — did not reproduce from a clean session) and C-021 (GraphQL introspection — out of written scope) shown as case cards: "the drop rate is the honesty."
5. **The investigation** — F-001's genesis in eight beats: the walk → the anomaly → the hypothesis → the experiment (the two-session pair rendered) → the clean replay → the reach → the origin line → the filing.
6. **The validation**: the six clauses of the proof standard as applied + the buttons to replay (/demo), the filed findings (/report) and the standard (/lab).
7. **The filing**: the five finding objects in a ledger table (severity chips, status, first-seen), each anchored to `/report#f-00x` — "five objects, not a PDF."
8. **The watch** (night section): the engagement's run ledger 041 → 044 → 047 → 052 → 061, and the came-back story — closed by the machine, reopened by reality, 21 days ago, cited to the commit.

Day-stamps derive from the engagement console (Day 01 = 68 days ago) and the findings' `firstSeen` — nothing can contradict the canon.

## 3. W2 — THE LAB: `/lab` (research credibility, honestly)

- **The proof standard v0.1** — six numbered clauses (prove before prioritizing · record the evidence · name the origin · scope the fix · close by retest · publish the dead ends), versioned (v0.1 — pre-pilot → v1.0 with the pilot), with **the definitions of its own terms** — clean session, twice, severity, dropped candidate — so the standard is judgeable, not vibes.
- **The finding format** — the object spec field by field, rendered against F-001 live from the canon: the schema *is* the deliverable.
- **The Meridian demonstration corpus** — one file, in the public repo, versioned in git: **not a benchmark** (no measured results, no ground truth — said in plain words), the format's *reference implementation*; the button **"The corpus file, in the open"** links to `components/canon.ts` on GitHub — one click from the claim to the artifact, the git history of that file *is* the changelog.
- **Reproducibility** in three registers — the artifacts (public repo), the instrument (the replay is the evidence, re-staged), the conduct (the covenant + the honest status).
- **The artifact index** opens the page (6 clauses · 8 fields · 1 file public · 4 essays + 4 guides — counted at the DOM), and the field notes close it (writing, guides, the run record, the feed).

## 4. W3 — THE COVENANT, DEEPENED: `/security`

- **The engagement, as an operation** — kickoff (rules land first: scope, ceilings, contacts) · the cadence (findings in hours, not seasons) · escalation (a human, reachable; incidents stop the run first) · the exit (nothing lingers). Plus **the paperwork, today**, said plainly: pilot engagements run on directly negotiated written terms signed by the founder; breach or incident notification in writing within 24 hours; a standard DPA arrives when there is infrastructure beyond hosting to cover — its own line in the ledger the day it exists.
- **The data handling ledger** — itemized: this website (Vercel, no tracking — "the network tab is the audit") · contact data (the form's contents, nothing else) · run artifacts (engagement + 30 days pilot default, then deleted) · evidence & secrets (reach, not copies; secrets never persisted) · the corpus & the standard (public, versioned).

## 5. W4 — the connections (the coherence test)

Nav: Platform + "The run record"; Research + "The lab" at its head. Footer: PLATFORM gains the run record (rebalanced to 8 — the walkthrough lives in GET STARTED); LEARN gains the lab. Sitemap and llms.txt carry both routes and the corpus fact. Cross-links: the home runs walk carries "Read one run, the whole record —"; the how-it-works console band links "the run this console summarizes"; the /report surfaces grid grows to four cards with "the operation" first; /demo's console links name the run and the lab; /status lists the corpus and the published standard among what exists today.

## 6. Validation chain

**Local**: build clean — 35 routes, no type errors; zero console errors on 8 key pages; no horizontal overflow at 390 on any page (verified via `scrollWidth` probes); the log filter interaction verified (22 → 6 → 22, aria-live correct); anchors verified to the report's `data-spy` ids; lab index counts verified (4 essays · 4 guides).

**VLM panels** (CISO buyer · art director · principal engineer · research leader, on local then production):

| Surface | Verdict | The line that matters |
|---|---|---|
| Candidates ledger | 9/10 | "disciplined honesty… signals they don't inflate findings" |
| The investigation | 9/10 | "sound methodology… clean-session replay guards against flukes" |
| The filing | 8/10 | "feels like a real tracker — platform-grade presentation" |
| Operation log (r1) | 7/10 → r2 | "reads like a genuine pentest engagement log" (8/10) |
| The lab standard | 7/10 | "clauses are specific, auditable, and versioned" |
| The lab, production, research leader | 8/10 | "unusually honest pre-pilot positioning… exactly how a research shop builds epistemic credibility" |
| Run record, production, engineer | 9/10 | "format is reproducible, evidence-linked, remediation-gated — trustworthy" |
| Run record, production, buyer | 7/10 | "format is genuinely operator-shaped… I'd continue reading" |

**Defects found by the panels and closed in the code**: (1) `/lab` mobile overflow — the covenant button's label exceeded 390 (shortened; `scrollWidth` = 390 everywhere now); (2) log lines read as narrative prose — rewritten terse and timestamped (`d01 · 04:19`); (3) the phase rail read orphaned from the log — bound into one ruled unit; (4) the footer's PLATFORM column overloaded (9 items) — rebalanced to 8; (5) the lab asserted authority without leading artifacts — the artifact index + corpus-file link added; (6) the corpus read as benchmark-equivalence — reframed as reference implementation, "not a benchmark" stated in plain words; (7) mobile log legibility — 12px on mobile (13px line-height); (8) trust specifics — the paperwork note and the concrete retention default (engagement + 30 days) added after the buyer panel asked.

**Production**: both routes 200; all 13 key routes re-verified 200; distinctive DOM content confirmed (the whole record, kestrel, C-017, "A 200 where a 403 belongs", 484,233, run 061, v0.1, reference implementation, clean session, the data handling ledger, engagement life + 30 days, Vercel); sitemap and llms.txt carry the new routes; the corpus-file link resolves (200) to `components/canon.ts` on GitHub; production console errors: 0 (desktop and mobile); production `scrollWidth` 390 on the run record. Evidence in `qa/chantier146/evidence/`, verdicts in `qa/chantier146/vlm/`.

## 7. The honesty ledger (what was NOT done, and why)

- No invented research, benchmarks, CVEs, customers, certifications, results — the research leader's wish-list (CVEs, named researchers, publications) is exactly what a pre-pilot company must not manufacture; the lab publishes foundations only, and says so.
- The run record self-labels illustrative at the top and bottom; every number traces to `canon.ts`.
- The buyer panels' requests for SOC 2, insurance, SLAs and staff vetting stay unanswered in the negative space where the not-yet list already lives — maturity is claimed as *designed*, never as *achieved*.

## 8. Process defect found and fixed (the record owes it)

The r2 fix commit initially went out **empty** — the two edited files were never staged before the signed-commit script wrote the tree from the index (`git write-tree` reads the index, not the working tree). Result: two content-identical commits (`cd085bd`, `e9f36c1`) deployed "nothing" while production correctly kept serving r1, and the empty-diff pattern is what exposed it (`git diff 6e7e4d2 cd085bd` — clean). The real r2 (`e75bffa`) staged, committed, pushed, deployed, and verified: corpus-file link live, mobile 12px log live. The signed-commit script remains correct; **the discipline is `git add` before signing.** The two empty commits stay in history as the honest record of the miss.

## 9. What this chantier changed in the company's shape

Before 146, Harch could *show* a finding and *promise* a standard. After 146, a visitor can read one full autonomous operation — its map, its probes, its dead ends, its investigation, its deliverable, its watch — and can hold the company to a published, versioned, verifiable standard of proof with the corpus one click away. The buyer panel's remaining request (evidence exports, scope attestation before booking) is exactly what the pilot cohort is for. **The record is the format; the format is now public.**
