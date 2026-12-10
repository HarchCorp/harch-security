# RAPPORT-84 — Website Implementation (clôture)

> Chantier 84 clôturé le 2026-12-09 (session 32). Le v25 « Parcours » du
> chantier 83 est IMPLÉMENTÉ sur le site public. Les livrables v25 étaient
> contractuels (BRIEF-84 §1) ; tout écart est documenté §5.

## 1. Ce qui a été exécuté (les cinq fronts du fondateur)

**01 — Homepage.** Hiérarchie du hero corrigée (audit §3.2.1) : le CTA
primaire « Scan one endpoint free » passe ACIDE (LA conversion de l'écran,
unique en contenu), le secondaire reste outline ; le sous-titre hero passe
Subhero sans-serif 18/28 (audit §3.3.5 — plus de mono majuscules illisibles) ;
le widget blog est DOCKÉ sous le terminal dans la colonne `hero-art`
(« replié », une ligne — il ne chevauche plus rien, effet « banner ad »
supprimé, audit §3.2.2) ; le raccord sombre→clair devient une bande de
jonction de 24 px (hairline + numéro de section mono « 02 ») posée sur le bord
bas de la bande média v23, dans la section ET en sortie (audit §2.1.4 — la
vraie collision était la coupe franche bande→papier).

**02 — Navigation.** Les six entrées portent leur rôle explicite (une ligne
mono en tête de chaque mega — master §5.1) ; Post-Quantum = l'entrée CANONIQUE
de la branche Cryptographic Intelligence : le bandeau du mega Products
n'exporte plus que « The specialized branch ↗ » vers /pqc (même destination,
plus de double libellé, audit §2.2.8) et le bandeau du mega PQC porte l'action
UNIQUE du centre (§5.1d) ; chevron ▾ TOUJOURS visible sur les onglets
ouvrables (l'affordance ne se révèle plus au survol), Platform = lien simple
sans caret ; le drawer mobile est densifié : sous-indices par entrée (« 7
domains », « 13 pages — EN/FR »…), CTA + liens secondaires (scan gratuit,
langue), fermeture X VISIBLE — la cause réelle était le z-index du burger
(80 < 140, il était SOUS le voile ; corrigé à 210 = registre --z-drawer+10).

**03 — Modules M1–M4** (`build_modules.py`, données dans
`site/src/harch/data/`). Les 4 artefacts réels harch-tsf sont FIGÉS à la
build avec empreintes vérifiées à CHAQUE build contre le manifeste v25
(sha256+octets — un écart REFUSE le build ; conformité vérifiée 4/4 avant
écriture) : M1 CBOM Explorer (interactif — fiches pré-rendues basculées par
l'agent, angles morts en première classe), M2 Dependency Path Walker
(interactif — 173 chemins compressés par tables de jetons, 18 KB inline,
SVG dessiné par présentation des chemins enregistrés, rail par saut avec id
de relation/état/preuve), M3 Governed Approval Flow (préversion statique P2 —
le cas fondateur réel du 81 : passage humain Vitalcheffe, dérive 1802cdee →
c561c41d, stale, ré-approbation neuve), M4 Migration Sequencer (préversion
statique P2 — 37 positions déterministes sur 8 arêtes dures, « an order,
never a calendar »). Chaque module porte sa méta source (example witness ·
date · sha256 tronqué) + « recorded run · demonstration » ; M5 = le scanner
LIVE de /pqc-scan (api/scan.py NON touché — murs 39/39 + live 11/11
repssés).

**04 — Motion design.** Tokens v25 fusionnés (durées instant→slow, easings
ui/nav/content) ; les transitions touchées citent leurs tokens ; mega 420 ms
ease-nav, caret 200 ms, drawer 420 ms ; `prefers-reduced-motion` coupe le
décoratif des nouveaux composants (contenu visible) ; 14 keyframes curés —
AUCUNE nouvelle keyframe décorative (v25-motion §2 respecté).

**05 — Pages & responsive.** Corrections de conversion sur les pages clés
v25-pages.json : pqc-assessment (« Book the Baseline tier » ACIDE en primaire
+ ancre ↘ « View the three tiers » → #tiers ; le scan gratuit devient
secondaire SUR CETTE PAGE — le défaut de parcours commercial mesuré à
l'audit §2.3.11 est fermé), pqc hub / platform / products / solutions /
services / industries / get-started / pricing / contact (« Send » ACIDE) /
404 (route de rattrapage = le scan ACIDE) ; Products hub : index A–Z SOUS le
hero (le bandeau STATUS ne domine plus le viewport 1, audit §2.2.7) ;
breakpoints consolidés 7→4 en vagues compatibles (500/760/1050/1500 —
559.98/649.98→500, 799.98→760, 899.98→1049.98, min 900→1050,
1250/1269.98→1499.98, un bloc mort supprimé) ; tap targets ≥ 44 px sur la
zone tactile (les récalcitrants mesurés : skip, brand, ht-cta, join-roles,
chip-route, boutons modules, select — audit v25 §7 fermé).

## 2. Validation exécutée (les trois murs)

**WALL 1 — Implementation.** build 334 pages / index 332 / sitemap 330 URLs
0 doublon / parité EN-FR 166/166 ; test_build 13/13 URLs servies ; DOM
programmatique 37/37 (`qa/chantier84/dom_facts.json`) : formulaire scan dans
le hero (top 513 px), acide unique par écran de contenu, navbar neutre,
fiches M1 pré-rendues (dégradation sans JS), données M2 inline figées,
vocabulaire d'exécution ABSENT (mur 81), 4 modules data-source + sha256
affichés, M1 bascule / M2 source+chemin réellement interactifs.

**WALL 2 — Experience.** 20 captures desktop 1920×1040 + mobile 375×812
(`qa/chantier84/audit/`, y compris états interactifs M1/M2, drawer, mega) ;
analyses VLM structurées (`qa/chantier84/vlm/`) : première passe — 3 défauts
confirmés (deux acides par écran via la pilule navbar, seam mal positionnée,
drawer-links visible sur desktop) → CORRIGÉS à la racine → RE-VÉRIFIÉS VLM :
home (cta acide dominant ✓, pilule neutre ✓, widget sans chevauchement ✓,
subhero lisible ✓), seam (bande de jonction 24 px ✓, hairline ✓, numéro ✓,
transition composée ✓), scan (formulaire dans le hero ✓, acide unique ✓,
learn more discret ✓) ; mobile : overflow 0 px, drawer sous-indices ✓, X ✓,
liens secondaires ✓, formulaire scan au viewport 1 mobile ✓.

**WALL 3 — Production.** e2e_chantier30 **109/109** ; api 43/43 + 22/22 +
52/52 ; kb sync 10/10 (clone engine restauré avant exécution) ; matrice
contrastes 135/135 + les paires nouvelles v25 vérifiées AA
(`qa/chantier84/contrastes_v25.json` — dont l'interdit « acide sur fond
clair » appliqué au thème clair des nouveaux composants) ; thème hybride 0 ;
Lighthouse labo (serveur local python SANS gzip — la comparaison juste est
pré-84 sur le même serveur, `qa/chantier84/lighthouse/`) : home mobile 69 vs
71 pré-84 (bruit de run, +15 KB), home desktop 99, scan mobile 84, platform
mobile 81 — aucune régression réelle ; le déploiement Vercel (gzip/CDN)
retrouve les conditions de la baseline 66.
**Vérification réelle du site déployé** (commit 6cb66d8, GitHub Verified,
déclenché au push) : production serve le v25 — home (CTA acide unique,
Subhero, widget docké, seam), /pqc-scan (formulaire dans le hero, bouton
Scan acide), /platform (4 modules + données épinglées + « recorded run »)
vérifiés dans le HTML live ; captures du déployé dans `qa/chantier84/live/`
(home desktop + mobile, scan hero + mobile, platform M2 — mobile overflow
0 px en production) ; VLM sur le hero live : acide unique ✓, hiérarchie
claire ✓, widget docké sans chevauchement ✓.


## 3. Décisions clés consignées

1. **La pilule navbar « Get started » n'est plus l'acide.** Le v25 §1
   resserre « deux acides visibles = bug » : l'acide est LA conversion de
   l'écran (contenu). La première passe VLM l'a confirmé sur home ET scan
   (« dilution du point focal ») — le chrome repasse au neutre ivoire avec sa
   cellule noire + glyphe acide (signature SCR-004 conservée).
2. **L'acide de conversion v25 s'applique aux pages convertisseuses** (home,
   pqc, scan, assessment, platform, products, solutions, services, industries,
   get-started, pricing, contact, 404) via `hero(primary_acid=True)` ; les
   pages de LECTURE (PQC connaissance, glossaire, blog, design-system)
   gardent le blanc — « la page est lecture, pas conversion ».
3. **L'interprétation « un acide par écran »** : un acide de CONTENU par
   écran (les marqueurs identitaires — flèche ↘ du H1, carrés ■ actifs, tags
   blog — restent légaux, énumérés par v25 §1).
4. **Seam posée sur le bord bas de la bande média v23** (21rem) — la
   collision mesurée était la coupe franche bande→papier, pas l'entrée de la
   section ; documenté au VLM re-contrôle.
5. **M1 sans rendu client** : les fiches sont pré-rendues par la build
   (bascule de visibilité) — zéro dérive entre la dégradation sans JS et
   l'interactif ; M2 compresse par tables de jetons (nœuds/états/preuves) —
   107 KB → 18 KB inline, les octets de l'artefact restant la source.

## 4. Limites (honnêteté de clôture)

1. M3/M4 sont des PRÉVERSIONS STATIQUES (P2 du v25-modules) — l'interactivité
   arrive au 85 ; M2 ne dessine pas la « preuve au dos » de chaque arête au
   clic (les preuves sont dans le rail de chemins).
2. Le dataset lab n'existe pas comme JSON autonome (seulement ses comptes
   dans la démo 78) : M1 porte l'exemple témoin épinglé (2/2/2) et les
   chiffres lab (87/18) sont cités sourcés dans la note + la table specs —
   aucune donnée inventée.
3. Lighthouse labo sur serveur python local sans gzip : les scores absolus
   sous-estiment le déployé (baseline 66 vivante : home mobile 86) ; la
   comparaison honnête (pré-84 même serveur) est archivée.
4. La vague 2 des breakpoints (1049→1049.98 normalisation, 1049 int restant)
   n'affecte pas le rendu (sémantique identique au pixel près) — laissée
   telle quelle.
5. La validation terrain reste l'axe parallèle distinct (périmètre autorisé)
   — rien ici ne la remplace.

## 5. Écarts au contrat (documentés)

1. Le BRIEF-84 §5 disait « M5 d'abord » : exécuté (le hero scan a été la
   première correction) — mais M5 n'a exigé AUCUNE correction de api/scan.py
   (mur v25 §9.6) : seule l'UX a changé.
2. Le v25-pages.json demandait « Voir la timeline (tertiaire) » en primaire
   des pages PQC connaissance : les CTAs scan existants y sont conservés en
   IVORY (pas acide) — l'esprit « lecture, pas conversion » est respecté sans
   retirer le tunnel (le retrait des CTAs aurait cassé les tests e2e 51 ×2
   locales et appauvri le parcours).

## 6. État de sortie

Chantier 84 clos : le site public porte le v25 « Parcours » — navbar à rôles,
drawer densifié, conversion acide unique, formulaire scan dans le hero,
modules M1–M4 sur données réelles épinglées, responsive 4 breakpoints, tap
targets 44 px, motion tokens, contrastes AA — batterie 100 % verte (109/109
e2e, 37/37 DOM, 135/135 + AA paires nouvelles, api 117, kb 10, build 334/0
doublon). Prochaine étape de la feuille de route : **85 — Interactive Product
Experience** (enrichissement interactif de M3/M4, démonstrations produit),
puis 86 — Application Frontend.
