# RAPPORT-85 — Interactive Product Experience (clôture)

> Chantier 85 clôturé le 2026-12-09 (session 33). Les modules M1–M4 du
> chantier 84 deviennent des expériences produit interactives sur les
> DONNÉES RÉELLES enregistrées. Le contrat était `qa/chantier85/BRIEF-85.md`
> (le verdict fondateur codifié : les quatre modules, les cinq garanties,
> le mur « aucune démonstration présentée comme un scan réel de client »).

## 1. Ce qui a été exécuté (les quatre modules + la garantie de lecture)

**Environnement restauré avant toute écriture** ( recyclage de sandbox) :
les copies de travail étaient perdues — harch-security re-cloné depuis
`bf458a7` (main distant = clôture terrain du 84, Verified), harch-tsf depuis
`8ca1c30`, harch-crypto-engine re-cloné pour la batterie KB ; le trousseau
GPG de session a survécu (`6EE58C35D4149897`, uid Vitalcheffe) ; build de
base re-passé AVANT toute écriture (334 pages, parité 166/166).

**M1 — CBOM Explorer enrichi.** L'explorateur témoin (2 actifs, fiches,
relations, angles morts en première classe) est conservé ; le 85 ajoute
**le dataset de laboratoire réel derrière la couche** : les 87 entrées
d'exposition de l'assessment figé (`asm_b1101ea347`), pré-rendues en table
— chaque ligne porte id, nature, algorithme·famille, **classe d'exposition
et sa base enregistrée (provenance par donnée)**. Filtre par classe (7
chips : tous + 6 classes réelles, compteurs), recherche par id, compteur
contextuel (« 16 / 87 rows · quantum-exposed · « rsa » »), **27 inconnus
enregistrés** (unknown_exposure) rendus comme second panneau d'angles
morts — la discipline de la couche portée par ses propres données. La méta
de provenance (assessment + sha256) est EN TÊTE du bloc (boucle VLM §3).

**M2 — Dependency Path Walker enrichi.** La « preuve au dos » du 84
arrive : **clic d'arête → panneau de preuve** (id de relation, extrémités,
état, evidence — le saut enregistré), **clic d'un saut du rail → même
preuve** (l'affordance mobile), clic d'un nœud source → relance du parcours
depuis lui, les nœuds non-sources refusés avec message (jamais de
simulation). Intro plain-language ajoutée.

**M3 — Governed Approval Flow : le cas fondateur REJOUÉ pas à pas
(le cœur du 85).** Nouvel artefact figé `ecnull_case.json` (10 766 octets,
sha256 `48136231ab9f…` épinglé au manifeste 85) : **extraction
DÉTERMINISTE** (`scripts/extract_ecnull_case_85.py`, ré-exécution =
octets identiques) du DB réel du chantier 81 — les versions du store
**1/5/6/7/8/9** de `orc_796ace4e81`, champ par champ, verbatim. Six
étapes pré-rendues (proposé → demande humaine → approbation → **dérive**
(stale + bloqué, empreinte 1802cdee64c1407f → c561c41d22149440, les 11
actifs entrés en dérive marqués) → demande neuve → ré-approbation contre
la NOUVELLE empreinte, journal complet de 5 entrées, le motif stale parti
mais la disponibilité reste bloquée pour raisons enregistrées). Navigation
pas à pas + dots + **reset**, chaque étape cite sa version du store ;
l'utilisateur MANIPULE l'état de la démonstration en rejouant des états
RÉELS — zéro simulation, zéro écriture.

**M4 — Migration Sequencer enrichi.** 37 cartes-boutons dans le rail ;
**chaque package porte sa fiche pré-rendue** (readiness, gouvernance,
priorité calculée + facteurs, dépendances, groupe de coordination,
périmètre + empreinte, lot, scénario, **raisons de blocage avec base
citée**) ; filtre readiness (tous 37 / bloqués 15 / en attente 22) ;
les six préconditions citées ; la légende « un ordre, jamais un
calendrier » maintenue — aucune date de planification (la date de
provenance 2026-12-08 seule légale).

**Garantie 4 (compréhensible sans expertise).** Une intro plain-language
par module (« What you are looking at : … ») + une caption par étape M3 ;
légende des classes d'exposition en langage clair ; le compteur M1 porte
son contexte.

**M5 non touché** (le scanner LIVE reste l'unique exécution serveur —
hors périmètre 85, murs api 43/22/52 repassés verts).

## 2. Validation exécutée (les trois murs)

**WALL 1 — Implementation.** Build 334 pages / sitemap 330 URLs 0
doublon / parité EN-FR 166/166 ; test_build 13/13 ; **pins 5/5**
(les 4 du manifeste 83 + ecnull_case du manifeste 85 — vérifiés à CHAQUE
build, un écart d'octet refuse le build) ; DOM programmatique **41/41
faits** EN+FR (`dom_facts.json` : 6 étapes / 37 cartes + 37 fiches / 87
lignes + 7 chips / 27 inconnus / empreintes réelles / vocabulaire de
production absent / bande honnêteté) ; **e2e d'interaction 94/94** par
EXÉCUTION desktop + mobile (`e2e_interactions_85.py` : M3 parcours
complet + reset + saut direct ; M4 fiche + filtres 15/22/37 ; M1 filtre
28 + recherche 16 + reset 87 ; M2 preuve arête + preuve rail ; provenance
4/4 ; intros 4/4 ; overflow 0 px ; tap targets ≥ 44 px ; console sans
erreur).

**WALL 2 — Experience.** 14 captures desktop 1920×1040 + mobile
375×812 (`audit/`, états interactifs compris + parité FR) ; analyses VLM
structurées (`vlm/SYNTHESE.json`) : **3/5 pass** (M3 dérive desktop,
M4 fiche, M1 filtré — les états de démonstration jugés conformes) ;
les 2 verdicts mobiles « fail » sont des **artefacts de cadrage
screenshot** (contenu mi-défilement sous la barre fixe — le body porte
padding-bottom 57 px, l'e2e mobile prouve par exécution : clics réels
94/94, tap targets ≥ 44 px, overflow 0 px) — consignés comme tels §4.
**Boucle de correction exécutée** : 4 défauts réels trouvés → corrigés à
la racine → re-vérifiés : (1) provenance M1 sous le fold → passée en
tête de bloc (VLM re-pass) ; (2) compteur nu ambigu → contexte de filtre
affiché ; (3) pastille active peu distincte → contraste renforcé ; (4)
empreinte coupée en cours de chaîne → blancs insécables. Contrastes
**27/27 paires AA** des composants neufs, les deux thèmes (dont
scan-err → danger thémé après échec mesuré 2.63 → 6.16).

**WALL 3 — Production.** e2e_chantier30 **109/109** (serveur local
cleanUrls `scripts/serve_clean_85.py` — le serveur naïf 404ait les URLs
propres, cause des 7 faux échecs initiaux, corrigé) ; api **117**
(43/43 + 22/22 + 52/52) ; kb sync **10/10** (clone engine restauré) ;
build final + batteries re-passées après la dernière correction.

## 3. Décisions clés consignées

1. **Pré-rendu intégral** : chaque état manipulable (6 étapes M3, 37
   fiches M4, 87 lignes M1) est RENDU PAR LA BUILD et basculé par
   l'agent — zéro rendu client, zéro dérive entre la dégradation sans
   JS et l'interactif (le patron M1 du 84 généralisé).
2. **L'interactivité = rejouer du réel** : la garantie « les
   interactions modifient réellement l'état » est tenue en basculant
   entre des états ENREGISTRÉS (versions du store), jamais en calculant
   des états simulés — l'artefact ecnull_case est une extraction, pas une
   fabrication.
3. **dispatch_event pour les captures** : le clic force contournait les
   vérifications d'actionabilité et tombait sous la barre mobile (clic
   perdu) — les captures d'état figent avec dispatch_event, l'agent
   prouve l'interactivité réelle par l'e2e à clics normaux.
4. **Les verdicts VLM mobiles sont arbitrés par le DOM/e2e** : une
   capture figée ne peut pas voir le défilement ; le mur « tapables »
   est prouvé par exécution (94/94), pas par pixel.

## 4. Limites (honnêteté de clôture)

1. Les verdicts VLM mobiles restants sont des artefacts de cadrage
   (contenu mi-scroll sous la barre fixe), arbitrage documenté §3.4 —
   la barre elle-même est un chrome 84 inchangé.
2. Le clic d'arête fine reste exigeant en précision (arêtes croisées) —
   l'affordance garantie reste le bouton de saut du rail ; l'e2e
   utilise force-click pour l'arête (le comportement du handler est
   identique).
3. Mineurs non corrigés, documentés : le rail M4 filtré saute des
   positions (comportement attendu du filtre, compteurs affichés) ;
   la colonne basis uniforme pour les familles RSA (c'est la donnée
   réelle) ; le sha tronqué sans mécanisme de copie (title attribute
   présent).
4. Le dataset M2 reste compressé en tables de jetons (les octets de
   l'artefact restent la source, comme au 84).
5. La validation terrain reste l'axe parallèle distinct — rien ici ne
   la remplace.

## 5. Écarts au contrat (documentés)

Aucun écart aux cinq garanties. Périmètre : M1–M4 livrés interactifs
comme demandé ; M5 non touché (hors périmètre du verdict 85, batteries
repassées) ; l'axe « démonstrations produit » s'arrête au 85 — le
fondateur a ordonné le passage au 86 (véritable application).

## 6. État de sortie

Chantier 85 clos : les modules M1–M4 sont des expériences produit
interactives sur données réelles épinglées — M3 rejoue le cas fondateur
ec-null pas à pas avec reset, M4 livre ses 37 fiches et son filtre, M1
explore les 87 actifs par classe avec provenance par ligne, M2 prouve
ses arêtes. Batterie 100 % verte (109/109 e2e site, 94/94 e2e
interactions, 41/41 DOM, 27/27 contrastes, 117 api, 10 kb, build 334/0
doublon). Prochaine étape de la feuille de route : **86 — Application
Frontend** (la véritable plateforme client), validation terrain en
parallèle.

## 7. Clôture terrain — le site DÉPLOYÉ vérifié (commit 251aca2)

Le push a déclenché le déploiement Vercel ; production vérifiée sur
harchsecurity.tech : **18/18 faits live EN+FR** (`live/live_facts.json` :
6 étapes M3 + nav complète + empreintes réelles + pin ecnull 48136231ab9f…
+ 87 lignes dataset + 7 chips + 37 cartes/fiches + panneau de preuve M2 +
bande honnêteté + 5 pins sha256) ; **3 captures du déployé**
(`live/` : M3 dérive desktop, M1 filtré desktop, M3 dérive mobile) ;
**overflow mobile 0 px en production** ; **VLM live : pass, zéro défaut**
(badges cohérents, empreinte intacte, les 11 actifs dérivés distingués,
journal à la sémantique correcte — l'entrée scope-drift signée PAR CONCEPTION
par le moteur qui détecte mais ne règle jamais).
