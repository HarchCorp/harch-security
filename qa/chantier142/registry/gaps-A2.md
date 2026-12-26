# REGISTRY A2 — Mobile composition gaps (chantier 142)

Agent A2 — mobile visual reconstruction (390×844 + 320×568 touch contexts,
dsf 2; 768×1024 tablet secondary). Reference = https://trident.security,
acceptance = https://harchsecurity.tech. Every claim cites a file under
`qa/chantier142/evidence/A2/`. The central ledger:
`evidence/A2/home-mobile-sections.json` (built by
`scripts/a2_ledger_build.py` from the raw per-viewport ledgers).

**Headline (390×844):** Harch 14512px vs Trident 11834px = **+2678px**.
Decomposition: **+1821px duplicated footer** (defect, A2-01) + **+857px
composition** (hero +461, runs +463, kill-chain +289, notes +158, CTA +54,
chrome +65, minus ways-in −149 and about-band −581 where Harch is leaner).

---

## A2-01 — Homepage `/` — footer rendered TWICE (defect hit during audit)
- **Route+section:** `/` — footer (whole-page tail)
- **Reference evidence:** `a2-tail-probe-390.json` (Trident: ONE body-level
  footer, 1725px @390)
- **Harch evidence:** `a2-footer-dupe.json`,
  `a2-harch-home-390x844-footer-dupe-boundary.png`,
  `a2-harch-home-1440x900-footer-dupe-boundary.png`,
  `a2-harch-home-390x844-sec14.png`
- **Viewport:** 390×844 (reproduced at 1440×900: +1168px there too)
- **Description:** `app/page.tsx:42` renders `<Footer/>` inside
  `div.bg-night` AND `app/layout.tsx:119` renders `<Footer/>` after
  `</main>`. Live DOM holds TWO identical footers (33 links, 229 words,
  1821px each @390 = 3642px stacked; 1168px each at desktop).
- **Why it matters:** +1821px of mobile scroll = 68% of the page's mobile
  excess; users scroll through the same nav twice before page end; also
  inflates the desktop ledger (+1168 of the +573 desktop delta).
- **Severity:** V1 (and route to C-team — correctness domain)
- **Correction:** delete `<Footer />` (and its import) from
  `app/page.tsx` — the layout instance already covers every route; verify
  on production at 390 and 1440 after deploy. Expected docH @390:
  14512 → ~12691.

## A2-02 — Homepage `/` hero — full desktop console mock reflows to 948px
- **Route+section:** `/` — hero
- **Reference evidence:** `a2-trident-home-390x844-ledger.json` (sec00),
  `a2-trident-home-390x844-sec00.png`, `a2-deep-blocks-390.json` sec0
- **Harch evidence:** `a2-harch-home-390x844-ledger.json` (sec00),
  `a2-harch-home-390x844-sec00.png`
- **Viewport:** 390×844 (320×568: hero 1638 vs 894 = +744, worse)
- **Description:** Trident hero @390 = 922px: text col 646 + a **196px
  strip holding a SCALED-DOWN console window** (`origin-top-left`
  transform → a cropped glimpse; the full mock never renders at mobile).
  Harch hero = 1383px: text col 435 + the FULL `ConsoleApp` at
  `w-[calc(100vw-100px)]` = 290px wide reflowing to **948px** (sidebar,
  findings rows 279+271, two report columns stacked to 602, status bar).
- **Why it matters:** biggest single composition excess on the fold — the
  fold is the first mobile impression; a 948px mock pushes the hero's CTA
  two screens away from the page's content rhythm.
- **Severity:** V1
- **Correction:** below lg, replace the full console window with the
  reference's glimpse grammar: a ~200px strip carrying the scaled
  (≈0.35–0.4, `origin-top-left`) window + the two floating evidence
  cards; keep the full mock ≥lg. Target hero @390 ≤ ~950px.

## A2-03 — Homepage `/` runs — all three desktop artifacts stacked
- **Route+section:** `/` — "Harch runs at every step of shipping"
- **Reference evidence:** `a2-trident-home-390x844-sec06.png`,
  `a2-deep-blocks-390.json` sec3 (Trident: h2 76 + diagram SVG 452
  order-first + accordion 594, one text-only open body 172, closed rows 77)
- **Harch evidence:** `a2-harch-home-390x844-sec06.png`,
  `a2-deep-blocks-390.json` sec3 (accordion 613 + pipeline panel 407 =
  SVG 231 + incident strip 92 + Terminal mock 251 + header paragraph 109)
- **Viewport:** 390×844 (768×1024: +341; 320×568: 1957 vs 1379 = +578)
- **Description:** Trident's mobile runs = ONE diagram + compact
  accordion = 1378px (210 nodes, 65 words — visual density). Harch
  stacks the desktop right column under the accordion: 1841px (199 nodes,
  261 words).
- **Why it matters:** the flagship section reads as endless scroll on
  mobile; the reference shows the same content in 25% less height by
  keeping ONE artifact live and compacting the rest.
- **Severity:** V1
- **Correction:** at <lg keep diagram (pipeline SVG) + accordion only;
  move the incident strip and the per-step outcome mock INSIDE the open
  accordion body (swapped per step, as the reference's expanded body
  does); drop the section sub-paragraph below lg (Trident ships no
  paragraph at mobile). Target ≤ ~1400px @390.

## A2-04 — Homepage `/` kill-chain — triple-artifact stacking + word bloat
- **Route+section:** `/` — kill-chain
- **Reference evidence:** `a2-trident-home-390x844-sec04.png`,
  `a2-deep-blocks-390.json` sec2 (header 276 + scaled art 173 + 4 rows ×192)
- **Harch evidence:** `a2-harch-home-390x844-sec04.png`,
  `a2-deep-blocks-390.json` sec2 (header 304 + md:hidden figure strip 424
  + md:hidden stage accordion 401 + finding panel 314)
- **Viewport:** 390×844 (320×568: 1910 vs 1481 = +429)
- **Description:** Harch @390 = 1714px with **406 words** vs Trident
  1425px with 141. Three artifacts stack: figure strip, stage accordion
  (full narrative text per stage), finding panel; reference = scaled art
  + compact stage rows.
- **Why it matters:** mid-page scroll fatigue; the section's story is
  told in words where the reference tells it in composition.
- **Severity:** V2
- **Correction:** fold the finding panel INTO the accordion as the open
  stage's evidence; cut stage texts to the reference's word budget
  (~140 total); scale the figure strip to ~260px. Target ≤ ~1450px.

## A2-05 — Homepage `/` — mobile type ramp: display under-scaled, body over-scaled
- **Route+section:** `/` — all sections (typography system)
- **Reference evidence:** `a2-trident-home-390x844-ramp.json` (body 16px,
  h1 40px/500, h2 32px/600, h3 16px)
- **Harch evidence:** `a2-harch-home-390x844-ramp.json` (body 17px,
  h1 38px/500, h2 28px/500, display-2 clamp min 1.75rem)
- **Viewport:** 390×844
- **Description:** Harch's mobile display sizes run SMALLER than the
  reference (h1 38 vs 40, h2 28 vs 32) while the body runs LARGER (17px
  vs 16px → more wraps → taller paragraphs on every section).
- **Why it matters:** the reference's mobile pages feel MORE typographic
  than Harch's despite being 22% shorter; Harch's larger body inflates
  every text block's height without adding hierarchy.
- **Severity:** V2
- **Correction:** raise `display-1` mobile clamp to ≥40px, `display-2`
  mobile to 32px/600; set body text to 16px below lg. This alone trims
  several wrapped lines per section.

## A2-06 — Homepage `/` about band — density deficit (Harch LEANER than reference)
- **Route+section:** `/` — about/standards band
- **Reference evidence:** `a2-trident-home-390x844-sec10.png`,
  `a2-deep-blocks-390.json` sec5 (trust grid 1055 + paragraph 216 = 1471)
- **Harch evidence:** `a2-harch-home-390x844-sec10.png`,
  `a2-deep-blocks-390.json` sec5 (2 cards 185+188 + paragraph 245 = 890)
- **Viewport:** 390×844 (desktop mirror: 627 vs 796)
- **Description:** inverse gap — Harch's band is 581px SHORTER than the
  reference's; the reference spends mobile height on composed objects
  (333px object image, 209px SVG object block), Harch on a thin card row.
- **Why it matters:** this is where the reference INVESTS the height that
  Harch wastes on stacked text sections — rebalancing restores the
  page's weight distribution (substance at the trust moment, not scroll).
- **Severity:** V2
- **Correction:** rebuild the band on the reference's trust-grid grammar:
  lead card (h2 + text + 333px object) + second object block (SVG) +
  closing paragraph; target ~1400px @390. Budget: +500px here is
  affordable once A2-02/03/04 remove ~1200px.

## A2-07 — Homepage `/` notes — featured evidence mock taller than reference figure
- **Route+section:** `/` — Notes from the lab
- **Reference evidence:** `a2-trident-home-390x844-sec08.png` (featured
  figure 460px)
- **Harch evidence:** `a2-harch-home-390x844-sec08.png` (terminal mock
  595px inside 963px panel)
- **Viewport:** 390×844
- **Description:** +158px total; the mock's 595px vs reference's 460px
  figure accounts for most of it. Grammar otherwise matched (header,
  featured panel, 3-item index).
- **Why it matters:** minor rhythm unevenness in an otherwise matched
  section.
- **Severity:** V3
- **Correction:** cap the notes terminal mock at ~460px @390 (fewer
  lines / max-h with fade).

## A2-08 — Narrow viewport 320×568 — excess compounds to +3807px
- **Route+section:** `/` — whole page
- **Reference evidence:** `a2-trident-home-320x568-ledger.json`
  (docH 11896)
- **Harch evidence:** `a2-harch-home-320x568-ledger.json` (docH 15703)
- **Viewport:** 320×568
- **Description:** the same root causes as A2-02/03/04 amplify at 320:
  hero +744, runs +578, kill +429 (vs +461/+463/+289 at 390). Full-width
  mocks and stacked artifacts reflow even taller per column-inch lost.
- **Why it matters:** the narrow-phone experience is the worst case of
  the mobile excess; fixes must be verified at 320, not only 390.
- **Severity:** V2
- **Correction:** hard max-heights + fades on mocks at ≤360px; re-run the
  320 ledger after A2-02/03/04 land; acceptance ≤ +300px vs reference.

## A2-09 — `/how-it-works` — "Five stations" section 6285px, 1185 words
- **Route+section:** `/how-it-works` — stations section
- **Reference evidence:** `a2-trident-how-it-works-390x844-ledger.json`
  (equivalent "A Trident run, step by step" 5474px, 411 words, 1182
  nodes)
- **Harch evidence:** `a2-harch-how-it-works-390x844-ledger.json`
  (6285px, 1185 words, 473 nodes), `a2-harch-how-it-works-390x844-sec01.png`
- **Viewport:** 390×844
- **Description:** Harch's stations section carries ~2.9× the reference's
  words and ~40% of its nodes — text where the reference composes
  diagrams. Route docH 14214 vs 8255.
- **Why it matters:** the heaviest interior page on mobile; the page
  reads as an article, not as an operating walkthrough.
- **Severity:** V2
- **Correction:** word budget ~450; fold per-station narrative into
  accordion open bodies; let each station's art (mock/diagram) carry the
  station. Target section ≤ ~5500px, route ≤ ~10500px.

## A2-10 — `/about` — 7739px vs reference 4562px (+3177)
- **Route+section:** `/about` — all sections
- **Reference evidence:** `a2-trident-about-390x844-ledger.json`
  (sections 616/772/1110/500)
- **Harch evidence:** `a2-harch-about-390x844-ledger.json` (740/1080/
  1017/523/1440/589/465)
- **Viewport:** 390×844
- **Description:** Harch's about stacks 7 sections with full desktop
  copy; the reference compresses the same page to 5 tighter sections —
  same story shape, less stacked prose.
- **Why it matters:** a marketing "about" that takes 9 screens of thumb
  scroll loses the reader before the principles land.
- **Severity:** V2
- **Correction:** apply the reference's mobile copy-truncation grammar
  (intro + read-more/folded paragraphs) and let the 4-principles grid go
  2-col; target route ≤ ~5500px.

---

## Verified OK (no gap — do not relitigate)
- **Ways-in band grammar:** both sites stack 3 cards (~434/444px, ~340px
  square illustration + title row) — Harch is 149px LEANER @390.
  `a2-{harch,trident}-home-390x844-sec02.png`.
- **Seam grammar:** 160px PixelBand at every section boundary on both
  homepages (7 bands each, all measured in the 390 ledgers) — matched.
- **No horizontal scroll** on any audited route at 390/320/768
  (`hScroll:false` in every ledger JSON).
- **CTA band:** near-parity (522 vs 468, +54). Notes grammar otherwise
  matched. Secondary routes `/writing` (4327 vs 5534) and `/guides`
  (4082 vs 4753) are LEANER than their reference analogues.

## Coverage
- Homepages: both sites × {390×844, 320×568, 768×1024}, three capture
  states each (initial / mid-scroll / fully-revealed) + per-section
  element shots @390.
- Estate @390: Harch `/solutions /platform /how-it-works /writing
  /guides /about /contact /legal/terms`; Trident `/products
  /products/black-box-pentest /products/white-box-pentest
  /how-it-works /blog /resources /about /solutions/enterprise`.
- Instruments: `a2_common.py`, `a2_home_ledger.py`, `a2_deep_probe.py`,
  `a2_tail_probe.py`, `a2_footer_dupe.py`, `a2_routes_mobile.py`,
  `a2_ledger_build.py` (all under `qa/chantier142/scripts/`).
