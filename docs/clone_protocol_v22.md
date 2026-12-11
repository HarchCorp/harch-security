# Protocole de clonage v22 « Calque » — copier un screenshot de A à Z

> Ce document est le **prompt d'exécution permanent**. Avant CHAQUE clonage de
> screenshot, il est relu intégralement. Il définit la méthode, les mesures, les
> tolérances et les règles de décision. Rien n'est deviné : tout est mesuré,
> agrégé, converti en token, implémenté, puis re-mesuré sur notre rendu et
> comparé chiffre par chiffre au screenshot source.

## 0. Principes non négociables (feedback fondateur, décembre 2026)

1. **Pas de couleur unique de marque.** Le violet `#a6adff` est retiré. La
   couleur vient des **ambiances** (fonds, vidéos, auroras), jamais du chrome
   UI. Comme nos références : tantôt Sahara, tantôt terre, tantôt ciel.
2. **Logo sans lettres.** Formes uniquement : ondes, cercles, flèches, nœuds.
   Ultra minimaliste, animé lentement.
3. **Ultra-minimalisme global.** Moins d'éléments, plus de vide, plus de large.
4. **Vidéos de fond, larges.** Full-bleed, `object-fit: cover`, hauteur écran,
   jamais dans une boîte. Overlay mesuré, jamais improvisé.
5. **Ce qui compte dans un screenshot : la proportionnalité, les mathématiques,
   les différences de taille, la police, le style.** Pas « l'idée générale ».

## 1. Intake — réception et normalisation

- Les screenshots arrivent dans `upload/`, sont copiés (jamais modifiés) dans
  `research/screenshots/<batch>/NNN-<slug>.png`.
- Chaque capture est enregistrée dans `research/screenshots/<batch>/index.md` :
  source, page supposée, appareil, commentaire fondateur éventuel.
- **Résolution native = espace de mesure.** On ne redimensionne jamais la
  source. Toute mesure est convertie en **espace normalisé base 1440** :
  `v_norm = v_px × 1440 / largeur_px`. C'est le seul espace comparable d'une
  capture à l'autre (téléphone 390px, laptop 1512px, 4K 2560px).
- Viewport déduit de la largeur : `<480` mobile, `≥1024` desktop. Le ratio
  mobile sert uniquement au comportement responsive, jamais aux tokens de base.

## 2. Passe au pied à coulleur — mesures par screenshot

Exécutée par `scripts/screenshot_intake.py` (jamais à l'œil) :

| Mesure | Méthode | Sortie |
| --- | --- | --- |
| Palette dominante | quantification + clustering k-majeurs | hex + % de surface, top 12 |
| Fond effectif | couleur dominante des bandes hautes/basses | hex, luminance L |
| Texte | binarisation adaptative + blocs connectés | bbox, nb lignes, hauteur ligne |
| Hauteur de capitale | médiane des hauteurs de lignes du bloc | px → `v_norm` |
| Graisse | ratio encre/surface du bloc | 400 / 500 / 600 / 700 |
| Interlignage | pas vertical entre lignes ÷ cap-height | ratio (ex. 1.5) |
| Chasse | densité horizontale de l'encre par ligne | mono ? serré ? normal ? |
| Marges gauche/droite | bornes d'encre des colonnes de contenu | px → ratio conteneur/viewport |
| Unité d'espacement | histogramme des gaps, arrondis à 4px | base 4 / 8 / 12 |
| Rythme vertical | luminance par bandes horizontales | alternance sombre/clair, hauteurs |
| Boutons | blobs compacts 28–56px de haut, ratio 2–6 | h, padding, rayon ÷ h |
| Zones photo/vidéo | variance chromatique régionale (UI plat ≠ photo) | bbox, ratio, % couverture |
| Overlay sur média | gradient estimé bord → texte (direction, force) | direction + opacités |
| Position du texte sur image | origine de la zone de texte en % de la zone média | ex. 8% / centre-v |

Chaque mesure porte sa confiance : `mesuré` (outil), `déduit` (inférence),
`supposé` (défaut, à confirmer avec un nouveau screenshot). **Une règle
« supposée » ne rentre jamais dans un token sans être marquée dans le rapport
QA.**

## 3. Agrégation multi-screenshots — le système de vote

Les captures votent. Un token n'existe qu'avec des voix derrière lui.

- **Police de rôle** : si ≥ 3 captures montrent la même famille pour le même
  rôle (H1, H2, corps, mono), elle devient la police de base de ce rôle — même
  si 20 captures la montrent, on ne « re-confirme » pas, on applique.
  Réciproquement, une police vue une seule fois = variante ponctuelle, pas un
  token.
- **Échelle typo** : médiane des tailles normalisées par rôle, puis
  `clamp(min, pente·vw, max)` où max = valeur mesurée @1440 et min = valeur
  mesurée @390 si capture mobile disponible, sinon max × 0.72.
- **Couleur** : zéro accent global. Toutes les palettes extraites sont
  clusterisées en **scènes d'ambiance** (`dawn`, `sky`, `earth`, `sahara`,
  `dusk`, `night`, `void`). Chaque page porte `data-scene` ; la scène définit
  3–5 couleurs max (teinte d'accent douce + deux teintes d'aurora/vidéo).
- **Géométrie** : rayon de bouton, hauteur de navbar, etc. → médiane des
  valeurs normalisées ; les valeurs extrêmes (±25 % de la médiane) sont
  écartées comme artefacts.
- **Grille** : ratio conteneur/viewport médian → `--container` ; nombre de
  colonnes majoritaire par contexte (cartes, liste, dashboard).
- Score de confiance affiché dans le rapport : `voix / captures totales`.

## 4. Traduction en tokens — zéro nombre magique

- Toute mesure validée devient une custom property CSS : typo → `--t-h1…`,
  spacing → multiples de `--u`, couleurs → variables de scène. Interdit
  d'écrire une valeur brute dans un composant si elle existe en token.
- Conversion systématique px@1440 → `clamp()`. Interdit d'utiliser `vw` sans
  plafond ni plancher.
- Chaque token est documenté dans `main.css` avec l'ID des captures sources :
  `/* src: shots 003, 007, 011 (median) */`.
- Les scènes vivent dans `[data-scene="…"] { --accent: …; --aurora-a: …; }` ;
  le chrome UI (boutons, liens, focus) reste **neutre** (ivoire/encre) sur
  toutes les scènes — la couleur ne vient que des fonds.

## 5. Implémentation module par module

- Un screenshot = un ou plusieurs **modules** (`template.py` : une fonction par
  module ; `main.css` : un bloc par module, commenté avec l'ID capture).
- Hero vidéo : `<video muted autoplay loop playsinline poster preload="metadata">`
  full-bleed, hauteur mesurée en `svh`, overlay = gradient mesuré (direction +
  opacités), `prefers-reduced-motion` → image poster seule.
- Texte sur média : positionné en % de la zone média, exactement comme mesuré.
- Navigation : hauteur, comportement (pilule/barre), états hover/focus ouverts
  définis AVANT le premier clonage de navbar.
- Pages d'erreur : même design system, scène `void`, message minimal + une
  action unique.
- Interactions non visibles dans une capture (hover, ouverture de menu,
  transition au clic) : marquées `supposé` au premier passage, puis mesurées
  sur le site de référence à la capture suivante ou déclarées comme choix
  maison dans le rapport QA.

## 6. Boucle QA quantifiée — on re-mesure notre propre rendu

1. Build local, rendu headless à **1440px ET 390px**, capture.
2. La MÊME passe au pied à coulleur est exécutée sur notre capture.
3. Diff automatique contre la source, tolérances :

| Grandeur | Tolérance |
| --- | --- |
| Taille de police par rôle (normalisée) | ± 5 % |
| Couleur de fond | ΔE < 8 |
| Couleur d'accent de scène | ΔE < 12 |
| Ratio conteneur/viewport | ± 2 pts |
| Hauteur de section | ± 8 % |
| Interlignage, chasse | ± 5 % |
| Unité d'espacement | exacte |
| Position du texte sur média | ± 3 % |

4. Chaque écart hors tolérance est corrigé et re-mesuré. Journal dans
   `docs/clone_qa_log.md` (capture source, delta avant/après, verdict).
5. Verdict final par page : `clone fidèle` si tout est dans les tolérances et
   qu'aucune règle critique n'est `supposée`.

## 7. Prompt d'exécution (relu avant chaque clonage)

> Je ne « m'inspire » pas : je calque. Je mesure la capture avec l'outil, pas
> à l'œil. Je convertis dans l'espace 1440. Je regarde comment elle vote avec
> les captures précédentes. Je n'invente aucune couleur, taille, marge, graisse
> ou rythme qui n'est pas mesuré ou explicitement hérité d'un token existant.
> Ce qui n'est pas mesurable dans la capture est marqué `supposé` et listé au
> fondateur. Le chrome UI reste neutre ; la couleur vit dans les ambiances.
> Le texte sur image va exactement là où la capture le met, au pourcent près.
> Quand c'est implémenté, je capture NOTRE rendu à 1440 et 390, je rejoue la
> mesure, et je ne livre que si chaque delta est dans sa tolérance.
