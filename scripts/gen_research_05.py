#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_research_05.py — Task 5 (research subagent) — EN/FR localization architecture.

Builds /home/z/my-project/research/05_localization.json (synthesis + spec only).
Rules honored:
- No fabricated facts; unknowns marked TBD-FROM-CLIENT / ESTIMATE.
- Filesystem only; JSON output (ensure_ascii=False, indent=2).
- Title/meta-description examples are auto-length-audited against budgets.
- Glossary count asserted within 80..120.

Run: python3 /home/z/my-project/scripts/gen_research_05.py
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

OUT_PATH = Path("/home/z/my-project/research/05_localization.json")

# --------------------------------------------------------------------------- #
# meta
# --------------------------------------------------------------------------- #

META = {
    "task_id": "5",
    "task": "EN/FR localization architecture: URL strategy, metadata, content rules, glossary, workflow, legal notes, QA checklist",
    "researched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "sources": [
        {
            "name": "Google Search Central — Localized versions of your pages (hreflang, x-default, language switcher)",
            "url": "https://developers.google.com/search/docs/specialty/international/localized-versions",
            "verification": "FETCHED 200 from sandbox; verified statements: x-default is the fallback for unmatched languages, 'especially on language/country selectors or auto-redirecting home pages'",
            "used_for": "strategy.hreflang, strategy.geolocation_policy",
        },
        {
            "name": "Google Search Central — Managing multi-regional and multilingual sites",
            "url": "https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites",
            "verification": "FETCHED 200 from sandbox; verified statements: 'Avoid automatically redirecting users from one language version of a site to another', 'Don't use IP analysis to adapt content', distinct URLs per language version + hreflang/sitemap annotation",
            "used_for": "strategy.geolocation_policy, strategy.url_structure",
        },
        {
            "name": "CERT-FR (cert.ssi.gouv.fr) — ANSSI's computer emergency response team site",
            "url": "https://www.cert.ssi.gouv.fr/",
            "verification": "FETCHED 200 from sandbox; attested on homepage: 'rançongiciels', 'hameçonnage', 'vulnérabilité(s)', 'intrusion sur un système d'information'; also documents the ASCII-transliterated FR slug convention (e.g. /les-bons-reflexes-en-cas-dintrusion-sur-un-systeme-dinformation/)",
            "used_for": "content_rules.slug policy, glossary attestations",
        },
        {
            "name": "ANSSI glossary (cyber.gouv.fr/glossaire)",
            "url": "https://www.cyber.gouv.fr/glossaire",
            "verification": "NOT FETCHED — site behind bot protection (Incapsula stub, 212 bytes; same for legacy www.ssi.gouv.fr/glossaire/). Cited as the canonical FR cybersecurity glossary; term-level verification to be completed by the FR reviewer at build time",
            "used_for": "glossary verification target",
        },
        {
            "name": "CNIL — Site web, cookies et autres traceurs",
            "url": "https://www.cnil.fr/fr/cookies-et-autres-traceurs",
            "verification": "FETCHED 200 from sandbox; attested terminology 'cookies et autres traceurs', 'durées de conservation' guidance links, and CNIL's own hreflang usage; consent doctrine specifics (prior consent, refusal as easy as acceptance) to be re-verified with counsel",
            "used_for": "legal_notes.cnil_cookies",
        },
        {
            "name": "CLDR Supplemental — Language Plural Rules chart",
            "url": "https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html",
            "verification": "FETCHED 200 from sandbox; verified: French has two cardinal categories ('one' / 'other'; 'one' includes 0 and 1)",
            "used_for": "workflow.string_management.plural_rules",
        },
        {
            "name": "Wikipedia (fr) — Espace insécable (French typography conventions)",
            "url": "https://fr.wikipedia.org/wiki/Espace_ins%C3%A9cable",
            "verification": "FETCHED 200 from sandbox; verified: espace fine insécable before ; ? ! (and as thousands separator, between number and unit, before % and €); espace insécable before : and inside « guillemets »; NBSP commonly substituted for the fine; Canadian conventions differ (often no space before ; ? !)",
            "used_for": "content_rules.french_typography, legal_notes.fr_variants",
        },
        {
            "name": "W3C Internationalization — Declaring the language of a page",
            "url": "https://www.w3.org/International/questions/qa-html-lang-first.en",
            "verification": "NOT FETCHED (HTTP 403 from sandbox); cited as reference for <html lang> rules",
            "used_for": "strategy.markup_rules",
        },
        {
            "name": "W3C / BCP 47 — Language tags in HTML and XML",
            "url": "https://www.w3.org/International/articles/language-tags/",
            "verification": "NOT FETCHED (HTTP 403 from sandbox); cited as reference for generic 'en'/'fr' tags and later fr-FR/fr-CA splitting",
            "used_for": "strategy.hreflang.value_policy",
        },
        {
            "name": "Imprimerie nationale — Lexique des règles typographiques à l'usage des rédacteurs",
            "url": "https://www.larousse.fr/encyclopedie/divers/lexique_des_regles_typographiques/118209 (print reference; not fetched)",
            "verification": "REFERENCE (print); primary French typographic authority behind the non-breaking space rules",
            "used_for": "content_rules.french_typography",
        },
        {
            "name": "Office québécois de la langue française — Banque de dépannage linguistique",
            "url": "https://bdl.oqlf.gouv.qc.ca/",
            "verification": "REFERENCE (not fetched); evidence for FR-CA variant vocabulary (courriel, maliciel, infonuagique)",
            "used_for": "legal_notes.fr_variants, glossary FR-CA caveats",
        },
    ],
    "method": "Desk synthesis by research subagent (Task 5) with light web verification from the sandbox: reference pages fetched with curl; per-source verification status recorded in meta.sources (FETCHED-200 with attested content vs NOT-FETCHED/bot-blocked). Terminology: FR renderings cross-checked against live CERT-FR content (attested: rançongiciel, hameçonnage, vulnérabilité, intrusion sur un système d'information); the ANSSI glossary is cited as the canonical check but was bot-protected from the sandbox — term-level verification is assigned to the native-FR security-specialist reviewer in workflow.review_loop. Typography verified against the French 'Espace insécable' reference; plural behavior verified against CLDR. No facts about Harch Security beyond the shared project context are asserted: {domain} placeholder used; market/geography/currency/legal-structure items marked TBD-FROM-CLIENT; the Morocco/francophone hypothesis is treated as unconfirmed. Title/meta-description examples are illustrative templates and are auto-counted by this script (example_chars).",
}

# --------------------------------------------------------------------------- #
# strategy
# --------------------------------------------------------------------------- #

STRATEGY = {
    "url_structure": {
        "locale_prefixes": ["en", "fr"],
        "domain": "TBD-FROM-CLIENT — the placeholder {domain} is used in every example URL",
        "pattern": "https://{domain}/{locale}/{section}/{slug}/ — lowercase, trailing slash, HTTPS only; locale ALWAYS part of the URL (crawlable, shareable); never locale-by-cookie or query string",
        "slug_policy": [
            "Slugs are localized per tree (EN slug and FR slug carry the same meaning in each language, not identical strings)",
            "FR slugs are ASCII-transliterated: accents dropped (é→e, à→a), apostrophes dropped (d'intrusion→dintrusion) — convention attested on CERT-FR URLs (meta.sources)",
            "Every page has a stable page-ID; an explicit locale-pair map resolves the twin URL (never naive prefix substitution — slugs differ between trees)",
            "Insights/glossary/tool slugs follow the same localized, transliterated rule; renames use 301 within the SAME locale only, with the pair map updated in lockstep",
        ],
        "examples": [
            {"page": "home", "en": "/en/", "fr": "/fr/"},
            {"page": "services hub", "en": "/en/services/", "fr": "/fr/services/"},
            {"page": "service detail", "en": "/en/services/penetration-testing/", "fr": "/fr/services/tests-dintrusion/"},
            {"page": "industries hub", "en": "/en/industries/", "fr": "/fr/secteurs/"},
            {"page": "industry detail", "en": "/en/industries/financial-services/", "fr": "/fr/secteurs/services-financiers/"},
            {"page": "insights article", "en": "/en/insights/{slug}/", "fr": "/fr/insights/{slug-fr}/"},
            {"page": "glossary term", "en": "/en/glossary/zero-day/", "fr": "/fr/glossaire/zero-day/"},
            {"page": "tool", "en": "/en/tools/{slug}/", "fr": "/fr/outils/{slug-fr}/"},
            {"page": "about", "en": "/en/about/", "fr": "/fr/a-propos/"},
            {"page": "contact", "en": "/en/contact/", "fr": "/fr/contact/"},
            {"page": "legal — privacy", "en": "/en/legal/privacy/", "fr": "/fr/mentions-legales/confidentialite/"},
        ],
        "examples_note": "FR section names (Secteurs, À propos, Mentions légales) are proposals — 'Industries' in FR means the manufacturing sector, hence the FR-CA-compatible 'Secteurs' suggestion; final labels/slugs TBD-FROM-CLIENT content team. The Insights FR label (Analyses / Publications / Perspectives) is TBD-FROM-CLIENT.",
        "scale_note": "≤200 pages per locale → each tree fits a single sitemap file (XML limit 50k URLs/file) and a shallow, crawler-friendly URL tree.",
        "root_url_behavior": "GET / returns HTTP 302 (temporary — never 301, so negotiation stays re-evaluable) to: (1) cookie target if harch_site_lang exists → (2) else best Accept-Language match (fr* or en*, quality-weighted, prefix match allowed) → (3) else the default locale. Deep links under /en/ or /fr/ always serve the locale encoded in the URL (HTTP 200) — never redirected.",
    },
    "default_locale": {
        "options": [
            {
                "option": "fr-default (francophone-first positioning)",
                "pros": [
                    "Matches the working hypothesis of a francophone-first market (user timezone suggests Morocco/francophone — UNCONFIRMED; geography TBD-FROM-CLIENT)",
                    "Root lands francophone buyers on their register (formal, vouvoiement) — trust signal for French-speaking decision-makers",
                    "Aligns naturally with CNIL-style cookie culture and RGPD terminology in FR legal copy",
                ],
                "cons": [
                    "If the real buyer mix is international/global enterprise, an EN root reads more neutral",
                    "Industry vocabulary skews English; some technical buyers default to EN",
                ],
            },
            {
                "option": "en-default (international-first positioning)",
                "pros": [
                    "English is the lingua franca of the cybersecurity industry; neutral for global partners/press",
                    "Simpler if the content team drafts in EN first",
                ],
                "cons": [
                    "Francophone-first visitors need one extra interaction (mitigated by root Accept-Language negotiation + switcher)",
                    "Feels foreign in a French-first market",
                ],
            },
        ],
        "recommendation": "fr-default — CONDITIONAL on the client confirming a francophone-primary market; flip to en-default if the client confirms international-first positioning. Implementation is identical either way (a config value driving the root redirect and Accept-Language fallback).",
        "rationale": "Because locale lives in the URL and both trees are fully indexed via hreflang, the default-locale choice carries low risk either way; it only steers the root redirect and the unmatched-Accept-Language fallback. With an unconfirmed-but-plausible francophone-first market, FR-default maximizes local resonance at near-zero technical cost.",
        "decision": "TBD-FROM-CLIENT — confirm with client at kickoff (primary market, buyer language(s), expansion plans). Do NOT assert the Morocco/francophone hypothesis as fact.",
        "impact_scope": "Root-URL 302 target + fallback for unmatched Accept-Language. hreflang trees are fully indexed regardless of which default is chosen.",
    },
    "hreflang": {
        "values": ["en", "fr", "x-default"],
        "value_policy": "Generic language tags (no region subtag) while the site has exactly one English and one French variant. If a FR-CA tree is added later, switch to fr-FR + fr-CA hreflang values (generic 'fr' fallback considerations apply) — see legal_notes.fr_variants and strategy.open_decisions.",
        "matrix": [
            {"hreflang": "en", "url": "https://{domain}/en/{path}", "applies": "English page URL — self-referential entry on EN pages, alternate entry on FR pages"},
            {"hreflang": "fr", "url": "https://{domain}/fr/{path-fr}", "applies": "French page URL — self-referential entry on FR pages, alternate entry on EN pages"},
            {"hreflang": "x-default", "url": "https://{domain}/", "applies": "Root URL (locale negotiator: cookie → Accept-Language → default). Verified guidance (Google, fetched — meta.sources): x-default is the fallback for users who don't match any listed language, 'especially on language/country selectors or auto-redirecting home pages'."},
        ],
        "example_cluster": {
            "page": "service detail — penetration testing",
            "on_en_page": [
                '<link rel="alternate" hreflang="en" href="https://{domain}/en/services/penetration-testing/">',
                '<link rel="alternate" hreflang="fr" href="https://{domain}/fr/services/tests-dintrusion/">',
                '<link rel="alternate" hreflang="x-default" href="https://{domain}/">',
            ],
            "on_fr_page": "identical cluster (bidirectional; self-referential entry required on both pages)",
        },
        "rules": [
            "Every page pair carries the full cluster (en + fr + x-default) identically on BOTH pages; absolute URLs on the canonical host/scheme",
            "hreflang hrefs must exactly equal the canonical URL of the target page",
            "Single mechanism: head <link> cluster (chosen). Do not also duplicate hreflang inside sitemaps — Google accepts either method; mixing both invites maintenance drift. (Head links keep sitemaps simple; sitemap-based xhtml:link is the documented fallback if the CMS cannot emit head links.)",
            "Intentionally unpaired pages (e.g., an FR-only legal page) carry NO alternate links — just their self-canonical; the switcher falls back to the other locale's section hub",
            "Validate with Google Search Console (International Targeting) and a live bidirectional check before launch, after launch, and after any IA/URL change",
        ],
    },
    "canonical_rules": [
        "Every page self-canonicalizes (absolute URL, HTTPS, canonical host, trailing slash per pattern) — both trees, always",
        "NEVER cross-locale canonicals: /fr/x must never canonicalize to /en/x — locale variants are distinct resources; hreflang (not canonical) expresses their relation; a cross-locale canonical would deindex the other tree",
        "Neither tree is ever noindexed; robots.txt must not block either tree",
        "Consolidate host/scheme first: http→https and www/apex→one canonical host via 301; trees stay stable afterwards",
        "Query parameters (UTM, filters) are stripped from canonicals; filtered/faceted views handled case-by-case by SEO at build (TBD)",
        "Renamed slugs use 301 within the SAME locale only, and the locale-pair map is updated for both trees in lockstep so hreflang never points at a redirect",
    ],
    "sitemaps": {
        "files": [
            {"file": "/sitemap.xml", "role": "index referencing the two locale sitemaps"},
            {"file": "/sitemap-en.xml", "role": "all /en/ URLs (≤200 URLs, well under the 50k/file limit)"},
            {"file": "/sitemap-fr.xml", "role": "all /fr/ URLs (≤200 URLs)"},
        ],
        "rules": [
            "Referenced from robots.txt (Sitemap: lines for all three files) and submitted in Google Search Console + Bing Webmaster per property",
            "Each <url> carries <loc> and truthful <lastmod> (only meaningful content updates — search engines ignore fake lastmod)",
            "<loc> values exactly match canonical URLs (host, scheme, trailing slash)",
            "hreflang stays in head links (single mechanism — see hreflang.rules); sitemaps remain loc+lastmod only",
            "Regenerate at least weekly / on publish; a monthly parity check compares URL counts per locale (unpaired pages appear only in their own locale's sitemap)",
        ],
    },
    "language_switcher": {
        "url_mapping": "Explicit page-ID → locale-URL pair map (slugs differ between trees; never naive prefix substitution). Fallback when a twin doesn't exist (intentionally-unpaired page): link to the same section hub in the target locale — never a 404, never a silent dump to the other locale's homepage.",
        "ui": [
            "Label written in the TARGET language's own name: 'Français' on EN pages, 'English' on FR pages",
            "NO flag icons — flags represent countries, not languages (ambiguous across Morocco/France/Canada); text labels only",
            "Placement: header (persistent) + footer; keyboard/screen-reader accessible; links carry hreflang + rel='alternate'; aria-label in the page language ('Lire cette page en français' / 'Read this page in English')",
        ],
        "choice_persistence": {
            "cookie": "harch_site_lang=en|fr — Secure; SameSite=Lax; Path=/; Max-Age 15552000 (180 days); set ONLY on explicit user action (switcher click or banner choice), never on passive detection",
            "scope": "Read ONLY to pick the root-URL 302 target. Deep links always serve the URL's own locale; the cookie never rewrites content under /en/ or /fr/.",
            "privacy_note": "Single-purpose functional cookie (language preference): no profiling, no personal data, no sharing. Disclosed in the cookie/privacy policy. Candidate for the 'strictly necessary' consent exemption — classification REQUIRES-LEGAL-REVIEW.",
        },
        "mismatch_suggestion": "Optional non-blocking banner when Accept-Language mismatches the page locale and no cookie exists ('Cette page est aussi disponible en français' / 'This page is also available in English'): dismissible (sessionStorage), never a redirect. Aligns with verified Google guidance: 'Avoid automatically redirecting users from one language version of a site to another' (fetched — meta.sources).",
    },
    "geolocation_policy": {
        "decision": "No forced IP/geolocation-based redirects anywhere on the site.",
        "only_negotiation_point": "The root URL '/' — cookie → Accept-Language → default locale, via HTTP 302. Nothing else redirects by geography.",
        "rationale": [
            "Verified Google Search Central guidance (fetched — meta.sources): 'Avoid automatically redirecting users from one language version of a site to another' and 'Don't use IP analysis to adapt content'",
            "Geo is a poor proxy for language: Morocco, France, Belgium, Canada are multilingual markets; VPN/traveling users would be mis-served",
            "Crawlers fetch from non-local IPs; forced geo-redirects put indexation of the locale trees at risk",
            "Deep-link integrity: URLs shared in chat/e-mail/SOC tools must open in the exact locale they encode",
            "Clean analytics: locale-in-URL is a self-declared audience signal; auto-redirects muddy attribution",
        ],
        "allowed_alternatives": [
            "Manual language switcher (explicit user action)",
            "One-time dismissible suggestion banner (client-side, no redirect)",
            "Root-only negotiation (HTTP 302 at '/')",
        ],
    },
    "markup_rules": [
        "<html lang='en'> / <html lang='fr'> — correct value on every page of the tree; lang only overridden inline for foreign-language quotations",
        "UTF-8 end-to-end: HTTP Content-Type charset, <meta charset='utf-8'>, database, sitemaps, feeds, transactional e-mail",
        "hreflang cluster in <head> on every paired page (see hreflang.rules)",
        "Human dates marked up <time datetime='2025-06-12'> around the locale-formatted visible text (12 juin 2025 / June 12, 2025)",
        "No client-side JS locale swapping of SEO content — each URL server-renders its own locale",
        "Localized 404/403/500 templates with the switcher and site search; error pages match the tree's language",
    ],
    "open_decisions": [
        "Default locale (fr vs en) — TBD-FROM-CLIENT; recommendation: fr-default conditional (see default_locale)",
        "Site domain — TBD-FROM-CLIENT ({domain} placeholder used throughout)",
        "FR variant (FR-FR vs FR-CA vs both) — TBD-FROM-CLIENT; working assumption FR-FR (ESTIMATE)",
        "Currency + market-specific formats (phone/address) — TBD-FROM-CLIENT",
        "FR top-level nav labels & final slugs — TBD-FROM-CLIENT content team (proposals in url_structure.examples_note)",
        "og:locale territory for EN tree (en_US vs en_GB…) — TBD-FROM-CLIENT once EN target markets are pinned",
        "Whether '/' serves a real language-chooser page (affects x-default target choice) — recommendation stands: x-default → '/' negotiator",
    ],
}

# --------------------------------------------------------------------------- #
# metadata
# --------------------------------------------------------------------------- #

TITLE_FORMULAS = [
    {
        "page_type": "home",
        "budget": {"en": 60, "fr": 70},
        "formula": {"en": "{Brand} | {one-line value proposition}", "fr": "{Marque} | {promesse en une phrase}"},
        "example": {
            "en": "Harch Security | Cybersecurity services you can trust",
            "fr": "Harch Security | Services de cybersécurité de confiance",
        },
    },
    {
        "page_type": "service",
        "budget": {"en": 60, "fr": 70},
        "formula": {"en": "{Service} Services | {Brand}", "fr": "{Service} | {Marque}"},
        "example": {
            "en": "Penetration Testing Services | Harch Security",
            "fr": "Tests d'intrusion | Harch Security",
        },
    },
    {
        "page_type": "industry",
        "budget": {"en": 60, "fr": 70},
        "formula": {"en": "Cybersecurity for {Industry} | {Brand}", "fr": "Cybersécurité pour {secteur} | {Marque}"},
        "formula_note_fr": "Sector-name agreement: 'pour le secteur bancaire' / 'pour les services financiers' — check gender/number per sector name.",
        "example": {
            "en": "Cybersecurity for Banking & Finance | Harch Security",
            "fr": "Cybersécurité pour la banque et la finance | Harch Security",
        },
    },
    {
        "page_type": "guide (insights article)",
        "budget": {"en": 60, "fr": 70},
        "formula": {"en": "{Topic}: {Angle} | {Brand}", "fr": "{Sujet} : {angle} | {Marque}"},
        "formula_note_fr": "Non-breaking space before the French colon in the rendered title.",
        "example": {
            "en": "Ransomware Defense: What Actually Works | Harch Security",
            "fr": "Rançongiciels : comment se défendre | Harch Security",
        },
    },
    {
        "page_type": "glossary term",
        "budget": {"en": 60, "fr": 70},
        "formula": {"en": "{Term}: Definition | {Brand}", "fr": "{Terme} : définition | {Marque}"},
        "example": {
            "en": "Zero-Day: Definition and Context | Harch Security",
            "fr": "Zero-day : définition et enjeux | Harch Security",
        },
    },
    {
        "page_type": "tool",
        "budget": {"en": 60, "fr": 70},
        "formula": {"en": "{ToolName} — Free {ToolType} | {Brand}", "fr": "{Nom de l'outil} — {type} gratuit | {Marque}"},
        "example": {
            "en": "Free Ransomware Readiness Check | Harch Security",
            "fr": "Test gratuit de résilience aux rançongiciels | Harch Security",
        },
    },
    {
        "page_type": "contact",
        "budget": {"en": 60, "fr": 70},
        "formula": {"en": "Contact {Brand} | {CTA}", "fr": "Contactez {Marque} | {CTA}"},
        "example": {
            "en": "Contact Harch Security | Talk to an Expert",
            "fr": "Contactez Harch Security | Parlons de votre sécurité",
        },
    },
    {
        "page_type": "legal",
        "budget": {"en": 60, "fr": 70},
        "formula": {"en": "{Legal page} | {Brand}", "fr": "{Page juridique} | {Marque}"},
        "example": {
            "en": "Privacy Policy | Harch Security",
            "fr": "Politique de confidentialité | Harch Security",
        },
    },
]

META_DESCRIPTIONS = [
    {
        "page_type": "home",
        "budget": 155,
        "formula": {"en": "{Brand} delivers {service categories} for {audience}. {Differentiator}. {CTA}.", "fr": "{Marque} conçoit {catégories de services} pour {audience}. {Différenciateur}. {CTA}."},
        "example": {
            "en": "Harch Security delivers offensive and defensive cybersecurity services for demanding organizations. Explore services, industries and insights.",
            "fr": "Harch Security conçoit des services de cybersécurité offensifs et défensifs pour les organisations exigeantes. Découvrez nos services et publications.",
        },
    },
    {
        "page_type": "service",
        "budget": 155,
        "formula": {"en": "{What it covers} — {scope, methodology, deliverables} and {CTA}.", "fr": "{Ce que couvre le service} — {périmètre, méthodologie, livrables} et {CTA}."},
        "example": {
            "en": "See the scope, methodology and deliverables of our penetration testing engagements — then book a scoping call.",
            "fr": "Découvrez le périmètre, la méthodologie et les livrables de nos tests d'intrusion, puis planifiez un appel de cadrage.",
        },
    },
    {
        "page_type": "industry",
        "budget": 155,
        "formula": {"en": "{Security drivers and controls} for {industry} — and how {Brand} helps.", "fr": "{Enjeux et contrôles de sécurité} pour {secteur} — et notre accompagnement."},
        "example": {
            "en": "Security priorities, regulatory drivers and typical controls for banking and finance — and how our services map to them.",
            "fr": "Priorités de sécurité, exigences réglementaires et contrôles types pour la banque et la finance — et notre accompagnement.",
        },
    },
    {
        "page_type": "guide (insights article)",
        "budget": 155,
        "formula": {"en": "{What the reader gets} — {key subtopics} in one place.", "fr": "{Ce que le lecteur obtient} — {sous-thèmes clés}."},
        "example": {
            "en": "A practical playbook for ransomware readiness: prevention, detection, response and recovery, in one place.",
            "fr": "Guide pratique de résilience face aux rançongiciels : prévention, détection, réponse et rétablissement.",
        },
    },
    {
        "page_type": "glossary term",
        "budget": 155,
        "formula": {"en": "Clear definitions and context for {audience}.", "fr": "Définitions claires et contextualisées pour {audience}."},
        "example": {
            "en": "Clear definitions and context for the security terms decision-makers actually encounter, written in plain language.",
            "fr": "Définitions claires et contextualisées des termes de cybersécurité que rencontrent les dirigeants, en langage clair.",
        },
    },
    {
        "page_type": "tool",
        "budget": 155,
        "formula": {"en": "{What the tool outputs} — {effort/time frame} — {access condition}.", "fr": "{Ce que produit l'outil} — {délai} — {condition d'accès}."},
        "example": {
            "en": "Run the free readiness check and get a prioritized action list in minutes. No sign-up required.",
            "fr": "Répondez au test gratuit et obtenez une liste d'actions priorisées en quelques minutes. Sans inscription.",
        },
    },
    {
        "page_type": "contact",
        "budget": 155,
        "formula": {"en": "{What to reach out about}. {What happens next}.", "fr": "{Sujets de contact}. {Ce qui se passe ensuite}."},
        "example": {
            "en": "Get in touch about your security priorities, projects or questions. A specialist will point you to the right next step.",
            "fr": "Écrivez-nous au sujet de vos priorités, projets ou questions en matière de sécurité. Un spécialiste vous orientera.",
        },
    },
    {
        "page_type": "legal",
        "budget": 155,
        "formula": {"en": "{What the page explains}: purposes, retention, rights.", "fr": "{Ce que la page explique} : finalités, durées de conservation, droits."},
        "example": {
            "en": "How personal data is collected, used and protected: purposes, retention periods and your rights.",
            "fr": "Comment vos données sont collectées, utilisées et protégées : finalités, durées de conservation et vos droits.",
        },
    },
]

METADATA = {
    "title_budgets": {
        "en": "≤60 characters (hard cap)",
        "fr": "≤70 characters (cap; French typically runs 15–25% longer — aim ≤60 when possible)",
        "note": "Search-result truncation is pixel-based (roughly 580–600px desktop); budgets are the project spec, not a search-engine limit. All example strings are auto-counted by the generator (example_chars).",
    },
    "title_formulas": TITLE_FORMULAS,
    "meta_description_budgets": "≤155 characters per locale (project spec); transcreated per locale, not mirrored.",
    "meta_descriptions": META_DESCRIPTIONS,
    "examples_note": "All examples are illustrative templates ({Brand} = 'Harch Security'); final copy TBD-FROM-CLIENT. French examples embed required typography (e.g., non-breaking space before ':' — rendered in copy even if invisible here).",
    "og_twitter": {
        "og_locale": {
            "en_page": "og:locale=en_US (conventional default while no EN market is pinned; en_GB possible — TBD-FROM-CLIENT)",
            "fr_page": "og:locale=fr_FR (fr_CA if a FR-CA tree is ever added — see legal_notes.fr_variants)",
            "alternate": "Each page also declares og:locale:alternate pointing to its twin's locale value",
        },
        "fields": [
            "og:title / og:description — locale-tailored (may mirror the page title; transcreated, never machine-mirrored)",
            "og:url — the per-locale canonical URL",
            "og:type — website (home/hubs) or article (insights)",
            "og:image — 1200×630; prefer text-free visuals so ONE asset serves both locales; if text-on-image is required, produce per-locale variants (and localized alt text)",
            "twitter:card=summary_large_image; twitter:title / twitter:description / twitter:image per locale; twitter handle TBD-FROM-CLIENT",
        ],
    },
    "structured_data": {
        "principles": [
            "JSON-LD per page; every block carries inLanguage ('en' or 'fr') matching the page",
            "Structured data must exactly reflect the visible locale content (Google requirement for FAQ-style rich results); never machine-translate markup strings",
            "Organization facts (address, phone, founding, social profiles) — TBD-FROM-CLIENT; never invent",
        ],
        "types": [
            {"type": "Organization", "usage": "home (both locales)", "notes": "name, per-locale url, logo, sameAs (social TBD), contactPoint with availableLanguage ['en','fr'] and areaServed TBD-FROM-CLIENT; a French alternate/legal name, if one exists, is TBD-FROM-CLIENT"},
            {"type": "Service", "usage": "service detail pages", "notes": "provider=Organization; serviceType in the page locale (e.g., 'test d'intrusion'); offers/areaServed TBD-FROM-CLIENT"},
            {"type": "FAQPage", "usage": "service & industry FAQs", "notes": "Question/Answer strings in the page locale ONLY; inLanguage set; visible FAQ content must match"},
            {"type": "BreadcrumbList", "usage": "all content pages", "notes": "localized breadcrumb names (Services / Services; Insights / {FR label TBD}); include inLanguage"},
            {"type": "Article / BlogPosting", "usage": "insights articles", "notes": "headline + datePublished/dateModified in ISO 8601; inLanguage; visible dates follow locale formats"},
            {"type": "WebSite + SearchAction", "usage": "locale homes (if site search)", "notes": "per-locale WebSite with inLanguage; search results scoped to the locale tree"},
            {"type": "WebPage / CollectionPage", "usage": "all pages", "notes": "inLanguage + isPartOf(WebSite)"},
        ],
        "example_organization_block_fr": {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": "Harch Security",
            "url": "https://{domain}/fr/",
            "inLanguage": "fr",
            "logo": "https://{domain}/logo.png",
            "contactPoint": {
                "@type": "ContactPoint",
                "contactType": "sales",
                "availableLanguage": ["fr", "en"],
            },
        },
    },
}

# --------------------------------------------------------------------------- #
# content_rules
# --------------------------------------------------------------------------- #

CONTENT_RULES = {
    "transcreation": {
        "principle": "FR copy is WRITTEN (transcreated) from an intent brief — never translated sentence-by-sentence. EN and FR are first-class publications; the FR tree is never labeled 'translation' in UI, metadata, or structured data.",
        "transcreator": "Native-FR transcreator with a cybersecurity portfolio (see workflow.review_loop).",
        "expansion_budget": "Plan FR ≈ +15–25% characters vs EN (ESTIMATE — common industry planning figure; validate per template) and design constrained components (nav items, buttons, cards, table headers, hero headlines) with +30–40% headroom; run pseudo-localization padding QA before delivery.",
        "cta_examples": [
            {"en": "Get started", "fr": "Commencer"},
            {"en": "Book a call", "fr": "Prendre rendez-vous"},
            {"en": "Learn more", "fr": "En savoir plus"},
            {"en": "See our services", "fr": "Découvrir nos services"},
            {"en": "Contact us", "fr": "Nous contacter"},
        ],
        "never": [
            "No machine translation published without human edit (MT drafts allowed internally only)",
            "No literal calques of EN idioms/headlines (see forbidden list below)",
            "Claims, statistics and certifications identical in substance across locales; only formatting differs",
            "FR SEO keywords come from separate FR keyword research (French users search in French — e.g., 'test d'intrusion', 'audit de cybersécurité', 'RSSI externalisé'); they are not literal EN keywords — actual keyword research TBD-FROM-CLIENT",
        ],
    },
    "voice_tone": {
        "en": {
            "register": "Precise, confident, active voice; concrete verbs and outcomes; plain language; explain jargon at first use; no fear-mongering, no hype.",
            "avoid": ["hype adjectives and superlatives", "scare tactics", "passive voice for actions the company owns"],
        },
        "fr": {
            "register": "Formal professional register; vouvoiement MANDATORY (never tutoiement in customer-facing copy); anglicisms banned in prose except glossary-sanctioned abbreviations (SOC, SIEM, EDR, RTO…); courtesy conventions in contact/legal contexts ('Veuillez…', 'Nous vous remercions…').",
            "avoid": [
                "casual hooks ('Envie d'en savoir plus ?' — too familiar for this register)",
                "untranslated 'compliance', 'monitoring', 'framework' (use conformité / supervision / référentiel)",
                "tutoiement anywhere in customer-facing copy"
            ],
        },
        "shared": [
            "One concept = one term per locale (the glossary is law)",
            "Confident-but-sober tone parity across locales; no jokes that exist in only one locale",
            "Explain any unexplained jargon on top-level pages; glossary cross-links"
        ],
    },
    "french_typography": [
        "espace fine insécable (U+202F) before ; ? ! — and as thousands separator, between number and unit, and before % and € (verified against fetched FR typography reference — meta.sources)",
        "espace insécable (U+00A0) before : and inside « guillemets » (after « and before »)",
        "Practical fallback: where tooling can't distinguish, a full NBSP (U+00A0) wherever French needs a non-breaking space is accepted common practice (documented substitution) — a BREAKABLE space is never acceptable in these positions",
        "Accents on capitals are mandatory: É À Ç È Ô Û — including ALL-CAPS headings, title tags and e-mail subjects ('ÉVITER', not 'EVITER')",
        "24-hour clock: '14 h 30' (fine non-breaking space around h) in body copy; '14h30' acceptable in dense UI — pick per component, stay consistent; never AM/PM in French copy",
        "Dates: '12 juin 2025' — month names lowercase, no comma; machine-readable via <time datetime='2025-06-12'>",
        "Numbers: decimal comma (1,5); non-breaking thousands separator (12 500); never a comma as thousands separator in FR",
        "Percent: '45 %' (non-breaking space) in FR; '45%' in EN",
        "Apostrophe: typographic ’ in rendered FR copy; guillemets « » primary, typographic “ ” only for nested quotes",
        "tiret cadratin (—) for incises; ranges written 'de 10 à 20' in FR prose (not 10–20)",
        "Units SI with non-breaking space ('24 Mo', '100 Mbit/s'); FR byte units Mo/Go/To vs EN MB/GB/TB",
    ],
    "formats": [
        {"field": "date (long)", "en": "June 12, 2025", "fr": "12 juin 2025"},
        {"field": "date (machine)", "en": "2025-06-12 (ISO 8601)", "fr": "2025-06-12 (ISO 8601)"},
        {"field": "time of day", "en": "14:30 (24-hour recommended for a security audience; 12-hour acceptable in prose)", "fr": "14 h 30 (espace fine insécable)"},
        {"field": "number", "en": "1,234.56", "fr": "1 234,56 (espace insécable)"},
        {"field": "percent", "en": "45%", "fr": "45 %"},
        {"field": "currency", "en": "TBD-FROM-CLIENT (e.g., MAD 1,250 / $1,250 / €1,250 once currency is decided)", "fr": "TBD-FROM-CLIENT (e.g., 1 250 MAD / 1 250 € — symbol after the amount, espace insécable)"},
        {"field": "phone", "en": "E.164 international format with digit grouping; domestic format per market TBD-FROM-CLIENT", "fr": "same E.164 with non-breaking space grouping; domestic format per market TBD-FROM-CLIENT"},
        {"field": "address block", "en": "market-specific format TBD-FROM-CLIENT", "fr": "market-specific format TBD-FROM-CLIENT (French convention: postal code before city)"},
        {"field": "byte units", "en": "MB / GB / TB", "fr": "Mo / Go / To"},
        {"field": "measurements", "en": "metric (international EN)", "fr": "metric (SI)"},
    ],
    "forbidden_in_fr_copy": [
        "test de pénétration (use: test d'intrusion)",
        "cryptage / encryptage / chiffrage (use: chiffrement)",
        "compliance left untranslated (use: conformité)",
        "monitoring (use: supervision)",
        "cadre for 'framework' (use: référentiel)",
        "ligne de base for 'baseline' (use: socle)",
        "porte arrière (use: porte dérobée)",
        "remplissage d'identifiants (use: bourrage d'identifiants)",
        "intelligence des menaces (use: renseignement sur les menaces)",
        "pare-feux (plural of pare-feu is invariable: des pare-feu)",
        "CISO / vCISO left in FR copy (use: RSSI / RSSI externalisé)",
        "GDPR left in FR copy (use: RGPD)",
        "tutoiement anywhere in customer-facing copy",
        "breakable spaces before : ; ! ? or outside « guillemets »",
        "accents stripped from capitals (EVITER instead of ÉVITER)",
    ],
}

# --------------------------------------------------------------------------- #
# workflow
# --------------------------------------------------------------------------- #

WORKFLOW = {
    "source_of_truth": {
        "recommended": "EN as the drafting/source locale for marketing content; FR produced via transcreation as a first-class publication. Exception: legal pages may be authored in FR first when French counsel drafts them (per-page source override).",
        "decision": "TBD-FROM-CLIENT — if the client's internal working language is French, invert the direction (FR source → EN transcreation); mechanics identical.",
        "content_model": "Stable page IDs; per-locale field sets; publication statuses (draft / review / approved / published); locale-parity flags ('paired' or 'intentionally-unpaired' with reason, which drives hreflang omission + switcher fallback).",
    },
    "string_management": {
        "framework": "i18n resource files per locale with ICU MessageFormat (or framework equivalent) for plurals/select; keys namespaced (nav.*, cta.*, form.*, errors.*, footer.*); no copy hardcoded in components.",
        "plural_rules": {
            "en_example": "{count, plural, one {# new alert} other {# new alerts}}",
            "fr_example": "{count, plural, =0 {aucune nouvelle alerte} one {# nouvelle alerte} other {# nouvelles alertes}}",
            "note": "French CLDR cardinal rules (verified — meta.sources): 'one' covers 0 AND 1, 'other' for 2+; the explicit =0 case exists only to render 'aucune' wording.",
        },
        "gender_agreement": [
            "Prefer epicene phrasings that avoid gendered participles: 'Connexion réussie' instead of 'Vous êtes connecté(e)'",
            "ICU select only when the user's grammatical gender is actually known; otherwise never",
            "Glossary carries gender notes for agreement in transcreated copy: une équipe rouge, la réponse aux incidents, le SOC, un rançongiciel",
        ],
        "interpolation": "Named placeholders only ({name}, {service}) — never positional; French reorders words. French non-breaking spaces (U+00A0 / U+202F) live INSIDE the FR strings themselves, never injected by code.",
        "qa_tooling": [
            "Pseudo-localization pass (pad +30%, force diacritics) before FR delivery to catch truncation early",
            "CI lint on FR resources: forbidden-literal list (see content_rules.forbidden_in_fr_copy) + glossary substitution rules (RSSI not CISO, RGPD not GDPR, chiffrement not cryptage)",
            "Per-component truncation budgets enforced in design tokens",
        ],
    },
    "review_loop": [
        "1. EN content approved by content owner, with an intent brief (audience, purpose, tone, constraints, meaning-to-preserve)",
        "2. FR transcreation by a professional native-FR transcreator with a cybersecurity portfolio",
        "3. Terminology & register review by a native-FR SECURITY SPECIALIST (dual competency): glossary conformance, typography (espaces insécables, guillemets, accented capitals), vouvoiement, no anglicisms",
        "4. Legal review for regulated copy (privacy, cookies, claims, testimonials) — REQUIRES-LEGAL-REVIEW",
        "5. Client-side reviewer sign-off (identity/roles TBD-FROM-CLIENT)",
        "6. Locale-parity publish gate: pages publish as pairs, or are explicitly flagged intentionally-unpaired (switcher fallback + hreflang omission apply)",
        "7. Post-publish spot-checks: hreflang cluster validation, SERP preview truncation, live template truncation, Search Console international targeting",
        "Feedback loop: reviewer deviations feed the glossary backlog; adjudicated quarterly by the glossary owner",
    ],
    "maintenance": [
        {"cadence": "weekly", "activity": "Search Console: hreflang / international-targeting errors; indexing per locale"},
        {"cadence": "monthly", "activity": "Locale-parity audit: page counts, sitemap diff, pair-map integrity, untranslated-page report"},
        {"cadence": "quarterly", "activity": "Glossary review board; terminology drift scan (CI forbidden-literal hits); cookie/legal copy re-check against CNIL news"},
        {"cadence": "per release", "activity": "String freeze 3 days before deploy; FR QA sign-off required"},
        {"cadence": "annually + on trigger", "activity": "Full legal review of both locales' legal pages; hreflang re-validation after IA/URL changes; 301 maps within-locale only"},
    ],
}

# --------------------------------------------------------------------------- #
# legal_notes
# --------------------------------------------------------------------------- #

LEGAL_NOTES = {
    "gdpr_rgpd": [
        "Applicability: collecting personal data from EU/FR visitors brings GDPR (RGPD) into play regardless of where the company is established (extraterritorial scope, Art. 3) — establishment/market TBD-FROM-CLIENT; applicability mapping REQUIRES-LEGAL-REVIEW",
        "Privacy policy per locale — written and reviewed by counsel in EACH language, not a literal translation; the FR version uses official RGPD terminology (données à caractère personnel, finalités, durées de conservation, base légale, délégué à la protection des données)",
        "Any cross-border data transfers (e.g., Morocco↔EU — geography UNCONFIRMED) may require transfer safeguards — REQUIRES-LEGAL-REVIEW, TBD-FROM-CLIENT",
        "Forms (contact, newsletter, tool downloads): localized privacy notice + lawful basis + consent wording at the point of collection",
    ],
    "cnil_cookies": [
        "If the audience includes France/EU: CNIL expectations for cookie consent — prior consent before non-essential traceurs, granular finalités, consent records, easy withdrawal, and refusal as easy as acceptance. Fetched CNIL page attests the terminology 'cookies et autres traceurs' (meta.sources); doctrine specifics REQUIRES-LEGAL-REVIEW",
        "Consent banner + cookie policy must exist per locale; FR banner copy REQUIRES-LEGAL-REVIEW by FR counsel (CNIL terminology: traceurs, finalités)",
        "Language-preference cookie (harch_site_lang) — candidate for the 'strictly necessary' consent exemption (no consent needed); classification REQUIRES-LEGAL-REVIEW; disclosed in the cookie policy regardless",
        "Consent state must survive locale switching — switching language must never re-prompt or reset consent",
    ],
    "fr_variants": {
        "decision": "TBD-FROM-CLIENT: FR-FR vs FR-CA vs both trees",
        "implications": [
            "Vocabulary diverges: FR-CA (Québec/OQLF register) uses courriel (e-mail), maliciel (malware), infonuagique (cloud), clavardage (chat), phrase de passe; FR-FR keeps e-mail, malware/logiciel malveillant, cloud",
            "Typography differs subtly: Canadian practice often omits the space before ; ? ! (per fetched reference — meta.sources) vs the French norm of non-breaking spaces",
            "Legal frameworks differ: RGPD/CNIL (EU) vs Québec Law 25 / CAI (which includes French-language service requirements for businesses operating in Québec)",
            "SEO: a second FR tree (fr-CA) doubles FR content cost; hreflang values become fr-FR + fr-CA with generic 'fr' fallback considerations",
            "Working assumption: FR-FR single 'fr' tree (ESTIMATE, pending client market data); hreflang stays generic 'fr' and the content model stays locale-neutral now so a fork remains possible",
        ],
    },
    "accessibility": [
        "Accessibility statement per locale: EN — WCAG 2.1 AA conformance statement; FR — RGAA 4.1 'déclaration d'accessibilité' (mandatory for French public bodies; best practice for private sites)",
        "European Accessibility Act (applicable since 28 June 2025 to certain services in the EU): applicability to this site REQUIRES-LEGAL-REVIEW",
        "Localization QA includes a screen-reader pass with a French TTS voice (diacritics/abbreviation pronunciation) and lang-attribute correctness per tree",
    ],
    "other": [
        "'Mentions légales' (FR legal notice) content — company registration identifiers (SIREN/RCS etc.) only if a French entity exists — corporate structure TBD-FROM-CLIENT; never template-invent identifiers",
        "Testimonials / awards / quantified claims: substantiation rules differ by market — REQUIRES-LEGAL-REVIEW if used",
    ],
}

# --------------------------------------------------------------------------- #
# qa_checklist (pre-launch, 15 items)
# --------------------------------------------------------------------------- #

QA_CHECKLIST = [
    {"id": "QA-01", "area": "routing", "check": "Every URL in both trees returns HTTP 200 with the correct locale's content; no EN content under /fr/ or vice versa; root '/' 302s per negotiation rules", "verify": "crawl both sitemaps; spot-check 10 URLs per tree"},
    {"id": "QA-02", "area": "hreflang", "check": "Every paired page carries the full bidirectional cluster (en + fr + x-default, self-referential); unpaired pages carry none; zero Search Console 'return tag' errors", "verify": "GSC International Targeting + live checker on 20 random pairs"},
    {"id": "QA-03", "area": "canonical", "check": "Self-canonical per locale; zero cross-locale canonicals; canonical URLs match hreflang hrefs and sitemap <loc> exactly (host/scheme/slash)", "verify": "crawl diff canonical vs sitemap vs hreflang"},
    {"id": "QA-04", "area": "sitemaps", "check": "sitemap-en.xml and sitemap-fr.xml valid XML, ≤200 URLs each, referenced by robots.txt and sitemap index; lastmod truthful", "verify": "XML validation + count report"},
    {"id": "QA-05", "area": "switcher", "check": "100% pair coverage on published pages; labels in target language; no flag icons; cookie persistence honored at root; deep links never redirected", "verify": "pair-map report + manual flow on 3 journeys"},
    {"id": "QA-06", "area": "truncation", "check": "FR strings pass the +30–40% expansion budget in nav, buttons, cards, table headers at every breakpoint; no clipped text", "verify": "visual QA on all key templates with real FR copy + pseudo-loc pass"},
    {"id": "QA-07", "area": "diacritics & typography", "check": "É è ç « » ’ render correctly in all fonts (and in e-mail/plain-text contexts); NBSP/U+202F present before : ; ! ? and inside guillemets; no mojibake; UTF-8 end-to-end", "verify": "rendering pass + string-level scan for breakable spaces before French punctuation"},
    {"id": "QA-08", "area": "locale formats", "check": "Dates (12 juin 2025 vs June 12, 2025), numbers (1 234,56 vs 1,234.56), percent (45 % vs 45%), 24 h times, byte units (Mo/Go vs MB/GB) all match the page locale", "verify": "template audit + spot-check 10 pages"},
    {"id": "QA-09", "area": "glossary consistency", "check": "Zero hits of forbidden literals in the FR tree ('test de pénétration', 'cryptage', 'compliance', 'CISO' in FR body, 'GDPR' in FR copy…) and required substitutions applied (RSSI, RGPD, chiffrement)", "verify": "CI lint run over FR content + reviewer sign-off"},
    {"id": "QA-10", "area": "forms", "check": "Validation/error messages, placeholders, required-field hints and success states in the page locale; phone/address field formats match the market (TBD-FROM-CLIENT)", "verify": "submit tests on contact + tool forms in both locales"},
    {"id": "QA-11", "area": "legal pages", "check": "Privacy, terms, cookie policy present per locale, versioned, with correct internal links; REQUIRES-LEGAL-REVIEW sign-off recorded before publish", "verify": "legal reviewer checklist"},
    {"id": "QA-12", "area": "cookie banner", "check": "Per-locale banner copy; refusal as easy as acceptance; consent survives locale switching; banner keyboard-accessible; exemption classification documented", "verify": "manual flow: accept in EN → switch to FR (no re-prompt), and refuse path in FR"},
    {"id": "QA-13", "area": "accessibility & lang", "check": "<html lang> correct per tree; screen-reader pass with French voice on FR pages (accents, abbreviations pronounced correctly); longer FR strings did not break contrast/focus order; accessibility statement per locale", "verify": "a11y audit per locale"},
    {"id": "QA-14", "area": "errors & search", "check": "Localized 404/403/500 templates; site search scoped per locale (FR query does not return EN-only pages unless labeled); empty-results copy per locale", "verify": "trigger 404 in each tree + search tests"},
    {"id": "QA-15", "area": "SEO meta", "check": "Titles within budget (EN ≤60 / FR ≤70), descriptions ≤155, og:locale + og:locale:alternate correct, JSON-LD inLanguage set, og:image assets locale-consistent, SERP preview check per locale", "verify": "meta crawler report + SERP preview tool"},
]

# --------------------------------------------------------------------------- #
# glossary (80–120 entries: {en, fr, note})
# --------------------------------------------------------------------------- #

_G = [
    ("penetration testing", "test d'intrusion", "Standard FR security register. FORBIDDEN literal: 'test de pénétration'. Masculine; 'pentest' widely retained as shorthand in FR technical prose."),
    ("penetration test report", "rapport de test d'intrusion", "Word order: rapport DE test d'intrusion — common deliverable framing in FR proposals."),
    ("ethical hacker", "hacker éthique / pirate éthique", "Both attested; 'hacker' masculine and invariable. The activity = 'piratage éthique'."),
    ("red team", "équipe rouge", "Used in ANSSI offensive-security documentation; 'red team' also retained in FR prose; verb form 'exercice d'équipe rouge'. FORBIDDEN: 'équipe de rouge'."),
    ("blue team", "équipe bleue", "Same register as 'équipe rouge'."),
    ("purple teaming", "purple teaming / entraînement croisé rouge-bleue", "'Équipe violette' attested but rare; often explained rather than translated."),
    ("social engineering", "ingénierie sociale", "Standard FR (ANSSI register). Feminine."),
    ("phishing", "hameçonnage", "ATTESTED on fetched CERT-FR page (meta.sources). Keep 'phishing' in parentheses at first mention for recognition. Masculine."),
    ("spear phishing", "harponnage", "CERT-FR/ANSSI register; 'hameçonnage ciblé' also used — verify current preference at build time (meta.sources)."),
    ("vishing / smishing", "vishing (hameçonnage vocal) / smishing (hameçonnage par SMS)", "Anglicisms retained; FR gloss at first use."),
    ("malware", "logiciel malveillant / malware", "Both attested in FR security prose; 'maliciel' is the Québec (OQLF) term — avoid in FR-FR copy. Masculine."),
    ("ransomware", "rançongiciel", "ATTESTED on fetched CERT-FR page (meta.sources). Masculine. FORBIDDEN literal: 'logiciel de rançon' (MT artifact). RaaS = 'rançongiciel en tant que service (RaaS)'."),
    ("zero-day (vulnerability / exploit)", "(vulnérabilité / exploit) zero-day", "'zero-day' usually retained in FR technical text; 'jour zéro' rare — do not force. Keep the hyphen in adjectival use."),
    ("exploit / exploit kit", "exploit / code d'exploitation (kit d'exploitation)", "'exploit' retained (m.). Note: 'exploitation' alone means 'operation/processing' — never use it as the noun for an exploit."),
    ("vulnerability / security flaw", "vulnérabilité / faille de sécurité", "ATTESTED: 'vulnérabilité' on fetched CERT-FR page (meta.sources). 'Faille' is press-register; prefer 'vulnérabilité' in professional copy. Both feminine."),
    ("attack surface", "surface d'attaque", "Feminine. Standard."),
    ("attack vector", "vecteur d'attaque", "Masculine."),
    ("attack path", "chemin d'attaque", "Masculine; used in ATT&CK-style FR write-ups."),
    ("kill chain", "chaîne d'attaque (kill chain)", "'kill chain' often retained in FR technical prose. FORBIDDEN literal: 'chaîne de mise à mort'."),
    ("command and control (C2 / C&C)", "commande et contrôle (C2 / C&C)", "ANSSI register ('serveur de commande et contrôle'). Abbreviation retained."),
    ("lateral movement", "mouvement latéral", "Attested in CERT-FR alerts (often plural 'mouvements latéraux'). Masculine."),
    ("privilege escalation", "élévation de privilèges", "Feminine. Standard."),
    ("brute-force attack", "attaque par force brute", "Standard."),
    ("credential stuffing", "bourrage d'identifiants", "CERT-FR register. FORBIDDEN literal: 'remplissage d'identifiants'. Masculine."),
    ("password spraying", "password spraying (pulvérisation de mots de passe)", "Anglicism often retained; FR gloss at first mention — verify current CERT-FR usage at build time."),
    ("keylogger", "enregistreur de frappe (keylogger)", "Masculine; 'keylogger' retained as gloss."),
    ("botnet", "botnet", "Masculine, retained."),
    ("Trojan (horse)", "cheval de Troie", "Masculine. Standard."),
    ("worm", "ver (informatique)", "Masculine; 'worm' not retained."),
    ("spyware", "logiciel espion", "Masculine. Standard (CNIL/ANSSI register)."),
    ("backdoor", "porte dérobée", "ANSSI/CERT-FR register. Feminine. FORBIDDEN literal: 'porte arrière'."),
    ("supply-chain attack", "attaque sur la chaîne d'approvisionnement", "Attested in ANSSI publications; long but acceptable in body copy."),
    ("denial of service (DoS / DDoS)", "déni de service / déni de service distribué (DoS / DDoS)", "'déni', never 'dénégation'. Abbreviations retained. Masculine."),
    ("advanced persistent threat", "menace persistante avancée (APT)", "Feminine; APT retained."),
    ("threat actor", "acteur malveillant / attaquant", "'Acteur de la menace' also seen — pick one (recommend 'acteur malveillant') and enforce."),
    ("threat intelligence", "renseignement sur les menaces (CTI)", "'CTI' (cyber threat intelligence) used in the FR industry. FORBIDDEN word-order calque: 'intelligence des menaces'. Masculine."),
    ("threat hunting", "chasse aux menaces / traque de menaces", "Variants attested; recommend 'chasse aux menaces', enforce consistently. Feminine."),
    ("threat modeling", "modélisation des menaces", "Feminine."),
    ("threat landscape", "paysage des menaces", "Masculine."),
    ("security posture", "posture de sécurité", "Feminine. Standard."),
    ("security operations center (SOC)", "centre des opérations de sécurité (SOC)", "Abbreviation 'SOC' retained (m.) in body copy; expansion varies ('centre des opérations de sécurité' vs 'centre opérationnel de sécurité') — pick one and enforce; abbreviation-first recommended."),
    ("SOC analyst", "analyste SOC", "Common; 'analyste' epicene."),
    ("SIEM", "SIEM", "Masculine, retained; formal expansion rarely needed in copy."),
    ("EDR / XDR", "EDR / XDR", "Retained (m.); expansion 'détection et réponse sur les terminaux' varies by vendor."),
    ("managed detection and response (MDR)", "détection et réponse gérées (MDR)", "MDR retained; feminine-plural agreement ('gérées' with 'détection et réponse')."),
    ("security monitoring", "supervision de la sécurité", "ANSSI register. Avoid the anglicism 'monitoring' in FR copy. Feminine."),
    ("managed security services", "services de sécurité gérés", "Masculine plural."),
    ("endpoint", "point de terminaison / poste de travail", "Vendor-dependent; 'endpoint' often retained in technical FR. Recommend 'point de terminaison' and enforce. Masculine."),
    ("firewall", "pare-feu", "Masculine, INVARIABLE: 'des pare-feu'. FORBIDDEN: 'pare-feux' (classic plural error); never 'mur de feu'."),
    ("intrusion detection / prevention system (IDS / IPS)", "système de détection / de prévention d'intrusion (IDS / IPS)", "Abbreviations retained."),
    ("patch", "correctif", "'Rustine' is colloquial — forbidden in copy; 'patch' tolerated informally. Masculine."),
    ("patch management", "gestion des correctifs", "ANSSI register. Feminine."),
    ("vulnerability management", "gestion des vulnérabilités", "Feminine."),
    ("vulnerability scanning", "analyse de vulnérabilités (scan de vulnérabilités)", "'Scan' tolerated; prefer 'analyse' in formal copy. Feminine."),
    ("log / logging", "journal (d'événements) / journalisation", "'Logs' widely tolerated in technical FR; formal copy prefers 'journaux'. Masculine."),
    ("hardening", "durcissement", "ANSSI register. Masculine. FORBIDDEN: 'endurcissement'."),
    ("defense in depth", "défense en profondeur", "Feminine. Standard."),
    ("least privilege", "(principe du) moindre privilège", "Masculine. Standard."),
    ("network segmentation", "segmentation (du réseau)", "Feminine."),
    ("zero trust", "zero trust (confiance zéro)", "Model name often retained; 'confiance zéro/nulle' emerging — verify current ANSSI usage at build time."),
    ("incident response", "réponse aux incidents", "Note the plural 'aux incidents'. FORBIDDEN calques: 'réponse incident', 'réponse à incident'. Feminine."),
    ("incident response plan", "plan de réponse aux incidents", "Masculine. Standard."),
    ("containment", "endiguement", "FR incident lifecycle: endiguement → éradication → rétablissement. Masculine."),
    ("eradication", "éradication", "Feminine."),
    ("recovery", "rétablissement", "Prefer 'rétablissement' (incident context); 'récupération' for data-restore context. Masculine."),
    ("digital forensics", "investigation numérique / analyse forensique", "Variants attested; pick one and enforce. Feminine."),
    ("root cause analysis", "analyse des causes profondes (RCA)", "Variants ('causes premières', 'cause racine') — pick and enforce. Feminine."),
    ("playbook", "playbook (fiche de conduite)", "Retained (m.); 'fiche de conduite' formal alternative."),
    ("tabletop exercise", "exercice de simulation de crise (exercice sur table)", "'Exercice sur table' attested; gloss 'tabletop' at first use. Masculine."),
    ("CVE", "CVE", "Feminine usage in CERT-FR register ('la CVE-2025-XXXX'); identifiers never translated."),
    ("CVSS score", "score de criticité (CVSS)", "'Criticité' preferred over 'sévérité' in FR security copy. Masculine."),
    ("compliance", "conformité", "FORBIDDEN in FR body copy: untranslated 'compliance' (anglicism). 'Conformité réglementaire' = regulatory compliance. Feminine."),
    ("risk analysis", "analyse des risques", "In France strongly associated with EBIOS RM (ANSSI method) — relevant for FR-buyer positioning. Feminine."),
    ("risk assessment", "évaluation des risques", "Feminine."),
    ("risk management", "gestion des risques", "Feminine."),
    ("EBIOS Risk Manager", "EBIOS Risk Manager", "Do not translate — ANSSI method name; gloss as 'méthode d'analyse de risques de l'ANSSI'."),
    ("information security", "sécurité de l'information", "Feminine."),
    ("IT / systems security", "sécurité des systèmes d'information (SSI)", "'SSI' is the ANSSI institutional abbreviation; use in FR technical register."),
    ("cybersecurity", "cybersécurité", "Feminine. Standard."),
    ("information security management system (ISMS)", "système de management de la sécurité de l'information (SMSI)", "ISO/IEC 27001 register; 'SMSI' standard abbreviation."),
    ("chief information security officer (CISO)", "responsable de la sécurité des systèmes d'information (RSSI)", "Standard FR job title. FORBIDDEN: keeping 'CISO' in FR body copy (exception: quoting foreign job ads). 'RSSI' invariable."),
    ("virtual CISO (vCISO)", "RSSI externalisé (à temps partagé)", "'RSSI virtuel' less standard; recommend 'RSSI externalisé'. Do not keep 'vCISO' in FR copy."),
    ("security policy", "politique de sécurité", "Feminine."),
    ("framework", "référentiel", "ANSSI/CNIL register ('référentiel NIST CSF'); ISO documents are 'normes', NIST CSF is a 'référentiel'. FORBIDDEN literal: 'cadre'. Masculine."),
    ("standard", "norme", "Feminine — 'norme ISO/IEC 27001'."),
    ("baseline", "socle (socle de sécurité)", "ANSSI register. FORBIDDEN literal: 'ligne de base'. Masculine."),
    ("security audit", "audit de sécurité", "Masculine. Standard."),
    ("gap analysis", "analyse d'écarts", "Feminine."),
    ("security awareness", "sensibilisation (à la cybersécurité)", "'Prise de conscience' is weaker — avoid. Feminine."),
    ("phishing simulation campaign", "simulation d'hameçonnage (campagne de sensibilisation)", "Feminine."),
    ("business continuity plan (BCP)", "plan de continuité d'activité (PCA)", "Standard French IT register. Masculine."),
    ("disaster recovery plan (DRP)", "plan de reprise d'activité (PRA)", "Standard mapping DR→PRA. Masculine."),
    ("RTO / RPO", "RTO / RPO", "Retained with FR gloss at first use: 'durée de reprise (RTO)', 'perte de données maximale admissible (RPO)'."),
    ("personal data", "données à caractère personnel", "RGPD official French term; 'données personnelles' common shorthand. Feminine plural."),
    ("data breach", "violation de données", "Distinguish from 'fuite de données' (data leak); both used loosely in the press — enforce the distinction. Feminine."),
    ("data leak", "fuite de données", "Feminine."),
    ("data protection officer (DPO)", "délégué à la protection des données (DPO)", "RGPD official French term; 'DPO' retained widely."),
    ("GDPR", "RGPD (règlement général sur la protection des données)", "Never leave 'GDPR' in FR copy. Masculine."),
    ("security by design", "sécurité dès la conception", "CNIL register. Feminine."),
    ("privacy by design", "protection de la vie privée dès la conception", "CNIL register; also 'protection des données dès la conception'. Feminine."),
    ("responsible disclosure", "divulgation responsable", "Feminine; CERT-FR register."),
    ("bug bounty", "bug bounty", "Retained (m.); 'chasse aux bogues' informal — not for professional copy."),
    ("encryption", "chiffrement", "FORBIDDEN: 'cryptage', 'encryptage', 'chiffrage' (attested but non-standard; Académie/ANSSI register prefers 'chiffrement'). High-visibility error class. Masculine."),
    ("decryption", "déchiffrement", "'Décryptage' means breaking a cipher WITHOUT the key — distinct concept; do not confuse. Masculine."),
    ("hashing", "hachage", "Masculine. Standard."),
    ("digital signature", "signature électronique / signature numérique", "eIDAS legal term = 'signature électronique'; 'numérique' colloquial. Feminine."),
    ("public key infrastructure (PKI)", "infrastructure de gestion de clés (IGC) / PKI", "IGC formal; 'PKI' retained widely. Feminine."),
    ("access control", "contrôle d'accès", "Masculine."),
    ("authentication", "authentification", "Feminine. Standard."),
    ("authorization", "autorisation", "TRAP: EN 'authorization' must NOT become 'authentification' — classic security-copy confusion; keep the pair distinct."),
    ("multi-factor authentication (MFA)", "authentification multifacteur", "'Double authentification' informal/incorrect; 'MFA' retained. Feminine."),
    ("single sign-on (SSO)", "authentification unique", "Standard vendor FR register. Feminine."),
    ("identity and access management (IAM)", "gestion des identités et des accès (IAM)", "'IAM' often retained. Feminine."),
    ("password manager", "gestionnaire de mots de passe", "Masculine."),
    ("passphrase", "phrase secrète", "'Phrase de passe' variant (Québec). Feminine."),
    ("secure software development / DevSecOps", "développement sécurisé / DevSecOps", "'DevSecOps' retained. Masculine."),
    ("static / dynamic application security testing (SAST / DAST)", "tests de sécurité applicative statiques / dynamiques (SAST / DAST)", "Abbreviations retained; 'sécurité applicative' = application security."),
    ("cloud security", "sécurité du cloud", "'Informatique en nuage' / 'nuage' is Québec register — avoid in FR-FR. Feminine."),
    ("OT / ICS security", "cybersécurité industrielle (OT / ICS / SCADA)", "Prefer 'cybersécurité industrielle'; 'sécurité opérationnelle (OT)' reads oddly — avoid. Feminine."),
]

GLOSSARY = [{"en": e, "fr": f, "note": n} for (e, f, n) in _G]

# --------------------------------------------------------------------------- #
# assemble + audits
# --------------------------------------------------------------------------- #

DOC = {
    "meta": META,
    "strategy": STRATEGY,
    "metadata": METADATA,
    "content_rules": CONTENT_RULES,
    "glossary": GLOSSARY,
    "workflow": WORKFLOW,
    "legal_notes": LEGAL_NOTES,
    "qa_checklist": QA_CHECKLIST,
}


def audit():
    violations = []
    for entry in DOC["metadata"]["title_formulas"]:
        entry["example_chars"] = {
            "en": len(entry["example"]["en"]),
            "fr": len(entry["example"]["fr"]),
        }
        if entry["example_chars"]["en"] > entry["budget"]["en"]:
            violations.append(
                "title_formulas[%s] EN example %d chars > budget %d"
                % (entry["page_type"], entry["example_chars"]["en"], entry["budget"]["en"])
            )
        if entry["example_chars"]["fr"] > entry["budget"]["fr"]:
            violations.append(
                "title_formulas[%s] FR example %d chars > budget %d"
                % (entry["page_type"], entry["example_chars"]["fr"], entry["budget"]["fr"])
            )
    for entry in DOC["metadata"]["meta_descriptions"]:
        entry["example_chars"] = {
            "en": len(entry["example"]["en"]),
            "fr": len(entry["example"]["fr"]),
        }
        for loc in ("en", "fr"):
            if entry["example_chars"][loc] > entry["budget"]:
                violations.append(
                    "meta_descriptions[%s] %s example %d chars > budget %d"
                    % (entry["page_type"], loc, entry["example_chars"][loc], entry["budget"])
                )
    n = len(DOC["glossary"])
    if not (80 <= n <= 120):
        violations.append("glossary count %d outside 80..120" % n)
    return violations, n


def main():
    violations, glossary_count = audit()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(DOC, ensure_ascii=False, indent=2) + "\n"
    OUT_PATH.write_text(text, encoding="utf-8")
    size = OUT_PATH.stat().st_size
    print("WROTE %s (%d bytes)" % (OUT_PATH, size))
    print("glossary terms: %d" % glossary_count)
    print("top-level keys: %s" % ", ".join(DOC.keys()))
    # re-parse validation
    json.loads(OUT_PATH.read_text(encoding="utf-8"))
    print("JSON round-trip: OK")
    if violations:
        print("VIOLATIONS:")
        for v in violations:
            print(" - %s" % v)
        sys.exit(1)
    print("ALL BUDGET/COUNT CHECKS PASS")


if __name__ == "__main__":
    main()
