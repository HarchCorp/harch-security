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
  jamais réclamée comme telle. La comparaison équitable est exécutée
  au mur 5 (section 5) : `qa/chantier88/lighthouse_88.py` sur la base
  production, résultat consigné.
- **Pages long-tail conservées** : partners 4, newsroom, careers,
  pricing (estimateur interactif 84 déjà en place), support,
  compliance, resources hub — validation 84/85 non re-validées
  visuellement ; consignées « retained » dans la matrice de
  complétion. Aucune famille de premier parcours n'est laissée :
  les 6 familles du mandat + PQC + glossary + about + contact sont
  reconstruites.
- Le push production a été conduit dès le token fondateur fourni
  (section 5) : commits poussés, auto-déploy Vercel vérifié, checklist
  terrain exécutée intégralement — y compris la comparaison Lighthouse
  officielle production-à-production 66 ↔ 88 et deux défauts réels
  trouvés par la boucle VLM terrain et corrigés à la racine.

## 5. Le terrain (production) — exécuté et consigné

**Commit poussé** : `34723c4` + clôture `5c50449` (push `38fa68e..5c50449`),
auto-déploy Vercel vérifié (servi le 2026-12-09 13:30 UTC). La checklist
post-push exécutée telle quelle :

1. **Marqueurs f88 servis en production** : `f88-chain-track` ×1 sur
   /en/industries/healthcare et /fr/ ×1, `f88-mech` ×2 sur
   /en/solutions/ransomware-defense, `f88-canvas` ×16 sur
   /en/services/incident-response, `data-v26-table` ×1 sur
   /en/products/edr, `f88-quad` ×21 sur /en/pqc — URLs clés 200 EN+FR.
2. **Lighthouse officiel production-à-production** (66 ↔ 88, protocol
   identique : binaire 12.8.2, presets perf/desktop, 5 pages ×2 + variance
   home ×2 — `qa/chantier88/lighthouse-summary-terrain.json`) : home mobile
   **81** (var 82/81) vs 86 au 66, pqc-scan **95** vs 98, products **89**
   vs 96, services **91** vs 94, blog **96** vs 98 ; desktop **99-100**
   partout. Consigné honnêtement : la couche instrumentale 88 pèse en
   mobile (TBT 138 ms home, 221 ms products ; CLS 0.115 services inchangé
   depuis 66) — régression mobile 5-9 points sur les pages familles,
   desktop tenu. Le bug du script de variance qui mesurait la redirection
   `/` est corrigé (BASE/OUT/SUMMARY surchargeables par env).
3. **Captures terrain** : 32 captures EN+FR (desktop + mobile) des familles
   reconstruites — 0 erreur console, 0 requête échouée, 1054 marqueurs
   f88 servis dans le DOM chargé (`qa/chantier88/terrain/`).

### La boucle VLM terrain : deux défauts réels trouvés, corrigés à la racine

16 pages instrumentées × viewport, protocole 85/87 (allégations vérifiées
au DOM avant correction). 10/16 PASS d'emblée ; 6 FAIL instruits :

- **DÉFAUT RÉEL 1 — la mega-menu ouverte au chargement** (/pqc + /products
  ×2 locales) : l'attribut `open` hardcoded dans le HTML servi
  (`open_rest=(path==…)` — vestige esthétique v23 Harmattan, contredit par
  la direction v26) couvrait le hero et les quadrants à l'arrivée.
  Corrigé à la source (`template.py`, commit `28db519`) ; `is-current`
  (pilule blanche) reste comme balisage de position. Vérifié : 0
  `details[open]` sur les 4 pages en production, VLM PASS (« no dropdown
  panel or overlay is visible »).
- **DÉFAUT RÉEL 2 — descriptions de la carte du territoire coupées au
  milieu d'un mot** (« and a pro », « answered from th ») : la ligne 289
  de `build_pqc.py` tranchait `[:60]` brut, contournant le helper `_cut`
  qui existe pour ça. Corrigé (commit `8c4cfd0`) : coupure à la frontière
  de mot + ellipse, ×2 locales. Vérifié en production : VLM PASS item par
  item (« All visible descriptions truncate at word boundaries — no
  mid-word truncation detected », 12 items constatés, compteurs exacts).
- **4 allégations réfutées au DOM** (classes d'artefacts déjà documentées
  au labo) : espacement des actes mesuré ÉGAL (402 px/onglet, bords
  affleurants — le « vide de 25 px » était une illusion), chevrons
  inexistants dans les libellés (hallucination OCR), carte 3 du trieur à
  opacité 1.0 après stabilisation (capture pendant le stagger
  reveal-stagger .16 s), état sélectionné du wizard rendu (fill acide
  rgb(252,255,85) confirmé — l'affichage séquentiel des questions est le
  comportement correct, documenté au labo 88).

**Zéro régression des correctifs** (batteries relancées sur le dist
reconstruit) : e2e chantier 30 **110/110**, interactions 85 **96/96**,
interactions 88 **63/63**, DOM facts **60/60** ; le parcours contact
3 étapes vérifié pas à pas (recap → mailto composé avec référence
HS-MXG77UHM + panneau succès visible). Les 3 échecs du vieux script
`e2e_critical_paths.py` (chantier 24) sont la syntaxe cassée du script
lui-même (`aref=`, `:not(idden])`), pas le site.

**Santé finale en production** : 18/18 pages 200 EN+FR, 0 erreur console,
0 requête 4xx/5xx. Les pages long-tail conservées (partners, newsroom,
careers, pricing, support, compliance, resources hub) restent « retained »
comme consigné — aucune famille de premier parcours ne reste à
l'ancienne génération.
