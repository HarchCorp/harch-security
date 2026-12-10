# PALANTIR — Analyse du système typographique

> Chantier 90 · tâche 90-B · sous-agent PALANTIR_VISUAL_SYSTEMS · sources : `analysis/measured_tokens.jsonl` (16 pages — tailles/grosses/letter-spacings/line-heights **calculés**), `manifests/dom_facts.jsonl` (38 pages, font body), `analysis/vlm_all.json` (24 estimations visuelles), captures PS-001→PS-096.
>
> **Étiquetage** : **MESURÉ** = computed style ; **ESTIMÉ (VLM)** = estimation visuelle ; **OBSERVÉ** = visible sur capture citée ; **INFÉRENCE** = déduction.

## 1. Familles : deux polices de marque, pas une

Découverte majeure des tokens calculés : Palantir n'utilise pas une mais **deux familles custom de la fonderie Alliance** :

| Famille | Rôle observé | Preuve MESURÉE (exemples) |
|---|---|---|
| **« Alliance No.1 »** | texte courant, intertitres, liens, boutons | p 16px lh 22.86px (16 pages) ; H2 accueil 46px ; H3 carrousel 34px ; liens 18px ; H1 AIP 18px |
| **« Alliance No.2 »** | display monumental + micro-labels techniques | H1 100px ls −2px (Platforms, Offerings, Airbus+Palantir, Newsroom, Contact Us, Blog, Why We're Here) ; H2 50px ls −1px ; eyebrow careers « Echos » 10px ls +0.5px ; bouton langue docs « en » 10px ls +1px |

**No.2 = display**, **No.1 = running**. Le trait distinctif : No.2 sert aussi les **micro-capitales espacées** (eyebrows, sélecteur de langue) — la même fonte couvre les deux extrêmes de l'échelle, ce qui verrouille l'unité de marque. Fallback mesuré complet : `system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, …, Arial, sans-serif` (MESURÉ, 16/16 pages) — la chaîne ne cite aucune grotesque connue : le fallback est générique, preuve que la marque assume un fallback système (estimation : la valeur perçue repose sur le dessin Alliance, jugé irremplaçable, mais la dégradation est acceptable).

VLM qualifie le dessin « grotesque moderne type Neue Haas/Founders Grotesk, terminaisons légèrement arrondies » (about, platforms-hub — ESTIMÉ) ; le wordmark Palantir a un « r » stylisé à traits coupés (foundry, newsroom — ESTIMÉ VLM).

## 2. Échelle mesurée (16 pages)

Toutes valeurs MESURÉES (taille / graisse / letter-spacing / line-height) :

| Taille | Graisse | ls | lh (ratio) | Fonte | Occurrences mesurées |
|---|---|---|---|---|---|
| **10px** | 400 | +0.5px / +1px | 16px (1.6) | No.2 | eyebrow « Echos » (careers PS-006) ; bouton langue « en » (docs PS-010) |
| **14px** | 400 | normal | 14px (1.0) | No.1 | micro-textes docs (compteurs « + K ») |
| **15.75px** | 600 / **700** | normal | 22.05px (1.4) | No.1 | titres modale cookies (« Your Privacy » 700, « Strictly Necessary Cookies » 600) |
| **16px** | 400 | normal | **22.8576px (1.4286)** | No.1 | paragraphe universel (16/16 pages) ; boutons Get Started |
| **18px** | 400 | normal | 25px (1.389) | No.1 | liens footer/nav ; **H1 accueil** ; H3 intro (apollo/about) |
| **20px** | 400 | **−0.4px** | 20px (1.0) | No.2 | H2 « Our Software » (home PS-015) |
| **24.66px** | 600 | normal | 29.59px (1.2) | No.1 | « Privacy Preference Center » (modale cookies) |
| **28px** | 400 | normal | 33.6px (1.2) | No.1 | H2 « Product spotlight » (docs PS-010) |
| **34px** | 400 | normal / **−1.7px** | 40.001px (1.176) / 36px (1.06) | No.1 | liens géants nav (« Sovereign AI », « ↳ AIP ») ; H2 34 (foundry, apollo, about) ; **H3 carrousel** (home) ; H1 secondaire offerings « ↳ Defense » |
| **40px** | 400 | normal | 55.56px (1.389) | No.1 | H2 « Beyond Chat » (AIP, blanc sur sombre) |
| **46px** | 400 | **−1.15px** | 48px (1.043) | No.1 | H2 hero éditorial home « There is so much left to build » |
| **50px** | 400 | **−1px** | 50px (1.0) | No.2 | H2 50 (platforms, foundry, impact, contact, blog, careers) |
| **72px** | 400 | **−2.16px** | 77.04px (1.07) | No.1 | H3 AIP « Designed for AI workflow builders » |
| **96px** | 400 | **−3.84px** | 96px (1.0) | No.1 | H2 AIP « Go beyond chat.Enterprise Autonomy » |
| **100px** | 400 | **−2px** | 115px (1.15) | No.2 | H1 display (Platforms, Foundry, Offerings, The Software Advantage, Airbus+Palantir, Why We're Here, Contact Us, Blog, Newsroom) |

L'échelle n'est **pas modulaire** : c'est une suite d'occasions éditoriales (18, 20, 34, 46, 50, 72, 96, 100) plutôt qu'une progression géométrique. Les VLM sur-estiment parfois le display (« ~120–140px », about/impact-airbus ; « ~150–200px », careers) — l'échelle calculée plafonne à **100px** ; la surenvelope visuelle vient du remplissage de ligne (titres multi-lignes serrés), pas de la taille.

## 3. La graisse 400 comme doctrine

MESURÉ : sur les 16 pages, **la graisse 400 domine écrasante** — y compris à 100px. Exceptions mesurées, toutes fonctionnelles :

- 600 : liens actifs docs (lien « Documentation » `#2B5950` 18px 600), titres modale cookies, « Privacy Preference Center » 24.66px ;
- 700 : uniquement « Your Privacy » 15.75px (titre principal de la modale cookies).

Aucun 500, aucun 800/900 mesurés. VLM confirme sur 24 pages : « hiérarchie repose sur la taille et le blanc, pas sur le gras ni la couleur » (about — ESTIMÉ) ; « le titre n'est pas en bold : le contraste vient de la taille » (usecase-aip — ESTIMÉ). Le gras mesuré est réservé aux **micro-interactions de confirmation** (item actif docs, titres de modale légale) — jamais au display.

## 4. Letter-spacing : contraction proportionnelle des grands corps

MESURÉ, ratios ls/taille calculés :

| Taille | ls | Ratio |
|---|---|---|
| 20px | −0.4px | −2.0 % |
| 34px | −1.7px | −5.0 % |
| 46px | −1.15px | −2.5 % |
| 50px | −1px | −2.0 % |
| 72px | −2.16px | −3.0 % |
| 96px | −3.84px | −4.0 % |
| 100px | −2px | −2.0 % |
| 10px | +0.5px/+1px | **+5 %/+10 %** (micro-capitales) |
| 14–18px | normal | 0 |

Règle reconstruite (INFÉRENCE à partir de mesures) : **−2 % à −5 % au-delà de ~20px, 0 sous 18px, +5 % à +10 % sur les capitales microscopiques**. La contraction compense l'ouverture optique du display Alliance à grande taille ; l'espacement positif des 10px capitales (eyebrows, langue) crée le registre « technique/blueprint ». VLM repère ce dernier (« labels en majuscules espacées — ARCHITECTURE CENTER, CONTENTS », docs-architecture PS-052 — ESTIMÉ).

## 5. Line-heights : deux régimes

MESURÉ : interlignage de **1.0–1.15 pour le display** (100/115, 96/96, 50/50, 46/48) contre **1.2–1.43 pour le texte** (16/22.8576 = 10/7 exact — ratio typographique choisi, pas roundé ; 18/25 = 1.389 ; modale cookies 1.4). Le ratio 10/7 (1.4286) sur le corps 16px est un standard de lisibilité web, la ligne display quasi affichée (1.0) est un choix de bloc graphique. Micro-textes : 10px/16px = 1.6 (aéré pour capitales espacées), 14px/14px = 1.0 sur les compteurs docs (sans lecture longue requise).

## 6. Capitalisation

MESURÉ : `text-transform: none` sur la quasi-totalité des éléments mesurés — Palantir écrit en casse naturelle, y compris les H1 (« Palantir Foundry », « Contact Us »). Les capitales n'apparaissent que dans le **contenu même** (eyebrows « Echos », « en », contenus VLM-observés « EXPLORE / OUR ARTIFICIAL INTELLIGENCE PLATFORM » sur AIP PS-002 ; « LEARN MORE ↗ » docs PS-010 ; « IMPACT STUDY // TAMPA GENERAL HOSPITAL » nav PS-060 ; « NAVIGATION », « LATEST NEWS » nav mobile PS-061 — OBSERVÉ). Pattern : **capitales espacées réservées aux métadonnées/labels**, minuscules partout ailleurs, y compris les CTA (« Get Started », « Explore AIP → », « Request a demo → » — OBSERVÉ).

## 7. Sémantique des titres : structure déroutante assumée

MESURÉ, anomalies assumées :

- **Accueil : H1 = 18px** (« Sovereign AI Systems for Every Decision ») — l'étiquette sémantique du hero vidéo est un texte discret ; le display visuel du hero est vidéo (PS-015/PS-048).
- **Letter (PS-020) : aucun H1 mesuré** — le display 100px vit dans un H2 (« Letter to Shareholders »).
- **Careers (PS-006) : aucun H1 mesuré** — display « NEED THE WORLD'S SMARTEST PEOPLE. » hors titrage standard ; le H2 50px mesuré est « Open Roles ».
- **Offerings-hub : deux H1** (100px « Offerings » + 34px « ↳ Defense ») ; **impact-hub : deux H1** (100px + 50px « Impact Spotlight »).
- H3 AIP 72px plus grand que le H1 AIP 18px ; H2 AIP 96px : la hiérarchie visuelle ne suit pas la hiérarchie sémantique.
- Glyphes typographiques comme vocabulaire : « ↳ » (offres, sous-nav), « → » (liens), « ↗ » (liens externes), « ⤿ » (co-branding defense), « // » (labels nav) — OBSERVÉ PS-026, PS-060, PS-061, PS-024.

**Lecture** : la hiérarchie est **visuelle et éditoriale**, non DOM — la taille et la position décident, pas la balise. C'est un choix assumé de magazine, au prix de la conformité sémantique (accessibilité à vérifier côté Palantir).

## 8. Largeurs de colonnes de texte

ESTIMÉ depuis captures + docW mesuré (1440px desktop) : hero standard = titre ~60 % (~864px effectifs) + colonne droite ~30 % (~432px) + gouttière ~10 % (OBSERVÉ about PS-001, impact PS-018, newsroom PS-023, foundry PS-013, letter PS-020 — compositions VLM « asymétrique à deux voies 60/30 »). Corps 16px sur colonne ~432px ≈ 50–55 caractères/ ligne : dans la fourchette 45–75 de lisibilité (INFÉRENCE arithmétique). Ligne display 100px sur ~864px : 10–14 caractères — la longueur du message hero est calibrée sur la métrique (« Contact Us », « Offerings » : mots courts OBSERVÉ).

## 9. Responsive : home-d vs home-m (PS-015 vs PS-076, + VLM)

- **Desktop** (VLM PS-015) : hero vidéo plein écran, **quasi zéro typographie éditoriale au-dessus du pli** — mention légale grande à faible contraste ; le premier texte hiérarchique (Featured News) est sous le pli.
- **Mobile** (VLM PS-076) : mêmes principes, échelle écrasée — « hiérarchie très aplatie sur ce viewport : seul le lien du bandeau est lisible ; hero en texte minuscule » (ESTIMÉ). La typo héros de mobile n'est pas re-scalée en display : le média garde le viewport.
- Le drawer mobile (PS-061) compense : liens principaux « ~20–24px » (ESTIMÉ VLM) — la navigation devient le seul grand texte du contexte mobile.
- docW mesuré desktop = 1440 (16/16) ; mobile 390, tablette 768 (viewports de capture du manifeste, non-mesurés en CSS).

## 10. Densités éditoriale vs technique

- Pages institutionnelles : VLM « contraste extrême : 120px vs 28px » (about) — deux niveaux, tout l'espace entre eux est du blanc.
- Docs (PS-010/PS-052) : échelle resserrée (14/18/28/34/50) + capitales espacées + graisse 600 sur actifs — plus de niveaux intermédiaires car la lecture prime (MESURÉ).
- Le corpus mesure une **typographie éditoriale dense en information mais clairsemée en variantes** : 15 tailles, 3 graisses (400/600/700), 2 fontes, 0 couleurs de texte hors noir/blanc/gris (MESURÉ).

## 11. Le principe de design : sobriété institutionnelle

Le système typographique de Palantir est celui d'un **manifeste imprimé transplanté sur le web** : une fonte de marque unique en deux coupes (Alliance No.1/No.2, MESURÉ), une graisse unique par défaut (400, MESURÉ), une échelle non-modulaire dont l'écart est comblé par le vide (mesuré 16→18→34→46→50→100), un letter-spacing qui se resserre en proportion inverse de la taille (MESURÉ −2 % à −5 %), une interligne affichée sur le display (1.0–1.15 MESURÉ), des capitales espacées réservées à la métadonnée (OBSERVÉ), et une sémantique de titres subordonnée à la mise en scène (MESURÉ). La typographie **est** le design : careers en fait un titre-monument tronqué par le viewport (OBSERVÉ PS-006), blog un hero 100 % texte sans image (OBSERVÉ PS-005), privacy-security un accordéon légal à filets (OBSERVÉ PS-032).

## 12. Limites

- Échelle mesurée sur l'état initial du DOM visible : les tailles responsives réelles à 390/768px ne sont pas calculées (captures seules) — comparaison d/m qualitative (VLM).
- Les x-height/cap-height d'Alliance n'ont pas été mesurés (pas de metrics extraites) ; les impressions optiques VLM (« géant ») sont subjectives.
- Letter-spacing « normal » mesuré = valeur calculée du navigateur (0 par défaut), non un choix explicite.
- 16 pages mesurées sur 38 capturées ; les tailles VLM (~120–140px) divergent des valeurs calculées (max 100px) — la mesure prime sur l'estimation dans tout ce document.
