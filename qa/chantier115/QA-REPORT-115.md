# QA-REPORT-115 — Le premier écran d'argent (money first-fold)

Chantier 115 — 2026-12-14. Mandat : « Your objective is to make HS HARCH
SECURITY generate real money. Find the next thing that matters, figure it
out, and execute. » + « screenshot and vlm analyse the website it needs to
be perfect 100 % ».

## 1. Diagnostic mesuré (avant tout changement)

### 1.1 Le kilomètre manquant du lead — live-fire
POST de test vers `https://harchsecurity.tech/api/lead` (marqué « INTERNAL
PIPELINE TEST », ref `HAR-0DB31BB075`) :
`storage_mode: "logged"` → **`GITHUB_LEADS_TOKEN` et `BLOB_STORE_ID` ne
sont PAS définis en production**. Chaque lead réel ne vit que dans les logs
de fonctions Vercel. Le relais GitHub du Chantier 114 est déployé mais
inerte — l'activation documentée (docs/leads-activation.md, 5 min) n'a pas
encore été faite côté fondateur. Re-testé : `amine@harchcorp.com` a une MX
Cloudflare valide — la ligne directe affichée sur /contact fonctionne.

### 1.2 Demande organique
Recherche `site:harchsecurity.tech` : **zéro résultat**. Sitemap techniquement
parfait (354 URLs, hreflang) mais aucune présence de recherche indexée —
la Search Console n'a pas été vérifiée (action fondateur, DNS TXT).

### 1.3 Audit VLM du parcours d'argent en production (7 pages, 1440×900)
Captures : `qa/chantier115/captures/en-{home,scan,contact,demo,pricing,
platform,products}-d.png` ; verdicts VLM : `qa/chantier115/vlm/`.
Constats de conversion les plus sévères :
- /pricing : « zero prices and zero plan names in the first viewport —
  buyer must scroll » (les 3 tarifs existaient, enfouis dans un bandeau
  texte sous le premier repli) ;
- aucune signal de confiance dans le premier viewport des pages de
  conversion (contact, demo, pricing, platform, products) ;
- /products : CTA secondaire « Enter the specialized branch » — jargon
  sans destination lisible ;
- badge « ≈ N MIN READ » lu par DEUX audits VLM indépendants comme un
  fragment de template cassé près de l'en-tête.

### 1.4 Adjudication par mesure (les affirmations VLM vérifiées au DOM)
- « badge clipped by header » : FAUX — mesuré : en-tête 69 px, badge
  top 99,9 px (sous l'en-tête, visible) ; il vit dans le fil d'Ariane
  (nav.breadcrumb .container), injecté par main.js (module 111.J).
- « bouton + arrow split » : FAUX — DOM mesuré : bouton + span simple.
- « large dead band » : FAUX — 14,4 px entre badge et hero (mesuré).
→ Le vrai problème du badge : sa POSITION (isolé / en fallback .page-hero
sous les CTA sur les pages sans fil d'Ariane) + son mauvais cadre mental
(« temps de lecture » sur une page de conversion).

## 2. Corrections livrées (Chantier 115)

| # | Changement | Fichiers |
| --- | --- | --- |
| 1 | /pricing : les trois niveaux à tarif publié (Baseline 1 900 € / Estate 4 900 € / Regulated 12 500 € HT, durée, CTA « Book this tier », lien périmètre complet) montent dans le PREMIER écran, en cartes `.tier-card` compactes, `id="tiers"` ; le bandeau texte redondant est retiré | `build_v4.py` (render_pricing) |
| 2 | Ligne de preuve sous le hero des 3 pages de conversion (/pricing, /contact, /demo) : composant existant `.hero-proof` (aucun CSS neuf). Items 100 % factuels et déjà publiés : tarifs fixes publiés · NIST IR 8547 · FIPS 203/204/205 · réponse sous 1 jour ouvré · ni traceurs ni tiers · formats 30/45/90 min · EN/FR | `build_v4.py`, `build_site.py` (_company_body), `build_a2z.py` + `site_data_a2z.py` (clé data-driven `proof`) |
| 3 | /products : CTA secondaire relabellisé « PQC knowledge center » / « Centre de connaissances PQC » (la destination nommée) | `build_site.py:1474` |
| 4 | Badge « temps de lecture » : retiré des pages de conversion (regex route contact/demo/pricing/get-started, propre en prod clean-URL comme en local .html) ; PLUS de repli `.page-hero` — sans fil d'Ariane ni sommaire, pas de badge (les hubs produits/solutions/industries/blog/pqc n'ont plus de fragment isolé sous les CTA) ; les pages de contenu avec fil d'Ariane (docs, glossaire…) le conservent | `main.js` (module 111.J) |

EN/FR : les 4 changements sont livrés dans les deux langues.

## 3. Preuves

### 3.1 Build
`python3 site/src/harch/build_v4.py` + `fingerprint_assets_65.py` :
358 pages HTML (178 EN + 178 FR), sitemap 354 URLs — identique à la baseline
Chantier 113. Composants vérifiés dans dist :
- `tier-card` + les 3 prix présents sur dist/{en,fr}/pricing.html ;
- `hero-proof` présent sur pricing/contact/demo EN+FR ;
- « PQC knowledge center » / « Centre de connaissances PQC » sur
  dist/{en,fr}/products.html.

### 3.2 Comportement du badge (DOM mesuré, local)
- /en/contact → chip=false ; /en/pricing → chip=false ; /en/products →
  chip=false ; /en/docs → chip=true (page de contenu, conservé).
- Correctif intermédiaire documenté : la 1re regex ne matchait pas les
  URLs `.html` locales (prod = clean URLs) → regex étendue
  `(\.html)?\/?$` ; re-testée.

### 3.3 Porte VLM finale (après changements, captures `final-*-d.png`)
- /pricing : PASS — « all three tiers visible at fold », ligne de preuve
  lue intégralement, aucun défaut.
- /contact : PASS — badge disparu, ligne de preuve lue.
- /demo : PASS — badge disparu, ligne de preuve lue.
- /products : PASS après le correctif n°4 (badge parti avec le fallback
  page-hero) — « PQC knowledge center renders fully, label meaningful,
  no notable defects ».

### 3.4 Mobile (mesuré, 390×844)
/en/pricing : la grille des tarifs commence à 936 px pour un viewport de
844 px (≈ 1,1 viewport) ; la ligne de preuve « PUBLISHED FIXED FEES » est
dans le premier écran mobile ; pas de débordement (les items wrappent).

## 4. Ce que ce chantier NE résout pas (honnêteté)

- Le relais lead reste inerte tant que `GITHUB_LEADS_TOKEN` n'est pas
  défini dans l'environnement Vercel (docs/leads-activation.md — 5 min,
  action fondateur). Le chemin manuel (mailto amine@harchcorp.com, MX
  vérifiée) fonctionne dès aujourd'hui.
- L'indexation de recherche reste nulle tant que la Search Console n'est
  pas vérifiée (action fondateur, DNS TXT).
- Les vagues D/E/F du Chantier 113 restent en attente (décision 113).

## Verdict : PASS (déploiement autorisé, preuves §3)
