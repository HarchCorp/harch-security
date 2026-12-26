# CHANTIER 144 — THE CONVERSION SURFACE : /demo + /compare

**Directive: the major strategic change — Harch becomes a global AI-native
offensive security company, following the reference's business model and
product vision (same level of frontend quality, same conversion surface),
keeping Harch's own logo, name, gray/white/black identity. "Visitors should
immediately understand what we do, how our platform works, what problems we
solve, and why they should trust us."**

The reference's business-model surface, audited against Harch's 31 routes:

| the reference's page | what it carries | Harch before 144 |
|---|---|---|
| /demo | "Request a demo" — the conversion page: the product shown on *your own apps*, the session booked | **missing** |
| /compare | "Four ways to test your security" + "seven questions to ask of any security test" | **missing** |
| /integrations | category sections with live mini-interfaces | answered at /platform/agents since chantier 130 ("Planned" status, honest) |
| pricing / trial / sign-in | self-serve motion | deliberately not claimed — pre-pilot, cohort 01, early 2027 (the canon says so in writing) |

So this chantier builds the two missing routes — the two halves of the
conversion surface: **show the machine** (/demo) and **place it against the
alternatives** (/compare).

## What was built

### 1. `/demo` — The walkthrough (`app/demo/page.tsx`)

The reference's demo page books a session; Harch's *does the demo first,
honestly*. Three acts:

- **The ProofReplay instrument** (`components/mocks/proof-replay.tsx`, new,
  the chantier's flagship): finding F-001's three recorded evidence pairs —
  control, proof, close — replayed one press at a time. The request types
  out, the response lands, the note reads; the third beat ends on the 403
  and the closure strip ("the finding closed only when this replay failed…
  then the refactor reverted the check — reopened, cited to the commit").
  Real buttons (replay / prev / next) + keyboard when the instrument holds
  focus (← → step · R replays), `aria-live` on the transcript, reduced
  motion served statically, the "Illustrative — Meridian is a fictional
  target · recorded evidence, replayed" line riding the instrument. The
  report reader already *showed* evidence; the demo makes it *operable* —
  "evidence you can replay" demonstrated, not asserted.
- **The machine room**: the full `ConsoleApp` (the hero's mock, complete —
  sidebar, findings queue, severity bar, sparkline, CVSS dial, floating
  cards) on its own desk, with the three console links (report / how-it-works
  / status).
- **The live session**: the agenda rows (your target not our deck · one
  finding end to end · what is real today · the questions you came with) and
  the **SessionForm** (`components/demo/session-form.tsx`, new) — the same
  defensive contract as the contact form (honeypot, time-trap, the /api/lead
  route with topic `demo`, honest storage note), compacted to who / where /
  what to look at. Booked with the founder, on a target you choose,
  read-only, scope in writing.

### 2. `/compare` — Four ways to test (`app/compare/page.tsx`)

The reference's "Four ways to test your security", in Harch's own voice:

- **The four ways as spec-sheet panels**: the scheduled pentest / the bug
  bounty / the scanner / the continuous machine — each carrying how it
  works, best at, **where it stops** (ours included, said plainly:
  pre-pilot, delivery planned, no judgment repealed), and four mono spec
  rows (cadence · evidence · the fix loop · cost shape). The fourth panel
  carries the ink frame and the "our way" chip.
- **The matrix**: six questions (cadence, coverage drift, business-logic
  depth, evidence received, the fix loop, cost shape) × four ways, the
  machine column lit on paper-3. A real `<table>` at md+; below md it
  transposes to one card per way with criterion rows — the five-column grid
  cannot fit 390px and the content survives the collapse.
- **The seven questions** (`"Show me one finding, complete."` · `"What did
  you drop?"` · `"Who retests the fix?"` · `"What happens between tests?"` ·
  `"Where was the scope written?"` · `"What does a fixed finding cost?"` ·
  `"What can't you do yet?"`) — our own set, on the night band, "ask them of
  every option, ours included."
- **Where Harch is not the answer yet**: three limits verbatim-consistent
  with /status and /platform/agents. A comparison page that hides its own
  limits is a brochure.

### 3. The wiring (one canon, no drift)

- **Nav**: Platform → "The walkthrough" (2nd item, its own signal-dot
  glyph); Solutions → "Compare the ways". Mega-menu + mobile drawer both
  carry them.
- **Footer**: PLATFORM/ + The walkthrough; SOLUTIONS/ + Compare the ways;
  GET STARTED/ + Book a walkthrough — the reference's "GET STARTED" cluster,
  honestly (no trial, no sign-in — those don't exist yet).
- **Sitemap**: /demo (0.9) + /compare (0.8).
- **llms.txt**: both pages listed; the header line now carries the strategic
  positioning — "an AI-native offensive security company… global from day
  one: offense is universal, and so is the standard of proof" — the same
  statement the about page and the founding letter already make.
- **SITE.description** (metadata): "an AI-native offensive security company,
  built international from day one" — matching the in-page canon, not
  inventing a claim.

## Verification (local dev server, production retest below)

- typecheck clean; `next build` clean — **42/42 static pages**, /demo and
  /compare static.
- Route sweep 200 on 10 routes; **zero console errors** on /demo, /compare
  and / (home regression).
- **ProofReplay interaction, DOM-measured**: all three steps land (200
  control → 200 the proof + note → 403 + closure strip); keyboard ← → and R
  measured mid-flight; buttons ≥44px, focus ring in acid.
- **Lead API**: happy path returns `HR-20261226-U8ZBGH` + honest storage
  note; time-trap rejects `elapsed_ms=100`.
- **No horizontal overflow at 390 or 1440** on both new pages and the home.
- `#book` anchor scrolls to the form (y=4505, form at viewport top).
- **VLM, two rounds**: round 1 on naïve full-page captures flagged "empty
  sections" — adjudicated by DOM measurement as capture artifacts (Reveal at
  opacity:0 never intersects during a stitched full-page capture; every
  section's textContent verified fully populated, heights 691–1338px). Round
  2, captures taken after arming the observers: **4/4 PASS**
  (demo-full · compare-full · demo-mob · compare-mob — `evidence/` and
  `vlm/`).
- The hero CTA "overlap" round-1 claim was measured out: both buttons at
  y=521, header ends at y=65 — no overlap possible.

## The honest record (what this chantier did NOT close)

1. **The vertical solution pages** (the reference's fintech / banks /
   healthcare / HIPAA / SOC-2 / cloud / web-app routes) — Harch answers with
   four *audience* pages today. Building the compliance verticals as real,
   honest pages is its own chantier (proposed: 145).
2. **/integrations as its own route** — deliberately not built:
   /platform/agents already carries the ecosystem story with the honest
   "Planned" status; a logo-grid page would claim what isn't shipped.
3. **Pricing** — not claimed in any currency; the cost *shape* ("scoped
   engagement") is all the site can honestly say pre-pilot.
4. **The bench and the console mocks are illustrative** — every instrument
   carries the Meridian line; nothing here is a measured result.
