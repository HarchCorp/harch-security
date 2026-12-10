# 91A-A — TROIS DIRECTIONS ARTISTIQUES ORIGINALES

> Chantier 91A · Prototype A/B/C. Le fondateur a rejeté : jaune acide dominant, esthétique cyber sombre générique, boutons surdimensionnés, fonds vidéo noirs, petits modules isolés dans de grands vides, grilles de cartes répétitives, composants SaaS arrondis, gradients et glows, imagerie mal intégrée — et la formule « deux encres + un acide » du chantier 90. Les trois directions ci-dessous sont volontairement distinctes l'une de l'autre : chacune a sa palette, son appariement typographique, sa composition, sa métaphore. Palantir est la référence de RIGUEUR (mesures du chantier 90), jamais d'identité.

## Les trois partis

| | A — LEDGER | B — INSTRUMENT | C — ATHENAEUM |
|---|---|---|---|
| **Métaphore** | Le journal technique imprimé | La salle d'instruments / console d'observatoire | La salle de lecture / bibliothèque d'ingénierie |
| **Affectation** | Corporate (home, hubs) | Produit (M1–M5) | Connaissance (/learn, docs) |
| **Fond** | Papier ivoire `#F6F2E9` | Nuit bleutée `#0B0E15` | Vert bouteille `#0F251C` |
| **Encre primaire** | `#1C1913` — 15.69:1 | `#EAE5D7` — 15.34:1 | `#F0EAD8` — 13.42:1 |
| **Encre corps** | `#433E33` — 9.51:1 | `#ADA799` — 8.06:1 | `#BFB9A6` — 8.22:1 |
| **Méta mono** | `#6B6557` — 5.19:1 | `#85806F` — 4.89:1 | `#95907D` — 5.04:1 |
| **Accent unique** | Oxyde `#963A1E` (rouille du désert — le territoire Harch sans l'acide) — 6.44:1 | Laiton `#C29A55` (repères de modules, états actifs) — 7.40:1 | Dorure `#C4A25C` (tampons de figures, TOC active) — 6.66:1 |
| **Display** | Fraunces (opsize) | Space Grotesk | Newsreader (lecture serif) |
| **Corps / UI** | Archivo | Space Grotesk | Archivo (UI) + Newsreader (lecture 17px) |
| **Mono** | IBM Plex Mono | IBM Plex Mono | IBM Plex Mono |
| **Séparateur** | Filet 1px, jamais de carte | Filet 1px + panneaux, zéro glow | Filet 1px + figures tamponnées |
| **Couleur déléguée** | — | états sémantiques (ok/warn/bad) uniquement dans les verdicts de données | — |

Les contrastes sont **mesurés au build** (`contrast_91a.py`, 12/12 PASS, tokens lus du CSS livré — jamais recopiés) : les trois directions tiennent la même discipline que la référence mesurée du chantier 90 (16.18:1 bichromie), sans la copier.

## A — LEDGER : le parti

**La thèse** : Harch parle comme une publication d'ingénierie — « Cryptography has a deadline. » L'identité est celle d'un journal technique : papier ivoire, encre, un seul geste d'accent oxyde, filets d'imprimerie, sections numérotées 01/02/03, colophon avec les sha256 épinglés. La une est éditoriale : kicker, titre Fraunces 96px, chapeau, colonne « édition » à droite avec le calendrier public.

- **Typo** : Fraunces (display 96px, ls −2.5 %) + Archivo (corps 16px/1.5) + IBM Plex Mono (méta 10px caps +13 %). Hiérarchie par échelle et vide, jamais par gras décoratif.
- **Composition** : hero asymétrique 8/4 avec filet vertical ; bande « chaîne » 5 phases ; bande de faits réels (6 chiffres lus des artefacts) ; index à filets pleine largeur ; le territoire en 3 colonnes compactes ; colophon de preuve ; footer-carte 6 colonnes.
- **Interactions** : accordéons d'index (3 actes des solutions, 5 étapes des menaces sectorielles, steppers des services) — le contenu réel se déplie dans la page, zéro navigation morte.
- **Pourquoi c'est Harch** : le désert est là en oxyde de rouille, pas en jaune fluo ; la preuve est là en colophon sha256, pas en badge.

## B — INSTRUMENT : le parti

**La thèse** : la plateforme produit est une console d'instruments — « The migration is a system, not a calendar. » Nuit bleutée profonde (pas le noir cyber générique), encre crème, laiton réservé aux repères de modules et aux états actifs, états sémantiques (ok/warn/bad) exclusivement dans les verdicts de données. Zéro gradient, zéro glow, zéro icône bouclier.

- **Typo** : Space Grotesk (display 72px ls −2.5 %, corps 15px) + IBM Plex Mono (télémétrie, tables, readouts).
- **Composition** : bande de télémétrie (les 5 ids d'artefacts réels, en permanence visibles) ; hero console avec panneau « engagement record » (6 chiffres réels + les 5 épingles sha256) ; grille des 6 instruments ; figures de propagation SVG aux dimensions réelles ; pages modules avec rail sticky M1–M5, raccourcis clavier 1–6, chips de filtrage, tables mono, fiches d'actif pré-sélectionnées.
- **Données** : M1 parcourt les 87 actifs réels de l'assessment épinglé (28 quantum-exposed…), M2 les 173 chemins réels, M3 les 6 versions de store du cas fondateur ec-null, M4 les 37 lots + 5 vérifications, M5 la charte et les deux verdicts verbatim (jamais simulé — l'outil réel est pointé).
- **Pourquoi c'est Harch** : les instruments sont réels et se lisent comme des instruments — l'esthétique vient de la donnée, pas d'un skin.

## C — ATHENAEUM : le parti

**La thèse** : le centre de connaissance est une salle de lecture — « The post-quantum library. » Vert bouteille profond, parchemin, dorure ancienne réservée (TOC active, tampons de figures). Registre documentaire : chapitres numérotés en romains, trois volets (arbre réel du centre PQC à gauche, corps Newsreader au centre, TOC active à droite), bouton « Copy spec », sources citées en deux colonnes, lettrines, marginalia.

- **Typo** : Newsreader (lecture 17px/1.66, titres 46px, italiques de chapeau) + Archivo (UI) + IBM Plex Mono (citations, spécifications, sha256).
- **Composition** : chapitre (vol., titre, standfirst, ⌘K) ; onglets Understand/Build (D2) ; index des 12 chapitres réels à filets ; page recherche dédiée (champ 30px, résultats groupés en direct, surlignage) ; glossaire 50 termes filtrables ; page architecture à 3 figures numérotées (CBOM, chaîne, exposition — chiffres réels) ; article en lecture instrumentée avec TOC scrollspy.
- **Pourquoi c'est Harch** : la connaissance PQC mérite un cadre de publication sérieuse — pas un template de docs SaaS.

## Ce que les trois refusent (le brief, exécutable)

- Pas d'acide nulle part — l'accent de chaque direction est mesuré ≥ 4.5:1 et réservé aux marqueurs.
- Pas de composant arrondi SaaS : rayons 0 partout, le filet 1px est l'unique frontière (leçon B4 du chantier 90).
- Pas de gradient, pas de glow, pas d'ombre portée douce.
- Boutons 3 niveaux (E1) : plein / filet 1px / souligné-flèche — hauteur 40px maximale.
- Le média est la donnée : les figures SVG portent des chiffres réels, il n'y a aucune image décorative.
- EN/FR natif, autoporteur : zéro CDN (fontes auto-hébergées woff2), ouverture locale directe.

## Statut

Trois systèmes distincts, contrastes vérifiés 12/12, responsive 0 débordement (21 pages × 4 viewports), interactions fonctionnelles. Livrés comme prototypes navigables dans `prototypes/chantier-91a/dist/`. La recommandation et la porte de décision : `91A-D-DECISION-GATE.md`.
