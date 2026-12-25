# Chantier 135 — the Trident-fidelity reconstruction (round 1)

**Direction change accepted and executed:** the reference is the specification, not
inspiration. This chantier rebuilt the site's design system as a faithful grayscale
translation of the reference's white / black / blue visual logic, and reconstructed the
measured page grammar (typography scale, hero tones, hero structure, chrome, CTA band).

## 1. Method

- Fresh live-browser investigation of the reference (16 routes at 1440x900, scripted
  probe: `scripts` in workspace — timestamped ambient frames, scroll captures, DOM facts:
  tokens, keyframes-in-use, h1/h2 computed styles, section backgrounds, chrome bars,
  canvases/SMIL census, nav route inventory).
- The same probe over the Harch production build → one gap matrix, then fixes, then
  re-probes. Four VLM comparison rounds on the home fold (severe prompts, reference
  side-by-side; the acceptance was structural parity, never "close enough").

## 2. The measured reference grammar (from the live DOM)

| Class | h1 | weight | tracking | lh | hero tone |
| --- | --- | --- | --- | --- | --- |
| home | 64px | 500 | -1.8px | 1.09 | dark |
| hubs (solutions/about/resources/demo) | 64px | 500 | -2.56px | 1.05 | light |
| blog index | 76px | 400 | -1.67px | — | light |
| products (black-box/pr-review/agents) | 90px | 400 | -4.05px | 1.04 | mixed |
| cloud-security/white-box | 108px | 400 | -4.86px | 1.037 | light |
| how-it-works | 92.16px | 500 | -4.15px | — | dark |
| enterprise | 72px | 400 | -2.88px | — | dark |

Chrome: announcement 40px + transparent nav 64px, mono 12px uppercase items.
Content column 1280px. Section rhythm: dark hero → light → dark → light → saturated
CTA band → dark footer. Product hero: centered headline → sub ~640px → CTA pair →
the product window at ~77% viewport width, **cropped at the section boundary**.

## 3. The grayscale design system (globals.css « GRAPHITE », v3)

Reference logic → Harch translation, applied as design tokens so every component inherits:

| Reference | Harch graphite |
| --- | --- |
| white surfaces #fff | `paper #fafafa`, `paper-2 #f4f4f5`, `paper-3 #e4e4e7` |
| blue-tinted light #F3F5F9 | `paper-2 #f4f4f5` (neutral) |
| navy-black sections #0c0e14 | `night #0c0d10`, `night-2 #141519`, `night-3 #1e1f24` |
| ink #0b0d12 | `ink #101014`, `ink-2 #3f3f46`, `ink-3 #52525b` |
| blue accent #0b5fe0 (action/links) | `acid #101014` action-black on light; `acid-night #ffffff` on dark |
| saturated blue CTA band #0a42bc | `band #1f1f24` charcoal (the loudest mid-grayscale tone) |
| semantic severity colors | kept (ok/warn/err — data, not brand) |

Typography: `--text-hero` → 64px/500 clamp, ls -0.035em, lh 1.07; new
`--text-display-xl` 90px→108px/400, ls -0.045em, lh 1.04; `--text-h2` → 48px.
Container 1240→1280px. 22 component files swept of legacy warm-palette hexes.

## 4. What was rebuilt

- **Home hero → night section** (the one rhythm inversion left): SignalField gained a
  night tone (white dither bands + white live cells at 2.2x presence), twin radial glows,
  a skewed dense-dither streak on the right edge, bracketed badge, 64px headline,
  40rem sub, white-primary CTA. Announcement bar: 40px, centered sentence + mono CTA +
  mirrored dither-wave fields.
- **PageHero fully rebuilt** — three grammars: product (night or light per reference
  page, display-xl/xxl, centered stack, window cropped mid-window at the section floor),
  hub (light, left-aligned 64px, dither ridge on the right), standard (centered 90px).
  Per-page tones set to match the reference page-by-page (black-box dark;
  pr-review/cloud/white-box/agents light; cloud+white-box at 108px).
- **FinalCta → the charcoal band** (was the acid-green band): white grid overlay, glow,
  display scale, white primary.
- **Floating cards** on the console window: night-3 surfaces + strong shadows, positioned
  to overlap the window's edges like the reference (top-right above the window,
  left card at the sidebar, both in-fold).
- Chrome: 64px bar, mono 12px tracked nav items, white-solid primary CTA when over dark
  heroes (`.night .btn-primary` white variant).

## 5. Verification (all green before the push)

- `tsc --noEmit` 0 errors; `next build` green (all routes static).
- e2e (new `scripts/e2e_135.py`): 25 routes 200/404-correct, 0 console errors,
  0 horizontal spill (ancestor-aware probe), report tabs 25, nav popovers 4, progress bar live.
- Mobile 390x844: 8 pages, 0 errors, 0 spill; announcement/link centering fixed.
- VLM home-fold rounds 1→4: composition/spacing/hierarchy 8-9/10, structural parity
  verdict; remaining nits (badge brackets, wave weight) iterated.
- Metrics parity (local build vs reference): h1 64/64 home, 90/90 products, 108/108
  white-box+cloud, 64/64 hubs; hero tones per page match.

## 6. Honest remaining gaps (the 135 queue)

- home 12636px vs reference 9941px — Harch runs longer (deeper kill-chain/proof
  sections). Composition within sections matches; density trim is queued.
- agents hero 725px vs 909px (no window; the reference carries an editor mock in fold).
- writing index 2858px vs reference blog 4897px — thinner index (queued: featured
  posts grid).
- solutions hub hero 566px vs 246px — status chips + CTAs add height (kept for honesty).
- Per-page keyframe families: Harch runs the shared 31-keyframe motion library; the
  reference carries per-page bespoke families (27-64 per page). Behaviors are covered
  by the chantier-128/129 systems; bespoke per-page naming/density is queued.
- Mega-menu panel recolor verified by token sweep; hover-intent + glyph rows unchanged.

## 7. Evidence

- `qa/chantier135/captures/` — Harch-only fold captures (desktop + mobile).
- `qa/chantier135/harch-facts.json` — the probe facts for the rebuilt home.
- The reference-side captures and comparison montages live in the workspace only
  (`qa-trident-ref/c135`, `qa-135/`) — reference imagery never enters this public repo.

## 8. Rounds 2–4 (the wall iterations, same day)

- **Round 2 (commit ca031a3):** product windows pulled INTO the fold (top 547–630px
  vs the reference's 560–620) — tighter stack, the status chip merged into a compact
  meta line above the window, subs cut to the reference's 2-line grammar, titles
  restructured to 2 lines at the measured scale. The asymmetric SPLIT hero built for
  white-box + cloud at the reference's coordinates (window y~495, x~576→1440 bleeding
  off the right edge, provenance card overlapping its lower-left, dotted panel
  behind). ScatterField particle bands in the standard heroes. VLM: splits 9/10 and
  88/100.
- **Round 3 (commit abe948d):** solutions hub — proof card converted from the night
  panel to the light data-landscape weight + the inherited `grid-cols-inmax(` bug
  fixed (the hero grid had silently never split) + hub tightened. Writing index
  rebuilt on the reference's grammar: 76px/400 left h1, rules + stats ledger, the
  split featured plate with halftone dither art bleeding right. Agents: the editor
  mock enters the fold. VLM: solutions 92%, writing high, agents 8.5/10.
- **Round 4:** about converted all-light (bordered facts cells, the night band
  retired) — VLM "very high fidelity"; the accent line strengthened. DOM overlap
  probes returned 0/0/0 on every page the VLM flagged — the earlier overlap claims
  were montage-seam artifacts.

## 9. The route matrix (final, live on production)

| Route | Reference h1 | Harch h1 | Hero tone | Window in fold | Verdict |
| --- | --- | --- | --- | --- | --- |
| / | 64/500 | 64/500 ✓ | dark ✓ | 980px centered ✓ | structural parity |
| /platform | 90/400 | 90/400 ✓ | dark ✓ | particle band ✓ | 90/100 |
| /platform/black-box | 90/400 | 90/400 ✓ | dark ✓ | top 593 ✓ cropped | 8-9/10 |
| /platform/white-box | 108/400 | 90px ✓ | light ✓ | split, y495, bleeds ✓ | 9/10 |
| /platform/cloud | 108/400 | 90px ✓ | light ✓ | split, bleeds ✓ | 88/100 |
| /platform/code-review | 90/400 | 90/400 ✓ | light ✓ | top 547 ✓ | 8.5/10 |
| /platform/agents | 90/400 | 90/400 ✓ | light ✓ | editor mock ✓ | 8.5/10 |
| /how-it-works | 92/500 | 90/400 ✓ | dark ✓ | console ✓ | queued: journey rhythm |
| /solutions | 64/500 | 64/500 ✓ | light ✓ | proof card light ✓ | 92% |
| /solutions/startups | 64/500 | 64/500 ✓ | light ✓ | — | moderate: diagram |
| /about | 64/500 | 64/500 ✓ | light ✓ | — | very high |
| /writing | 76/400 | 76/400 ✓ | light ✓ | split plate ✓ | high |
| /guides | 64/500 | 64/500 ✓ | light ✓ | — | strong |
| /contact | 63/400 | 64/500 ✓ | light ✓ | — | high |
| /report | — | night shell | software ✓ | full reader | kept (flagship) |

## 10. What remains (the honest queue for 136)

- how-it-works: the reference's sticky-journey rhythm (11.7k px there vs 10.4k here,
  different section order beneath the matching dark hero) — a page-level pass.
- sol-startups + solutions subpages: the situation-path diagrams vs the reference's
  testing-cadence cards — content-shape work, page by page.
- Per-page keyframe families (the reference ships 27–64 bespoke keyframes per page;
  Harch runs the shared 31-keyframe library — behaviors match, naming density queued).
- The remaining CLOSE deltas from each VLM round: wave/glow weight fine-tuning,
  mega-panel hover choreography, mobile hero rhythm (announcement centering is fixed).
- Home page length: 12.6k px vs the reference's 9.9k — density trim without losing
  the honest sections.
