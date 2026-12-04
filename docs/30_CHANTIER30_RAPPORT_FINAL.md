# Chantier 30 — Harch Cryptographic Intelligence & Post-Quantum Readiness : rapport final

**Date :** 2026-12-03 · **Mandat :** lancer la branche de spécialisation « Cryptographic Intelligence & Post-Quantum Readiness » — une vraie branche du site et de l'offre, pas une fonctionnalité — avec un objectif défensif explicite : savoir où l'organisation dépend de RSA et des autres mécanismes cryptographiques, classer ces risques, et préparer la transition. Ne jamais présenter la recherche théorique comme une capacité d'attaque.

## Résultat attendu, vérifié

> Un visiteur professionnel arrive sur harchsecurity.tech, comprend que Harch construit une branche de spécialisation cryptographique, trouve les références qui la légitiment (NIST IR 8547, FIPS 203/204/205), voit une offre pilote honnête, et peut engager la conversation — sans qu'aucune promesse ne dépasse ce qui existe.

| Étape du visiteur | Ce qui existe maintenant | Où |
|---|---|---|
| Découvrir la branche | Méga-menu produits (bande de fermeture), méga Ressources, footer Navigate/Naviguer | Toutes pages |
| Comprendre le périmètre | Hub de division : les 6 chantiers numérotés 01–06 (découverte, risque, préparation PQC, agilité, laboratoire, rapports) | `/crypto-intelligence` EN/FR |
| Voir le produit visé | Harch CryptoMap : badge « Concept — en développement, prototype de laboratoire », 5 questions qu'il answered, périmètre de l'inventaire | `/crypto-intelligence` |
| Vérifier les faits | Timeline « telle que publiée » : FIPS 203/204/205 (août 2024), HQC (mars 2025), EO 14412 + OMB M-26-15 (juin 2026), IR 8547 final (27 octobre 2026), 2030/2031/2035 | `/crypto-intelligence` |
| Vérifier l'intégrité | Charte de séparation recherche/commerce en 4 règles ; FAQ « S'agit-il de casser RSA ? » | `/crypto-intelligence` |
| Engager | « Start a readiness review » → page service avec périmètres inclus/exclus/prérequis + statut | `/services/pqc-readiness` EN/FR |
| Approfondir | 2 articles (IR 8547 décrypté ; inventaire cryptographique) + 6 définitions glossaire famille Cryptographie | `/blog`, `/resources/glossary` |

## Les cinq axes, ce qui a été fait

### 01 — La page branche (hub de division)
- **Nouvelle page `/crypto-intelligence` EN/FR** (render `render_crypto_division` dans `build_v4.py`, données `site_data_crypto.py`) : hero scène « night », bandeau de statut honnête « In development — specialized branch », prose « Pourquoi maintenant » (faits sourcés), **6 chantiers numérotés 01–06** (numéros mono `.crypto-n`), bloc **Harch CryptoMap** avec badge concept, périmètre d'inventaire (5 lignes), **timeline des dates publiées** (7 jalons, chacun traçable à une publication publique), **charte de séparation** recherche/commerce, **7 critères de réussite** numérotés, 3 cartes d'engagement, FAQ 6 questions (JSON-LD `FAQPage`), références associées (3 définitions + 2 articles).
- La branche est **hors des 7 domaines du programme** volontairement : c'est une spécialisation au-dessus du catalogue, pas un 8e domaine — conformément au choix stratégique (branche, pas fonctionnalité).

### 02 — L'offre commerciale honnête
- **10e service : « Post-Quantum Readiness Review » / « Revue de préparation post-quantique »** (`/services/pqc-readiness` EN/FR) au format chantier 24 : périmètres **inclus** (atelier de cadrage, inventaire sur périmètre autorisé, classement des risques, priorités alignées NIST IR 8547, rapport écrit), **exclus** (toute tentative de casser un mécanisme — « this service is defensive », mise en œuvre de la migration, certifications produits), **prérequis** (autorisation écrite, propriétaires nommés, vue des données à confidentialité > 2030).
- Statut « In development — design walkthroughs » hérité du bandeau services : l'offre est présentée comme pilote à périmètre défini, jamais comme un service en exploitation.

### 03 — Le socle documentaire
- **6 termes de glossaire** (44 → **50 termes**, nouvelle famille « Cryptographie » / « Cryptography ») : cryptographie post-quantique, agilité cryptographique, ML-KEM, CBOM, harvest-now-decrypt-later, NIST IR 8547. Compteurs autrefois codés en dur (« 44 terms, 12 families ») passés en **calcul dynamique** (4 occurrences corrigées).
- **2 articles EN/FR** (8 au total) : « NIST IR 8547 is final: what the 2030 and 2035 deadlines actually say » (cat. conformité) et « Cryptographic inventory: where RSA actually hides in a modern enterprise » (cat. architecture) — chaque date et chaque affirmation provient des publications NIST/CSA vérifiées ; contenus liés (`POST_RELATED`) vers la branche, le service et les définitions.
- **Faits vérifiés avant publication** (sources : nist.gov, csrc.nist.gov, note CSA du 30/10/2026) : IR 8547 final publié le 27/10/2026 ; dépréciation de **tous** les algorithmes à clé publique vulnérables après 2030 quelle que soit la taille de clé (durcissement par rapport au brouillon de nov. 2024 qui ne visait que le 112 bits) ; interdiction après 2035 ; échéances fédérales 31/12/2030 (établissement de clé) et 31/12/2031 (signatures) pour HVA et systèmes à fort impact ; ML-KEM-768 par défaut ; hybrides permis ; TLS 1.3 au 02/01/2030 ; SHA-1 interdit après 2030 dans les modules validés FIPS ; CBOM CISA dirigé par l'EO 14412.

### 04 — Maillage et découvrabilité
- **Méga-menu Produits** : la bande de fermeture porte désormais deux liens — « All products (A–Z) » + « Cryptographic Intelligence ↗ » (même anatomie que le méga Solutions).
- **Méga Ressources** (colonne Apprendre/Learn) + **footer Navigate/Naviguer** (toutes les pages, EN/FR).
- **Accueil** : le widget blog flottant du hero et la première carte « News and resources » pointent vers l'analyse IR 8547 (la plus récente) ; hub blog « Read more » idem.
- **Sitemap** : URLs EN/FR de la branche, du service, des articles et des termes, avec clusters hreflang ; **index de recherche** étiqueté « Cryptographic Intelligence » (294 entrées).
- Crawl automatique : **63 liens internes** de la page branche vérifiés < 400.

### 05 — Qualité : E2E, régressions, VLM
- **`scripts/e2e_chantier30.py` : 51/51** — desktop 1280×800 et mobile 375×667 :
  - 16 pages × 2 locales (32) : h1, 0 erreur console, 0 requête 4xx/5xx, overflow horizontal 0 px ;
  - hub EN/FR : statut, 6 chantiers numérotés, badge concept, timeline (2024/2030/2035/8547), charte, 7 critères, FAQ ≥ 6, hreflang, JSON-LD valide ;
  - **intégrité défensive** : la page affirme explicitement « We do not attempt to break » / « Nous ne tentons pas de casser » ;
  - service : périmètres inclus/exclus défensif/prérequis + JSON-LD `Service` ;
  - maillage : méga (EN/FR), footer, hubs services (10e prestation), home → article, compteurs dynamiques ;
  - sitemap : 9 URLs attendues présentes ; crawl complet des liens internes.
- **Régressions** : `test_build.sh` OK (**296 pages** from scratch, parité EN/FR 147/147) ; `e2e_critical_paths.py` **37/37** ; `e2e_chantier24.py` **29/29**.
- **VLM (audit visuel)** : page branche EN **82 → 88/100** après unification du gabarit des titres de sections (eyebrows locaux retirés, classe `reveal` partout — convention du site) ; version FR **91/100** (accents, guillemets, aucune coupure). Corrections appliquées sur retours VLM.
- **Lisibilité du hero d'accueil (audit VLM capture réelle) : ~68 → 85/100** — voile progressif `linear-gradient` derrière la copie du hero (la tagline mono passait mal sur les zones de ciel clair de la tempête de sable), ombres de texte sur titre/tagline/preuves, switch de langue du header renforcé (fond .32 → .66 + bordure marquée). Les constats « sections vides 03/05 » de la capture full-page initiale étaient des **artefacts de lazy-load** (vérifié en scroll réel : les 6 cartes outcomes chargent) — aucune modification du DOM en découlé.

## Preuves d'exécution

| Artéfact | Emplacement | Résultat |
|---|---|---|
| Suite E2E chantier 30 | `scripts/e2e_chantier30.py` → `qa/e2e_chantier30.json` | 51/51 |
| Suites E2E de régression | `qa/e2e_report.json`, `qa/e2e_chantier24.json` | 37/37, 29/29 |
| Test de build | `scripts/test_build.sh` | OK (296 pages, parité 147/147) |
| Données de la branche | `site/src/harch/site_data_crypto.py` | EN/FR complet |
| Audit VLM | captures + verdicts (82→88 EN, 91 FR, hero 68→85) | appliqués |

## Intégrité éditoriale

- Aucun fait inventé : chaque date de la timeline et des articles est traçable à une publication publique (NIST IR 8547 final 27/10/2026 ; FIPS 203/204/205 août 2024 ; EO 14412 22/06/2026 ; OMB M-26-15 24/06/2026 ; sélection HQC mars 2025).
- Harch CryptoMap est présenté comme **concept en développement, prototype de laboratoire** — jamais comme un produit disponible.
- La **séparation recherche/commerce** est dans la page elle-même (charte en 4 règles) : aucun résultat théorique présenté comme capacité opérationnelle, aucune affirmation d'avoir cassé/affaibli un cryptosystème, expériences en environnement isolé, engagements commerciaux sous autorisation écrite.
- Aucun client, certification, référence ou partenaire inventé.

## Limites et suites possibles

- Le hub décrit la **méthodologie** et le **concept** ; le moteur d'inventaire Harch CryptoMap reste à construire (critère de réussite n°1) — la page le dit explicitement.
- La timeline cite les dates fédérales américaines sans les projeter sur d'autres juridictions : la FAQ explique le passage par la chaîne d'approvisionnement, sans inventer d'équivalent marocain/européen.
- Suite naturelle : prototype CryptoMap sur infrastructure de laboratoire, puis passer les 7 critères de réussite en checklist publique cochable au fil des chantiers.
- La page branche n'entre pas dans le comparatif produits (choix : branche ≠ 8e domaine) ; si l'offre se densifie, un groupe « Cryptographic Intelligence » dans le catalogue pourra se discuter.
