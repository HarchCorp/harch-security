---
name: production-website-audit
description: Audit a LIVE production website as a human visitor — route discovery from multiple sources, viewport-matrix captures, console/hydration/network error collection, and honest coverage metrics. Use before any fix work on a deployed site; never audit localhost as the acceptance environment.
---

# Production Website Audit

The acceptance environment is the deployed domain, not localhost, not old screenshots,
not previous reports. This skill audits it like a human visitor and produces honest,
denominator-based coverage numbers.

## 1. Route discovery (never trust one source)

Discover routes from ALL of: sitemap.xml, main navigation, footer navigation,
internal links crawled per page, product/solution links, editorial indexes, and direct
route probing of the source tree (`find app -name "page.tsx"`).

Crawler hygiene learned the hard way (chantier 141): anchor-only hrefs (`#main`,
`#top`) strip to empty strings and, when resolved relatively, invent routes like
`/legal/` — always `return None` for empty hrefs after stripping `#` and `?`.

Every discovered route gets: HTTP status, final URL after redirects, title, h1, html
size. Routes that work locally but 404 in production are real production defects.

## 2. Viewport matrix

Capture at: wide 1920×1280, desktop 1440×900, laptop 1280×800, tablet 768×1024,
mobile 390×844 (touch UA), narrow 320×568. Mobile contexts must set `is_mobile` +
`has_touch` + a mobile UA — a resized desktop screenshot is NOT a mobile inspection.

## 3. Per-route capture discipline

For each route × viewport: initial viewport shot, full-page shot, per-SECTION shots
(`element.screenshot()` per `<section>` — full-page shots of tall pages lose all
detail), and a JSON metadata sidecar: status, console errors, pageerrors, failed
requests, document dimensions, section list with geometry, instrument geometry flags.

Wait 2–3s after `networkidle` for hydration and entrance animations.

## 4. Human-like inspection states

Observe, per page: initial load, several seconds of passive watching, slow scroll,
fast scroll, hover (desktop), focus, click, menu open/close, tab switches, accordion
expand, back/forward navigation, responsive transitions. Motion defects (layout
shifts, elements appearing late, stuck invisible content) only surface in these
states — never judge a site from static full-page stitches.

## 5. Honest metrics (numerator / denominator, never invented)

```
Inspection coverage = 31 routes inspected / 31 routes discovered = 100%
Verified resolution = N defects fixed AND verified on production / D discovered
```
Never count a defect resolved until re-verified on the live domain after deploy.
Anything unverifiable stays OPEN with an honest note.

## 6. Output artifacts

`registry/routes.json` (the route inventory), `registry/defects-<agent>.json` (per
inspector), a consolidated master registry with verification states, and a report
with coverage matrices. Raw captures stay out of git (bulk); registries, probes and
curated key images are committed.
