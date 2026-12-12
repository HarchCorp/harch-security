# Chantier 113 — Wave C : le parcours commercial principal (Tier 3 cœur)

> **Verdict : PASS — gel de la Wave C.** Décision structurante confirmée par
> la revue VLM : **les pages Tier 3 ne demandent pas de photographie** — « le
> langage de la marque (registry, monochrome, artefacts typographiques)
> exige des diagrammes techniques cohérents ». Aucune campagne photo
> indiscriminée — exactement ce que le chantier 113 interdit.

## Trois défauts réels identifiés sur le parcours commercial, trois réparations

| Page | Défaut (VLM, avant) | Réparation (113, après) | Verdict |
|---|---|---|---|
| /solutions/zero-trust-transformation | « la plus plate des trois — aucun artefact visuel entre le hero et les listes » | **Diagramme original « The shift, drawn »** : périmètre implicite (frontière en tirets, nœuds crus) → flèche → accès explicite vérifié (micro-frontières par ressource, portillons « verify » acides) | PASS desktop/mobile/FR |
| /services/mdr | « gros blanc entre le statut et l'intro — le rythme s'effondre » | **Diagramme original « The line, 24/7 »** : 4 stations (télémétrie → détection → investigation → action) sur un axe pointillé, boucle de retour acide ; **variante mobile = liste verticale lisible** (le SVG 760 tomberait à ~4,9 px de texte à 390 px — même convention que chain-m) | PASS desktop/mobile |
| /products/* (45 pages) | « le grand ovale vide en bas à gauche ressemble à un slot d'image non livré » | **Plaque de base isométrique gravée** : grille iso discrète dans le losange « HARCH PROGRAM » de signature_section — le socle devient un plan technique délibéré, pas un vide | PASS |

## Pourquoi pas de photographies ici

Directive 113 §3 : « a strong technical diagram can be substantially better
than a generic stock photograph ». La revue VLM des trois familles
(products/solutions/services) le confirme : une photo de SOC contredirait
la promesse MDR « sans construire un SOC », une photo de périmètre rendrait
le zero trust plus abstrait, pas moins. Les pages produit gardent leur
plaque isométrique + leur chaîne ; les pages conversion (pqc-scan, proof,
pricing, contact, demo, get-started) restent typographiques — choix assumé
revu PASS en Wave B.

## Contrôles

- 0 erreur console sur toutes les captures (desktop + mobile, EN + FR).
- VLM : 3 diagrammes PASS, 3 re-vérifications PASS après correctifs
  (libellés mobiles → liste verticale ; wording FR « réputé fiable » /
  « accès explicite et vérifié » ; franglais « acte by acte » corrigé).
- Correctif transversal Wave B (text-anchor:middle) bénéficie à toutes
  les chaînes SVG.
- test_build.sh : **OK** (358 · 178/178 · sitemap 354-0 · 13/13).

## Reste en attente (enregistré pour les vagues suivantes)

- Wave D (secondaire commercial) : 38 pages produits profondes, 7 autres
  solutions, 10 autres services — aucune n'a de défaut bloquant
  identifié ; enrichissement diagrammatique à la demande, pas de photo.
- Wave E/F : articles, glossaire (système de couvertures par catégorie
  assumé), légal — fonctionnels, professionnels, pas d'investissement
  visuel supplémentaire requis par la hiérarchie de priorité.
