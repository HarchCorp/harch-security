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
