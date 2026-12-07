# Chantier 64 — Rapport : audit et optimisation des images

**Date** : 2026-12-06 (session 13) — **Statut** : livré. **Objectif
fondateur tenu : réduire le poids réellement téléchargé, pas le poids
théorique du dépôt.**

## 1. Périmètre imposé, exécuté dans l'ordre

Références verrouillées avant toute modification (captures pixel 8
pages + mesure réseau 6 pages × desktop/mobile). Découverte
préliminaire : **le LCP est textuel sur toutes les pages mesurées** —
aucune image n'est LCP, ce qui sécurise le lazy-loading.

## 2. Inventaire (mur 1)

| Famille | Quantité | Usage | Décision |
|---|---|---|---|
| Stills JPEG 1152×720 | 12 | vignettes hero (110×66 affiché !), cartes blog (448×793 portrait !), bande vision (1440×250) | Variantes adaptées |
| Posters vidéo | 9 | Premier écran (fallback vidéo) | **Intacts** |
| PNG (icons/favicon/og) | 4 | favicon, apple-touch, og-image (meta) | Intacts (34 Ko, propres) |
| SVG (logos) | 5 | marque | **Intacts — jamais en raster** |

Le stock total (30 fichiers, ~750 Ko) est sain ; le problème était
l'adéquation usage/téléchargement, mesurée sur pages rendues.

## 3. Le gisement (murs 2-3, dimensions réelles)

- Home : 2 vignettes décoratives affichées **110×66** servies en
  **1152×720** = ×10 de surdimensionnement (60,6 + 42,2 Ko pour
  ~2 Ko utiles).
- Blog : 9 cartes **portrait 448×793** servies en **1152×720
  paysage** — ×2,6 ET mauvaise orientation (crop CSS destructif au
  rendu).
- Bande décorative vision-sec : 34,4 Ko (1152×720) pour une bande
  1440×250.
- Aucun srcset/sizes préexistant. Les cartes blog étaient déjà
  `loading="lazy"` (conservé).

## 4. Variantes (mur 4 — formats)

`gen_still_variants_64.py` : thumb **480×300** (marge ×4 densité),
card **640×1134 portrait avec crop cover fait à la génération**
(l'image arrive déjà dans le bon cadre — plus de crop CSS), band
**1440×360 position 35 %** (fidèle au cadrage CSS). WebP q82 +
**fallback JPEG même dimension** (`<picture>` natif, `image-set()`
CSS). Les stills sont des photos (sable, dunes, CNC plasma) **sans
texte intégré** — q82 est transparent à l'œil. Originaux conservés
dans le dépôt.

## 5. Chargement (murs 5-6)

- Vignettes hero : dans le viewport initial → **pas de lazy**
  (règle fondateur), mais variante légère.
- Cartes blog : lazy existant conservé.
- Aucun `fetchpriority` ajouté : pas d'image LCP.
- Aucun preload ajouté : rien à précharger au-delà de l'existant.

## 6. Qualité (mur 7 — preuve mesurée, vs worktree a197506)

`proof_images_quality_64.py` : cartes blog **38,1 dB** / 1,33 % de
pixels au seuil perceptuel ; bande vision **43,9 dB** / 0,22 % ;
vignette hero **99 dB** (identique). Référence : > 35 dB =
indistinguable sur ce type de contenu. Collage visuel archivé.

## 7. Performance (mur 8 — avant/après reproductible)

| Page | Avant | Après | Delta |
|---|---|---|---|
| home EN/FR (desktop = mobile) | 1 527,2 Ko | 1 423,7 Ko | **-103,6 Ko** |
| blog | 817,6 Ko | 625,4 Ko | **-192,2 Ko (-23 %)** |
| pqc-scan / pricing / products | — | — | +0,2 Ko (CSS image-set) |

LCP 148-324 ms (stable), CLS 0,0000 partout, aucune régression
requêtes. Rapport images home : 239,6 → 135,6 Ko.

**Note de mesure (leçon du 63 reprise)** : les 303 Ko constatés en
prod et les 1 423,7 Ko de la référence locale ne mesurent pas la même
chose (la prod streame la vidéo sans content-length) — conditions
respectives documentées, jamais comparées directement.

## 8. Les quatre murs de clôture

Pixel-diff 8 pages : **7 pages = 0 px** ; home = 32 894 px dans le
hero uniquement (frames vidéo en mouvement + les 2 vignettes webp
voulues), **2 px de bruit** sur le reste des 8 840 lignes. e2e
29/29, interactions 14/14, contraste 143/143, hybride 0/292, build
13/13, inventaire couleurs **129** (inchangé).

Découverte annexée : `domain_rail()`/dcards = code mort (plus appelé
nulle part) — à nettoyer au 65 avec les headers de cache des assets
statiques.

## 9. Chantier 65 proposé

Nettoyage du code mort (domain_rail, DOM_IMG), audit des headers de
cache des assets statiques en prod, et re-mesure complète. Mêmes
quatre murs, référence inventaire 129.
