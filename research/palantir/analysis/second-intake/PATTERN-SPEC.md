# PATTERN-SPEC — Second intake Palantir (10 captures nouvelles)

- **Source** : `upload/IMG_0041.png` → `IMG_0050.png` — palantir.com, iPad 2360×1640 (RGBA), capture 2026-12.
- **Méthode** : pass VLM (z-ai vision, prompt unique FR) → sorties brutes archivées dans ce dossier (`vlm_0041.json` … `vlm_0050.json`, champ `choices[0].message.content`). Les mesures sont celles du VLM sur 2360 px ; la conversion **@1440** (facteur 0.61) est ajoutée pour coller à la convention du dépôt (cf. `research/screenshots/palantir-refs/intake.md`).
- **Croisement** : structure home locale = `site/src/harch/build_site.py` (ordre des sections), `site/src/harch/palantir93.py` (patterns 1–9 du premier intake appliqués), `site/src/harch/template.py` (`_advisory`, `hdr`, footer `footer--map`, overlay nav) et `assets/css/main.css` (classes `c93-*`, `sig-*`).
- **Verdicts** : `NOUVEAU` (absent du site actuel) / `DÉJÀ IMPLÉMENTÉ` (pattern déjà copié) / `À AMÉLIORER` (copié mais divergent du référent).

---

## Résumé — la home palantir.com bout en bout, telle que révélée par les 10 captures

La home du référent s'enchaîne ainsi : **bandeau d'annonce sombre dismissible** (× à droite, lien souligné — IMG_0041) → **header sticky « verre flottant »** (translucide + backdrop-blur ; logo gauche, Get Started rectangulaire + paire de tuiles carrées loupe/menu collées à droite) → **hero/carrousel médias plein-bleed** piloté par une **rangée d'étiquettes-filtres** (ShipOS, Warp Speed… + SEE ALL rectangulaire — IMG_0042) : chaque slide est une photographie cinématique plein-cadre (sous-marin, champ de bataille, véhicule TITAN — IMG_0042/43/45/46) avec **carte-titre sombre ancrée haut-gauche** (eyebrow caps pâle + grand titre sentence-case + flèche ↗), **flèches ‹ › rectangulaires translucides** et **aperçu de la slide suivante au bord droit** (IMG_0043/45/46), la slide sombre « produit dans le laptop » servant d'ouverture (IMG_0041) → une section **illustration isométrique 3D plein-bleed** (« Multimodal Data Plane » : pyramide 3 niveaux, champ de cubes, pilules-connecteurs à icônes) où le **titre se révèle ligne par ligne au scroll** (lignes passées en gris pâle, ligne active blanche — IMG_0044) → un **hero typographique 100 % texte sur fond clair** (paragraphe géant 5 lignes centré, mots « AI-driven » en gris pâle — IMG_0047) → la **liste « Our Software » /0.1 /0.2 /0.3 /0.4** : titres produits ~200 px, index décimal gris pâle aligné à droite, séparateurs hairline (IMG_0048) → le **split 50/50 photo + carte blanche** « There is so much left to build » avec LEARN MORE rectangulaire (IMG_0049) → le **footer/méga-menu 5 colonnes** de listes brutes avec **pilules sociales « stadium »** empilées (X, LINKEDIN, GITHUB, STORE) en première colonne (IMG_0050). Système global : monochrome strict (la couleur vient uniquement des photographies), zéro arrondi sur les composants d'action (boutons, tuiles, flèches — radius 0), arrondis réservés aux chips/pilules d'état, hiérarchie par la taille et non par la graisse (regular 400 dominant, sentence-case).

---

## Capture 01 — IMG_0041.png — Hero sombre « produit dans le device » + bandeau d'annonce

**LAYOUT** — bandeau d'annonce plein-bleed (~7 % h., #0D0D0D, texte gauche marge 30 px, × à droite) ; header transparent superposé (~10 %) ; hero plein-écran (~80 %+, débordant sous le pli), image centrée, titre superposé centré. Marges latérales ~30 px (@1440 ≈ 18 px). Aucune colonne : mono-bloc superposé (media + titre). Header en overlay absolu sur le hero.

**TYPOGRAPHIE** — titre hero 2 lignes centrées, sentence-case, graisse 400 (très léger pour sa taille), ~110–130 px @2360 (**@1440 ≈ 67–79 px**), interlignage serré 1.0–1.05. Bandeau ~24 px (→ 14.6) sentence, lien souligné. « Get Started » ~1.3×, logo ~1.6×. Aucun gris : tout blanc pur sur fond noir.

**COULEURS** — fond/hero `#0A0A0A`–`#111111` (léger radial vers `#1A1A1A`) ; bandeau `#0D0D0D` ; texte `#FFFFFF` ; texte bandeau `#E8E8E8` ; CTA fond blanc / texte noir ; overlay produit `rgba(0,0,0,.55)`.

**COMPOSANTS (géométrie exacte)** —
- **Bouton « Get Started »** : plein blanc, **radius 0**, ≈ 320×64 px @2360 (**@1440 ≈ 195×39 px**, ratio ~5:1), padding h. ~56 px, texte noir centré 400.
- **Tuiles loupe + hamburger** : deux carrés blancs ~64×64 px (@1440 ≈ 39×39) juxtaposés avec **gap 4 px** (deux tuiles distinctes), icône noire stroke 2 px centrée — inversion blanc/noir cohérente.
- **Croix du bandeau** : glyphe × nu ~28 px, aligné droite marge 30 px.
- **Logo** : monogramme + wordmark, ~40 px de haut.

**MÉDIA** — rendu 3D photoréaliste d'un laptop gris sidéral, centré, recadré par le bas, ~70 % de largeur ; écran = dashboard produit dense (grille de cartes violet/bleu/ocre) assombri d'un overlay ~55 % pour laisser dominer le titre.

**COMPORTEMENT** — bandeau dismissible (×, collapse ~110 px) ; hover CTA = inversion/dim 0.85 ~150 ms ; tuiles → overlays plein écran (recherche/menu) ; header devient opaque au scroll.

**VERDICT croisé site actuel** — bandeau d'annonce dismissible : **DÉJÀ IMPLÉMENTÉ** (`.advisory` + `data-advisory-close`, chantier 91 A5 — même pattern, × inclus). Header translucide sur hero sombre + paire de tuiles carrées loupe/menu : **À AMÉLIORER** (le `.hdr` local est opaque `--paper` + hairline, et les contrôles sont des boutons texte, pas des tuiles icônes). Hero « produit dans le device » : **DÉJÀ** en esprit (le hero local montre le terminal, un artefact produit réel — la variante « device photographié » exigerait une photo fabriquée, interdite). Titre hero sentence-case 400 vs local uppercase 600 : **À AMÉLIORER** (registre typographique).

---

## Capture 02 — IMG_0042.png — Étiquettes-filtres + carte média à bloc-titre

**LAYOUT** — header flottant clair (~10 %, fond `#E8E8E8`, coins inférieurs arrondis ~16–24 px, quasi plein-bleed −24 px, ombre basse) ; bande filtres ~11 % (2 rangées de chips : 8 + 2, + SEE ALL à droite de la rangée 1) ; carte média hero ~54 % visible, tronquée bas, **marges ~80 px (non plein-bleed)**. Fond page `#F2F2F2`.

**TYPOGRAPHIE** — logo ~34 px (→ 21) ; chips ~30 px (→ 18) sentence, chips inactives gris pâle `#B0B4B8` ; SEE ALL ~24 px (→ 15) **uppercase medium** ; eyebrow « SHIPOX » ~30 px uppercase, letter-spacing ~0.05em, blanc ; titre « Rebuilding American Sea Power ↗ » ~64–70 px @2360 (**@1440 ≈ 39–43 px**) sentence-case 400, interlignage ~1.15, blanc, flèche ↗ même taille.

**COULEURS** — page `#F2F2F2` ; header `#E8E8E8` ; texte/chip active `#111111` ; chips inactives texte `#B4B7BA` fond `#F7F7F7` ; chip active fond `#E4E4E4` ; overlay sombre `#333A44` ~85–90 % ; média bleu-gris `#3E4A55→#4A5560`. Palette monochrome, chroma uniquement par la photo.

**COMPOSANTS** —
- **Chips** : rectangles **arrondis ~8 px** (@1440 ≈ 5 px), padding ~24×16 px (→ 15×10), hauteur ~70 px (→ 43), gap h ~24 px (→ 15), wrap 2 rangées, gap v ~28 px. Actif = texte noir + fond `#E4E4E4`.
- **SEE ALL** : rectangle **outline noir 2 px, coins NON arrondis**, ~170×80 px @2360 (**@1440 ≈ 104×49 px**), uppercase, aligné à droite sur la baseline de la rangée 1.
- **Carte média** : plein-largeur de la zone contenu, **coins non arrondis**, ratio ~2200×890 (tronquée).
- **Bloc-titre** : rectangle `#333A44` ~85 %, **coins non arrondis**, ancré haut-gauche avec inset ~40 px des bords de la carte, ~1090×250 px @2360 (**@1440 ≈ 665×152 px**), padding interne ~48 px ; empilement eyebrow → titre → ↗.
- Aucune flèche circulaire : navigation par chips + lien-titre.

**MÉDIA** — photo aérienne top-down d'un sous-marin en surface, sillage blanc vers la gauche, mer bleu-gris ; cadrage cover ancré bas ; le sujet est placé bas-droite, l'overlay occupant le tiers haut-gauche sur eau calme (zone de contraste réservée au texte).

**COMPORTEMENT** — chips = sélecteurs de slides (une active, remplace média + overlay) ; SEE ALL → index ; titre ↗ = lien détail ; hover Get Started inversion.

**VERDICT** — carrousel à étiquettes-filtres + slides edge-peeking + carte-titre sombre : **DÉJÀ IMPLÉMENTÉ** (`c93-signal` : `.sig-tags` + `.sig-track` scroll-snap + `.sig-slide-card` haut-gauche `rgba(26,24,21,.82)` — copié premier intake, pattern 2). Deux divergences : chips locales = mono uppercase + underline acid (référent = sentence-case gris pâle / actif solide) et le SEE local = lien souligné (référent = **bouton rectangulaire outline uppercase aligné sur la rangée**) : **À AMÉLIORER**. Le bloc-titre existe en miniature dans les cartes mais pas à l'échelle hero plein cadre (voir capture 03).

---

## Capture 03 — IMG_0043.png — Slide plein-bleed + flèches rectangulaires + header verre

**LAYOUT** — header flottant glass (h ~135 px @2360 → 82 px, translucide blanc + backdrop-blur, marges ~20 px) ; hero/carrousel **plein-bleed** (image edge-to-edge, marges ~85 px) ; carte-titre haut-gauche (x≈130–1210 = 46 % largeur, h ~260 px @2360 → 159 px) ; **flèches verticalement centrées** (y≈820), insets ~85 px des bords.

**TYPOGRAPHIE** — eyebrow « SHIPS » ~54 px @2360 (→ 33) **ALL CAPS gris très pâle `#9AA0A6` semi-transparent** (contraste volontairement faible) ; titre « Rebuilding American Sea Power ↗ » ~72–76 px (→ **44–46 @1440**) sentence-case 400, blanc/gris très clair `#D8DCDE`, interlignage ~1.2 ; Get Started ~30 px.

**COULEURS** — fond page bords `#F4F4F2` ; header verre `rgba(255,255,255,.55)` + blur ; bloc-titre `#2B3440` @ ~88 % ; mer `#1F2A33→#2E3A42` ; écume `#E8ECEE` ; flèches fond `rgba(35,45,52,.75)` ; CTA blanc/texte `#111111`. Monochrome bleu-gris, aucun accent.

**COMPOSANTS** —
- **Flèches carrousel** : rectangles ~170×80 px @2360 (**@1440 ≈ 104×49 px**), **radius 0**, fond sombre translucide ~75 %, glyphe ←/→ blanc linéaire ~44 px centré. **Aucun cercle** — langage rectangulaire cohérent.
- **Bouton Get Started** : blanc plein, radius 0–2 px, ~335×80 px @2360 (**@1440 ≈ 204×49 px**, ratio 4.2:1).
- **Recherche** : carré ~85×85 px (→ 52), bordure 1 px `#1A1A1A`, collé au burger (groupe double séparé d'un trait).
- **Burger** : carré ~85×85, 3 lignes ~34 px espacées ~9 px.
- **Carte-titre** : rectangle sombre 1080×260 px @2360 (→ 659×159), radius 0, padding ~40–48 px, chevauche le haut du hero, empilement eyebrow→titre→↗.

**MÉDIA** — même sous-marin que 0042 (slide SHIPS) : photo aérienne top-down, cadrage cover, sous-marin au **tiers droit centré verticalement** (règle des tiers), sillage 2/3 gauche, point focal ~60 % hauteur ; photo sombre/désaturée → texte lisible sans scrim global.

**COMPORTEMENT** — flèches ‹ › = slide précédent/suivant (hover : opacité du fond augmentée) ; carte-titre change par slide (fondu/slide synchrone) ; header verre permanent au scroll ; burger → menu plein écran (nav 100 % overlay) ; ↗ = lien détail.

**VERDICT** — **flèches rectangulaires translucides : NOUVEAU** (le `sig-track` local ne navigue que par chips + swipe overflow — aucun bouton ‹ ›). **Slide plein-bleed plein-cadre avec carte-titre ancrée : NOUVEAU** (les slides locales sont des cartes 34 rem dans un conteneur). **Header verre flottant : NOUVEAU** (`.hdr` opaque). Eyebrow caps pâle sur bloc sombre : DÉJÀ (`.sig-slide-k`, acid) — variante gris pâle plus sobre : À AMÉLIORER.

---

## Capture 04 — IMG_0044.png — Illustration isométrique + révélation de titre ligne par ligne

**LAYOUT** — header flottant blur (~150 px h.) superposé ; **scène isométrique plein-bleed** bord à bord (titre aligné gauche, marge gauche ≈ 180 px = 7.6 % largeur, occupant ~55 %) ; overline caps partiellement masquée par le header (preuve de scroll en cours). Aucune grille : une seule scène graphique plein-bleed avec chevauchement header/hero.

**TYPOGRAPHIE** — H1 « Compute. Any Model. Anywhere ↗ » ~80–88 px @2360 (**@1440 ≈ 49–54 px**), 400–500, sentence-case, interlignage ~1.1, blanc pur, ↗ en exposant ; **lignes au-dessus en gris pâle `#9A9A9A` ~50 % (lignes passées)** — effet scroll-reveal : seule la ligne active est blanche ; overline « MULTIMODAL DATA PLANE » ~34–38 px (→ 21–23) ALL CAPS, letter-spacing ~0.08em, gris pâle ; étiquettes techniques ~26–28 px (→ 16–17) blanc sur fond translucide ; texte de scène 34–42 px orienté selon les axes isométriques (skew/rotate ±30°).

**COULEURS** — fond scène `#141419/#16161d` ; grille iso `#1c1c24`, lignes `#26262f` ; cubes neutres `#3a3a44/#4a4a55` ; accents violet `#8B8BF0/#9D9DF5`, bleu `#4A7FE8/#5B8DEF/#A8C4F5` ; texte atténué `#8A8A8A–#9A9A9A` (~55 %) ; étiquettes fond `rgba(20,20,28,.75)` + bordure `#4A4A55` ; CTA blanc/texte `#1A1A1A` ; header `rgba(255,255,255,.06)` + blur ; panneau titre `rgba(10,10,14,.85)`.

**COMPOSANTS** —
- **Étiquettes-connecteurs (~25)** : pilules **arrondies complètes (radius = h/2 ≈ 22 px @2360 → 13 px @1440)**, hauteur ~45 px (→ 27), padding h ~20 px ; structure icône monoline 28 px + label ; icônes différenciées par type (BD = cylindre, moteur = engrenage, fichier = rectangle, média = waveform) ; fond noir translucide ~75 %, bordure 1 px grise.
- **Cubes isométriques** ~95 px (→ 58) en dalles quinconces, faces top colorées (violet/bleu pâle), faces latérales sombres.
- **Rubans 3D** : 3 niveaux (« Automations » / « Palantir Ontology » / « Data + Logic + Action »), épaisseur ~80 px, texte incrusté gris clair.
- **Anneaux de mise en avant** : cercles 1.5 px bleu/violet, rayons ~130–170 px (→ 79–104), autour d'icônes 3D ; progression « Automation 45 % / 98 % » en violet soulignée d'un trait.
- **Get Started** : ~335×80 px @2360 (→ 204×49), blanc, **radius 0**. Tuiles loupe/menu ~78×78 (→ 48) séparées d'une ligne 1 px.
- **↗ du titre** : diagonale ~48 px (→ 29), stroke 4 px — affordance de lien de la slide.

**MÉDIA** — illustration vectorielle isométrique **générée** (pas une photo) : « data plane » = pyramide 3 niveaux sur champ de cubes-connecteurs, scène industrielle (usine, drone, entrepôt, serveurs), devices flottants à circuits violets. Cadrage plein-bleed cover, point de fuite au-dessus du centre, recadré haut et bas ; assombrissement LOCAL derrière le texte (pas de scrim global) + halos violets quart haut-droit.

**COMPORTEMENT** — **révélation du titre ligne par ligne au scroll** (lignes passées grises, active blanche) ; overline = index de section (plusieurs scènes se succèdent) ; étiquettes animées (apparition séquentielle/parallaxe), hover = bordure éclaircie ; anneaux pulsés (nœuds actifs) ; ↗ = lien slide.

**VERDICT** — **révélation ligne-par-ligne avec lignes passées pâles : NOUVEAU** (le site a le rotor `hl--rotor` qui échange des mots, et la vision statement à emphase pâle statique — mais aucun grisé progressif au scroll). **Illustration isométrique 3D : NOUVEAU** (le site n'a que photos/stills/terminal — aucune scène isométrique ; la chaîne existe en diagramme plat `VZ.chain_diagram`). Overline caps pâle : DÉJÀ (eyebrow). ↗ dans le H1 : DÉJÀ (`.hl-arrow`). Pilules arrondies à icônes : DÉJÀ (`.sig-tag`), la variante « icône + label » dans une scène : NOUVEAU (usage).

---

## Capture 05 — IMG_0045.png — Slide MAVEN + flèches + edge-peek

**LAYOUT** — header verre translucide plein-bleed h ~110 px @2360 (→ 67) superposé ; slide plein écran (image 100 %) ; **panneau texte haut-gauche** (~x 100→1200, y 100→340, soit ~1100×240 px @2360 → **@1440 ≈ 671×146 px**) ; **frange droite ~90 px (→ 55) montrant la slide suivante** (désert/ciel) → carrousel horizontal à slides quasi pleine largeur avec peek ; flèches à ~50 px des bords, centrées verticalement.

**TYPOGRAPHIE** — eyebrow « MAVEN » ~48 px @2360 (→ 29) MAJUSCULES 400 **blanc pâle ~45 % (rgba(255,255,255,.45))** ; titre « AI Is Transforming the Battlefield ↗ » ~72–80 px (→ **44–49 @1440**) sentence 400, blanc ~60 % (slide estompée), interligne ~1.15, ↗ même taille. Hiérarchie par taille + opacité, **jamais par graisse**.

**COULEURS** — fond `#0A0A0A` ; texte `#FFFFFF` 45–70 % (slides estompées), 100 % sur l'active ; panneau `rgba(0,0,0,.45–.6)` radius ~8 px ; header `rgba(30,30,30,.55)` + blur ~20 px ; photo teal militaire `#4A7A55/#3E6B72/#C97A4A` (image seule).

**COMPOSANTS** —
- **Get Started** : rectangle **radius 0**, ~300×80 px @2360 (**@1440 ≈ 183×49 px**), blanc plein, texte noir.
- **Recherche** : carré ~80×80 (→ 49) fond transparent, loupe stroke 2 px ; **burger** : carré ~80×80 collé au bord droit, 2 lignes ~34 px espacées ~12 px — paire séparée d'une ligne verticale grise.
- **Panneau de slide** : ~1100×240 px @2360, fond `rgba(0,0,0,.5)`, **radius ~8 px** (→ 5), padding ~40 px, empilement eyebrow → titre + ↗.
- **Flèches** : deux carrés ~90×90 px @2360 (**@1440 ≈ 55×55 px**), fond `rgba(40,40,40,.6)`, **radius ~4 px**, glyphes ←/→ blancs stroke ~2.5 px, centrées verticalement (y≈835), x ≈ 120 et 2130.
- **Slides** : largeur ~2210 px @2360 (marge gauche ~50), suivante en peek ~90 px ; **pas d'arrondi sur les slides**.

**MÉDIA** — photo 16:9+ cover : soldat de profil (tiers gauche), postes de commandement + écran cartographique (tiers droit), profondeur courte, étalonnage teal militaire ; **gradient noir→transparent sur les ~25 % supérieurs** pour le contraste du texte ; visages et écran maintenus dans le cadre malgré le ratio tablette.

**COMPORTEMENT** — flèches = translation horizontale, slide suivante pré-chargée en peek à droite ; ↗ = slide/titre cliquable (hover : opacité 100 % + déplacement de flèche) ; slides inactives estompées (~50 %) ; burger + loupe → overlays plein écran ; header verre sticky.

**VERDICT** — **flèches carrées translucides + estompage des slides inactives : NOUVEAU** (le `sig-track` local n'a ni boutons ni dimming — seule la carte active du filtre est masquée). **Edge-peek « frange » explicite : NOUVEAU sous cette forme** (localement le peek n'existe que comme débord de scroll-snap, sans contrôle). Panneau-titre radius 5–8 px : à noter (le `.sig-slide-card` local est radius 0 sur 3 coins — cohérent, divergence mineure).

---

## Capture 06 — IMG_0046.png — Slide TITAN + titre multi-lignes en fondu + frange de section

**LAYOUT** — header overlay translucide bleuté `#5A6E8A` ~70 % + blur, pleine largeur −25 px ; hero plein-bleed (~1550 px h.) ; **carte-titre haut-gauche** 1220×340 px @2360 (**@1440 ≈ 744×207 px**), coin aligné à la marge header (~45 px) ; flèches centrées verticalement, ~55 px des bords ; **colonne droite fragmentée ~65 px** (segments bleu/blanc/bleu) = section suivante préchargée au bord droit, séparée par une marge blanche ~30 px (la page n'est pas entièrement plein-bleed).

**TYPOGRAPHIE** — kicker « TITAN » ~64 px (→ 39) caps gris très clair semi-transparent ; **ligne 2 « The New ISV TITAN. Designed and » ~72 px (→ 44) blanc ~40 % (emphase pâle — fondu en cours)** ; ligne 3 « Delivered in 90 Days ↗ » ~80 px (→ 49) blanc opaque + ↗ ; interlignage global ~1.15 ; graisses light/regular uniquement. Logo gold `#C9A87A` ~34 px.

**COULEURS** — fond page bord `#E8E4DD` (blanc cassé chaud) ; header overlay `#5A6E8A` ~70 % + blur ; carte-titre `#2F3D52` ~85 % ; texte pâle blanc 35–45 % ; accents bande droite `#2A9FE0/#1C6FB0/#F2EAD8`.

**COMPOSANTS** —
- **Get Started** : coins nets (radius 0–2), ~330×95 px @2360 (**@1440 ≈ 201×58 px**), blanc plein, ombre très légère.
- **Recherche/menu** : carrés ~100×100 (→ 61) translucides blancs 30 %, séparés d'une ligne 1 px blanche — groupe 210×100 collé au bord droit.
- **Carte-titre** : radius 0, 1220×340 px @2360, padding ~45 px, fond ardoise ~85 % ; le texte pâle **déborde au-dessus de la carte** (chevauchement header/carte volontaire).
- **Flèches** : rectangles ~170×95 px @2360 (→ 104×58), coins carrés, fond blanc translucide ~40 % + blur, glyphes ←/→ fins.

**MÉDIA** — photo désertique : pickup militaire ISV TITAN vert olive au premier plan, herbes dorées, montagnes arides, ciel bleu ; cadrage ~16:10 cover plein-bleed, véhicule au **tiers gauche** en 3/4, horizon à ~40 % h., ciel rogné par le header. Aucun scrim global : lisibilité par les deux panneaux translucides.

**COMPORTEMENT** — flèches = slide horizontal plein écran, carte-titre mise à jour (nouveau kicker/titre) ; **ligne 2 semi-transparente = état intermédiaire d'une animation d'apparition ligne par ligne (fade-in), ligne 3 = état final opaque** ; bande fragmentée droite = slide/section suivante en préchargement ; header overlay fixed blur.

**VERDICT** — **animation d'apparition ligne par ligne du titre de slide (lignes en cours = pâles) : NOUVEAU** (confirme et enrichit le constat de 0044 — même famille « scroll/fade reveal »). **Frange de section suivante au bord droit : NOUVEAU** (aucune transition inter-sections de ce type localement — les bandes du site s'enchaînent à touche). Carte-titre ardoise 744×207 : même famille que `.sig-slide-card` (DÉJÀ en miniature).

---

## Capture 07 — IMG_0047.png — Hero typographique clair à mots pâles

**LAYOUT** — header sticky clair (~150 px h. @2360 → 91, fond `#EFF0F1`, hairline ~1 px `#DDD`) ; **hero typographique 100 % texte** (~1100 px h. = 67 %) sur fond blanc cassé, paragraphe centré sur ~85 % de largeur ; **label de section « Our Software »** aligné gauche marge ~60 px en bas de zone. Marges page ~60 px (2.5 %). Aucune image, aucune grille : la typo crée la largeur.

**TYPOGRAPHIE** — hero ≈ **140–150 px @2360 (soit ~6.3 vw ; @1440 ≈ 85–91 px)**, graisse 400–450, **sentence case**, interlignage **1.15**, letter-spacing légitimement négatif (−1 à −2 %), 5 lignes centrées ; **« AI-driven » en gris clair `#B0B2B7` vs corps anthracite `#3C3F47`** — le device signature (groupe de mots décoloré dans le même paragraphe) ; logo ~34 px medium ; label section ~40 px (→ 24) ; Get Started ~30 px.

**COULEURS** — fond page `#F5F6F7` ; header `#EFF0F1` ; texte principal `#3C3F47` ; emphase pâle `#B0B2B7` ; bordures `#1A1B1E`. **Palette monochrome, zéro accent — tout le contraste vient du gris.**

**COMPOSANTS** —
- **Get Started** : rectangulaire **radius 0**, bordure 1 px `#1A1B1E`, fond transparent, ~330×62 px @2360 (**@1440 ≈ 201×38 px**, ratio 5.3:1), padding h ~70 px.
- **Paire recherche + menu** : deux carrés ~75×62 px contigus (gap 0), chacun bordé 1 px noir, formant un **bloc double ~150×62** (→ 91×38) ; loupe + hamburger 3 traits stroke ~2 px.
- Le hero n'est pas un composant : paragraphe 5 lignes centré.

**MÉDIA** — aucun. Pattern : le visuel est reporté sur les sections suivantes ; hero 100 % typographique.

**COMPORTEMENT** — header sticky ; boutons bordés : hover = fill noir inversé ; **le mot pâle « AI-driven » suggère une décoloration/activation progressive mot à mot au scroll** ; « Our Software » = amorce de la section produits.

**VERDICT** — emphase pâle dans un grand bloc de texte : **DÉJÀ IMPLÉMENTÉ** (pattern 3 du premier intake : `vision-emph` « every claim sourced » / « chaque affirmation sourcée », copié mot pour mot). Le référent place ce bloc **comme écran héros entier** (~6 vw, 5 lignes centrées, plein viewport) alors que le site le tient en section 02 mi-page : **À AMÉLIORER** (échelle/respiration). Header clair + hairline : DÉJÀ (`.hdr`). Paire de tuiles carrées collées : À AMÉLIORER (cf. captures 01/03).

---

## Capture 08 — IMG_0048.png — Liste « Our Software » /0.1 /0.2 /0.3 /0.4

**LAYOUT** — header ~150 px (→ 91) ; label « Our Software » ~140 px seul aligné gauche ; puis **liste d'items** : /0.1 AIP, /0.2 Gotham, /0.3 Foundry, /0.4 Ontology (coupé au pli), chacun ~350 px h. @2360 (→ 213), séparés par **hairlines 1 px pleine largeur** ; conteneur plein-bleed, marges constantes ~60 px (→ 37) ; **une colonne de contenu, les index /0.x formant une colonne implicite alignée à droite** (même baseline que le haut du titre).

**TYPOGRAPHIE** — **titres produits ~180–200 px @2360 (@1440 ≈ 110–122 px**, ratio ~7:1 vs body), regular/medium, letter-spacing légèrement négatif, sentence case ; **index « /0.1 »… ~30 px (→ 18) en gris pâle `#9EA3A8`** ; taglines ~44 px (→ 27) regular interlignage ~1.35 gris `#3A3D42` vs titres `#1A1C20` ; « Our Software » ~34 px (→ 21). **Aucun gras nulle part — hiérarchie uniquement par l'échelle.**

**COULEURS** — header `#FAFAF8` ; corps `#FFFFFF` ; titres `#1B1D21` ; taglines `#3A3D42` ; **index inactif `#9EA3A8`** ; hairlines `#E8E8E6` ; bordures boutons `#1B1D21`. Monochrome strict.

**COMPOSANTS** —
- **Item de liste** : padding vertical ~70 px (→ 43), 3 rangées : titre géant aligné gauche ; tagline dessous (gap ~60 px → 37) ; index `/0.x` en **absolute aligné à droite, calé sur le haut du titre**.
- **Séparateur** : border-top 1 px sur chaque item, pleine largeur du conteneur.
- **Aucun coin arrondi, aucune carte, aucun fond alterné** : les « cartes » sont des rangées typographiques ouvertes délimitées par hairlines.
- Header : Get Started ~330×76 px @2360 (→ 201×46) contour 1 px noir transparent **radius 0** ; deux icônes carrées ~76×76 (→ 46) contigües (loupe + hamburger), contour 1 px, radius 0, cellules collées.

**MÉDIA** — aucune photo : le média est typographique (titre produit ~200 px = élément visuel dominant). Ratio texte/image 100:0.

**COMPORTEMENT** — items = liens/blocs cliquables vers les pages produits ; hover inféré : translation horizontale, apparition d'une flèche →, activation de l'index (gris pâle → noir) ; l'index décimal = compteur dynamique (l'item survolé/visible s'assombrit via IntersectionObserver).

**VERDICT** — index géant « /0.1 /0.2… » de la famille produits : **DÉJÀ IMPLÉMENTÉ** (chantier 91 — famille « /0.1 » sur les hubs produits, offres, domaines, catalogue A–Z ; vérifié dans l'en-tête `palantir93.py` : « rien à refaire »). Divergences mineures du référent : **À AMÉLIORER** — (a) index gris pâle qui s'assombrit au survol/à l'activation, (b) tagline sous le titre à ~27 px interlignage 1.35, (c) hairline pleine largeur entre items, (d) titre ~110–122 px @1440 (échelle monumentale à respecter).

---

## Capture 09 — IMG_0049.png — Split 50/50 photo + carte blanche « There is so much left to build »

**LAYOUT** — header flottant clair (carte `#F4F4F4` décalée ~24 px des bords, coins faiblement arrondis, ~170 px h. @2360 → 104) ; **hero 2 colonnes ~47 % / 47 % (gouttière ~6 %)**, chaque colonne une carte de même hauteur ~1040 px @2360 (→ 634) : gauche = photo pleine carte, droite = panneau blanc, contenu centré horizontalement et verticalement ; fond page **gris clair `#EBEBEB`** ; bande vide ~13 % en bas (scroll entamé).

**TYPOGRAPHIE** — H1 « There is so much left to build » ~90–100 px @2360 (**@1440 ≈ 55–61 px**), **regular (pas bold)**, sentence case, interlignage ~1.05, 2 lignes, quasi-noir, centré ; sous-titre ~44 px (→ 27) même graisse, interlignage ~1.3, 3 lignes centrées ; « Get Started » ~30 px sentence ; **« LEARN MORE » ~24 px ALL CAPS letter-spacing léger**. Hiérarchie par la taille uniquement, contraste uniforme.

**COULEURS** — page `#EBEBEB` ; header flottant `#F4F4F4` ; carte texte `#FFFFFF` ; texte/bordures `#1A1A1A`. Monochrome, aucun overlay.

**COMPOSANTS** —
- **Get Started** : ~330×80 px @2360 (**@1440 ≈ 201×49 px**), transparent, **bordure 1.5 px noire, radius 0**, ratio ~4:1.
- **Paire recherche/menu** : deux carrés ~85×85 (→ 52) joints (bordure partagée), bordure 1.5 px, radius 0 ; ensemble 170×85 (→ 104×52).
- **Cartes hero** : rayon ≈ 0 ; gauche = l'image même (aucun cadre), droite = panneau blanc, marges internes ~90 px latérales (→ 55).
- **LEARN MORE** : rectangle ~235×75 px @2360 (**@1440 ≈ 143×46 px**), fond blanc, bordure 1.5 px noire, **radius 0**, centré sous le sous-titre, espacement ~60 px (→ 37).

**MÉDIA** — base militaire au crépuscule : ciel bleu-violet (55 % haut), lampadaires, rangée de véhicules blindés, personnage tirant une valise Pelican à logo ; recadrée en **quasi-carré ~1060×1040 px @2360 (→ 646×634)** en cover, crop agressif — ciel dominant, sujet (valise) au tiers bas-centre. Photo brute, aucun filtre/overlay.

**COMPORTEMENT** — header sticky flottant (détaché du bord supérieur) ; hover boutons bordure = inversion fond noir/texte blanc ou fond `#E0E0E0` ; grille 2 colonnes → pile verticale (image au-dessus du texte) sous breakpoint portrait.

**VERDICT** — split photo + carte blanche « There is so much left to X » + LEARN MORE : **DÉJÀ IMPLÉMENTÉ** (premier intake pattern 7 : `c93-more` « There is so much left to secure », photo réelle du dépôt, carte droite, LEARN MORE → /method). Divergences du référent : **À AMÉLIORER** — (a) grille quasi **50/50** (locales : `minmax(0,1.25fr) minmax(0,.75fr)`), (b) cartes de **même hauteur pleine hauteur** (~63 % du viewport), (c) fond de bande page gris clair `#EBEBEB` autour des cartes (la section locale est sur bande sombre `v26-band v26-r`), (d) contenu de carte **centré** (locales : aligné à gauche).

---

## Capture 10 — IMG_0050.png — Footer/méga-menu 5 colonnes + pilules sociales stadium

**LAYOUT** — bandeau système iOS (hors site) ; **header sticky verre** `rgba(255,255,255,.85)` + blur, plein-bleed (contenu du footer défilant estompé dessous — glassmorphism) ; **corps = footer/méga-menu ouvert, fond blanc, plein-bleed, 5 colonnes** : col 1 boutons sociaux empilés (X, LINKEDIN, GITHUB, STORE) ; col 2 industries/produits ; col 3 clients/cas d'usage ; col 4 plateformes ; col 5 légal/ressources. Marges extérieures ~60 px (→ 37), **gouttières ~100–130 px (→ 61–79)** ; aucune bordure de colonne — **listes brutes alignées à gauche, sans titres visibles**.

**TYPOGRAPHIE** — liens ~34–36 px @2360 (**@1440 ≈ 21–22 px**), regular 400, Title Case, interlignage ~1.5–1.6 (line-height ~52 px → 32) ; **boutons sociaux ~28–30 px (→ 17–18) uppercase** ; Get Started ~32 px Title Case ; liens estompés sous l'overlay ~`#C7C7C7`.

**COULEURS** — fond `#FFFFFF` ; liens `#1A1A1A`–`#000000` ; bordures boutons `#1A1A1A` 1 px ; pilules sociales bordure **gris moyen `#9A9A9A`** ; header `rgba(255,255,255,.85)` + blur. Strictement monochrome.

**COMPOSANTS** —
- **Pilules sociales (col 1)** : ~330×90 px @2360 (**@1440 ≈ 201×55 px**), **radius entièrement arrondi (stadium, ~45 px @2360 → 28 @1440)**, bordure 1 px `#9A9A9A`, fond blanc, texte uppercase centré, espacement vertical ~40 px (→ 24) ; 4 exemplaires empilés (X / LINKEDIN / GITHUB / STORE).
- **Get Started** : ~340×90 px @2360 (→ 207×55), **radius 0**, fond blanc, bordure 1 px noir.
- **Recherche/menu** : deux carrés ~90×90 (→ 55) accolés, bordure 1 px, radius 0, icônes stroke ~2 px.
- **Listes de colonnes** : items texte nu (aucune boîte), padding vertical ~8 px (→ 5), wrap gauche.
- Aucune flèche, aucun onglet, aucune liste /0.x visibles (menu ouvert).

**MÉDIA** — aucun (overlay). Seul graphique : monogramme + wordmark noir sur blanc.

**COMPORTEMENT** — header verre sticky pendant le scroll du footer ; hover pilules = remplissage noir/bordure noire ; hover liens = gris `#9A9A9A` ou soulignement ; hamburger déplie le méga-menu affiché ; recherche → champ plein écran ; scrollbar fine ~6 px.

**VERDICT** — footer multi-colonnes de listes brutes : **DÉJÀ IMPLÉMENTÉ** (footer local `footer--map` : bloc marque + **6 colonnes** + légale + signature sha256 — plus riche que le référent). **Pilules sociales « stadium » empilées avec libellé uppercase : NOUVEAU** (le footer local n'a que 3 icônes SVG inline 16 px dans `.footer-soc-block` — pas de boutons-pilules libellés). **Header verre flottant : NOUVEAU** (répété de 0042/43/45).

---

# GAP LIST — patterns absents du site actuel, classés par impact visuel

> Verdict consolidé du croisement : le site a déjà capturé le noyau structurel (bandeau, chips-carrousel, emphase pâle, /0.1, split photo+carte, cartes dog-ear, menu 3 colonnes). Ce qui suit est ce que les 10 nouvelles captures montrent et que harchsecurity.tech n'a **pas encore**.

## 1. Flèches de carrousel rectangulaires + slide plein-bleed à carte-titre ancrée (captures 0042/0043/0045/0046)

**Le plus fort delta visuel.** Le référent navigue ses slides médias par des boutons ‹ › rectangulaires translucides (radius 0), avec une slide plein-cadre (edge-to-edge) dont le bloc-titre sombre est **ancré haut-gauche dans l'image** (eyebrow caps pâle + titre sentence-case + ↗), la slide suivante **visible en frange** au bord droit, les slides inactives estompées. Le `c93-signal` local n'a ni flèches, ni plein-bleed, ni dimming (navigation = chips + swipe scroll-snap seulement).

**Directive copiable** — dans `.c93-signal` :
1. Ajouter `.sig-nav` (deux boutons) après `.sig-track` : `position:absolute; top:50%; transform:translateY(-50%);` boutons `.sig-arrow` = `3rem×3rem` (desktop), `border-radius:0`, `background:rgba(26,24,21,.72)`, `color:var(--paper)`, `border:1px solid rgba(255,255,255,.14)`, glyphe ‹/› SVG stroke 2 px centré ; gauche : `inset-inline-start:.5rem`, droite : `inset-inline-end:.5rem` ; `@media (max-width:980px){display:none}` (chips + swipe restent la navigation tactile).
2. JS (extension du bloc `data-sig` existant) : `track.scrollBy({left: ±slideWidth, behavior:'smooth'})` — le scroll-snap existant fait le reste ; mettre à jour la chip active depuis `scrollLeft`.
3. Variantes slide pleine cadre : `.sig-slide--bleed{flex:0 0 100%}` (première slide) avec `.sig-slide-card` en bloc ancré (`inset-block-start:1.25rem; inset-inline-start:1.25rem; max-width:36rem`), eyebrow `.sig-slide-k` en **gris pâle** `rgba(255,255,255,.45)` (au lieu d'acid), titre `var(--display)` **sentence-case, graisse 400, clamp(1.75rem, 4vw, 3rem)**, ↗ à la même taille que le texte.
4. Frange d'aperçu : `.sig-track{scroll-padding-inline-end:8vw}` + `padding-inline-end:8vw` — la slide suivante dépasse de ~8 vw à droite (peek comme 0045) ; slides non actives : `opacity:.55; transition:opacity .4s` → `1` sur la slide alignée (IntersectionObserver sur `scroll-snap-align:start`).
5. Titre multi-lignes en fondu : sur la slide pleine cadre, chaque ligne du titre en `<span class="sig-ln">` ; `.sig-ln{opacity:.4; transition:opacity .6s} .sig-ln.is-in{opacity:1}` — l'animation se déclenche à l'arrivée de la slide (0046).

## 2. Révélation typographique ligne par ligne au scroll (captures 0044/0046)

Le dispositif signature du référent : dans un grand titre multi-lignes, **les lignes déjà traversées restent affichées en gris pâle, seule la ligne courante est à l'encre pleine** (0044 : « Activate AI… » gris / « Compute. Any Model. Anywhere » blanc ; 0046 : ligne 2 à 40 % = état intermédiaire du fade-in). Le site local a un rotor à mots et une emphase pâle statique — aucun grisé progressif piloté par le scroll.

**Directive copiable** — applicable à la vision statement (et en variante au H1 hero) :
1. Markup : découper le bloc en lignes sémantiques `<span class="rv-ln" data-rv-line>…</span>` (mots pâles existants conservés à l'intérieur d'une ligne).
2. CSS : `.rv-ln{color:var(--ink-3); transition:color .45s var(--ease-out)} .rv-ln.is-live{color:var(--ink-1)} .rv-ln.is-past{color:var(--ink-3)}` — en thème sombre : `rgba(255,255,255,.4)` / `#FFF`.
3. JS : sur scroll (throttled), calculer la ligne la plus proche du point focal (40 % de la hauteur du viewport) → `.is-live` ; toutes celles au-dessus → `.is-past` ; celles au-dessous → état neutre pâle. Une ligne « entre » peut porter `opacity` intermédiaire (état 0046 : ~40 %).
4. `@media (prefers-reduced-motion:reduce)` : toutes les lignes à `var(--ink-1)`, aucun JS.

## 3. Illustration isométrique 3D du « plan de données » (capture 0044)

Plein écran d'illustration vectorielle isométrique pleine largeur : **pyramide à 3 niveaux** (Automations → Ontology → Données+Logique+Action), **champ de cubes-connecteurs**, **pilules-connecteurs à icônes monolines** (cylindre BD, engrenage, fichier, waveform) posées en perspective, **anneaux d'accent pulsés** sur les nœuds actifs. Aucun équivalent local : la chaîne Harch est un diagramme plat (`VZ.chain_diagram` mini/full) et les heroes sont photo/terminal.

**Directive copiable** — traduction Harch (contenu réel, zéro fabrication) :
1. Remplacer/augmenter le diagramme plat « chain mini » de la salle des instruments par une **scène SVG isométrique** construite sur les 5 couches réelles : discovery → CBOM → assessment → migration → orchestration (la pyramide 0044 devient la chaîne TSF locale).
2. Géométrie : cubes ~58 px @1440 en dalles quinconces ; rubans 3D épaisseur ~49 px @1440 portant le nom de couche ; pilules-connecteurs radius complet (h/2), hauteur ~27 px @1440, icône monoline + label = **les vrais connecteurs/adapters** du registre ; anneaux d'accent ~1.5 px stroke autour des modules lab/live avec pulse CSS (`@keyframes` opacity .5→1, 2.4 s, désactivé en reduced-motion).
3. Palette : uniquement les tokens du site (`--ink-*` pour les faces, `--acid` pour les nœuds actifs — l'équivalent local des accents violet/bleu du référent) ; fond de scène `--surface` ; grille iso en `--hairline`.
4. Typo de scène : labels en `--mono` `--fs-2xs` caps le long des axes (transform skew/rotate ±30°) ; titre superposé en haut-gauche avec panneau `rgba(10,10,14,.85)` et assombrissement LOCAL derrière le texte (jamais de scrim global).

## 4. Header « verre flottant » translucide (captures 0042/0043/0045/0050)

Dans toutes les nouvelles captures claires, le header est une **carte translucide détachée** : `rgba(255,255,255,.55–.85)` + `backdrop-filter: blur(14–20px)`, le contenu défile estompé dessous (0050 le montre explicitement : liens gris `#C7C7C7` sous le header). Le `.hdr` local est opaque `--paper` + hairline.

**Directive copiable** — `.hdr` : `background:color-mix(in srgb, var(--paper) 78%, transparent); backdrop-filter:blur(14px) saturate(1.1); border-bottom:1px solid color-mix(in srgb, var(--hairline) 50%, transparent);` + `@supports not (backdrop-filter:blur(1px)){background:var(--paper)}` (repli opaque). Variante « carte flottante » (0042/0049) sur le thème clair : `inset-inline:1rem; border-radius:0 0 .75rem .75rem; border:1px solid var(--hairline);` — à réserver au thème clair pour ne pas casser le raccord sombre du hero. Vérifier le contraste du logo/boutons sur les heroes médias sombres (le référent passe les tuiles en blanc inversé dans ce cas — cf. directive 6).

## 5. Pilules sociales « stadium » empilées dans le footer (capture 0050)

La première colonne du footer référent = **boutons-pilules entièrement arrondis, libellés uppercase, bordure 1 px grise, empilés verticalement** (X / LINKEDIN / GITHUB / STORE). Le footer local n'a que 3 icônes SVG inline 16 px sur une ligne.

**Directive copiable** — `.footer-soc-block` : passer d'icônes inline à des boutons empilés : `display:flex; flex-direction:column; gap:.75rem`. Chaque `.footer-soc` : `display:flex; align-items:center; justify-content:center; min-height:2.4rem; padding-inline:1.25rem; border:1px solid var(--hairline-2); border-radius:var(--r-full); font-family:var(--mono); font-size:var(--fs-2xs); letter-spacing:.08em; text-transform:uppercase; color:var(--ink-2);` icône SVG 16 px conservée en préfixe + libellé (« LINKEDIN » / « X » / « GITHUB » — réseaux réels du dépôt uniquement, pas de « STORE »). Hover : inversion `background:var(--ink-1); color:var(--paper); border-color:var(--ink-1)`. Conserver les `aria-label` et `rel="noopener"` existants.

## 6. Paire de tuiles carrées loupe/menu + Get Started outline (toutes captures)

Dans les 10 captures, le coin droit du header est **systématiquement** : Get Started (plein blanc sur heroes sombres, outline 1 px sur pages claires — radius 0), puis **deux tuiles carrées collées bord à bord** (loupe | hamburger, séparées d'un simple trait 1 px, formant un bloc segmenté ~91×38 px @1440). Le header local utilise des boutons texte (« Search » / « Menu »). C'est un marqueur d'identité du référent plus qu'un gadget : la géométrie segmentée carrée est constante.

**Directive copiable** — `.hdr-ctl` : convertir `data-search-open` et `data-open-nav` en tuiles : `width:2.35rem; height:2.35rem; display:grid; place-items:center; border:1px solid var(--hairline-2); border-radius:0; color:var(--ink-2);` la tuile recherche et la tuile menu **partagent une bordure** (la tuile droite : `border-inline-start:none`), le label texte passe en `aria-label` (icônes loupe SVG + 3 traits `menu-g` existants réutilisés). Get Started reste `.hdr-btn--solid` sur fond clair ; sur hero sombre (thème sombre), inverser : fond `--paper`, texte `--ink-1` comme 0041. Hover des tuiles : `color:var(--ink-1); border-color:var(--ink-1)`.

---

## Table récapitulative des verdicts

| Capture | Pattern majeur | Verdict |
|---|---|---|
| 0041 | Bandeau annonce dismissible / hero sombre produit-in-device | DÉJÀ (advisory, terminal) — tuiles header À AMÉLIORER |
| 0042 | Chips multi-rangées + carte média à bloc-titre | DÉJÀ (c93-signal) — SEE ALL rectangulaire + chips 2 rangées À AMÉLIORER |
| 0043 | Flèches rectangulaires + slide plein-bleed + header verre | NOUVEAU (flèches, plein-bleed, verre) |
| 0044 | Iso 3D + révélation ligne par ligne | NOUVEAU (les deux) |
| 0045 | Flèches carrées + edge-peek + slides estompées | NOUVEAU |
| 0046 | Titre multi-lignes en fondu + frange de section | NOUVEAU |
| 0047 | Hero typographique clair à mots pâles | DÉJÀ (pattern 3) — échelle hero À AMÉLIORER |
| 0048 | Liste /0.1 /0.2 géante à hairlines | DÉJÀ (chantier 91) — détails À AMÉLIORER |
| 0049 | Split 50/50 photo + carte blanche | DÉJÀ (c93-more) — 50/50, même hauteur À AMÉLIORER |
| 0050 | Footer 5 colonnes + pilules stadium | DÉJÀ (footer 6 col) — pilules sociales NOUVEAU, header verre NOUVEAU |

*Pass VLM : 10/10 réussis (aucun downscale nécessaire — les PNG 2360×1640 passés tels quels). Sorties brutes : `vlm_0041.json` … `vlm_0050.json` dans ce dossier.*
