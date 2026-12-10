# PALANTIR — Analyse du système chromatique

> Chantier 90 · tâche 90-B · sous-agent PALANTIR_VISUAL_SYSTEMS · sources : `analysis/measured_tokens.jsonl` (16 pages, styles calculés), `manifests/dom_facts.jsonl` (38 pages), `analysis/vlm_all.json` (24 analyses VLM), manifeste `PALANTIR-SCREENSHOT-MANIFEST.csv` (96 captures PS-001→PS-096).
>
> **Convention d'étiquetage** — **MESURÉ** : valeur lue dans le CSS calculé (getComputedStyle) ou le DOM ; **ESTIMÉ (VLM)** : hex estimé visuellement par le modèle de vision sur capture (précision ±nuance) ; **OBSERVÉ** : fait visible sur une capture référencée ; **INFÉRENCE** : déduction non directement observable.

## 1. Principe chromatique général

Le système chromatique de palantir.com est un **monochromatisme quasi total organisé autour d'un couple unique** : blanc pur en fond, quasi-noir en encre, gris pour la hiérarchie secondaire. Il n'existe **aucune couleur d'accent de marque dans le chrome du site** sur les 24 pages analysées (estimation VLM concordante sur 22/24 pages : « aucune couleur d'accent — noir sur blanc » ; les 2 exceptions — sovereign, apollo — tirent leur accent de **visuels**, pas de l'UI). La couleur apparaît uniquement par : (a) les thèmes de la documentation, (b) les captures d'interface produit, (c) l'étalonnage des photos/vidéos.

Preuves : MESURÉ — `body { background: rgb(255,255,255); color: rgb(30,33,36) }` identiques sur les 38 pages de `dom_facts.jsonl` et les 16 pages mesurées ; ESTIMÉ (VLM) — « aucune couleur d'accent » sur about, blog, careers, contact, foundry, impact-hub, newsroom, offerings-defense, offerings-hub, platforms-hub, privacy-security, letter, explained.

## 2. Palette MESURÉE (tokens calculés)

| Rôle | Valeur | Hex | Preuve | Occurrences |
|---|---|---|---|---|
| Fond primaire (clair) | rgb(255,255,255) | `#FFFFFF` | MESURÉ (body bg, 38/38 pages dom_facts + 16/16 measured_tokens) | universel |
| Encre primaire (clair) | rgb(30,33,36) | `#1E2124` | MESURÉ (body fg) | universel |
| Encre variante hero | rgb(30,31,43) | `#1E1F2B` | MESURÉ (H1/H2 accueil, p. ex. « Sovereign AI Systems for Every Decision ») | home |
| Encre sur fond sombre | rgb(255,255,255) | `#FFFFFF` | MESURÉ (H3/P carrousel Featured News 34px/16px) | home, offerings |
| Encre claire sur sombre | rgb(239,239,239) | `#EFEFEF` | MESURÉ (H1 AIP « Explore AIP… » 18px) | /platforms/aip/ |
| Fond/encre sombres AIP | rgb(32,36,38) | `#202426` | MESURÉ (H2 96px « Go beyond chat.Enterprise Autonomy ») | /platforms/aip/ |
| Texte secondaire (docs) | rgb(118,118,118) | `#767676` | MESURÉ (P 14px docs + lien « Apollo » 18px) | /docs |
| Accent docs (thème mint) | rgb(43,89,69) | `#2B5950` | MESURÉ (lien « Documentation » 18px **graisse 600**) | /docs |
| Couleur header | rgba(0,0,0,0) | transparent | MESURÉ (header sticky, bg transparent, bordure 0px none, h=0) | 15 pages (docs : header null) |

**Lecture** : le fond ne bouge jamais (`#FFFFFF` sur 38 pages mesurées — zéro exception), les surfaces sombres sont portées par des **sections** (heroes d'offres, overlays), jamais par le body. La nuance `#1E1F2B` vs `#1E2124` (ΔR=0, ΔG=2, ΔB=7 — MESURÉ) trahit deux variables CSS distinctes (hero title vs body), pas une erreur : Palantir maintient au moins deux encres noires proches.

## 3. Palette ESTIMÉE (VLM) par contexte

### 3.1 Contexte clair (site institutionnel)

| Élément | Hex estimé (VLM) | Pages-captures |
|---|---|---|
| Bandeau d'annonce supérieur | `#0a0a0a`–`#1a1a1a` | toutes pages ; OBSERVÉ PS-001, PS-005, PS-015, PS-026… |
| Texte principal | `#1a1a1a` / `#111111` / `#333333` | blog, letter, foundry, contact |
| Texte secondaire / atténué | `#555555` `#666666` `#6B6B6B` `#999999` (breadcrumb) | platforms-hub (PS-030), letter (PS-020), explained (PS-029), nav-open (PS-060) |
| Filets / bordures | `#E5E5E5` `#333333` `#E5E8EB` | letter, privacy-security (PS-032), docs (PS-010) |
| Visuels produits monochromes | `#2A2A2A` (rendu 3D carte électronique) | platforms-hub PS-030 (OBSERVÉ) |

### 3.2 Contexte sombre (heroes produits / overlays)

| Surface | Hex estimé (VLM) | Page / capture |
|---|---|---|
| Hero offerings-hub | `#1A1C1E` (charbon désaturé) | PS-026 / PS-051 — corrobore le texte blanc MESURÉ |
| Hero offerings-defense | `#1a1d1f` (anthracite) | PS-024 — H1 100px blanc MESURÉ |
| Overlay nav desktop | `#1a1f24` (gris-charbon bleuté) | PS-060 |
| Overlay nav mobile | `#1a1d1f` | PS-061 |
| Hero sovereign | `#0A0A0C` (noir quasi pur) | PS-035 |
| Hero AIP | `#0a0a0f`–`#14141c` (noir-violet) | PS-002 / PS-041 |
| Hero vidéo accueil | `#1a1410`→`#7a5c35` (dégradé brun-ambre de l'étalonnage vidéo) | PS-015 / PS-076 |
| Texte sur sombre | `#f5f5f2` / `#B0B4B8` (secondaire) / `#8a9199` (atténué) | PS-060, PS-026 |

**Fait notable** : les fonds sombres estimés convergent vers une famille `#1A1C1E`–`#1a1f24` (L≈11-13%) — un « anthracite bleuté » unique plutôt qu'un noir pur. Les seuls noirs presque purs (`#0a0a0a` bandeau, `#0A0A0C` sovereign) sont des exceptions de campagne. Le noir de l'encre claire (`#1E2124`, MESURÉ) et l'anthracite des surfaces sombres (`#1A1C1E`, ESTIMÉ) sont deux tokens distincts et intentionnellement proches.

### 3.3 Accents chromatiques — tous d'origine média, jamais UI

| Origine | Hex estimé (VLM) | Contexte |
|---|---|---|
| Halo/éclairage 3D sovereign | `#8B7FD4` / `#6B5FC0` / `#3A2F6B` (lavande-violet) | PS-035 — seule couleur de la page |
| Rendu 3D iridescent Apollo | `#d9d4ec` / `#e8e4f5` (lilas pâle) | PS-003 |
| Étalonnage vidéo accueil | ambre `#c8783a` / `#d9a05a` | PS-015 / PS-076 |
| UI produit capturée (Gantt AIP) | `#2563EB` bleu, `#F59E0B` orange, `#16A34A` vert statut | PS-038 (usecase-aip) |
| UI produit AIP (photo hero) | orange alerte `#c98a4b`, violet `#7a5c8a` | PS-002 |
| Cartes docs (thèmes light/dark) | `#D8EAFB` bleu clair / `#0F1B2D` marine / `#1A73C4` accent | PS-010 |

## 4. Documentation : le seul contexte multi-thèmes

Les `/docs` (PS-010, PS-052–PS-056) constituent **la seule zone chromatique riche** : 7 thèmes explorés (light, lightBlue, lightGold, dark, darkMint, darkSalmon, system — constat d'exploration 90-A) et 4 langues (sélecteur « en » MESURÉ : bouton 10px, Alliance No.2, letter-spacing +1px). Indices mesurés/observés :

- Thème **mint/vert** actif lors de la mesure : lien « Documentation » `#2B5950` graisse 600 (MESURÉ) ; VLM docs-architecture estime la famille verte `#1a3c2e` (onglet actif) / `#2e5e4a` (TOC active) / fond sidebar `#f5f7f5` gris-verdâtre (PS-052, ESTIMÉ).
- Thème **dark** : captures PS-054/PS-055 (OBSERVÉ) ; cartes héro duales clair/marine sur la landing docs (PS-010, ESTIMÉ `#D8EAFB` + `#0F1B2D`) préfigurant visuellement la paire light/dark.
- Le toggle thème est une icône lune dans la barre docs (OBSERVÉ PS-010/PS-052).

**Lecture stratégique** : Palantir réserve la couleur au contexte **technique/dev** (docs) où elle a une valeur fonctionnelle (contraste de lecture, codage de section), et la refuse au contexte **institutionnel** où elle serait décorative.

## 5. États interactifs

| État | Traitement | Preuve |
|---|---|---|
| Lien repos | Soulignement persistant (18px, MESURÉ ; « souligné » sur toutes analyses VLM) | universel |
| Lien fort | Soulignement pleine largeur + flèche → (PS-030, PS-026 OBSERVÉ) | platforms-hub, offerings-hub |
| Hover nav | Capture dédiée PS-062 (home-nav-sovereign-hover) — état survol de l'item « Sovereign AI » du mega-menu ; VLM nav-open : gradation d'opacité blanc→gris comme hiérarchie d'états | OBSERVÉ |
| Item nav « actif » | Opacité réduite / atténuation du gris (nav-open : « Documentation » plus grisé — VLM ESTIMÉ) | PS-060 |
| Onglet docs actif | Souligné + coloré (accent du thème) | PS-052/PS-053 OBSERVÉ |
| Toggle segmenté docs | Actif = fond noir/texte blanc vs inactif fond clair/texte gris | PS-010 OBSERVÉ |
| Item sidebar docs actif | Fond gris clair `#e8ede9` + flèche | PS-052/PS-056 ESTIMÉ VLM |
| TOC active | Vert + flèche → | PS-052 ESTIMÉ |
| Bouton primaire | **Plein noir** texte blanc (« Request a demo », PS-003) | ESTIMÉ |
| Bouton secondaire | **Outline 1px** sans radius (« Get Started », MESURÉ 16px/400 encre `#1E2124`, OBSERVÉ toutes pages) | universel |
| Bandeau annonce | Fermable (×), noir plein, lien souligné | OBSERVÉ |

**Principe d'état** : l'état s'exprime par **soulignement, opacité et inversion noir/blanc** — jamais par changement de teinte. Le seul remplissage coloré (vert mint) est fonctionnel (docs).

## 6. Rapports de contraste WCAG 2.1 (calculés)

Ratios calculés selon WCAG 2.1 (relative luminance) sur les couples mesurés/estimés :

| Couple | Ratio | Niveau | Base |
|---|---|---|---|
| `#1E2124` / `#FFFFFF` (encre/fond MESURÉS) | **16.18:1** | AAA | MESURÉ |
| `#1E1F2B` / `#FFFFFF` (hero MESURÉ) | 16.33:1 | AAA | MESURÉ |
| `#FFFFFF` / `#1E2124` (inversion bouton/carrousel) | 16.18:1 | AAA | MESURÉ |
| `#FFFFFF` / `#1A1D1F` (hero defense) | 16.94:1 | AAA | ESTIMÉ VLM |
| `#EFEFEF` / `#202426` (AIP) | 13.61:1 | AAA | MESURÉ |
| `#EFEFEF` / `#0a0a0f` (AIP hero) | 17.18:1 | AAA | ESTIMÉ VLM |
| `#2B5950` / `#FFFFFF` (lien docs mint) | **8.02:1** | AAA | MESURÉ |
| `#767676` / `#FFFFFF` (docs secondaire) | **4.54:1** | **AA (limite)** | MESURÉ |
| `#555555` / `#FFFFFF` | 7.46:1 | AAA | ESTIMÉ VLM |
| `#6B6B6B` / `#FFFFFF` (texte secondaire) | 5.33:1 | AA | ESTIMÉ VLM |
| `#666666` / `#FFFFFF` | 5.74:1 | AA | ESTIMÉ VLM |
| `#8a9199` / `#1a1f24` (atténué nav-open) | 5.21:1 | AA | ESTIMÉ VLM |
| `#B0B4B8` / `#1A1C1E` (offerings 2e niveau) | 8.19:1 | AAA | ESTIMÉ VLM |
| `#999999` / `#FFFFFF` (breadcrumb letter) | 2.85:1 | **FAIL** | ESTIMÉ VLM |
| `#8a9a90` / `#f5f7f5` (sidebar docs 2e) | 2.75:1 | **FAIL** | ESTIMÉ VLM |

**Diagnostic accessibilité** : les couples principaux mesurés (encre/fond) dépassent 13:1 — marge AAA colossale, typique d'un design bichrome. Les échecs (`#999999` breadcrumb, texte sidebar 2e niveau) sont des **micro-textes de navigation secondaire** ; `#767676` à 4.54:1 passe AA de justesse (0.04 de marge) — signal d'un token gray volontairement calibré au seuil. Mention légale vidéo accueil « gros et peu contrasté » (VLM home, PS-015) = usage délibéré du contraste faible comme hiérarchie passive.

## 7. Table des tokens consolidée

| Token | Valeur | Statut | Emploi |
|---|---|---|---|
| `bg/base` | `#FFFFFF` | MESURÉ | fond global, 38/38 pages |
| `ink/primary` | `#1E2124` | MESURÉ | texte courant, boutons, liens |
| `ink/hero-variant` | `#1E1F2B` | MESURÉ | titres hero accueil |
| `ink/on-dark` | `#FFFFFF` | MESURÉ | texte sur surfaces sombres |
| `ink/on-dark-soft` | `#EFEFEF` | MESURÉ | AIP |
| `surface/dark` | `#1A1C1E`±`#1a1f24` | ESTIMÉ VLM | heroes offres, overlays |
| `surface/darker` | `#0A0A0A`–`#0A0A0C` | ESTIMÉ VLM | bandeau annonce, sovereign |
| `gray/secondary` | `#767676` | MESURÉ | docs ; famille `#555–#6B` ESTIMÉ |
| `gray/attenuated` | `#999999`/`#8a9199` | ESTIMÉ VLM | breadcrumb, nav atténuée |
| `border/hairline` | `#E5E5E5`–`#E5E8EB` (1px) | ESTIMÉ VLM | filets, cadres boutons/icônes |
| `accent/docs-mint` | `#2B5950` | MESURÉ | liens actifs docs (600) |
| `accent/media-violet` | `#8B7FD4` | ESTIMÉ VLM | 3D sovereign |
| `accent/media-lilas` | `#d9d4ec` | ESTIMÉ VLM | 3D Apollo |
| `accent/media-amber` | `#c8783a`/`#7a5c35` | ESTIMÉ VLM | vidéo accueil |
| `docs/light-card` | `#D8EAFB` | ESTIMÉ VLM | carte héro docs |
| `docs/dark-card` | `#0F1B2D` | ESTIMÉ VLM | carte héro docs |
| `docs/navy-accent` | `#1A73C4` | ESTIMÉ VLM | accents docs lightBlue |

## 8. Principes chromatiques majeurs (preuves en §1–§7)

1. **Bichromie de base #FFFFFF/#1E2124, invariante sur 38 pages** (MESURÉ).
2. **Zéro accent UI sur le site institutionnel** ; la couleur est déléguée aux médias et aux thèmes docs (ESTIMÉ VLM, 22 pages).
3. **Deux noirs distincts** (encre `#1E2124` MESURÉ / surfaces `#1A1C1E` ESTIMÉ) séparant contenu et contexte.
4. **La couleur fonctionnelle est enfermée dans /docs** (mint `#2B5950` MESURÉ, 7 thèmes).
5. **Les états passent par soulignement/opacité/inversion**, jamais par teinte (OBSERVÉ PS-060/062, MESURÉ liens 18px).
6. **Contraste AAA massif sur les couples principaux** (≥13:1 MESURÉ), gris calibrés au seuil AA (4.54:1 MESURÉ).

## 9. Limites

- Les hex VLM sont des estimations sans pipette : fiabilité de l'ordre de la nuance (±5–10 sur chaque canal), d'où l'étiquetage systématique ESTIMÉ.
- Aucune variable CSS (`--var`) n'a été extraite : les tokens ci-dessus sont reconstruits depuis computed styles (mesurés) et vision (estimés).
- Les couleurs de survol précises (fill du bouton outline au hover, soulignement animé) ne sont pas mesurables en capture statique ; seule la capture dédiée PS-062 atteste d'un état hover nav.
- 16 pages mesurées sur 38 capturées ; les 22 restantes reposent sur dom_facts (bg/fg mesurés) + VLM.
