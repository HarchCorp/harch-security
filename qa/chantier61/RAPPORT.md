# Chantier 61 — Rapport : dette visuelle réduite sans uniformisation

**Date** : 2026-12-06 (session 13) — **Statut** : livré, commit signé,
prod vérifiée.

## 1. L'ordre du fondateur, suivi exactement

1. **Inventaire** : 309 couleurs littérales hors tokens, 148
   distinctes → `INVENTAIRE_HEX.md` (ligne × règle × section ×
   propriété).
2. **Familles** : 8 familles fonctionnelles, décision motivée par
   famille → `FAMILLES.md`.
3. **Migration par famille** : 309 → 127 occurrences ; dark
   **pixel-identique à chaque vague (8 pages × 0 px)**.
4. **Deux thèmes + états** : suites vertes + vérifications ciblées.
5. **Media queries** : cartographie des 89, fusion des orphelines
   alignables → `MEDIA_QUERIES.md`.
6. **Résolutions intermédiaires** : 15 largeurs (home) + 4 gabarits ×
   7 largeurs = 28/28 sans débordement.
7. **Quatre preuves** : toutes au vert (ci-dessous).

## 2. La règle fondateur appliquée — et elle a mordu deux fois

« Ne pas remplacer mécaniquement : certaines couleurs sont
volontairement propres à une visualisation, un verdict ou un état
métier. »

- **Conservés par décision** : masques de fondu (#000 = valeur
  technique), ombres noires, champ aurora et glows de scène
  (visualisation identitaire), nuances de famille des explorers
  (teinte métier → tokens dédiés thémés), micro-paliers MQ.
- **La règle a intercepté ma propre dérive** : ma première passe a
  « corrigé » une bordure d'erreur historique rgba(221,20,19,.6) vers
  --danger — valeur différente. Le diff pixel l'a détectée (3 872 px
  concentrés sur .incident-box), valeur exacte rétablie. La preuve
  protège dans les deux sens.
- **Second cas** : les nuances `--a` des familles d'explorers, migrants
  « même valeur » vers --paper-2/--info/--barkhan, devenaient
  illisibles en light (nuance claire sur papier). Tokens dédiés +
  remap light, olive recalibré AA 5.04:1.

## 3. Nouvelles primitives

- `--ink-rgb` / `--ivory-rgb` : bases RGB thémées — 100 voiles
  translucides rgba(12,12,12,α)/rgba(238,233,229,α) suivent désormais
  le thème automatiquement (le header solide, la pill nav, le mega et
  le drawer sont passés papier en light sans règle supplémentaire).
- `--scan-*` (9 tokens) : états métier du scanneur PQC — dark = valeurs
  historiques, light = sémantiques 58 (AA). Signification préservée :
  vert conforme, orange vulnérable-quantique, rouge erreur.
- `--cell-dark/--cell-hover/--cell-light` : cellules fléchées boutons.

## 4. Résultat

| Métrique | Valeur |
|---|---|
| Couleurs brutes | 309 → 127 (−59 %) |
| Résidu légitime | masques 24, ombres 12, aurora, règles light-60 thémées, nuances v23 mesurées, SVG data-URI |
| Diff pixel dark | 8 pages × 0 px à CHAQUE vague |
| Media queries | 89 : 4 fusionnées vers 649.98, 5 micro-paliers conservés documentés |
| Résolutions | 28/28 sans débordement ; bascule font 15/16 exacte à 650 px |
| Suites | build 13/13, e2e 29/29, interactions 14/14, matrice 143/143, garde 0/300 |

## 5. Le seul delta visuel voulu

La fenêtre 641-649 px recevait un état hybride (drawer mobile avec
font-size desktop). La fusion vers 649.98 aligne le comportement
mobile : font 15px, hero compact, cibles tactiles. Reflow vérifié
(home 11 008 → 10 270 px de haut à 645 px), rendu mobile propre,
aucun débordement.

## 6. Chantier 62 — la suite logique

Le CSS est désormais : tokens 3 couches (58/59/60) + voiles thémés +
états métier tokenisés. Reste du non-couleur : les 89 MQ sont
cartographiées (certaines consolidations de blocs adjacents
possibles), et les 12 polices/graisses chargées pourraient être
audités (sous-ensembles). Toujours le quartet de preuves + la garde
anti-hybride, désormais + l'inventaire couleurs rejouable
(`inventaire_hex_61.py`) comme garde de non-régression du résidu.
