# Chantier 145 — « La preuve au premier écran » (the proof at first screen)

**Date**: 2026-12-27 · **Commits**: `0898557` (feat) + `770a641` (r2 fix), GPG-signed, pushed, Vercel-verified, production-verified.
**Mandate**: take Harch to the next level as a global AI-native offensive security company — no new pages, every change deepening the existing experience: the product more tangible, the AI visibly at work, the proof visible, the site more convincing.

---

## 1. The fresh, critical look (what this chantier diagnosed)

References re-studied this chantier:
- **trident.security** (live fetch) — the working dashboard in the hero (kill-chain status, in-flight pentests), the attack-path card with entry → reach → exact line of code, the Poseidon benchmark table, the "Can Trident break into your app?" close.
- **xbow.com** (live fetch) — "Every finding is a working exploit": the assessment dashboard with active runs and a specific finding, the exploit-path visualization, the loop (XBOW attacks → your team fixes → XBOW verifies), the "every finding traced end to end" list, and the open credibility (HackerOne #1, MSRC, Chrome full-chain).

A VLM panel (art director + security buyer + engineering lead) reviewed 8 slices of the production home page. The diagnosis, verified against the code:

| # | Finding | Verified |
|---|---------|----------|
| 1 | The hero product window read as a passive analytics dashboard — "Good afternoon" greeting (console-app.tsx:252), a trend chart in the prime slot, no agent liveness | real — the #1 gap vs XBOW/Trident |
| 2 | The core claim "proof in every finding" had no evidence artifact on the home page — the case-file lived buried in the runs walk; the replay instrument only on /demo | real |
| 3 | Sections' air read as emptiness; hero subtext orphan ("you can replay.") | real |
| 4 | "CROWING AGENTS" typo, "empty voids" | dismissed — VLM misreads and reveal-animation capture states, not user-facing |

**The decision**: the highest-leverage work was not a new page — it was making the first viewport show **the agent actually working**, and closing the kill-chain story with **the artifact that story lands in**.

## 2. W1 — the living hero console (`components/mocks/console-app.tsx`, hero mode)

- The greeting is gone. The panel header opens on the run itself: **"Run 041 — in flight · kestrel + azim · Meridian — last swept 2h ago"**, a ticking elapsed clock (SSR-stable base 12:04, client-only tick), the `live` chip.
- The prime slot (the passive trend chart in hero mode) became the **run log**: seven phase-tagged lines — `MAP · PROBE · PROBE · PROVE · FILE · CHAIN · RETEST` — all always present, dimmed, lighting up line by line, holding, looping. Reduced motion: every line stays lit; SSR/no-JS reads the full log. The FILE line is the darkest (ink), the cross-tenant read the one red moment. Canon-exact: 214 endpoints, F-001 high 8.2 proof on file, F-002 fix awaited, retest 2m.
- The window's conclusion replaced the cycling typewriter: **"F-001 — proof on file · two sessions · four requests"** + the `evidence · reproducible` chip. The platform console (product routes) keeps the trend chart and the typewriter — nothing changed outside the hero.
- Findings counter, severity bar, coverage chips, fix-first list (with the dropped-candidate honesty row), sidebar, tracker banner: unchanged, canonical.

## 3. W2 — « The finding, filed. » (`components/home/dossier.tsx`, new)

The kill chain told F-001's story in four steps and stopped mid-air. It now closes on the artifact — a paper dossier on the night field, the money shot:

- **The evidence**: both HTTP pairs verbatim from `canon.ts` (session A owner / session B not-the-owner — the red `200 OK` on tenant A's order from tenant B's session *is* the finding), each with its explanatory note, then **"Replay it — one line"**: the curl.
- **The record**: the title, `HIGH · 8.2 / CWE-284 / CAME BACK` chips, the origin box (`src/api/orders.ts:41 · introduced by PR #482`), the custody chain (found run 041 → fixed PR #512 Nov 11 → came back, the refactor → retest today 2m), the verdict line (`stays open` in red) with the `evidence · reproducible` action chip.
- **The proof standard** — the differentiation strip: *"A finding counts when: the exploit worked · two sessions reproduced it · the origin line is named · the fix is one line · the retest says so."*
- **The CTA**: "Replay this proof yourself →" linking to /demo (chantier 144's instrument).
- Illustrative label kept; everything from the Meridian canon — single source of truth, no invention.

## 4. W3 — the polish

Hero subtext rag held (nbsp tail join); the dossier's chips carry explicit paper-side tokens (the `.night` overrides were washing them out — `reproducible` rendered invisible, ink-on-ink: found, fixed); F-001 badge no longer wraps at 390px; the HTTP evidence scrolls instead of breaking mid-key; lit phase labels to full ink; counter breathing room.

## 5. Validation chain

- **Build**: clean, 42 routes, no type errors; local 3100 = production geometry (12062 × 1280, zero horizontal overflow).
- **VLM local rounds**: the console — *"does the window feel like a live autonomous agent run? Yes, convincingly"* (7 phases read back, "a real narrative arc"); the dossier — *"the money chip... unmissable"*, *"the paired structure does the persuading... a buyer reads it and understands BOLA without any prose"*, the curl "converts the artifact from documentation to instrument".
- **Two signed commits pushed**; both Vercel statuses polled to `success`.
- **Production verified at the DOM**: run log = 7 lines, dossier at y=3985, 2 evidence blocks, 2 reproducible chips, 1 /demo CTA, counter "02 across 05 assets" at natural scroll; captures in `evidence/`.
- **The final production VLM verdict** (`vlm/prod-final.json`), as an international security buyer:
  > *"Tangible? Yes. Alive? Yes. Proven? Yes. Would I book a session? Yes. This is the closest thing to 'show me, don't tell me' I've seen on an offensive-security landing page. The CAME BACK custody chain is the single most credible detail on the page — only a system that actually retests daily would catch that. **Score: 9/10 — tangible, alive, proven. Book it.**"*

Defects noted and not acted on this chantier (out of scope or by design): pricing absent (pre-pilot, honesty rules); "Ask the agent" affordance small (pre-existing grammar); the VLM's clipped-counter and "PR #462" reads were capture/OCR artifacts (DOM says PR #482, counter 02).

## 6. What this bought Harch

The home page now answers the three questions the mandate named, in the first two viewports:
1. **What does the AI actually do?** — The window opens on a run in flight: mapping, probing, proving, filing, chaining, retesting — visibly, phase by phase.
2. **Does it demonstrate offensive depth?** — The kill chain's story ends in a filed dossier: the exploit, the evidence pairs, the origin line, the custody chain, the retest verdict.
3. **Why trust it?** — The proof standard says the rules out loud; the dropped candidate and the came-back finding show a system that retests and refuses to over-claim.

No new routes were added. The narrative — promise → ways in → one flaw's story → **the filed record** → the operating loop → the lab → the trust scope → the CTA — is now closed end to end, with the proof at the first screen.
