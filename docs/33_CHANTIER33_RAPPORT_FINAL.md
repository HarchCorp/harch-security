# Chantier 33 — Graphe de dépendances, QA live et documentation : rapport final

**Date :** 2026-12-03 · **Mandat :** compléter le critère n°2 de la branche
Cryptographic Intelligence — le graphe de dépendances système, jalon moteur
hérité du rapport du Chantier 32 — puis passer la QA live du site corporate
et mettre à jour la documentation de l'écosystème en conséquence.

## Ce qui a été exécuté

### 1 — `harch-crypto-engine` v0.2.0 (le graphe de dépendances)

- Nouveau module `harch_crypto/dependency.py` : graphe
  « harch-crypto-dependency-graph/1.0 » reliant systèmes métier → actifs →
  algorithmes via **5 types d'arêtes à preuve** — `protects` (issu du
  registre validé client), `key_match` et `serves` (par empreinte SPKI
  SHA-256), `issued_by` (correspondance DN émetteur == sujet, l'AC étant
  présente à l'inventaire — jamais de nœud AC inventé), `uses_algorithm`
  (depuis l'inventaire).
- **Chaînes d'impact de dépréciation** : une par couple (système ×
  algorithme vulnérable au quantique) atteignable, meilleur chemin,
  échéance 2030 (NIST IR 8547) ; score et raisons repris **mot pour mot**
  du moteur de risque existant — jamais recalculés dans le module graphe.
- CLI : `harch-crypto graph` ; rapport JSON : clés additives `graph` +
  `chains` (consommateurs existants inchangés) ; rapport Markdown :
  section « Dependency chains ».
- Fixtures laboratoire : une AC racine de labo (RSA-3072) signe désormais
  les feuilles RSA — la traversée PKI (certificat → AC → algorithme) est
  démontrable sur le jeu de démonstration.
- Vérifié : **36 tests unitaires** (22 repris + 14 nouveaux), **selftest
  laboratoire 31/31** (contre 18 auparavant), **zéro dérive de score** sur
  les actifs préexistants. **Critère n°2 du Chantier 30 : fait.**
- Correctif post-push : la CI GitHub (openssl 3.0.x) échouait sur un seul
  contrôle — les DN subject/issuer sont désormais normalisés à l'analyse
  (`norm_dn` : openssl 3.0.x imprime « CN = x », 3.4+ « CN=x ») ; +2 tests
  unitaires de normalisation (38 au total), selftest 31/31 re-vérifié,
  dataset de démonstration inchangé (la normalisation est inopérante sur le
  format compact local).

### 2 — `harch-cryptomap` v0.2.0 (la section graphe)

- Nouvelle section « Dependency graph » dans /demo : bandeau KPI, diagramme
  SVG en couches fait main (surlignage des algorithmes vulnérables au
  quantique), liste dépliable des chaînes groupées par système, export
  `graph.json`.
- `src/lib/graph.ts` (parsing + utilitaires purs) ; sous-section ajoutée à
  la page méthodologie de l'application.
- Dataset de démonstration régénéré depuis le moteur : **34 nœuds, 33
  arêtes** (`protects` 10, `uses_algorithm` 16, `key_match` 4, `issued_by`
  2, `serves` 1), **9 chaînes**, chaîne n°1 `sys:legacy-cardholder-data-flows`
  à **132**.
- Vérifié : **18/18 tests** (15 nouveaux), lint/typecheck/build verts,
  parité TS/Python maintenue item par item, **0 px de débordement mobile**
  sur toutes les routes, verdict VLM sur la section : **SECTION-OK**.

### 3 — QA live du site corporate (audit VLM, 12 pages)

Audit VLM des 12 pages clés en production, notes 58–76 sur une grille
impitoyable. Deux défauts confirmés et mesurés, corrigés dans ce chantier ;
tout le reste passe au triage — faux positifs démontrés, artefacts de
capture, avis subjectifs différés.

| Verdict | Constat | Décision |
|---|---|---|
| **Confirmé et corrigé (2)** | Titres des cartes blog masqués par CSS (`display:none`, pass 16 de SCR-009) — deux audits VLM indépendants jugent le hub inutilisable sans titres | SCR-009 **amendé** : titres rétablis sous l'image (1.0625rem, marges latérales 1.15rem), image dominante et deux badges conservés ; la tuile sombre retrouve son titre (sa description d'une ligne restait visible) |
| | Grille écosystème 3+1 orpheline : 4 cartes en 3 colonnes, 4ᵉ carte orpheline + 2 cellules vides (mesuré en production : 3 colonnes ~441 px, 4ᵉ carte 253 px contre 275 px) | Passage en **2×2** à partir de 1050 px (classe `.cards-2` existante), 1 colonne en mobile conservée ; **badges d'état alignés** sur la même ligne de base malgré des descriptions de longueurs différentes (flex column + `margin-top:auto`) |
| **Faux positifs mesurés (4)** | Contraste du copyright 5,18:1 | **PASS WCAG AA** — mesuré dans le DOM, pas un défaut |
| | « Dead zone » page about (~90 px) | Espacement intentionnel, pas un défaut |
| | Toast « Copied » | Artefact de capture |
| | « five domains » | Contredit le code — seuls « five phases/stages » existent |
| **Artefacts de capture (non-défauts)** | Barre de navigation collée capturée en pleine page ; mega-menu ouvert au survol ; collisions hero | Propres au mode de capture, pas au site servi |
| **Différés (subjectifs, backlog)** | Rythme d'espacement ; équilibre des colonnes footer ; placement des CTA hero ; densité du texte mobile | Ajoutés au backlog (docs/09_BACKLOG.md) |

Plus : `/en/capabilities` renvoie 404 mais n'existe ni dans le sitemap ni
dans aucun lien du site — URL obsolète de la liste de capture, pas un
défaut.

### 4 — Mises à jour de contenu (les deux locales)

- **Critère n°2** : « Partiel » → « Fait · v0.2.0 » (EN : « Done · v0.2.0 »)
  — le texte énonce ce que le graphe fait (cinq types d'arêtes à preuve,
  chaînes de dépréciation, testé, export JSON), sans adjectif marketing, en
  reprenant le style des entrées voisines.
- **Badges écosystème** : moteur et application passés à v0.2.0, claims
  « CI green / CI verte » conservés (la CI est passée aujourd'hui sur les
  deux dépôts) ; cartes lab et docs inchangées.

### 5 — Documentation écosystème (harch-crypto-docs)

- **ADR-E006** (nouveau) : le modèle du graphe — 3 types de nœuds, 5 types
  d'arêtes à preuve, jamais d'arête inférée ; scores repris verbatim du
  moteur de risque ; déterminisme ; alternatives écartées (arêtes inférées,
  CBOM comme porteur du graphe — le CBOM reste un export).
- **methodology/dependency-graph.md** (nouveau) : les 5 types d'arêtes et
  leurs règles de preuve, le modèle de nœuds, la sémantique des chaînes
  (impact métier de la dépréciation quantique, échéance 2030 pour les
  familles à clé publique vulnérables, score = celui de l'actif terminal au
  moteur de risque), les deux exemples traités (chaîne directe à 132 ;
  traversée AC à 107), déterminisme et contrôle de changement.
- **operations/deployment.md** : DNS **vérifié en place** le 2026-12-03 —
  les enregistrements A de app/lab/docs pointent vers l'anycast Vercel
  (216.198.79.65 / 64.29.17.65 observés) ; les handshakes TLS sont rejetés
  parce qu'aucun projet Vercel ne revendique encore ces domaines. Actions
  restantes réduites à **créer les 3 projets Vercel** (~10 minutes) ; les
  spécifications d'enregistrements sont conservées pour référence.
- **README.md / architecture.md** : moteur v0.2.0, graphe de dépendances
  ajouté aux sorties du moteur (`graph.json` à côté de `report.json`),
  ligne de changelog 0.2.0.

## Preuves d'exécution

| Artéfact | Emplacement | Résultat |
|---|---|---|
| Moteur — tests unitaires | `harch-crypto-engine` CI | 36/36 (22 repris + 14 nouveaux) |
| Moteur — selftest laboratoire | `harch-crypto-engine` CI | 31/31 (contre 18 auparavant) |
| Moteur — dérive de score | avant/après v0.2.0 | zéro dérive sur les actifs préexistants |
| Application — tests | `harch-cryptomap` CI | 18/18 (15 nouveaux) |
| Application — parité TS/Python | `harch-cryptomap` CI | item par item (score, rang, échéance, raisons) |
| Application — audit visuel de la section | VLM | SECTION-OK ; 0 px de débordement mobile |
| Site corporate — audit live | VLM, 12 pages | notes 58–76 ; triage : 2 corrigés, 4 faux positifs mesurés, artefacts de capture, différés au backlog |
| Site corporate — build | `scripts/test_build.sh` | 296 pages, parité EN/FR (147 + 147 fichiers), 11/11 URLs servies |
| Documentation — liens internes | `harch-crypto-docs` CI | tous résolus (vérifié localement) |

## Intégrité éditoriale

- Aucun fait inventé : chaque nombre du graphe (34 nœuds, 33 arêtes, 9
  chaînes, scores 132 et 107) vient du dataset régénéré par le moteur ;
  l'échéance 2030 est celle de NIST IR 8547 ; les adresses anycast observées
  sont datées du jour de la vérification.
- Les scores des chaînes ne sont jamais recalculés : le module graphe
  reprend ceux du moteur de risque — chaque priorité reste décomposable
  devant un conseil.
- Le registre honnête du site est conservé : les sous-domaines restent
  « déploiement en cours » tant qu'ils ne servent pas 200 ; le moteur et
  l'application restent des prototypes de laboratoire, dits comme tels.
- SCR-009 est amendé, pas réécrit : l'historique des passes reste dans le
  CSS ; le bloc Chantier 33 documente l'amendement et sa raison.

## Limites et suites

- **Sous-domaines** : le DNS est déjà en place (vérifié) — il reste à
  créer les 3 projets Vercel et à assigner les domaines (~10 minutes,
  procédure exacte dans `harch-crypto-docs/operations/deployment.md`).
  Ensuite, un commit de contenu retourne les liens de la page de branche.
- **Backlog (nouveau)** : nettoyage de l'arborescence Next.js morte dans
  `harch-security` (`src/`, `prisma/`, configurations associées) — le site
  vivant est le générateur statique `build_v4.py` ; un audit des
  tests/scripts qui la référencent est requis d'abord.
- **Backlog (design, différé)** : rythme d'espacement, équilibre des
  colonnes footer, placement des CTA hero, densité du texte mobile sur la
  page crypto.
