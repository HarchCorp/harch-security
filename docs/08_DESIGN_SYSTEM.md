# 08 — Design System (Harch Security)

> **Note Chantier 34 (2026-12-04).** Ce document reste valable pour le
> site vitrine (générateur statique). Sa partie « platform operator UI »
> (`/console`) décrit l'application opérateur retirée du dépôt au
> Chantier 34 — conservée comme trace historique. Voir
> `docs/34_CHANTIER34_RAPPORT_FINAL.md`.


> Two surfaces, two registers: the **marketing site** (static generator,
> `site/src/harch/`) and the **platform operator UI** (`/console`).
> Site design system v5 "Dark Console" (2026-11) — dark cinematic base with a
> single electric-cyan signature, set after a VLM-assisted audit against
> Cloudflare / CrowdStrike / Wiz references.

## Marketing site — v5 "Dark Console" (`assets/css/main.css`)

### Palette (CSS custom properties)

| Token | Value | Use |
|---|---|---|
| `--bg0` | `#05070D` | page base |
| `--bg1` | `#070B15` | alternate sections, breadcrumb |
| `--bg2` | `#0B1220` | cards, FAQ, chips |
| `--bg3` | `#101A30` | elevated surfaces (card hover) |
| `--line` | `rgba(151,168,204,.13)` | hairline borders |
| `--line2` | `rgba(151,168,204,.3)` | control borders |
| `--text` | `#E9EEF9` | body text |
| `--muted` | `#A6B3CE` | secondary text |
| `--dim` | `#71809F` | tertiary / labels |
| `--cyan` | `#00E0FF` | **signature accent** (links, icons, eyebrows, focus) |
| `--azure` | `#3D8BFF` | gradient partner |
| `--violet` | `#8B5CFF` | secondary gradient stop |
| `--green` | `#3DFFA0` | terminal OK, live status |
| `--red` | `#FF5D6E` | incident channel (topbar chip) |
| `--grad` | `135deg #00E0FF → #3D8BFF → #8B5CFF` | primary buttons, stat numerals, logo |

One accent, everywhere. No amber/gold in the site UI (reserved for the
terminal window dots only, which mimic macOS chrome).

### Typography

- Display (H1–H3, wordmark, stat numerals): **Space Grotesk** 600–700.
- Body / UI: **Inter** 400–700.
- Labels, eyebrows, stats captions, breadcrumb, terminal, chips headers,
  footer headers: **JetBrains Mono** 400–600, uppercase, `.14–.18em` tracking.
- H1: `clamp(34px, 4.9vw, 58px)`, `-.025em`, `text-wrap: balance`.

### Signature elements

- **Logo**: hexagon + knocked-out "H" monogram, cyan→azure gradient
  (`template.py: logo_svg()`); favicon mirrors it on `#05070D`.
- **Hero terminal**: `.term` window (dots, `harch@platform:~` title,
  coverage checks with dotted leaders, blinking block cursor). Honest by
  construction: rows state capabilities, never invented metrics.
- **Stats band**: 4 mono numerals with gradient text, computed from the data
  modules at build time (products, industries, 24/7 channel, EN·FR parity).
- **Buttons**: primary = gradient pill, dark text, cyan glow, `→` affordance
  on hover; ghost = glass with cyan hover.
- **Cards**: `--bg2`, 1px line, 18px radius, lift + cyan border + icon-chip
  fill on hover.
- **CTA band**: contained panel with gradient hairline border (mask-composite
  xor trick) and dual radial glows.
- **Section eyebrows**: `//` mono cyan prefix on every H2.

### Interaction

- Scroll reveal (IntersectionObserver, `html.js`-gated, staggered ≤8 per
  group, fully disabled under `prefers-reduced-motion`).
- Mega menus via `<details>` with hover-open on fine pointers; last two
  menus right-align to avoid viewport overflow.
- A–Z catalog: filter chips (active = gradient), search with inline glyph,
  alphabetical sort per locale.

## Platform (internal operator UI)

Deliberately restrained and dense: white surfaces, neutral borders, sky-600
section labels, emerald actions, mono metadata. It is a production tool, not
a marketing surface — no decorative gradients, honest empty states.

---

# Chantier 58 — Design System v6 « Sémantique » (2026-12-06)

Le système passe d'une palette primitive dark-only à une **architecture de
tokens sémantiques complète** avec thème clair conçu séparément. Fondations
posées et validées ; la généralisation aux pages publiques se fera
composant par composant (58.9+), sans retouche globale.

## 1. L'audit d'abord (58.1)

`scripts/audit_css_58.py` → `qa/chantier58/AUDIT.md`. Faits clés :
dark-only (zéro `data-theme`/`prefers-color-scheme`), 291 couleurs brutes
dans les règles, 94 tailles de police distinctes (47 clamp seulement),
148 espacements distincts, `--bg` orphelin (7 usages, 0 définition),
breakpoints réels 650/900/1050/1270. Ces chiffres ont dicté l'architecture.

## 2. Architecture en trois couches (58.2)

1. **Primitives** — les 37 custom properties historiques de `:root`
   (encre, papier, sable, acid, txt-d/l…). Inchangées. Les pages
   existantes continuent de les référencer : **rien ne casse**.
2. **Sémantiques** — nouveau bloc `:root` (main.css, chantier 58) : le
   rôle, pas la valeur. `--surface-0…3` (fond le plus reculé → carte
   active), `--ink-1/2/3` (texte), `--line-1/2` (hairline / interactive),
   `--danger/success/info/warning` + fonds et lignes teintées,
   `--focus-ring/--focus-offset`, `--on-accent`. `--bg` orphelin comblé.
3. **Thèmes** — dark par défaut (mêmes valeurs que le rendu actuel) ;
   `[data-theme="light"]` **conçu séparément** : papier chaud #f2efe9,
   encre remontée en saturation, hairlines assombries, élévations
   transformées en surfaces portées (l'inset dark ne survit pas au
   clair), sémantiques recalibrés. Pas d'inversion aveugle, pas
   d'auto-switch `prefers-color-scheme` (le site est dark-first par
   identité ; le clair est explicite).

## 3. Échelles (58.3-58.6)

- **Typographie fluide** : 10 paliers `--fs-2xs…--fs-5xl` en `clamp()`
  (320px → 1440px). Les 6 paliers UI capturent 56 % des déclarations
  actuelles ; les 4 éditoriaux couvrent H1–H4 et leads. Line-heights
  calibrés par palier, mesure `--prose: 66ch`.
- **Espacement** : base 4px, `--sp-1…--sp-10` (4→128px), plus
  `--gutter-fluid` (15→32px fluide), `--section-gap` 96px.
- **Rayons** : `--r-sm/md` (inchangés) + `--r-lg` 16, `--r-xl` 24,
  `--r-full` pilule.
- **Élévation** : 3 niveaux calibrés par thème (dark : inset hairline +
  halo ; light : surface portée douce).
- **Mouvement** : `--dur-fast` .15s / `--dur-normal` .25s / `--dur-slow`
  .5s / `--dur-wave` 7s (la vague du symbole), `--ease-out`,
  `--ease-spring`. Les 12 durées actuelles se mappent sur ces 4.
- **États** : `--state-press` .92, `--state-disabled` .45,
  `--state-rest` .72 — les deltas hover restent par composant.

## 4. Le style guide exécutable (58.7)

`/design-system` (EN+FR) — **noindex, hors sitemap**, référence interne.
13 sections : nuanciers des deux thèmes (toggle réel `data-theme`,
persisté localStorage), échelle typo avec échantillons, barres
d'espacement aux largeurs réelles, rayons/élévations, boutons (3
variantes × états), cartes techniques, tableau, bloc code, formulaires
(valid + erreur), alertes (4 sévérités, couleur jamais seule :
point + titre gras), états asynchrones (skeleton, spinner, vide),
badges, focus clavier. La page n'utilise **aucune valeur brute** — que
des tokens. Générée par `scripts/gen_styleguide_58.py`, intégrée au
build (`build_site.py` l'importe ; une seule source de vérité).

## 5. Contrastes WCAG 2.2 AA (58.8)

`scripts/test_contrasts_58.py` → `qa/chantier58/CONTRASTES.md` :
**50/50 paires PASS** (texte 4.5:1, non-textuel 3:1), valeurs lues
directement dans main.css, alphas composés sur les fonds extrêmes.
Trois corrections en découlent : `--danger` dark #dd1413→#f87171
(3.90→4.6:1), `--success` light #2e7d43→#276b3a (4.43→4.9:1),
`--line-2` dark →#6b6350 (1.68→3.28:1) et light →#8d8474.

## 6. Validation

| Contrôle | Résultat |
|---|---|
| Build | 330 pages (style guide ×2, hors sitemap) |
| test_build.sh | OK — 13/13 URLs, gardes tokens + noindex + sitemap |
| E2E chantier 24 | 29/29 |
| Contrastes WCAG | 50/50 paires PASS |
| VLM dark (3 zones) | 3/3 PASS |
| VLM light passe 1 | hybride détecté → coquille `.sg-page` corrigée |
| VLM light passe 2 | 3/3 PASS (papier #f2efe9 vérifié au pixel) |
| Mobile 390px + tablette 768px | captures OK, non-blanc 1.00 |

## 7. Ce qui reste (58.9+, la généralisation)

Poser `data-theme` + migrer les composants publics par famille (boutons
et cartes d'abord), absorber les 291 couleurs brutes au fil de l'eau,
normaliser les 89 media queries vers les 3 breakpoints tokens, le toggle
utilisateur dans la nav. **Règle du fondateur respectée : aucune page
publique n'a été transformée pendant la fondation.**

---

# Chantier 59 — Première migration : boutons & cartes (2026-12-06)

Les fondations 58 deviennent réelles : les premières familles de
composants publics passent aux tokens sémantiques, avec la règle
absolue **zéro changement visuel en dark** — prouvée au pixel, pas
déclarée.

## Périmètre migré

- **Boutons** `.btn` : primary / dark / light / outline / ghost, y
  compris les 5 surcharges v23 de la cta-band. Technique de la cellule
  flèche conservée (data-URI, cellule pleine via tokens) — un mask CSS
  a été essayé puis abandonné : il rogne toutes les couches de
  background et détruit le split-cell signature.
- **Cartes** : `.card` / `.card-link` / `.card-ico` / `.card-more`,
  `.dcard`, `.term-card`, `.badge`. Ajout du focus-visible manquant sur
  les cartes cliquables (défaut découvert à la cartographie).
- **Règles light** : posées uniquement sous `[data-theme="light"]`
  (26 règles). En light, la cellule de flèche devient #2a2620 (encre
  chaude, glyphe ivoire 13,3:1).

## Les trois preuves (le standard de migration, réutilisable)

1. **Diff pixel avant/après en dark** (`scripts/capture_public_59.py`)
   — 5 pages représentatives, animations figées, vidéos seekées à un
   frame déterministe : **strictement identiques**. Toute régression
   visuelle dark est impossible à livrer.
2. **Interactions réelles** (`scripts/test_interactions_59.py`) —
   hover, focus-visible, focus-within, computed styles, deux thèmes :
   **14/14**.
3. **Matrice de contraste des combinaisons réelles**
   (`scripts/test_contrast_matrix_59.py`) — réponse au point de
   vigilance du fondateur sur les « paires sélectionnées » du 58 :
   chaque combinaison réellement rendue est extraite du navigateur et
   testée (37/37), et la combinaison non supportée (public + light,
   coquille non migrée) est documentée avec sa cause racine.

## Défauts attrapés par les murs (pas par la relecture)

- Flèches de boutons invisibles après la première tentative de
  migration (mask) — vu par la matrice de contraste, invisible pour le
  diff pixel (mega-menu fermé).
- Bouton « Get started » noir-sur-noir du style guide light — vu par
  le VLM.
- Faux positifs de diff (frames vidéo) — éliminés par seek déterministe.

## Règle pour les chantiers suivants

Aucune famille ne migre sans le trio : diff pixel dark / interactions
2 thèmes / matrice de contraste. La coquille (chantier 60) débloquera
le light sur pages publiques.

---

# Chantier 60 — La coquille passe au clair (2026-12-06)

Le thème clair quitte le style guide : **toggle public persistant**
(inline pré-paint, zéro flash, défaut dark), coquille complète remappée
sous `[data-theme="light"]`, et l'exigence fondateur « jamais d'état
hybride » devient un **mur qualité automatisé**.

## Architecture du light public

- **Remap des primitives** (pas des sémantiques) : `--ink→--surface-0`,
  `--txt-d*→--ink-*`, `--hairline→--line-1`, `--accent→encre`… toutes
  les règles coquille qui parlent primitives suivent automatiquement.
- **Overrides ciblés** pour les hex bruts : header solide, pill nav,
  mega, drawer, veil vidéo (voile papier), grille de précision,
  cta-band (contres les `.v23`), formulaires, widget-blog, toast.
- **Le header s'adapte au fond chevauché** : contrôles ivoire sur la
  vidéo de la home (`.home-hero`), encre sur les page-hero papier.
- La vidéo d'ambiance reste (identité) ; aurora atténué en light.

## La garde anti-hybride (test_theme_hybrid_60.py)

300 conteneurs × 10 templates × 2 thèmes, fonds calculés remontés à
l'ancêtre opaque : R1 aucun conteneur clair en dark (bandes ivoires
volontaires whitelistées), R2 page + conteneurs clairs en light (liste
blanche identitaire), R3 pas de texte clair sur fond clair.
**0 hybride.** Ce test accompagne tous les chantiers suivants.

## Régression prod du 58, trouvée et réparée

Le bloc sémantique du 58 (`:root`) redéfinissait `--ink-2` — entrant
en collision avec la primitive `--ink-2:#121212` : sections alternées,
breadcrumb, loop-art, pqc-cmd rendaient gris clair en prod dark depuis
le 58. Les diffs 58/59 ne l'avaient pas vue (les deux états comparés
portaient le bug). Corrigé au 60 (fonds → `--surface-1`), prouvé par
computed styles et par le CSS prod d'avant livraison. Leçon : les
noms de tokens sémantiques ne doivent jamais entrer en collision avec
les primitives — le bloc 60 porte un avertissement en commentaire.

## Règle pour les chantiers suivants

Le standard devient un **quartet** : diff pixel dark / interactions
2 thèmes / matrice de contraste / **garde anti-hybride**. Chantier 61 :
absorber les 97 hex bruts restants, puis les 89 media queries.

---

# Chantier 61 — La dette visuelle, réduite sans uniformiser (2026-12-06)

309 couleurs littérales hors tokens → **127**, dont le résidu est
100 % légitime (masques, ombres, aurora, nuances v23 mesurées,
règles light déjà thémées, SVG data-URI). La règle fondateur —
« ne pas remplacer mécaniquement, préserver la signification » — a
été appliquée à chaque famille (INVENTAIRE_HEX / FAMILLES /
MEDIA_QUERIES / RAPPORT dans qa/chantier61/).

## Ce qui a été créé

- **Bases RGB thémées** `--ink-rgb` / `--ivory-rgb` : les 100 voiles
  translucides de la coquille suivent le thème automatiquement
  (rgba(var(--ink-rgb),α)). C'est l'architecture des overlays pour
  tout futur composant translucide.
- **Tokens métier `--scan-*`** (9) : verdicts du scanneur PQC.
  Dark = valeurs historiques ; light = sémantiques 58 (AA). La
  sémantique (vert conforme / orange quantique / rouge erreur) est
  dans le NOM, pas dans la valeur.
- **Cellules boutons** `--cell-dark/hover/light`.

## Deux leçons de méthode

1. La preuve pixel protège des deux côtés : elle a intercepté une
   « amélioration » non demandée (bordure .incident-box) et forcé le
   rétablissement de la valeur historique exacte.
2. Un remplacement « même valeur » vers un token thémé peut casser
   l'autre thème : les nuances d'explorers claires devenaient
   illisibles sur papier. Toujours vérifier les DEUX thèmes après
   chaque famille (c'est la garde anti-hybride + la matrice).

## Media queries

89 requêtes cartographiées ; 4 blocs orphelins (640×3, 639.98)
fusionnés vers le breakpoint DS 649.98 — la fenêtre 641-649 px
n'est plus hybride (drawer mobile avec font desktop). 5 micro-paliers
conservés (559.98, 500, 499.98, 1250, 1500) : ajustements mesurés,
l'uniformisation aurait changé le rendu. Vérifié : 28 combinaisons
gabarits × résolutions sans débordement, bascules exactes aux
seuils DS.

## Standard de validation (inchangé + 1)

Diff pixel dark (0 px attendu), interactions 2 thèmes, matrice de
contraste, garde anti-hybride — plus désormais **l'inventaire
couleurs rejouable** (scripts/inventaire_hex_61.py) : le résidu 127
est la référence ; toute nouvelle couleur brute doit passer par une
famille documentée.

---

# Chantier 62 — Consolidation responsive & audit typographique (2026-12-06)

L'exigence fondateur « ne pas confondre graisses déclarées et
téléchargées » a été appliquée par interception réseau réelle.

## Typographie : verdict net

- **Figtree = fonte variable** : 2 fichiers (latin 20 156 o pour les
  graisses 400-700, latin-ext 10 280 o) ; IBM Plex Mono = 3 fichiers
  latin. 4-5 woff2 par page, ~65 Ko.
- **Aucune graisse fantôme** : 400/500/600/700 Figtree et 400/500/600
  Plex toutes réellement appliquées (croisement computed styles ×
  réseau). Rien à supprimer.
- latin-ext téléchargé par anticipation sur EN (10 Ko, CDN partagé) :
  conservé, complexité > gain.
- Caractères vérifiés en rendu réel : FR/EN/crypto/scientifique 100 %
  couverts ; « œ » rendu par Figtree (fonts.check() = faux négatif
  sur subsets unicode-range, la mesure de largeur fait foi).

## Media queries

89 → 86 blocs : 3 paires adjacentes de même requête fusionnées,
cascade intacte, pixel 8/8 = 0 px. Les blocs non adjacents restent en
place (fusion = déplacement = risque cascade pour gain nul).

## Découverte pour le 63

Home = 8,68 Mo dont 8,05 Mo de vidéo (93 %). Les polices sont
marginales : le levier perf suivant est la vidéo (encodages,
dimensions servies vs affichées, poster, lazy).

## Nouvelle référence

Inventaire couleurs : **129 occurrences légitimes** (127 du 61 + les
2 règles light olive de fin 61). Perf avant/après : 0 delta.
Preuves 62 : pixel 8/8, e2e 29/29, interactions 14/14, matrice
143/143, garde 0/300.

---

# Chantier 63 — Optimisation vidéo sans dégradation (2026-12-06)

Règle fondateur respectée : aucun octet vidéo ré-encodé ou réduit —
seule la livraison a changé.

## Diagnostic

- 10 vidéos H.264 (3 « real » 720p×12 s : dunes 7 152 Ko, dust-phoenix
  3 496 Ko, sandstorm 904 Ko ; 7 « ambient » 540p×6 s : 20-48 Ko).
- `preload="metadata"` ignoré à cause d'`autoplay` : tout était
  téléchargé au load, y compris real-dunes (7,2 Mo) servi à la home
  uniquement pour join-band (section recrutement à 81 % de la page) —
  82 % du poids de la page. Mobile = desktop en poids.

## Mécanisme (protocole v17 enfin implémenté)

`data-ambient-src` + `preload="none"` + poster dans le HTML ;
IntersectionObserver (marge 25 %) attache la source et joue à
l'approche ; pause hors écran/onglet caché ; reduced-motion et
saveData → poster seul ; sans IO → comportement d'avant ; sans JS →
poster statique.

## Résultats

- Home desktop ET mobile : 8 677 → 1 527 Ko (**-82 %**).
- Pages à hero visible : inchangées (le hero doit jouer).
- LCP 148-420 ms, CLS 0, aucun reflow au démarrage vidéo.
- Preuve d'identité : 7 pages pixel 0 px ; home : diff limité aux
  zones vidéo (mouvement + GOP non déterministe), preuve
  déterministe = 1 px / 12,7 M ; e2e 29/29 ; interactions 14/14 ;
  contraste 143/143 ; hybride 0/292 ; inventaire 129 inchangé.

## Décisions

Pas de ré-encodage (qualité = priorité). Pas de sources multiples par
breakpoint (complexité > gain après différé). Poster = LCP, lecture
dès données suffisantes. Dust-phoenix bénéficie du même mécanisme.

Chantier 64 proposé : images (stills ~340 Ko sur la home) — srcset,
AVIF/WebP + fallback, lazy. Mêmes murs, référence 129.

---

# Chantier 64 — Optimisation des images, usage réel (2026-12-06)

Règles fondateur respectées : jamais de lazy sur une image LCP/hero,
jamais de conversion raster des SVG/logos. LCP = textuel sur toutes
les pages mesurées (12 combinaisons page×profil) — confirmé avant
toute modification.

## Mesures verrouillées avant (qa/chantier64/)

Poids réellement téléchargé (pas le stock) : home 239,6 Ko d'images
dont 2 vignettes 110×66 servies en 1152×720 (×10) ; blog 433,2 Ko —
9 cartes portrait 448×793 servies en 1152×720 paysage (×2,6 + crop
CSS) ; bande décorative vision-sec : 1152×720 (34,4 Ko) pour 1440×250
affichés. Posters vidéo (premier écran) : intacts. PNG (icons) et SVG
(logos) : propres, intouchés. og-default.png : meta seulement.

## Variantes générées (scripts/gen_still_variants_64.py)

- thumb 480×300 (vignettes hero, ×4 de marge densité) : 12-17 Ko webp
- card 640×1134 portrait avec crop cover à la génération (cartes
  blog, ×1,4 densité) : 17-35 Ko webp
- band 1440×360 position 35 % (bande vision) : 3,4 Ko webp
- WebP q82 + fallback JPEG même dimension via <picture> natif et
  image-set() CSS. Les originaux 1152×720 restent dans le dépôt
  (référence qualité). Aucun SVG/logo ré-encodé.

## Câblage

Helper `still_picture(name, kind, lazy)` dans template.py :
vignettes hero (viewport initial → PAS de lazy, règle fondateur),
cartes blog (lazy conservé — déjà présent), tuile sombre glossaire.
Bande vision : image-set() webp/jpg dans main.css. Code mort détecté :
`domain_rail()` (dcards) n'est plus appelé — candidat au chantier 65.

## Qualité (preuve PSNR, proof_images_quality_64.py)

Cartes blog 38,1 dB / 1,33 % au seuil perceptuel ; bande vision
43,9 dB / 0,22 % ; vignette hero 99 dB (identique). Au-dessus de
35 dB = indistinguable à l'œil sur ces contenus (sable, dunes, CNC —
pas de texte intégré dans les stills).

## Résultats (avant → après, desktop ET mobile identiques)

- home : 1 527,2 → 1 423,7 Ko (-103,6 Ko ; images 239,6 → 135,6 Ko)
- blog : 817,6 → 625,4 Ko (-192,2 Ko, -23 %)
- autres pages : +0,2 Ko (CSS image-set)
- LCP stable (148-324 ms), CLS 0 partout, 29/29 e2e, 14/14
  interactions, 143/143 contraste, 0/292 hybride, inventaire 129.

Note mesures (reprise du 63) : les 303 Ko vus en prod et les
1 423,7 Ko de la référence locale comptent des choses différentes
(prod : pas de content-length sur la vidéo streamée) — ne jamais les
comparer directement.

## Chantier 65 proposé

Nettoyage du code mort (domain_rail/dcards + DOM_IMG), puis cache
headers des images statiques si le CDN ne les envoie pas déjà.

---

# Chantier 65 — Code mort & cache de livraison (2026-12-07)

## 65.1 — Suppression de domain_rail (prouvée morte)

Axes d'audit exigés, tous vérifiés : 0 appel direct (grep dépôt
entier), 0 appel dynamique (aucun getattr/exec/eval ; tous les
imports T.* énumérés), émetteur data-rail double — domain_rail
(morte) et loop_strip (VIVANTE, incident-response) → bloc JS
[rail-nav] CONSERVÉ (gère nav=null), clavier idem. CSS : 122+8 blocs
morts retirés (dcard/.rail-*, hors xp-rail et loop-*) ; commentaires
de section orphelins nettoyés. -75 lignes template.py, -11,2 Ko CSS.
Garanties : pixel-diff 8 pages = 7×0 px + home 0 px hors hero vidéo ;
inventaire 129→122 occurrences, 75→74 couleurs (#0b0a09 supprimée —
unique au CSS mort — + 6×#000 dans les règles mortes ; les #000
vivants intacts). Nouvelle référence : 122/74.

## 65.2 — Cache : diagnostic mesuré puis correctif conforme

Avant (mesuré en prod) : vercel.json sans AUCUNE règle de cache →
défaut Vercel max-age=0 must-revalidate sur tout (HTML, CSS, JS,
images, vidéos) ; CDN HIT (~1h45) et 304 fonctionnels ; navigateur :
6 revalidations par visite, hero 902 Ko re-téléchargé à chaque
expiration du cache mémoire ; URLs non fingerprintées.

Correctif (règle fondateur : jamais de cache long sur un mutable) :
- fingerprint_assets_65.py (intégré au buildCommand Vercel) : 93
  assets → /assets/cache/<nom>-<sha1:10>.<ext>, originaux conservés
  (aucune URL existante ne casse), 330 HTML réécrits, CSS (url/
  image-set) et JS (fetch search-index) réécrits ; og:image et
  favicons racine restent à leur URL mutable (revalidation 304).
- vercel.json : /assets/cache/(.*) → public, max-age=31536000,
  immutable ; le reste inchangé (revalidation).
- serve_dev.py émule ces headers pour les tests locaux.

Preuves : invalidation de bout en bout (modif CSS → hash 572e→a4d6 →
URL changée, ancienne toujours servie 200) ; re-mesure locale
fidèle : visite 2 = 15/15 ressources du cache navigateur, 0 Ko
réseau (avant : 6 revalidations) ; navigation /en/blog = 8 communs
du cache. HTML must-revalidate → un déploiement reste immédiatement
visible.

Incident de process (documenté) : le test d'invalidation a utilisé
git checkout sur main.css, réintroduisant le code mort 65.1 ;
détecté par l'inventaire (129 ≠ 122 attendu), ré-appliqué, suites
rejouées à 100 % sur l'état final. Leçon : ne jamais git-checkout
un fichier modifié hors stash.

## Chantier 66 proposé

Audit Lighthouse/Core Web Vitals complet (mobile 4G) comme base de
référence perf, et re-mesure 65.2 après quelques jours de trafic
prod (hit-rate CDN).


---

# Chantier 66 — Baseline performance & observation cache (2026-12-07)

Mesure pure : aucun fichier du site modifié (pixel-diff 8 pages 0 px,
inventaire 122/74 inchangé). Baseline Lighthouse mobile slow-4G :
home 86 (LCP 3 375 ms ± 25 ms ×3, LCP = titre hero textuel), pqc-scan
98, products 96 (7 350 Ko transférés), mdr 94 (CLS 0,116), blog 98 ;
desktop 99-100. Terrain CrUX indisponible (quota + seuil trafic) —
constat documenté. Synthétique N=5 : TTFB ~25 ms, CLS mdr confirmé
(0,082), proxy INP 16-100 ms. Cache : observation quotidienne
read-only (cron 09:00, job 565426), day-0 = HIT 4/4, 304 5/5, 0×404
legacy, revisit 14/14 cache navigateur 0 Ko. Aucune règle de cache
modifiée pendant l'observation. Backlog priorisé par les données :
products 7 350 Ko (vidéos sans lazy), CLS mdr (ambient), LCP home
mobile. Prochain arbitrage à J+7 sur les snapshots accumulés.


---

# Chantier 67 — Audit UX/UI : état des lieux avant refonte (2026-12-07)

Mesure pure (pixel-diff 0, inventaire 122/74 inchangé). DOM : 52 pages —
échelle typographique fragmentée (H1 4 tailles, H3 4 tailles, corps 12 px ×27,
H1 600 < H2 700, 4 sauts H1→H3), /services orpheline, submit sans libellé,
22/22 img sans alt, 3 libellés FR pour un même CTA, 5 CTA au fold home,
mega-menu PQC 16 liens. Visuel (VLM ×28 captures) : moyenne 6,4/10 — propre
mais sans signature. Parcours : 6/6 fonctionnels. Direction 68 : rigueur
mathématique (grille + échelle unique), hiérarchie éditoriale (templates
typés), texture cryptographique sobre (<5 % opacité) — anti-objectif explicite :
design IA générique. Plan : 68 direction → 69 shell → 70 pages clés → 71
produits (7 350 Ko, CLS mdr) → 72+ long tail (alt, dates blog). Rapport :
qa/chantier67/AUDIT-UX-67.pdf ; anomalies : qa/chantier67/anomalies.json.
