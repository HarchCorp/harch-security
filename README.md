# Harch Security — bilingual corporate site

> AI-native cybersecurity company built by **HarchCorp**. This repository
> contains the bilingual (EN/FR) corporate website, generated
> deterministically from structured data. Engineered with **synthetic data
> only**.

**Status:** Engineering phase. No commercial cybersecurity service is
operating.

## What this repository contains

1. **Corporate website (EN/FR)** — market-parity build: products (7 groups /
   31+ capabilities), solutions (8), industries (9), services (10), the
   Cryptographic Intelligence specialized branch (post-quantum readiness),
   resources + glossary (50 terms), partners, company, get-started;
   per-locale sitemaps, hreflang clusters, 302 language-negotiation root.
   Every claim carries an honesty
   label — implemented / in development / long-term — and no client,
   certification, PASSI or partnership is ever invented.
2. **Deterministic generator** (`site/src/harch/`) — emits the whole site
   tree from its data modules. `build_v4.py` wraps the base build and adds
   the v4 sections (pricing, support, compliance, blog, extended glossary)
   plus the sitemap update.

The former **Harch Platform** operator application (`src/`, `prisma/`,
Next.js tree) was removed in Chantier 34 (2026-12-04) — see
`docs/34_CHANTIER34_RAPPORT_FINAL.md`; its history remains in git. Its
documentation (`docs/02–04`, `docs/08`, `docs/10`, ADRs) is kept as a
historical record.

The Cryptographic Intelligence branch lives on as a **dedicated ecosystem**
(Chantier 32): the CryptoMap engine moved to
[`HarchCorp/harch-crypto-engine`](https://github.com/HarchCorp/harch-crypto-engine)
(v0.1.0, CI-tested), the product application to
[`HarchCorp/harch-cryptomap`](https://github.com/HarchCorp/harch-cryptomap),
the research laboratory to
[`HarchCorp/harch-crypto-lab`](https://github.com/HarchCorp/harch-crypto-lab),
and the ecosystem's governance to
[`HarchCorp/harch-crypto-docs`](https://github.com/HarchCorp/harch-crypto-docs).
This repository keeps the corporate site and the branch's public pages.

## Deployment

Vercel auto-deploys from `main`. Root `vercel.json`: `cleanUrls` enabled,
`buildCommand` runs `python3 site/src/harch/build_v4.py`, output directory
`dist`, locale-negotiation redirects (`/` → `/fr/` or `/en/`), security
headers. Non-deployable trees are excluded via `.vercelignore`.

## Regenerating the site

    python3 site/src/harch/build_v4.py          # base build + v4 sections + sitemap

Design system: v22 “Calque” (see `docs/design-system-v22-calque.md` and the
governing `docs/clone_protocol_v22.md`) — zero brand color: neutral ivory
chrome over ink, color lives only in per-page ambient scenes (`data-scene`:
sahara / earth / sky / dusk / terra / night / void) that tint hover glows,
the logo node and full-bleed ambient-video heroes (7 generated ffmpeg loops,
18–45 KB each, poster fallback, reduced-motion aware). Letter-free “Signal”
logo (sonar waves + dashed orbit + breathing node). Fixed 16px scale
(15px under 650px, the measured v23 mobile adjustment — see main.css
`html{font-size:15px}`), sentence-case headlines, Figtree + IBM Plex Mono (■ mono eyebrows),
split-cell buttons, hairline lists, floating pill nav. All future design
changes flow through the measured clone protocol (screenshot intake tool +
quantified QA tolerances). 296 pages, EN/FR 1:1 parity, zero broken links.
    python3 site/src/harch/build_site.py        # base build only
    python3 site/src/harch/build_dictionary.py  # regenerates docs/en-fr-dictionary.md

The builder auto-detects the output directory (`dist/` under the nearest
ancestor containing `vercel.json`, i.e. the repo root's `dist/`); override
with `HARCH_OUT=<dir>`.

## Testing

    bash scripts/test_build.sh                        # build + static integrity + 11 URLs
    python3 scripts/serve_dev.py 8088 &               # Vercel-faithful static server (dist/)
    python3 scripts/e2e_chantier30.py http://127.0.0.1:8088   # 51-check E2E regression suite

Node dependencies are intentionally minimal (`package.json`: `docx`,
`image-size`) and serve only the one-off docx report generators in
`scripts/`. The site itself and all E2E tooling are pure Python.

## Documentation

See `docs/` — the documentation describes the implementation that actually
exists, not what is merely intended. Key entries:

- `docs/00_FOUNDER_CONTEXT.md` — vision, confirmed and open decisions
- `docs/01_AUDIT_BASELINE.md` — environment audit evidence (Phase 0)
- `docs/02_ARCHITECTURE.md` — system architecture and data model
  *(historical: platform tree removed in Chantier 34)*
- `docs/03_SECURITY_DESIGN.md` — data classification and tenant isolation
  *(historical: platform tree removed in Chantier 34)*
- `docs/04_MODEL_GATEWAY.md` — gateway specification
  *(historical: platform tree removed in Chantier 34)*
- `docs/06_ZAI_DEPENDENCY_REGISTER.md` — contractual dependency
- `docs/10_DELIVERY_REPORT.md` — the R1 factual delivery record
  *(historical: platform tree removed in Chantier 34)*
- `docs/design/` — the binding Phase-0 design system (benchmark, audiences,
  sitemap plan, geometry/tokens, localization and SEO architecture).
  `docs/design/README.md` lists the canonical decisions that all later work
  must obey.

## Non-negotiable constraints honored in this phase

- No real customer data — synthetic fixtures only.
- No production GLM API calls; connector disabled by default.
- No alternative model providers; **no automatic failover**.
- Model policies are enforced outside the agents, in Harch-owned code.
- Machine outputs are drafts until human validation.
- No claims of certifications, PASSI qualification, customers or history.

## License

Proprietary — HarchCorp. All rights reserved.
