# Chantier 59 — Rapport : migration boutons & cartes vers les tokens sémantiques

**Date** : 2026-12-06 (session 13) — **Statut** : première famille de
composants publics migrée, zéro régression visuelle en dark (preuve au
pixel), thèmes et états validés, commit signé.

## 1. L'ordre du fondateur, suivi exactement

1. ✅ **Migrer par familles, boutons et cartes d'abord** — `.btn`
   (primary/dark/light/outline/ghost + 5 surcharges v23 cta-band),
   `.card`/`.card-link`/`.card-ico`/`.card-more`, `.dcard`, `.term-card`,
   `.badge`, `.text-link` partiel. 662+351+328+4+2 boutons et 1970+1262
   instances de cartes dans les 330 pages.
2. ✅ **Vérifier chaque famille dans les deux thèmes** — matrice de
   contraste contextuelle (37/37) + interactions (14/14) + VLM.
3. ✅ **Comparer les captures avant/après** — diff pixel 5/5 pages
   **strictement identiques** en dark (index, services, solutions,
   method, contact ; animations figées, vidéos seekées à un frame fixe).
4. ✅ **Tester les interactions et états réels** — `test_interactions_59.py` :
   hover (fond qui change), focus-visible (anneau 2px adapté au thème),
   focus-within des cartes (card-more révélé), computed styles, les deux
   thèmes.
5. ✅ **Réduire les couleurs brutes** — 14 hex bruts retirés des familles
   migrées (#0e0d0b, #211f1b des cellules → tokens), le reste
   délibérément reporté aux chantiers suivants (règle : pas de
   big-bang).
6. ✅ **Ne généraliser qu'après validation** — périmètre strictement
   boutons+cartes ; la coquille (body/header/hero) reste aux primitives.

## 2. La matrice de contraste demandée par le fondateur

Le point de vigilance (« les 50 paires démontrent que les paires
sélectionnées passent, pas toutes les combinaisons ») est traité par
`scripts/test_contrast_matrix_59.py` → `MATRICE_CONTRASTES.md` : chaque
ligne est une combinaison **réellement rendue** par le navigateur
(computed styles), extraite des pages publiques (home, services) et du
style guide, repos et hover, deux thèmes. **37/37 PASS.** La
combinaison « pages publiques + light » y est documentée avec sa cause
racine (coquille non migrée — chantier 60), mesurée, pas masquée.

## 3. Défauts trouvés par les murs qualité et corrigés

| Mur | Défaut | Correction |
|---|---|---|
| Matrice de contraste | **Flèches de boutons invisibles** après ma 1re migration (mask SVG) : glyphe 1,15:1 sur cellule | Retour à la technique data-URI historique (prouvée) : cellule = background-color (tokens), glyphe = data-URI ivoire. La matrice a vu ce que le diff pixel ne voyait pas (flèches du mega-menu fermé) |
| Raisonnement technique | Le mask CSS rogne TOUTES les couches de background — impossible de masquer le seul glyphe en gardant la cellule pleine (split-cell signature) | Technique abandonnée, documentée dans le CSS |
| Diff pixel | Frames vidéo différentes entre avant/après (pause à des temps différents) → faux positifs | `currentTime = 0.1` (frame déterministe) + pause + animations figées |
| VLM (sg light, passe 1) | Bouton « Get started » du header noir-sur-noir en light (`.btn-acid` texte figé #0c0c0c sur `--acid` remappé encre) | Surcharge coquille sg : bouton encre/papier + cellule #2a2620 ; lang-switch corrigé |
| VLM (passe intermédiaire) | Hallucination (réponse code HTML au lieu d'analyse) | Passe reprise avec prompt contraint (interdiction de générer du code) → PASS propre |
| Sonde flèche | La sonde comparait cellule/bouton au lieu de glyphe/cellule | Décode le stroke du data-URI du `::after` |

## 4. Preuves

- **Diff pixel dark** : 5/5 pages IDENTIQUES (bbox=None, 0 px > seuil 4/255)
  — la migration ne change RIEN en dark.
- **Interactions** : 14/14 PASS (repos/hover/focus, 2 thèmes).
- **Matrice contraste** : 37/37 PASS.
- **VLM** : dark PASS, light PASS (après fix header sg).
- **test_build.sh : OK** (13/13 URLs, gardes design system) — **e2e 29/29**.
- Rapports : `qa/chantier59/` (INTERACTIONS.md, MATRICE_CONTRASTES.md,
  captures avant/après).

## 5. Ce qui change pour l'utilisateur

**Rien en dark** (preuve au pixel). Le light n'est pas encore activable
sur les pages publiques (aucun toggle ne le pose) ; il est validé sur
le style guide, qui devient la référence vivante de la migration.

## 6. Chantier 60 — la suite logique

Migrer la **coquille** (body, header/nav, footer, hero copy) vers les
tokens sémantiques : c'est la condition pour rendre la combinaison
« pages publiques + light » supportée (matrice 59 §cause racine). Puis
les sections alternées, le cta-band, les formulaires — toujours par
familles, avec le même trio de preuves (diff pixel / interactions /
matrice).
