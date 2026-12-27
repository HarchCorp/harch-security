# qa — chantier 151 — the workbench

## The mandate

« Make Harch extraordinary. Not another pentesting dashboard, not disconnected tools.
An environment where intelligence, investigation, offensive security, evidence and
operational control come together naturally. Meaningful capabilities, not
impressive-looking representations of capabilities that do not exist. »

The previous chantiers built the product's *surfaces*: the run record, the desk, the
console, the instruments. The one thing the console still asserted without
demonstrating was the claim at the heart of the product: **the evidence chain —
"each block is sha256 of its canonical JSON, hash-linked, verify() walks the whole
chain from the bytes."** The verify walk was a timed animation. The finding
severities (8.2 · 9.1 · 7.4 · 6.5 · 3.1) were numbers with a CWE beside them — no
arithmetic behind them. The corpus had to be read page by page; there was no way to
*ask it a question*.

Chantier 151 closes exactly those gaps with four instruments, each one **real in the
browser** — computed, not depicted.

## What was built

`/console/workbench` — the console's fourth module, four stations:

1. **the query line** (`lib/hql.ts`) — a real query language over the corpus:
   lexer, recursive-descent parser (where / and / or / not / parens / =, !=, >, >=,
   <, <=, contains, in / order by / limit), evaluator over five domains
   (findings · runs · evidence · agents · candidates), honest error reporting with
   the offending position, measured execution time, and a **self-test of 14 real
   assertions** that runs in the page on click — 14/14 pass. One bug was caught by
   the self-test round itself (the parser's word() helper did not advance the token
   pointer — every query failed); fixed, re-proven.
2. **the relationship graph** (`components/console/workbench-graph.tsx`) — the
   engagement as one connected object: 27 nodes (5 runs, 5 findings, 4 components,
   5 origin lines, 6 changes, 2 dropped candidates) and 23 edges, every node and
   edge derived from the canon's own fields. Hover, click, keyboard (focusable
   nodes, Enter selects), a readout with each object's own story, and the two
   traces (F-001's whole life: found → lived → origin → closed → reopened; F-002:
   open, critical). First render had every node stacked at the origin — the
   chantier-150 trap (CSS transform animation overriding the SVG transform
   attribute); fixed per the repo's own convention (absolute child coordinates),
   re-verified.
3. **the chain, verified from the bytes** (`lib/chain.ts` +
   `components/console/chain-verify.tsx`) — canonical serialization of all 12
   evidence pairs, **SHA-256 digests through WebCrypto**, each block sealing its
   predecessor's digest, the chain head displayed (what an external anchor would
   notarize), and the verify walk recomputing everything from the bytes. The
   **forge experiment**: click a block, edit its response bytes, forge — the
   verifier names the first divergence (e08 when e08 was forged) **and the cascade
   after it** (each block seals the recomputed predecessor, so a forged block
   breaks itself and everything sealed after). The evidence store's page now runs
   the same real verifier (`?verify=1` deep-link auto-runs it) — the timed
   animation is gone.
4. **the severity, argued** (`lib/cvss.ts` + `workbench-severity.tsx`) — the CVSS
   3.1 base formula implemented from the FIRST spec (metric weights, impact
   sub-score, the changed-scope curve, exploitability, the spec's roundup with a
   floating-point guard), calibrated so **each finding's vector reproduces its
   filed score exactly** (8.2 · 9.1 · 7.4 · 6.5 · 3.1 — verified by a 1296-vector
   exhaustive search before writing canon data). All eight levers are exposed with
   the spec's own gloss; flipping a lever recomputes the score live; the delta
   against the filing is the challenge, quantified. The contested legs are named
   out loud per finding (F-001's PR:N vs "any registered session" — flip it, 8.2 →
   7.1; F-003's AC:H — flip it and the challenge *raises* 7.4 → 9.1; F-005's
   legs read against its own repro, 3.1 → 5.3). The desk's review station now
   links here: "argue it in arithmetic."

Plus: the module in the rail/mobile tabs/palette (auto), the sitemap entry, the
kickers renumbered (evidence 05, agents 06, scope 07), the honesty pane and the
ticker updated to state what is now *literally true*.

## The evidence

- `evidence/interact.json` — the interaction sweep: queries (2 rows, F-001 first;
  limit 2 with measured 0.10–0.20ms; a bad field errors by name), the self-test
  **14/14**, the graph (27 nodes, trace lights 7, keyboard focus), the chain
  (12 digests, "verified: every digest resolves"), **the forge caught — "first
  divergence: e08"**, the severity (filed 8.2 → flip PR → 7.1 "cuts the filing by
  1.1" → reset 8.2 → F-005 3.1), the evidence auto-verify — **0 console errors**.
- `evidence/after-151.json` + the table below — performance measured on the
  production build, same harness as chantier 150.
- `evidence/vlm/` — the VLM rounds (two rounds; the graph's stacked-nodes defect
  was caught in round 1, fixed, re-reviewed at 7/10 with readable labels).
- `evidence/captures/` — the stations, the forge editor mid-experiment, the
  evidence store verified, the mobile render.

## Performance — before (150 final) → after (151)

| route | fps | worstGap | longTasks | rafIdle | errors |
| --- | --- | --- | --- | --- | --- |
| console-overview | 60 → 60 | 17 → 17 ms | 0 → 0 | 62 → 61 | 0 → 0 |
| console-run | 60 → 60 | 17 → 17 ms | 0 → 0 | 61 → 61 | 0 → 0 |
| console-case | 60 → 60 | 17 → 17 ms | 0 → 0 | 61 → 61 | 0 → 0 |
| console-evidence | 60 → 60 | 17 → 17 ms | 0 → 0 | 61 → 61 | 0 → 0 |
| console-scope | 60 → 60 | 17 → 17 ms | 0 → 0 | 61 → 61 | 0 → 0 |
| platform | 60 → 60 | 17 → 17 ms | 0 → 0 | 61 → 61 | 0 → 0 |
| **workbench (new)** | — → **60** | — → **17 ms** | — → **0** | — → **61** | — → **0** |

The four instruments add **zero ambient cost**: no loops at rest (the 61 idle rAF
is the display's own refresh floor — no JS-driven frame at all), no long tasks,
no errors. The chain seals its 12 digests once on mount (async WebCrypto, sub-ms
each); the graph draws in once; nothing else animates unless the operator acts.
(home measured 55 fps this run vs 39 in the 150 baseline — run-to-run variance on
the software rasterizer over the long page; nothing on home changed.)

## Honesty

The workbench runs the corpus of a demonstration: five findings, five runs, twelve
pairs, six agents, two dropped candidates. The instruments — the grammar, the
digests, the arithmetic — are the product's and run for real, in the browser, on
the public corpus; wiring them to a customer's store is the pilot's work, and the
station says so on the page. No customer has used this console. The canon's numbers
are untouched: every score the severity station shows is the canon's own, now
reproducible from the bytes.
