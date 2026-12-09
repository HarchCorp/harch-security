# PALANTIR — Spécification du système motion

> Chantier 90 · tâche 90-B · sous-agent PALANTIR_VISUAL_SYSTEMS · sources : manifeste des interactions (PS-052→PS-066, 15 captures d'états), `analysis/measured_tokens.jsonl` (textes/carrousels MESURÉS), `analysis/vlm_all.json` (états ESTIMÉS VLM).
>
> **Étiquetage strict** : **OBSERVÉ** = état capturé avant/après ; **MESURÉ** = computed style/DOM ; **ESTIMÉ (VLM)** = description visuelle ; **INFÉRENCE** = déduction étiquetée. **Limite méthodologique majeure** : une capture statique ne contient ni durée, ni courbe d'easing, ni reduced-motion — toutes les valeurs de timing ci-dessous sont des **inférences étiquetées**, jamais des mesures.

## 1. Inventaire des composants animés (OBSERVÉ par captures d'état)

| Composant | Captures | Avant/après disponibles |
|---|---|---|
| Carrousel Featured News (home) | PS-057 (Next), PS-058 (slide Warpspeed) | oui (PS-015 base → PS-057/058) |
| Overlay navigation plein écran | PS-060 (desktop), PS-061 (mobile) | oui (PS-015 → PS-060 ; PS-076 → PS-061) |
| Hover item de nav | PS-062 (Sovereign AI hover) | oui (PS-060 → PS-062) |
| Recherche (ouverture + résultats) | PS-064, PS-065, PS-066, PS-033 (search-d), PS-096 | oui |
| Accordéons sidebar docs | PS-056 (capabilities expanded), PS-052 (architecture) | oui |
| Onglets docs | PS-053 (capabilities tab actif) | oui |
| Thème docs sombre | PS-054, PS-055 | oui |
| Vidéo hero (pause) | PS-015, PS-076 | état contrôle OBSERVÉ |
| Nav mobile → sous-page | PS-063 (sovereign sélectionné sur mobile) | oui |
| Footer | PS-059 | scroll cible, non animé |

## 2. Carrousel Featured News (accueil)

**OBSERVÉ** (PS-015 → PS-057 → PS-058) : le module sous le hero vidéo est composé d'un titre H2 18px (« Featured News » — MESURÉ), d'**onglets** et de contrôles **Previous/Next** ; la capture PS-057 montre l'état après action Next, PS-058 la slide « Warpspeed » affichée. Contenu des slides MESURÉ : H3 34px/400 blanc (ls −1.7px, lh 36px) + paragraphe 16px/22.86px blanc — les cartes sont sur fond sombre (texte blanc MESURÉ), vignettes 16:9 (ESTIMÉ VLM).

**Reconstruction du comportement** (INFÉRENCE à partir des états) :
- Contrôle : flèches Previous/Next + onglets/thumbs (OBSERVÉ) — navigation à la fois linéaire et directe.
- Transition de slide : remplacement du couple H3/P + vignette entre PS-057 et PS-058. Aucun intermédiaire temporel capturable : **nature (fade vs slide) indéterminable en statique** — documenté comme limite. ESTIMÉ (VLM home, indirect) : « carrousel à onglets » à tendance discrète cohérente avec l'esthétique générale.
- Timing INFÉRENT : pattern marché 300–600 ms, ease-out — **inférence étiquetée**, aucune mesure.

## 3. Overlay de navigation (mega-menu / drawer)

**OBSERVÉ avant/après** : PS-015 (home, nav fermée) → PS-060 (overlay ouvert desktop) ; PS-076 → PS-061 (drawer mobile). Différence structurelle :

| Propriété | Desktop (PS-060) | Mobile (PS-061) |
|---|---|---|
| Fond | `#1a1f24` charbon bleuté (ESTIMÉ VLM) | `#1a1d1f` anthracite (ESTIMÉ VLM) |
| Structure | 3 colonnes : nav géante / Latest News / Offerings+Quick links | colonne unique |
| Items principaux | ~40–48px (ESTIMÉ VLM) | ~20–24px (ESTIMÉ VLM) |
| Sous-items | indentation + glyphe `↳` (OBSERVÉ) | indentation + `↳` (OBSERVÉ) |
| Bloc éditorial | cartes news + « IMPACT STUDY // » | « LATEST NEWS » + lien NEWSROOM ↗ |
| Actions | Get Started + recherche + croix en haut | barre flottante bas : ✕ + loupe gauche / CTA droite (OBSERVÉ) |
| Hiérarchie d'états | gradation d'opacité blanc → gris (ESTIMÉ VLM : « suggère une animation d'entrée ») | idem (« en cours de révélation ») |

**Indice motion** (ESTIMÉ VLM nav-open-m) : la dégressivité d'opacité des liens entre les niveaux « suggère des états ou une animation d'entrée » — c'est la seule preuve indirecte d'animations d'apparition en cascade dans le corpus. INFÉRENCE : cascade par item, décalage ~50 ms/item, fade+translation courte — **inférence étiquetée**.

## 4. Survol de navigation

**OBSERVÉ** : PS-062 est une capture dédiée de l'état survolé de « Sovereign AI » dans le mega-menu. ESTIMÉ VLM (nav-open) : hiérarchie par opacité — l'item non survolé au repos est plus grisé, suggérant un hover qui **révèle** (opacité montante) plutôt qu'un hover qui ajoute un fond. Les liens du bandeau d'annonce utilisent le soulignement comme état (OBSERVÉ toutes pages). Les flèches « → » des listes suggèrent au survol une **translation de flèche** (ESTIMÉ VLM blog : « flèches → suggèrent des états hover (translation probable) ») — INFÉRENCE marché : déplacement 2–4px, non mesuré.

## 5. Recherche

**OBSERVÉ** : PS-064 (recherche ouverte depuis l'icône loupe de l'accueil) → PS-065 (résultats apparaissant) → PS-066 (page de résultats dédiée) ; PS-033 (état initial /search) et PS-096 (tablette). Docs : champ central proéminent avec **raccourci clavier ⌘+K affiché inline** (OBSERVÉ PS-010/PS-052). MESURÉ : la page /search fait docH 1000px (page système courte, 11 boutons, 9 liens). Reconstruction par INFÉRENCE : ouverture en overlay au-dessus du contenu (desktop), results-as-you-type probable (pattern ⌘K), focus automatique — **aucune de ces dynamiques n'est mesurable en statique** ; seule la chaîne d'états PS-064→065 est OBSERVÉE.

## 6. Documentation : accordéons, onglets, thèmes

**OBSERVÉ** :
- Sidebar : PS-056 montre le volet « Capabilities » déplié (accordéon) ; PS-052 la sidebar « Architecture center » avec item actif sur fond clair + flèche ; la sidebar est réductible (icône ←| OBSERVÉ).
- Onglets de rubrique : PS-053 avec « Capabilities » actif — état actif = **souligné + coloré** (accent du thème, ESTIMÉ VLM).
- Thème sombre : PS-054/PS-055 (docs-dark / docs-dark-theme) — transition entre thèmes capturée dans deux états ; la couleur mesurée du thème actif (mint) est `#2B5950` (MESURÉ lien « Documentation »). 7 thèmes × 4 langues explorés (constat 90-A) : le sélecteur langue est un bouton 10px No.2 ls +1px (MESURÉ).
- « Copy Markdown » : bouton OBSERVÉ (PS-052) — action ponctuelle, feedback non capturé (limite).

**INFÉRENCES** (étiquetées) : accordéons ~200–300 ms height/fade ; changement de thème : swap de variables CSS, transition couleur ~150–250 ms ease — valeurs de marché, aucune mesure.

## 7. Vidéo : pause et lecture

**OBSERVÉ** : bouton Pause circulaire à contour fin (desktop PS-015, mobile PS-076) ; lecteur Airbus avec timecode 00:00, play/pause, légendes incrustées (PS-016). **MESURÉ** : 6 `<video>` sur l'accueil, 10 sur AIP, 8 sur Gotham. Le contrôle pause atteste d'un **respect de l'autonomie utilisateur** — et c'est le seul contrôle média visible (pas de volume OBSERVÉ). Comportement autoplay/loop/muted : **non mesuré** (INFÉRENCE standard des hero videos : muted+loop+autoplay, jouer au clic) — documenté comme inférence.

## 8. Ce qui n'est PAS animé (preuve par absence)

OBSERVÉ sur 96 captures : aucun parallax, aucun compteur animé capturé en état intermédiaire, aucun carrousel automatique visible (les 96 captures initiales sont stables), aucune apparition de section à mi-chemin. Le motion Palantir est **événementiel** (clic/hover), pas ambient (hors vidéo). ESTIMÉ VLM concordant : « états non observables sur capture statique » apparaît dans 22 analyses — la sobriété du système statique rend probable une sobriété dynamique (INFÉRENCE).

## 9. Table récapitulative

| Composant | Comportement | Preuve | Timing/Easing |
|---|---|---|---|
| Carrousel news | Next/Prev + onglets, slides H3 34px blancs | OBSERVÉ PS-057/058 ; MESURÉ textes | INFÉRENCE 300–600 ms fade/slide (non mesuré) |
| Overlay nav D | plein écran 3 colonnes, nav géante | OBSERVÉ PS-060 vs PS-015 | INFÉRENCE cascade 50ms/item (VLM suggère) |
| Drawer nav M | plein écran 1 colonne, actions bas | OBSERVÉ PS-061 vs PS-076 | idem |
| Hover nav | révélation par opacité | OBSERVÉ PS-062 ; ESTIMÉ VLM | INFÉRENCE 150 ms |
| Liens listes | soulignement + translation flèche | ESTIMÉ VLM (blog, offerings) | INFÉRENCE 100–200 ms |
| Recherche | overlay + résultats + ⌘K docs | OBSERVÉ PS-064→066, PS-010 | non observable |
| Accordéons docs | sidebar repliable + état actif coloré | OBSERVÉ PS-052/053/056 | INFÉRENCE 200–300 ms |
| Thèmes docs | 7 thèmes, transition capturée 2 états | OBSERVÉ PS-054/055 | INFÉRENCE 150–250 ms |
| Vidéo | pause circulaire, muet | OBSERVÉ PS-015/076/016 ; MESURÉ counts | n/a |
| Bandeau annonce | fermeture × | OBSERVÉ toutes pages | INFÉRENCE 200 ms collapse |

## 10. Limites — à faire valider avant toute implémentation

1. **Aucune mesure de durée/easing** n'existe dans le corpus : toutes les valeurs temporelles de ce document sont des inférences de pattern marché, étiquetées comme telles. Une inspection DevTools (Animations panel) serait nécessaire pour mesurer réellement.
2. **Reduced-motion (`prefers-reduced-motion`)** : non testé — aucune capture en mode réduit ; comportement inconnu. Recommandation pour Harch : intégrer reduced-motion dès la spécification, Palantir ne pouvant servir de référence ici.
3. Scroll-driven animations (AIP scrollytelling « TIME: 3 MINS SCROLL TO EXPLORE » — OBSERVÉ PS-002) : le mécanisme précis (scroll-snap ? sections sticky ? canvas séquencé ?) n'est pas déterminable en captures statiques — INFÉRENCE : séquence vidéo longue pilotée par la progression du scroll.
4. Les états hover de boutons (outline → rempli ?) ne sont pas capturés pour les CTA — seule l'inversion plein/outline statique est OBSERVÉE (apollo PS-003).
5. Interactions interceptées (clics) documentées comme limitation dans le manifeste : certains états n'ont pas pu être reproduits (constat 90-A repris ici).
