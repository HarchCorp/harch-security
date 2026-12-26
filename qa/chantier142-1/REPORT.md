# CHANTIER 142.1 — FINAL PRODUCTION RECONCILIATION

**Directive: a focused closure operation. One dashboard contradiction to
resolve, every Chantier 142 claim to reconcile against the live site, one
final reference comparison — then the door closes on this chantier.**

Two signed commits on main, both deployed and verified live:

| commit | content |
|---|---|
| `2b4f8f3` | the Meridian dataset reconciled — the served value, the F-002 canon, the five-day feed, the drift dates (16 files) |
| `95f660d` | the drawer answers Escape the way the mega-menu does — one dismissal grammar |

---

## 1. The homepage dashboard inconsistency — traced to source, resolved

### 1.1 The four values, as the directive listed them

- `02 open findings`
- `00 across 05 assets`
- `Critical 01`
- `High 01`

### 1.2 What each value actually was (the trace)

| value | source | intended meaning | state found |
|---|---|---|---|
| `02 open findings` | the integration banner (`console-app.tsx` L276), sidebar badge, floating card, trend's `today · 02`, "closes 02" | 02 open findings | correct everywhere |
| `00 across 05 assets` | the findings headline's **CountUp** (`console-app.tsx` L296 → `fx/count-up.tsx`) | the SAME 02, next to "across 05 assets" | **the animation's starting state served as data** — `useState(from)` rendered `00` into the SSR HTML; the raw page said `02 open findings` and `00 across 05 assets` in the same viewport |
| `Critical 01` | severity legend (L309) | the exports bucket, critical 9.1 | correct |
| `High 01` | severity legend (L310) | the IDOR, high 8.2 | correct |

The inconsistency was real and it was **not** a wrong number in the data — it
was the count-up component publishing its animation origin instead of its
data. Verified against production HTML before the fix: `>00</span> <span…>across 05 assets` in the served markup, while the banner two rows above said "The 02 open findings (one critical, one high)".

**Root cause:** `CountUp` initialized `useState(from)` (= 0). SSR has no JS,
so the raw HTML, every no-JS reader (curl, crawlers, view-source), and the
pre-animation instant all read `00`. For JS users the number ticked to `02`
~950 ms after the element entered the viewport — which is why visual QA
passed for months while the served document contradicted itself.

**Fix (the component, not the number):** SSR and hydration render the final
value — the served number is the data. The tick-up now plays only for
elements that enter the viewport *after* hydration; an element already
on-screen at mount keeps its final value (no `02→00→02` restart flash);
`prefers-reduced-motion` renders the final value as before. The only CountUp
in the codebase is this headline, so the change has exactly one consumer.

**Verified live after deploy:** production HTML now serves
`<span class="">02</span> across 05 assets` — and the hydrated DOM reads
`02 across 05 assets` at 1440 and 390, with `Critical 01 / High 01` matching
the banner, the sidebar, the floating card and the trend's `14 open → today · 02`.

### 1.3 The deeper contradiction the trace exposed — the same finding, opposite states

Tracing "every related counter, chart, label, severity indicator and finding
list" (directive §1) found the dataset was split along a seam the Chantier
142 report had claimed closed:

| surface | F-002 (the exports bucket) before this chantier |
|---|---|
| hero console, notes ledger, standards band, security-teams LedgerCard, delivery-surfaces, AgentConsole | `9.1 · critical · open · d34` — the Chantier 142 canon |
| **`/report`, `/how-it-works` feed, redteam-ops, estate-map, deal-desk** (all deriving from `canon.ts`) | **`5.3 · medium · fixed · d64` — the old story** |

The Chantier 142 commit aligned four homepage-area surfaces but never touched
`components/canon.ts`; its report nonetheless claimed "Exports OPEN↔FIXED
closed across all five surfaces." On live production `/report` still rendered
`fixed · retest passed` for F-002 while the homepage carried it in
"Fix these first." That claim was false — recorded here so it is not re-litigated.

**The reconciliation (one dataset, `canon.ts` as the single source):**

- **F-002 = critical 9.1, open, found d34 by run 052** — with a full custody
  chain: history (`34d ago found, proof on file` → `routed to cloud owners,
  scoping drafted` → `now: open, retest armed`), a second evidence pair
  (another tenant's export served the same way — the finding never closed, so
  the old "after the fix · retest" 403 evidence could not stay), and the
  finding-case label `fix:` (drafted, awaiting) instead of `fix landed:`.
- The `critical` tier entered the `Severity` type; the report's severity
  distribution is now four cells (`grid-cols-2 md:grid-cols-4`), measured on
  production at 4×218px, no overlap.
- `ENGAGEMENT`: open 2, fixed 3 (was 1/4). The exec summary's "five findings
  that survived" and "dropped 02" unchanged.
- **The five-day feed (`DAYS`)** follows the same timeline: F-002 "not yet
  surfaced" at Day 12 and Day 21 (it is found Day 34 — between the queue
  draining and today), open at Day 68. The engagement console's own
  arithmetic now divides by what exists: `fixed 4/4` at Day 21 (was `4 of 5`
  under a denominator that included a finding that had not appeared yet),
  `3/5` today.
- **Day-68's run log stopped claiming the reopen happened today**: the F-001
  reopen is 21 days old (day 47) per the report's own custody chain, so the
  log now narrates today's watch (`replay F-001 proof — 200 OK where 403
  held · 21d open`, `exports bucket — public read persists · 34d open`)
  instead of re-dating the reopen to run 061.
- **The drifted dates aligned to the canon:** PR #482 (the introducing
  change) is 71 days old in the report — it said `34d ago` in the scan-report
  blame, `last changed 34d / merged 11 days ago` (self-contradictory within
  one card) in code-to-cloud, `11 days ago` in the homepage proof band and
  `11 days ago` in engineering-teams. All five now say 71d. "A fix held for
  forty days" (report) and "six weeks later" (engineering-teams) and "forty
  days after the fix" (deal-desk) all became twenty-five days — Nov 11 → Dec 6,
  the actual dates in F-001's history.
- **The last divergent surfaces:** estate-map `open — critical 9.1` (the data
  platform unit), deal-desk `queue 02 open · 03 closed by retest` (was `01
  open · 04 closed`), the standards band's severity tones (IDOR high = warn,
  exports critical = err — they were inverted), the ways-in run log's policy
  file (`infra/policies/exports.json`, the file the canon actually cites).
- The console trend's `IDOR found` annotation (a dot at ~43% across a 30-day
  window, implying the 68-day-old IDOR was found two weeks ago) is retired —
  no canonical event sits mid-window; the endpoint labels (`14 open` →
  `today · 02`) carry the story. And the unused AgentConsole's `12 fixed`
  became `12 closed`, the word every other surface uses.

The coupon (dropped, never reported), the `↓ 12 closed / 30 days`, the
`14 open → 02` trend, `12 retests run · 11 passed` (report ↔ Day-68 ↔
redteam-ops "1 of 12"), `Code 04 / Cloud 03 / kill chain 05 / 214 endpoints`,
and the 05-asset coverage all reconcile across every surface. Nothing was
silently re-numbered for looks: the two hard contradictions in the dataset
were closed in the direction the Chantier 142 canon had already chosen and
documented, and the fix touched the five surfaces that had been left behind.

**The illustrative-labelling audit:** "demo" chips on the console chrome and
sidebar, "Illustrative — Meridian is a fictional target · report format as
designed, pre-pilot" on `/report`, "Illustrative — Meridian is a fictional
target · auto-advances" on `/how-it-works`, "illustrative demo" on estate-map,
"the data is a demonstration" on the report footer — the fictional framing
is present on every Meridian-carrying surface.

## 2. Chantier 142 claims — reconciled against live production

Nine claims from the final report, each re-verified on
https://harchsecurity.tech today (not from screenshots — DOM-measured,
interaction-tested):

| claim | live verification |
|---|---|
| duplicate footer removed | exactly **1** `<footer>` on `/` — counted in served HTML |
| hero depth (five planes) + mobile composition | **5** background `aria-hidden` planes in the hero section; at 390: hero **649px**, glimpse strip **216px** + bottom fade, one floating card on the fold |
| runs sticky progression | section **2549px** (Trident 2402), 1 sticky composition, 5 steps advancing scroll-linked (active step 2 → 3 between 15% and 55% depth), tabs clickable (aria-selected flips) |
| kill-chain interactions | 4 tabs; clicking 03 → `aria-selected=true`, callout chips swap to the risk set |
| mobile responsive behavior | 390 measurements above; drawer rows carry the mega-menu's context notes (C2-03, source-verified) |
| shadow tokens | production CSS carries `--sh-micro / ring / card / lift / window / lit` — the six-family tonal scale |
| section transitions | dither bands present at every night↔light seam on `/` (the page64 grammar) |
| navigation drawer behavior | 44px toggle, opens, closes on toggle — and now on **Escape** (the alignment commit) |
| internal-page consistency | 27 routes HTTP 200 + sitemap 31 URLs; the cross-page Meridian story coherent after §1 |

The claim that did **not** hold before this chantier: "Exports OPEN↔FIXED
closed across all five surfaces" — `/report` contradicted it until `2b4f8f3`.
One claim from Chantier 142 re-confirmed rather than taken on faith: Escape
closes the mega-menu (real hover → real Escape → `aria-expanded` false).

## 3. The final reference comparison — identical viewports, honest record

Method: both live homepages and one interior pair, 1440×900 and 390×844,
DOM-measured section by section. Page heights are recorded as facts, not
scores. Evidence: `evidence/comparison-2026-12-27.json` + four fold captures.

**The section grammar now tracks the reference** (desktop, home): seven
bands each; heights within ±10% band-by-band except kill-chain (1504 vs
1160); the runs walk 2549 vs 2402. Interior: `/platform` 6871px vs
`/products` 7140. Mobile home: 12068 vs 11803.

**The remaining major differences — recorded, not minimized:**

1. **Vector density is still the reference's decisive lead.** Trident's
   homepage carries **109 SVGs to Harch's 44**; its hero alone counts 37
   media objects to Harch's 7. Harch's depth is built from planes, shadows and
   composition; the reference builds it additionally from dozens of small
   glyph-level technical marks. This is the largest single fidelity gap left.
2. **The kill-chain band** is taller than the reference's (1504 vs 1160) yet
   carries 1 media object to their 2 — height without the reference's media
   richness at exactly the section meant to be "a story, not a list."
3. **The mobile runs band is wordy**: 1734px with a large visible text
   volume against the reference's quiet 1378px diagram-first band.
4. **Copy volume**: 1480 words to 1139 on the home — Harch says ~30% more
   per scroll.

None of these are defects to fix in a closure chantier; they are the honest
map for whatever chantier comes next, if one does.

## 4. Deliver and verify

- `qa/chantier142-1/REPORT.md` (this file), `evidence/` (7 captures + the
  comparison JSON).
- Both commits GPG-signed (`Good signature from "Vitalcheffe
  <amineharchelkorane5@gmail.com>"`), pushed to `HarchCorp/harch-security`
  main, deployed by Vercel, and **retested on production after each deploy**:
  the served HTML, the hydrated DOM at 1440 and 390, the report's severity
  grid geometry, the drawer and mega-menu Escape behavior, and a 27-route
  200 sweep.
- The dashboard contradiction is resolved (served value = data value), the
  F-002 state is one story on every surface, the drifted dates are aligned,
  and no route regressed.

**Security note:** the GitHub PAT used for the pushes was shared in cleartext
chat. It still works. It should be rotated once this session's work is
accepted — the origin remote in the local clone should then be re-pointed at
the new token.
