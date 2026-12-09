# 91A-B — IMPLEMENTATION DES TROIS PROTOTYPES

> Chantier 91A · `prototypes/chantier-91a/`. Trois expériences complètes, navigables, EN/FR, sur le contenu réel du dépôt. Zéro production touchée : les prototypes vivent dans leur propre arborescence, le site en production n'est pas modifié d'un octet.

## 1 — Arborescence livrée

```
prototypes/chantier-91a/
  build_91a.py            # orchestrateur (a|b|c|all) + portique dist/index.html
  proto_lib.py             # bibliothèque partagée : chargement des données réelles + chrome (A1/A2/A4/A5/A6)
  pages_a.py               # Prototype A — 10 pages (5 × EN/FR)
  pages_b.py               # Prototype B — 12 pages (6 × EN/FR)
  pages_c.py               # Prototype C — 14 pages (7 × EN/FR)
  contrast_91a.py          # batterie de contrastes WCAG (tokens lus du CSS livré)
  campaign_91a.sh          # campagne de captures déterministe (prototypes + production)
  vlm_91a.py               # boucle VLM d'évaluation qui DÉFIE les rendus
  boards_91a.py            # contact sheet + planches comparatives avant/après
  assets/
    css/base.css           # anatomie structurelle commune (chrome, overlay, footer, index, boutons, a11y)
    css/ledger.css         # direction A
    css/instrument.css     # direction B
    css/athenaeum.css      # direction C
    js/prototype.js        # interactions (vanilla, zéro dépendance)
    fonts/*.woff2          # 22 fichiers auto-hébergés (5 familles, latin + latin-ext)
  dist/
    index.html             # portique : les trois directions, une décision
    a/{en,fr}/…            # 10 pages
    b/{en,fr}/…            # 12 pages
    c/{en,fr}/…            # 14 pages
  shots/                   # 55 captures + CONTACT-SHEET.html + COMPARISON-BOARDS.html + vlm/
  contrast_91a.json        # résultats de la batterie (12/12 PASS)
```

**36 pages HTML générées**, zéro dépendance externe (fontes, CSS, JS tout auto-hébergé), chemins relatifs — ouverture par `file://` ou n'importe quel serveur statique.

## 2 — Intégrité des données (la règle absolue)

Les prototypes n'inventent RIEN. Tout chiffre affiché est lu au build :

- **Artefacts épinglés** : `proto_lib.load_artifact()` relit les 5 artefacts du labo (cbom, assessment, migration, orchestration, ecnull) et **vérifie le sha256 + la taille d'octet contre les pins contractuels du chantier 83** — un écart d'octet refuse le build (même mur que `build_modules.py`).
- **Modules de données du dépôt importés** : `site_data_solutions` (8 solutions, 9 industries), `site_data_services` (10 services), `site_data_f88` (3 actes par solution, 5 étapes de menace par secteur, phases par service), `site_data_glossary` (50 termes), `site_data_pqc` (12 chapitres + hub + sources), `site_data_sections` (8 billets réels).
- **Faits affichés réels** : 87 actifs (28 quantum-exposed / 14 quantum-safe / 2 resistant-present / 5 legacy-deprecated / 34 not-assessable / 4 unclassified), 173 chemins, 37 lots, 18 impacts, 27 inconnus, 69 contraintes, 5 vérifications vertes, 6 versions de store du cas fondateur — tous lus des artefacts, affichés avec leurs ids et leurs sha256.
- **M5 jamais simulé** : la page porte la charte réelle et les deux verdicts verbatim, et pointe vers l'outil vivant en production — le prototype ne simule aucune exécution.

## 3 — Pages livrées par prototype

| Prototype | Pages (×2 langues) |
|---|---|
| **A — Corporate (LEDGER)** | `index` (la une : hero éditorial, chaîne 5 phases, faits réels, plateforme, territoire 3 colonnes, preuve/colophon) · `platform` (index à filets M1–M5 + API, figure de chaîne, registre d'engagement sha256) · `solutions` (8 × 3 actes dépliables) · `industries` (9 × chaînes de menace 5 étapes dépliables) · `services` (10 × steppers dépliables) |
| **B — Product (INSTRUMENT)** | `index` (télémétrie, hero console + registre, grille 6 instruments, figure de propagation) · `m1` (87 actifs filtrables par classe, fiche pré-sélectionnée) · `m2` (173 chemins filtrables + contraintes citées) · `m3` (cas fondateur : 6 étapes dépliables, deux chaînes) · `m4` (37 lots, 5 vérifications, ordonnancement) · `m5` (charte + verdicts verbatim + porte vers l'outil réel) |
| **C — Knowledge (ATHENAEUM)** | `index` (hub /learn : chapitre, onglets Understand/Build, index 12 chapitres, glossaire, lettres) · `standards` (docs 3 volets, TOC scrollspy, Copy spec, sources) · `timeline` (calendrier réel + figure datée) · `article` (bilan IR 8547 réel, lecture instrumentée) · `search` (recherche dédiée, 75 entrées indexées, groupée en direct) · `glossary` (50 termes, filtre instantané) · `architecture` (3 figures numérotées aux chiffres réels) |

## 4 — Chrome global, appliqué aux trois (les patterns P1 du chantier 90)

- **A1** header au repos à 3 contrôles : Get started · Search · Menu (+ switch EN/FR) — la barre de menu disparaît au repos.
- **A2** l'overlay plein écran « The Chain » : items display par direction, sous-liste Platform M1–M5 ouverte par défaut, vedette « Proof, live » (les 5 sha256 épinglés), quick links, **barre de gouvernance en pied** (preuve + advisory + langues), ESC, aria-expanded, entrée en cascade (reduced-motion respecté).
- **A4** le footer-carte : 6 colonnes réelles (Platform M1–M5+API / Solutions / Industries / Services / Learn / Company), liens internes là où la page existe, ↗ vers la production ailleurs.
- **A5** bandeau advisory détachable : NIST IR 8547 (final, oct. 2026), dépréciation 2030 / interdiction 2035 — fermable, mémorisé (localStorage).
- **A6** barre d'actions mobile (Get started · Scan) avec safe-area.
- **E1** nomenclature CTA 3 niveaux ; **B4** index à filets pleine largeur ; **D1/D2** docs 3 volets + onglets ; **A3** recherche dédiée (prototype C) ; **B2** appariements à deux fontes + mono ; **B3** graisse 400 par défaut partout.

## 5 — Interactions fonctionnelles (testées au DOM)

Overlay ouverture/fermeture (ESC, aria-expanded) — accordéons d'index — onglets Understand/Build (clavier ←/→) — filtrage M1 par classe d'exposition (28/87 au clic quantum-exposed — comptes exacts) — recherche d'id dans les tables — sélection de fiche (pré-sélection de la première ligne) — recherche dédiée groupée en direct avec surlignage (75 entrées) — filtre glossaire instantané — Copy spec (presse-papiers) — ⌘K — raccourcis clavier 1–6 sur le rail modules — bandeau advisory mémorisé.

## 6 — Vérifications exécutées

- **Contrastes** : `contrast_91a.py` — 12/12 PASS (tokens lus du CSS livré, jamais recopiés).
- **Responsive** : batterie 21 pages × 4 viewports (1440×1000, 1280×800, 768×1024, 390×844) — **0 débordement**.
- **Captures** : `campaign_91a.sh` — 55 captures déterministes (desktop/tablette/mobile/pleine-page/états d'interaction/production « avant »), cache-bustées, vérifiées non-blanches.
- **Boucle VLM** : `vlm_91a.py` — 17 rendus clés évalués en boucle qui DÉFIE (verdicts JSON) — voir `91A-C-VISUAL-COMPARISON-REPORT.md`.

## 7 — Reproduction

```bash
cd prototypes/chantier-91a
python3 build_91a.py all        # régénère dist/ (les pins sont revérifiés)
python3 contrast_91a.py         # batterie de contrastes (12/12 attendu)
python3 -m http.server 8765 --directory dist
bash campaign_91a.sh            # la campagne complète (prototypes + production)
python3 vlm_91a.py all           # la boucle d'évaluation VLM
python3 boards_91a.py           # contact sheet + planches comparatives
```

## 8 — Limites honnêtes

- Les pages du prototype pointent vers la production (harchsecurity.tech) pour les contenus non construits dans le périmètre — le fléchage est systématiquement marqué ↗.
- La table M2 n'expose les fiches de chemin détaillées que pour 8 chemins représentatifs (les 173 lignes sont toutes affichées) — le reste vit dans l'artefat.
- Les timings de mouvement sont des propositions (captures statiques — même limite déclarée au chantier 90).
- Les verdicts VLM varient d'une exécution à l'autre sur les mêmes rendus — la lecture détaillée est dans le rapport d'évaluation.
