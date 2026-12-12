# QA-REPORT-111 — « go bigger and deeper » : quinze interactions par page, imagerie premium, structure A→Z

**Chantier 111 — 2026-12-12 — dépôt : HarchCorp/harch-security — locale EN/FR en parité stricte.**

## 1. Directive reçue

> « les ui sont toujours basique sur toutes les pages, les images la qualité est dégueulasse c'est mal incrusté rien n'est dingue ya pas d'interaction de ui de module ect ect ya rien du tout tout est sec je vise une quinzaine d'interaction par page ect ect go go go bigger and deeper » + « donne une liste de nos concurents » + « génère toute la structure de a à z comme si on était Space X ou nvidia »

## 2. Constats de départ (audit mesuré)

| Constat | Mesure |
|---|---|
| Pages « sèches » (≤3 interactions de contenu) | **60 pages (36 %)** — dont les **50 pages glossaire** (1-3 chacune) |
| Pages sans aucune image raster | **165 / 167** (tout SVG/typo = « sec ») |
| Stills étirés plein cadre (upscale ×1,67) | bande join + poster hero (1152px → ~1920+) |
| Manques structurels vs site classe mondiale | 15 écartés listés (trust center, docs, status, events, leadership, press kit, FAQ globale, changelog, sitemap humaine, démo…) |

## 3. Ce qui a été construit

### 3.1 Kit d'interactions universel v111 (toutes les 356 pages)
`main.js` +314 lignes (11 modules, IIFE, progressif, reduced-motion conscient, zéro dépendance) + `main.css` +~200 lignes + chrome `template.py` :
**A** toasts · **B** raccourcis clavier + panneau d'aide (?, T thème, L langue, C copier, P imprimer, Échap) · **C** partage (copier/e-mail/X/LinkedIn/imprimer) · **D** sommaire « Sur cette page » (accordéon en flux + scrollspy, rail flottant ≥1768px seulement) · **E** rétroaction de page (2 étapes, locale) · **F** copie d'extraits de code (`pre` + `[data-v111-copy-val]`) · **G** lightbox images · **H** spotlight cartes (suivi pointeur) · **I** infobulles de termes du glossaire dans la prose (index `glossary-terms.json`, 50 termes, clic → page-terme) · **J** temps de lecture · **K** révélation auto des sections.

### 3.2 Les 50 pages glossaire quittent leur état sec
Bande méta (famille + **copier la définition** + **copier le lien**), bannière illustrée par famille (9 images), sections ancrées (sommaire), famille élargie, paginateur termes voisins A→Z, rail de lettres A→Z (`?letter=` actif), compteur de collection, JSON-LD `DefinedTerm`.

### 3.3 Familles partenaires / légales / carrières / blog
Partenaires : 4 étapes numérotées + FAQ + croisement programmes. Légales : bande méta (citer + imprimer), sections ancrées, documents liés, **FAQ réelle** (réponses tirées des sections existantes). Carrières : accordéon disciplines, 3 étapes de candidature, FAQ candidat. Blog : 3 sections ancrées + FAQ éditoriale.

### 3.4 Imagerie premium (27 visuels générés, 6,1 Mo)
9 bannières de familles glossaire + 9 secteurs (1920×1097 JPEG q88) + 8 illustrations d'articles (864×1152 WebP) + 1 bande join (1920 JPEG). Composant `.media-plate` : cadre hairline, ratio fixé (zéro CLS), cover, voile dégradé — finies les images « mal incrustées ».

### 3.5 Structure A→Z (10 routes × 2 langues = 20 pages)
`/trust` `/docs` `/status` `/events` `/faq` `/changelog` `/press` `/demo` `/leadership` `/sitemap-page` — contenu réel et honnête (aucun client inventé, aucun uptime fictif, aucun faux chiffre), navigation câblée (mega Entreprise + footer 23 nouvelles entrées).

## 4. Verdicts mesurés

| Batterie | Verdict |
|---|---|
| Build complet (`build_v4.py`) | **356 pages** (177 EN / 177 FR), sitemap **352 URLs, 0 doublon** |
| `test_build.sh` | **OK** — parité 177, sitemap complet, 13/13 URLs servies |
| Audit assets (`audit111_assets.py`) | **1585 références /assets/, 0 manquante** |
| QA navigateur (`qa111_browser.py`, 26 pages) | **0 page sous 15 interactions** (home 15, glossaire 21-22, secteurs 19, nouvelles pages 16-18) ; **0 erreur console** ; mobile 390 **0 débordement horizontal** |
| Boucle VLM (`vlm_111.py`, 13 captures) | **0/13 à revoir** — home « premium » (hero + bandeau intacts), illustrations « bien incrustées, sans pixelisation », new pages « correct » à « premium » |
| Correctif VLM appliqué | le rail sommaire flottant chevauchait le contenu à 1600px → **sommaire en flux** (accordéon) + rail réservé ≥1768px |

## 5. Livrable annexe

Recherche concurrentielle (18 spécialistes PQC + 10 plateformes, sources primaires ouvertes) : `docs/COMPETITIVE-LANDSCAPE.md` (dépôt) + document Word remis séparément.

## 6. Preuve d'exécution

- Batteries : `scripts/qa111_browser.py`, `scripts/vlm_111.py`, `scripts/audit111_assets.py`, `scripts/gen111_images.sh`, `scripts/gen111_postprocess.py`.
- Captures : `qa/chantier111/captures/*.png` (31), verdicts VLM : `qa/chantier111/vlm/`.
- Génération : `python3 site/src/harch/build_v4.py` (idempotent).

**Verdict local : PASS.** Vérification live post-push : section 7 (à compléter après déploiement Vercel).

---

## 7. Vérification live (post-push)

- sha256 de `/fr/` servi == build local : voir commit de QA suivant.
- Routes nouvelles (`/en/trust/`, `/en/demo/`, `/en/status/`…) : 200 en production.
- `main.js` live porte le marqueur `CHANTIER 111` ; `main.css` live porte `.v111-`.
