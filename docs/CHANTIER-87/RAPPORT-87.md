# RAPPORT-87 — Total Website Reconstruction : ce qui a changé, ce que ça prouve

> Chantier 87, clôturé le 2026-12-09. Mandat : pas une passe de polish —
> une refonte de l'expérience. Battre les records d'ambition sans jamais
> simuler une capacité. Batteries complètes dans QA-REPORT.md ; le plan
> détaillé dans les 10 documents CHANTIER-87.

## 1. Ce que le site était (fin 86) et ce qu'il est devenu (fin 87)

Un document à lire, honnête et complet — **un instrument partiellement
manipulable, sur les mêmes données réelles**. Le pivot structurel : la
substance existait (artefacts épinglés, scan réel, parité 330 pages) ;
elle s'exprimait en prose. Elle s'exprime désormais en figures calculées,
en instruments jouables, et en preuves cliquables — sur les pages du
premier parcours prospect (home, scan, get-started, proof, method,
algorithms, platform, products).

## 2. Les sept chantiers dans le chantier

1. **Le terminal vivant** — l'élément signature de la home (la preuve
   technique du premier écran) devient une machine à états : frappe,
   exécution enregistrée, verdict coloré, replay. Toujours étiquetée
   « démonstration représentative » — l'outil réel reste /pqc-scan.
2. **La bande de faits vérifiables** — 6 compteurs lus depuis les
   artefacts sha256-épinglés au build, cliquables vers /proof. Le
   site public n'affiche plus un seul chiffre du laboratoire sans
   provenance immédiate.
3. **Le récit chaîné** — la chaîne TSF discovery→CBOM→assessment→
   migration→orchestration devient le squelette scrollé de la home :
   la narration que les concurrents ne peuvent pas construire (ils
   n'ont pas de chaîne réelle à montrer).
4. **La salle des instruments** — les 5 modules avec badges lab/live,
   la distinction qui fonde la crédibilité, en accès direct.
5. **Le laboratoire en figures** — la dataviz née des données : la
   distribution d'exposition est CLIQUABLE et filtre l'explorateur M1
   (la figure est un instrument, pas une illustration) ; readiness,
   arbre de dépendances échantillon, toutes sourcées.
6. **/proof — le dossier public de preuve** — la page pour
   l'évaluateur autonome : les 5 artefacts avec sha256 copiables, les
   batteries avec leurs commandes, les frontières écrites. Répond aux
   cadres d'évaluation documentés (EVALUATION-INTELLIGENCE.md §2) : la
   preuve vérifiable sans appel commercial.
7. **Les parcours qui convertissent par la confiance** — l'entonnoir
   get-started (matrice déterministe PUBLIÉE dans le HTML), la pédagogie
   des verdicts du scan, l'aveu « ce que ce scan ne voit pas » qui
   conduit à M1, le registre de preuve sur /method.

## 3. La discipline tenue (et mesurée)

- **Zéro capacité simulée** : terminal = exécution enregistrée
  étiquetée ; wizard = matrice publiée ; figures = artefacts épinglés ;
  scan = exécution réelle. Badges lab/live distincts.
- **Zéro régression** : 109/109 (suite 30) + 96/96 (interactions 85,
  contrat M1 étendu à la pagination — les 4 « échecs » initiaux étaient
  le nouveau comportement, vérifié pas à pas avant d'être accepté).
- **Boucle VLM corrigée à la racine** : 5 vrais défauts corrigés ; 2
  allégations réfutées par DOM (consignées) ; les mineurs acceptés
  documentés.
- **0 overflow mobile, 0 console, parité EN/FR 167/167.**

## 4. Ce que 87 ne prouve pas (les limites, tenues)

- Lighthouse avant/après n'a pas été rejoué dans des conditions
  comparables (en file, protocole 66) ;
- les familles solutions/industries/services/blog gardent leur
  expérience 84/85 (le plan §5–8–11 reste leur feuille de route) ;
- l'ampleur du plan complet (13 familles) dépasse ce chantier : ce qui
  est livré est la moitié haute du parcours prospect — home → preuve →
  instrument → conversion — exécutée à fond.

## 5. Le terrain (production)

Le push déclenche le déploiement Vercel (auto-deploy main). Vérification
post-déploiement : URLs clés 200 EN+FR, faits live (terminal présent,
/proof servi, figures servies), captures terrain. Consignée au §terrain
ci-dessous à l'exécution.

---

## TERRAIN — vérification production (exécutée après déploiement)

Le push `03465a3` (Verified, Vitalcheffe) a déclenché le déploiement
Vercel — détecté live après ~2 min (/proof 200 + marqueur v26 sur la
home). Faits mesurés sur le DÉPLOYÉ (qa/chantier87/live/live_facts.json,
captures live-01→05) :

- **Home EN** : terminal vivant présent, 7 lignes jouées (state machine
  exécutée en production), bande de faits 6 cellules, chaîne scrollée
  5 étapes, salle 5 panneaux, 4 figures viz servies ;
- **/proof EN** : ledger 5 artefacts servis avec leurs noms réels
  (assessment, cbom, ecnull, migration, orchestration) et sha256
  copiables ;
- **/pqc/algorithms** : table triable servie ; **/pqc/timeline** :
  figure SVG servie ;
- **Mobile FR** : terminal présent, overflow 0 px ; **/platform mobile** :
  pager M1 5 pages, overflow 0 px ;
- **Console** : 0 erreur sur 8 pages clés live (EN+FR).

Conclusion terrain : **la production sert la reconstruction 87, vérifiée
par exécution réelle sur le domaine.**
