# PALANTIR — Système responsive

> Chantier 90 · tâche 90-B · sous-agent PALANTIR_VISUAL_SYSTEMS · sources : manifeste PS-001→PS-096 (39 desktop 1440×1000, 10 tablette 768×1024, 20 mobile 390×844), `analysis/measured_tokens.jsonl` (desktop MESURÉ), `manifests/dom_facts.jsonl` (38 pages), VLM pour home-m / nav-open-m (ESTIMÉ).
>
> **Étiquetage** : MESURÉ (computed/DOM) ; OBSERVÉ (capture) ; ESTIMÉ (VLM) ; INFÉRENCE. **Limites structurantes** : les tokens CSS n'ont été mesurés **qu'à 1440px** (aucun computed style à 768/390) ; les captures tablette n'ont pas d'analyse VLM dédiée ; les media queries réelles n'ont pas été lues. Les « breakpoints » ci-dessous sont donc **déduits**, pas mesurés.

## 1. Les trois viewports du corpus

| Viewport de capture | Pages couvertes | Statut |
|---|---|---|
| 1440×1000 (desktop) | 39 captures + 12 pleine page | MESURÉ (docW 1440 sur 16/16 pages ; tokens complets) |
| 768×1024 (tablette) | **10 pages** : home, platforms-hub, aip, foundry, apollo, offerings-hub, impact-hub, about, docs, search (PS-087→PS-096) | OBSERVÉ (captures existantes) — pas de VLM, pas de tokens |
| 390×844 (mobile) | **20 pages** : home, about, aip, apollo, blog, careers, chain-reaction, contact, docs, foundry, impact-airbus, impact-hub, jp-home, letter, newsroom, offerings-defense, offerings-hub, platforms-hub, sovereign, sovereignaios (PS-067→PS-086) | OBSERVÉ ; VLM pour home-m et nav-open-m |

**Couverture du triplet complet D+T+M** : home, platforms-hub, aip, foundry, apollo, offerings-hub, impact-hub, about, docs — **9 pages** sur les 10 tablettes ont leur couple desktop+mobile ; search a D+T sans mobile. 11 pages mobiles supplémentaires (sovereign, defense, airbus, blog, newsroom, careers, contact, letter, jp, sovereignaios, chain-reaction) n'ont pas de tablette capturée.

## 2. Breakpoints déduits

INFÉRENCE à partir des viewports de capture et des comportements observés :

| Seuil probable | Rôle déduit | Preuves |
|---|---|---|
| ~1280–1440px | desktop complet : grille 60/30, boutons carrés, breadcrumb produit | MESURÉ docW 1440 ; compositions VLM 60/30 |
| ~768px | tablette : point de capture du corpus ; début d'empilement probable des voies 60/30 | OBSERVÉ existence PS-087→096 ; INFÉRENCE d'empilement |
| ~390px (et intermédiaire ~480 ?) | mobile : mono-colonne, drawer plein écran, actions flottantes basses | OBSERVÉ PS-061/063/076 ; ESTIMÉ VLM home-m |
| <768px | bascule nav : hamburger → drawer plein écran | OBSERVÉ PS-061 (mobile) vs PS-060 (desktop overlay) |

**Ces seuils ne sont pas mesurés** : aucune media query n'a été extraite. La triplette 1440/768/390 du manifeste est un choix d'échantillonnage de la reconnaissance (constat 90-A), cohérent avec les standards (1024/768/390) mais **non vérifiable comme breakpoints CSS réels** — étiqueté INFÉRENCE.

## 3. Navigation : le drawer mobile

**OBSERVÉ + ESTIMÉ VLM** (PS-061 home-nav-open-m, PS-063 home-nav-sovereign-m, comparés à PS-060/062 desktop) :

| Aspect | Desktop | Mobile |
|---|---|---|
| Déclencheur | icône ☰ dans carré 1px | icônes hamburger+recherche **fusionnées en bloc bipartite** en bas d'écran (OBSERVÉ PS-076) |
| Overlay | plein écran 3 colonnes (nav géante ~40-48px + news + quick links) | plein écran 1 colonne, liens ~20–24px, sous-liens `↳` |
| Actions | Get Started + recherche + ✕ en haut | barre flottante **basse** : ✕+loupe à gauche / « Get Started » bouton blanc à droite |
| Contenu éditorial | cartes news 16:9 + « IMPACT STUDY // » | bloc « LATEST NEWS » + lien NEWSROOM ↗ (OBSERVÉ PS-061) |
| Hiérarchie | opacité des niveaux (ESTIMÉ VLM) | opacité blanche dégressive (ESTIMÉ VLM) |

**Découverte** : à mobile, la navigation n'est pas une réduction du menu desktop mais une **recomposition** — actions déplacées en bas (pouce), news conservées (le drawer reste un média éditorial). Le CTA « Get Started » **survit au rétrécissement** dans une barre flottante permanente (OBSERVÉ) : la conversion est non-négociable à 390px.

## 4. Hero et carrousels

- **Hero vidéo** : conservé plein viewport à 390px (OBSERVÉ PS-076) — pas de dégradation en image fixe ; contrôles circulaires blancs semi-transparents adaptés au tactile (OBSERVÉ). ESTIMÉ VLM home-m : « UI quasi invisible : le design s'efface derrière le média ».
- **Carrousel Featured News** (desktop : tabs + Previous/Next, H3 34px blancs MESURÉS — PS-057/058) : comportement mobile non analysé (aucune VLM dédiée, PS-076 = hero seul) — INFÉRENCE : swipe natif horizontal, onglets → points (pattern marché, étiqueté inférence).
- **Diagrammes docs** : sidebar 3 colonnes desktop (~300px + contenu + TOC ~250px — ESTIMÉ VLM PS-052) ; à 768px PS-090 existe (OBSERVÉ) — INFÉRENCE : sidebar probablement rétractée/cachée à mobile (le bouton de réduction ←| existe déjà en desktop, OBSERVÉ PS-052, indice d'un comportement adaptatif réutilisé).

## 5. Table desktop / tablette / mobile par page

Statut de captures par page (OBSERVÉ via manifeste ; d = desktop, t = tablette, m = mobile, P = pleine page, I = interactions) :

| Page | D | T | M | Full | Interactions | Notes responsive |
|---|---|---|---|---|---|---|
| home | PS-015 | PS-092 | PS-076 | PS-048 | PS-060/062/064/065 + carrousel PS-057/058 | drawer + barre d'actions basse (VLM) |
| sovereign | PS-035 | — | PS-085 | — | — | 3D violette conservée mobile (INFÉRENCE capture) |
| sovereignaios | PS-036 | — | PS-086 | — | — | page campagne, chrome minimal |
| platforms-hub | PS-030 | PS-095 | PS-084 | — | — | liste à filets : empilement probable (INFÉRENCE) |
| aip | PS-002 | PS-088 | PS-068 | PS-041 | — | scrollytelling 10.9 écrans (MESURÉ docH 15677) |
| foundry | PS-013 | PS-091 | PS-075 | PS-047 | — | — |
| apollo | PS-003 | PS-089 | PS-069 | PS-042 | — | hero 40/60 → probable 2e étage (INFÉRENCE) |
| offerings-hub | PS-026 | PS-094 | PS-083 | PS-051 | — | lignes 40/30/25 → empilées (INFÉRENCE) |
| offerings-defense | PS-024 | — | PS-082 | — | — | anthracite + lockup conservés (INFÉRENCE) |
| impact-hub | PS-018 | PS-093 | PS-078 | PS-050 | — | — |
| impact-airbus | PS-016 | — | PS-077 | PS-049 | — | vidéo pleine largeur → 16:9 natif mobile (INFÉRENCE) |
| blog | PS-005 | — | PS-070 | PS-043 | — | index typographique : peu de reflow à prévoir (INFÉRENCE) |
| newsroom | PS-023 | — | PS-081 | — | — | grille 2 col → 1 col (INFÉRENCE) |
| careers | PS-006 | — | PS-071 | PS-044 | — | monument typographique conservé (INFÉRENCE) |
| about | PS-001 | PS-087 | PS-067 | PS-040 | — | photo hero pleine largeur (INFÉRENCE) |
| contact | PS-008 | — | PS-073 | PS-045 | — | formulaire sous le pli desktop → mobile direct (INFÉRENCE) |
| docs | PS-010 | PS-090 | PS-074 | PS-046 | PS-052→056 (sidebar/onglets/thèmes) | 3 colonnes → nav adaptative (INFÉRENCE bouton ←|) |
| letter | PS-020 | — | PS-080 | — | — | liste langues à filets : structure inchangée probable (INFÉRENCE) |
| jp-home | PS-019 | — | PS-079 | — | — | home localisée (7 écrans — MESURÉ docH 10056) |
| chain-reaction | PS-007 | — | PS-072 | — | — | — |
| search | PS-033 | PS-096 | — | — | PS-065/066 | page système 1000px (MESURÉ) |

## 6. Footers

OBSERVÉ PS-059 (home-footer desktop) + VLM letter PS-020 : footer multi-colonnes à catégories capitales (OFFERINGS / IMPACT STUDIES / CAPABILITIES), copyright mesuré 16px No.1 (« © 2026 Palantir Technologies Inc. », MESURÉ docs), liens 18px/400 (MESURÉ). Responsive : INFÉRENCE standard — empilement des colonnes en accordéon ou liste simple à mobile ; **aucune capture de footer mobile n'a été analysée** (PS-061 s'arrête au bloc LATEST NEWS) — limite documentée.

## 7. Synthèse des dégradations 1440 → 390 (ce qui est prouvé vs déduit)

**PROUVÉ (OBSERVÉ/VLM)** :
1. Le hero vidéo survit tel quel à 390px (PS-076) — priorité absolue à l'immersion.
2. La navigation bascule en drawer plein écran recomposé, avec actions basses flottantes (PS-061/063).
3. La hiérarchie typographique mobile s'aplatit : « seul le lien du bandeau est lisible ; hero en texte minuscule » (ESTIMÉ VLM home-m) — pas de re-scaling display du hero.
4. Le bandeau d'annonce noir persiste sur mobile (OBSERVÉ toutes captures mobiles).

**DÉDUIT (INFÉRENCE, non prouvé)** : empilement 60/30 ; grille 2 col → 1 col ; carrousel → swipe ; sidebar docs → rétractée ; footer → empilé. Ces cinq points requièrent une inspection mobile complémentaire avant spécification Harch.

## 8. Limites

- **Aucun token CSS mesuré hors 1440px** : la « responsive typographique » (taille 100px à 390 ? clamp ?) est inconnue — c'est la lacune n°1 du corpus pour la transposition.
- Les 10 captures tablette existent mais **sans analyse VLM ni mesure** : la colonne tablette est un inventaire de présence, non une analyse de comportement.
- Breakpoints réels, srcset, lazy-loading, aspect-ratios : non mesurés (aucune donnée réseau/CSS média).
- 20 pages mobiles sur 38 capturées ; 18 pages (dont gotham, migration, warpspeed, shipos, developers, ontology, titan, market-study, privacy…) n'ont pas de variante mobile capturée.
- Les interactions interceptées (limitation du manifeste 90-A) restreignent les états de drawer tablette en particulier.
