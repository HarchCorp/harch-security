# CHANTIER 118 — RAPPORT QA

**Mandat fondateur** : « Concentre-toi sur un seul produit, rends les arguments
réels — des arguments qu'on doit créer. Pourquoi mes taux et prix sont
affichés ? C'est à toi de décider. Un seul type de compte. Comment tout se
gère de A à Z — la connexion, la première connexion, la création de compte,
le marketing, tout. Crée une map, cartographie la zone, dessine le chemin par
lequel on les fait passer. Le SEO avec autant de subagents que nécessaire —
recommandés par Gemini, ChatGPT, Claude ; premiers sur 100 % des recherches.
Vercel, GitHub, 100 % des commits signés. Screenshot + VLM, parfait. »

Date : 2026-12-21 · Repo : HarchCorp/harch-security · Déployé par push `main`.

## 1. Périmètre livré

### 1.1 LA CARTE (le document fondateur — écrit AVANT d'implémenter)

`docs/CHANTIER-118/A2Z-MAP.md` — le diagnostic complet (le site, les canaux,
la douleur validée Reddit, la position concurrentielle, les déficits mesurés
par les audits VLM), LA DÉCISION (un type de compte : le **Compte
Recensement** ; les prix publiés — Scanner 0 €, compte 0 € ≤ 5 hôtes puis
9 €/mois par bloc de 25, évaluations 1 900/4 900/12 500 € ; le mur = le 6e
hôte), LE CHEMIN (10 étapes, publié sur /get-started#path), LA MACHINE
SEO/GEO (rapports 01–04), le CYCLE DE VIE du compte A→Z (§5) et le plan
d'implémentation. Quatre rapports de recherche subagent (2026-12-21) dans
`/home/z/my-project/harch-seo/` : GEO/LLM (55 URLs vérifiées), SEO
programmatique, mots-clés/concurrence EN+FR, comptes/pricing.

### 1.2 Les prix au premier viewport (LE correctif demandé)

- Audit VLM du 2026-12-21 (hérité) : « PUBLISHED FIXED FEES » sans AUCUN
  chiffre au premier écran de /pricing — le hero plein écran cachait la
  grille du chantier 115.
- Correctif : **bandeau de prix DANS le hero** (`hero(promo=…)`) — trois
  cellules : Scanner **€0** · Census account **0 → €9 /month** · Baseline
  **€1,900**. Section « Census account » ancrée `#census` (le mur du 6e hôte
  pointe là). VLM re-audit : **PASS** — « les trois prix, les CTA et le
  titre entièrement visibles, lisibles » (qa/chantier118/vlm_pricing.json).

### 1.3 LE Compte Recensement — le cycle de vie réel, testé de bout en bout

- `/account` + `/account/estate` (EN/FR, `noindex,follow` assumé, hors
  sitemap par design — la batterie apprend l'exemption).
- Coffre local (localStorage `harch.census.v1`), export/import de fichier de
  parc signé, enregistrement serveur minimal via `api/lead.py`
  (topic `signup` ajouté à ALLOWED_TOPICS), zéro mot de passe — l'honnêteté
  est écrite sur la page.
- Dashboard : bandeau de synthèse (hôtes / expiration la plus proche / QV /
  hybride PQ — JS, données réelles), tableau du parc (comptes à rebours,
  verdicts, X25519MLKEM768 ✓, Re-scan/Remove), score de parc → évaluation,
  suggestions crt.sh, exports **.ics** (J-30/14/7/1/J-J dans le calendrier de
  l'opérateur — zéro serveur), CSV, JSON, compteur **N/5**, mur au 6e hôte.
- **E2E exécuté en navigateur réel** (serve_dev + les VRAIS modules API via
  `scripts/serve_with_api.py`) : signup Jane Operator → redirection estate →
  ajout harchsecurity.tech/github.com/lemonde.fr → scans réels (74/38/85
  jours, verdicts mesurés, 2× PQ-hybrid ✓) → tentative du 6e hôte :
  mur affiché « Your 6th host opens a block » + compteur « 5/5 ». Zéro erreur
  console sur chaque étape (qa/chantier118/captures/).

### 1.4 La falaise naturelle dans le scanner

Blocs « SAVE THE ESTATE » dans le panneau de résultat — position corrigée
après audit : **juste après le verdict, AVANT le tableau des findings**
(VLM pleine page : PASS — « bien placé entre le verdict et le tableau »).
Les hôtes scannés sont portés vers `/account?hosts=…` (pré-remplissage).

### 1.5 L'Index PQC Harch — MESURÉ, pas écrit (la machine GEO)

- `scripts/measure_pqc_index.py` : re-scan des 42 sites phares FR/EU/global
  avec le scanner de PRODUCTION (`api/scan.py: scan_host`) — 40/42 mesurés,
  29/40 négocient déjà l'hybride X25519MLKEM768, 36/40 TLS 1.3, médiane
  83 jours avant expiration. Les 2 échecs (boursorama.fr, socgen.com) sont
  NOMMÉS avec leur erreur — rien n'est inventé. Données commises dans
  `data/pqc-index/measurements.json` ; le build NE SCANNE RIEN
  (déterministe, hors-ligne).
- `/pqc-index` (EN/FR) : stats au dénominateur expliqué (« 40/42 sites
  answered on measurement day — the misses are named »), tableaux par
  région, méthodologie, politique de retrait, JSON-LD `Dataset`.
- **80 profils d'hôtes** `/en/tls/<hostname>/` + `/fr/tls/<hostname>/` :
  faits mesurés datés, verdict lu des mesures, CTA re-scan en direct
  (pré-rempli `?host=`) + Census. VLM : **PASS** (« diagnostique → action,
  méthodologiquement crédible »).
- Deux bugs réels corrigés au passage dans `api/scan.py` : le SAN
  (`subjectAltName` est un tuple de paires — l'ancien accès `.get("DNS", [])`
  échouait silencieusement → toujours []) ; vérifié : lemonde.fr 1 SAN,
  lefigaro.fr 20 SANs.
- Anti-thin-content (rapport 02) : pages générées depuis des données mesurées
  uniques + date + glossaire réel (liens vérifiés par la batterie) ; jamais
  de page pour un hôte non mesuré.

### 1.6 LE CHEMIN publié

`/get-started#path` : les 10 étapes du parcours (chaque rangée : ce que le
visiteur reçoit, ce que l'entreprise gagne — le tunnel entier, en clair).
Idiome rangée-index /0.01 du chantier 91.

### 1.7 La couche SEO/GEO

- `robots.txt` : politique explicite — 13 crawlers d'IA nommés et AUTORISÉS
  (GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot/‑User, ClaudeBot/
  Claude-User/Claude-SearchBot, Google-Extended, Applebot-Extended, Amazonbot,
  CCBot, Meta-ExternalAgent) — être dans les corpus ET les index RAG.
- `llms.txt` à la racine : le scanner, le compte, les prix PUBLIÉS, les faits
  copiables (FIPS 203/204/205 du 2024-08-13 ; RSA/ECC dépréciés après 2030,
  interdits après 2035 — NIST IR 8547), sans illusion (Google ne le lit pas ;
  coût ~0, gain marginal — rapport 01).
- JSON-LD `SoftwareApplication` (`offers.price: 0`) sur /pqc-scan ;
  `Dataset` sur /pqc-index.
- Titres/metas du scanner branchés sur les requêtes prioritaires
  (harch-seo/03) : EN « Free TLS scanner — post-quantum readiness check »,
  FR « Scanner TLS gratuit — vérification post-quantique ».
- Fil d'Ariane du scanner corrigé : « Home / Post-quantique / Scan »
  (l'ancien « Home / Pricing » sur une page gratuite — contradiction VLM).
- Sitemap : +86 URLs (index 0.9, profils 0.7), hreflang EN/FR/x-default via
  le mécanisme v4 existant — 436 URLs totales, 0 doublon.

## 2. Preuves

| Preuve | Résultat |
|---|---|
| Batterie `test_build.sh` (rebuild from scratch) | **OK** — 444 pages, parité 221, sitemap 436/0 doublon, 22/22 URLs (dont /llms.txt, /en/pqc-index, /en/tls/google.com, /en/account, /en/account/estate) |
| `scripts/test_api_scan.py` | **43/43** (dont KEX : harchsecurity.tech = PQ hybrid, github.com = classical) |
| `scripts/test_api_lead.py` | **22/22** (topic signup accepté) |
| E2E navigateur réel (serve_with_api) | signup → estate → 3 scans réels → mur au 6e hôte — 0 erreur console |
| VLM /pricing premier viewport | **PASS** — les trois prix lisibles |
| VLM scanner pleine page | **PASS** — save-block, findings, next-step, hiérarchie |
| VLM profil d'hôte | **PASS** — « CTAs contextuels excellents » |
| VLM index | **PASS conditionnel → corrigé** — dénominateur 40/42 expliqué dans la stat |
| VLM estate (form+mur, tableau+score, exports) | mur complet (prix+CTA), score, exports **PASS** ; défaut réel corrigé : noms d'hôtes coupés en 2 lignes → `nowrap` (vérifié DOM : cellule une ligne) |
| Captures | qa/chantier118/captures/ (17 PNG) · verdicts qa/chantier118/vlm_*.json (6) |

## 3. Décisions assumées (autorité déléguée par le fondateur)

1. **UN type de compte** : le Compte Recensement — un opérateur, un parc, un
   compteur. Pas de matrice de plans.
2. **Prix publiés** (EUR, hors TVE) : Scanner 0 € ; compte 0 € ≤ 5 hôtes puis
   9 €/mois par bloc de 25 (86 €/an, 2 mois offerts) ; évaluations
   Baseline 1 900 € / Estate 4 900 € / Regulated 12 500 € — conservées
   (déjà publiées, cohérentes, sous les boutiques PQC, au-dessus du gap
   bas de gamme — rapport 04).
3. **Le mur = le 6e hôte** : aucun gating de fonctionnalités ; seul le
   compteur parle.
4. **Pas de mot de passe** : un coffre local n'est pas une authentification —
   écrit tel quel sur /account. Phase 2 (Blob + alertes email) documentée :
   les URL, écrans, prix et mur ne changent pas.
5. **L'index nomme ses manqués** : 40/42 mesurés, les 2 échecs cités avec
   leur erreur — retrait sur demande des propriétaires.

## 4. Non-livrés (assumés, tracés pour la suite)

- Pages comparaisons (ssl-labs-alternatives, pqc-readiness-checkers,
  tls-ssl-checkers) et 3 guides — rapport 02 priorise ; chantier suivant.
- Soumissions annuaires (AlternativeTo, SaaSHub, Uneed, Peerlist, Korben,
  Show HN) — actions fondateur, liste prête (rapport 01 §2).
- IndexNow ping à chaque re-mesure + Bing WMT — la clé existe (chantier 42),
  le ping post-déploy reste à brancher.
- Troubles du glossaire (« tls-1-3 », « hybrid-key-exchange » — 404 vérifiés
  par le rapport 02) à combler.

## 5. Post-push (live) — VÉRIFIÉ

Commit signé `9c8ac41` (GPG Good signature, Vitalcheffe) poussé sur
`main` → déploiement Vercel automatique. Vérifié sur production
(harchsecurity.tech) :

- **200** sur /en/pricing, /llms.txt, /en/pqc-index, /en/tls/google.com,
  /en/account, /en/get-started, /fr/pqc-index ; robots.txt : 14 User-agent
  (politique IA live) ; llms.txt servi avec les prix publiés.
- **Bande de prix live** : €0 · « 0 → €9 /month » · €1,900 présents dans le
  HTML servi (parité de contenu vérifiée ; l'écart d'octets local/production
  = uniquement les URLs fingerprintées /assets/cache/* du pipeline Vercel,
  diff de 3 lignes identifié et expliqué).
- **CSS déployé** = la couche 118 complète (12 marqueurs price-strip /
  est-strip / nowrap vérifiés dans main-f219f19a17.css).
- **E2E sur production** : signup réel (prodtest@harchcorp.com) → estate →
  ajout de harchsecurity.tech + github.com → scans RÉELS via la fonction
  Vercel live : 74 j / 38 j, verdicts QV, 1× PQ-hybrid ✓ — compteur
  « 2/5 — 3 free hosts left », bandeau de synthèse actif, 0 erreur console.
- **Porte VLM production (3 écrans)** : estate PASS (valeurs exactes,
  cohérence interne vérifiée par le VLM), pricing PASS (bande conforme +
  cohérence inter-pages), index PASS au viewport élargi (les cinq stats
  40/42 · 29/40 · 36/40 · 40/40 · 83 exactes, tableau France cohérent,
  aucun défaut bloquant) — la première capture index (scroll manuel à
  700 px) mettait l'en-tête sticky SUR les stats : artefact de cadrage de
  la capture, réputé par re-capture au viewport 1280×1250.
- Preuves : qa/chantier118/captures/PROD_*.png, qa/chantier118/vlm_prod_final.json,
  qa/chantier118/vlm_prod_index2.json.
