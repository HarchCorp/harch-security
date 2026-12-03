# Domain Readiness — harchsecurity.tech

> **Historique partiel — Chantier 34 (2026-12-04).** Les références aux
> fichiers `src/…` ci-dessous décrivent l'arbre Next.js retiré du dépôt
> au Chantier 34 ; les URL et décisions de domaine restent valables.
> Voir `docs/34_CHANTIER34_RAPPORT_FINAL.md`.


> Official domain of Harch Security, purchased by the founder.
> **Status: NOT yet connected.** No DNS record has been created and no
> deployment has been made to the domain. This document records everything
> that is already prepared, and the exact steps required to go live when
> the founder authorizes deployment. Nothing in this file should be read
> as a claim that the domain is serving traffic.

## 1. What is already integrated (code, ready today)

All references in the codebase use `https://harchsecurity.tech` as the
canonical origin:

| Where | File | Role |
|---|---|---|
| Canonical origin | `src/lib/sitemap-data.ts` (`ORIGIN`) | Every sitemap URL |
| Metadata base | `src/app/(site)/[locale]/layout.tsx` (`metadataBase`) | Resolves all relative OG/metadata URLs |
| Robots sitemaps | `src/app/robots.ts` | 3 sitemap declarations |
| Organization JSON-LD | `src/components/site/jsonld.tsx` | `url` + `sameAs` graph |
| Legal copy | `src/messages/{en,fr}/legal.json` | "harchsecurity.tech" named in privacy/terms/cookies notices |
| SEO origin note | `src/messages/{en,fr}/seo.json` | Origin recorded in the SEO catalog |

Because canonicals, hreflang, sitemap and JSON-LD are all derived from the
same `ORIGIN` constant and the routing table, the domain swap needed **zero
per-page changes** — the entire SEO surface is domain-consistent by
construction.

## 2. Intended public addresses (reserved, not yet live)

- Website root: `https://harchsecurity.tech` (redirects `/` → `/en` by locale negotiation)
- English: `https://harchsecurity.tech/en/…`
- French: `https://harchsecurity.tech/fr/…`
- Sitemaps: `/sitemap.xml`, `/en/sitemap.xml`, `/fr/sitemap.xml`
- Robots: `/robots.txt`
- Public contact mailbox (intended): `contact@harchsecurity.tech` — do not
  publish this address as "live" until the mailbox is actually created and
  monitored.

## 3. DNS configuration required at go-live (NOT performed)

When the founder authorizes deployment, configure at the registrar:

1. **Apex / subdomain record** pointing at the hosting edge:
   - If hosting provides an apex CNAME solution (e.g. flattened CNAME):
     `harchsecurity.tech` → host-provided target.
   - Otherwise: `A` record for the apex to the host's edge IPs,
     plus `CNAME www` → `harchsecurity.tech` (with a `www` → apex redirect
     rule at the edge).
2. **HTTPS**: provisioning is automatic with the host once DNS resolves;
   HSTS should only be enabled after the certificate is confirmed stable.
3. **Verification**: after deployment, all of the following must return the
   new domain and HTTP 200:
   - `https://harchsecurity.tech/en` and `/fr`
   - `https://harchsecurity.tech/en/sitemap.xml` (78 URLs)
   - `https://harchsecurity.tech/robots.txt`
   - Canonical + hreflang tags in the rendered HTML must reference the
     domain (spot-check: any glossary term page).

## 4. Pre-launch checklist (engineering side, all done)

- [x] Canonical URL per locale on every published page (self-referencing)
- [x] hreflang trio `en` / `fr` / `x-default` on every published page
- [x] Sitemap index with language alternates (78 URLs, wave 1 + wave 2)
- [x] `robots.ts` disallowing `/console`, `/login`, `/api`
- [x] Organization + BreadcrumbList JSON-LD on `harchsecurity.tech` origin
- [x] No mixed-origin URLs anywhere in the codebase (grep-verified)

## 5. What must NOT be claimed before go-live

- The site is "online" / "live at harchsecurity.tech"
- Any email address on the domain
- Any production deployment, hosting partner or certificate
- The domain is connected — it is purchased, nothing more
