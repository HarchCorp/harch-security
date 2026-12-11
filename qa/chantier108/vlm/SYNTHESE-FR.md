# Chantier 108 — Synthèse VLM « groupe fr » (FR + mobile 390 px + thème sombre)

- **Date** : 2026-12-11 (UTC)
- **Harnais** : `scripts/vlm_108.py fr` — 15 captures analysées par `z-ai vision`
  (grille de cohérence inter-pages : chrome, grammaire, anomalies localisées, mobile, note /10).
- **Entrées brutes** : `qa/chantier108/vlm/*.vlm.json` (15 fichiers) +
  `qa/chantier108/vlm/vlm_synthese_fr.json` (source de la présente synthèse).
- **Composition du groupe** : 5 pages FR desktop (`fr-*`), 6 mobiles 390 px (`m-*`),
  4 thème sombre desktop (`en-*-dark`). 15/15 réponses exploitables, 0 erreur CLI.

## 0. Règle d'adjudication — rien n'est une vérité absolue

Précédent chantier 107 : **10 allégations VLM avaient été réfutées par mesure DOM**
(ex. « titres des cartes M1–M5 tronqués » réfuté par `scrollWidth == clientWidth` ;
« labels collés au bord » réfuté par marge mesurée 41–71 px). Par conséquent :

- **chaque allégation ci-dessous est à considérer « à vérifier par mesure »** (DOM /
  `getBoundingClientRect` / styles calculés / échantillonnage de pixels) avant tout correctif ;
- les catégories à plus haut risque de faux positif sont explicitement signalées :
  **texte tronqué, chevauchement, élément non stylé, colonne vide** ;
- deux constats de harnais (lus dans `scripts/capture_108.py`, vérifiables) pèsent sur
  l'adjudication :
  1. **les captures sont des viewport-shots** (`pg.screenshot` sans `full_page`) — donc
     *tous* les « footer non visible » (15/15) et la plupart des « coupé en bas » sont des
     artefacts de cadrage, pas des défauts de page ;
  2. **les 6 captures `m-*` servent la locale EN** (URLs `/en/…`, tuile « FR » visible dans
     le header, bandeau « read the standards ») — elles auditent la famille *mobile*, chrome
     strictement identique à celui des pages FR.

## 1. Tableau — capture → note → anomalies (résumé)

| Capture | Note | Anomalies alléguées (résumé court) |
|---|---|---|
| fr-home | 8/10 | lignes mono bas du hero peu contrastées sur photo ; ligne blanche « des normes FIPS… » sur bâtiments clairs (droite) |
| fr-products | 6,5/10 | carte 5 « Orchestrat… » tronquée ; chevrons › débordent entre cartes ; colonne gauche déséquilibrée (gros vide ~870 px) |
| fr-blog-article | 8/10 | sommaire « Dans cet article » coupé à l'entrée 2 (crop ?) ; colonne de lecture ~280 px étroite ; CTA « Tout voir » sémantiquement orphelin |
| fr-contact | 8,5/10 | jointure grise entre « Démarrer » et sa tuile flèche ; 3e carte Canaux coupée par le cadre (crop ?) |
| fr-services | 6/10 | console « Services par étape » : gris très sombre sur noir quasi illisible ; labels d'étape affichés *sous* les services ; panneau tronqué en bas ; vide hero gauche |
| m-products | 7/10 | lien advisory rogné/chevauché par le header ; « GET STARTED » gris/crème limite en barre basse ; liste chaîne coupée après « 04 Migration » (crop ?) |
| m-blog-article | 8/10 | lien advisory « read the standards » tronqué par le bandeau/header — seul défaut |
| m-contact | 7/10 | flèche ↘ flottante détachée du bouton « Contact us » ; carte Canaux masquée par la barre CTA fixe ; ticker chevauche le header |
| m-platform | 7,5/10 | lien advisory rogné ; paragraphe final rogné par la barre d'action fixe (padding-bottom ?) |
| m-glossary | 7,5/10 | ligne 2 de l'advisory rognée par le header verre ; demi-droite du bouton « Resources ↘ » en « gris plat non stylé » |
| m-pricing | 7,5/10 | lien advisory tronqué/masqué ; largeurs de CTA inégales ; respiration ~60 px au-dessus de la hairline |
| en-home-dark | 8/10 | lien advisory acide sur crème peu contrasté ; ligne hero perd le contraste sur ciel clair |
| en-products-dark | 6,5/10 | « Orchestration » tronqué (carte 5, même allégation que fr-products) ; connecteurs ▷ collés au texte ; lien advisory acide/crème |
| en-pricing-dark | 8/10 | espace mort ~200 px / « colonne droite vide » dans la section d'intro ; lien advisory un peu faible (mineur) |
| en-contact-dark | 8,5/10 | aucune anomalie démontrée sur la portion rendue ; 3e carte coupée par le cadre (crop ?) ; lien advisory hors CTA (mineur) |

Moyennes alléguées : FR **7,4** · mobile **7,4** · sombre **7,75** · groupe **7,43**.
(Notes VLM, pas des mesures — voir §0.)

## 2. Défauts récurrents DÉDUPLIQUÉS (plusieurs captures)

| # | Défaut récurrent | Localisation exacte | Captures | Sévérité |
|---|---|---|---|---|
| R1 | Lien du bandeau advisory (« read the standards → ») rogné / masqué / chevauchant le header à 390 px | bandeau `aside.advisory`, haut de page, avant le header | m-products, m-blog-article, m-contact, m-platform, m-glossary, m-pricing (**6/6 mobile**) | **dégrade** |
| R2 | Lien advisory vert acide sur fond crème = contraste faible (le bandeau passe au crème en thème sombre) | `aside.advisory` sous `[data-theme="dark"]` | en-home-dark, en-products-dark (explicites), en-pricing-dark, en-contact-dark (mineurs) — **4/4 sombre** | **dégrade** |
| R3 | Barre d'action fixe mobile (« FREE TLS SCAN / GET STARTED ») recouvrirait le bas de page | `.mobile-actionbar` (fixed) vs bas de page | m-contact (carte Canaux masquée), m-platform (paragraphe rogné) | dégrade **si avéré** |
| R4 | Carte 5 « Orchestration » tronquée (« Orchestrat… ») dans la chaîne | section « THE CHAIN » du hub produits | fr-products + en-products-dark (2 langues, 2 thèmes) | **dégrade** |
| R5 | Connecteurs ▷/› collés au texte des tuiles de la chaîne (rupture de respiration) | même section « THE CHAIN » | fr-products, en-products-dark | mineur |
| R6 | Flèche ↘ « détachée » / jointure grise entre bouton et tuile flèche | boutons CTA du hero (bouton + compartiment flèche) | fr-contact, m-contact, m-glossary | mineur |
| R7 | Texte du hero perd le contraste sur zones photo claires | hero home : lignes mono décoratives (bas), sous-titre blanc, ligne sur ciel clair | fr-home (×2), en-home-dark (×1) | **dégrade** |
| R8 | Footer jamais visible → non auditable | — | **15/15** | non-défaut (méthode : viewport-shots) |

### Pistes de cause racine lues dans le code (indices, PAS des preuves)

- **R1** : `.advisory-a{white-space:nowrap}` (main.css:496) — le lien ne peut pas replier
  à 390 px ; `.advisory-t{flex:1;min-width:0}` le laisse déborder. Mais l'uniformité 6/6
  peut aussi traduire un artefact de capture commun. **À trancher par mesure** : rect du lien
  vs rect du bandeau et du header à 390 px.
- **R2** : en sombre les tokens s'inversent (`--ink-1:#f3f1ec`, `--acid:#d4f34a`,
  main.css:169-176) et `.advisory{background:var(--ink-1)}` + `.advisory-a{color:var(--acid)}`
  → acide sur crème. Cohérent avec l'allégation, **mais ratio à mesurer**.
- **R3** : `@media (max-width:899px){body{padding-bottom:3.25rem}}` (main.css:1546) — la
  compensation existe dans le CSS ; une barre fixe masque *par conception* le contenu du
  viewport médian. Forte probabilité d'artefact viewport (voir §0-1). **À trancher au scroll
  maximal** : dernier élément vs haut de la barre.
- **R4** : catégorie explicitement **réfutée au chantier 107** par `scrollWidth ==
  clientWidth`. L'uniformité inter-langue/inter-thème rend l'allégation crédible, mais elle
  doit être re-mesurée sur la tuile « Orchestration » avant tout correctif.
- **R6** : le système veut précisément la flèche « en compartiment séparé » (grille du
  harnais) ; en-contact-dark juge le même motif **conforme** → contradiction intra-VLM,
  fort risque de faux positif (le « gris plat » est probablement la tuile flèche `::after`).

## 3. Défauts UNIQUES les plus graves — à vérifier par mesure

### 3.1 Mobile 390 px

- **U1 (dégrade, la plus grave du groupe mobile hors R1/R3)** — m-products : libellé
  « GET STARTED » gris clair sur crème dans la barre d'action basse, contraste limite ;
  si lien brut non stylé → défaut, sinon à rejeter. `.mobile-actionbar-b` porte
  `color:var(--ink-1)` en principe lisible — à mesurer (couleur calculée + ratio).
- **U2 (probable crop)** — m-products : liste de la chaîne s'arrêtant à « 04 Migration »
  (7 domaines annoncés) — capture = viewport-shot (§0-1), à trancher par hauteur du document
  et présence des rangées 05–07 au DOM.
- **U3 (mineur)** — m-contact : flèche ↘ flottante à droite du bouton sombre (voir R6,
  probable faux positif).
- Verdict mobile global : **lisibilité typographique jugée OK sans zoom sur 6/6** ; rien
  de rogné dans le corps de texte hors bandeau (R1) et bas de viewport (R3).

### 3.2 Cohérence FR

- **U4 (dégrade, l'allégation la plus grave du groupe FR)** — fr-services : console
  « Services par étape » — titres rendus « gris très sombre sur fond noir, quasi
  illisibles ». Piste de code : la console est `.lconsole{background:var(--ink-1)}` et ses
  métadonnées `.lc-meta{color:var(--ink-3)}` (main.css:1758/1782) — des éléments --ink-3
  existent sur fond --ink-1 ; à trancher par couleur calculée + ratio de contraste réel,
  et par distinction name/meta (le VLM a pu confondre `.lc-name` [crème] et `.lc-meta` [gris]).
- **U5 (mineur→dégrade)** — fr-services : labels d'étape (OPÉRATION/ÉVALUATION/ENTRAÎNEMENT)
  affichés *sous* leur service (allégation d'inversion de hiérarchie). Piste : `.lc-row`
  met name et meta en flux inline (grid `auto 1fr`) — un retour à la ligne dans un panneau
  étroit produit exactement ce rendu ; ce n'est alors pas une inversion. À vérifier au DOM.
- **U6 (dégrade UX)** — fr-blog-article : CTA « Tout voir ↘ » sous le chapô d'un *article*
  — CTA d'index orphelin de contexte ; à vérifier dans le gabarit d'article FR (et son
  équivalent EN « View all », signalé également sur m-blog-article sans être compté).
- **U7 (probable crop)** — fr-blog-article : colonne de lecture ~280 px paraissant trop
  étroite + sommaire coupé à l'entrée 2 — à trancher par largeur réelle du conteneur.
- **Point POSITIF fort** : **aucune allégation de texte non traduit sur les 5 pages FR** ;
  bandeau entièrement traduit (« CONSEIL · IR 8547 du NIST final … · lire les normes »),
  CTA « DÉMARRER », eyebrows « ■ PRODUITS / ■ SERVICES / ■ ENTREPRISE », chrome identique
  au système commun sur les 15 captures.

### 3.3 Thème sombre

- **U8 (dégrade, à mesurer)** — en-pricing-dark : « colonne droite vide / espace mort
  ~200 px » dans la section d'intro (« how we publish », sous la hairline). Catégorie
  **« colonne vide » = haut risque de réfutation** (cf. chantier 92 : une « zone vide »
  lue par le VLM était un layout replié voulu). À trancher par inventaire des enfants du
  conteneur + rects.
- **U9 (dégrade)** — en-home-dark : ligne hero « …to a live TLS scan — » perd le contraste
  sur nuage clair (voir R7 ; le scrim avait été retravaillé aux chantiers 106/107).
- **Verdict tokens POSITIF** : **aucune rupture de tokens alléguée sur les 4 captures
  sombres** — pas de blanc-sur-blanc, pas d'image cassée, pas de bloc non stylé hors R2/R6 ;
  typo crème-sur-sombre lisible, flèches de boutons correctement inversées, accent
  réservé au CTA.

## 4. Familles « AUCUN » défaut (à préserver)

- **Chrome / structure** : header jugé **identique au système commun sur 15/15** (logo,
  bascule de langue, CTA mono, tuiles loupe|menu) — aucun écart de structure allégué.
- **Cohérence FR** : 0 allégation de texte non traduit, 0 chrome divergent entre FR et EN
  (les captures `m-*` EN partagent le même chrome que les pages FR).
- **Grammaire visuelle** : boutons rectangulaires, eyebrows mono à puce carrée, hairlines,
  typo display/sans/mono — conformes partout ; accent vert acide réservé au CTA sur toutes
  les captures (le seul écart allégué est le lien advisory R2).
- **Thème sombre** : 0 rupture structurelle de tokens ; en-contact-dark et fr-contact
  quasi propres (8,5/10, aucune anomalie démontrée).
- **Mobile** : lisibilité sans zoom OK 6/6 ; m-blog-article (8/10) ne porte que la
  récurrence R1 — hors R1/R3, la famille mobile est propre.

## 5. File de mesure recommandée (protocole 105/107)

| Allégation | Mesure tranchante |
|---|---|
| R1 lien advisory rogné (mobile) | à 390 px : `getBoundingClientRect()` du lien vs bandeau et header + `scrollWidth` du conteneur |
| R2 acide/crème (sombre) | styles calculés sous `[data-theme=dark]` + ratio de contraste (lien vs fond bandeau) |
| R3 barre fixe vs bas de page | scroll maximal : bas du dernier élément vs haut de `.mobile-actionbar` ; vérifier `padding-bottom` appliqué |
| R4 « Orchestration » tronqué | `scrollWidth == clientWidth` sur la tuile + capture ciblée haute résolution |
| U1 « GET STARTED » gris/crème | couleur calculée + ratio |
| U4/U5 console fr-services | couleurs calculées de `.lc-name`/`.lc-meta` + rects (retour à la ligne ?) + ratio |
| U8 colonne vide pricing | enfants + rects du conteneur d'intro |
| R7 contraste hero | échantillonnage de pixels sous la zone de texte (min local) |

---
*Audit VLM — chaque allégation est « à vérifier par mesure » (précédent chantier 107 :
10 allégations réfutées par mesure DOM). Aucun correctif ne doit partir de ce document
seul. Source : `vlm_synthese_fr.json` (15 entrées intégrales). Aucun fichier du dépôt
modifié en dehors de `qa/chantier108/vlm/`.*
