# CHANTIER 91A — RAPPORT FINAL
## Harch Visual Experience Prototyping — les trois prototypes livrés

**Date** : 2026-12-10 · **Repo** : HarchCorp/harch-security · **Statut** : trois prototypes complets, navigables, vérifiés — porte de décision fondateur atteinte · **Production** : non touchée (pas un octet du site public modifié, comme exigé)

---

## 1 — Mission exécutée

Le fondateur a refusé le feu vert direct au chantier 91 et imposé une étape intermédiaire : transformer la recherche du chantier 90 en **trois prototypes visuels très aboutis, réellement navigables**, avec le vrai contenu Harch, avant tout engagement de la reconstruction des 330+ pages. Le prompt exigeait : contester la direction artistique proposée (l'acide rejeté), explorer au moins trois directions **genuinely distinct**, les trois périmètres A/B/C complets, EN/FR, responsive, interactions fonctionnelles, comparaison avant/après avec la production, et une porte de décision qui **défie** les prototypes au lieu de les approuver automatiquement.

## 2 — Ce qui est livré

| Livrable | Contenu |
|---|---|
| **Prototypes navigables** | `prototypes/chantier-91a/dist/` — 36 pages HTML EN/FR (A 10 + B 12 + C 14), zéro CDN, fontes auto-hébergées (22 woff2, 5 familles), portique `index.html` |
| **Direction A — LEDGER** (Corporate) | journal technique : papier ivoire, encre, oxyde, Fraunces/Archivo/PlexMono — une, plateforme, solutions (8 × 3 actes), industries (9 × 5 étapes), services (10 × steppers) |
| **Direction B — INSTRUMENT** (Product) | salle d'instruments : nuit bleutée, crème, laiton, SpaceGrotesk/PlexMono — plateforme + M1–M5 **sur les artefacts réels** (87 actifs filtrables, 173 chemins, cas fondateur 6 versions, 37 lots + 5 vérifications, M5 charte verbatim) |
| **Direction C — ATHENAEUM** (Knowledge) | salle de lecture : vert bouteille, parchemin, dorure, Newsreader/Archivo/PlexMono — hub /learn 2 onglets, standards 3 volets + Copy spec, timeline, article instrumenté, /search dédiée (75 entrées, groupée en direct), glossaire 50 termes filtrable, 3 figures numérotées |
| **Spécifications** | `docs/CHANTIER-91A/91A-A-DIRECTION-SPECIFICATIONS.md` — les trois systèmes, tokens, contrastes mesurés |
| **Implémentation** | `docs/CHANTIER-91A/91A-B-IMPLEMENTATION.md` — arborescence, intégrité des données (sha256 revérifiés au build), interactions, reproduction |
| **Évaluation visuelle** | `docs/CHANTIER-91A/91A-C-VISUAL-COMPARISON-REPORT.md` — 3 rondes VLM d'attaque, défauts trouvés/corrigés, variance documentée |
| **Porte de décision** | `docs/CHANTIER-91A/91A-D-DECISION-GATE.md` — les trois directions l'une contre l'autre, recommandation, parcours d'inspection, options |
| **Captures** | `prototypes/chantier-91a/shots/` — 55 captures déterministes (desktop 1440/tablette 768/mobile 390/pleines pages/états d'interaction) + 9 captures production « avant » + CONTACT-SHEET.html navigable + COMPARISON-BOARDS.html (12 paires avant/après) |
| **Batteries** | contrastes 12/12 PASS (tokens lus du CSS livré) · responsive 21 pages × 4 viewports 0 débordement · pins sha256 des 5 artefacts revérifiés à chaque build |

## 3 — Comment le brief a été honoré, point par point

1. **« Load the research — inspect, don't assume »** : le chantier 90 relu intégralement (rapport, matrice 24 patterns, IA, art direction, système visuel, typo, catalogue interactions/composants, responsive, motion) + l'implémentation existante (build_site, site_data_*, build_modules, artefacts épinglés, scan). Les prototypes importent ces données — ils n'inventent rien.
2. **« Challenge the proposed art direction »** : la formule « 2 encres + 1 acide » du chantier 90 est **abandonnée**. L'acide est absent des trois directions. Trois palettes complètes et originales (ivoire/oxyde, nuit/laiton, bouteille/dorure), trois appariements typographiques, trois compositions — toutes mesurées (12/12 contrastes, dont des titres à 13.4–15.7:1, tenailles comparables à la référence Palantir mesurée 16.18:1).
3. **« Three complete prototypes »** : les trois périmètres du prompt sont couverts page par page (§2), navigables, avec le contenu réel du dépôt.
4. **« Quality of implementation »** : navigables (liens internes, EN/FR switch) · système cohérent par prototype (anatomie commune base.css + tokens par direction) · responsive (0 débordement batterie) · interactions fonctionnelles testées au DOM (overlay, accordéons, onglets, filtres 28/87, recherche 75 entrées, glossaire, Copy spec, ⌘K, clavier 1–6) · densité réaliste · diagrammes SVG aux chiffres réels · EN et FR.
5. **« Visual comparison »** : 55 captures, planches avant/après contre la production, contact sheet, rapport d'évaluation en 3 rondes avec correction à la racine des défauts réels (grille C cassée par une règle parasite, tables B écrasées, coupures C au milieu des mots, contrastes méta, +/− des accordéons, zones mortes de l'overlay).
6. **« Decision gate »** : la reconstruction des 330+ pages n'est PAS engagée ; la recommandation (B+C pour le cœur, A pour le corporate, invariants structurels du chantier 90 déjà implémentés) et les 4 options sont dans la porte de décision ; **aucun déploiement production**.

## 4 — Les vrais chiffres du chantier

36 pages générées · 3 directions · 5 familles de fontes auto-hébergées · 3 951 lignes de code (build + css + js) · 55 captures vérifiées non-blanches · 17 rendus × 3 rondes d'évaluation VLM · 12/12 couples de contraste PASS · 0 débordement sur 84 vérifications responsive · 5 artefacts sha256 revérifiés à CHAQUE build · 0 octet de la production modifié.

## 5 — Limites honnêtement déclarées

- **Échantillonnage** : les prototypes couvrent les périmètres A/B/C du prompt (18 gabarits uniques × 2 langues), pas les 330+ pages du site — la couverture exhaustive est l'objet du chantier 91, après décision.
- **Liens sortants** : les contenus non construits pointent vers la production (marqués ↗) — les prototypes sont autoporteurs pour leur périmètre.
- **Variance VLM** : les verdicts fluctuent d'une ronde à l'autre sur des rendus identiques (documenté dans le rapport d'évaluation) — les défauts structurels, eux, ont été vérifiés au DOM et corrigés à la racine.
- **Motion** : timings proposés, non mesurables en captures statiques (même limite déclarée au chantier 90).
- **M2** : fiches de chemin détaillées pour 8 chemins représentatifs ; les 173 lignes sont toutes affichées, le reste vit dans l'artefact.

## 6 — La décision attendue du fondateur

Ouvrir `prototypes/chantier-91a/dist/index.html` (ou servir `dist/`), naviguer les trois expériences (le parcours suggéré est dans la porte de décision), puis trancher : direction ou combinaison (options 1–4), fontes de marque, transposition éventuelle de A en nuit. **La production reste intacte tant que la direction n'est pas explicitement acceptée.** Le chantier 91 (implémentation) se scopera après la décision.
