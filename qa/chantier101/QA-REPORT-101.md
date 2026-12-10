# Chantier 101 — les limites du restart passées : e2e, matrice de contraste, régression verte

Date : 2026-12-10 · Build : 336 pages (167 EN + 167 FR) · suite du chantier
100 (le restart papier).

## 0. Contexte

Le QA-REPORT-100 fermait le restart avec trois limites avouées : (1) la
suite e2e `e2e_critical_paths.py` échouait sur 7 parcours — sélecteurs
pré-f91 obsolètes ; (2) la matrice de contraste complète n'était pas
re-passée ; (3) la couverture palantir.com restait à approfondir au fil
des futures captures du fondateur. Ce chantier liquide les deux
premières : tout est re-mesuré, corrigé à la racine et vert.

## 1. E2E : 37/37 — les 7 échecs étaient des sélecteurs morts

Diagnostic : les 7 échecs préexistants (chantier 93) pointaient des
sélecteurs d'une UI disparue depuis les chantiers 60→100 :

- `button[data-nav-toggle]` n'existe plus : le menu mobile vit dans
  l'overlay « The Chain » ouvert par `button[data-open-nav]` ;
- `a[href='/en/products/network-security']` cliqué depuis la home :
  les liens domaines ne sont plus sur la home mais dans le hub A–Z ;
  le test va maintenant au hub d'abord (`goto /en/products` puis clic) ;
- `summary:has-text('Products')` (mega-menu ancien) : remplacé par The
  Chain — ouverture mesurée (`#navov.is-open`), hover sur l'item
  Products (les sous-listes s'ouvrent en `:hover/:focus-within`),
  clic sur le lien domaine dans l'overlay ;
- `a.lang-switch` invisible à 375px : `.hdr-lang` est masqué sous
  379px ; le switch langue mobile vit dans les liens légaux du footer
  (`.footer-legal-links a.lang-switch`) ;
- blog : le filtre masque par `style.display` (main.js) — le compteur
  passe à `.blog-card:visible`.

La suite ne teste pas moins : elle teste le site réel d'aujourd'hui.
Résultat : **37/37 passés** (desktop + mobile), rapport
`qa/e2e_report.json`.

## 2. Matrice de contraste : 114/114 — trois familles corrigées à la racine

`scripts/test_contrast_matrix_59.py` re-passé complet : 92/114, 22
échecs. Chaque échec mesuré, cause racine trouvée, corrigée dans
`main.css`, matrice re-passée : **114/114 PASS, 0 échec**.

### Famille 1 — flèches de boutons invisibles en thème sombre (12 échecs)

Cause racine : les data-URI SVG des `::after` de `.btn-dark` /
`.btn-primary` / `.btn-outline` portaient un stroke codé dur
`#1a1815` (encre claire) ; en thème sombre la cellule devient claire
(cellule `--paper` inversé = #f3f1ec) → glyphe sombre sur cellule
sombre à 1.04:1.

Correctif : les data-URI deviennent des tokens `--arrow-ink` /
`--arrow-paper` dans `:root`, avec inversion `[data-theme="dark"]`.
Le papier reste le défaut ; le sombre reste l'option explicite.

### Famille 2 — `--on-accent` indéfini (4 échecs styleguide)

Cause racine : `gen_styleguide_58.py` utilisait `var(--on-accent)`
pour `.sg-btn.primary` (couleur du texte sur fond encre) — token
jamais défini dans main.css → la couleur tombait en héritage → fg==bg
(1.00:1) dans les deux thèmes.

Correctif : `--on-accent` défini dans `:root` (papier) et dans
`[data-theme="dark"]` (encre sombre : en sombre le fond `.primary`
devient clair, le texte doit devenir sombre). Vérifié dans les deux
thèmes.

### Famille 3 — `--ink-3` en texte réel à 3.33:1 (6 échecs)

Cause racine : `#8b857a` sur papier = 3.33:1 (< 4.5). Les sondes
touchées : `.footer-h`, `.cform label`, `.breadcrumb a`,
`.hero .lede` / `.page-hero p` — du vrai texte, pas de la décoration.

Correctif mesuré en Python (seuils WCAG recalculés) :
- light : `#8b857a` → `#6f6a60` = **4.59:1** sur papier (et 4.23:1
  sur paper-3, non sondé en texte) ;
- dark : `#8b857a` → `#948e83` = **5.01:1** sur paper-3 sombre
  (était 4.45:1).

### Preuve pixel des corrections

`scripts/capture_101.py` + `qa/chantier101/captures/` : captures
papier/sombre des 3 pages sonde (home, contact, design-system) dans
les DEUX thèmes via le vrai bouton toggle. Mesure pixel sur la capture
sombre : la cellule flèche du CTA contient **5 534 pixels de glyphe
sombre** dans la cellule claire — la flèche est visible, plus de
1.04:1. Fichier de faits : `qa/chantier101/arrow_facts.json`.

## 3. Régression complète — tout vert après correctifs

- `test_build.sh` : **OK** — build 336, parité 167/167, sitemap 332
  URLs 0 doublon, 13/13 URLs servies.
- `audit_dist.py` : 336 HTML, aucun problème.
- `e2e_critical_paths.py` : **37/37** (re-passé après les correctifs
  CSS — le thème toggle et les boutons n'ont rien cassé).
- Matrice 59 : **114/114**.

## 4. Limites honnêtes

- La couverture palantir.com (todo « captures du fondateur à venir »)
  reste ouverte : les 9 captures du référent sont transcrites (chantier
  93) ; les prochaines images du fondateur placeront les motifs
  suivants sur cette base.
- La famille d'icônes non-sondées (social du footer, etc.) reste au
  seuil 3:1 non-texte et passait déjà en échantillonnage ; non
  re-sondée ici (hors sondes de la matrice).
