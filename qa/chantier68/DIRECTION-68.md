# Direction artistique — Chantier 68

**Harch Security — refonte frontend. Spécification de direction, version 1.0 (2026-12-07).**
Arbitrage du propriétaire (chantier 67) : **A + B = fondations obligatoires, C = signature secondaire strictement encadrée**. Le présent document est la référence contraignante des vagues 69-72+. Aucune page du site n'est modifiée dans ce chantier : il produit la direction, vérifiable, avant toute application massive.

---

## 0. Principes non négociables

1. **Bâtir sur l'identité existante, pas à côté.** La palette désert (ink `#0c0c0c`, paper, sand, taupe, olive `#71865d`, accent acid `#fcff55`), les polices Figtree + IBM Plex Mono et les rayons 4/8 px sont conservés. Le chantier 68 change la *composition*, pas l'identité chromatique.
2. **Un niveau de titre = une taille = une graisse, sur toutes les pages.** Toute exception est un bug.
3. **Une action primaire par écran.** Le bouton acid est unique sur l'écran visible ; tout autre lien d'action est secondaire (outline) ou tertiaire (texte).
4. **Anti-objectif : le design IA générique.** Pas de dégradés décoratifs, pas de cartes arrondies uniformes en grille mécanique, pas d'animations d'ornement, pas de glow. Le real estate va au contenu : données, schémas, preuves.
5. **C n'est pas un gimmick.** Les éléments « cryptographiques » (hex, trames) sont des *ornements de données* : ils véhiculent des valeurs réelles (empreintes réelles, séries réelles), jamais des motifs décoratifs abstraits. Plafond : 5 % de la surface d'un écran, opacité < 8 %, et **zéro hexagone**.

## 1. Fondation A — Rigueur mathématique

### 1.1 Échelle typographique unique (remplace 100 % des tailles actuelles)

| Rôle | Taille / interligne | Graisse | Police | Usage |
|---|---|---|---|---|
| Display | 64/68 px | 700 | Figtree | H1 home uniquement (1 par site) |
| H1 | 44/50 px | 700 | Figtree | Titre de page (1 par page) |
| H2 | 30/36 px | 600 | Figtree | Ouverture de section |
| H3 | 20/28 px | 600 | Figtree | Sous-section |
| H4 | 16/22 px | 600 | Figtree | Intitulé de composant |
| Corps | 16/26 px | 400 | Figtree | Texte courant — **jamais sous 15 px** |
| Corps S | 14/20 px | 400 | Figtree | Champs, aides, légendes (max 2 lignes) |
| Méta mono | 12/16 px | 500 | IBM Plex Mono | Libellés techniques, kicker, données (MAJUSCULES + tracking 0,08em) |
| Data mono | 14/20 px | 400 | IBM Plex Mono | Valeurs dans tableaux/blocs de données |

Corrections directes des anomalies 67 : corps 12 px → 16 px (B1/M8), H1 600 < H2 700 → H1 700 (M1), plus de H2 à 13 px (m1), plus de H3 en 4 tailles (B1). Graisses autorisées : 400, 500, 600, 700 — la 800 est réservée au Display.

### 1.2 Grille et espacements (base 8 px)

- Conteneur : 82 rem conservé ; gouttière 24 px desktop / 16 px mobile.
- Grille de 12 colonnes, largeur de texte de lecture plafonnée à **68ch** (mesure) — un paragraphe de page technique ne dépasse jamais cette largeur.
- Échelle d'espacement exhaustive (rien en dehors) : **4, 8, 16, 24, 40, 64, 96, 120 px**. Padding de section standard : **96/96 desktop, 64/64 mobile** (remplace 72/72, 0/0 ×31 et les 374/100 isolés — m4).
- Alignements : les titres, corps et tableaux d'une même colonne partagent exactement la même origine X. Toute rupture de colonne est volontaire et unique par section.

### 1.3 Couleur — usage, pas addition

La palette ne change pas ; ses *rôles* deviennent contraignants. Fond de page : ink (sombre) / paper (clair). Surfaces : band/band-2 (sombre), paper-2 (clair). Accent acid : **réservé aux actions primaires et à max 1 surlignage de données par écran**. Statuts : olive = conforme, error = non conforme, sand = information. Le texte gris `--txt-d-3` est interdit en dessous de 14 px (cause majeure des « gris illisibles » 67).

## 2. Fondation B — Quatre templates typés

Chaque type de page a sa composition propre. La « différence entre une page commerciale, une page technique, un produit et une ressource documentaire » (exigence 67) devient structurelle.

### 2.1 Template COMMERCIAL (home, solutions, services, pricing)

- **Hero 7/5** : colonne gauche 7/12 (kicker mono → H1 Display → sous-titre 20px ≤ 2 lignes → 1 CTA primaire + 1 lien secondaire), colonne droite 5/12 occupée par une **preuve interactive réelle** (terminal de scan, compte à rebours réglementaire, tableau de résultats) — jamais une image d'illustration.
- **Bande preuve** sous le hero : 3 chiffres datés en mono (ex. « 47 % des scans TLS ≥ 2048 → horizon 2030 ») sur fond band, séparés par hairlines.
- Sections : une par promesse, chacune = titre H2 + texte 16px + **une** preuve visuelle (tableau, schéma, capture). Pas de grille de cartes.
- Clôture : bande CTA pleine largeur, un seul bouton acid.
- **Règle anti-concurrence** : au premier écran, 1 CTA primaire + 1 lien secondaire maximum (contre 5 aujourd'hui — M4).

### 2.2 Template TECHNIQUE (pqc-scan, pqc/*, method, compliance)

- En-tête documentaire : kicker mono (`DOC / PQC-SCAN / V2.1`), H1, puis **ligne de méta mono** (date de révision, périmètre, temps de lecture) — remédie directement à l'absence de dates (M10) et donne au contenu le statut de ressource d'ingénierie.
- Corps en 2 colonnes : **sommaire latéral sticky** (16/12) + colonne de lecture 68ch avec ancres numérotées 01/02/03.
- Les données passent en **tableaux data mono** (en-têtes mono 12px, valeurs 14px, zébrage sand 4 %, hairline) et **blocs de code** fond ink-2, bord hairline, onglet nommé.
- Chaque section technique se termine par un encadré « Ce que ça change pour vous » (fond band-2, bord gauche olive 3px).

### 2.3 Template PRODUIT (products/*)

- **La valeur avant la liste** : hero = H1 + 3 bénéfices mesurables en ligne (mono), puis un **tableau de spécifications** (fonction × standard × valeur), puis le **schéma d'architecture SVG** (nœuds rectangulaires, traits droits, étiquettes mono — style schéma d'ingénierie).
- La grille de cartes « features » est proscrite. Une liste de modules = un tableau à lignes, pas des cartes.
- Preuve en fin : plan de déploiement en 4 étapes numérotées sur une ligne de temps horizontale.

### 2.4 Template RESSOURCE DOCUMENTAIRE (blog, newsroom, legal)

- Colonne de lecture 68ch centrée, kicker mono avec **date obligatoire** (réel `2026-12-07`, format court `07 DEC 2026`), sommaire replié, typographie de lecture (corps 16/26), notes marginales pour les références normatives (FIPS, NIST IR).
- Aucun CTA dans le flux de lecture avant la fin ; bloc auteur + articles liés en clôture.

## 3. Signature C — encadrement strict (anti-gimmick)

Trois usages autorisés, exclusivement :

1. **Kicker hash** : l'empreinte SHA-256 réelle de la page tronquée à 16 caractères, en mono 12px, opacité 40 %, sous le H1 des templates technique et ressource. C'est une *donnée* (chaque page a la sienne), pas un motif.
2. **Divider hash** : séparateur de section = ligne hairline terminée par 8 caractères hex de l'empreinte de section, mono 11px, opacité 30 %. Alternative disciplinée aux files de cartes.
3. **Trame de fond hero** : suite hexadécimale réelle (empreinte du contenu du hero) en une seule bande verticale droite, mono 12px, opacité ≤ 8 %, coupée par le pli. Interdite ailleurs, interdite sur mobile (bruit).

**Interdits explicites** : hexagones, motifs de circuit, matrices de caractères animées, binary rain, icônes « cadenas quantique », tout motif cryptographique *abstrait*. Si un élément C ne transporte pas une valeur réelle, il est supprimé.

## 4. Navigation et shell (pré-figuration du chantier 69)

- Ordre du header : **Post-Quantum · Products · Solutions · Services · Resources** — la page Services (aujourd'hui orpheline, B2) entre officiellement dans la nav.
- Mega-menu PQC restructuré : **première carte = outil gratuit** (Free TLS scan, CTA acid), puis 3 colonnes hiérarchisées *apprentissage / outils / référence* plafonnées à 4 liens (16 liens → ≤ 13, l'essentiel visible sans scroll interne). Lien « tout voir » en pied de menu.
- Mega-menus Products/Solutions : une seule profondeur, max 6 + 1 liens, en-tête descriptive d'une ligne.
- Burger mobile : panneau plein écran, listes à un seul niveau, **barre d'action basse fixe** (Scan gratuit | Contact) toujours visible — l'action utile ne doit jamais être à plus d'un geste.
- Footer rééquilibré (m5) : 4 colonnes régulières + bande signature (kicker hash du site).

## 5. Mobile — conçu, pas comprimé

- Le hero 7/5 devient **vertical** : texte, puis preuve interactive pleine largeur (le terminal de scan reste interactif, il est redimensionné, pas supprimé).
- Barre d'action basse fixe (voir 4) ; le header se réduit au logo + burger + langue.
- Tableaux data : défilement horizontal dans un conteneur à bord hairline (jamais d'écrasement de colonnes) ; la première colonne reste visible si techniquement possible.
- Les tailles baissent d'un cran maximum (H1 44→36, H2 30→24) ; le corps **reste à 16 px** — jamais sous 15.
- Les formes tactiles mesurent ≥ 44 px ; le CTA primaire est pleine largeur dans les barres d'action.

## 6. Critères d'acceptation (vérifiables, exécution vagues 69-72+)

Chaque critère est mesuré par le même outillage que l'audit 67 (scripts DOM + captures + VLM). La vague n'est validée que si tous ses critères passent.

### Bloquants du chantier 67 → critères individuels

| ID | Anomalie (67) | Critère d'acceptation | Script de vérification | Seuil | Vague |
|---|---|---|---|---|---|
| B1 | Échelle typographique fragmentée (H1 ×4 tailles, H3 ×4, corps 12 px ×27) | Une seule taille par rôle sur toutes les pages ; corpus de tailles calculées = exactement la table §1.1 | `scripts/verifie_direction_68.py` (audit DOM recalculé) | 100 % des titres et corps conformes ; 0 corps < 15 px | 68→69 (shell) puis chaque vague |
| B2 | /en/services + /fr/services orphelines | ≥ 1 lien de nav header pointe vers chaque page de premier niveau, EN et FR | `scripts/verifie_nav_68.py` (graphe des liens header vs liste de pages) | 25/25 pages EN + 25/25 FR atteignables en 1 clic | 69 |
| B3 | Submit contact sans libellé texte | Le bouton d'envoi expose un libellé texte accessible (texte réel + aria) | parcours P1 (libellé non vide + rôle + nom accessible) | libellé détectable par Playwright `get_by_role('button', name=…)` | 70 |
| B4 | 22/22 images sans alt | Toute `<img>` porte un alt descriptif non vide | audit DOM (`imgNoAlt`) | 100 % ; 0 image sans alt | 72+ (par vague, dès 69) |

### Critères de composition (nouvelles exigences 68)

| Critère | Mesure | Seuil |
|---|---|---|
| 1 CTA primaire par écran | comptage des boutons acid visibles au fold | ≤ 1 par viewport ; 0 page d'accueil à 5 CTA |
| Hiérarchie des graisses | H1 ≥ H2 en graisse calculée | 100 % des pages |
| Zéro saut de niveau | audit H1→H3 | 0 saut |
| Espacements dans l'échelle 8px | valeurs de padding de section | 100 % dans {64, 96, 120} desktop |
| Note visuelle VLM (grille 67) | même prompt, mêmes 9 critères | moyenne ≥ 8/10 sur les pages refondues (vs 6,4 avant) |
| Anti-gimmick | revue visuelle C (§3) | 0 hexagone, 0 motif abstrait, plafonds opacité respectés |
| Parité EN/FR | mêmes templates, mêmes composants | 100 % des pages miroirs |

## 7. Ce que le 68 livre (ce chantier)

1. La présente spécification (ce document) — contraignante pour 69-72+.
2. **Quatre maquettes haute-fidélité** en HTML statique (home commerciale, page technique, page produit, planche composants), desktop sombre + déclinaisons (home light, mobile 390) — compositions réelles, proportions et typographie §1 appliquées.
3. `anomalies.json` enrichi : chaque bloquant relié à son critère d'acceptation, son script et sa vague.
4. La vérification initiale : les maquettes sont notées par la même grille VLM que l'audit 67 — la cible de ≥ 8/10 est testée *avant* d'engager la refonte des vraies pages.
