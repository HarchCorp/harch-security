# 05 — EN/FR Localization Architecture

> **Scope**: research and architecture only — no code modified. Companions: geometry `docs/research/05-design-system-v3.md` §3.5; IA `docs/research/03-information-architecture.md`; SEO `docs/research/02-seo-strategy.md` §5.
> **Status**: development-stage — no page may claim customers, certifications, PASSI qualification, or production AI activation that do not exist.
> **Founder decision (binding)**: bilingual EN+FR from day one; future locales (notably `ar-MA`) must not require re-architecture.

---

## 1. Strategy — path-based locales

### 1.1 Locale scheme

Both languages use explicit path prefixes. No locale lives at the bare root;
the root is a negotiation entry, never a content page.

| Element | Value | Rule |
|---|---|---|
| EN locale | `/en/` (e.g. `/en/services/penetration-testing/`) | All EN pages under this prefix, with trailing slash (see §3) |
| FR locale | `/fr/` (e.g. `/fr/services/test-intrusion/`) | All FR pages under this prefix; slugs are translated (§3) |
| Root `/` | 302 redirect by negotiation (§2) | Never serves content; not in sitemaps; excluded from hreflang clusters |
| Language codes | `en`, `fr` (BCP 47, ISO 639-1) | Bare language codes, no region subtags — see §8.1 |
| HTML `lang` | `<html lang="en">` / `<html lang="fr">` | Mandatory, per W3C/MDN language-declaration practice |

Rationale for prefixing **both** languages (no EN-at-root):

| # | Reason |
|---|---|
| 1 | No default-locale ambiguity — no page is "implicitly" EN; every URL self-declares its locale (kills the classic forgotten self-reference hreflang bug) |
| 2 | Symmetry — FR is never a "variant of a default"; tooling, sitemaps, analytics and QA treat both locales identically |
| 3 | Root stays free for negotiation logic (and a future language/region landing) without moving any content page |
| 4 | Additive locales — a future `/ar/` slots in as a third prefix; nothing is demoted or moved |
| 5 | Google's guidance is agnostic on subfolder/parameter/domain but requires consistent, crawlable, unique URLs per language version (Google Search Central, localized-versions doc: https://developers.google.com/search/docs/specialty/international/localized-versions) — prefixes are the least error-prone URL-based option |

> **Coordination flag (open decision, not silently applied):** sibling docs `docs/research/02-seo-strategy.md` §5 and `docs/research/03-information-architecture.md` §4.1 assume **EN at root + `/fr`** with `x-default` → EN; this document specifies **`/en/` + `/fr/` + negotiating root** per the localization workstream mandate. The schemes are mutually exclusive at routing level; the founder must reconcile them before Wave 1 build (§11.2).

### 1.2 hreflang matrix

Every public page emits the same three-link alternate block (HTML `<link>` or the sitemap equivalent, §1.4); both pages of a pair emit an **identical** block — the simplest way to satisfy Google's reciprocity requirement (missing return tags surface as Search Console hreflang errors).

| Cluster (page pair) | `hreflang="en"` | `hreflang="fr"` | `hreflang="x-default"` |
|---|---|---|---|
| EN page `/en/services/penetration-testing/` | itself (self-reference) | its FR twin | the EN page |
| FR page `/fr/services/test-intrusion/` | the EN twin | itself (self-reference) | the EN page |

Rules:

- `x-default` → **the EN page of the cluster**: Google documents `x-default` as the fallback for users whose language the site does not target (often a language selector); EN is Harch's international fallback. Pointing it at the negotiating root was rejected — a redirecting URL is an unstable target (source: localized-versions doc, §11.1).
- Absolute URLs only; every href returns HTTP 200; `hreflang` values are valid BCP 47 codes (Google requires ISO 639-1-based values).
- No alternates to an unpublished twin — a page without its counterpart stays `noindex` until parity lands (parity gate, §4.5).
- No `hreflang="ar"` or any future-locale placeholder: alternates must be live and reciprocal, or they are reported as hreflang errors.
- One implementation surface per page — `<link>` tags (App Router metadata API) or sitemap `xhtml:link` entries; if both exist they must agree.

### 1.3 Canonical rules

| Case | Canonical | Reason |
|---|---|---|
| Every EN page | self (`https://…/en/<path>`) | Each locale is a language version, not a duplicate |
| Every FR page | self (`https://…/fr/<path>`) | Same |
| Cross-locale | **never** canonical EN→FR or FR→EN | hreflang handles the pairing; cross-language canonical breaks the hreflang cluster (Google, localized-versions + canonicalization docs) |
| Root `/` | none (302 target owns the canonical) | Redirecting URLs are not canonical targets |
| Query variants (`?utm_*`, `?lang=`) | self-canonical strips tracking params | `?lang=` parameters are forbidden entirely — locale lives in the path only |

Canonicalization references: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls

### 1.4 Per-locale sitemap entries

- Two locale sitemaps + one index — `/en/sitemap.xml`, `/fr/sitemap.xml`, `/sitemap.xml` — both listed via `Sitemap:` lines in `robots.txt`.
- Each `<url>` entry carries its hreflang cluster inline (Google's sitemap method; `xmlns:xhtml="http://www.w3.org/1999/xhtml"`):

```xml
<url>
  <loc>https://www.harchsecurity.com/en/services/penetration-testing/</loc>
  <xhtml:link rel="alternate" hreflang="en"
              href="https://www.harchsecurity.com/en/services/penetration-testing/"/>
  <xhtml:link rel="alternate" hreflang="fr"
              href="https://www.harchsecurity.com/fr/services/test-intrusion/"/>
  <xhtml:link rel="alternate" hreflang="x-default"
              href="https://www.harchsecurity.com/en/services/penetration-testing/"/>
  <lastmod>2025-06-01</lastmod>
</url>
```

- Generated **only from published, parity-gated pages**; `lastmod` = real publication/update date (protocol: https://www.sitemaps.org/protocol.html; Google guidance: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap). Console routes, `/login`, and the root redirect are excluded.

---

## 2. Language detection and negotiation

### 2.1 Precedence algorithm (root `/` only)

| Priority | Signal | Behavior | Notes |
|---|---|---|---|
| 1 | `harch_locale` cookie | 302 → `/en/` or `/fr/` per cookie | Set only by §2.3 events; HTTP-only, 1 year |
| 2 | `Accept-Language` header | Parse q-values; first `fr`-tag (any region: `fr`, `fr-FR`, `fr-MA`, `fr-CA`) → 302 `/fr/`; otherwise → 302 `/en/` | Case-insensitive matching per BCP 47 / RFC 9110 |
| 3 | Geo hint (optional, weak tiebreaker only) | If neither cookie nor header yields `fr`, a Morocco/Francophone-Africa geo signal may choose `/fr/` | Server-side only, never logged per-user; never overrides signals 1–2 |
| Fallback | no/unknown header | 302 `/en/` | EN is the international fallback (matches `x-default`) |

- `Accept-Language` semantics (q-weights, wildcards, case-insensitivity): RFC 9110 §12.5.4 and MDN (§11.1); tag syntax: BCP 47; negotiation background: MDN content-negotiation (§11.1).
- Root redirect is **302, not 301**: negotiation may evolve, and a permanent redirect would tell crawlers to consolidate the root onto one locale — the exact default-locale ambiguity §1.1 forbids.
- Root response is not CDN-cached (or cached only cookie-less, keyed by `Accept-Language`, with `Vary: Accept-Language`); one URL, negligible perf cost. Content pages are statically cached with no `Vary` — negotiation happens **only at the root**.

### 2.2 Anti-loop and anti-hijack rules (mandatory)

1. **Only `/` auto-redirects** — no locale page ever redirects on headers, cookies, or geo; a visitor on `/fr/…` with an English browser keeps the FR page.
2. **Suggestion, not redirect**: locale pages may show a dismissible "View this page in English" link when browser locale ≠ page locale and no cookie is set — never a forced 30x.
3. The cookie is written **only** on explicit switcher use or root negotiation; `/` then resolves deterministically to the stored locale (persistent explicit choice).
4. `?lang=` hints are ignored (and stripped by self-canonicals) — locale is path-only.
5. **Bots:** no user-agent sniffing, no differential crawler treatment (cloaking risk). Googlebot crawls without `Accept-Language` preference and lands on `/en/` from `/` like any unknown client; both locales stay independently reachable via (a) the visible switcher, (b) hreflang clusters, (c) both sitemaps — Google's guidance warns that automatic redirects can prevent crawlers from reaching all language versions, and these three channels make every locale crawlable without relying on the redirect (source: localized-versions doc, §11.1).

### 2.3 Cookie specification

| Property | Value | Rationale |
|---|---|---|
| Name | `harch_locale` | Namespaced, self-describing |
| Value | `en` \| `fr` | BCP 47 value; no region encoding |
| Domain | host only (`harchsecurity.com`), not subdomain-wide | Contains no PII, but host-scoping is minimal |
| Path | `/` | Must be readable at root negotiation |
| Lifetime | 1 year, `SameSite=Lax`, `Secure`, `HttpOnly` | No tracking purpose; strictly functional. Exempt from consent banners as a strict functional cookie (position to be confirmed with counsel per CNIL https://www.cnil.fr / CNDP https://www.cndp.ma guidance) |
| Rotation/deletion | Offered in the footer language switcher? **No** — the switcher *sets* it; a "reset to auto" affordance lives in the site settings panel only | Keep the switcher one-click (§7.1) |

### 2.4 Negotiation test matrix (CI)

| `Accept-Language` | Cookie | Geo | Expected |
|---|---|---|---|
| `fr-FR,fr;q=0.9,en;q=0.8` | — | — | `/` → 302 `/fr/` |
| `fr-MA,fr;q=0.9` | — | — | 302 `/fr/` |
| `en-GB,en;q=0.9,fr;q=0.1` | — | — | 302 `/en/` |
| `fr` | `en` | — | 302 `/en/` (cookie wins) |
| *(empty)* | — | MA | 302 `/fr/` (weak geo tiebreak) |
| `ar-MA,ar;q=0.9,fr;q=0.5,en;q=0.3` | — | — | 302 `/en/` (no `ar` site yet; EN fallback) |
| `*` | — | — | 302 `/en/` |
| any | any | any | `/fr/…` and `/en/…` → **200, never a redirect** |

---

## 3. URL and slug conventions for FR

### 3.1 Policy

| Rule | Decision | Rationale |
|---|---|---|
| Language of slugs | **Translated** (semantic FR slugs), never transliteration of EN | Slugs are user-facing content: shareability, memorability, and French keyword presence in URLs (a minor but real ranking input per Google's SEO Starter Guide: https://developers.google.com/search/docs/fundamentals/seo-starter-guide) |
| Character set | **ASCII only** (`a–z`, `0–9`, `-`) | See rationale block below |
| Case | lowercase, always | The URI path is case-sensitive (RFC 3986 §6); any casing variant is a distinct URL to crawlers → canonical lowercase + 301 for stray variants |
| Separators | hyphen `-`; never underscore | Web-wide convention; Google treats hyphens as word separators |
| Accents | dropped by transliteration (`é`→`e`, `à`→`a`, `ç`→`c`, `ô`→`o`) | e.g. *évaluation* → `evaluation`, *vulnérabilités* → `vulnerabilites` |
| Apostrophes / elisions | removed with their mute particle: `test d'intrusion` → `test-intrusion` (not `test-d-intrusion`, not `test-dintrusion`) | Function-word elisions produce hyphen-jam; content words carry the slug |
| Function words | dropped in slugs (articles, prepositions: *le, la, les, des, du, de, sur*) unless removing them changes meaning | `gestion des vulnérabilités` → `gestion-vulnerabilites` |
| Depth | ≤ 3 segments under the locale prefix; no IDs, no dates, no verbs | Mirrors IA doc §4.1 |
| Trailing slash | present, consistent (`/fr/services/test-intrusion/`) | Consistent form avoids split canonicals; must be enforced 100% in link generation |
| Interrogative prefixes | EN `what-is-X` ↔ FR `X` (drop the question phrase); EN `how-to-X` ↔ FR `X` or `comment-X` only where the FR question reads naturally | FR question forms in slugs are awkward; the concept slug carries the intent |

**ASCII-only rationale.** (a) Percent-encoding stability — accented IRIs surface as `%C3%A9`-style escapes when copied, emailed, or logged, and triplet casing creates duplicate URLs. (b) Tooling — some CDNs, ad platforms and log pipelines mangle non-ASCII paths. (c) Anti-spoofing — a cybersecurity brand should not ship URLs where diacritics enable lookalike phishing (`evaluation` vs `évaluation`). (d) Full IRI correctness (RFC 3987 normalization) is engineering surface with near-zero SEO benefit. Trade-off noted honestly: French Wikipedia does serve accented article URLs; commercial French sites overwhelmingly do not.

### 3.2 Derivation table (slug fragment pairs, terminology-DB driven)

| EN slug fragment | FR slug fragment | Notes |
|---|---|---|
| `penetration-testing` | `test-intrusion` | Standard FR term; not `test-de-penetration` (calque) |
| `vulnerability-assessment` | `evaluation-vulnerabilites` | GDT-compatible; `analyse-vulnerabilites` variant tolerated in prose, not slugs |
| `threat-intelligence` | `renseignement-menaces` | CTI in prose; slug drops *sur-les* |
| `incident-response` | `reponse-incidents` | |
| `red-team` | `red-team` | Kept (see glossary variance, §5 B) |
| `attack-surface` | `surface-attaque` | |
| `zero-trust` | `zero-trust` | Kept (§5 D) |
| `managed-detection-response` | `detection-reponse-gerees` | MDR kept in prose at first mention |
| `supply-chain-risk` | `risque-chaine-approvisionnement` | |
| `security-posture` | `posture-securite` | |

Slug pairs are **stored data**, authored once by a linguist from the terminology DB (§5) — never machine-derived from EN slugs at build time. A slug change = 301 on both twins + hreflang/sitemap regeneration in the same release.

---

## 4. Content parity model

### 4.1 Principle

**100% substance parity, idiomatic surface.** Every fact, section, data point, internal link target, honesty label, structured datum and CTA exists in both languages; the *wording* is free — literal translation is a defect. EN is the source of truth (the engineering language of evidence); FR is a professional rendering, never machine-translated output.

### 4.2 Production pipeline (maps to the founder's validation rule)

| Stage | Actor | Tool/record | Gate |
|---|---|---|---|
| 1. EN authored | content owner | EN page in CMS/git | Honesty label assigned (Implemented / In development / Long-term objective) |
| 2. FR draft | professional translator, **or** AI draft under the same rule as all model output: *drafts until human validation* | Terminology DB loaded (glossary §5) | Draft flagged `machine-draft`, never publishable in that state |
| 3. FR edit | linguist editor | Terminology enforcement lint (§10) | Anglicism/blacklist check passes |
| 4. Native review | native FR reviewer (fr-FR or fr-MA, §8.1) | Review checklist | Register, typography (§7.5), plural rules OK |
| 5. Parity QA | automation + reviewer | Parity report | §4.5 gates pass |
| 6. Publish both together | build | sitemap generation | Page enters both locale sitemaps or neither |

This mirrors the company-wide constraint that model outputs are drafts until human validation (founder context) — the FR pipeline inherits it exactly.

### 4.3 Parity definition (what "100% substance parity" means)

| Dimension | Requirement |
|---|---|
| Sections | 1:1 — same section set and order (FR may merge/split sentences, never sections) |
| Headings | 1:1 per section (FR headings shorter is fine, missing is not) |
| Claims & numbers | Identical values; only formatting differs (dates, decimals, units — §7.4) |
| Honesty labels | Same label, localized wording, same meaning (IMPLÉMENTÉ / EN DÉVELOPPEMENT / OBJECTIF À LONG TERME) |
| Internal links | Every EN internal link has a target-resolving FR counterpart linking the FR twin (or the FR family index if the target page is scheduled but unpublished — with a notice, never a 404) |
| Media | Same assets; alt text localized; diagrams with embedded text re-rendered per locale (no text-in-image exceptions) |
| Structured data | Same JSON-LD graph shape per locale (§6.4) |
| CTAs & forms | Same action set, localized labels (§7) |

### 4.4 What may legitimately differ

| May differ | May NOT differ |
|---|---|
| Date, time, number, currency, unit formats (Intl-driven, §7.4) | Any quantity, metric, or claim |
| Legal pages: which instruments are referenced (RGPD/CNIL on FR pages serving France; Loi 09-08/CNDP for Morocco; https://www.cndp.ma, https://www.cnil.fr) — legal pages must still exist and be findable in both languages, with each language's version naming its governing law | Existence of a legal page in only one locale |
| Contact details blocks: phone formats, hours time zones, addresses per office | Company facts (HarchCorp parentage, development-stage status) |
| Idiomatic examples, analogies, culturally adapted case framing | Case/example *substance* (no invented Moroccan examples where EN has none — honesty) |
| Unit- or sector-specific local regulatory names (PASSI for France-qualified audits — aspirational only, no claims) | Claims of certification or qualification (none exist) |
| FR typographic conventions (guillemets, spaces, apostrophes — §7.5) | Meaning, scope, or legal effect of statements |
| Word count (FR typically +15–20%) | Section count or information density |

### 4.5 Parity QA gates (pre-publish, per page pair)

1. **Key parity**: i18n message catalogs have identical key sets (CI fails on diff).
2. **Heading parity**: EN and FR heading counts equal per section (automation).
3. **Link resolution**: every internal href in each locale resolves 200.
4. **Honesty-label parity**: labels match 1:1 (labels are structured data, not free text).
5. **Glossary compliance**: FR copy passes the terminology lint (§10) — no banned anglicisms (`cryptage`, `évidence`, `test de pénétration`, `firewall`).
6. **Both-or-neither**: a page failing any gate stays out of both sitemaps (aligns with IA doc §4.2 parity gate).

---

## 5. FR security terminology glossary (EN → FR)

**Normative references.** ANSSI (glossary: https://www.ssi.gouv.fr/agence/glossaire/ ; CERT-FR: https://www.cert-ssi.gouv.fr/), the official French IT vocabulary (arrêté du 4 juin 2019 "vocabulaire de l'informatique et d'internet", JORF via https://www.legifrance.gouv.fr), and the Québec GDT (https://gdt.oqlf.qc.ca/) for Canadian variance. Harch brand-doc terminology (docs/research/06-brand-identity.md §2.4) is binding where present. Morocco has no official cybersecurity glossary — ANSSI is adopted as the de facto normative reference for /fr/ pages (§8.1).

**Legend.** [A] ANSSI · [C] CERT-FR · [J] JORF 2019 · [G] OQLF/GDT · [B] brand doc (binding) · [†] Harch engineering choice, flagged for native review. **VAR** = francophone usage varies (fr-FR France · fr-MA Morocco · CA Canada/GDT).

### A. Threats and attack techniques (1–20)

| # | EN | FR (Harch standard) | Variance / notes | Source |
|---|---|---|---|---|
| 1 | threat | menace | stable | [A] |
| 2 | threat actor | acteur malveillant | VAR: *acteur de la menace*; "threat actor" kept in intel contexts | [A] |
| 3 | attack surface | surface d'attaque | stable | [A] |
| 4 | attack vector | vecteur d'attaque | stable | [A] |
| 5 | cyberattack | cyberattaque | stable | [J] |
| 6 | malware | logiciel malveillant | fr-MA prose often keeps "malware" — translate in copy, keep in product names | [J]/[A] |
| 7 | ransomware | rançongiciel | VAR: fr-MA commonly keeps "ransomware"; use rançongiciel with (ransomware) at first mention | [J]/[A] |
| 8 | phishing | hameçonnage | stable | [J]/[A] |
| 9 | spear phishing | harponnage | VAR: also *hameçonnage ciblé* | [C] |
| 10 | social engineering | ingénierie sociale | stable | [A] |
| 11 | denial of service | déni de service | DDoS kept as acronym | [A] |
| 12 | botnet | botnet | kept (no established FR) | [A] |
| 13 | backdoor | porte dérobée | stable | [A] |
| 14 | exploit (n.) | exploit | kept; *code d'exploitation* rare — VAR | [†] |
| 15 | zero-day vulnerability | vulnérabilité jour zéro | VAR: *0-day* / *zero-day* kept | [A] |
| 16 | APT | menace persistante avancée (APT) | spell out at first mention | [A] |
| 17 | payload | charge utile | stable | [A] |
| 18 | data exfiltration | exfiltration de données | stable | [A] |
| 19 | data breach | violation de données | VAR: *fuite de données* used loosely for both — reserve *fuite* for leaks | [A]/GDPR FR |
| 20 | supply chain attack | attaque par chaîne d'approvisionnement | long; "supply chain" kept in FR prose often | [A] |

### B. Assessment and offensive services (21–38)

| # | EN | FR (Harch standard) | Variance / notes | Source |
|---|---|---|---|---|
| 21 | vulnerability | vulnérabilité | *faille* colloquial, allowed in prose only | [A] |
| 22 | vulnerability assessment | évaluation des vulnérabilités | VAR: *analyse des vulnérabilités* | [G]/[A] |
| 23 | penetration testing | test d'intrusion | never *test de pénétration* (calque) | [B]/[A] |
| 24 | red team | red team | VAR: CA *équipe rouge* (GDT); fr-FR mixes — Harch keeps EN noun, explains once | [G]/[†] |
| 25 | blue team | équipe bleue | VAR: often kept EN | [G]/[†] |
| 26 | purple team | purple team | kept | [†] |
| 27 | bug bounty | bug bounty | kept; CA *chasse aux bogues* exists | [G] |
| 28 | vulnerability disclosure | divulgation de vulnérabilités | | [C] |
| 29 | coordinated disclosure | divulgation coordonnée | | [C] |
| 30 | kill chain | chaîne d'attaque | VAR: *kill chain* kept; term 42 wording chosen deliberately | [†] |
| 31 | attack simulation | simulation d'attaque | | [†] |
| 32 | external attack surface management | gestion de la surface d'attaque externe | EASM kept at first mention | [†] |
| 33 | security assessment | évaluation de sécurité | *audit de sécurité* reserved for audit-qualified engagements | [†] |
| 34 | scope / scoping | périmètre (d'une mission) | mission-scoped wording | [B] |
| 35 | finding | constat | never *découverte*; binding brand term | [B] |
| 36 | false positive | faux positif | stable | [A] |
| 37 | proof of concept (PoC) | preuve de concept | | [†] |
| 38 | rules of engagement | règles d'engagement | | [†] |

### C. Defense, detection and response (39–58)

| # | EN | FR (Harch standard) | Variance / notes | Source |
|---|---|---|---|---|
| 39 | defense in depth | défense en profondeur | | [A] |
| 40 | least privilege | principe du moindre privilège | VAR: *privilège minimal* | [A]/ISO FR |
| 41 | hardening | durcissement | | [A] |
| 42 | patch (n.) | correctif | *patch* tolerated in speech; write *correctif* | [J] |
| 43 | patch management | gestion des correctifs | | [†] |
| 44 | firewall | pare-feu | invariable (no plural -s) | [J] |
| 45 | IDS / IPS | système de détection d'intrusion (SDI) | acronyms kept after first expansion | [A] |
| 46 | EDR | EDR (détection et réponse sur les terminaux) | acronym kept | [G]/[†] |
| 47 | SIEM | SIEM (gestion des informations et événements de sécurité) | acronym kept | [†] |
| 48 | SOC | centre opérationnel de sécurité (SOC) | VAR: *SOC* widely kept; expand once | [A] |
| 49 | threat intelligence | renseignement sur les menaces (CTI) | VAR: *cyberrenseignement*; *renseignement de menace* | [C]/[†] |
| 50 | threat hunting | chasse aux menaces | VAR: EN kept by some CERTs | [C]/[†] |
| 51 | incident response | réponse aux incidents | VAR: *réponse à incident* | [C] |
| 52 | playbook | fiche réflexe | ANSSI's own crisis term; ops playbooks may keep EN | [A] |
| 53 | tabletop exercise | exercice de simulation de crise | | [A] |
| 54 | digital forensics | investigation numérique | *investigations numériques* plural common | [A] |
| 55 | indicators of compromise | indicateurs de compromission | IOC kept as acronym | [C] |
| 56 | root cause analysis | analyse des causes racines | VAR: *causes premières* (CA) | [G]/[C] |
| 57 | containment | endiguement | VAR: *confinement* | [C]/[†] |
| 58 | lessons learned | retour d'expérience (REX) | | [A] |

### D. Governance, risk and compliance (59–74)

| # | EN | FR (Harch standard) | Variance / notes | Source |
|---|---|---|---|---|
| 59 | risk assessment | évaluation des risques | VAR: *analyse des risques* (ISO FR) | [A]/ISO FR |
| 60 | risk appetite | appétence au risque | VAR: *appétit pour le risque* | [G] |
| 61 | business impact analysis | analyse d'impact sur les activités | | ISO 22301 FR |
| 62 | business continuity | continuité d'activité (PCA = plan) | | [A] |
| 63 | disaster recovery | reprise d'activité (PRA = plan) | | [A] |
| 64 | compliance | conformité | stable | [†] |
| 65 | governance | gouvernance (de la SSI) | SSI = sécurité des systèmes d'information | [A] |
| 66 | CISO | RSSI | **binding**; CA: *dirigeant(e) principal(e) de la sécurité de l'information (DPSI)* — major variance | [B]/[A] |
| 67 | IT director | directeur informatique (DSI) | | [B] |
| 68 | security awareness | sensibilisation à la cybersécurité | | [A] |
| 69 | security posture | posture de sécurité | binding brand term | [B] |
| 70 | secure by design | sécurisé dès la conception | VAR: *sûr dès la conception*; EU-Regulation FR usage *sécurité dès la conception* | [†] |
| 71 | supply chain risk | risque sur la chaîne d'approvisionnement | | [A] |
| 72 | third-party risk | risque lié aux tiers | VAR: *risques tiers* | [†] |
| 73 | zero trust | Zero Trust (architecture Zero Trust) | VAR: *confiance nulle* proposed by GDT — Harch keeps EN architecture name (ANSSI practice) | [G]/[A] |
| 74 | SBOM | SBOM (nomenclature des composants logiciels) | acronym kept | [†] |

### E. Cryptography, identity, platform (75–88)

| # | EN | FR (Harch standard) | Variance / notes | Source |
|---|---|---|---|---|
| 75 | encryption | chiffrement | **never** *cryptage* (deprecated) | [J]/[A] |
| 76 | hashing | hachage | operation; result = *empreinte* | [J]/[B] |
| 77 | hash | empreinte | binding | [B] |
| 78 | authentication | authentification | stable | [J] |
| 79 | multi-factor authentication | authentification multifacteur | | [A] |
| 80 | authorization | autorisation / contrôle d'accès | | [J] |
| 81 | IAM | gestion des identités et des accès (IAM) | acronym kept | [†] |
| 82 | privilege escalation | élévation de privilèges | | [A] |
| 83 | credentials | identifiants (données d'authentification in technical docs) | | [A]/[†] |
| 84 | tenant isolation | cloisonnement des clients | binding | [B] |
| 85 | separation of duties | séparation des tâches | binding (ISO FR) | [B] |
| 86 | audit trail | piste d'audit | binding | [B] |
| 87 | evidence / evidence record | preuve / fiche de preuve | binding; never *évidence* | [B] |
| 88 | AI workforce / AI-native | effectif IA / natif IA | binding | [B] |

### F. Regulatory and organizational (89–94)

| # | EN | FR (Harch standard) | Variance / notes | Source |
|---|---|---|---|---|
| 89 | GDPR | RGPD | official FR of the regulation | [A] |
| 90 | NIS2 | NIS2 (directive SRI — sécurité et résilience numériques) | directive FR naming | [A] |
| 91 | PASSI | PASSI (prestataire d'audit en sécurité des systèmes d'information) | France-only qualification; mention only with honest status (not held) | [A] |
| 92 | ISO/IEC 27001 | ISO/IEC 27001 | title kept; *gestion de la sécurité de l'information* for ISMS | ISO FR |
| 93 | mission / engagement | mission / mandat | binding pair | [B] |
| 94 | development-stage | en phase de développement | honesty label family, binding | [B] |

**Glossary governance.** 94 entries; the glossary is **data** (CSV/JSON under `docs/design/`), consumed by slug derivation (§3.2), the terminology lint (§10) and FR copy review. Every `[†]` term requires native-reviewer sign-off before Wave 1; every VAR term records its chosen form once, and copy lints against it.

---

## 6. Localized metadata system

### 6.1 Budgets (per locale)

| Field | EN | FR | Note |
|---|---|---|---|
| `<title>` | ≤ 60 chars | ≤ 70 chars | FR allowance for expansion; keep the keyword-bearing head first so truncation loses only the tail |
| meta description | ≤ 155 chars | ≤ 165 chars | Aligned with `02-seo-strategy.md` §5 (FR ≤ 160 truncates sense, not words — treat 160 as the soft budget, 165 hard cap) |
| `<h1>` | one, template-driven | one, ~1.2× EN length tolerated | |

### 6.2 Title / description templates per family

| Family | EN title template | FR title template |
|---|---|---|
| Home | `Harch Security — AI-Native Cybersecurity, Auditable Outcomes` | `Harch Security — Cybersécurité native IA, résultats auditables` |
| Capability pillar | `{Service} Services & Methodology \| Harch Security` | `Services de {service} et méthodologie \| Harch Security` |
| Concept page | `What Is {Concept}? Definition & Practice \| Harch Security` | `{Concept} : définition et pratique \| Harch Security` |
| Guide | `{Topic} Best Practices — {Year} Guide \| Harch Security` | `{Sujet} : bonnes pratiques — guide {année} \| Harch Security` |
| Industry | `{Industry} Cybersecurity Services \| Harch Security` | `Cybersécurité pour le secteur {secteur} \| Harch Security` |
| Platform | `{Component} — How the Harch Platform Works` | `{Composant} — le fonctionnement de la plateforme Harch` |
| Comparison | `{A} vs {B}: Which Assessment Do You Need?` | `{A} ou {B} : quelle évaluation vous faut-il ?` |
| Legal | `{Page} \| Harch Security` | `{Page} \| Harch Security` |
| Meta description (generic) | EN: `Harch Security is an AI-native cybersecurity company in development. {Page promise} — every claim labeled and evidence-backed.` | FR: `Harch Security, entreprise de cybersécurité native IA en phase de développement. {Promesse de la page} — chaque affirmation est étiquetée et appuyée par des preuves.` |

Rules: `{service}`/`{secteur}` pull from the terminology DB so metadata can never drift from body copy; honesty wording ("in development") survives verbatim-in-meaning into both locales; FR titles use the French spaced colon (§7.5).

### 6.3 Open Graph / social per locale

| Property | EN page | FR page |
|---|---|---|
| `og:locale` | `en_US` | `fr_FR` |
| `og:locale:alternate` | `fr_FR` | `en_US` |
| `og:title`, `og:description` | locale-specific (§6.2) | locale-specific |
| `og:url` | the canonical EN URL | the canonical FR URL |

`og:locale` values are `language_TERRITORY` pairs from the OGP supported list (https://ogp.me/); `fr_MA` is not a supported value — `fr_FR` is the correct emission for all /fr/ pages (consistent with §8.1 single-French).

### 6.4 Structured data per locale

| Rule | Implementation |
|---|---|
| One JSON-LD graph per page, locale-parameterized | Same node types both locales (`Organization`, `WebSite`, `WebPage`/`Article`, `BreadcrumbList`, `FAQPage` when real Q&A exists) |
| `inLanguage` | `"en"` / `"fr"` on `WebPage`/`Article` (https://schema.org/inLanguage) |
| `url` | the page's own canonical (never cross-locale) |
| Dates | ISO 8601 always (`datePublished` etc.); display formats differ (§7.4), data does not |
| `Organization.name` | `Harch Security` in both — brand name never translated; `alternateName` FR permitted only after brand decision |
| `WebSite` inLanguage + `potentialAction` | per-locale site nodes; no cross-locale `@id` reuse |
| FAQ/HowTo strings | localized verbatim pairs; no auto-generated FAQ content (honesty) |
| @id namespacing | `…/en/#webpage` vs `…/fr/#webpage` — distinct nodes, both linked from their `isPartOf` site node |

---

## 7. Microcopy and navigation localization

### 7.1 Navigation labels

| EN nav label | FR nav label | Budget note (EN ≤ 3 words, FR ≤ 5 — design doc §3.5.2) |
|---|---|---|
| Services | Services | same word, fits |
| Capabilities | Capacités | +2 chars |
| Platform | Plateforme | +4 chars |
| Methodology | Méthodologie | +4 chars, one word |
| Knowledge | Connaissances | one word |
| Industries | Industries | same |
| Company | Entreprise | +3 chars |
| Contact | Contact | same |
| Operator Login | Connexion opérateurs | FR infinitive-free noun phrase; `min-h` button not fixed height |
| Language switcher | `EN \| FR` codes | **never translated** ("English"/"Français" in `aria-label` only) — design doc §3.5.5 |

Footer link groups mirror the nav set; FR footer group headers may wrap to two lines (design doc §6 footer rule). The slug-vs-label divergence `/fr/savoir/` (SEO doc) vs label *Connaissances* is flagged in §11 — one word must win in both places.

### 7.2 CTA verbs — EN imperative vs FR registers

| EN | FR (chosen register: infinitive, professional) | Rejected FR | Why |
|---|---|---|---|
| Get started | Commencer | *Commencez* | infinitive is neutral-professional; imperative too blunt for cold CTAs |
| Learn more | En savoir plus | *Découvrir* alt | *En savoir davantage* prescriptively better; *En savoir plus* dominant usage — chosen; *Découvrir* for tile CTAs |
| Contact us | Nous contacter | *Contactez-nous* | imperative reserved for high-urgency moments |
| Request a quote | Demander un devis | | *devis* is the standard FR commercial term |
| Book a demo | Demander une démonstration | *Réserver* | nothing is booked pre-sales in FR register |
| Read the report | Lire le rapport | | |
| See the evidence | Voir les preuves | | |
| Create an account | Créer un compte | | |
| Log in / Sign in | Se connecter | | web-wide standard |
| Log out | Se déconnecter | | |
| Search | Rechercher | | |
| Submit / Send | Envoyer | | |
| Download | Télécharger | | |
| Accept (cookies) | Accepter | | |
| Decline | Refuser | | |

Policy: EN uses the imperative; FR defaults to the **infinitive** register — the imperative ("Découvrez", "Contactez") only for deliberate high-energy marketing moments, never on forms or system actions.

### 7.3 Form validation messages

| Message | EN | FR |
|---|---|---|
| Required field | This field is required. | Ce champ est obligatoire. |
| Email format | Enter a valid email address. | Veuillez saisir une adresse e-mail valide. |
| Too short | At least {n} characters. | {n} caractères minimum. |
| Selection needed | Select an option to continue. | Sélectionnez une option pour continuer. |
| Submission error | Something failed on our side. Nothing was sent. | Une erreur est survenue de notre côté. Rien n'a été envoyé. |
| Success | Received. We'll reply within 2 business days. | Bien reçu. Réponse sous 2 jours ouvrés. |

Rules: polite register via *veuillez + infinitive* or neutral declarative — never clipped telegraphic errors (*"Champ requis"*, *"Email invalide"*); identical `aria-live="polite"` region and inline-error placement across locales; placeholders localized, never used as labels.

### 7.4 Date, number, currency formats (Intl-driven, never hand-built)

| Format | EN | FR (fr / fr-MA) |
|---|---|---|
| Date | March 5, 2025 | 5 mars 2025 |
| Time | 9:30 AM / 14:00 | 9 h 30 / 14 h 00 (h + space, no AM/PM) |
| Decimal | 1,234.56 | 1 234,56 (thin/normal non-breaking space thousands) |
| Percent | 24% | 24 % (non-breaking space before %) |
| Currency | MAD 1,200 / €1,200 | 1 200 MAD / 1 200 € (€ after, non-breaking space) |
| Phone | +212 5 22 00 00 00 | same (Morocco context on both) |
| Plurals | 0 findings, 1 finding, 2 findings | **0 constat, 1 constat, 2 constats** — FR treats 0 as singular; `Intl.PluralRules` mandatory, template plural logic never ported from EN |
| Lists | A, B, and C | A, B et C (no Oxford comma; `Intl.ListFormat`) |

Implementation: `Intl.DateTimeFormat` / `Intl.NumberFormat` / `Intl.PluralRules` / `Intl.ListFormat` with `en` and `fr` (MDN: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl); formats are snapshot-tested per locale (§10).

### 7.5 French typography (mandatory microcopy rules)

- Guillemets « » with non-breaking spaces inside (never straight quotes in FR body).
- Non-breaking space (U+00A0; narrow U+202F where supported) before `: ; ! ? »`
  and after `«`.
- Typographic apostrophe ’ (U+2019), never ' (U+0027), in rendered FR text.
- Accented capitals are required (É, À, Ç) — never *E* for *É* in prose
  (uppercase *labels* follow design doc §3.5.3 instead).
- Ligatures: *œ* preserved (cœur, mise en œuvre).
- Never the deprecated *cryptage*; never *evidence* for *preuve* (glossary §5).

### 7.6 Tone register

| Dimension | EN | FR |
|---|---|---|
| Voice | direct, technical, confident, zero hype | précis, professionnel, sobre — same no-hype rule as brand doc |
| Address | "you" | **vous** (never *tu*) |
| Sentences | short, active | slightly longer tolerated; subordination preferred over stringing |
| Exclamations | none | none (stronger taboo in FR) |
| Superlatives | banned (brand doc) | banned — *très, extrêmement, révolutionnaire* flagged in review |

### 7.7 fr-MA vs fr-FR conventions

Written conventions in Morocco (orthography; *soixante-dix*-style numerals; decimal comma; date order; guillemets) are fr-FR standard — there is no distinct fr-MA written web convention to design for. Real differences are lexical tolerance and market references (§8.1); the single-FR decision (§8.1) serves both audiences with one page set.

---

## 8. Regional considerations

### 8.1 fr-MA nuances and the single-French decision

| Question | Decision | Rationale |
|---|---|---|
| `hreflang` value | `fr` (bare), not `fr-MA` / `fr-FR` | One page set serves all French speakers; bare language code matches every regional variant (BCP 47 matching; Google hreflang values are language-based). Splitting would require full parity per variant — unsustainable at development-stage |
| Terminology register | ANSSI as normative reference; VAR terms resolved per glossary §5 | Morocco has no official security glossary; ANSSI is the de facto francophone standard and widely read by Moroccan professionals |
| Lexical tolerance | fr-MA professional usage keeps more anglicisms in speech (rançongiciel/ransomware) — copy still uses the glossary FR term with EN in parentheses at first mention | Written copy standardizes; parentheses acknowledge spoken usage |
| Currency, phone, address | MAD, +212, Casablanca address block in contact pages; € shown on pages serving Europe | §4.4 legitimately-different fields |
| Legal references | Morocco: Loi 09-08 / CNDP (https://www.cndp.ma); France/EU: RGPD / CNIL (https://www.cnil.fr) | Legal pages exist in both languages, each naming governing law |
| Numerals/dates | fr-FR standard | §7.4 |

### 8.2 Future Arabic (ar-MA) — RTL readiness (documented option, not scheduled)

| Concern | Rule (documented now; enforced when `/ar/` is funded) |
|---|---|
| Routing | Third prefix `/ar/` + `hreflang="ar"` — **only when pages exist** (§1.2 forbids placeholder alternates) |
| Direction | `<html lang="ar" dir="rtl">` (WHATWG: https://html.spec.whatwg.org/multipage/dom.html#attr-dir); `dir="auto"` on user-generated strings |
| CSS | Logical properties only from day one: `margin-inline-start`, `padding-inline-end`, `inset-inline` (MDN: https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_logical_properties_and_values; spec: https://drafts.csswg.org/css-logical/) — geometry tokens (§9) are size tokens, direction-agnostic by design |
| Layout mirroring | Nav order, breadcrumb direction, card grids re-flow automatically under logical properties; icons with direction semantics (arrows, chevrons) flip via `[dir=rtl]` rules; the crosshair grid texture is symmetric → no mirroring decision needed |
| Type | Arabic-capable stack (e.g., Noto Sans Arabic fallback) + taller line-height allowance for Arabic script; mono (Space Mono) is Latin-only — data strings stay LTR embedded in RTL text via `dir="ltr"` spans + Unicode isolates |
| Formatting | `Intl` with `ar-MA` (Western Arabic numerals common in Morocco — decide at build; test with native reviewer) |
| Slugs | Arabic-script IRIs vs ASCII transliteration — **open question** (§11); ASCII-only policy (§3.1) would extend to transliteration |
| Dates on evidence | ISO 8601 unchanged; display per locale |

---

## 9. Layout tolerance (French runs 15–20% longer)

### 9.1 Growth policy

FR copy is budgeted at **+15–20% typical, +25% worst case** against EN (design doc §3.5.4 encodes the 1.25× test rule). Growth is absorbed by **more lines at the same measure** — never wider measures, smaller type, or tighter spacing. The spacing ladder (design doc §2.3: 4/8/12/16/24/32/48/64/96/128/160/192) is **locale-invariant**: spacing is a property of the layout system, not of the language.

### 9.2 Tolerance rules mapped to the 4/8 ladder

| Token | Value | Locale-tolerance rule |
|---|---|---|
| `space-4` (4) | micro icon↔dot gaps | unchanged both locales (icons don't grow) |
| `space-8` (8) | inline label↔dot, button icon gap | unchanged; FR button labels wrap *below* the icon row, gap preserved |
| `space-16` (16) | default inline gap, label→title | unchanged; FR label wraps to 2 lines → title moves down with the flow |
| `space-24` (24) | title→body in cards | unchanged |
| `space-32` (32) | card padding (`p-8`), grid gaps | **FR stat-band keys reserve 32px (2×16px line-height) label height** so 2-line FR keys don't shift values across cards |
| `space-48/64` (48/64) | section header → content | unchanged; sections grow vertically by whole line multiples (line-heights are multiples of 4 — design doc §2.3 rule) |
| ≥ `space-96` (96+) | section padding | unchanged — vertical breathing absorbs FR paragraph growth |

Consequences (binding):

1. **No fixed row heights** — grid rows are `auto`; component heights are `min-h` (multiples of 8): FR strings grow them, never clip them.
2. **Measures are maxima** — editorial measure 720px for both languages, never widened for FR (design doc §3.5.4).
3. **No per-locale CSS** — one stylesheet; growth is absorbed by flow, not by locale-switched spacing/type values.
4. Line-heights stay multiples of 4 per locale — the 8px baseline grid holds under FR growth.

### 9.3 No-truncation policy

| Element | Policy |
|---|---|
| CTAs / buttons / links / nav items | **never truncated** — wrap (design doc §3.5.2: no `whitespace-nowrap` on labels > 3 EN words; label budget EN ≤ 3 words, FR ≤ 5) |
| Headings (any level) | never truncated, never clamped |
| Labels, chips, breadcrumb current page | never truncated; breadcrumb wraps to 2 lines at mobile, then middle-collapse ("…") beyond 4 segments |
| Card body copy (caption role) | `line-clamp-2` permitted (design-doc sanctioned), `line-clamp-3` maximum, only in card/tile body descriptions |
| Table cells, mono hash chips | only sanctioned single-line `truncate` contexts (data, not prose) |
| Meta title/description | truncated *in search snippets* by engines — design §6.2 so the head keyword survives the tail loss |

### 9.4 Per-locale visual verification

A container is valid only if it renders the FR string at 1.25× EN length without horizontal overflow or text collision (design doc §3.5.4 test rule); automated in §10 (screenshot + `scrollWidth` overflow probe at 375/1280/1920).

---

## 10. Localization QA checklist and tooling

### 10.1 Tooling

| Check | Tool / implementation | Failure behavior |
|---|---|---|
| i18n key parity | CI diff of EN/FR message-catalog key sets (missing, extra, duplicate keys) | block |
| Message syntax | ICU MessageFormat parser on all catalogs | block |
| Length lint (UI strings) | `len(FR)/len(EN)` — warn ≥ 1.35, fail ≥ 1.5 for buttons/labels/nav; fail ≥ 1.4 for headings | warn → fail by class |
| Glossary enforcement | lint FR copy + metadata against terminology DB: banned anglicisms (`cryptage`, `évidence`, `test de pénétration`, `firewall` in prose, `crypté`…) and mandatory pairs (constat, fiche de preuve, RSSI…) | block |
| hreflang validator (build-time) | cluster reciprocity, `x-default` presence, absolute URLs, valid codes, no dead alternates, HTML↔sitemap agreement | block |
| Sitemap validator | every published page pair appears in both locale sitemaps; no console/login/root URLs; lastmod real | block |
| Link parity crawler | every internal link target resolves in both locales | block |
| Visual length check | Playwright: both locales × 375/1280/1920; `document.documentElement.scrollWidth > window.innerWidth` overflow probe + 1.25× synthetic FR strings | block |
| Per-locale Lighthouse | separate runs for `/en/…` and `/fr/…` representative pages; same performance/accessibility budgets for both — FR pages are not allowed a lower bar | warn |
| Intl snapshot tests | date/number/plural/list formatting fixtures per locale (incl. the 0-constat singular case) | block |
| Negotiation matrix | §2.4 table as automated integration test (incl. loop detection: max 1 redirect from `/`, zero redirects from locale pages) | block |
| og/JSON-LD checks | `og:locale` values from OGP list; `inLanguage` present; ISO 8601 dates | block |
| `lang` attribute check | `<html lang>` matches path prefix on every page (a11y: screen-reader voice switching) | block |

### 10.2 Pre-publish checklist (per page pair, human-runnable)

1. [ ] EN authored with honesty label; FR draft passed human validation (no raw machine translation).
2. [ ] Native FR review signed off (register, typography §7.5, plural forms).
3. [ ] Terminology lint clean; VAR terms match glossary resolutions.
4. [ ] Key/heading parity green; internal links resolve in both locales.
5. [ ] hreflang cluster emitted identically from both pages; canonicals self.
6. [ ] Title/meta within per-locale budgets; og:locale + alternate set.
7. [ ] JSON-LD present per locale, `inLanguage` correct, dates ISO.
8. [ ] 1.25× FR length test passes on all new components; no truncation introduced.
9. [ ] Formats verified via Intl snapshots (dates, decimals, plurals, lists).
10. [ ] Both sitemaps regenerated; Search Console hreflang report error-free after 48 h.
11. [ ] Development-stage honesty wording intact in both languages (no capability inflation in translation).
12. [ ] Register audit: no *tu*, no exclamations, no banned superlatives (§7.6).

---

## 11. References, coordination notes, open questions

### 11.1 External references cited

| Topic | Source |
|---|---|
| hreflang, x-default, sitemap/HTML methods, crawler reachability | https://developers.google.com/search/docs/specialty/international/localized-versions |
| Canonicalization / duplicate URL consolidation | https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls |
| Sitemap build + hreflang in sitemaps | https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap ; https://www.sitemaps.org/protocol.html |
| URL construction guidance | https://developers.google.com/search/docs/fundamentals/seo-starter-guide |
| `Accept-Language` (RFC 9110) | https://www.rfc-editor.org/rfc/rfc9110 ; MDN: https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Accept-Language |
| HTTP content negotiation | https://developer.mozilla.org/en-US/docs/Web/HTTP/Content_negotiation |
| Language tags (BCP 47) | https://www.rfc-editor.org/info/bcp47 ; https://www.w3.org/International/articles/language-tags/ |
| `lang` / `dir` attributes | https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/lang ; https://html.spec.whatwg.org/multipage/dom.html#attr-dir |
| CSS logical properties | https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_logical_properties_and_values ; https://drafts.csswg.org/css-logical/ |
| Intl API family | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl |
| ANSSI glossary / CERT-FR | https://www.ssi.gouv.fr/agence/glossaire/ ; https://www.cert-ssi.gouv.fr/ |
| Official French IT vocabulary (JORF 2019) | https://www.legifrance.gouv.fr |
| Québec GDT | https://gdt.oqlf.qc.ca/ |
| Morocco CNDP / France CNIL | https://www.cndp.ma ; https://www.cnil.fr |
| Open Graph locale values | https://ogp.me/ |
| schema.org `inLanguage` | https://schema.org/inLanguage |

**Verification note:** URLs are cited from the official documentation sets above at writing time; re-verify (and re-resolve moved pages) at implementation. GDT/ANSSI entries are cited at corpus level — per-entry deep links rot; the terminology DB must record the checked entry, date, and reviewer.

### 11.2 Coordination notes (conflicts with sibling workstreams — founder to resolve)

| # | Conflict | Documents | Decision needed |
|---|---|---|---|
| 1 | Locale scheme: `/en/`+`/fr/`+negotiating root (this doc) vs EN-at-root+`/fr` (both siblings) | this doc §1.1; `02-seo-strategy.md` §5; `03-information-architecture.md` §4.1 | pick one; whichever wins, hreflang matrix §1.2 applies unchanged |
| 2 | FR knowledge-section slug: `savoir` (SEO doc) vs label *Connaissances* (this doc §7.1) | `02-seo-strategy.md` §5; this doc §7.1 | one canonical word for slug + label |
| 3 | x-default target under sibling scheme (→ EN root) vs this doc (→ `/en/` page) | same set | collapses with decision 1 |

### 11.3 Open questions

1. Root negotiation: pure 302 vs a 200 language-selector page at `/` with auto-advance (Google's classic x-default-selector pattern) — decided 302 here; revisit on bot-loop evidence.
2. Geo-signal legality/privacy posture for the weak tiebreaker (server-side, ephemeral) — confirm with counsel (CNDP/CNIL).
3. Arabic slugs: Arabic-script IRIs vs ASCII transliteration (§8.2) — decide when `/ar/` is funded.
4. `alternateName` FR for the organization brand (*Harch Sécurité*?) — brand decision; default is no translation of the brand name.
5. Terminology DB storage format and ownership (CSV in docs vs CMS) — build-time engineering choice; the lint depends on it (§10.1).
6. Future `en-GB`/`en-US` or regional splits (e.g., a Quebec page later) — out of scope; the architecture permits adding `fr-CA` clusters without moving `/fr/`.
