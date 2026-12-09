# PALANTIR — Le système visuel : synthèse intégrée

> **Document maître** — Chantier 90 · tâche 90-B · sous-agent PALANTIR_VISUAL_SYSTEMS. Le document qu'un directeur artistique lirait en premier. Il agrège les six analyses spécialisées (couleur, typographie, géométrie, média, motion, responsive) — chaque affirmation y est tracée : **MESURÉ** (computed styles / DOM, 16–38 pages), **ESTIMÉ (VLM)** (estimation visuelle, 24 pages), **OBSERVÉ** (capture PS-xxx), **INFÉRENCE** (déduction).
> Corpus : 96 captures (PS-001→PS-096 : 39 desktop, 20 mobile, 10 tablette, 12 pleine page, 15 interactions) sur 38 pages couvrant 21 familles.

## 1. Le langage visuel global

Palantir.com n'est pas un site « designé » au sens marketing : c'est une **typographie institutionnelle posée sur du blanc**, ponctuée de médias sombres. Tout le système tient en six décisions, vérifiables dans les mesures :

1. **Bichromie absolue du chrome** : fond `#FFFFFF` / encre `#1E2124` sur les 38 pages mesurées (MESURÉ) ; zéro accent de couleur dans l'interface institutionnelle (ESTIMÉ VLM, 22 pages sur 24).
2. **Deux fontes de marque, une graisse** : Alliance No.1 (texte) + Alliance No.2 (display) MESURÉ ; graisse 400 dominante jusqu'à 100px (MESURÉ).
3. **Le vide comme matériau** : heros à ~60/30 avec gouttières d'air, densités faibles (VLM concordante sur 24 pages), pages institutionnelles sans images du tout (blog PS-005, explained PS-029, foundry PS-013 hors hero).
4. **Le filet 1px comme seule frontière** : listes éditoriales à règles fines au lieu de cartes (offerings PS-026, platforms PS-030, letter PS-020, privacy PS-032 — OBSERVÉ).
5. **La couleur déléguée aux médias** : vidéo ambrée (home PS-015), 3D iridescente (apollo PS-003), violet émissif (sovereign PS-035), captures produit colorées (usecase-aip PS-038) — l'UI reste noire pendant que l'image travaille.
6. **La capitale espacée comme ponctuation technique** : eyebrows 10px à +5 % de ls (careers MESURÉ), labels « NAVIGATION », « LATEST NEWS », « IMPACT STUDY // » (OBSERVÉ PS-060/061).

Ce langage produit un effet précis : **la gravité technique**. Un site de cybersécurité, de banque centrale ou de défense semblerait crédible en le pratiquant ; un site consumer paraîtrait terne. Le public de Palantir (défense, renseignement, industrie) justifie l'austérité comme **preuve de sérieux** — la sobriété est le message.

## 2. La composition par famille de pages

### 2.1 Anatomie commune

```
bandeau annonce (noir, fermable)  →  header sticky transparent (boutons carrés 1px)
→  hero (display 100px No.2 / OU vidéo plein cadre / OU lockup produit)
→  corps : sections pleine largeur séparées par filets (listes 60/30/25, grilles 2 col, 2 colonnes éditoriales)
→  CTA final (H2 46px « There is so much left to build » — MESURÉ home) + boutons outline/plein
→  footer sommaire multi-colonnes en capitales espacées
```

### 2.2 Variantes par famille (OBSERVÉ + ESTIMÉ VLM)

| Famille | Hero | Corps | Signature |
|---|---|---|---|
| **Accueil** (PS-015/048) | vidéo plein écran, **aucun texte éditorial au-dessus du pli**, mention légale faible contraste | carrousel Featured News (tabs+Prev/Next), sections produits | header pilule translucide flottante |
| **Hub institutionnel** (about PS-001, impact PS-018, newsroom PS-023, blog PS-005) | display 100px + lead en colonne droite | listes à filets, grilles 2 col | 2/3 de la page laissés vides au pli (blog) |
| **Page produit** (foundry PS-013, apollo PS-003) | display + proposition valeur droite ; apollo ajoute visuel 3D lilas | 2 colonnes éditoriales, rangées d'icônes monoline | breadcrumb produit, 2e nav de rubrique |
| **Offre sectorielle sombre** (offerings PS-026, defense PS-024) | fond anthracite, display blanc 100px (MESURÉ), lockup co-brand « Palantir ⤿ Defense » | lignes `↳` + Learn More → | continuité : titre **coupé par le bas du viewport** |
| **Étude de cas** (airbus PS-016) | équation « Airbus + Palantir » display + média vidéo pleine largeur avec micro-labels superposés | Challenge/Approche/Impact | chiffres clés en 100px No.2 (MESURÉ : H2 « Impact » 100px, « +33 % » 16px) |
| **Campagne** (sovereign PS-035, sovereignaios PS-036) | objet 3D isométrique violet plein cadre, slogan **gravé dans la 3D** | titre + sous-titre gris | chrome quasi absent (12 liens — MESURÉ dom_facts) |
| **Narrative/scrollytelling** (aip PS-002/041) | photo produit plein écran + logotype AIP géant chevauchant + colonne métadonnées verticale (« TIME: 3 MINS SCROLL TO EXPLORE ») | 10.9 écrans de déroulé (MESURÉ docH 15677) | le scroll est scénarisé |
| **Documentation** (docs PS-010, architecture PS-052) | recherche ⌘K + toggle d'audience | 3 colonnes (sidebar/contenu/TOC), cartes duales clair/marine | bouton « Copy Markdown », 7 thèmes |
| **Légal** (privacy PS-032) | display + date italique isolée dans le vide | accordéons pleine largeur à filets + « legal as editorial » |
| **Carrières** (PS-006) | **typographie comme seul visuel** : monument en capitales tronqué par le viewport, dégradé d'opacité | nav ancres + Open Roles | le hero déborde volontairement |

### 2.3 Transitions entre sections

OBSERVÉ/ESTIMÉ : le passage standard est un **filet horizontal 1px pleine largeur** (letter, offerings, platforms, privacy, nav-open) — aucune carte, aucune ombre portée, aucun bloc coloré. Deux exceptions : les cartes héro docs (blocs de couleur fonctionnels) et les sections sombres successives des pages narratives (contraste de luminance plutôt que de teinte : anthracite → noir-violet). La transition n'est jamais un ornement : c'est soit un filet, soit un changement de contexte lumineux.

## 3. Densité d'information et points focaux

- **Densité DOM** (MESURÉ) : médiane ~130 liens/page sur les hubs (home 161, careers 171, blog 151) contre 4–12 liens sur les pages campagne (chain-reaction 4, sovereignaios 12) — deux ordres de grandeur. Le même design supporte le sommaire exhaustif et la page-manifeste.
- **Densité visuelle** : inverse du DOM — les pages à 150 liens n'affichent au pli qu'un mot de 100px et un paragraphe (OBSERVÉ).
- **Points focaux uniques et serialisés** : une page = un focal par écran. Home : la vidéo (PS-015). About : le titre (PS-001). Sovereign : la 3D violette (PS-035). Docs : le champ ⌘K (PS-010). AIP : le logotype géant (PS-002). Il n'existe **aucun layout à deux focales concurrentes** dans le corpus — INFÉRENCE d'auteur sur 24 pages VLM.
- **Hiérarchie de recours** : quand le média manque, la typographie focalise (careers, blog, letter) ; quand la typographie manque (home), le média focalise. Les deux canaux ne concourent jamais ensemble (VLM home : « quasi aucune typographie au-dessus du pli »).

## 4. Le motion, intégré au langage

(Extrait — détail en `motion/PALANTIR-MOTION-SPECIFICATION.md`.) Le motion observé est **discret et fonctionnel** : carrousel à onglets avec Previous/Next (PS-057/058), overlay nav plein écran (PS-060/061), accordéons docs (PS-056), transitions de thèmes docs (PS-054/055), bouton pause vidéo (PS-015). Aucune animation décorative capturée ; les indices VLM (gradation d'opacité des liens du drawer = hiérarchie d'états, « suggests entrance animation ») pointent un motion d'apparition sobre (ESTIMÉ). Les video-heroes (6 sur home — MESURÉ) sont le seul « mouvement continu » du système.

## 5. Les dix principes majeurs (récapitulatif de synthèse, avec preuves)

| # | Principe | Preuve pivot |
|---|---|---|
| 1 | Bichromie invariante #FFFFFF/#1E2124, contraste 16.18:1 | MESURÉ 38 pages ; WCAG calculé |
| 2 | Zéro accent UI ; couleur = média + docs | ESTIMÉ VLM 22/24 ; mint docs #2B5950 MESURÉ |
| 3 | Deux Alliance (No.1/No.2), graisse 400 jusqu'à 100px | MESURÉ tokens |
| 4 | Letter-spacing négatif proportionnel (−2 % à −5 %) sur display | MESURÉ (100px/−2px, 96px/−3.84px…) |
| 5 | Hiérarchie par l'échelle et le vide, jamais le gras | MESURÉ (3 graisses seulement) + VLM 24 pages |
| 6 | Filet 1px comme unique séparateur ; pas de cartes | OBSERVÉ PS-020/026/030/032 |
| 7 | Hero = soit display 60/30, soit média plein cadre — jamais les deux | OBSERVÉ PS-001 vs PS-015 |
| 8 | Glyphes ↳ → ↗ ⤿ // comme vocabulaire de lien | OBSERVÉ PS-026/060/061/024 |
| 9 | Capitales espacées réservées aux métadonnées | MESURÉ 10px +0.5/+1px ; OBSERVÉ labels |
| 10 | Profondeur pilotée par l'ambition : hub 2 écrans → narrative 11 écrans | MESURÉ docH (1000 → 15677px) |

## 6. Ce que le système exige (conditions de réussite)

INFÉRENCES pour toute transposition (contexte Harch — la transposition détaillée appartient aux documents d'adaptation VLM par page) :

- **La fonte doit être exclusive** : Alliance No.1/No.2 sont la signature ; un équivalent custom ou une grotesque à dessin fort est non-négociable (MESURÉ : aucune fonte tierce chargée).
- **Le blanc doit être assumé jusqu'à l'inconfort** : 60–70 % de vide au pli est la norme du corpus (OBSERVÉ blog/about).
- **Le contenu rédactionnel doit être court et grave** : titres d'un à trois mots (« Offerings », « Contact Us », « Impact ») — MESURÉ ; un titre long casse le système (le H2 46px mesuré « There is so much left to build » est l'exception qui prouve la règle : ton manifeste).
- **La couleur est un budget rarissime** : un seul accent fonctionnel (docs mint) + les médias. Ajouter un deuxième accent UI détruirait la grammaire (INFÉRENCE).
- **Le média doit être sombre et cher** : vidéo étalonnée, 3D rendue — jamais stock (OBSERVÉ PS-015/003/035).

## 7. Risques et limites de l'analyse

- **Captures statiques** : timing/easing non observables ; comportements reduced-motion non vérifiés (documenté en motion spec).
- **VLM = estimation** : les hex VLM servent de contexte, jamais de token ; tout token officiel de ce dossier est MESURÉ.
- **16 pages mesurées sur 38** : la couverture computed-style est partielle (les 22 autres reposent sur dom_facts bg/fg + VLM).
- **Aucune image n'a été relue visuellement par ce sous-agent** (budget) : la chaîne de preuve visuelle passe par les 24 analyses VLM collectées — l'étiquetage « OBSERVÉ » renvoie donc à la capture citée telle qu'analysée dans `vlm_all.json`.
- **Sous-ensemble tablette non analysé VLM** : les conclusions tablette sont des inférences étiquetées.
- Le système est **coûteux en contenu éditorial** (rédaction de manifestes, tournage vidéo, 3D) : c'est aussi sa barrière à l'imitation (INFÉRENCE économique, non mesurable).
