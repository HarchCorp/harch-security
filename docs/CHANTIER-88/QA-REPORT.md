# QA-REPORT — chantier 88 : la validation, exécutée (2026-12-09)

> Protocole inchangé depuis 85/87 : les faits DOM arbitrrent, le VLM ne
> voit fiable que le viewport, les allégations sont vérifiées avant
> correction, aucune condition de test n'est manipulée. Batteries
> reproductibles ; conditions documentées.

## 1. Batterie de build (rejouable)

```
python3 site/src/harch/build_v4.py   → 336 fichiers HTML, sitemap 332 URLs
bash scripts/test_build.sh           → parité EN/FR 167/167 fichiers
                                      sitemap 332 URLs, 0 doublon
                                      13/13 URLs servies
```

## 2. Batteries E2E navigateur (exécution réelle, dist servi par
scripts/serve_dev.py — cleanUrls + gzip + headers cache Vercel)

| Suite | Résultat | Notes |
|---|---|---|
| `scripts/e2e_chantier30.py` | **110/110** | contrat contact étendu à la 3e étape récapitulatif (nouvelle vérification : « récapitulatif affiché avec les valeurs ») — même règle que l'extension M1 de 87 : le nouveau comportement vérifié pas à pas avant acceptation |
| `qa/chantier85/e2e_interactions_85.py` | **96/96** | M1–M4 intacts, aucune régression 85 |
| `qa/chantier88/e2e_interactions_88.py` | **63/63** | NOUVELLE batterie : mécanismes 3 actes (EN+FR), chaînes de menace (5 étapes × 2 langues), trieur d'exigences (réordonnancement DOM vérifié), wizard solutions (2 questions → chips), canvas de service, TOC scrollspy + rail de progression, accordéons, comparateur (aria-sort), cartes de dépendances, quadrants PQC, timeline about, mobile overflow 0 px sur 15 pages reconstruites, console 0 |

## 3. Faits DOM (qa/chantier88/dom_facts.json)

30 pages × 2 viewports (desktop 1920 / mobile 375) = **60 chargements** :
overflow horizontal **0 px partout**, erreurs console **0**, couche f88
vivante confirmée par page (comptée dans le JSON).

## 4. Matrice de complétion (qa/chantier88/completion_matrix.{json,md})

167 pages EN mesurées programmatiquement (comptage d'éléments interactifs
dans le HTML servi — buttons/tabs/accordions/chips/tri/wizard/TOC/canvas/
chain/quads/chron/depmap/term-links/recap/search par page). Usage : le
rapport cite les familles, la matrice porte le détail page par page.

## 5. Lighthouse — conditions documentées

**Comparaison locale labo (chantier 88, dist servi par serve_dev.py
gzipé, Lighthouse 12, presets simulés identiques à 66)** :
home 80/97 (mobile/desktop), pqc-scan 96/100, products 94/99,
services/mdr 93/100, blog 97/99 (mobile). JSON complets :
`qa/chantier88/lighthouse/` (12 runs dont 2 runs de variance home).

**Pourquoi ce n'est PAS la comparaison officielle** : la baseline 66 a
mesuré la production Vercel (CDN + edge). Un labo local (serveur Python
mono-threadé) n'est pas comparable à un CDN — le comparer serait
exactement ce que le mandat interdit (« ne pas réclamer d'amélioration
de mesures non comparables »). Deux conditions de labo ont été
mesurées (sans gzip : 61-80 mobile ; avec gzip : 73-97) pour documenter
l'effet.

**La comparaison équitable** (production 87 déployée vs production 88
déployée, même binaire Lighthouse 12, mêmes presets, même base
harchsecurity.tech) est exécutée au mur 5 après le push — script prêt :
`qa/chantier88/lighthouse_88.py` avec `BASE=https://harchsecurity.tech`.

## 6. Captures + VLM (qa/chantier88/captures/ + vlm/)

28 captures viewport (14 états × desktop/mobile) + 6 captures de
section ciblées. Boucle VLM (14 analyses structurées) exécutée
(protocole : le viewport seulement est fiable, le full-page est un
artefact pour les éléments sticky — l'allégation « nav en milieu de
page » sur la première capture a été réfutée au DOM : bounding box y=0,
viewport re-capture PASS).

### Défauts réels corrigés à la racine (2)

1. **Rognage des noms de secteurs dans la ligne des poids publiés**
   (`[:18]` en dur → "Retail & E-Commerc") → noms complets ;
   re-vérifié par VLM : « all sectors in FULL, untruncated form ».
2. **Chevrons de la chaîne de menace quasi invisibles** (1.5px) →
   2.5px + contraste renforcé ; re-vérifié par VLM : chevrons visibles
   entre chaque paire de cartes.

### Allégations VLM réfutées par les faits DOM (4)

- « Nav bar en milieu de page (critique) » — artefact de capture
  full-page d'un header sticky (87 déjà documenté ce phénomème) ;
  viewport capture PASS + DOM y=0.
- « Glyphe "ḗ rité" déformé dans une puce FR » — le HTML source porte
  `Containment du parc hérité` en UTF-8 propre (vérifié octets) :
  hallucination OCR du VLM.
- « Le second questionnaire du wizard est absent » — comportement
  correct du wizard v26 (une question affichée à la fois) ; l'e2e
  vérifie l'enchaînement complet 2 questions → recommandation.
- « La grille 2×2 des quadrants est absente / il n'y a que deux
  quadrants » — capture prise sous le méga-menu ouvert (état hover) ;
  capture de section ciblée : les 4 quadrants sont rendus (e2e : 4
  quadrants, 12 liens).

### Mineurs acceptés (documentés, non bloquants)

Le hero des pages produit conserve l'asymétrie éditoriale v23 (titre
haut-droit) — décision de design existante, pas un défaut 88. La
première étape de timeline about est partiellement sous l'en-tête dans
UNE capture (artefact scrollIntoView, 87 déjà consigné).

## 7. Ce que cette batterie ne prouve pas

La comparaison Lighthouse production-à-production reste à exécuter
après déploiement (mur 5) ; les pages long-tail non reconstruites
(partners, newsroom, careers, pricing, support, compliance, resources
hub — audit §1) gardent leur validation 84/85, non re-validées
visuellement ici ; le labo local ne préjuge pas du terrain CDN.
