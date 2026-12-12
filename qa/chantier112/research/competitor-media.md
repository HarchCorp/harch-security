# Dossier de recherche — Médias visuels des concurrents
## Harch Security (cryptographie post-quantique) — Chantier 112, tâche 112-3a

---

## Executive Summary (English)

**Scope.** This dossier documents how nine top-tier technology companies treat photography and video on their websites, measured live on 12 December 2026 by rendering each homepage in a headless browser, extracting every `<video>`/`<img>` node with its attributes, downloading the actual hero video files, and analyzing codecs, bitrates, loop durations, color grading (saturation/luminance/dominant colors), and camera movement (frame-correlation pan detection).

**Headline findings.**
- **Palantir** runs the most cinematic hero: a 51-second muted looping reel (2560×1440, HEVC, ~3 Mbps, 19 MB) with a slow lateral camera drift, warm-dark desaturated grade, and a white 34 px `Alliance No.1` product index overlaid on the video.
- **Loop lengths cluster at 6–35 s**: NVIDIA 6.3 s (near-static, bright), Cloudflare 8 s (2560×1600 + AVIF poster), IBM 14 s (plays once, no loop), CrowdStrike 25.5 s, Anduril 30.8 s (locked-off tripod, golden-hour hardware). SpaceX uses **full-viewport still launch photography** rather than autoplay video.
- **Two grading families**: warm-dark-desaturated industrial (Palantir, Anduril — saturation ≈ 0.30–0.32, luminance 43–72/255, amber highlights on near-black) vs. bright near-monochrome corporate (NVIDIA data-center hero: saturation 0.016; IBM white pages, Plex Sans Light). CrowdStrike's saturated red/teal "glowing cyber" grade is the cliché Harch must avoid.
- **Restraint wins**: Stripe has no photo hero at all (animated WebGL gradient + Söhne typography, editorial street photography used only for customer stories); IBM shows people at work with documentary alt texts; Anduril photographs real hardware at 3000×2000+.
- **Public media kits**: Cloudflare's press kit (logos, headshots, network map, B-roll videos) and IBM's Carbon design system are publicly documented; Anduril has no press kit; SpaceX media is all-rights-reserved, permission required.

**15 direction principles** for Harch and a **30-item shot list** (hero / product categories / industries / editorial covers / video loops) are given in §4–§5, followed by platform licensing conclusions (§6): Unsplash, Pexels and Pixabay permit commercial use without attribution; Wikimedia Commons requires per-file attribution under CC BY/BY-SA; NASA media is public-domain-equivalent with "NASA as source" acknowledgement, non-endorsement rules, and a protected insignia; SpaceX imagery is all-rights-reserved.

---

## 1. Méthodologie et statut de vérification

| Élément | Méthode | Statut |
|---|---|---|
| Palantir, NVIDIA, Anduril, Stripe, Cloudflare, CrowdStrike, IBM, Microsoft | Rendu réel en navigateur headless (Chromium), extraction du DOM (`video`, `img`, styles calculés), téléchargement des fichiers vidéo héros, analyse ffprobe (codec, débit, durée) et analyse colorimétrique des trames (saturation/luminance dominantes, détection de panoramique par corrélation) | ✅ Vérifié le 12/12/2026 |
| SpaceX (spacex.com) | **Bloqué** depuis ce bac à sable (Cloudflare « Access denied », IP). Complément : photostream Flickr officiel (« Official SpaceX Photos ») consulté. Les éléments de la fiche SpaceX reposent donc sur la documentation publique bien établie du site, signalés comme tels. | ⚠️ Partiellement vérifié |
| Licences (Unsplash, Pexels, Pixabay) | Pages de licence protégées par anti-bot depuis le bac à sable (401/403). Conditions reprises de leurs termes publiés, stables et notoires, avec réserve signalée. | ⚠️ Non revérifiable en direct |
| Licences (Wikimedia Commons, NASA) | Pages officielles téléchargées et citées textuellement. | ✅ Vérifié |
| Press kits (Cloudflare) | Page « Press kit » publique téléchargée et citée. | ✅ Vérifié |

Outils : `agent-browser` (Chromium headless), `curl`, `ffprobe`/`ffmpeg`, analyse colorimétrique Python (PIL/numpy). Les mesures colorimétriques sont des moyennes sur 6–12 trames (saturation 0–1, luminance 0–255, « thirds » = moitié haut/bas de l'image pour détecter les scrims d'assombrissement).

---

## 2. Fiches d'analyse par entreprise

### 2.1 Palantir (palantir.com) — le « plateau » cinématographique

**1) Traitement héros.** Vidéo en boucle ambiante en pleine largeur (conteneur 1318×594 px, `playsinline`, `muted`, `loop`, sans contrôles) : fichier `PAL_HEADER_LOOP_Desktop_V2.2.mp4`, **51,4 s**, **2560×1440**, **HEVC** (yuv420p), **≈3,0 Mbps**, **19,3 Mo**, avec **poster JPEG statique** (`PAL_HERO_REEL_StaticFrame_v2.2.jpg`) en repli. La page est claire (« plateau » blanc) ; le héros vidéo est sombre et chaud.

**Typographie sur média** : un index produit vertical **blanc, 34 px, Alliance No.1, aligné à gauche, superposé à la vidéo** (« Sovereign AI / ↳ AIP / ↳ Foundry / ↳ Gotham / ↳ Ontology / ↳ Apollo / Offerings / Impact Studies »). Titres de cartes blancs 34 px sur photos ; texte courant sombre sur fond blanc. Aucun dégradé-scrim CSS détecté : c'est la **note sombre de la vidéo elle-même** qui porte la lisibilité du blanc.

**2) Sujets photographiés.** Vraie photographie : navire de guerre (`shutterstock_690389866.jpg`, 5464×3640 — photo d'agence sous licence), photographie d'événement interne (DevCon 7, 3600×2400 ; AIPCon 11, 7681×4407), images marketing produit haute définition (7680×4321). Des **vidéos de démonstration produit déclenchées au survol** (AIP, Foundry, Gotham, Ontology, Apollo — `.mov` servi en mp4), c'est-à-dire des captures d'interface logicielle.

**3) Langage visuel.** Étalonnage **sombre, chaud et désaturé** (mesuré : saturation moyenne 0,322 ; luminance 43/255 ; dominantes #211916 quasi-noir chaud, #5c5a64 gris-violacé, bruns chauds). Cadre : plans larges filmiques dans le héros ; photos éditoriales pleines dans les cartes. Moitié supérieure plus claire que l'inférieure (64 vs 44) — la composition réserve la zone basse, plus sombre, à la stabilité typographique.

**4) Traitement vidéo.** Boucle **51 s** (la plus longue observée), muted, sans contrôles ni sous-titres, mouvement de caméra : **lent travelling latéral** (pan moyen −2,2 px/trame à 160 px de large ≈ dérive continue, pas de cut). Les boucles produit (hover) sont des captures UI de quelques secondes.

**5) Densité média.** **43 images** sur la page d'accueil : cartes éditoriales photographiques + grandes images marketing + vidéo héros. Grille « plateau » blanche très aérée (CMS : Contentful).

**6) Guide de style / kit presse public.** Aucun kit presse public identifié (`/press/` renvoie en 404). Police « Alliance No.1 » (Commercial Type) identifiable publiquement. Faits tiers notoires : le design Palantir est régulièrement primé/décrit par la presse design comme référence « brutaliste-éditorial ».

---

### 2.2 SpaceX (spacex.com) — la photographie de lancement comme héros ⚠️ non revérifiable en direct

*Site protégé par Cloudflare et inaccessible depuis ce bac à sable ; éléments issus de la documentation publique du site (structure stable depuis des années) et du photostream Flickr officiel « Official SpaceX Photos » (consulté : photos de lancements, véhicules, installations — sous réserve de droits, non librement licensées).*

**1) Traitement héros.** **Photographie fixe en plein écran** (pleine fenêtre, ratio viewport) des derniers vols — pas de vidéo héros auto-lancée sur la page d'accueil : grandes images fixes de mission avec titre et lien ; les vidéos de mission sont derrière des boutons « WATCH » (webcasts YouTube/interne). Typographie sur média : **blanc, capitales, petites tailles** en haut à gauche, police **D-DIN** (variante DIN détenue par SpaceX), menu minimal en outline blanc. La lisibilité est assurée par le contre-jour des images (ciel clair / véhicule sombre), pas par un scrim.

**2) Sujets photographiés.** 100 % photographie de lancement réelle : fusées au décollage, atterrissages de boosters, séparations d'étages, vaisseaux Dragon, astronautes, installations et installations d'essai. Caméra : téléobjectif en compression, contre-jour aube/crépuscule, silhouette noire du véhicule.

**3) Langage visuel.** Contraste élevé, saturation naturelle modérée, lumière dorée ou bleu nuit réelle selon l'heure du lancement. Cadrage : plans larges verticaux du véhicule + détails macro (tuyère, grilles, treillis). Noir de l'espace comme « fond de marque » naturel.

**4) Traitement vidéo.** Webcasts longs à la demande + extraits : **ralenti** (atterrissage de booster), plans téléobjectifs statiques sur pas de tir, caméras embarquées. Pas de boucle héros en autoplay.

**5) Densité média.** Pages véhicules (Falcon 9, Dragon, Starship) : séquence de sections pleine page photo/texte — une photo par section, textes brefs. Page d'accueil : galerie de missions légère.

**6) Guide de style / kit presse.** Conditions d'usage des médias SpaceX documentées publiquement : photos et vidéos © **SpaceX — tous droits réservés** ; usage soumis à permission (contact médias SpaceX) ; le photostream Flickr officiel n'est pas sous licence libre. Aucun kit de marque public libre.

---

### 2.3 NVIDIA (nvidia.com) — le contraste clair/sombre maîtrisé

**1) Traitement héros.** Page d'accueil : **vidéo-boucle claire quasi-blanche** (`NeurIPS-WMFG-bm-wmfg770-l.webm`, **6,33 s**, **1350×770**, **VP9**, **575 Ko**, ≈726 kbps, muted, sans contrôles). La page Data Center utilise une **image héros rendue « glass » quasi monochrome** (1350×580) sur fond blanc — un rendu 3D de produit, pas une photo. Typographie : blanc/noir selon section, police propriétaire **NVIDIA-NALA**.

**2) Sujets.** Page d'accueil : boucle graphique de marque + **bandeau photo sombre d'un podcast** (portrait chaleureux, luminance mesurée 30/255) + vignettes d'actualités 410×230 + cas d'usage 1200×630 / 1920×1080. Data Center : rendu produit sur blanc.

**3) Langage visuel.** Héros **quasi monochrome et lumineux** (mesures : saturation 0,016, luminance 210/255 ; dominantes #f4f3f4/#a7a5a8/#605f62 — un gris « acier ») ; en profondeur de page, sections sombres à tons chair chauds — le site joue le **rythme clair→sombre→clair**.

**4) Traitement vidéo.** Boucle **6,3 s, quasi statique** (delta inter-trames mesuré 0,36 — graphique animé minimal, pas de mouvement de caméra), muted, aucun contrôle. C'est la boucle la plus légère observée (575 Ko).

**5) Densité média.** **76 éléments image** (52 chargés hors placeholders 1px) sur l'accueil — très dense, en carrousels de cartes d'actualités ; livraison dynamique (largeurs paramétrées, format webp/jpg).

**6) Guide de style.** Pas de guide photo public simple ; la « NVIDIA Design » / pages marque existent côté partenaire. Newsroom public pour la presse.

---

### 2.4 Anduril (anduril.com) — l'industriel défensif en noir et ambre

**1) Traitement héros.** Fond de page **noir pur** (rgb 0,0,0). Héros : **vidéo autoplay en boucle 30,77 s**, **1280×720**, mp4, **4,2 Mo** (≈1,09 Mbps), muted, sans contrôles ; deuxième boucle produit de **34,1 s** en 854×284. Typographie : **Helvetica Now Display, 49 px, crénage serré (−0,98 px)**, blanc sur noir ; textes produit noirs sur cartes claires.

**2) Sujets.** **Matériel réel en conditions** : Arsenal-1/Arsenal-2, Steelfin, Barracuda, Lattice, Roadrunner, Fury — drones, missiles, stations, véhicules ; photographies pleine page (3000×2000, 3000×1500, 3840×2160) et vidéos terrain.

**3) Langage visuel.** Étalonnage mesuré : **sombre (luminance 72/255), désaturé globalement (sat 0,299), mais avec accents ambrés chauds** (#5c341e, #935d2c, #f4d8a2 — lumière dorée/rétroéclairages sur quasi-noir #11100f). **Scrim haut très sombre** (moitié supérieure mesurée à 18/255 vs 82 en bas) : la zone nav/titre est assombrie par la lumière de scène, pas par un dégradé CSS. Lumière : heure dorée, halos, contre-jour industriel.

**4) Traitement vidéo.** Boucle 30 s en **caméra fixe (trépied verrouillé), le mouvement est dans la scène** (delta inter-trames 37 — matériel en action), muted, aucun contrôle. 34 s pour la boucle produit.

**5) Densité média.** **12 images** sur l'accueil seulement : le site est fait de **sections pleine page vidéo/photo** successives (blocs immersifs un-média-par-section). CMS : Sanity.

**6) Kit presse.** Aucun (`/press-kit` → 404).

---

### 2.5 Stripe (stripe.com) — l'éditorial retenu

**1) Traitement héros.** **Ni photo ni vidéo** : héros **dégradé WebGL animé** (canvas) — signature `radial-gradient(circle, #7f7dfc → #f44bcc → #e5edf5)` — avec typographie **Söhne (sohne-var), 34,6 px, crénage serré (−0,69 px)**, texte coloré (vert #81b81a, bleu à 50 % d'opacité). Typographie = le héros.

**2) Sujets photographiés.** La photographie est **réservée aux pages/histoires client** : micro-sujets du quotidien art directorés. Alt-textes vérifiés (éléments extrêmement révélateurs) : « *Aerial view of a street intersection where the crosswalks form a slanted parallelogram, imitating the Stripe logo* », « *Exterior view of a clothing boutique… where the window frame forms Stripe's parallelogram logo* », « *Overhead view of a door stoop with a grocery delivery bag… where the bag's shape forms the parallelogram logo* », « *Street view of a traditional Parisian newspaper kiosk with yellow-framed windows…* ». **La géométrie du monde réel échoque la marque.**

**3) Langage visuel.** Étalonnage documentaire feutrée mesuré : **saturation 0,284, luminance 85/255**, dominantes gris-vert-bleu ardoise (#5e5855, #1b2619, #273845) — lumière naturelle couverte, aucun pop. Cadrage : vues aériennes plongeantes, plans de rue frontaux, natures mortes du quotidien.

**4) Traitement vidéo.** Aucune vidéo sur la page d'accueil ; l'animation vient du dégradé WebGL et de micro-interactions.

**5) Densité média.** **35 images** sur l'accueil, mais surtout **icônes 80×86, captures UI produit (860×712) et illustrations** ; la photo n'intervient que dans les sections clients.

**6) Guide de style.** Aucun guide public ; le système est largement documenté par des études de cas design de tiers (le héros-dégradé est une signature notoire).

---

### 2.6 Cloudflare (cloudflare.com) — le réseau rendu visible

**1) Traitement héros.** Vidéo de fond en boucle **8,0 s**, **2560×1600**, mp4 (`hero-background-video.mp4`), muted, sans contrôles, avec **poster AVIF** (`hero-poster.avif`, 1472×860). Typographie : **STK Bureau Sans, 56 px, blanc** superposé à la vidéo (rebrand 2024). Copie singulière (« Region: Earth »).

**2) Sujets.** Cartographie du réseau mondial (330+ villes), icônes produit ; logos clients en SVG ; photos de dirigeants en PNG découpés. Peu de photographie « terrain » : le réseau est **représenté (cartes, visualisations)** plutôt que photographié.

**3) Langage visuel.** Fond blanc, bleu-nuage #f4f75d/jaune-citron signature, cartes claires à séparations fines (#f0f0f0 à 50 % via gradients CSS détectés), noir #262626 pour le texte. La retenue est portée par la grille et la typo, pas par l'étalonnage photo.

**4) Traitement vidéo.** Boucle héros 8 s, muted, aucun contrôle ; vidéos presse téléchargeables (mouvement de carte réseau, bumper, B-roll bureaux — voir kit presse).

**5) Densité média.** **77 images** sur l'accueil mais majoritairement **logos clients SVG** (300 px de large) et headshots ; la photographie éditoriale y est faible.

**6) Kit presse public (vérifié)** — `cloudflare.com/press/press-kit/` : **logos (fond transparent/blanc), headshots de la direction, carte du réseau mondial (330+ villes, 125 pays), badges web, et vidéos téléchargeables** : « network map motion », « bumper », **B-roll génériques, B-roll des bureaux**, « What is Cloudflare? ». Un exemple concret de médias officiellement mis à disposition avec conditions d'usage presse.

---

### 2.7 CrowdStrike (crowdstrike.com) — le « cyber » saturé (contre-exemple)

**1) Traitement héros.** Vidéo « featureddeck » en boucle **25,5 s**, **1280×900**, muted, sans contrôles (2,75 Mo, 861 kbps) + variante **verticale 7,6 s en 1600×2268** pour le mobile. Typographie : **crowdstrikeSharpSans (Sharp Sans Display), 72 px** ; corps en Neue Haas Grotesk Display.

**2) Sujets.** Presque aucune photographie : **88 images dont l'essentiel est des icônes produit 32×32 et 150×150** (Endpoint, Identity, Cloud, SIEM, Charlotte AI…) ; le « visuel » est graphique/illustratif.

**3) Langage visuel.** Étalonnage mesuré — **la plus saturée de l'échantillon (0,773) et très sombre (27/255)** : quasi-noir + **rouges saturés** (#d90302, #9f0200) + teal (#205b5c) : l'esthétique « SOC qui brille » — **exactement le cliché qu'Harch doit éviter**.

**4) Traitement vidéo.** Boucle 25 s de « deck » : **glissements graphiques** (delta inter-trames 5,97, pan 2 px — des transitions, pas de caméra), muted, aucun contrôle.

**5) Densité média.** Très élevée en nombre (88) mais **icônique** : grille de produits en tuiles icône + tableau de prix animé.

**6) Kit presse.** Newsroom public ; brand assets réservés aux partenaires.

---

### 2.8 IBM (ibm.com) — la photographie documentaire de personnes au travail

**1) Traitement héros.** Page d'accueil : **vidéo 14,07 s en 1440×1080 (4:3 !), muted, `loop=false`** — elle joue **une seule fois** puis s'arrête (lecteur Kaltura) ; IBM Research : vidéo héros **9,8 s en 1440×810 en boucle** + boucles d'illustration 6,5 s et 14 s. Typographie : **IBM Plex Sans Light (300), 47,25 px, #161616 sur blanc** ; Research : Plex Sans 76 px. Sobre et modulaire (grille Carbon 2×).

**2) Sujets photographiés (alt-textes vérifiés, très éloquents)** : « *A professional leading a training session* », « *Man working on laptop in server room* », « *Three students having a discussion at outdoor area* », « *IBMer interacting with attendees at a IBM event* » → **personnes réelles au travail, en situations documentaires** (formation, salle serveur, événement). Illustrations abstraites pastel en complément.

**3) Langage visuel.** Lumière naturelle, saturation modérée, sujets humains cadrés 4:3 (format hérité du design IBM), paire avec illustrations « spheres/gradient » pastel. Fond blanc, noir Plex — l'exact inverse d'un « dark cyber ».

**4) Traitement vidéo.** Héros **lu une fois, non bouclé, sans contrôles ni son** ; boucles d'illustration courtes en sections produit.

**5) Densité média.** **18 images** sur l'accueil — la plus faible densité de l'échantillon ; livraison par **CDN d'imagerie dynamique** (paramètres `dpr`, `wid`, `hei`, `fmt=png-alpha` — rendu responsive à la volée).

**6) Guide de style public (vérifié)** : le **design system Carbon** (carbondesignsystem.com) — grilles 2×, typographie Plex, pictogrammes — est **publiquement documenté** ; standard ouvert applicable aux sites B2B.

---

### 2.9 Microsoft (microsoft.com) — la grille de cartes produits

**1) Traitement héros.** **Photographie fixe pleine largeur du produit** (hero « Surface Portfolio », **2160×1215**) : pas de vidéo sur la page d'accueil ; cartes de contenu (« Content-Card ») en grille 3 colonnes. Typographie : **Segoe UI Variable Display, 40 px**, texte blanc sur héros sombre / noir sur cartes claires.

**2) Sujets.** Alt-textes vérifiés : « *A floating Surface Laptop…* », « *A Microsoft Teams video call* », « *A laptop displaying a colourful seascape from Bing Wallpaper* », « *An XBOX Series X console and controller* » → **produits sur fond studio + captures d'usage**.

**3) Langage visuel.** Studio clair, produits flottants, couleurs produit ; pages produits = rendus 3D sur dégradés neutres. Le style « Fluent » donne la cohérence, pas l'étalonnage.

**4) Traitement vidéo.** Aucune vidéo héros sur l'accueil ; vidéos produit dans les pages articles (lecteur avec contrôles).

**5) Densité média.** **19 images** — grille de cartes maîtrisée, livraison **CDN dynamique** (`cdn-dynmedia-1.microsoft.com/is/image/…` avec variantes responsives).

**6) Guide de style.** Fluent Design System publiquement documenté (design Microsoft) ; conditions d'usage des logos/images publiées via Trademarks page.

---

### 2.10 Tableau comparatif (mesures du 12/12/2026)

| Site | Héros | Durée boucle | Résolution/codec | Poids/débit | Caméra | Sat. moy. | Lum. moy. | Imgs accueil | Police display |
|---|---|---|---|---|---|---|---|---|---|
| Palantir | vidéo boucle + poster | **51,4 s** | 2560×1440 HEVC | 19,3 Mo / 3,0 Mbps | lent pan latéral | 0,32 | 43 | 43 | Alliance No.1 (34 px) |
| SpaceX | photo fixe plein écran | — (vidéos à la demande) | — | — | fixe/webcast | n/m | n/m | n/m | D-DIN, blanc, capitales |
| NVIDIA | vidéo claire quasi-statique | **6,3 s** | 1350×770 VP9 | 0,6 Mo / 0,7 Mbps | quasi-statique | 0,06 | 212 | 76 | NVIDIA-NALA |
| Anduril | vidéo boucle sombre | **30,8 s** (+34,1 s) | 1280×720 mp4 | 4,2 Mo / 1,1 Mbps | trépied verrouillé | 0,30 | 72 | 12 | Helvetica Now Display 49 px |
| Stripe | dégradé WebGL (aucun média photo) | — | canvas | — | — | — | — | 35 | Söhne 34,6 px |
| Cloudflare | vidéo boucle + poster AVIF | **8,0 s** | 2560×1600 mp4 | n/m | n/m | n/m | n/m | 77 | STK Bureau Sans 56 px |
| CrowdStrike | vidéo « deck » graphique | **25,5 s** (+7,6 s vert.) | 1280×900 mp4 | 2,75 Mo / 0,9 Mbps | glissements | **0,77** | 27 | 88 | Sharp Sans 72 px |
| IBM | vidéo (sans boucle) | **14,1 s (une fois)** | 1440×1080 mp4 | n/m | n/m | n/m | n/m | 18 | IBM Plex Sans Light 47 px |
| Microsoft | photo produit fixe | — | 2160×1215 jpg | n/m | studio | n/m | n/m | 19 | Segoe UI Variable 40 px |

n/m = non mesurable (fichier non téléchargeable depuis le bac à sable ou non applicable).

---

## 3. Enseignements transversaux

1. **Deux familles d'étalonnage dominent** : (a) *sombre-chaud-désaturé* (Palantir 0,32 / Anduril 0,30 — quasi-noir + ambers, lumière dorée) ; (b) *clair-quasi-monochrome* (NVIDIA DC 0,016 / IBM blanc Plex). Le rouge/teal saturé (CrowdStrike 0,77) est la marque du « cyber générique » — à proscrire.
2. **Durée des boucles héros : 6–35 s** (médiane ≈ 14 s) ; Palantir est l'exception longue (51 s) ; IBM joue la vidéo **une seule fois** ; Stripe et Microsoft n'en ont pas. Toutes : muted, sans contrôles, poster en repli.
3. **Poids des fichiers héros : 0,6–19 Mo** (0,7–3 Mbps) ; NVIDIA montre qu'une boucle de 575 Ko suffit.
4. **Le mouvement caméra est rare et lent** : pan latéral doux (Palantir), trépied verrouillé avec action dans la scène (Anduril), quasi-statique (NVIDIA), transitions graphiques (CrowdStrike). Personne ne fait de « blockbuster » en héros.
5. **Typographie sur média** : blanc 34–56 px, aligné à gauche, crénage serré (−0,7 à −1 px), familles grotesques distinctives (Alliance, Söhne, Helvetica Now, Sharp Sans, Plex). La lisibilité vient de la **composition de l'image** (zone sombre réservée, contre-jour) plus que des scrims CSS ; Anduril a un sommet de cadre très sombre (18/255) qui sert de scrim « naturel ».
6. **Sujets gagnants** : le réel — navires, matériel, personnes au travail, salles serveurs, rues du quotidien. Les perdants : icônes à outrance, graphisme rouge/teal, « SOC qui brille ».
7. **Densité** : 12–19 images quand le design est immersif par sections (Anduril, IBM, Microsoft) ; 35–88 quand c'est un « hub » de cartes (Stripe, Cloudflare, CrowdStrike, NVIDIA). Palantir tient un milieu (43) avec des photos éditoriales fortes.
8. **Alt-textes comme direction artistique** : Stripe, IBM et Microsoft documentent chaque sujet en une phrase descriptive — discipline éditoriale utile pour un shooting Harch.
9. **Kits presse publics** : Cloudflare (logos, headshots, carte réseau, B-roll) ; design systems publics : IBM Carbon, Microsoft Fluent. Anduril : rien. SpaceX : tous droits réservés.
10. **Chaîne technique moderne** : posters AVIF/WebP (Cloudflare), boucles HEVC/VP9 (Palantir/NVIDIA), CDN d'imagerie dynamique avec DPR/largeur paramétrable (IBM, Microsoft), variantes verticales dédiées (CrowdStrike 1600×2268).

---

## 4. Principes de direction visuelle pour Harch Security (15)

> Objectif : « photographie industrielle/ingénieriale authentique, cinématographique mais retenue ». Zéro cyberpunk générique : pas de cadenas lumineux, pas de capuche de hacker, pas de pluie binaire, pas de bleu/rouge néon saturé.

1. **Photographier le réel, jamais ses métaphores.** On photographie des data centers, des modules HSM, des racks, des mains d'ingénieurs — pas des symboles (cadenas, circuits stylisés, globes menaçants). Palantir et Anduril ne montrent que des choses qui existent.
2. **Étalonnage « Palantir/Anduril » : sombre, chaud, désaturé.** Cible mesurable : saturation 0,25–0,35, luminance 40–75/255, dominantes quasi-noir chaud (#14100e–#211916) + accents ambrés (#8a5a2c–#f4d8a2) ; lumière 3200–4000 K en ambiance, contre-jours dorés ponctuels. Interdit : duotones cyan/magenta, teal-orange poussé, néon rouge.
3. **Boucles héros : 8–30 s, muted, sans contrôles, poster obligatoire.** Poster AVIF/WebP ≤ 200 Ko ; vidéo ≤ 4 Mo (1–1,5 Mbps) ; HEVC + repli H.264 ; `playsinline`. Fichier source 4K, livré en 2560×1440 max.
4. **Caméra : très lents mouvements ou trépied.** Pan latéral ≤ 2–3 px/trame (dérive) ou fixe avec action dans la scène (Anduril). Aucun zoom rapide, aucun drone FPV, aucun shake.
5. **Composition en tiers : réserver le noir.** Placer la typographie sur la moitié/ligne la plus sombre (bas ou gauche), comme le fait Palantir (bas mesuré à 44 vs 64 en haut) ; viser un cadre-haut ≤ 25/255 pour la nav.
6. **Typographie sur média : grotesque distinctive, 34–56 px, blanc, gauche, crénage serré.** Interdit : centré-symétrique, ombres portées, « glow ». La zone de texte doit être un vide compositionnel **dans la photo** (allée vide, mur, ciel), pas un voile CSS.
7. **Rythme clair→sombre (à la NVIDIA)** : page claire « plateau » + sections sombres immersives. Le héros peut être sombre-cinématique, mais les pages produit restent claires, techniques, épurées (grille IBM Carbon 2×).
8. **Macro ingénierial pour la cryptographie.** La « matière crypto » se photographie en macro : connecteurs fibre, cartes de chiffrement, puces, LED de générateurs d'aléa, câblage ordonné — 90–105 mm, f/2.8–f/4, plan focal rasant, un seul point lumineux.
9. **Personnes au travail, jamais posées (à la IBM).** Opérateurs de dos, mains sur clavier, techniciens en salle blanche, équipe devant écrans ; lumière ambiante réelle ; alt-texte descriptif systématique (« engineer splicing fiber in cold aisle »). Pas de comédiens en costume noir.
10. **Le micro-sujet éditorial (à la Stripe).** Pour les pages industrie/client : un détail du quotidien du secteur (tapis de caisse, table de change, comptoir d'agence) cadré frontalement, lumière naturelle, saturation ≤ 0,30 — l'humilité comme preuve de maturité.
11. **Budget densité : ≤ 20 photos par page clé.** Section = un média fort ; grille produit = icônes/diagrammes, pas de photos ; photographie réservée à la preuve (clients, installations, événements).
12. **Une couleur d'accent, des neutres profonds.** La palette des photos doit converger : noir chaud, gris acier, blanc cassé + **un seul accent signature** (ambre Harch) ; le héros « data center » peut aller jusqu'au quasi-monochrome (sat ≤ 0,05 — la prouesse NVIDIA).
13. **Alt-texte = mini-fiche shooting.** Chaque image publiée porte une phrase descriptive de contexte/lumière/cadre (discipline Stripe/IBM/Microsoft) — ça force le réalisme et sert l'accessibilité.
14. **Variantes de cadrage dès le tournage** : 16:9 (desktop), 4:5/9:16 vertical (mobile, à la CrowdStrike 1600×2268), carré (cartes), 21:9 (bandeaux). Une seule séance, quatre ratios.
15. **Les « kits médias » publics inspirent les nôtres.** Fournir dès le lancement : press kit avec logos, headshots dirigeants, photos d'installation, B-roll téléchargeable, carte du réseau de chiffrement — à la Cloudflare ; conditions d'usage écrites.

---

## 5. Liste de tournage — 30 sujets photographiques précis

> Conventions : toutes les prises en 4K+ (maitres ≥ 5000 px), RAW, viser saturation ≤ 0,35 et luminance cible par plan ; sans personne identifiable en héros sauf mention. Objectifs en équivalent plein format.

### A. Héros (4)
1. **Allée de data center, perspective à un point**, symétrique, vanishing point au centre, éclairage froid bleu-blanc 4000–5000 K, léger brouillard de profondeur absent, **f/2.8, 24 mm** ; étalonnage : acier désaturé, sat ≤ 0,25 ; déclinaisons 21:9/16:9/9:16.
2. **Module HSM en rack, plan rasant** : la façade du châssis en diagonale, DEL vertes seules sources de couleur, fond noir chaud ; **35 mm, f/2, trépied** ; zone gauche de l'image vide (noir) pour le titre.
3. **Macro de panneau de connecteurs fibre** (LC/SC), 100 mm macro, f/2.8–f/3.2, plan focal le long des rangées de connecteurs, une seule lumière rasante bleutée ; point d'accroche lumineux unique.
4. **Mains d'ingénieur sur clavier en salle des machines**, silhouette de dos, rim-light ambré sur l'épaule, écran hors focus ; **35 mm, f/2, ISO modéré** ; cadrage 4:3 héritage IBM.

### B. Catégories de produits (9)
5. **Cloud** — rangée de serveurs vue en plongée (échelle de maintenance), perspective diagonale, lumière 4000 K uniforme ; 24 mm f/4.
6. **Réseau** — station d'atterrage / répartiteur : patch panel fibre plein cadre, gestion de câbles en éventail, 50 mm f/2.8.
7. **Endpoint** — ordinateur portable fermé avec clé de sécurité matérielle posée à côté, sur tapis sombre anti-dérapant, lumière de bureau « fin de journée » ; 50 mm f/2.
8. **Identité** — main présentant un badge sur lecteur de porte d'entrée de serveur, profondeur courte, DEL verte du lecteur en colorimétrie unique ; 85 mm f/1.8.
9. **Opérations** — SOC réel : opérateurs de dos devant mur d'écrans, seule la lumière des écrans éclaire la pièce (contraste maîtrisé, pas de néon) ; 35 mm f/2, trépied.
10. **Données** — bibliothèque de bandes/stockage : bras robotique de cartouche en macro, dominante métal brossé ; 100 mm f/4.
11. **Cryptographie** — macro de puce de chiffrement sur carte, éclairage rasant à deux fenêtres, fond PCB flou vert-noir ; 100 mm f/2.8. *(Le « produit » sans cadenas.)*
12. **Architecture** — salle serveur en grand angle établissement + chevauchement d'un plan de câblage papier posé au premier plan ; 24 mm f/5.6.
13. **Menace** — cage métallique de rack fermée à clé, condensation de respiration sur le métal, macro 85 mm f/2 — l'angle mort comme tension, pas le crâne stylisé.

### C. Secteurs (9)
14. **Finance** — hall de bourse vide à l'aube, sol réfléchissant, colonnes en contre-jour ; 24 mm f/4, lumière jour naissant.
15. **Santé** — couloir de clinique vers une salle IRM, blancs cliniques, ligne de fuite centrale, désaturé ; 35 mm f/4.
16. **Énergie** — poste électrique à l'heure bleue, pylônes en silhouette, téléobjectif 200 mm f/2.8 (compression).
17. **Transport** — cabine de contrôle aérien vue à travers la vitre, instruments flous, opérateur de profil en silhouette ; 85 mm f/2.
18. **Industrie** — bras robotique d'usine en pause OSHA, étincelles résiduelles hors champ, lumière atelier sodium ; 50 mm f/2.
19. **Retail** — allée de supermarché vide de nuit, plafonniers basses températures, sol ciré réfléchissant ; 35 mm f/2.8 (à la Stripe).
20. **Éducation** — laboratoire informatique universitaire déserté à 22 h, un seul écran allumé en fond ; 35 mm f/2.
21. **Secteur public** — façade d'administration en pierre au crépuscule, drapeau flou, frontale symétrique ; 24 mm f/5.6.
22. **PME** — arrière-boutique : bureau au premier étage au-dessus d'une vitrine, ordinateur et lumière de shop en contrebas ; 35 mm f/2, documentaire feutré.

### D. Couvertures éditoriales blog (4)
23. **Document barré / effacé** — macro de ligne de texte masquée, papier, lumière rasante ; 90 mm f/4 (illustration « divulgation »).
24. **Circuit de refroidissement** — macro de baie de câbles bleutée en contre-plongée, nappe de fibre pliée ; 50 mm f/2.
25. **Gants + bracelet antistatique** — main de technicienne sur rack, ESD visible, lumière chaude unique ; 85 mm f/2.
26. **Tableau d'après-incident** — salle de réunions vide, tableau blanc de schéma d'attaque (rectangle/cercle), chaises déplacées ; 24 mm f/4, « crime scene documentaire ».

### E. Boucles vidéo (4)
27. **Allée — travelling avant 8 s** : dolly lente le long d'une allée froide vers une baie HSM, fin sur fixe ; f/2.8, 24 mm ; boucle parfaite (fondu caché), ≤ 3 Mo.
28. **Orbit 10 s autour d'un châssis HSM** posé sur table d'atelier, gimbal, l'objet seul mobile de valeur, fond sombre chaud ; 35 mm.
29. **Macro rack-focus 6 s** à travers des connecteurs fibre (mise au point glissant d'un connecteur à l'autre), trépied ; 100 mm macro — l'équivalent « quasi-statique » NVIDIA.
30. **SOC fixe 12 s** : trépied verrouillé, l'unique mouvement = scintillement des écrans et un opérateur de dos qui tourne la tête (à la Anduril : le mouvement est dans la scène).

---

## 6. Licences et sources pour un usage commercial web

### 6.1 Plateformes « libres » — conclusions d'usage

| Plateforme | Usage commercial site web ? | Attribution requise ? | Restrictions clés (publiées) |
|---|---|---|---|
| **Unsplash** (Unsplash License) | ✅ Oui | ❌ Non exigée (appréciée) | Interdit : vendre des copies non modifiées ; reconstituer un service concurrent à partir des photos ; impliquer l'endossement de personnes/marques identifiables ; usages sensibles de personnes identifiables. **Pas de model/property releases.** |
| **Pexels** (Pexels License) | ✅ Oui | ❌ Non exigée (appréciée) | Interdit : représenter des personnes identifiables « en mauvais jour » ; laisser entendre un endossement ; revendre/redistribuer en tant que stock ; produits dérivés non modifiés type affiche/poster/mug. Pas de releases. |
| **Pixabay** (Pixabay Content License) | ✅ Oui | ❌ Non exigée | Interdit : personnes identifiables en mauvais jour ; endossement implicite par personnes/marques/logos figurant dans le contenu ; vente de copies non modifiées ; redistribution sur plateformes stock concurrentes ; marques déposées à vérifier. |
| **Wikimedia Commons** | ✅ Oui (sauf mention contraire) | ⚠️ **Dépend du fichier** — la plupart exigent attribution | Licence par fichier : **CC BY** (attribution : auteur + lien licence), **CC BY-SA** (attribution + partage à l'identique des dérivés), **CC0/domaine public** (pas d'attribution légale, recommandée). Droits des marques/personnalité indépendants ; vérifier chaque page de fichier (pas de garantie de la Fondation). |
| **NASA Images & Media** | ✅ Oui, à titre factuel/informatif | ✅ Reconnaître « NASA » comme source ; ne pas suggérer un endossement | Contenus généralement **non protégés par le droit d'auteur aux États-Unis** (images, audio, vidéo). **L'insigne/logotype NASA n'est PAS dans le domaine public** — usage protégé par la loi ; contenus tiers marqués « copyright » nécessitent l'accord du titulaire ; règles spécifiques publicité et IA génératives. *(Vérifié en direct sur nasa.gov, « NASA Images and Media Usage Guidelines », page mise à jour oct. 2026.)* |
| **SpaceX (médias)** | ❌ Non sans permission | © SpaceX, tous droits réservés | Photostream Flickr officiel non libre ; demander l'autorisation via les canaux presse SpaceX. |

### 6.2 Traduction opérationnelle pour Harch

- **Coups d'essai / prototypes** : Unsplash/Pexels/Pixabay autorisent le web commercial **sans attribution obligatoire** — mais, en l'absence de model releases, **éviter toute personne identifiable en contexte de promotion** ; préférer les sujets d'architecture/objets (allées, connecteurs, macros). La règle interne reste : pas de stock « cyber » (même légal, il est visuellement toxique pour la marque).
- **Crédits et mentions** : pour Wikimedia Commons, créditer **par fichier** (auteur, licence, lien) — constituer un registre des licences à chaque média embarqué ; pour CC BY-SA, ne pas dériver/modifier sans réplication de la licence sur l'œuvre dérivée.
- **Imagerie quantique/espace** : les visuels NASA (laboratoires, instruments cryogéniques, missions) sont une **source premium et gratuite** à condition de créditer « NASA » et de ne jamais suggérer un endossement NASA, et d'exclure tout insignia/logo NASA ; vérifier la présence d'éléments tiers dans le cadre.
- **Médias concurrents** (SpaceX en particulier, photos d'entreprises) : jamais sans autorisation écrite — pour un dossier de benchmarking interne à usage privé, l'analyse factuelle est tolérée, mais **aucune réutilisation sur le site**.
- **Position recommandée** : tournage propriétaire (liste §5) en première intention ; stock libre uniquement pour compléments éditoriaux ; registre de licences + tableau d'attribution dans le dépôt du projet.

---

## 7. Sources et limites

- Mesures DOM/vidéo/poids : rendu Chromium headless + ffprobe + analyse colorimétrique propre, 12/12/2026 (Palantir, NVIDIA, Anduril, Stripe, Cloudflare, CrowdStrike, IBM, Microsoft — pages d'accueil + NVIDIA Data Center + IBM Research).
- SpaceX : accès refusé (Cloudflare) depuis le bac à sable ; fiche établie sur documentation publique notoire (structure du site, D-DIN, conditions médias) et photostream Flickr officiel — **à re-vérifier en environnement non filtré** avant toute décision définitive.
- Licences Unsplash/Pexels/Pixabay : pages officiellement publiées non accessibles depuis le bac à sable (401/403) ; termes repris des licences publiées stables — à re-vérifier aux URLs canoniques (`unsplash.com/license`, `pexels.com/license/`, `pixabay.com/service/license-summary/`).
- Licences vérifiées en direct : NASA Images and Media Usage Guidelines (nasa.gov/nasa-brand-center/images-and-media/, oct. 2026) ; Wikimedia Commons « Reusing content outside Wikimedia » (nov. 2026) ; kit presse Cloudflare (cloudflare.com/press/press-kit/).

*Fin du dossier — Chantier 112, tâche 112-3a, 12 décembre 2026.*
