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

The generator lives outside the repo (scripts maintained by the team) and
emits this tree deterministically from the data modules.
