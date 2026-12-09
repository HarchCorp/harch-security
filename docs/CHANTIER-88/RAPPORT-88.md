# RAPPORT-88 — Complete Experience Reconstruction : ce qui a changé, ce que ça prouve

> Chantier 88, exécuté le 2026-12-09 depuis la clôture 87 (`38fa68e`,
> production vérifiée). Mandat : éliminer l'expérience héritée 84/85 —
> reconstruire le site public restant en instrument, famille par
> famille, sans jamais simuler une capacité. Batteries complètes dans
> QA-REPORT.md ; l'inventaire initial dans AUDIT-88.md ; l'exécution
> détaillée dans IMPLEMENTATION-88.md.

## 1. Ce que le site était (fin 87) et ce qu'il est devenu (fin 88)

La moitié haute du parcours prospect était un instrument (home, scan,
proof, get-started, method, algorithms, timeline, platform). Les
familles que l'évaluateur parcourt ensuite — **solutions, industries,
services, blog, produits, centre PQC** — restaient des documents à
lire : la grammaire unique `hero → statut → prose → cards → FAQ`, zéro
interaction propre (audit 88 §2 : 67 pages détail × 2 locales).

**Fin 88 : chaque famille reçoit son instrument.** La solution se lit
comme un mécanisme en trois actes. Le secteur se parcourt comme une
chaîne de menace dont chaque étape cite le contrôle qui la garde. Le
service se montre comme une interface — ce qui entre, ce qui se passe,
ce qui sort. L'article s'arme d'un sommaire vivant et d'un rail de
lecture. La capacité produit devient une datasheet triable avec sa
carte de dépendances. Le hub PQC devient une carte du territoire en
quadrants. La conversion se conclut comme l'engagement se conclut :
relue, par écrit, avant l'envoi.

## 2. Les seize chantiers dans le chantier

1. **Le mécanisme en trois actes** (8 solutions ×2) — situation,
   mécanisme, déploiement : le récit d'une solution navigable au
   clavier, rédigé depuis les caps/uses réels.
2. **Le wizard de besoin** (hub solutions ×2) — 2 questions, matrice
   de poids PUBLIÉE dans le HTML, recommandation déterministe
   (comptable par le visiteur).
3. **La chaîne de menace sectorielle** (9 industries ×2) — 5 étapes
   cliquables (entrée → impact), chaque étape citant la priorité
   DOCUMENTÉE du secteur ; menaces publiques, aucun client inventé.
4. **Le trieur d'exigences** (hub industries ×2) — 3 axes qui
   réordonnent les 9 secteurs, matrice de poids publiée et étiquetée
   « orientation éditoriale, pas une mesure ».
5. **Le canvas de service** (10 services ×2) — prérequis réels
   (rules) → déroulé en stepper (phases du process réel) → livrables
   réels (deliver).
6. **La lecture instrumentée** (8 articles ×2) — sommaire sticky +
   scrollspy, rail de progression, sections ancrées, termes du
   glossaire liés (les deux lexiques essayés), navigation
   précédent/suivant déterministe.
7. **La datasheet produit** (31 capacités ×2) — bande d'identité
   (chaîne cryptographique + badges réels), capacités dépliables,
   **comparateur du domaine triable et paginé** (données réelles du
   catalogue), **carte de dépendances** (solutions utilisatrices +
   sœurs — nœuds cliquables).
8. **La carte du territoire PQC** (hub ×2) — 4 quadrants classant les
   12 sous-pages par propos, compteurs.
9. **Le sommaire interactif PQC** (12 sous-pages ×2) — ancres +
   scrollspy sur les sections existantes.
10. **La bande d'identité de domaine** (7 groupes produits ×2) —
    position sur la chaîne + compteurs réels.
11. **La timeline des chantiers** (about ×2) — 77 → 88 en 11 étapes,
    dates et livrables réels du dépôt : l'histoire vérifiable du
    programme (critère officiel des cadres d'évaluation).
12. **La 3e étape du contact** (×2) — le récapitulatif relu avant
    l'envoi réel (l'engagement se conclut comme il se déroule) ;
    api/lead 22/22 inchangé.
13. **La conversion qualifiée partout** — chaque CTA de famille porte
    son topic pré-rempli (audit/incident/démo selon le contexte
    réel de la page).
14. **Les cibles tactiles** — ≥ 44 px sur tous les nouveaux contrôles
    mobiles (mesuré, corrigé là où mesuré insuffisant : 39,7 px → 44).
15. **Les chevrons visibles** — les connecteurs de la chaîne (2
    corrections VLM racine : rognage des poids publiés, contraste des
    chevrons ; 4 allégations réfutées au DOM).
16. **Le labo comparable** — serve_dev.py porte gzip (le labo local
    facture les octets transmis comme le CDN) : les mesures Lighthouse
    locales deviennent significatives, la comparaison officielle reste
    production-à-production (mur 5).

## 3. La discipline tenue (et mesurée)

- **Zéro capacité simulée** : chaque nouveau module est dérivé des
  données existantes (caps/uses/priorities/rules/process/deliver/
  related) ou compte des faits réels — la matrice de complétion est
  MESURÉE depuis le HTML servi (qa/chantier88/completion_matrix.json,
  167 pages).
- **Zéro régression** : e2e 30 **110/110** (contrat étendu à la 3e
  étape contact, vérifiée pas à pas), interactions 85 **96/96**,
  interactions 88 **63/63** (nouvelle batterie), DOM facts **60/60**
  (0 overflow, 0 console).
- **Boucle VLM corrigée à la racine** : 2 défauts réels corrigés
  (rognage, chevrons) ; 4 allégations réfutées par les faits DOM
  (nav sticky = artefact de capture full-page, glyphe = hallucination
  OCR — le HTML source est un UTF-8 propre, wizard = comportement
  correct d'affichage séquentiel, quadrants = capture sous méga-menu).
- **Parité EN/FR 167/167**, sitemap 332 URLs 0 doublon, 13/13 URLs.

## 4. Ce que 88 ne prouve pas (les limites, tenues)

- **Lighthouse production-à-production** : la baseline 66 a mesuré la
  production Vercel ; le labo local 88 (gzip, presets identiques)
  donne 73-97 mobile mais n'est PAS une comparaison officielle —
  jamais réclamée comme telle. La comparaison équitable s'exécute au
  mur 5 après le push (script prêt : `qa/chantier88/lighthouse_88.py`
  sur la base production).
- **Pages long-tail conservées** : partners 4, newsroom, careers,
  pricing (estimateur interactif 84 déjà en place), support,
  compliance, resources hub — validation 84/85 non re-validées
  visuellement ; consignées « retained » dans la matrice de
  complétion. Aucune famille de premier parcours n'est laissée :
  les 6 familles du mandat + PQC + glossary + about + contact sont
  reconstruites.
- Le push production dépend du credential GitHub (token du fondateur
  requis — l'environnement d'exécution n'en dispose pas) : commit
  local scellé, push et vérification terrain à conduire dès le token
  fourni (protocole inchangé : auto-deploy Vercel, vérification live
  des faits clés EN+FR).

## 5. Le terrain (production) — état consigné à la clôture du chantier

**Commit scellé localement** : `34723c4` (enfant direct de `38fa68e`,
clôture 87). L'environnement d'exécution ne détient PAS le credential
GitHub du fondateur (token non disponible dans cette session) : le push
et le déploiement restent à conduire dès le token fourni.

**Production mesurée à la clôture (elle sert la reconstruction 87)** :
URLs clés 200 EN+FR (/, /fr/, /en/solutions/ransomware-defense,
/fr/industries/healthcare, /en/proof — toutes 200) ; la couche f88 y
est absente (0 occurrence — attendu : 88 non encore déployé).

**Checklist terrain post-push (à exécuter telles quelles)** :
1. `git push origin main` → auto-déploy Vercel ;
2. re-vérifier les URLs clés 200 EN+FR **et** la présence des marqueurs
   f88 dans le HTML servi (chaîne `f88-chain-track` sur un secteur,
   `f88-mech` sur une solution, `f88-canvas` sur un service, la table
   `data-v26-table` sur une capacité, `f88-quad` sur /pqc) ;
3. `python3 qa/chantier88/lighthouse_88.py` avec
   `BASE=https://harchsecurity.tech` — la comparaison officielle
   66 ↔ 88 en conditions identiques, résultat consigné dans
   `qa/chantier88/lighthouse-summary-terrain.json` ;
4. captures terrain EN+FR + console 0 erreur sur 8 pages clés.
