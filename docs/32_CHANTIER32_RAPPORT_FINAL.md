# Chantier 32 — Écosystème Cryptographic Intelligence : rapport final

**Date :** 2026-12-03 · **Mandat :** donner à la branche Cryptographic
Intelligence l'architecture qu'elle mérite — des dépôts dédiés, des
frontières explicites, le site corporate indépendant des internals produit,
la séparation recherche/commerce rendue structurelle — en application de
l'autorité architecturale déléguée (repositories, sous-domaines,
infrastructure).

## Décision d'architecture

La branche vivait entière dans ce dépôt (site corporate auto-déployé en
production). Trois cycles de vie étaient couplés : communication,
ingénierie produit, recherche. **Décision : éclater en cinq dépôts à
frontières explicites**, documentée dans la série ADR-E (harch-crypto-docs) :

| Dépôt | Rôle | Cible de déploiement |
|---|---|---|
| `harch-security` (celui-ci) | Site corporate + offre de service | `harchsecurity.tech` (en ligne, inchangé) |
| `harch-crypto-engine` | Moteur de découverte + risque + rapports (Python, stdlib seule) | bibliothèque/CLI (rien à déployer) |
| `harch-cryptomap` | Application produit (tableau de bord) | `app.harchsecurity.tech` (déploiement en cours) |
| `harch-crypto-lab` | Laboratoire de recherche mathématique | `lab.harchsecurity.tech` (déploiement en cours) |
| `harch-crypto-docs` | Gouvernance de l'écosystème : ADR, méthodologie, runbooks | `docs.harchsecurity.tech` (déploiement en cours) |

Justifications complètes : ADR-E001 (éclatement multi-dépôts), E002 (moteur
Python stdlib), E003 (dataset commis + port TypeScript testé par parité),
E004 (séparation recherche structurelle), E005 (plan de sous-domaines) —
y compris les extensions **écartées** pour l'instant (dépôt API séparé,
status page).

## Ce qui a été exécuté

### 1 — `harch-crypto-engine` v0.1.0 (extraction)
- Prototype `cryptomap/` extrait en paquet Python (`harch_crypto/` :
  discovery, risk, report, cli), `pyproject.toml`, CLI `harch-crypto`
  (scan / tls / report / version), sans changement fonctionnel des
  collecteurs ni du moteur de risque.
- Tests : **22 tests unitaires** (base de connaissances, classification,
  scoring, ordre, CBOM, sections du rapport) + **selftest laboratoire
  18/18** (fixtures → scan → TLS vivant éphémère → risque → rapports).
- Export de dataset de démonstration portable (`lab://`) pour
  l'application produit ; CI GitHub Actions sur Python 3.9–3.12.

### 2 — `harch-cryptomap` v0.1.0 (application produit)
- Next.js 16 + TypeScript + Tailwind 4 : `/` (présentation produit, statut
  honnête), `/demo` (tableau de bord : KPI d'exposition, familles
  d'algorithmes, file de priorité justifiée triable/filtrable/dépliable,
  **réglage de contexte en direct**, registre de dépendances, exports
  JSON/Markdown/CBOM), `/methodology` (moteur documenté : poids, base de
  connaissances, calendrier NIST), `/api/lab/<fichier>` (dataset en HTTP,
  allow-list).
- `src/lib/risk.ts` : **port TypeScript du moteur Python**, parité
  vérifiée par tests (chaque score, rang, échéance et justification
  reproduits item par item sur le dataset commis) + test de déterminisme.
- Système de design maison (échelle d'encre + ivoire + acide, Inter +
  Space Mono, eyebrows mono).
- Vérifié : typecheck, lint, tests 3/3, build, E2E navigateur (dépliage
  des lignes, recompute du tuner 132→120 conforme aux poids documentés),
  **0 px de débordement mobile** sur les trois pages, **3 passes d'audit
  VLM** appliquées (donut corrigé : palette catégorique par famille + jeu
  entre segments ; colonne tuner équilibrée ; seuils de score explicités ;
  en-tête responsive).
- CI : lint + typecheck + tests de parité + build à chaque push.

### 3 — `harch-crypto-lab` (laboratoire, séparé structurellement)
- Charte du laboratoire (les 4 règles, avec application et enforcement),
  protocole d'expérience (données auto-générées, aucun système tiers,
  aucun output en forme de capacité).
- 5 notes de recherche sourcées : fondements RSA (prouvé vs supposé),
  état de l'art de la factorisation (courbe publique : RSA-250, 829 bits,
  2020), algorithme de Shor et menace quantique (estimations publiées de
  ressources, HNDL), calendrier des normes PQC, directions de recherche —
  dont **les questions que nous ne poursuivons pas, énoncées publiquement**.
- 2 expériences isolées stdlib (crible + Miller-Rabin sur entiers
  auto-générés ; registre public rendu en données) ; page statique
  `lab.harchsecurity.tech` (zéro build).

### 4 — `harch-crypto-docs` (gouvernance)
- `architecture.md` (carte de l'écosystème, l'unique chemin de données
  inter-dépôts, topologie de déploiement, ce qui n'a volontairement pas
  changé), ADR-E001→E005, `methodology/risk-engine.md` (chaque signal,
  chaque poids, l'exemple traité à 132 décomposé, contrôle de changement),
  `methodology/nist-ir-8547.md` (référence des dates publiées),
  `operations/deployment.md` (**les autorisations restantes exactes** :
  3 projets Vercel + 3 enregistrements DNS, ~15 minutes de manipulations
  propriétaire), `operations/runbook.md`, charte de séparation
  inter-dépôts ; page statique `docs.harchsecurity.tech` ; CI de
  structure et de liens.

### 5 — Ce dépôt (site corporate)
- **`cryptomap/` supprimé** (déplacé vers harch-crypto-engine, historique
  préservé) — une seule source de vérité pour le moteur.
- Page de branche : nouvelle section **« The ecosystem / L'écosystème »**
  (4 cartes dépôts, liens externes, badges d'état réels : v0.1.0 · CI verte /
  déploiement en cours / recherche · non opérationnel) + note d'honnêteté ;
  intro CryptoMap et critère n°1 mis à jour (dépôt dédié, testé à chaque
  changement) — le badge « Concept — prototype de laboratoire » reste
  inchangé.
- README : l'écosystème documenté, le renvoi vers les dépôts dédiés.

## Preuves d'exécution

| Artéfact | Emplacement | Résultat |
|---|---|---|
| Moteur — tests unitaires | `harch-crypto-engine` CI | 22/22 |
| Moteur — selftest laboratoire | `harch-crypto-engine` CI | 18/18 |
| Application — parité TS/Python | `harch-cryptomap` CI | 3/3 (score, rang, échéance, raisons — item par item) |
| Application — audit visuel | passes VLM ×3 | défauts corrigés, 0 overflow mobile |
| Docs — liens internes | `harch-crypto-docs` CI | tous résolus |
| Site corporate | `scripts/test_build.sh` + `scripts/e2e_chantier30.py` | 296 pages, 51/51 |
| Commits | les 5 dépôts | signés GPG, vérifiés GitHub |

## Intégrité éditoriale

- Aucun fait inventé : chaque date reste traçable à une publication
  publique ; la séparation recherche/commerce est passée d'éditoriale à
  **structurelle** (dépôts séparés, aucun code partagé, charter
  inter-dépôts).
- Les sous-domaines app/lab/docs sont présentés « déploiement en cours »
  tant que DNS et projets Vercel ne sont pas créés — les dépôts font foi.
- Harch CryptoMap reste un prototype de laboratoire : le site le dit,
  l'application le dit (badge sur chaque page), la documentation le dit.

## Limites et suites

- **Autorisations restantes (propriétaire du compte)** : création des 3
  projets Vercel + 3 enregistrements DNS — procédure exacte dans
  `harch-crypto-docs/operations/deployment.md`. Aucune variable
  d'environnement n'est requise.
- Le graphe de dépendances système (critère n°2 « Partiel ») reste le
  prochain jalon moteur ; le CBOM et le registre d'actifs en sont le
  substrat v0.1.
- Une fois les sous-domaines en ligne : mettre à jour les liens de la page
  de branche des dépôts GitHub vers les URLs (un commit de contenu).
