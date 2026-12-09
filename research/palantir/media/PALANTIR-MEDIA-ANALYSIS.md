# PALANTIR — Analyse de l'intégration média

> Chantier 90 · tâche 90-B · sous-agent PALANTIR_VISUAL_SYSTEMS · sources : `manifests/dom_facts.jsonl` (comptages img/video/svg MESURÉS sur 38 pages), `analysis/vlm_all.json` (24 analyses), captures PS-001→PS-096.
>
> **Étiquetage** : MESURÉ (DOM) ; ESTIMÉ (VLM) ; OBSERVÉ (capture citée) ; INFÉRENCE.
> **Rappel de conformité** : les assets Palantir ne doivent pas être copiés/réutilisés — ce document décrit des **traitements** (recettes applicables à des médias originaux).

## 1. Inventaire quantitatif (MESURÉ, dom_facts)

| Page | img | video | svg | Lecture |
|---|---|---|---|---|
| / | 43 | **6** | 15 | accueil multi-médias : vidéo hero + vignettes carrousel |
| /platforms/aip/ | 18 | **10** | 13 | la plus vidéo-dense : scrollytelling |
| /platforms/gotham/ | 9 | **8** | 16 | page narrative à 8 vidéos inline |
| /platforms/foundry/dynamic-scheduling/ | 12 | 2 | 13 | démonstration animée |
| /careers/ | **51** | 1 | 8 | la plus image-dense (vignettes de postes) |
| /warpspeed/ | **52** | 0 | 22 | vignettes produit |
| /impact/ | 41 | 0 | 31 | carrousel cartes client |
| /shipos/ | 35 | 0 | **57** | illustration vectorielle massive |
| /developers/ | 16 | 0 | **41** | iconographie technique |
| /sovereignaios/ | 2 | 0 | **28** | 3D/vector : presque sans photos |
| /chain-reaction/ | 26 | 0 | 5 | éditorial photo |
| /blog/ | 30 | 0 | 8 | hub textuel mais 30 vignettes en profondeur |
| /docs | 12 | 0 | 12 | captures produit + icônes |
| /offerings/defense/ | 7 | 1 | 12 | sobre |
| /newsroom/ | 11 | 0 | 8 | 2 grandes cartes catégorie |
| /about/ | **6** | 0 | 8 | une seule photo héro forte |
| /contact/ | 7 | 0 | 8 | quasi rien |
| / | — | — | — | médianes corpus : ~15 img, 0–1 video, ~12 svg |

**Structure en trois colonnes médiatiques** (MESURÉ) : **photographie éditoriale** (about, impact, newsroom, careers : 40–51 img), **vidéo narrative** (home, aip, gotham : 6–10 vidéo), **diagramme vectoriel** (shipos, developers, sovereignaios : 28–57 svg). Chaque famille de pages a son régime média dédié — l'accueil mélange les trois (43+6+15).

## 2. La vidéo : immersion d'abord

### 2.1 Hero vidéo (accueil)

OBSERVÉ PS-015 (desktop) / PS-076 (mobile) / PS-048 (pleine page) ; MESURÉ 6 éléments `<video>`. ESTIMÉ VLM : plein écran, **flou artistique/abstrait** — paysage à faible profondeur de champ, étalonnage brun-ambre homogène (haut ambre → bas quasi noir), grading cinéma. **Aucun texte éditorial au-dessus du pli** : la mention légale seule est incrustée (grande taille, contraste volontairement faible). Contrôles OBSERVÉS : **bouton Pause circulaire à contour fin** (desktop + mobile), flèche de scroll circulaire centrée en bas (mobile PS-076). Comportement pause : cliquable (OBSERVÉ) — autoplay muet en boucle (INFÉRENCE standard, non mesurée).

### 2.2 Vidéo inline produit

- **AIP** (PS-002/041) : photo cinématique d'un laptop affichant l'UI réelle (carte US, alertes) — « photo du produit en situation », basse lumière, halo violet (ESTIMÉ). 10 vidéos en profondeur pour le scrollytelling (MESURÉ).
- **Gotham** : 8 vidéos inline (MESURÉ) — démonstrations continues.
- **Airbus** (PS-016) : lecteur vidéo dans le flux, **logos Airbus+Palantir centrés en surimpression**, micro-labels thématiques incrustés, timecode visible (OBSERVÉ) — la vidéo comme **preuve** (footage réel de l'avion), pas comme décor.
- Offrande-defense (PS-024) : 1 vidéo (MESURÉ) sur page sombre.

**Recette vidéo Palantir** (ESTIMÉ VLM, 5 pages) : plein cadre ; étalonnage monochrome chaud ou sombre ; profondeur de champ courte ; incrustations texte blanches calibrées ; contrôles minimalistes circulaires ; jamais de son apparent (aucun contrôle volume OBSERVÉ).

## 3. La photographie éditoriale

ESTIMÉ VLM — nuances importantes par rapport au cliché « noir et blanc » :

- **About** (PS-001) : photo atmosphérique vue au-dessus des nuages, ciel dégradé sombre, **voile beige désaturé**, superposition d'un **réseau de lignes/nœuds** (motif data) — la photo est traitée comme une scène de données.
- **Nav-open** (PS-060) : photo de bloc opératoire (Tampa General) **en couleur**, ratio 16:9, « traitement documentaire/journalistique plutôt que marketing » ; vignette TV CNBC.
- **Platforms-hub** (PS-030) : **rendus 3D monochromes** (carte électronique) teintés gris-noir, logos produit blancs superposés — la « photo » est ici un objet technique rendu.
- **Newsroom** (PS-023) : photo éditoriale d'une utilisatrice devant dashboard + **monogramme sur fond noir comme placeholder systémique** de catégorie.
- **Impact** (PS-018) : vignettes clients 16:9 alignées sur la grille, **coins droits, aucune ombre, aucune bordure**.

**Verdict sur le grain noir/blanc** : le corpus ne montre **pas** de photographie strictement N&B ; c'est une **désaturation sévère + étalonnage froid/chaud unifié** (ESTIMÉ VLM, about/impact/platforms) qui donne l'impression monochrome. La couleur reste dans les images **produit** (Gantt AIP bleu/orange/vert — PS-038, ESTIMÉ `#2563EB`/`#F59E0B`/`#16A34A`) : « quasi-monochrome ; l'accentuation vient du contenu de la capture produit, pas du chrome du site » (VLM AIP).

## 4. Diagrammes et illustration technique

- **Docs-architecture** (PS-052) : **une grande illustration diagrammatique pleine largeur** (schéma concentrique avec icônes et flèches), style ligne/monochrome, encadrée d'un filet gris clair, intégrée au flux (ESTIMÉ VLM).
- **Docs landing** (PS-010) : illustrations **isométriques géométriques filaires** (cube-escalier, cercles) bicolores bleu clair/marine, fond des cartes héro — géométrie, pas de personnage (ESTIMÉ VLM).
- **Apollo** (PS-003) : **rendu 3D iridescent translucide** sur fond lilas pâle — le seul objet « décoratif » du corpus, traité en matière (ESTIMÉ).
- **Sovereign** (PS-035) : tour/dalle isométrique 3D, **texte gravé en perspective sur les faces** (« PROTECT YOUR » / « SOVEREIGNTY »), réseau de circuits lumineux en fond — le slogan est dans la matière, pas en HTML (OBSERVÉ).
- Iconographie : pictogrammes **monoline 1px** dans des carrés encadrés (loupe, burger, chevrons — OBSERVÉ toutes pages) ; langage « blueprint » (VLM newsroom).

## 5. Captures produit — le média signature

**La capture d'écran authentique est le média privilégié de la preuve** (OBSERVÉ) :

- usecase-aip PS-038 : interface Gantt réelle posée à plat, **sans ombre ni cadre décoratif**, fidèle à l'UI (couleurs natives).
- docs PS-010 : vignettes « spotlight » = screenshots réels du produit dans des cadres fins gris clair, coins quasi droits — « présentées brutes pour la crédibilité technique » (ESTIMÉ VLM).
- AIP PS-002 : la capture devient héro — photographiée sur écran physique, en situation (laptop), lumière cinématique.

**Règle** : la capture n'est jamais habillée (pas de mockup navigateur, pas de perspective, pas d'ombre portée) — **ou** elle est mise en scène physiquement (photographiée). Deux traitements, jamais un mix (INFÉRENCE sur corpus).

## 6. Comportement mobile & chargement

- **Mobile** (PS-076) : le hero vidéo est conservé plein viewport sur 390px (OBSERVÉ) — pas de poster statique substitué ; grading sombre conservé. Les contrôles deviennent circulaires à contour blanc semi-transparent (OBSERVÉ).
- Comptages MESURÉS mobiles via dom_facts (mesures desktop ; captures mobiles existantes : PS-067→PS-086 sans comptages dédiés — limite) : pas de mesure DOM séparée par breakpoint.
- **Chargement** : aucun skeleton/loading OBSERVÉ en capture ; les vidéos ne montrent pas d'artefacts (OBSERVÉ) ; 6 vidéos sur l'accueil suggèrent des sources multiples (poster + formats — INFÉRENCE, non mesurée). L'image de newsroom comme **placeholder systémique** (monogramme noir) indique un fallback de catégorie standardisé (OBSERVÉ).
- Formats : ratios paysage 16:9/16:10 dominants (ESTIMÉ VLM nav-open/newsroom/impact) ; le carrousel home utilise des vignettes 16:9 (OBSERVÉ PS-057/058).

## 7. Traitements récapitulatifs (la grammaire média)

| Traitement | Recette observée | Preuve |
|---|---|---|
| Cadrage | plein cadre full-bleed ou pleine colonne, jamais encart flottant | OBSERVÉ PS-015/016/030 |
| Overlay texte | incrustation blanche + assombrissement local, légal grand & pâle | OBSERVÉ PS-015 ; ESTIMÉ VLM |
| Overlay logo | logos blancs centrés sur le média | OBSERVÉ PS-016 |
| Superposition motif | réseau de nœuds/lignes sur photo | ESTIMÉ VLM PS-001 |
| Étalonnage | monochrome sévère chaud (ambre) ou froid (violet) ; jamais saturé | ESTIMÉ PS-015/035 |
| Bordure | filet 1px gris clair (docs) ou **aucune** (newsroom/impact) ; coins droits partout | OBSERVÉ PS-010/023 |
| Ratio | 16:9 / 16:10 paysage standard | ESTIMÉ VLM |
| Placeholders | monogramme noir systémique | OBSERVÉ PS-023 |
| Contrôles | cercles à contour fin 1px, pause vidéo | OBSERVÉ PS-015/076 |
| Motion interne | la vidéo remplace l'animation décorative ; svg statiques (57 sur shipos) | MESURÉ |

## 8. Direction média originale pour Harch (traitement, pas assets)

Les analyses VLM par page contiennent chacune une `adaptation_harch` ; la direction consolidée (SYNTHÈSE, en tant que recommandation) :

1. **Budget média = 3 canaux, un par famille** : hero atmosphérique vidéo pour l'accueil (visualisation de chiffrement/particules quantiques, étalonnage sombre + accent spectral unique) ; captures d'écran authentiques de la console Harch pour les pages produit (posées à plat, couleurs natives — la couleur du PQC venant de l'UI produit, comme `#2563EB`/`#F59E0B` chez Palantir) ; diagrammes filaires monochromes pour l'architecture/docs.
2. **Interdiction du stock** : chaque média doit être soit tourné, soit rendu, soit capturé (le corpus Palantir ne montre aucun visuel générique — OBSERVÉ).
3. **Le slogan dans la matière** : gravure/incrustation typographique dans le visuel 3D du hero (pattern sovereign PS-035), pas en HTML : une seule fois, sur la page campagne.
4. **Monogramme placeholder** : un fallback visuel standardisé (noir plein, logo centré) pour toute catégorie sans visuel — lisibilité de grille instantanée (pattern newsroom PS-023).
5. **Vidéo muette, contrôles circulaires 1px, incrustations légales pâles** : conformité + sobriété (pattern home PS-015/076).
6. **La preuve par le footage** : footage de salle serveur/laboratoire cryptographique en étude de cas, logos partenaires en surimpression (pattern airbus PS-016).
7. **Grain monochrome sévère mais pas N&B** : désaturation unifiée + un accent spectral réservé (cyan/violet « quantique »), en cohérence avec le bichromisme du chrome (voir `color/PALANTIR-COLOR-ANALYSIS.md`).

## 9. Limites

- Durées, codecs, poids, autoplay mesurables : **non mesurés** (aucune requête réseau capturée) — tout ce qui précède sur le chargement est INFÉRENCE.
- Le comptage DOM (img/video/svg) ne distingue pas visibles/cachées (lazy, carrousels) : les chiffres §1 sont des plafonds, pas des affichages simultanés (limite méthodologique MESURÉ-DOM).
- Voir §3 : l'affirmation « grain noir/blanc » du cahier des charges est **nuancée** par les preuves (désaturation sévère, pas de N&B strict) — correction documentée ici.
- 24 pages analysées VLM sur 38 ; les pages warpspeed/shipos/migration (52 img, 57 svg) n'ont pas d'analyse VLM — leurs régimes médiatiques sont déduits des comptages MESURÉS seuls.
