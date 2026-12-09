# IMPLEMENTATION-PLAN — chantier 87 : ce qui a été exécuté et comment

> Le plan complet vit dans PAGE-BY-PAGE-REDESIGN.md (13 familles, murs 2→3).
> Ce document consigne ce qui a été IMPLÉMENTÉ dans ce chantier, dans quel
> ordre, avec quels fichiers — et ce qui reste en file (le plan est plus
> large que le chantier).

## 1. Fondations (WALL 2) — livrées

| Livrable | Fichier | Contenu |
|---|---|---|
| Moteur de dataviz | `site/src/harch/viz87.py` (nouveau, ~330 l.) | 7 générateurs SVG déterministes bilingues : distribution d'exposition (données réelles), chaîne TSF (mini + récit), empreinte visuelle, readiness des packages, timeline des normes, arbre de dépendances échantillon, bande de faits. Zéro valeur inventée : tout compté depuis les artefacts épinglés. |
| Couche CSS v26 | `main.css` +~370 l. | tokens dataviz, primitives de composition (band/panel/ledger/figure/strip/aside/chron), composants de marque (badges de vérité, empreinte), table explorer, wizard, drawer, pédagogie verdict, motion (reveals, stagger, draw, hero-in) + reduced-motion + responsive + corrections boucle VLM. |
| Couche JS v26 | `main.js` +~380 l. | TerminalPlayer (machine à états + replay), ScrollChron, StepWizard (+ matrice de poids déterministe), TableExplorer (tri + pagination), DistBars (figure ↔ filtre lié), EvidenceDrawer, VerdictTeach, CopyChip, NeedSelector, pagination M1. |

## 2. Pages (WALL 3) — livrées

1. **Home** (build_site.render_home) : terminal vivant dans le hero ;
   bande de 6 faits vérifiables (cliquable /proof) ; récit chaîné scrollé
   5 étapes avec faits épinglés ; salle des 5 instruments (badges lab/
   live + chaîne mini) ; laboratoire en figures (3 dataviz réelles,
   figure exposition liée au filtre M1).
2. **/proof** (NOUVELLE page, build_v4.render_proof, EN/FR) : ledger des
   5 artefacts sha256 réels (copiables), les faits recomptés, le scan
   réel, les batteries rejouables (commandes exactes), les frontières
   honnêtes.
3. **/pqc-scan** : pédagogie des 3 verdicts (dépliables) + encart « ce
   que le scan ne voit pas » → M1.
4. **/pqc/algorithms** : exploreur de paramètres — table triable
   (asc/desc) des tailles énoncées par le contenu sourcé de la page.
5. **/pqc/timeline** : figure SVG des 8 jalons (libellés 2 lignes aux
   mots, sources en pied de page).
6. **/platform** : M1 paginé (20/page, 5 pages, compteur contextuel) —
   l'exploration de 87 lignes devient lisible.
7. **/get-started** : entonnoir 4 questions → recommandation
   DÉTERMINISTE par matrice de poids PUBLIÉE dans le HTML (vérifiable
   par le visiteur).
8. **/method** : registre de preuve (batteries rejouables + porte
   /proof).
9. **/products hub** : chaîne cryptographique en miniature (le
   positionnement des 7 domaines sur le récit TSF).

## 3. Batterie (WALL 4) — exécutée

Build 334 pages/parité 167/167/sitemap 332 URLs 0 doublon/13/13 URLs ;
e2e_chantier30 **109/109** ; e2e interactions 85 **96/96** (contrat
M1 mis à jour vers la pagination : les 4 « échecs » initiaux étaient le
comportement nouveau, vérifié pas à pas) ; captures 17 états ;
**VLM 2 boucles avec corrections réelles** (5 défauts racine corrigés :
tri DOM non réordonné, rognage des compteurs, libellés timeline tronqués
→ 2 lignes aux mots, flèches invisibles, indicateur de tri absent ;
2 allégations VLM réfutées par faits DOM : chaîne absente [artefait de
cadre], formulaire scan absent [DOM : présent à 515 px]) ; DOM facts
54 chargements : **0 overflow, 0 console error**.

## 4. File d'attente (héritée du plan, priorité suivante)

- PQC hub : quadrants filtrants + compteurs (§2 du plan) ;
- solutions : sélecteur de besoin en cascade (§6) ; industries :
  sélecteur d'exigences (§7) ; pages produit : datasheet interactive
  complète (§5) ; blog : sommaires interactifs (§11) ;
- M2 zoom graphe, M3 vitesse de replay, M4 tri multi-critères (§3) ;
- contact : formulaire multi-étapes (§12 — l'existant fonctionnel 22/22
  est conservé ce chantier) ;
- lighthouse avant/après sur les mêmes conditions que 66.
