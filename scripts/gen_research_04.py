#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_research_04.py — Research subagent Task 4/6 (SYNTHESIS + SPEC ONLY).

Builds /home/z/my-project/research/04_design_system.json:
the complete design-system foundation spec (9 sections + meta) for the
"MAKE HARCH SECURITY UNFORGETTABLE" public marketing website redesign.

Rules honored:
- No fabricated facts/metrics/clients; unknowns -> "TBD-FROM-CLIENT", internal targets -> "ESTIMATE".
- WCAG contrast ratios are COMPUTED programmatically (WCAG 2.x relative-luminance formula)
  and asserted against their requirements before the file is written.
- Font availability + latin-ext (French diacritics) verified live against the
  Google Fonts CSS API (see meta.sources).
"""

import json
import os
import sys
from datetime import datetime, timezone

OUT_PATH = "/home/z/my-project/research/04_design_system.json"

# ---------------------------------------------------------------- WCAG math
def _srgb_lin(c: float) -> float:
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def rel_luminance(hex_str: str) -> float:
    h = hex_str.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _srgb_lin(r) + 0.7152 * _srgb_lin(g) + 0.0722 * _srgb_lin(b)

def contrast_ratio(fg: str, bg: str) -> float:
    la, lb = rel_luminance(fg), rel_luminance(bg)
    hi, lo = max(la, lb), min(la, lb)
    return round((hi + 0.05) / (lo + 0.05), 2)

# ---------------------------------------------------------------- palette
DARK = {
    "bg": "#0A0E14", "surface": "#101620", "surface_raised": "#182231",
    "text_primary": "#EDF2F9", "text_secondary": "#B9C3D2", "text_muted": "#8593A6",
    "border_subtle": "#1D2836", "border_strong": "#2C3A4D",
    "brand_fill": "#2F5FEB", "brand_text": "#7DA2FF", "brand_accent": "#F5B942",
    "success": "#4CC38A", "warning": "#E8A33D", "danger": "#FF7A8A", "info": "#5BBDF0",
}
LIGHT = {
    "bg": "#F5F7FB", "surface": "#FFFFFF", "surface_alt": "#EDF1F7",
    "text_primary": "#131B26", "text_secondary": "#47536B", "text_muted": "#5A6B85",
    "border_subtle": "#E1E7F0", "border_strong": "#C7D2E0",
    "brand_fill": "#1F49C8", "brand_text": "#1F49C8", "brand_accent": "#8A5E09",
    "success": "#0F7B52", "warning": "#96590D", "danger": "#C4273E", "info": "#0F5FA8",
}

AUDIT = [
    # (label, foreground, background, required_minimum, requirement_name)
    ("dark: text-primary on bg", "#EDF2F9", "#0A0E14", 7.0, "AAA body text"),
    ("dark: text-primary on surface", "#EDF2F9", "#101620", 7.0, "AAA body text"),
    ("dark: text-secondary on bg", "#B9C3D2", "#0A0E14", 7.0, "AAA body text"),
    ("dark: text-secondary on surface", "#B9C3D2", "#101620", 7.0, "AAA body text"),
    ("dark: text-muted on bg", "#8593A6", "#0A0E14", 4.5, "AA (meta/captions only)"),
    ("dark: brand link/text on bg", "#7DA2FF", "#0A0E14", 4.5, "AA interactive text"),
    ("dark: white text on brand fill", "#FFFFFF", "#2F5FEB", 4.5, "AA button label"),
    ("dark: brand fill vs bg (UI component)", "#2F5FEB", "#0A0E14", 3.0, "AA non-text UI"),
    ("dark: success on bg", "#4CC38A", "#0A0E14", 4.5, "AA status text"),
    ("dark: warning on bg", "#E8A33D", "#0A0E14", 4.5, "AA status text"),
    ("dark: danger on bg", "#FF7A8A", "#0A0E14", 4.5, "AA status text"),
    ("dark: info on bg", "#5BBDF0", "#0A0E14", 4.5, "AA status text"),
    ("dark: brand-accent on bg", "#F5B942", "#0A0E14", 3.0, "non-text accent"),
    ("light: text-primary on bg", "#131B26", "#F5F7FB", 7.0, "AAA body text"),
    ("light: text-primary on surface", "#131B26", "#FFFFFF", 7.0, "AAA body text"),
    ("light: text-secondary on bg", "#47536B", "#F5F7FB", 7.0, "AAA body text"),
    ("light: text-muted on bg", "#5A6B85", "#F5F7FB", 4.5, "AA (meta/captions only)"),
    ("light: brand link/text on bg", "#1F49C8", "#F5F7FB", 4.5, "AA interactive text"),
    ("light: white text on brand fill", "#FFFFFF", "#1F49C8", 4.5, "AA button label"),
    ("light: success on bg", "#0F7B52", "#F5F7FB", 4.5, "AA status text"),
    ("light: warning on bg", "#96590D", "#F5F7FB", 4.5, "AA status text"),
    ("light: danger on bg", "#C4273E", "#F5F7FB", 4.5, "AA status text"),
    ("light: info on bg", "#0F5FA8", "#F5F7FB", 4.5, "AA status text"),
    ("light: brand-accent on bg", "#8A5E09", "#F5F7FB", 4.5, "AA accent-as-text"),
    ("light: brand fill vs bg (UI component)", "#1F49C8", "#F5F7FB", 3.0, "AA non-text UI"),
]

VIZ_DARK = ["#5B8DEF", "#58C7F2", "#35BFA3", "#E6A23C", "#ED7B4A", "#C97BD0", "#9B7FEE", "#98A5B8"]
VIZ_LIGHT = ["#2753D9", "#0E7FA8", "#0F8A76", "#A96A12", "#C05C2B", "#A34899", "#6A5BD8", "#5A6B85"]

def build_contrast_audit():
    rows = []
    for label, fg, bg, req, req_name in AUDIT:
        ratio = contrast_ratio(fg, bg)
        verdict = "PASS" if ratio >= req else "FAIL"
        if verdict == "FAIL":
            sys.exit(f"CONTRAST ASSERTION FAILED: {label} {fg} on {bg} = {ratio}:1 (required {req}:1)")
        rows.append({
            "pair": label, "foreground": fg, "background": bg,
            "ratio": ratio, "requirement": f"{req}:1 ({req_name})", "verdict": verdict,
        })
    return rows

def build_viz_audit():
    rows = []
    for i, c in enumerate(VIZ_DARK):
        ratio = contrast_ratio(c, DARK["bg"])
        if ratio < 3.0:
            sys.exit(f"DATA-VIZ ASSERTION FAILED (dark): #{i} {c} = {ratio}:1")
        rows.append({"theme": "dark", "index": i, "hex": c, "ratio_on_theme_bg": ratio})
    for i, c in enumerate(VIZ_LIGHT):
        ratio = contrast_ratio(c, LIGHT["bg"])
        if ratio < 3.0:
            sys.exit(f"DATA-VIZ ASSERTION FAILED (light): #{i} {c} = {ratio}:1")
        rows.append({"theme": "light", "index": i, "hex": c, "ratio_on_theme_bg": ratio})
    return rows

# ================================================================= meta
meta = {
    "task_id": "04",
    "researched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "sources": [
        {"name": "IBM Carbon Design System", "url": "https://carbondesignsystem.com/", "why": "Grid, spacing, productive/expressive motion naming, 2x rem scale discipline.", "status": "verified HTTP 200"},
        {"name": "Google Material 3", "url": "https://m3.material.io/", "why": "Color-role semantics (surface tiers, brand/tonal roles), elevation-as-shadow logic.", "status": "HEAD 405 (server disallows HEAD); GET verified via https://m3.material.io/styles (HTTP 200)"},
        {"name": "Apple Human Interface Guidelines", "url": "https://developer.apple.com/design/human-interface-guidelines/", "why": "Typography restraint, motion restraint, accessible interaction patterns.", "status": "verified HTTP 200"},
        {"name": "Vercel Geist", "url": "https://vercel.com/geist/introduction", "why": "Dark-first minimal token discipline, developer-grade legibility scale.", "status": "verified HTTP 200"},
        {"name": "Nordhealth Design System", "url": "https://nordhealth.design/", "why": "Accessibility-first, trust-domain (health tech) token philosophy.", "status": "verified HTTP 200"},
        {"name": "Stripe (brand + docs)", "url": "https://stripe.com/", "why": "Cinematic gradient restraint, documentation table and typography craft.", "status": "verified HTTP 200"},
        {"name": "WCAG 2.2 W3C Recommendation", "url": "https://www.w3.org/TR/WCAG22/", "why": "AA baseline criteria used in the accessibility checklist.", "status": "verified HTTP 200"},
        {"name": "MDN: prefers-reduced-motion", "url": "https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion", "why": "Reduced-motion policy grounding.", "status": "verified HTTP 200"},
        {"name": "Okabe & Ito colorblind-safe palette (Masataka Okabe / CUBE)", "url": "https://jfly.uni-koeln.de/color/", "why": "Colorblind-safe hue-selection principles behind the data-viz palette (principles applied, values re-tuned for our dark canvas; not copied verbatim).", "status": "verified HTTP 200"},
        {"name": "CNIL — Cookies et autres traceurs (French DPA guidance)", "url": "https://www.cnil.fr/fr/cookies-et-autres-traceurs", "why": "Cookie banner per-locale legal direction (equal-weight refusal, prior consent).", "status": "verified HTTP 200 (French page; the English variant of this page was not found)"},
        {"name": "French typography — espace insécable (Wikipedia FR)", "url": "https://fr.wikipedia.org/wiki/Espace_ins%C3%A9cable", "why": "French non-breaking-space and guillemet rules cited in typography.fr_specific_rules.", "status": "verified HTTP 200"},
        {"name": "Core Web Vitals thresholds (web.dev)", "url": "https://web.dev/articles/vitals", "why": "Performance budget anchors referenced by motion.scroll_linked_rules.", "status": "verified HTTP 200"},
        {"name": "Google Fonts specimen: Inter (OFL)", "url": "https://fonts.google.com/specimen/Inter", "why": "Availability + license for recommended body font.", "status": "verified HTTP 200"},
        {"name": "Google Fonts specimen: Sora (OFL)", "url": "https://fonts.google.com/specimen/Sora", "why": "Availability + license for recommended display font.", "status": "verified HTTP 200"},
        {"name": "Google Fonts specimen: IBM Plex Mono (OFL)", "url": "https://fonts.google.com/specimen/IBM+Plex+Mono", "why": "Availability + license for recommended mono accent.", "status": "verified HTTP 200"},
        {"name": "Google Fonts specimen: Space Grotesk (OFL)", "url": "https://fonts.google.com/specimen/Space+Grotesk", "why": "Alternate A display font.", "status": "verified HTTP 200"},
        {"name": "Google Fonts specimen: Manrope (OFL)", "url": "https://fonts.google.com/specimen/Manrope", "why": "Alternate consideration.", "status": "verified HTTP 200"},
        {"name": "Google Fonts specimen: Fraunces (OFL)", "url": "https://fonts.google.com/specimen/Fraunces", "why": "Alternate B display font.", "status": "verified HTTP 200"},
        {"name": "Google Fonts specimen: IBM Plex Sans (OFL)", "url": "https://fonts.google.com/specimen/IBM+Plex+Sans", "why": "Alternate B body font.", "status": "verified HTTP 200"},
        {"name": "Google Fonts CSS API (fonts.googleapis.com/css2)", "url": "https://fonts.googleapis.com/css2", "why": "Live verification that Inter, Sora, IBM Plex Mono, IBM Plex Sans, Space Grotesk, Manrope and Fraunces each ship a latin-ext subset whose unicode-range (U+0100-02BA...) covers oe/OE ligature U+0152-0153, plus a latin subset covering e-accents and guillemets.", "status": "verified HTTP 200 on 2026-11-28 (css2 responses inspected in /tmp)"}
    ],
    "method": "Synthesis for subagent 4 of 6 (design-system foundation), not a final deliverable. Inputs: founder-pinned constraints (16/8/4 geometry; EN/FR URL trees with hreflang; <=200 pages/locale; pre-launch synthetic demo data; forbidden cliches list) cross-checked against public reference systems (IBM Carbon, Material 3, Apple HIG, Vercel Geist, Nordhealth, Stripe) — reference principles are applied, token values are NOT copied verbatim. Font availability, licensing (all SIL Open Font License via Google Fonts) and French-diacritic coverage (latin-ext subset, oe/OE U+0152-0153) were verified live against the Google Fonts CSS API. Every WCAG contrast pair in color.contrast_audit and every data-viz color was computed programmatically in this generator using the WCAG relative-luminance formula and asserted against its requirement before writing the file. No facts about Harch Security (clients, metrics, awards, history) are asserted anywhere; unknowns are marked TBD-FROM-CLIENT and internal engineering targets are marked ESTIMATE."
}

# ================================================================= 1. foundations
foundations = {
    "geometry_pinned": "Founder-pinned 16/8/4 system: 4px base unit — every spacing value is a multiple of 4; section vertical rhythm is a multiple of 8; desktop layout anchor points snap to a 16px grid. All tokens below comply. Implementation rule: no arbitrary spacing values anywhere; code review rejects values outside this scale.",
    "grid": {
        "columns": {"mobile": 4, "tablet": 8, "desktop": 12},
        "content_max_width": 1280,
        "content_max_width_rationale": [
            "1280 = 80 x 16 — sits exactly on the founder's 16px anchor grid (1440 = 90 x 16 also complies).",
            "Security services is a text-forward, trust-forward discipline: a 1280 content frame keeps 6-7 of 12 columns at roughly 576-672px, i.e. a comfortable 64-80 character measure at 16px body size; 1440 widens prose columns past comfortable line length for long-form trust content.",
            "1280 leaves deliberate headroom for full-bleed cinematic imagery: media breaks out of the content frame to viewport edges, making the contrast between controlled prose and cinematic canvas a signature brand gesture — a wider content frame would weaken that contrast.",
            "A 1440 content frame was rejected for prose but is retained as a media canvas (see media_canvas_max)."
        ],
        "media_canvas_max": 1440,
        "media_canvas_note": "Full-bleed cinematic sections (hero, case-study media, stat bands) may extend imagery to viewport edges; 1440 is the maximum centered canvas width for large media blocks on wide screens; text, forms, tables and interactive modules never exceed 1280.",
        "gutters": {"mobile": 16, "tablet": 24, "desktop": 32},
        "margins": {"mobile": 16, "tablet": 24, "desktop": 32, "wide_ge_1440": 48},
        "column_math_desktop": "1280 - (2 x 32 margin) = 1216 content span; 1216 - (11 x 32 gutters) = 864; 864 / 12 = 72px columns.",
        "column_math_tablet": "At 768 viewport: 768 - (2 x 24 margin) = 720; 720 - (7 x 24 gutters) = 552; 552 / 8 = 69px columns.",
        "anchor_rule": "On desktop and wide, every column start and layout anchor snaps to a 16px multiple; breakpoints are the only 1px-ish boundaries (e.g., 1023.98 max-width for tablet), all other geometry is whole-pixel 4/8/16 multiples."
    },
    "spacing_scale": [
        {"token": "4", "px": 4, "usage": "Micro gaps inside components only: icon-to-label, badge internal padding, inline chip spacing. Minimum legal gap; never used between sections or blocks."},
        {"token": "8", "px": 8, "usage": "Compact component internals: tag/badge padding-y, dense list row gaps, small control spacing, mobile element gaps, form hint spacing."},
        {"token": "12", "px": 12, "usage": "Compact card padding (mobile), dense data-table cell padding, form field spacing on mobile. Inside components only — never between sections."},
        {"token": "16", "px": 16, "usage": "Base rhythm unit: mobile card padding, mobile grid gutter, inline group gaps, small control height building block."},
        {"token": "24", "px": 24, "usage": "Standard control grouping: desktop card padding, related-component grouping, tablet gutter, standard button padding-x."},
        {"token": "32", "px": 32, "usage": "Desktop grid gutter, large card padding, major component grouping, CTA band internal padding, anchor-grid step (2 x 16)."},
        {"token": "40", "px": 40, "usage": "Sub-section separation within a section; interactive module shell padding on desktop."},
        {"token": "48", "px": 48, "usage": "Mobile section vertical rhythm (top+bottom); separation between distinct content groups on tablet."},
        {"token": "64", "px": 64, "usage": "Default desktop section vertical rhythm (8 x 8); the standard section-to-section gap."},
        {"token": "80", "px": 80, "usage": "Emphasized section separation (entering/leaving CTA bands, hero exit)."},
        {"token": "96", "px": 96, "usage": "Major band separation: Insights article header/footer breathing, large feature sections."},
        {"token": "128", "px": 128, "usage": "Hero and cinematic statement sections; page top/bottom whitespace for long-form editorial pages."}
    ],
    "spacing_rules": [
        "Only these 12 tokens exist; no 20, 28, 36, 56, or arbitrary values in code (lint-enforced).",
        "Section rhythm (block-level top/bottom spacing) is exclusively 48/64/80/96/128 — always multiples of 8.",
        "4 and 12 are intra-component micro-values only; never between sections or modules.",
        "Component heights snap to 16/24/32/40/48/56/64 (multiples of 8 above 32 to keep 4px parity).",
        "All values are px-based tokens (converted to rem for implementation at 16px root)."
    ],
    "radii": [
        {"token": "4", "usage": "Micro elements: inputs, checkboxes/switch tracks, inline code, small tags, table cell inner corners."},
        {"token": "8", "usage": "Buttons, cards, dropdown panels, nav pills, media thumbnails, accordion headers."},
        {"token": "16", "usage": "Modals, mega-menu panels, hero media frames, large panels and drawers, module result cards."},
        {"token": "full (999px)", "usage": "Pill CTAs, avatars, circular icon buttons, status pills."}
    ],
    "radii_rules": "One radius per element family; nesting steps DOWN by 4-8: a 16-radius panel contains 8-radius cards; an 8-radius card contains 4-radius inputs or full-radius pills. Never mix radii within the same card surface.",
    "breakpoints": [
        {"name": "mobile", "range": "< 768 (max 767.98)", "columns": 4, "gutter": 16, "margin": 16, "notes": "Single-column stacks; modules render a simplified variant; parallax and hover-only affordances disabled."},
        {"name": "tablet", "range": "768-1023", "columns": 8, "gutter": 24, "margin": 24, "notes": "Two-column splits for hero variant B; mega-menu becomes full-width overlay drawer."},
        {"name": "desktop", "range": "1024-1439", "columns": 12, "gutter": 32, "margin": 32, "notes": "Full 12-column layout; 1280 content frame; full mega-menu."},
        {"name": "wide", "range": ">= 1440", "columns": 12, "gutter": 32, "margin": 48, "notes": "Content frame stays 1280 centered; media canvas up to 1440; margins grow to 48, never negative-space padding of content."}
    ],
    "z_index": [
        {"layer": 0, "usage": "Default document flow. Everything starts here; no z declarations in normal content."},
        {"layer": 10, "usage": "Locally raised content within a section: sticky table headers, in-page section rail, hover cards' pseudo-elements."},
        {"layer": 20, "usage": "Global site header (scrolled state), including its blur backdrop."},
        {"layer": 30, "usage": "Header-attached overlays: mega-menu panel, dropdowns, search overlay, language menu — always children of the header."},
        {"layer": 40, "usage": "Blocking layers: modal, side drawer, video lightbox, cookie banner, and their scrim."},
        {"layer": 50, "usage": "Toasts and the skip-to-content link (skip link is also first in DOM focus order)."}
    ],
    "z_index_rules": "Fixed 6-step ladder only — no 999/9999, no intermediate numbers, no z inside page content. Every stacking context must declare which ladder layer it belongs to; toasts sit above modals so error feedback on form-in-modal is visible.",
    "elevation": {
        "scale": [
            {"level": 1, "dark_shadow": "0 2px 8px rgba(3,7,14,0.28)", "dark_border_lift": "1px solid rgba(255,255,255,0.06)", "light_shadow": "0 1px 2px rgba(16,24,40,0.06), 0 1px 3px rgba(16,24,40,0.10)", "usage": "Resting state: cards at rest, table rows, inline panels."},
            {"level": 2, "dark_shadow": "0 12px 32px -8px rgba(3,7,14,0.55)", "dark_border_lift": "1px solid rgba(255,255,255,0.10)", "light_shadow": "0 16px 48px -12px rgba(16,24,40,0.18)", "usage": "Raised state: hover-lifted cards, dropdown/mega-menu panels, modals, floating module summaries."}
        ],
        "rules": [
            "Two-step shadow scale only; elevation is animated with the standard motion duration, never faster than 250ms.",
            "Single light source: top-down; shadow offsets and blur follow it (all shadows cast downward).",
            "Dark theme prefers border-lift (luminance) over shadows — shadows disappear on near-black backgrounds, so level-1 on dark is primarily a 1px lighter border, optionally plus a soft shadow.",
            "Elevation (shadow) and z-index (stacking) are independent axes: a modal is z-40 AND elevation-2; a sticky table header is z-10 with no shadow."
        ]
    }
}

# ================================================================= 2. typography
typography = {
    "recommended_pairing": {
        "primary": {"family": "Sora", "role": "Display and headings (h1-h6, display)", "weights": [400, 600, 700], "rationale": "Geometric, technically precise but human; wide apertures and generous diacritic clearance keep long cinematic headlines legible. Distinctive vs. the default 'Inter everywhere' SaaS look, which matters for an unforgettable brand."},
        "secondary": {"family": "Inter", "role": "Body, UI, forms, tables, captions", "weights": [400, 500, 600], "features": "full italic set; tabular numerals (font-feature-settings 'tnum') for data tables and module readouts", "rationale": "Best-in-class screen legibility at 12-16px, tall x-height, superb diacritic positioning (critical for French), complete italic coverage for editorial/legal copy."},
        "mono_accent": {"family": "IBM Plex Mono", "role": "Eyebrow labels, data readouts, metrics, chart annotations, module result screens", "weights": [400, 500], "rationale": "Editorial-grade monospace that reads 'instrument panel', deliberately NOT a green-on-black terminal aesthetic; keeps the data voice trustworthy without the hacker cliche."},
        "licensing": "All three are SIL Open Font License via Google Fonts — free for commercial use, self-hostable, no license cost. Specimen pages cited in meta.sources.",
        "fr_coverage": "Verified live against the Google Fonts CSS API (2026-11-28): all three families ship a latin-ext subset whose unicode-range U+0100-02BA covers oe/OE (U+0152-0153), and a latin subset covering e-grave/e-acute/c-cedilla and guillemets («» U+00AB/00BB). Full French diacritic support confirmed for e.g. « É ça œuvre ».",
        "known_constraints": "Sora has no italic styles (used for headings only — acceptable); load latin + latin-ext subsets only to keep payload small; font-display: swap with metric-compatible fallbacks."
    },
    "alternates": [
        {"label": "Alternate A", "primary": "Space Grotesk", "secondary": "Inter", "mono_accent": "IBM Plex Mono", "tradeoff": "Quirkier, more 'engineering studio' display voice; strong tech-forward energy, slightly less institutional gravitas. Choose if the founder wants visibly louder typography."},
        {"label": "Alternate B", "primary": "Fraunces (optical sizes, soft settings)", "secondary": "IBM Plex Sans", "mono_accent": "IBM Plex Mono", "tradeoff": "Editorial serif gravitas — reads like a trust institution / private-bank register; the biggest brand-voice swing. IBM Plex Sans body is highly credible but less contemporary than Inter."}
    ],
    "fallback_stacks": {
        "display": "Sora, Inter, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif",
        "body": "Inter, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif",
        "mono": "'IBM Plex Mono', ui-monospace, 'SF Mono', 'Cascadia Mono', 'Roboto Mono', monospace"
    },
    "type_scale": [
        {"token": "display", "px": 72, "min_px_mobile": 48, "font": "Sora", "weight": 700, "line_height_px": 80, "line_height": 1.11, "tracking_em": -0.02, "usage": "Home hero statement, one per page max."},
        {"token": "display-s", "px": 64, "min_px_mobile": 40, "font": "Sora", "weight": 700, "line_height_px": 72, "line_height": 1.13, "tracking_em": -0.02, "usage": "Section openers on Home/Tools landing."},
        {"token": "h1", "px": 56, "min_px_mobile": 40, "font": "Sora", "weight": 700, "line_height_px": 64, "line_height": 1.14, "tracking_em": -0.02, "usage": "Page titles (Services, Industries, Insights articles)."},
        {"token": "h2", "px": 40, "min_px_mobile": 32, "font": "Sora", "weight": 700, "line_height_px": 48, "line_height": 1.2, "tracking_em": -0.015, "usage": "Major section headings."},
        {"token": "h3", "px": 32, "min_px_mobile": 28, "font": "Sora", "weight": 600, "line_height_px": 40, "line_height": 1.25, "tracking_em": -0.015, "usage": "Sub-section headings, module result titles."},
        {"token": "h4", "px": 28, "min_px_mobile": 24, "font": "Sora", "weight": 600, "line_height_px": 36, "line_height": 1.29, "tracking_em": -0.01, "usage": "Card group headings, accordion section titles."},
        {"token": "h5", "px": 24, "min_px_mobile": 20, "font": "Sora", "weight": 600, "line_height_px": 32, "line_height": 1.33, "tracking_em": -0.01, "usage": "Component-level headings, form group titles."},
        {"token": "h6", "px": 20, "min_px_mobile": 20, "font": "Sora", "weight": 600, "line_height_px": 28, "line_height": 1.4, "tracking_em": 0, "usage": "Small headings, table titles."},
        {"token": "lead", "px": 18, "min_px_mobile": 18, "font": "Inter", "weight": 400, "line_height_px": 28, "line_height": 1.56, "tracking_em": 0, "usage": "Intro paragraphs under headings."},
        {"token": "body", "px": 16, "min_px_mobile": 16, "font": "Inter", "weight": 400, "line_height_px": 26, "line_height": 1.63, "tracking_em": 0, "usage": "Default body (AAA contrast pairs guaranteed)."},
        {"token": "body-s", "px": 14, "min_px_mobile": 14, "font": "Inter", "weight": 400, "line_height_px": 20, "line_height": 1.43, "tracking_em": 0, "usage": "Dense UI text, table cells, secondary UI."},
        {"token": "caption", "px": 12, "min_px_mobile": 12, "font": "Inter", "weight": 400, "line_height_px": 18, "line_height": 1.5, "tracking_em": 0.01, "usage": "Footnotes, legal, timestamps, image credits (min 12px — never smaller)."},
        {"token": "eyebrow", "px": 12, "min_px_mobile": 12, "font": "IBM Plex Mono", "weight": 500, "line_height_px": 16, "line_height": 1.33, "tracking_em": 0.08, "transform": "uppercase", "usage": "Section kicker labels above headings; mono instrument voice."},
        {"token": "data-mono", "px": 16, "min_px_mobile": 14, "font": "IBM Plex Mono", "weight": 400, "line_height_px": 24, "line_height": 1.5, "tracking_em": 0, "features": "tabular figures", "usage": "Module readouts, stat values, code-ish annotations (no terminal green)."}
    ],
    "responsive_rules": [
        "Fluid sizes via clamp(px_min, vw-scale, px_max) between mobile minimum and desktop size for display, h1, h2, h3 only; body and small sizes are fixed.",
        "Line lengths: prose columns target 64-80 characters (EN) / 60-75 characters (FR, words run longer).",
        "Minimum rendered size anywhere on site is 12px; interactive module labels may use 14px mono; never below 12px.",
        "Headings never orphan: heading + at least 2 lines of following paragraph kept together (break-inside: avoid)."
    ],
    "fr_specific_rules": {
        "accented_caps_tracking": "French uppercase headings gain +0.01em extra letter-spacing vs the EN token so stacked accented capitals (É À Ç Ô) do not collide — e.g., display FR tracking -0.01em where EN is -0.02em.",
        "line_height": "FR body may add +4px leading when copy is accent-dense (recommendation per page, not automatic).",
        "nbsp_rules": "Apply French typographic convention: non-breaking space U+00A0 before colon and semicolon and before closing guillemet; narrow no-break space U+202F before exclamation/question marks and inside guillemets (e.g. « démonstration »). CMS/render pipeline must preserve U+202F (it is not stripped as whitespace). Cited in meta.sources (French typographic reference).",
        "guillemets_and_quotes": "FR quotes use « text » with inner non-breaking spaces; apostrophe is U+2019 in both locales; EN uses curly quotes; never straight ASCII quotes in rendered copy.",
        "hyphenation": "CSS hyphens: auto only when html lang=\"fr\" is set (different dictionary); never hyphenate uppercase words or words in headings; disable hyphenation in headings entirely.",
        "numerals_and_units": "NBSP between numeral and unit or currency symbol; FR uses comma decimal separator — format numbers per locale, never hard-code one format in shared components.",
        "subset_loading": "Load latin + latin-ext subsets for all three families; diacritic coverage verified via Google Fonts CSS API (see recommended_pairing.fr_coverage).",
        "lang_attribute": "html lang=\"fr\" on the FR tree drives screen-reader pronunciation, hyphenation engine and browser font shaping."
    }
}

# ================================================================= 3. color
color = {
    "direction": "Dark-first cinematic. The base is a deep blue-slate 'night' (never pure black, never green-tinted hacker dark), lit by a single restrained brand hue plus warm signal accents — the palette reads 'night-watch operations room', not 'dark web'. A fully specified light 'day' theme serves readability-forward pages (Insights long-form, Legal). The neon cyber-green cliché is explicitly rejected.",
    "brand_hue_candidates": [
        {"id": "cobalt-ultramarine", "name": "Cobalt Ultramarine on blue-slate night", "description": "A saturated-but-calm cobalt/indigo lane sitting on deep blue-slate neutrals; aerospace-precision register. Differentiates from both the cyber-green cliche and default SaaS blue through the depth and temperature of the surrounding neutrals, not the hue alone."},
        {"id": "signal-amber-graphite", "name": "Signal Amber on graphite", "description": "Near-black warm graphite base with ember-amber as the single signal hue; filmic, warm, high-contrast. The boldest swing — most cinematic, most human, least 'security industry'."},
        {"id": "iridium-teal", "name": "Iridium Teal on cool steel", "description": "Cool desaturated steel neutrals with one bright teal accent; 'instrument panel' calm. Most conservative candidate and the hardest to distinguish from generic security-blue competitors."}
    ],
    "default_assumption": "All concrete values below are wired to candidate 1 (cobalt) with amber as the secondary signal — a working default for design development, NOT a final decision. Final hue selection is TBD-FROM-CLIENT (founder validation session).",
    "themes": {
        "dark": {
            "role_notes": "Default theme. Deep blue-slate night.",
            "bg": {"value": DARK["bg"], "usage": "Page canvas, hero night field."},
            "surface": {"value": DARK["surface"], "usage": "Cards, panels, table backgrounds."},
            "surface_raised": {"value": DARK["surface_raised"], "usage": "Hover/raised surfaces, dropdown panels, modal interiors."},
            "text_primary": {"value": DARK["text_primary"], "usage": "Headings and body (AAA on bg and surface)."},
            "text_secondary": {"value": DARK["text_secondary"], "usage": "Secondary prose, descriptions (AAA)."},
            "text_muted": {"value": DARK["text_muted"], "usage": "Meta, captions, timestamps (AA — not for body copy)."},
            "border_subtle": {"value": DARK["border_subtle"], "usage": "Hairline dividers, card outlines."},
            "border_strong": {"value": DARK["border_strong"], "usage": "Input borders, table rules, emphasized frames."},
            "brand_fill": {"value": DARK["brand_fill"], "usage": "Primary CTA fills, chart primary, active states (white text on it passes AA)."},
            "brand_text": {"value": DARK["brand_text"], "usage": "Links and brand text on dark (AA, exceeds AAA threshold)."},
            "brand_accent": {"value": DARK["brand_accent"], "usage": "Warm signal: highlight marks, eyebrow rules, gradient warmth; decorative lane only."},
            "success": {"value": DARK["success"], "usage": "Positive status/checks."},
            "warning": {"value": DARK["warning"], "usage": "Caution status (always paired with icon + label)."},
            "danger": {"value": DARK["danger"], "usage": "Error/destructive status."},
            "info": {"value": DARK["info"], "usage": "Neutral informational status."}
        },
        "light": {
            "role_notes": "Second-class theme for readability-forward contexts (Insights articles, Legal) and print stylesheets.",
            "bg": {"value": LIGHT["bg"], "usage": "Page canvas (cool paper)."},
            "surface": {"value": LIGHT["surface"], "usage": "Cards, quote panels, forms."},
            "surface_alt": {"value": LIGHT["surface_alt"], "usage": "Zebra rows, inset wells, code blocks."},
            "text_primary": {"value": LIGHT["text_primary"], "usage": "Headings and body (AAA)."},
            "text_secondary": {"value": LIGHT["text_secondary"], "usage": "Secondary prose (AAA)."},
            "text_muted": {"value": LIGHT["text_muted"], "usage": "Meta, captions (AA — not for body)."},
            "border_subtle": {"value": LIGHT["border_subtle"], "usage": "Hairlines, dividers."},
            "border_strong": {"value": LIGHT["border_strong"], "usage": "Input borders, table rules."},
            "brand_fill": {"value": LIGHT["brand_fill"], "usage": "CTA fills (white text on it passes AA); also link color on light."},
            "brand_text": {"value": LIGHT["brand_text"], "usage": "Links and brand text on light (AA)."},
            "brand_accent": {"value": LIGHT["brand_accent"], "usage": "Warm signal on light (darkened amber for contrast)."},
            "success": {"value": LIGHT["success"], "usage": "Positive status."},
            "warning": {"value": LIGHT["warning"], "usage": "Caution status."},
            "danger": {"value": LIGHT["danger"], "usage": "Error/destructive status."},
            "info": {"value": LIGHT["info"], "usage": "Informational status."}
        }
    },
    "usage_lanes": [
        "Interaction color (brand) = affordance: links, focus, primary CTA, active nav. Never decorative.",
        "Status colors (success/warning/danger/info) = semantic only, always paired with icon + text label, never color alone.",
        "Brand-accent (warm amber family) = decorative flourish and gradient warmth only — never for status, never for error/success.",
        "Amber appears in accent, warning and data-viz gold lanes by design; the lanes are kept separate by usage context and pairing (warning always has an icon + label).",
        "No neon, no saturated cyber-green anywhere; greens allowed only in the success status lane and data-viz teal/green series."
    ],
    "contrast_audit": build_contrast_audit(),
    "contrast_audit_note": "All ratios computed programmatically with the WCAG relative-luminance formula inside gen_research_04.py and asserted against requirements before this file was written (a failing pair aborts generation). Body text pairs (text-primary/secondary) meet AAA (>=7:1); interactive and status text meets AA (>=4.5:1); UI components meet non-text AA (>=3:1).",
    "data_viz": {
        "derivation": "8 hues selected for categorical distinction, modeled on the Okabe-Ito colorblind-safe principle set (cite in meta.sources), re-tuned in lightness for our dark and light canvases; values are original, not copied.",
        "dark_set": [
            {"name": "cobalt", "hex": "#5B8DEF"}, {"name": "cyan", "hex": "#58C7F2"},
            {"name": "teal", "hex": "#35BFA3"}, {"name": "gold", "hex": "#E6A23C"},
            {"name": "orange", "hex": "#ED7B4A"}, {"name": "magenta", "hex": "#C97BD0"},
            {"name": "violet", "hex": "#9B7FEE"}, {"name": "slate", "hex": "#98A5B8"}
        ],
        "light_set": [
            {"name": "cobalt", "hex": "#2753D9"}, {"name": "cyan", "hex": "#0E7FA8"},
            {"name": "teal", "hex": "#0F8A76"}, {"name": "gold", "hex": "#A96A12"},
            {"name": "orange", "hex": "#C05C2B"}, {"name": "magenta", "hex": "#A34899"},
            {"name": "violet", "hex": "#6A5BD8"}, {"name": "slate", "hex": "#5A6B85"}
        ],
        "contrast_audit": build_viz_audit(),
        "rules": [
            "Never encode meaning by hue alone: every series is also directly labeled and gets a distinct shape/marker (dot, square, triangle...).",
            "Max 8 categories per chart; beyond that, group into 'Other' with slate.",
            "Do not use adjacent hues that collide under common color-vision deficiency (violet/magenta, cyan/teal) in the SAME chart without direct labels.",
            "Sequential data uses lightness ramp of a single hue (cobalt), not the categorical set.",
            "All colors verified >=3:1 against their theme background (see contrast_audit) — non-text contrast for chart strokes."
        ]
    },
    "gradient_rules": {
        "approved_gradients": [
            {"name": "hero-scrim", "spec": "linear-gradient(180deg, transparent 0%, rgba(bg,0.85) 100%)", "usage": "Text-legibility scrim on the bottom 40-55% of cinematic imagery; max opacity 0.85."},
            {"name": "brand-depth-wash", "spec": "linear-gradient(135deg, #2F5FEB 0%, #1B3FA6 100%) (dark) / #1F49C8 -> #16357F (light)", "usage": "Small surfaces only: icon chips, CTA hover fill, module result badges — never large backgrounds."},
            {"name": "atmospheric-night", "spec": "radial-gradient at 20% 0%, rgba(47,95,235,0.10) 0%, transparent 60%) over bg", "usage": "Subtle depth behind hero and section openers; barely perceptible ambient light, not a 'glow'."}
        ],
        "constraints": [
            "Subtle, cinematic depth only: hue travel <= 30deg, lightness delta <= 12% for decorative gradients.",
            "No rainbow, no neon, no animated/looping gradients; a one-shot 700ms max entrance fade is allowed and disabled under prefers-reduced-motion.",
            "Never place body text on a gradient without a scrim or solid panel behind the text block.",
            "Gradients never replace solid fills for interactive affordances (buttons stay solid; hover may deepen)."
        ]
    }
}

# ================================================================= 4. motion
motion = {
    "durations": [
        {"token": "dur-micro", "ms": 120, "range": "100-150ms", "usage": "Hover states, focus rings, toggle/check switches, tooltip in/out, chip selection."},
        {"token": "dur-standard", "ms": 280, "range": "250-350ms", "usage": "Menus, accordion expand, tabs, modal/drawer enter, page transitions, carousel steps."},
        {"token": "dur-expressive", "ms": 560, "range": "500-700ms", "usage": "Hero reveals, section-level emphasis, module result reveals. Cap: never exceed 700ms for any single animation."}
    ],
    "duration_rules": "Durations are maximums per tier, not defaults — pick the shortest tier that reads clearly. Stagger is 40-80ms per item, capped at 3 items. Entrance animations never delay first content paint (content must be readable before/while animating).",
    "easing_tokens": [
        {"token": "ease-out-productive", "curve": "cubic-bezier(0.2, 0, 0, 1)", "usage": "Default for entrances and state changes — fast start, calm settle."},
        {"token": "ease-in-productive", "curve": "cubic-bezier(0.4, 0, 1, 1)", "usage": "Exits and dismissals — accelerate away."},
        {"token": "ease-expressive", "curve": "cubic-bezier(0.16, 1, 0.3, 1)", "usage": "Hero and section reveals only — long cinematic settle."},
        {"token": "ease-scrub", "curve": "linear", "usage": "Scroll-linked scrubbing (scroll position maps 1:1 to progress)."}
    ],
    "principles": [
        "Motion explains cause and effect: every animation communicates a state change (enter, exit, relocate, transform) — nothing moves 'for decoration' except the hero atmosphere.",
        "Restrained cinematic damping: elements settle like camera moves on fluid heads; no bounce, squash, spin, or playful overshoot anywhere.",
        "Hierarchy: at most ONE primary expressive motion per viewport; supporting elements use micro/standard tiers so the user's eye is never competed for.",
        "Continuity: elements persist across transitions (shared-element morphs for card -> detail; panels expand from their trigger).",
        "Compositor-only: animate transform and opacity exclusively; width/height/top/left/color animations are forbidden (GPU-friendly by construction).",
        "Motion never blocks: content is visible early; skeletons render instantly; no full-screen intro sequences; maximum single animation 700ms.",
        "Reduced-motion parity: prefers-reduced-motion is a first-class mode with full content parity — motion is enhancement, never information."
    ],
    "reduced_motion_policy": {
        "detection": "CSS @media (prefers-reduced-motion: reduce) plus a JS check for canvas/SVG-driven module animations; no site-level opt-in required, OS setting is honored immediately.",
        "disabled": ["All parallax and scroll-scrub", "Autoplay video (poster frame instead)", "Ambient looping animations and atmospheric gradients", "Count-up number animations (final value renders instantly)", "Carousel auto-advance"],
        "kept": "Opacity-only transitions <= 150ms for state feedback (menu open/close, accordion, focus changes) so the interface still communicates state change.",
        "modules": "Every interactive module ships a static/equivalent reduced-motion path: timeline modules become index-based navigation (prev/next buttons), simulators pause timers, chart draws render complete."
    },
    "scroll_linked_rules": {
        "allowed_techniques": [
            "Entrance reveals: opacity 0->1 + translateY 16px on viewport entry, once per element, then unobserved.",
            "Hero parallax: total translateY range <= 32px, media scale <= 1.06, composited layers only.",
            "Sticky section headers: transform-based (no layout thrash).",
            "Progress indicators (reading rail, module steps)."
        ],
        "forbidden": ["Scroll-jacking or hijacked wheel/touch", "Scale > 1.06 on hero media", "Blur filters animated on scroll", "Fixed-position 'pinning' of more than one section per page"],
        "performance_budget": {
            "note": "Internal engineering targets (ESTIMATE) to be validated in the performance QA pass; anchored to published Core Web Vitals thresholds (cite: web.dev/vitals in meta.sources).",
            "targets": ["Max 2 concurrently scrubbed/parallax layers per viewport", "Animation frame budget 8ms scripting", "LCP < 2.5s, CLS = 0 (parallax uses transform-only, never affecting layout), INP < 200ms", "will-change applied only while in viewport and removed after", "All scroll work through IntersectionObserver / CSS scroll-driven animations; no synchronous scroll listeners without rAF"]
        },
        "mobile": "Parallax and scrub effects are disabled below 768px (mobile GPUs and reduced value)."
    },
    "page_transitions": {
        "default": "Crossfade + 12px translateY rise, 280ms, ease-out-productive; via View Transitions API with graceful fallback to instant swap.",
        "list_to_detail": "Shared-element morph (case-study card -> article hero), 500ms, ease-expressive; back navigation mirrors forward timing.",
        "locale_switch": "EN <-> FR is a same-hierarchy page swap: 200-250ms plain crossfade, scroll position preserved, no language-specific flourish (it is a utility action, not a cinematic moment).",
        "rules": ["Reduced-motion: opacity-only <= 150ms or instant", "Never transition over unloaded content — show content, then animate", "Persistent header does not participate in route transitions (only its state changes)"]
    }
}

# ================================================================= 5. components (22)
def C(cid, name, purpose, variants, states, a11y):
    return {"id": cid, "name": name, "purpose": purpose, "variants": variants, "states": states, "a11y": a11y}

components = [
    C("c01", "Header navigation", "Primary wayfinding across the 8 top-level sections with a persistent CTA.",
        ["transparent-over-hero (light text on cinematic night imagery)", "solid-scrolled (blurred backdrop + elevation-1)"],
        ["default", "scrolled", "mega-menu open (header stays solid)", "language menu open"],
        "nav landmark; aria-current=\"page\" on active link; visible focus ring on every link; Enter opens mega-menu trigger, Esc closes overlays and returns focus to the trigger; skip-to-content link precedes header in DOM."),

    C("c02", "Mega-menu", "Deep navigation for Services and Industries trees (2-3 levels) without a wall of links.",
        ["two-column preview (Services: categories + 4 featured links + one case-study teaser)", "three-column (Industries: sectors + insights teaser + CTA card)"],
        ["closed", "open (panel + scrim at z-30)"],
        "Trigger is a button with aria-expanded + aria-controls; arrow-key roving tabindex across panel links; Esc closes and restores focus to trigger; hover-intent on pointer only (200ms delay) — keyboard and touch toggle on click; panel is a navigable region, not focus-trapped."),

    C("c03", "Sticky in-page nav (section rail)", "Orientation on long pages (Services, Tools, Insights articles): section progress and quick jumps.",
        ["left rail with section dots (desktop)", "top chip bar (mobile)", "reading-progress variant for articles"],
        ["active-section highlighted", "hidden while scrolling up (mobile)", "reduced: no progress scrub animation"],
        "complementary landmark with aria-label; aria-current on active section chip; targets >= 24x24px (WCAG 2.5.8); IntersectionObserver sync — never scroll listeners; chips announce current section politely (aria-live=polite, single announcement on change)."),

    C("c04", "Footer", "Site-wide sitemap, locale switch, legal links, contact essentials, and the persistent CTA echo.",
        ["standard 4-column (sitemap / tools / company / contact + newsletter)", "compact 2-column (legal pages)"],
        ["default"],
        "contentinfo landmark; column groups are labelled nav regions; newsletter mini-form has visible label + inline errors; no giant decorative logotype without text alternative; link text is unique within the footer context."),

    C("c05", "Hero (3 variants)", "Page-opening cinematic statement. Exactly one h1 per page.",
        ["A — cinematic establishing shot: full-bleed 21:9 original imagery (or muted ambient video), eyebrow + display headline + single primary CTA + scroll cue",
         "B — split editorial: 7/5 column split, narrative headline + dual CTA left, treated original photography right",
         "C — data-led: headline + live module teaser (e.g., threat timeline preview) or stat strip — used on Tools/Insights landings"],
        ["loaded (imagery ready)", "video-ambient (muted, looped, poster-first)", "reduced-motion (poster only, no ambient loop)"],
        "h1 is the headline; video is decorative (aria-hidden) and never carries information; muted autoplay only, pauses under prefers-reduced-motion; scrim guarantees >=4.5:1 text contrast over imagery; scroll cue is a button (not a link) with keyboard activation; primary CTA target >= 48px."),

    C("c06", "Stat band", "Quantitative proof strip between narrative sections.",
        ["3-up (home)", "4-up", "inline single-stat"],
        ["rest", "count-up on viewport entry (reduced: instant final value)"],
        "PLACEHOLDER POLICY: every number must be either (a) client-provided metric (TBD-FROM-CLIENT — none exist pre-launch) or (b) a cited public research figure with source label and URL, or (c) clearly labeled synthetic demo data. Never an unsourced invented figure. Final value lives in the DOM (count-up is visual only) so screen readers get the number immediately; each stat has an accessible name including unit and source."),

    C("c07", "Logo cloud (verified partners only)", "Third-party proof via partner wordmarks.",
        ["6-up", "10-up", "inline logos-in-context"],
        ["empty (pre-launch placeholder state)"],
        "PLACEHOLDER POLICY: pre-launch, NO logos render without written authorization from each partner (TBD-FROM-CLIENT). Placeholder slots show neutral monogram tiles labeled 'Partner — pending authorization'. Rendered logos: grayscale default, brand-color on hover; alt text is exactly the company name; list semantics (ul); never inside a heading or aria-label that implies endorsement beyond authorization."),

    C("c08", "Service card", "Entry point to a service detail page; the primary Services-grid unit.",
        ["standard (icon + title + 2-line summary + link)", "featured (spans 2 cols, image lead)", "compact list-row"],
        ["rest", "hover (elevation-2 lift 4px + border-lift)", "focus-visible (ring)", "pressed"],
        "single anchor pattern: title is the link, whole card clickable via one <a> with stretched ::after — never nested interactive elements; link text is the service name (no 'read more'); min target 24x24px; heading level follows page context (h3/h4)."),

    C("c09", "Case study card", "Outcome narratives from real engagements.",
        ["standard (image + industry + outcome headline + metric)", "wide-lead (16:9 lead image)", "quote-forward (pull-quote from the client)"],
        ["rest", "hover", "focus-visible"],
        "single-anchor pattern as service card; outcome metrics inside cards obey the same sourcing policy as the stat band (client-verified or TBD-FROM-CLIENT); pre-launch the module ships with structure and 'case studies coming at launch' state (TBD-FROM-CLIENT) — synthetic demo case studies must be labeled 'demo data — illustrative only'."),

    C("c10", "Testimonial (real quotes only)", "Trust through human voices.",
        ["single large (Insights article pull-quote)", "carousel of 3+ (controls, no autoplay)", "wall (About page)"],
        ["quoted", "empty (pre-launch state)"],
        "PLACEHOLDER POLICY: quotes must be real, attributable, and permission-cleared — never invented or paraphrased (TBD-FROM-CLIENT; zero exist pre-launch). Pre-launch state: module hidden or 'client voices at launch' notice. Semantics: blockquote + cite (person, role, company); no image-only attribution; carousel has visible pause/play, aria-roledescription='carousel', never auto-rotates by default; persons are described by role, not appearance."),

    C("c11", "Contact / quote request form", "The primary conversion path: short contact or scoped RFP.",
        ["short contact (name, email, message, consent)", "scoped quote (multi-step: context -> needs -> details, with progress + save)", "embedded mini (footer newsletter)"],
        ["pristine", "filled", "error (field-level + error summary)", "submitting", "success (reference code + next steps)"],
        "every control has a persistent visible label (placeholders are hints only); error summary links to fields; aria-describedby for hints/errors; autocomplete tokens (name, email, org, tel); consent checkbox is unticked by default (GDPR); no redundant-entry across steps (WCAG 3.3.7); submit announces outcome politely; honeypot + server-side re-validation."),

    C("c12", "Accordion", "Long-form detail without wall-of-text (service methodology, FAQ, legal annexes).",
        ["single-open (FAQ)", "multi-open (methodology)", "numbered (process steps)"],
        ["collapsed", "expanded", "busy (lazy-loaded content)"],
        "header is a <button> with aria-expanded + aria-controls; panel is aria-labelledby region; Space/Enter toggles; arrow keys move between triggers; icon rotates with standard duration; heading text remains a heading-styled button (no nested heading inside button)."),

    C("c13", "Tabs", "Parallel content in one frame (service tiers, framework families in the compliance module).",
        ["underline (editorial)", "pill (utility)", "vertical rail (desktop module settings)"],
        ["selected", "unselected", "hover", "focus"],
        "role=tablist/tab/tabpanel; roving tabindex with arrow keys + Home/End; aria-selected; manual activation (Enter/Space) to avoid accidental tab switching while arrowing; each panel labelled by its tab; no auto-activation on focus."),

    C("c14", "Data table", "Comparison matrices, compliance coverage, pricing tiers (if any), benchmark outputs.",
        ["sortable", "sticky-header", "responsive collapse (rows become definition lists on mobile)"],
        ["rest", "sorted-asc / sorted-desc (aria-sort)", "loading (skeleton rows)", "empty"],
        "th with scope; <caption> for every table (visible or programmatically associated); sort controls are buttons inside th announcing via aria-sort + polite live region; row height >= 44px touch; mobile collapse preserves heading-value pairs; tabular numerals enabled."),

    C("c15", "Badge", "Metadata chips: sector, framework, status.",
        ["neutral", "brand", "status (success/warning/danger/info)", "count (pagination, filters)"],
        ["static", "removable (filter chips)"],
        "status meaning is never color-alone: icon + text label always; min height 20px with 12px text; removable chips expose a labeled remove button ('Remove filter: X'); badges are spans (not headings); contrast of badge text on badge fill >= 4.5:1."),

    C("c16", "Breadcrumb", "Orientation in the <=200-page tree.",
        ["standard", "truncated middle ('Home / Services / ... / X')"],
        ["current (aria-current=\"page\", not a link)"],
        "nav aria-label='Breadcrumb'; ordered list; separators aria-hidden; truncation still exposes full path to assistive tech via aria-label on the nav or an overflow disclosure; current item is plain text, never a link."),

    C("c17", "Pagination", "Insights archive and filtered listings.",
        ["numbered (desktop)", "prev/next + current (mobile)", "load-more hybrid for card grids"],
        ["current", "available", "disabled (first/last)"],
        "nav landmark with aria-label='Pagination'; aria-current=\"page\" on the current page; targets >= 24x24; page changes move focus to the top of the result list (or announce politely); load-more preserves scroll and announces added count."),

    C("c18", "Modal / dialog", "Focused tasks: module result exports, video lightbox, cookie preferences detail.",
        ["centered dialog", "side drawer (sr, <= 480px)", "full-screen takeover (mobile forms)"],
        ["open", "closing", "error (in-dialog form)", "loading"],
        "role=dialog, aria-modal, labelled by its heading; focus trap + focus restored to trigger on close; Esc + scrim-click close (dirty-form guard with confirmation); background scroll locked with scrollbar-gutter compensation; never stack modals — open flows in drawers instead."),

    C("c19", "Tooltip", "Inline definitions for compliance and technical jargon.",
        ["hover/focus popup (desktop pointer)", "inline disclosure (touch/mobile — a small 'info' toggle expanding text)"],
        ["rest", "shown", "dismissed"],
        "never the sole source of content — tooltip repeats/summarizes a definition also available in context; triggered by focus AND hover; Esc dismisses and returns focus; delay 150ms in / 100ms out (micro tier); suppressed on touch in favor of the inline disclosure variant; not used for critical actions."),

    C("c20", "CTA band", "Conversion punctuation between sections.",
        ["inline (inside a section, text + button)", "full-width band (solid surface, headline + dual CTA)", "pre-footer final call"],
        ["default", "hover", "focus-visible"],
        "one primary action per band; primary button is a <button>/<a> with unambiguous verb (e.g., 'Talk to us' / FR 'Parlons-en' — final copy TBD-FROM-CLIENT); target >= 48px high; never a text-only CTA; band respects section rhythm tokens."),

    C("c21", "Cookie banner (per-locale legal)", "Consent capture per EU/French law, localized per URL tree.",
        ["bottom bar with two equal-weight buttons (accept / refuse) + 'manage' link", "granular preferences drawer (purposes table with per-purpose toggles)"],
        ["pre-choice (banner)", "chosen (recorded, resurface on expiry)", "manage-open"],
        "LEGAL POLICY: refusal must be as easy as acceptance (equal visual weight — CNIL direction, cite in meta.sources); consent captured BEFORE any non-essential script loads; banner itself fully keyboard-operable and screen-reader announced; choices persist with documented duration (6-13 months guidance — exact term and final copy require counsel review: TBD-FROM-CLIENT); FR tree serves French banner + French legal pages; a link to the localized cookie policy page is mandatory."),

    C("c22", "Language switcher", "EN/FR navigation between the two URL trees.",
        ["header compact (globe icon + 'EN')", "footer full ('English / Français')"],
        ["current-locale (marked)", "available", "page-not-yet-translated (offers EN equivalent + notice)"],
        "shows language names in their own language (never flags); hreflang pairs + x-default maintained in head; switching preserves the equivalent destination page and scroll position; html lang attribute flips with the tree; no auto-redirect on first visit (offer, don't force); announce target language via lang attribute on the link text itself."),
]

# ================================================================= 6. interactive modules (9)
DEMO_LABEL = "demo data — illustrative only"

def M(mid, name, purpose, persona, stage, steps, data, outputs, integration):
    return {
        "id": mid, "name": name, "purpose": purpose, "persona": persona, "journey_stage": stage,
        "interaction_spec": {"steps": steps},
        "data_requirements": data,
        "outputs": outputs,
        "integration_notes": integration,
    }

interactive_modules = [
    M("m1", "Security Risk Self-Assessment",
        "10-question scored quiz across people/process/technology that returns a plain-language risk profile and points to next steps.",
        "Non-technical decision maker (operations director or owner at a mid-size firm).",
        "Problem awareness (top of funnel).",
        ["Intro card: what this is, ~2 minutes, explicit demo-data notice, 'Start'.",
         "10 single/multi-select questions, one per screen, with Back and visible progress (never a wall of inputs).",
         "Instant local scoring (no network).",
         "Result screen: risk band (Guarded / Elevated / High / Critical), 3 tailored recommendations, and a primary CTA to contact.",
         "Optional email field (consent-gated) to receive the summary."],
        {"synthetic": True, "label": DEMO_LABEL, "items": ["question bank (10 questions)", "answer weights", "band thresholds"], "note": "Scoring model is illustrative — not a validated risk instrument; label states this."},
        ["Risk profile card (band + plain-language summary)", "3 recommended actions with links to relevant services", "Shareable summary link (no PII embedded)", "Optional emailed copy (consent-gated)"],
        "Client-side only (pre-launch static site compatible); step-level analytics events; no backend write before consent; result CTA deep-links to the contact form with the profile code prefilled; full FR parity via i18n JSON."),

    M("m2", "Breach Cost Estimator",
        "Translates organization parameters into an indicative cost range to make risk tangible for budget owners.",
        "CFO / budget owner.",
        "Solution evaluation / business case.",
        ["Inputs: sector, region, employee count, records at risk, and 5 maturity toggles (backups, MFA, IR plan, segmentation, training).",
         "Live output as an indicative RANGE with an explicit uncertainty band (never a single dramatic number).",
         "Breakdown chart (direct vs indirect factors) using the data-viz palette.",
         "Comparison view: 'current posture' vs 'with mature controls' delta.",
         "CTA to contact + link to assumptions page."],
        {"synthetic": True, "label": DEMO_LABEL, "items": ["cost factor table", "uncertainty multipliers", "control effectiveness weights"], "note": "Illustrative model, NOT actuarial or benchmark data; every output screen repeats the label; disclaimer 'indicative model — illustrative only, not a financial estimate' is mandatory on all outputs."},
        ["Cost range + uncertainty band", "Breakdown chart", "Current-vs-matured delta", "One-page assumptions list (full transparency)", "Downloadable summary (PDF is a TBD decision — output as print-friendly page)"],
        "Chart renders as accessible SVG with a data-table alternative; swapping in a real benchmark source later is TBD-FROM-CLIENT; analytics events on completion; no PII required."),

    M("m3", "Threat Landscape Timeline",
        "Educational scrub-through of how common threat categories emerged and changed, grounding the brand in expertise without fear-mongering.",
        "Technical evaluator / security-curious reader.",
        "Research and education (mid funnel).",
        ["Horizontal timeline (2015 -> present) with era nodes.",
         "Scrub by drag, slider, wheel, or keyboard arrows (each technique equivalent).",
         "Era node expands to a card: threat categories that rose in that era + the defensive response that emerged.",
         "Filter chips to isolate a category (e.g., identity attacks).",
         "'Then vs now' comparison footer."],
        {"synthetic": True, "label": DEMO_LABEL, "items": ["era entries", "category narratives", "rise/shift annotations"], "note": "If real incident data or public research figures are added later, each must carry a cited source (TBD-FROM-CLIENT); the default build is fully synthetic and labeled."},
        ["Educational timeline read", "Per-era detail cards", "Filtered category view"],
        "DOM/SVG implementation (no canvas, no WebGL); reduced-motion switches scrub to prev/next step buttons; keyboard-equivalent for every scrub gesture; content strings live in locale JSON for FR parity."),

    M("m4", "Service Scope Builder",
        "Configurator that assembles a service engagement shape and hands a structured request to the contact form.",
        "Procurement lead / security manager at a prospect.",
        "Solution configuration (late-mid funnel).",
        ["Select coverage areas (multi-select chips grouped by domain).",
         "Sites/count stepper + operating-hours selector.",
         "Response tier (radio cards with plain-language trade-offs).",
         "Optional add-ons (toggles).",
         "Live scope summary rail updates as you configure.",
         "Review screen -> 'Send this scope' prefills the contact form."],
        {"synthetic": True, "label": DEMO_LABEL, "items": ["service catalog structure (names/areas mirror site IA; final catalog TBD-FROM-CLIENT)", "tier definitions", "add-on list"], "note": "NO pricing anywhere: pricing model is TBD-FROM-CLIENT; output is scope shape only."},
        ["Structured scope summary (grouped, printable)", "Prefilled contact-form payload", "Editable before send"],
        "State in sessionStorage so users can leave/return; passes a structured JSON payload into the contact form; analytics events per configured step; the summary explicitly says 'indicative scope — final scoping with Harch'."),

    M("m5", "Compliance Checklist Generator",
        "Generates a grouped starter checklist across selected frameworks — a genuinely useful artifact that earns trust.",
        "Compliance/IT manager mid-size firm.",
        "Evaluation + utility (mid funnel, nurturing).",
        ["Framework selector (e.g., ISO 27001, NIST CSF 2.0, SOC 2, GDPR/RGPD, PCI DSS — real public frameworks referenced by name).",
         "Organization size + sector context selectors.",
         "Generated grouped checklist (themes -> items) on screen.",
         "Optional email gate to receive the printable version (consent explicit).",
         "Disclaimer + link to relevant Harch services."],
        {"synthetic": True, "label": DEMO_LABEL, "items": ["checklist item bank (synthetic summaries of common themes)", "grouping structure"], "note": "Framework NAMES are real public standards (referenced factually); the checklist CONTENT is a synthetic summary of common themes — labeled 'demo data — illustrative only' and 'not legal advice' on every output."},
        ["On-screen grouped checklist", "Print-friendly version", "Optional emailed copy (consent-gated)"],
        "Mandatory disclaimer: 'synthetic summary — not a substitute for the official standard or legal advice'; download of official framework docs always links to the standards bodies' own sites; i18n complete for FR."),

    M("m6", "Security Maturity Benchmark",
        "12-question self-rating across 5 domains, visualized against an illustrative sector median.",
        "Security manager / CISO.",
        "Assessment (mid-late funnel).",
        ["12 Likert items across 5 domains (governance, detection, response, identity, resilience).",
         "Radar chart of your 5 domain scores.",
         "Overlay: 'illustrative sector median (synthetic)' curve.",
         "Maturity level (1-5) with plain-language description.",
         "Prioritized gap list + suggested services + CTA."],
        {"synthetic": True, "label": DEMO_LABEL, "items": ["question bank", "domain weights", "illustrative sector median values"], "note": "The median is explicitly synthetic; the label appears on the chart itself."},
        ["Radar chart + accessible data table", "Maturity level card", "Prioritized gap list", "Print summary"],
        "Radar is SVG with a table alternative for screen readers; every number labeled illustrative; results CTA deep-links to contact; no backend required."),

    M("m7", "Incident Response Simulator",
        "Branching scenario that lets an executive feel decision pressure and see consequences — the most cinematic module.",
        "Executive sponsor / operations lead.",
        "Validation (late funnel).",
        ["Choose a scenario: ransomware, business email compromise, or insider incident.",
         "Timeline of decision points (T+0h, T+2h...) each with 2-3 realistic options.",
         "Each choice updates state: containment, downtime, reputational meter — all synthetic.",
         "After-action report: time-to-contain, decisions review, what-would-have-helped list.",
         "CTA to the incident-response service page."],
        {"synthetic": True, "label": DEMO_LABEL, "items": ["scenario trees (3)", "branch consequences", "timing figures"], "note": "All timings and outcomes are illustrative narrative devices, not benchmarks; labeled on the after-action screen."},
        ["Branching playthrough", "After-action report (printable)", "Decision-review list"],
        "State saved in sessionStorage; no countdown pressure under reduced-motion (timers pause); keyboard-complete; every consequence panel repeats the demo label once per session; FR parity required at string level."),

    M("m8", "Security ROI Calculator",
        "Simple indicative model linking posture spend to avoided-loss ranges for budget conversations.",
        "CFO / budget committee member.",
        "Business case (late funnel).",
        ["Inputs: current security spend, rough incident frequency estimate (slider with wide ranges), control maturity selection.",
         "Modeled avoided-loss range with all assumptions VISIBLE on the same screen.",
         "Sensitivity slider (adjust the incident-rate assumption and watch the range move).",
         "ROI range + assumptions table.",
         "Export print-friendly one-pager + CTA."],
        {"synthetic": True, "label": DEMO_LABEL, "items": ["loss ranges", "frequency defaults", "maturity factors"], "note": "The model is deliberately transparent and synthetic; disclaimer 'indicative model — illustrative only, not financial advice' is mandatory; no real benchmark data is claimed."},
        ["ROI range with visible assumptions", "Sensitivity view", "Printable one-pager"],
        "All arithmetic client-side; assumption panel is part of the output (transparency is the design); no email required; analytics event on completion."),

    M("m9", "Phishing Red-Flag Trainer",
        "Spot-the-red-flag micro-exercise on synthetic emails — a shareable awareness artifact that showcases the training arm.",
        "All-staff / awareness champion at a prospect.",
        "Post-sale nurture + viral tool (any funnel stage).",
        ["Five synthetic sample emails rendered in a mock client (fictional brands, no real logos).",
         "Click (or keyboard-select) the suspicious regions of the email.",
         "Reveal marks what you found/missed with one-line explanations.",
         "Score card + tips list.",
         "Shareable team mini-report."],
        {"synthetic": True, "label": DEMO_LABEL, "items": ["5 sample emails (fictional senders/brands)", "red-flag regions", "explanations"], "note": "Fictional brand names by design — no real company impersonation without permission (TBD-FROM-CLIENT); labeled demo data on entry and score screens."},
        ["Score card", "Per-email reveal + explanations", "Shareable summary"],
        "Hotspots are keyboard-selectable list items (never mouse-only clicking); reduced-motion has no effect on logic; fully client-side; strong candidate for organic sharing — Open Graph tags pre-rendered per locale."),
]

# ================================================================= 7. imagery
imagery = {
    "art_direction": {
        "concept": "Cinematic, original, controlled. The world of Harch Security at night: real people in real work contexts (SOC operators, on-site officers, briefings, walk-throughs) photographed like a film — single dominant light source, deep shadow, restrained palette that harmonizes with the blue-slate brand base. Warm practical lights against cool night fields become the visual signature.",
        "principles": [
            "Original photography only; commissioned shoots with releases (TBD-FROM-CLIENT for scheduling/budget).",
            "Controlled palette: cool blue-slate environment tones with warm skin tones preserved; one dominant light source per frame.",
            "Macro/detail shots (a hand on a keyboard, a door sensor, a notebook, server cabling) as texture punctuation between human scenes.",
            "Real people doing real work — diverse professionals mid-task, never posed-at-camera stock smiling, never actors-as-hackers.",
            "Wide establishing shots for cinematic section bands; 21:9 crops reserved for hero statements.",
            "No illustrations or 3D renders as primary imagery (reserved for diagrams/data-viz)."
        ]
    },
    "forbidden_cliches": [
        "Hooded/anonymous hacker figures in shadow",
        "Green code rain / binary rain / Matrix-style screens",
        "Padlock, chain or 'locked door' stock photos as security metaphor",
        "Dark-web browser aesthetics (tor, onion, glitchy red screens)",
        "'ACCESS DENIED' / skull-and-crossbones / cyber-warrior graphics",
        "Glowing blue server-room aisle stock footage",
        "World map with red attack dots / ping lines",
        "People in suits touching holographic floating interfaces",
        "Binary/1-0 wallpaper textures behind headings",
        "Scared-person-at-laptop-shocked-face stock drama"
    ],
    "photography_specs": {
        "capture": "Full-frame; people at 50/85mm equivalents at f/2.0-2.8 (intimate depth); environments/establishing at 24-35mm at f/4-8; macro details at dedicated close-focus; single dominant practical or added source direction; mixed color temperature graded toward cool ambience in post.",
        "deliverables": "RAW + high-bit JPEG selects; hero candidates at >= 2560px wide (21:9 and 16:9 crops from same frame); portrait-orientation selects for split hero variant B.",
        "export_budget": "Web hero export <= 350KB at 2560w, standard images <= 200KB, AVIF/WebP first with JPEG fallback (ESTIMATE targets, validated in perf QA); EXIF stripped; people shots require signed model releases, client-site shots require property releases (TBD-FROM-CLIENT).",
        "grain": "Subtle film grain allowed as unifying treatment (single grain value site-wide) — it is atmosphere, not an effect."
    },
    "treatment_rules": [
        "Primary imagery: natural cinematic grade (cool-neutral shadows, preserved skin tones); no brand-hue tint on faces or people.",
        "Secondary/contextual imagery (module backdrops, sidebars): duotone cobalt/slate treatment allowed at 60-80% strength.",
        "Text zones over imagery always get the hero-scrim gradient (bottom-up, max 0.85 alpha) — headline contrast >= 4.5:1 verified per image, not assumed.",
        "Vignette <= 20% strength if used at all; never heavier.",
        "No filter or overlay may introduce the forbidden cliches' aesthetics (glitch, scanlines, code overlays).",
        "All treatments disabled/swapped to flat grades when they push contrast below AA on any overlaid text."
    ],
    "alt_text_policy": {
        "rules": [
            "Alt text describes what the image communicates in context, not mood poetry; <= ~140 characters target.",
            "Never begin alt text with 'image of' / 'photo of'.",
            "Decorative images (pure atmosphere) get empty alt + aria-hidden.",
            "Text visible inside an image is transcribed in the alt (or better: moved out of the image entirely).",
            "People are described by role and action, not assumptions about identity or appearance.",
            "FR alt text is authored in French for the FR tree (localized, not machine-literal); both locales ship the same image set.",
            "Alt text is never keyword-stuffed (SEO lives in captions/long descriptions, not alt)."
        ]
    }
}

# ================================================================= 8. iconography
iconography = {
    "grid": "24x24px artboard; pictorial area 20x20 centered; 2px padding minimum to edges; optical corrections allowed within +/- 1px.",
    "stroke": "2px stroke at 24px base, scaled proportionally (1.5px at 16px, 3px at 48px); stroke ends: round caps, round joins; corner radius 4px on rectilinear forms (matching the radius token scale).",
    "corner_radius": 4,
    "style": "Geometric line icons with 4px corners — the same geometry language as the 16/8/4 layout system; counters and internal gaps >= 2px so forms stay open at 16px.",
    "do_dont_pairs": [
        {"do": "Use the 2px-stroke geometric set with 4px corners, consistent caps/joins, and >= 2px internal gaps.", "dont": "Mix stroked and filled icon styles, or mix this set with third-party icon libraries."},
        {"do": "Keep details >= 2px and let counters stay open (e.g., a shield outline with a clear center).", "dont": "Use 1px hairline interior details that collapse or alias at 16px rendering."},
        {"do": "Draw metaphors from physical security operations: perimeter, checkpoint, patrol route, dossier, badge, sensor, watchtower.", "dont": "Use hacker-cliche metaphors: bug-as-virus, matrix glyphs, skulls, hooded figures — these collide with the brand's forbidden imagery list."}
    ],
    "exports": "SVG sprite (currentColor stroke) as source of truth; PNG fallbacks @1x/@2x only where SVG is unavailable; sizes 16/20/24/32/48; icons inherit text color except status icons which pair with semantic tokens."
}

# ================================================================= 9. accessibility
accessibility = {
    "baseline": "WCAG 2.2 Level AA is the minimum baseline for every page in both locales; AAA (>= 7:1) is required for body-text pairs (achieved — see color.contrast_audit).",
    "checklist": {
        "contrast": [
            "Body text (text-primary/secondary on bg/surface) meets AAA >= 7:1 — verified programmatically (color.contrast_audit).",
            "Interactive/status text >= 4.5:1; large text and UI components (icons, chart strokes, focus rings) >= 3:1.",
            "Text over imagery always sits on a scrim; contrast verified per image, never assumed."
        ],
        "focus_visible": [
            "Every interactive element shows a visible focus indicator (2px brand ring + 2px offset; 3:1 contrast).",
            "Focus is never obscured (WCAG 2.4.11): sticky headers and cookie banners leave focused elements reachable/visible.",
            "No outline: none anywhere; focus order follows DOM order (2.4.3)."
        ],
        "keyboard": [
            "Every function is keyboard-operable: nav, mega-menu, tabs, tables, modals, ALL 9 interactive modules.",
            "No keyboard traps; Esc closes overlays and restores focus.",
            "Skip-to-content link first in tab order.",
            "Modules that use drag/scrub provide arrow-key equivalents (e.g., timeline scrubbing)."
        ],
        "forms": [
            "Persistent visible labels + instructions (3.3.2); errors identified in text and suggested corrections given (3.3.1, 3.3.3).",
            "Error summary at form top links to fields; errors announced politely.",
            "No redundant entry across multi-step flows (3.3.7).",
            "Consistent help placement (3.2.6); autocomplete attributes on personal-data fields.",
            "Consent checkboxes unticked by default; never pre-consented."
        ],
        "motion": [
            "prefers-reduced-motion honored globally (motion.reduced_motion_policy); parallax/autoplay disabled, content parity preserved.",
            "Nothing auto-plays for > 5s without a pause control (2.2.2).",
            "No animation from user interaction beyond opacity <= 150ms under reduced motion (2.3.3 direction)."
        ],
        "target_size": "Interactive targets >= 24x24px minimum (WCAG 2.5.8 AA); primary CTAs >= 48px high.",
        "reflow_zoom": "Content reflows at 320px width without horizontal scroll (1.4.10); 200% zoom usable (1.4.4); text spacing resilient (1.4.12).",
        "language": [
            "html lang=\"en\" / lang=\"fr\" per tree; screen-reader pronunciation and hyphenation follow.",
            "Language switcher uses language names in their own language; hreflang + x-default pairs maintained."
        ],
        "media": "Ambient hero video is decorative (aria-hidden, muted, no informational content); any future video with speech ships captions (1.2.2) — none planned pre-launch."
    },
    "fr_rendering_verification": [
        "Fonts verified for French diacritics: latin-ext subsets include oe/OE (U+0152-0153) for Sora, Inter and IBM Plex Mono (live check via Google Fonts CSS API — see meta.sources).",
        "Test strings rendered and visually inspected in BOTH locales: « Coordonnées » / « Événements » / « œuvre » / accented all-caps headlines (É À Ç) with the FR tracking adjustment (+0.01em).",
        "Non-breaking spaces (U+00A0, U+202F) survive the CMS/render pipeline (checked in e2e snapshots).",
        "Screen-reader pass in French (VoiceOver fr / NVDA with fr voice) — headings, forms, and module outputs announce correctly."
    ],
    "testing_tools": [
        "axe-core in CI (per-page rule run on both locales; zero serious violations gate merges) — ESTIMATE cadence: every PR.",
        "Pa11y CLI batch across a sampled page set per locale.",
        "Lighthouse accessibility audit (CI + manual).",
        "Manual keyboard-only walkthrough protocol of every template + all 9 modules (both locales).",
        "Screen readers: VoiceOver (macOS/iOS, en + fr), NVDA + Firefox (en + fr voice).",
        "Color-vision-deficiency simulation of the data-viz palette (Chrome DevTools vision deficiency / Sim Daltonism).",
        "Contrast: automated audit already embedded in the design-token pipeline (color.contrast_audit); ad-hoc pairs via WebAIM contrast checker."
    ]
}

# ================================================================= build & write
doc = {
    "meta": meta,
    "foundations": foundations,
    "typography": typography,
    "color": color,
    "motion": motion,
    "components": components,
    "interactive_modules": interactive_modules,
    "imagery": imagery,
    "iconography": iconography,
    "accessibility": accessibility,
}

def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # self-validation
    with open(OUT_PATH, "r", encoding="utf-8") as f:
        loaded = json.load(f)
    expected_keys = ["meta", "foundations", "typography", "color", "motion",
                     "components", "interactive_modules", "imagery", "iconography", "accessibility"]
    assert list(loaded.keys()) == expected_keys, f"key order mismatch: {list(loaded.keys())}"
    assert len(loaded["components"]) == 22, "component count"
    assert len(loaded["interactive_modules"]) == 9, "module count"
    assert len(loaded["color"]["contrast_audit"]) == 25, "contrast audit rows"
    assert all(r["verdict"] == "PASS" for r in loaded["color"]["contrast_audit"]), "audit pass"
    size = os.path.getsize(OUT_PATH)
    print(f"written: {OUT_PATH}")
    print(f"size: {size} bytes")
    print(f"keys: {list(loaded.keys())}")
    print(f"components: {len(loaded['components'])}, modules: {len(loaded['interactive_modules'])}")
    print(f"contrast pairs audited: {len(loaded['color']['contrast_audit'])} (all PASS)")
    print("JSON valid: OK")

if __name__ == "__main__":
    main()
