# BRIEF-84 — Website Implementation

> Verdict fondateur codifié avant exécution (session 32, 2026-12-09). Ce brief est
> la spécification contraignante du chantier 84. Tout écart est documenté dans le
> RAPPORT-84 avec sa raison.

## 1. Décision stratégique (verbatim fondateur)

> « Mon verdict : lance le 84. Le 83 a suffisamment préparé le terrain. Ne demande
> pas à l'agent de refaire une phase de recherche et de conception complète :
> donne-lui les livrables v25 comme références contractuelles et demande-lui de
> construire. »
> « Le 84 doit transformer le site existant en une expérience complète. »
> « Je ne veux pas d'une simple application des tokens CSS. »

Références contractuelles : `docs/design-system-v25-parcours.md` (master),
`docs/design/v25-tokens.css` (81 tokens), `v25-pages.json` (23 pages clés),
`v25-motion.md`, `v25-modules.md`, `v25-modules-manifest.json` (empreintes
sha256 des 4 artefacts harch-tsf — vérifiées conformes avant exécution).

## 2. Périmètre du 84 (implémentation, cinq fronts)

| Front | Travail attendu |
|---|---|
| 01 Homepage | Hero, storytelling, transitions, sections éditoriales, démonstrations, parcours commerciaux |
| 02 Navigation | Navbar desktop, mega menus, drawer mobile, transitions, états actifs, accessibilité, interactions réelles |
| 03 Modules M1–M5 | CBOM Explorer, Path Walker, Governed Approval Flow, Sequencer, scanner LIVE |
| 04 Motion design | Animations, transitions, micro-interactions, scroll choreography, mouvements cohérents |
| 05 Pages & responsive | Les 23 pages spécifiées v25, leurs parcours, leurs CTA, leurs déclinaisons mobiles |

## 3. Les cinq exigences supplémentaires (murs du 84)

1. **Aucun faux module fonctionnel** — chaque interaction doit réellement
   fonctionner ; si un module utilise des données de laboratoire, cette origine
   est clairement indiquée (méta mono « dataset lab / example witness + date +
   sha256 »).
2. **Aucune page sacrifiée** — pas une homepage spectaculaire avec 22 pages
   secondaires médiocres.
3. **Aucune animation gratuite** — chaque animation améliore la compréhension,
   la fluidité ou la perception du produit (retour + continuité + preuve ;
   v25-motion.md §2).
4. **Aucune régression mobile** — menus, modules, formulaires et
   visualisations testés sur de vrais viewport mobiles (375×812).
5. **Validation visuelle humaine et automatisée** — captures, DOM,
   interactions et parcours examinés. « Un build vert ne signifie pas que le
   site est beau. »

## 4. Les trois murs de clôture (discipline)

| Mur | Critère de validation |
|---|---|
| WALL 1 — Implementation | Toutes les pages, composants et fonctionnalités réellement implémentés |
| WALL 2 — Experience | UX, animations, interactions, responsive, accessibilité, cohérence visuelle |
| WALL 3 — Production | Build, tests, régressions, performances, captures du site, vérification réelle |

« Ne pas confondre un site qui fonctionne techniquement avec un site qui donne
envie de travailler avec Harch. »

## 5. Ordre d'exécution (contrat)

1. **M5 d'abord** (corrections UX du scanner LIVE : formulaire dans le hero,
   « Scan » primaire, « Learn more » secondaire) — l'exécution réelle reste
   l'unique module serveur ; `api/scan.py` n'est PAS touché (mur v25 §9.6).
2. **Corrections audit §3.2** (8 items) + fusion tokens v25 + breakpoints 4.
3. **M1 CBOM Explorer + M2 Path Walker** (P1) : JSON figés à la build, empreinte
   affichée, ancrage /platform.
4. **M3 + M4** (P2) : préversions statiques sur /platform.
5. **Pages 23** : corrections hiérarchie CTA, Products A–Z, raccords seam,
   drawer densifié.
6. WALL 1 → WALL 2 → WALL 3, puis clôture.

## 6. Hors périmètre (bornes du 84)

- Aucune refonte de conception : les livrables v25 sont contractuels — un
  écart = documenté, jamais silencieux.
- Aucune nouvelle fonction serverless (M5 reste l'unique exécution).
- Aucune nouvelle couleur, aucun gradient décoratif, deux acides par écran
  interdits (murs v25 §9).
- Aucune donnée simulée au runtime — modules = artefacts réels harch-tsf
  figés à la build, empreintes vérifiables.
- La parité EN/FR et le déterminisme du build (334 pages, 0 doublon) sont des
  murs reconduits.
- L'interface applicative (85/86) et la validation terrain restent hors
  périmètre.
