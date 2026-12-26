---
name: frontend-defect-triage
description: Triage a raw defect flood from multi-agent audits — severity ladder (P0–P3), dedupe across inspectors, artifact-vs-defect adjudication (reveal states, designed overlaps, VLM misreads), P1-first fix ordering, shared-component root causes, and verification-state bookkeeping. Use when hundreds of flags must become a fix plan.
---

# Frontend Defect Triage

Nine inspectors produce a flood of flags — instrument noise, VLM misreads, designed
overlaps, and real defects interleaved. Triage is a distinct discipline from
inspection: it turns the flood into a ranked, verified, fixable list.

## 1. Severity ladder (calibrate before judging)

- **P0** — broken production experience: critical nav/functionality failure, 500s.
- **P1** — major visual defect/overlap/inaccessible content/broken interaction/
  serious layout issue. Content amputated by a clipping container. Horizontal scroll
  on mobile. Dead controls. Text crossing a diagram stroke.
- **P2** — noticeable spacing/typography/alignment/responsiveness/consistency
  defect: duplicate labels, native widgets off-system, near-widow headings, off-token
  contrast in captions, spacing drift across routes.
- **P3** — polish and micro-detail: 6.5px micro-labels, uneven rhythm, optical
  baseline nits.

## 2. Dedupe across inspectors

Key defects by (url, normalized description). The same overlapping sidebar reported
by a geometry agent, a VLM agent and a mobile agent is ONE defect with three
witnesses — keep the best evidence, credit the reporters. Distinguish "same defect,
another viewport" (one entry, both viewports) from "same symptom, other component"
(two entries).

## 3. Adjudication — artifact, design, or defect?

Before anything is fixed, rule on each cluster:

| pattern | ruling | the test |
|---|---|---|
| below-fold text at ~5–10% opacity in section crops | capture artifact | real-scroll probe: reveal reaches opacity 1? |
| sticky header covering content in section crops | artifact unless anchors land obscured | check `scroll-margin-top` |
| floating cards over a product window | designed overlap | reference grammar; fix only bleed-through |
| labels colliding with nodes | verify in DOM | text node exists at all? rect vs rect |
| "2 14" split numbers | verify in DOM | single text node? truncation? CountUp mid-state? |
| VLM text at ≤8px | unreliable | DOM text search settles it |
| dot grid below a card border | check the layer | page-level bg pattern vs card overflow |

Every dismissed cluster is still RECORDED with the ruling — future auditors must see
why it wasn't fixed, or they'll re-litigate it every chantier.

## 4. Fix ordering

P0 → all P1s → P2 systematically → P3 polish. Within a level, prefer
shared-component fixes (one component corrected removes the defect from N routes)
over per-route patches — the highest-leverage defect is the one with the most
victims. Prefer removing the cause (fixed-height crop) over softening the symptom
(fading the crop).

## 5. Verification-state bookkeeping

Every entry carries a state machine:
`OPEN → FIXED-LOCAL → (push+deploy) → VERIFIED-PROD` — or `DISMISSED (ruling)` /
`VERIFIED-DOM (it was a pass, not a defect)`. A defect is only "resolved" after the
production re-inspection. Resolved-rate metrics use this state, never the agent's
claim: `verified = defects VERIFIED-PROD / defects discovered`.

## 6. Registry schema (the durable artifact)

id · url · section · viewport · repro · evidence path · description-with-measurements
· severity · root cause · correction · agent · verification state. Keep one master
`defects.json`; keep per-inspector files as the raw input; regenerate the master,
never hand-edit it.
