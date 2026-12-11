# Chantier 109 — « delete every old thing » : tout l'ancien retiré, zéro page changée

Date : 2026-12-12 · Mandat fondateur : « Go continue working on the
website delete every old thing ». Règle de fer héritée du 108 : jamais
sacrifier le produit réel — ici l'inverse : le site servi reste
BYTE-IDENTIQUE, seul le mort part.

## Protocole

1. **Baseline mesurée AVANT tout changement** : rebuild complet
   (`build_v4.py` + `fingerprint_assets_65.py`) → `dist/en/index.html`
   sha256 `ecf1ad29ac1bc337…` (83 364 octets) == HTML servi sur
   harchsecurity.tech (idem `fr/` `07ee1d13…`) ; `sitemap.xml`
   byte-identique au live. La build est déterministe et reproduit la
   production exactement.
2. Cartographie des dépendances AVANT chaque suppression : grep des
   imports de build (`comm` imports × scripts supprimés →
   `gen_styleguide_58` restauré — le générateur du style-guide est une
   dépendance de `build_site.py`), artefacts épinglés
   (`site/src/harch/data/` vérifiés sha256 par `build_modules.py`),
   `vercel.json` buildCommand (`fingerprint_assets_65.py` = étape de
   production), `test_build.sh` (dépendances : `serve_dev.py`).
3. Suppressions + correctif d'émission.
4. Rebuild + comparaison d'empreintes page à page contre la baseline.
5. Batteries complètes.
6. Commit signé, push PAT, vérification live.

## Ce qui a été supprimé (584 fichiers, 471 635 lignes)

| Catégorie | Détail |
|---|---|
| `research/` (245 fichiers, 74 Mo) | captures de référence Palantir (le langage visuel est désormais DANS le site + les docs v25), crawls cs/pan/cf/harmattan, analyses VLM historiques, baselines v21 |
| `qa/` anciens (97 fichiers, ~21 Mo) | chantiers 60, 106, 107 + `e2e_report.json` — le 108 reste LA preuve courante ; `qa/chantier65/` reste (régénéré à chaque build par le fingerprint) |
| `scripts/` (148 fichiers) | one-offs des chantiers terminés (capture_*, cmp_v23_pass9–20, vlm_*, gen_*, rapport_*, verifie_*, e2e_*, push_v3 [ère v3, chemins disparus]…). Conservés : les 22 outils vivants — build/batterie (`test_build.sh`, `serve_dev.py`), production (`fingerprint_assets_65.py`), harness d'évaluation 108 (capture/vlm/measure/eval108_*), 3 suites API, `audit_dist.py`, `screenshot_intake.py` (pied à coulisse v22), `gen_styleguide_58.py` (dépendance de build), `gpg-wrapper.sh`, `serve_dist.py` |
| `docs/` (71 fichiers) | 00–10 (phase fondation), rapports 24–34, CHANTIER-87/88/90/91/91A/92, design-systems v10/v21/v22 (supplantés par v23/v24/v25), `docs/research/`, fichiers de phase `docs/design/01–07`, `footage-ledger.md` (pré-v23). Conservés : `clone_protocol_v22.md` (prompt d'exécution permanent), v23/v24/v25, `architecture.md`, ADRs, manifestes v25, `footage-ledger-v23.md`, dictionnaire EN/FR (généré) |
| `data/` racine (7 fichiers) | doublons OCTET-IDENTIQUES des 5 artefacts épinglés (la copie canonique vit dans `site/src/harch/data/`, vérifiée par pins sha256 au chargement) + csv SEO de phase |
| Média mort (13 fichiers) | `ambient-{dusk,earth,night,sky,terra,void}.mp4` + 7 `poster-*.jpg` — 0 référence dans le code ET 0 référence URL dans dist ; `ambient-sahara.mp4` CONSERVÉ (fallback de `fetch_footage` — placeholder si Wikimedia tombe) |
| Divers | `main_old_99.css.bak` (sauvegarde — les règles `.mod-edge*` y ont été restaurées puis consolidées dans le bloc 108 du vrai CSS), `RESET_REPORT.md` (le reset a été défait par la reprise — l'état courant vit dans README + HARCH_SECURITY_STATE.md), `Caddyfile` (servage local d'époque — Vercel sert) |

Tout reste récupérable via l'historique git — aucun force-push.

## Le correctif de fond : plus de média mort dans l'artefact déployé

Écart assumé du QA-108 : « ~11 Mo de vidéos jamais référencées dans dist
(hygiène) ». Mesuré ici : `real-dunes.mp4` (7,3 Mo) + `real-dust-phoenix.mp4`
(3,6 Mo) + `ambient-*` + `poster-*` copiés dans dist SANS qu'aucune page ne
les référence — ET hachés une seconde fois par le fingerprint
(`real-dunes-4e50e08166.mp4` etc. dans `/assets/cache/`). Doublement du
poids mort : ~23 Mo servis pour rien.

**Correctif** (`fingerprint_assets_65.py`, étape post-build du buildCommand
Vercel — donc après l'écriture de TOUTES les pages, base + v4) : avant la
moindre empreinte, un scan des références `/assets/video/…` sur tout le HTML/
CSS/JS/JSON/XML construit → purge de dist/assets/video de tout fichier non
référencé. Piloté PAR LES RÉFÉRENCES : tout média référencé est conservé
(modes dégradés compris — un placeholder `real-sandstorm.mp4` copié depuis
`ambient-sahara.mp4` est conservé comme le vrai) ; un scan vide = repli, on
ne supprime rien (jamais pire qu'avant). Les sources restent dans
`site/src/harch/assets/video/` (stills générés, fallback) — seul l'étage
d'émission est purgé.

Premier essai dans `build_site.py` (bloc d'assets) : **réfuté par la mesure**
— les pages v4 (index blog inclus) sont écrites APRÈS `build_site.main()`,
le scan ne voyait pas leurs références → 13 stills référencés manquaient à
l'appel (2 pages blog non-identiques). Correctif déplacé post-build complet,
edit de `build_site.py` réVERTI. Leçon consignée : le filtre doit vivre au
dernier étage de la chaîne.

## Preuves (rebuild complet après tout changement)

| Contrôle | Résultat |
|---|---|
| Comparaison manifeste sha512… sha256 page à page vs baseline | **336/336 HTML byte-identiques — 0 changé** |
| Empreintes des 2 homes | `ecf1ad29ac1bc337…` (en) / `07ee1d13…` (fr) == live |
| Fichiers retirés de dist | **67** : 33 médias morts + 33 copies hachées mortes + 1 `.bak` — 0 fichier ajouté |
| `dist/` (artefact déployé) | **42 Mo → 19 Mo** (−23 Mo, −55 %) — pages identiques |
| `bash scripts/test_build.sh` | **OK** : 336 pages · parité 167 · sitemap 332/0 doublon · tokens design · 13/13 URLs |
| `python3 scripts/test_api_scan.py` | **43/43** |
| Servage local + curl | homes 200 ; `real-sandstorm-99d3c29226.mp4` 200 ; poster + stills hachés 200 ; `main-4282b97d55.css` / `main-35bc44ef76.js` 200 ; `real-dunes.mp4` / `ambient-*` → **404** (mort parti) |

## Nettoyage sandbox racine (hors dépôt produit)

`/home/z/my-project/` : scripts reset-era, `tool-results/`, `qa/chantier102`
(preuves root), rapports de reset obsolètes (`download/`) — supprimés ;
`.env` / `.git-push-token` / `.gnupg` désindexés du dépôt local de
sécurisage (fichiers intacts sur disque, jamais imprimés — le jeton ne vit
que dans `.env` + l'URL du remote). Courants conservés dans `download/` :
QA-REPORT-108.md, EVAL-108.md, README.md (+ ce rapport).

## Écarts assumés

Aucun nouveau. `~4 tables registre sans th` (marginal, du 108) inchangé —
les chantiers futurs le traiteront par mesure s'il remonte comme priorité
d'expérience réelle.

## Preuves d'acceptation live (orchestrateur, post-push cd2e36b)

- Déploiement Vercel confirmé : `real-dunes.mp4` et `main_old_99.css.bak`
  passés de **200 à 404** (~60 s après le push) — le nouvel artefact sert.
- `/en/` sha256 `ecf1ad29ac1bc337…` (83 364 octets) == build local ==
  production d'avant le chantier — **pages BYTE-IDENTIQUES avant/après** ;
  idem `/fr/` (`07ee1d13…`) et `sitemap.xml` (byte-identique).
- Média vivant mesuré **200** sur le live : `real-sandstorm-99d3c29226.mp4`,
  `poster-real-sandstorm-1925cff73e.jpg`, `still-cnc-01-4c5a29c565.jpg`,
  `still-dunes-02-card-e4539423d2.webp`, `main-4282b97d55.css`,
  `main-35bc44ef76.js` — la purge n'a touché aucun média référencé.
- Mort mesuré **404** sur le live : `real-dunes.mp4`, `real-dust-phoenix.mp4`,
  `ambient-dusk.mp4`, `real-dunes-4e50e08166.mp4` (copie hachée),
  `main_old_99.css.bak` — notons que ce `.bak` était **servi
  publiquement** sur la production (exposition fermée par effet du
  chantier).
- **Verdict live : PASS.**
