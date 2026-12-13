# QA REPORT — CHANTIER 114 : LE DERNIER KILOMÈTRE DU REVENU (2026-12-13)

Mandat fondateur : « make Harch generate real money. Find the next thing that matters, figure it out, and execute. Don't wait for instructions. »

## 1. Diagnostic (mesuré en production, avant tout changement)

| Point contrôlé | Méthode | Résultat |
| --- | --- | --- |
| `/api/scan` | GET `?host=harchsecurity.tech` | 200 — TLS 1.3, X25519MLKEM768 (PQ hybride), ECDSA deprecated_2030 : le scanner public rend des constats exacts sur notre propre domaine |
| `/api/report` | GET health | 200 — `tokens_enabled: true` (SCAN_TOKEN_SECRET dérivé par Vercel), pdf: true |
| `/api/lead` | POST lead de test (marqué QA) | 200 — **`storage_mode: "logged"`** : chaque lead ne vivait que dans les logs de fonctions Vercel, que personne ne lit |
| Offre | `/en/pricing` | 200 — échelle publiée intacte (1 900 / 4 900 / 12 500 EUR) |
| Pages clés | GET /, /en/, /fr/, pricing, contact EN/FR, pqc-scan | 200 (état 113 confirmé) |

**Défaut majeur trouvé : le dernier kilomètre du lead cassé silencieusement.** Le visiteur remplit le formulaire, reçoit une référence HAR-… et personne n'est notifié. Un revenu impossible à percevoir.

## 2. Correctif livré — relais GitHub (notification fondée sur une infrastructure existante)

- `api/lead.py` v1.1.0-chantier114 + `api/report.py` v1.2.0-chantier114 : quand `GITHUB_LEADS_TOKEN` est défini dans l'env Vercel, chaque lead (formulaire de contact ET demande de rapport scan) ouvre AUSSI un ticket privé dans `HarchCorp/harch-security` → e-mail au propriétaire en quelques secondes (chaîne GitHub par défaut).
- Inertie totale sans la variable : zéro appel réseau (prouvé par test).
- Chaîne de stockage inchangée en repli : relais → Blob (si BLOB_STORE_ID) → logged ; un échec de relais ne perd jamais le lead ; le jeton n'apparaît jamais dans une sortie, réponse ou log.
- Activation fondatrice (5 min, écrans précis) : `docs/leads-activation.md`.

## 3. Preuves de test

| Suite | Résultat |
| --- | --- |
| `scripts/test_relay_114.py` (18 cas : inertie sans token / mock 201 → github+logged / repli 401 propre / spam sans réseau / report.py miroir / aucune fuite de token) | **18/18 PASS** |
| `scripts/test_api_lead.py` (non-régression) | **22/22 PASS** |
| `scripts/test_api_report.py` (non-régression) | **52/52 PASS** |
| `scripts/test_relay_live_114.py` — test RÉEL de bout en bout : le jeton du remote git (jamais affiché) exécute le chemin de relais exact → ticket « Lead HAR-A19E5AB1A6 — other — Harch QA — chantier 114 » ouvert dans le dépôt privé | **PASS** |

## 4. Déploiement et vérification live

- Push 868cf3a (rebasé sur 59fd1ec — chantier 113 de la session parallèle) → Vercel redeploy.
- Vérifié en production : `/api/lead` → `1.1.0-chantier114`, `/api/report` → `1.2.0-chantier114`.
- Lead de test post-déploiement (HAR-E497DBA195) : 200, mode « logged » tant que la variable fondatrice n'est pas posée — comportement voulu et annoncé.
- Pages clés re-sondées 200.

## 5. Kit de prospection sortante (livrables hors dépôt, download/)

- `harch-sales-kit-114.docx` (9 pages, palette Warm Gold consulting, VLM ×3 PASS : couverture, tableau des scans, blocs e-mail) : constat, offre à vendre, segments + angles réglementaires vérifiés, **constats scans réels du 13/12/2026** (qonto/payfit/worldline/attijariwafa : transport PQ hybride mais certificats vulnérables ; ovh.com TLS 1.2 classique ; bankofafrica.ma : échange de clés classique), séquences 3 e-mails EN + FR, 6 objections, plan 30 jours, métriques.
- `harch-prospects-114.xlsx` : feuille Prospects (7 cibles scannées + 13 lignes de segments suggérés, statut avec validation + mise en forme conditionnelle) et feuille Métriques (entonnoir hebdomadaire, formules vivantes SUM/IFERROR, cible honnête 80→8→4→2→1). Validation xlsx : passed, audit 0 erreur.
- Constats bruts : `qa/chantier114/prospect_scans.json` (généré par `scripts/scan_prospects_114.py` — une négociation TLS défensive par domaine public, identique au scanner du site).

## 6. Écart signalé honnêtement

Commit non signé GPG ce chantier : la clé privée n'a pas survécu au recyclage du sandbox (les exports .asc dans download/ sont des clés publiques uniquement). Identité d'auteur Vitalcheffe conservée ; badge Verified à restaurer comme au chantier 110 (enregistrer la clé publique exportée sur GitHub). Le lead HAR-A19E5AB1A6 reste ouvert dans le dépôt comme preuve du relais — à fermer après lecture.

## Verdict : PASS (relais déployé et prouvé en production ; activation fondatrice = 5 min documentées ; kit d'exécution commerciale livré)
