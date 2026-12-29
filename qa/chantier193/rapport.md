# Chantier 193 — la vague 3 : les neuf pages restantes au niveau

29 déc. 2026 · suite directe du 192. Le journal disait « reste au scan :
/compare, /enterprise, /integrations, /security, /demo, /about, /partner,
/blog, /resources ». La vague 3 les prend toutes — avec la méthode constante,
d'abord le scan, ensuite le module.

## Le scan (r129, enrichi)

`scripts/c193_scan_remaining.py` — probe DOM enrichi sur les 9 pages
(c193_profile.json : h1/h2/h3 + y, accordéons, tabs, canvases, keyframes,
CTA, texte par section) + capture pleine page + lecture VLM structurelle par
région (`c193_sheets.py`, 3 planches). /partner, absent du r129 initial,
probe refait. Le tout consigné dans l'Excel : **feuille « Scan Trident v3 »**
(43 lignes) + **« Plan chantier 193 »** (11 feuilles au total).

**Le verdict de vague** : quatre pages (demo, blog, partner, compare) sont
AU-DELÀ de la référence en profondeur — l'écart y est du polissage, pas des
modules. Les modules signatures manquants se concentraient sur cinq pages.

## Ce qui a été fait

- **193-a — /security, le panneau ACCESS LOG** (`components/mocks/access-log.tsx`)
  : « Spot every probe in your own logs » — le terminal nuit où chaque
  requête de la run 041 est une rangée attributable (timestamp, méthode,
  chemin, statut, IP egress RFC 5737, request-id). Le chip
  `x-harch-request-id` de l'entête se copie au clic (confirmation 1,1 s —
  vérifié : clipboard = la valeur). Huit rangées s'encrent une à une
  (340 ms, une fois, IO 0,3, reduced-motion statique). La rangée F-001 et le
  retest 403 sont surlignés avec leur note — le drop list visible depuis
  l'extérieur aussi. La FAQ le disait en prose ; le module le montre.
- **193-b — /enterprise, le bloc « Talk to the founder »** :
  `session-form.tsx` étendu (props `topic`, `interestAreas`, `submitLabel`,
  `targetLabel` — aucun changement d'API, le topic « pilot » est dans
  l'allow-list de /api/lead). H2 centré + 4 chips sujets (Cloud exposure /
  Web & API pentest / Identity paths / Sensitive data, aria-pressed,
  mono-sélection) + la carte formulaire. La grammaire « Talk to the team » de
  la référence, la voix Harch : le founder, pas l'équipe.
- **193-c — /resources, les rayonnages** : le TOC groupé (01 / The methods —
  02 / Cloud and buying, têtes display numérotées, hairlines) + « Where Harch
  fits » en 3 cartes produits (web-app pentest / cloud security / PR review)
  au lieu de 2 boutons ghost.
- **193-d — /about, la bande dessinée** : la vague en matrice de points de la
  référence, montée avec SignalField (jamais servi jusqu'ici) sous le display
  « Understand the path. Verify the fix. » — avec le fix mesuré (voir la
  leçon ci-dessous) : le texte sur nuit pleine, le champ en bande DESSOUS,
  gain 0,55.
- **193-e — /integrations, la 5e catégorie** : « 05 — Defend, preview » —
  section nuit, 4 chips de surfaces (Monitor mode / Defend mode / Canary
  routes / Session wall), 3 rangées, CategoryLink → /defend. La référence a
  5 catégories ; nous en montrions 4.
- **193-f — /compare, l'ancre** : `#table` sur la matrice + le CTA secondaire
  du hero « See the comparison » → #table, le lien texte de la référence.

## QA

- tsc 0 erreur · build 56/56 SSG
- Sweep final re-deroulé après le dernier build : **47/47 routes clean en
  390 ET en 1440** (200 · 0 px de débordement · 0 erreur console)
- Ronde VLM sur les 6 modules (settle ≥ 2,2 s) : **6/6 PASS** après un fix
  (voir la leçon) — panel 8/8 rangées alignées, chips+formulaire lisibles,
  rayonnages + 3 cartes, bande lisible, section 05 lisible, matrice 4×6
  propre. Captures : `qa/chantier193/captures/`.
- Interaction QA : chips mono-sélection vérifiées (« Identity paths »
  sélectionné au clic), formulaire /demo INCHANGÉ (6 champs, 0 fieldset
  chips, submit « Book the walkthrough »), copy chip → clipboard
  « x-harch-request-id: hr-041-a3f9 »

## La leçon de vague (consignée, encore)

Le premier montage de la bande /about lavait les CTA : les alphas du canvas,
calibrés pour un hero haut, empilaient les cellules de crête en bande quasi
solide (mesuré au pixel : rgb(170,170,171) derrière les boutons). Fix mesuré,
pas deviné : la composition de la référence (texte au-dessus, diagramme
en-dessous), bande nuit pleine pour le texte, champ en strip 240-300 px
dessous, et un prop `gain` (× alphas) pour que la crête reste un tramage.
Re-capture : nuit pleine sur la zone de texte, VLM PASS. Le DOM et le pixel
d'abord, l'impression ensuite. (Noté aussi : la capture pleine page ne
scrolle pas — les Reveal sous le pli restent invisibles dessus ; armer le
scroll avant de capturer, sinon la VLM juge une page qu'elle n'a pas vue.)

## Dette

Aucune nouvelle. Le site est maintenant : /products complète (10) + /attack +
/solutions (10) + les quatre pages 189 + les six modules de la vague 3 —
chaque route au niveau de la référence ou au-delà, sweep 47/47 pour le
prouver. Les essais VLM des pages déjà au-delà (demo, blog, partner, compare)
n'ont relevé aucun module manquant — la prochaine vague est du grain fin
(micro-dettes 190, ronde VLM mobile).

## 193.1 — la ronde VLM mobile (le grain fin annoncé)

Six modules re-capturés à 390px, VLM individuelle par module :

- **enttalk, abtband, cmptable : PASS** — empilement propre, rien coupé.
- **seclog : DEFECT réel, mesuré puis corrigé** — l'encre ne partait PAS à
  390px : l'hôte mesure 1529px (les rangées wrappent), le seuil IO 0,3
  exigeait 458px visibles — la carte restait noire jusqu'à ~200px de scroll
  profond (une dead zone, exactement l'anti-pattern que le mandat chasse).
  Mesure : scrollIntoView(#logs) → 0/8 lit ; scrollIntoView(panneau) → 8/8.
  Fix : seuil 0,12 (l'encre part à l'arrivée du panneau). Re-mesure : 8/8
  lit au scroll du haut de section.
- **resshelves : DEFECT réel, corrigé** — la numérotation des rangées
  reprenait la position GLOBALE du guide (01, 02, 04 — le saut de 03, vu à
  la VLM desktop puis confirmé au DOM). Fix : numérotation par rayonnage
  (01–03 / 01–02, la grammaire de la référence). Re-mesure : ['01','02','03',
  '01','02'].
- **intdefend : faux positif de capture** — le headline « coupé derrière la
  barre » est la capture qui pose la section sous la nav sticky ; aucune
  ancre ne vise cette section, le flux normal sous la nav est le
  comportement. Rien changé — mesure avant de changer.

**Conséquence pour la suite** : le seuil IO 0,3 du kit est sain pour les
hôtes courts, cassant pour les hôtes plus hauts que ~2,8 viewports mobile —
audit des seuils par mock (0,15 à 0,5 aujourd'hui) inscrit comme première
ligne de la prochaine vague, avec la méthode de mesure ci-dessus.

Sweep re-deroulé après les deux fixes : 47/47 clean en 390 ET 1440.
