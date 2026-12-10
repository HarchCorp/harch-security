# PALANTIR — Géométrie et architecture de mise en page

> Chantier 90 · tâche 90-B · sous-agent PALANTIR_VISUAL_SYSTEMS · sources : `analysis/measured_tokens.jsonl` (docH/docW/header MESURÉS, 16 pages), `manifests/dom_facts.jsonl` (docH/docW + comptages, 38 pages), `analysis/vlm_all.json` (24 compositions ESTIMÉES), manifeste PS-001→PS-096 (39 desktop, 10 tablette 768×1024, 20 mobile 390×844, 12 pleine page, 15 interactions).
>
> **Étiquetage** : MESURÉ (DOM/computed) ; ESTIMÉ (VLM) ; OBSERVÉ (capture citée) ; INFÉRENCE (calcul/déduction).

## 1. Grille générale : asymétrie 60/30 sur pleine largeur

Le template dominant du site institutionnel (OBSERVÉ sur PS-001, PS-013, PS-018, PS-020, PS-023, PS-026, PS-030 ; ESTIMÉ VLM « asymétrique à deux voies ») :

```
┌────────────────────────────────────────────────┐ docW = 1440px (MESURÉ, 16/16)
│ bandeau annonce (~36–40px, noir, fermable ×)    │ OBSERVÉ toutes pages
├────────────────────────────────────────────────┤
│ header : logo | Get Started ⌕ ☰ (boutons carrés)│ OBSERVÉ
├───────────────────────┬────────────────────────┤
│ titre display ~60 %   │ texte/lead ~30 %        │ gouttière ~10 %
│ (H1 100px, No.2)      │ (34px/400, No.1)        │ INFÉRENCE (1440×0.6≈864px)
├───────────────────────┴────────────────────────┤
│ sections pleine largeur, filets 1px             │ OBSERVÉ
└────────────────────────────────────────────────┘
```

**Aucune largeur max de contenu mesurée en CSS** (non extrait) ; INFÉRENCE multi-source : les compositions VLM décrivent le hero titre « pleine largeur, occupe ~60 % » (PS-001 about, PS-018 impact, PS-026 offerings) ; le footer letter (PS-020) et les listes pleine largeur (offerings-hub PS-026 : lignes « 40 % titre / 30 % description / 25 % lien » — ESTIMÉ VLM) confirment un conteneur élastique plutôt qu'un wrapper fixe : le rythme se règle par **proportions relatives**, pas par conteneur central de type 1200px. La page n'est donc pas « centrée à 9 cols » à la Bootstrap : c'est une **grille éditoriale de marges** (INFÉRENCE à confirmer par inspection du CSS, non capturée).

## 2. Le header : transparent, sticky, flottant

MESURÉ (`measured_tokens.jsonl`, 15 pages) : `position: sticky` ; `background: rgba(0,0,0,0)` (transparent) ; `border: 0px none` ; **hauteur calculée h = 0** — l'élément mesuré est un conteneur transparent ; la barre visible est l'overlay UI. Sur /docs : `header: null` (aucun header standard — layout technique distinct, PS-010).

ESTIMÉ VLM (PS-015 home) : barre « translucide arrondie flottant au-dessus du hero » (glassmorphism) — pilule flottante, logo à gauche, CTA + loupe + hamburger à droite **dans des boutons carrés encadrés 1px séparés** (OBSERVÉ sur ~24 pages : about, apollo, blog, careers, contact, foundry, letter, newsroom, offerings, platforms-hub, privacy-security…). Le header ne défile pas avec le contenu (sticky MESURÉ) ; le bandeau d'annonce au-dessus est détachable (× OBSERVÉ).

Hauteur effective du bandeau+header : non mesurée en px (limite) ; ESTIMÉ VLM « fin » ; INFÉRENCE depuis l'échelle mesurée des boutons (16px/400) : barre ~40–60px.

**Sous-navigation seconde** (pages produit) : seconde ligne de liens (apollo : Product / Explore Solutions / Content Hub ; foundry : Palantir Foundry / About the Ontology / Industries / Capabilities ; careers : Open Positions / Getting Hired / Students / Life — OBSERVÉ PS-003, PS-013, PS-006) + **breadcrumb produit** « Palantir / Apollo » (OBSERVÉ apollo, newsroom, docs) : la localisation remplace le mega-menu en page interne, le mega-menu plein écran n'apparaissant qu'au clic ☰ (PS-060).

## 3. Rythme vertical : les hauteurs mesurées

docH mesurés (`dom_facts.jsonl`, 38 pages, tri significatif) :

| Page | docH (px) | docW | familles de lecture |
|---|---|---|---|
| /search | **1000** | 1440 | 0.69 écran — page système éphémère |
| /q3-2026-letter/ | 1892 | 1440 | 1.3 — hub minimal |
| /docs | 2518 | 1440 | 1.7 — hub + grille cartes |
| /aip-for-asset-maintenance-scheduling/ | 2454 | 1440 | use-case court |
| /newsroom/ | 3585 | 1440 | 2.5 — hub media |
| /platforms/ | 3617 | 1440 | 2.5 — catalogue 5 plateformes |
| /privacy-and-security/ | 4067 | 1440 | légal accordéon |
| /2026-ai…market-study/ | 4141 | 1440 | 2.9 |
| /contact/ | 4715 | 1440 | 3.3 — conversion |
| /careers/ | 5731 | 1440 | 4.0 |
| /blog/ | 6103 | 1440 | 4.2 — hub + featured |
| / | 6601 | 1440 | **4.6 écrans** — accueil carrousel |
| /impact/airbus/ | 6175 | 1440 | 4.3 |
| /offerings/defense/ | 6467 | 1440 | 4.5 |
| /about/ | 6795 | 1440 | 4.7 |
| /impact/ | 6966 | 1440 | 4.8 — 41 img |
| /titan/ | 6397 | 1440 | 4.4 |
| /offerings/ | 8476 | 1440 | 5.9 |
| /platforms/apollo/ | 7764 | 1440 | 5.4 |
| /blog (full PS-043) | — | — | — |
| /platforms/foundry/ | 9372 | 1440 | 6.5 |
| /migration/ | 13133 | 1440 | **9.1** — initiative longue |
| /protect-your-sovereignty/ | 8840 | 1440 | 6.1 |
| /platforms/gotham/ | 14157 | 1440 | **9.8** — 8 vidéos |
| /jp/ | 10056 | 1440 | 7.0 — home localisée |
| /platforms/aip/ | **15677** | 1440 | **10.9 écrans** — la plus longue (scrollytelling, PS-041) |

INFÉRENCE : trois classes de pages — **hubs courts** (≤4000px, ~2-3 écrans), **pages standard** (5700–9500px, 4-6.5 écrans), **expériences narratives** (aip 15677, gotham 14157, migration 13133 : 9-11 écrans). Le rythme n'est PAS homogène : la profondeur suit l'ambition narrative de la page. (Variation inter-runs : foundry mesuré 9644 dans measured_tokens vs 9372 dans dom_facts — captures à instants distincts, écart 3 %, noté pour transparence.)

## 4. Proportions et répertoire de sections

Sections décomptées MESURÉ (`<section>` dom_facts) : home **4**, platforms 9, aip 9, foundry 8, offerings 5, defense 9, impact 8, airbus 9, about 6, contact 6, docs 7, blog 10, careers 9, privacy-security **17** (accordéon légal), sovereignaios 11, shipos 11. Faible densité de `<section>` sémantique (INFÉRENCE : le balisage ne compte pas ; la segmentation visuelle se fait par filets et pleines largeurs).

Répertoire compositionnel observé (VLM, ESTIMÉ) :

| Pattern | Description | Captures |
|---|---|---|
| Hero 60/30 | display gauche + lead droite sur même baseline | about, impact, newsroom, foundry, letter |
| Hero centré produit | lockup + display bas de viewport | offerings-defense PS-024 |
| Hero média plein cadre | vidéo/photo 100 %, texte incrusté | home PS-015, aip PS-002, airbus PS-016, sovereign PS-035 |
| Liste à filets | lignes pleine largeur : titre/`↳` + description + lien → | offerings-hub PS-026, platforms-hub PS-030, letter (langues) PS-020 |
| Grille 2 colonnes égales | cartes image+titre sans bordure | newsroom PS-023 |
| Grille 3 colonnes (docs) | sidebar ~300px / contenu / TOC ~250px | docs-architecture PS-052 |
| Carrousel à onglets | tabs + Previous/Next | home Featured News PS-057/058 |
| Accordéons pleine largeur | filets + icône + | privacy-security PS-032, docs sidebar PS-056 |
| CTA final | section « There is so much left to build » H2 46px MESURÉ + boutons | home PS-048 |

## 5. Footer

OBSERVÉ PS-059 (home-footer) + VLM letter PS-020 : footer **multi-colonnes à catégories en petites capitales** (OFFERINGS / IMPACT STUDIES / CAPABILITIES), copyright « © 2026 Palantir Technologies Inc. All rights reserved. » MESURÉ (p 16px No.1, PS-010 docs ; lettre VLM). Liens footer mesurés 18px/400 No.1 — la nav de pied utilise la même échelle que la nav de tête (cohérence). Lien « /sitemap.xml » mesuré dans les tokens (18px) : la machine assume son sitemap comme page publique.

## 6. Éléments sticky / flottants

MESURÉ : header sticky (15 pages, bg transparent). OBSERVÉ : bouton « Send feedback » flottant vert (docs, PS-052) ; barre d'actions flottante **en bas d'écran** sur mobile (hamburger+recherche à gauche, CTA « Get Started » à droite — VLM home-m PS-076, nav-open-m PS-061) : à mobile, la conversion est ancrée en bas, pas en haut. Desktop : bouton pause vidéo circulaire (PS-015), flèche scroll circulaire centrée (PS-076).

## 7. Points de rupture observés (comparaison d/t/m)

Viewports du manifeste : desktop 1440×1000, tablette **768×1024**, mobile **390×844** — ce sont des viewports de capture ; les breakpoints CSS réels (media queries) n'ont pas été mesurés (limite).

- **1440 → 768** : captures tablette disponibles pour home (PS-092), platforms-hub (PS-095), aip (PS-088), foundry (PS-091), apollo (PS-089), offerings-hub (PS-094), impact-hub (PS-093), about (PS-087), docs (PS-090), search (PS-096) — 10 pages. Aucune analyse VLM dédiée tablette (limite) ; INFÉRENCE depuis les patterns desktop/mobile : la grille 60/30 retombe probablement en empilement simple, le header conservant ses boutons carrés (non vérifié en capture analysée — étiqueter inférence).
- **768 → 390** : passage documenté par VLM (PS-076/PS-061) : mono-colonne, nav → drawer plein écran sombre, actions flottantes déportées en bas, hero vidéo conservé plein viewport.
- La carrousel home (H3 34px/P 16px blancs MESURÉS) : comportement mobile non analysé en VLM (PS-076 = hero seul) — INFÉRENCE : défilement horizontal natif probable.

Voir `PALANTIR-RESPONSIVE-SYSTEM.md` (7/7) pour la table complète par page.

## 8. Chiffres DOM à retenir (géométrie de contenu)

MESURÉ dom_facts : home 98 boutons / 161 liens / 43 img / 6 vidéo ; docs 31 boutons / 55 liens (le seul layout 3 colonnes) ; sovereignaios 11 boutons / 12 liens (page campagne autonome) ; chain-reaction 13 boutons / **4 liens** (initiative verrouillée). INFÉRENCE : la densité de liens suit le degré d'autonomie de la page (hub = maximum, campagne = minimum), la densité visuelle suit l'inverse.

## 9. Synthèse géométrique

1. **Grille proportionnelle, pas de conteneur central** (INFÉRENCE multi-preuves) ; l'unité est la pleine largeur coupée en 60/30.
2. **Header sticky transparent + bandeau fermable** (MESURÉ + OBSERVÉ) — le chrome pèse zéro pixel visuel.
3. **Trois classes de profondeur** (MESURÉ docH) : hub ≤3 écrans / standard 4-6 / narrative 9-11.
4. **Le filet 1px est le séparateur unique** (OBSERVÉ partout) — ni cards, ni boxes, ni shadows.
5. **Footer = sommaire du site en capitales** (OBSERVÉ PS-020/059).
6. **Mobile inverse la polarité** : actions en bas d'écran, nav en overlay plein (OBSERVÉ PS-061/076).

## 10. Limites

- Hauteur de header et marges latérales en px non mesurées (computed style non extrait pour ces propriétés) — les proportions 60/30 sont des estimations VLM.
- Pas d'analyse VLM des captures tablette : la colonne tablette de la comparaison repose sur l'existence des fichiers (manifeste) + inférences étiquetées.
- docH varient légèrement entre measured_tokens.jsonl et dom_facts.jsonl (runs distincts, ex. foundry 9644 vs 9372) ; dom_facts (38 pages) retenu comme source canonique.
- Le comportement sticky au scroll (apparition d'un fond au header après scroll) n'est pas observable en capture statique initiale — INFÉRENCE usuelle, non documentée ici comme fait.
