# IMPLEMENTATION-88 — ce qui a été exécuté et comment

> Le plan intégral vit dans AUDIT-88.md (l'inventaire) ; ce document
> consigne ce qui a été IMPLÉMENTÉ dans le chantier, fichier par
> fichier, avec la règle de dérivation des données (zéro valeur
> inventée).

## 1. Fondations (WALL 2) — livrées

| Livrable | Fichier | Contenu |
|---|---|---|
| Instruments visuels des familles | `site/src/harch/viz88.py` (nouveau, ~290 l.) | 5 générateurs déterministes bilingues : `attack_chain` (chaîne de menace 5 étapes cliquables + contrôles), `mechanism_flow` (mécanisme 3 actes), `dep_map` (carte de dépendances SVG : solutions → capacité → sœurs, nœuds cliquables), `service_canvas` (l'engagement comme interface : entrées/déroulé/livrables), `chron_timeline` (rail vertical des chantiers). Tout dérivé des données réelles. |
| Données des familles | `site/src/harch/site_data_f88.py` (nouveau, ~420 l.) | `SOLUTION_ACTS` (8 solutions × 3 actes × 2 langues — rédigé depuis les intro/caps/uses réels), `INDUSTRY_CHAINS` (9 secteurs × 5 étapes × 2 langues — menaces PUBLIQUES du secteur, aucun client), `SERVICE_PHASES` (10 services × 3-4 étapes — découpe du champ `process` réel), `INDUSTRY_CTRL_MAP` (index par secteur : quelle priorité documentée garde chaque étape). |
| Couche JS 88 | `main.js` +~200 l. | `StepFlow` (chaînes/mécanismes/canvas/process : nœuds role=tab, prev/next, flèches clavier, compteur), `TOCScrollSpy` + rail de progression (scaleX GPU), `RankChips` (trieur : réordonne le DOM), `InstantSearch`, `ChronReveal`, accordéons `<details>` natifs. Contact étendu à 3 étapes (récapitulatif avant envoi réel — POST /api/lead inchangé). |
| Couche CSS 88 | `main.css` +~330 l. | primitives `f88-*` : chaîne, mécanisme, canvas, datasheet (bande d'identité, accordéon), TOC + progression, quadrants, chron, récapitulatif contact, sommaire inline PQC, cibles tactiles ≥ 44 px (mobile), reduced-motion, thème light. |

## 2. Pages (WALL 3) — livrées, EN/FR par construction

| Famille | Pages | Ce qui a changé |
|---|---|---|
| Solutions hub | /solutions ×2 | NOUVEAU : wizard de besoin (2 questions, matrice de poids publiée dans le HTML, recommandation chips cliquables). Conservé : filtres de familles + cartes. |
| Solutions détail | 8 ×2 | Le mécanisme en 3 actes navigable (situation/mécanisme/déploiement) remplace la prose 84 ; capacités en datasheet dépliable ; CTA qualifié (topic pré-rempli). |
| Industries hub | /industries ×2 | NOUVEAU : trieur d'exigences (3 axes, matrice de poids publiée, réordonnancement DOM réel). |
| Industries détail | 9 ×2 | Chaîne de menace interactive 5 étapes, chaque étape cite la priorité documentée qui la garde (index) ; priorités en matrice de contrôles dépliable ; CTA qualifié. |
| Services détail | 10 ×2 | Canvas de l'engagement : prérequis (rules réels) → déroulé en stepper (phases du process réel) → livrables (deliver réels). |
| Blog articles | 8 ×2 | Sommaire sticky + scrollspy, rail de progression de lecture, sections ancrées, termes du glossaire liés (les deux lexiques essayés — les FR emploient l'anglicisme), navigation précédent/suivant déterministe. |
| Products détail | 31 ×2 | Datasheet interactive : bande d'identité (chaîne mini + badges réels), capacités en accordéon, comparateur du domaine triable/paginé (TableExplorer v26 sur les données réelles du catalogue), carte de dépendances SVG (solutions utilisatrices + sœurs — nœuds cliquables). |
| PQC hub | /pqc ×2 | La carte du territoire : 4 quadrants (Comprendre/Démontrer/Planifier/Verticaliser), 12 sous-pages classées, compteurs. |
| PQC sous-pages | 12 ×2 | Sommaire interactif inline + ancres de section (scrollspy) — s'ajoute aux pages algorithms/timeline déjà 87. |
| Products groupes | 7 ×2 | Bande d'identité du domaine (chaîne mini + compteurs réels). |
| About | ×2 | Timeline des chantiers 77→88 (11 étapes, faits réels du dépôt : dates de commits et livrables). |
| Contact | ×2 | 3e étape : récapitulatif (relu avant envoi) — le flux api/lead 22/22 inchangé, la vérification e2e étendue. |

## 3. Outils (WALL 4/5)

- `qa/chantier88/e2e_interactions_88.py` — batterie 63 vérifications.
- `qa/chantier88/dom_facts_88.py` — 60 chargements mesurés.
- `qa/chantier88/capture_88.py` + `vlm_88.sh` — captures et boucle VLM.
- `qa/chantier88/lighthouse_88.py` — protocole 12 runs (labo local ;
  version production prête pour le mur 5).
- `qa/chantier88/completion_matrix_88.py` — matrice page par page
  MESURÉE depuis le HTML servi.
- `scripts/serve_dev.py` — gzip ajouté (parité du comportement CDN pour
  tout Lighthouse/E2E local ; le 66-protocole inchangé côté presets).

## 4. File d'attente (héritée, assumée)

Pages long-tail conservées en l'état (validation 84/85, non
re-validées) : partners 4, newsroom, careers, pricing (estimateur 84
déjà interactif), support, compliance, resources hub, page 404/legales
— consignées dans la matrice de complétion comme « retained 84/85 ».
Contact hub partiellement (canaux/routes 24 inchangés — la page porte
le formulaire 3 étapes).
