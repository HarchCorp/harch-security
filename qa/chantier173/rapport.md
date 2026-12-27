# Chantier 173 — le desk de l'agent : les instruments, opérables

## Le mandat

« Front 1 : make the Harch Agent product REAL » — tourner la promesse
marketing (« findings land where you fix code ») en une expérience que le
visiteur opère lui-même, dans `/demo`, sans ressusciter `/console/workbench`
ni toucher l'architecture d'URL du chantier 171.

## L'enquête (ne pas croire le « 80 % existe déjà » sur parole)

- **Réutilisable tel quel** : `lib/chain.ts` (SHA-256, orphelin mais intact),
  `lib/cvss.ts` (la formule FIRST, orpheline mais intacte), `components/canon.ts`
  (le corpus), les classes console (cs-table, cs-filter, cs-tile, cs-tick,
  cs-stagger, cs-path-*) — toutes vivantes dans globals.css.
- **Récupérable avec chirurgie** (git `c1c90e1`) : `lib/hql.ts` (585 lignes —
  mais sa couche de données, canon-console.ts, était balayée ; les hrefs
  pointaient vers des routes mortes), les trois stations UI (liens morts,
  dépendance toast supprimée).
- **À construire** : la couche de données (`lib/corpus.ts`), le cadre du desk,
  le fil conducteur entre stations, l'intégration /demo, le crochet
  /products/agents.

Le verdict honnête : les moteurs existaient (≈870 lignes de logique réelle),
mais rien n'était branché — données, liens, toast, cadre : tout devait être
rebâti autour.

## Le livré

**`/demo` gagne « the agent's desk »** — une section nuit entre « the
standard » et « the machine room » (alternance night/paper/paper-2 préservée,
deux PixelBands ajoutées). Le visiteur cesse de regarder et commence à
opérer :

- **le strip corpus** — HR-041 · Meridian · les compteurs dérivés du canon
  (5 findings, 12 pairs, 5 runs, 6 agents, 2 dropped, 3 closed by retest) ;
- **the roster** — les six agents (kestrel, azim + recon, crawler, fuzzer,
  verifier), rôle et état du soir, chacun interrogeable via le domaine
  `agents` ;
- **station 01 · interrogate** — la ligne de requête : grammaire réelle
  (lexer, parseur récursif descendant, évaluateur), presets, historique ↑↓,
  erreurs avec leur position, **self-test de 14 assertions exécuté dans la
  page** ;
- **station 02 · follow** — le graphe : 27 nœuds, 23 arêtes, tous dérivés
  des champs du canon ;
- **station 03 · verify** — la chaîne : SHA-256 par WebCrypto, la forge
  attrapée à la première divergence avec la cascade nommée ;
- **station 04 · argue** — la sévérité : la formule CVSS 3.1 de la spec
  FIRST, chaque levier contestable, le delta quantifié ;
- **le fil conducteur du desk** : un finding cliqué (ligne de requête ou
  readout du graphe) atterrit à la station 04, leviers remis à son filing ;
- **la note d'honnêteté** : Meridian est une cible fictive, dit comme tel ;
  les instruments sont le comportement réel du produit — la version live
  tourne sur votre app, dans la session.

**`/products/agents`** gagne le crochet : « sit at the agent's desk —
interrogate the corpus, verify the chain, argue the severity → /demo#desk ».
**llms.txt** décrit le desk. Le rapport du sample report et la session
(`/demo#book`) remplacent les liens mortes de la station 04.

## Le bug que la ronde a attrapé (le vrai, pas le cosmétique)

La sonde géométrique du graphe — écrite pour vérifier les collisions de
labels vues par le VLM — a révélé un défaut **bloquant que le VLM n'avait
pas vu** : les clics et le survol des nœuds du graphe étaient **morts**. Les
handlers vivaient sur le rect hit-target, mais le rect visuel (peint par-
dessus) interceptait tous les événements — le graphe ne répondait qu'à ses
boutons HTML. Le bug datait du chantier 151 ; la QA de l'époque avait
vérifié les boutons et le clavier, jamais le clic souris sur un nœud.

**Correctif** : les événements montent sur le `<g>` (le rôle, le tabIndex,
l'aria aussi) — chaque enfant bulle ; le rect hit-target reste pour garantir
toute la boîte cliquable.

## Les collisions de labels, mesurées puis réglées par la géométrie

La sonde (27 nœuds cliqués un à un, bbox mesurées) a confirmé deux collisions
réelles : « the line » de F-001 sur la boîte checkout-web (38×6px) et
« closed by » sur le même bord (34×9px). Correctifs :

- **le label chevauche sa propre arête, à un x de gouttière** — le point de
  la bézier résolu par bissection pour l'abcisse visée (193, 474, 758, 1013) ;
  un label dans une gouttière ne peut mathématiquement jamais tomber sur une
  boîte ;
- **la colonne PR recule** (986→1066, WIDTH 1120→1200) : la gouttière
  « introduced by » passe de 26px (le label ne tenait pas) à 106px ;
- **les arêtes même-colonne** (run → candidat droppé) bouclent à droite par
  la gouttière au lieu de traverser leur propre colonne ;
- **les cartes des nœuds deviennent solides** (night-2/night-3) : les longues
  arêtes finding→origin et finding→change passent SOUS les cartes — des fils
  sous des cartes, jamais à travers.

Re-sonde après correctif : **zéro collision sur les 27 sélections**.

## Les preuves

- **tsc 0 · build 52/52 pages statiques** (le compte du 171 — aucune route
  changée) ;
- **qa/chantier173/interact.json — 44/44 checks** : stations présentes,
  compteurs du corpus, preset « open · high+ » → 2 lignes (F-001, F-002),
  erreur nommée avec position, self-test 14/14, **le fil conducteur** (clic
  ligne F-002 → station 04 prend F-002 ; bouton argue du graphe → F-001),
  graphe 27 nœuds/23 arêtes, chaîne vérifiée 12/12, **forge e05 → première
  divergence nommée + cascade (« 4 of 12 resolve »)**, restauration → clean,
  sévérité 8.2 → 7.1 (PR N→L) → reset, crochet /products/agents, mobile
  390 : zéro erreur console, **0px de débordement** ;
- **le piège du serveur périmé** (consigné au 172) nous a rattrapés : le
  premier « correctif n'a rien changé » était l'ancien build encore porté —
  kill par le port avant chaque re-sonde ;
- **clics clavier et souris vérifiés post-correctif** : run041 → 4 labels
  « filed », F-005 → ses 4 verbes, Tab+Enter → sélection clavier ;
- **deep links** : /demo#desk atterrit à 72px du haut (scroll-mt), la chaîne
  vérifiée après un cycle complet de navigation, 6 routes sondées 200 ;
- **VLM 8/8 PASS** (desk-top, desk-roster, desk-query-result, desk-graph,
  chain-forged, severity-argued, m-desk-top, m-desk-query) — le FAIL
  intermédiaire de desk-top était un cadrage de capture (scroll smooth en
  vol), re-shooté, PASS.

## Ce que le desk n'est pas

Pas une claim d'engagement live : le corpus est Meridian, fiction assumée,
et la note du desk le dit. Pas un retour de /console : l'URL ne bouge pas,
le desk vit dans /demo où une démo appartient. Pas une promesse : chaque
nombre affiché est calculé dans l'onglet du visiteur.
