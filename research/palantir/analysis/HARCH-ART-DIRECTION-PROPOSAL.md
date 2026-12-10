# HARCH-ART-DIRECTION-PROPOSAL — Direction artistique originale Harch, informée par la reconnaissance Palantir

> Chantier 90 · WALL 4. Ce document définit la direction visuelle **originale** de la refonte de harchsecurity.tech. Elle retient de Palantir la **discipline** (mesurée dans `color/`, `typography/`, `layout/`, `motion/`, `media/`) et de Harch son **territoire** (palettes ink/paper/acid, ambient footage désertique, terminal de scan, registre d'empreintes). Harch n'adopte ni le blanc pur, ni la bichromie Palantir, ni ses fontes : il adopte le standard de rigueur.

## 1 — Le parti : « Instrument de précision, voix de laboratoire »

Palantir prouve qu'un site institutionnel peut être **dominé par la typographie et le filet** : bichromie invariante 16.18:1 [MES], graisse 400 jusqu'au 100px [MES], filet 1px comme unique séparateur [OBS], trois classes de profondeur documentaire [MES docH]. La leçon n'est pas « devenir blanc » : c'est **une discipline totale appliquée à UNE identité propre**. Harch a déjà cette identité (le crépuscule désertique, l'acide verdict, l'empreinte) — il lui manquait la discipline. C'est ce que cette direction apporte.

## 2 — Couleur — discipline « 2 encres + 1 accent », par thème

| Rôle | Dark (défaut) | Paper (light) | Règle |
|---|---|---|---|
| Fond | `--ink #0c0c0c` | `--paper #f2efe9` | Un seul fond par thème, invariant sur TOUTES les pages (leçon 38/38 [MES]) |
| Encre primaire (titres) | `--accent #f3f1ec` | `--accent-ink #141311` | Contraste cible ≥ 14:1 (vérifié au build) |
| Encre secondaire (corps) | `--ink-2 #c9c6bf` | `--ink-2 #3d3a33` | ≥ 9:1 |
| Encre tertiaire (méta) | `--ink-3 #8f8b82` | `--ink-3 #6b665c` | Réservée micro-capitales 10px |
| Accent unique | `--acid #fcff55` | même | **Réservé** : actions-outils (Scan, Replay), verdicts, états actifs. Jamais décoratif, jamais gradient |
| Hairline | `--hairline` α 14 % | α 12 % | Le seul séparateur (B4 matrice) |

Interdits : gradients décoratifs, ombres portées soft SaaS, multi-fonds par page, accents concurrents. La couleur « éditoriale » n'existe que dans les médias (footage, viz de données) — comme chez Palantir où la couleur n'apparaît que dans les médias [VLM].

## 3 — Typographie — pairing « 2 voix », échelle non linéaire

Palantir utilise deux fontes de marque (No.1 texte, No.2 display [MES]). Harch adopte le **schéma**, pas les fontes (interdit) : une grotesque de texte et une display distinctive, les deux librement utilisables (ex. candidats open-source : *Inter Tight* texte / *Space Grotesk* display — choix final au fondateur ; fallback `system-ui` identique [MES pattern]).

**Échelle cible (desktop ; mobile −25 %)** — calquée sur la logique mesurée (échelle + vide, graisse 400) :

| Niveau | Taille | Graisse | Letter-spacing | Usage |
|---|---|---|---|---|
| Display | 96–100px | 400 | −2 % à −5 % | Hero, lettres, campagne (1 par page) |
| H1 monumental | 34–46px | 400 | −1 px | Titres de page |
| H2 | 20–24px | 400 | −0.4 px | Sections |
| Corps | 16px | 400 | normal | Line-height 1.42 (≈ ratio 10/7 mesuré chez Palantir) |
| Micro-capitales | 10px | 400 | +8 % | Métadonnées : standards, sha256, dates, labels modules (`FIPS 204 · MLD-DSA`) |

Règles : jamais de gras décoratif (max 500 pour états actifs) ; la hiérarchie se fait par **échelle et vide** [MES] ; les micro-capitales remplacent les badges/bold dans les métadonnées [MES pattern No.2].

## 4 — Layout & géométrie

- **Index à filets** (B4) : hubs = lignes pleine largeur (titre + métas + flèche ↗), zéro carte ; hover = inversion encre.
- **Pages modules narratives** (C1) : asymétrie éditoriale 7/5, profondeur 9–11 écrans avec sommaire scrollspy (existant 88 conservé).
- **Hubs ≤ 3 écrans** de profondeur (leçon docH [MES]) ; pages standard ≤ 6.
- **Hero au-dessus du pli** : une seule promesse + un CTA solide + un lien souligné ↗ (E1 : 3 niveaux de CTA seulement).
- **Docs 3 volets** (D1) : sidebar + contenu max ~72ch + TOC droite active + « Copy spec ».
- **Mobile** : barre d'actions flottante (Get started / Scan), nav drawer plein écran, hero mono-colonne, tableaux → lignes filets.

## 5 — Médias — le territoire, sous discipline

- Footage ambient (dusk/terra/void existants) : conservés, MAIS avec bouton pause labellisé (E3, a11y prouvable — pattern Palantir INT-022), poster systématique, désaturation calme ; reduced-motion → poster figé.
- Photographie : désaturée sévère (leçon VLM : Palantir « presque N&B »), jamais en carte, toujours en bande pleine largeur.
- Diagrammes techniques : SVG custom à encres du thème (viz87/viz88 existants), labels micro-capitales.
- Vidéo produit : uniquement pour démonstrations d'instruments (scan M5 en direct) — sinon la typographie est le visuel (B6).

## 6 — Motion — sobriété prouvable

Constat de base : captures statiques → aucun timing Palantir n'est mesurable ; tout ce qui suit est **proposition Harch**, étiquetée comme telle (honnêteté du chantier).

| Interaction | Proposition Harch | Standard |
|---|---|---|
| Overlay Menu | Fondu + glissement vertical léger des colonnes (stagger 30 ms) | 240 ms, easing standard d'éditeur |
| Index à filets hover | Inversion encre instantanée (couleur, pas mouvement) | 0–80 ms |
| Accordion sidebar docs | Hauteur animée | 160 ms |
| Carrousel | **Abandonné** (fragile — défaut Palantir PS-057 constaté) | — |
| Vedette preuve | Rotation douce des artefacts du registre /proof | 6 s, pause au hover, respect reduced-motion |
| Terminal M5 | Sortie ligne-à-ligne (existant) conservée | respect reduced-motion |

Règle générale : tout mouvement non fonctionnel supprimé ; `prefers-reduced-motion` = arrêt complet (poster/états finaux).

## 7 — Registre documentation & « Learn »

- 3 volets + TOC scrollspy + « Copy spec » (Markdown des fiches standards/CBOM) — D1/D2 de la matrice.
- Thèmes : Dark / Paper / Contraste élevé (3, pas 7).
- ⌘K visible sur le hub Learn ; résultats groupés Glossaire/Modules/Standards.
- EN/FR : switcher de première classe, subtrees existants.

## 8 — Le « différenciateur Harch » que Palantir n'a pas

Le **registre d'empreintes /proof** : exposé en vedette de l'overlay Menu (dernier sha256 + compteur), en footer, en signature de chaque page module. C'est l'anti-«Screenshot marketing» : le site se prouve en continu. Palantir vend la promesse d'un système ; Harch publie les empreintes du sien.

## 9 — Gate de validation avant implémentation

1. Contraste : script batteries existant (chantier 85) étendu à tous les couples cibles (≥ 14:1 titres, ≥ 9:1 corps, ≥ 7:1 méta).
2. Typo : rendu des 2 fontes candidates sur 6 gabarits (hero, index, module, docs, letter, mobile) avant verrouillage.
3. VLM : boucle d'analyse des maquettes (protocole 87/88) sur les 6 gabarits × 2 thèmes × 2 langues avant tout build.
4. Décision fondateur sur : pairing typographique, page campagne « countdown », création de /letters/.

## 10 — Statut

Proposition soumise à la décision (gate Chantier 90). Implémentation = phase séparée. Références complètes : `HARCH-DESIGN-TRANSLATION-MATRIX.md` (24 patterns priorisés) et `HARCH-NEW-INFORMATION-ARCHITECTURE.md` (carte cible).
