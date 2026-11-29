# Harch Security — harchsecurity.tech

Static bilingual (EN/FR) corporate site for Harch Security, generated from
structured data (see `docs/architecture.md` for the full information
architecture and `docs/ia-research-three-leaders.md` for the research that
informed it).

## Structure

- `index.html` — locale redirect (accept-language aware via `vercel.json`)
- `en/`, `fr/` — locale trees, full parity, hreflang-linked
- Sections: products (7 groups / 31 capabilities), solutions (8), industries
  (9), services (9), resources + glossary (26 terms), partners (3), company,
  get-started
- `sitemap.xml` — all URLs with EN/FR alternates
- `assets/` — shared CSS/JS

## Deployment

Vercel auto-deploys from `main`. `cleanUrls` is enabled; pages are written as
`<path>.html` and served at `<path>`.

## Regenerating

The generator lives in this repo at `site/src/harch/` and emits the tree
deterministically from its data modules:

    cd site/src/harch && python3 build_site.py        # rebuilds the whole tree
    python3 build_dictionary.py                      # regenerates docs/en-fr-dictionary.md

The builder auto-detects the output directory (nearest ancestor containing
`vercel.json`, i.e. the repo root); override with `HARCH_OUT=<dir>`.
The `site/` directory is excluded from deployment via `.vercelignore`.
