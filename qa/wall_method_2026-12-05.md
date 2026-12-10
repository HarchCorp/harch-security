# WALL METHOD — triple passe de validation (2026-12-05, chantier 50)

Méthode imposée : trois murs consécutifs — (1) contester l'existence réelle du
livré, (2) contester la fonctionnalité en l'utilisant comme un vrai utilisateur,
(3) contester la qualité visuelle/UX avec preuve DOM. Chaque constat est
vérifié, les défauts corrigés, les correctifs re-défis. Aucune « preuve »
fabriquée : chaque ligne ci-dessous correspond à une commande réellement
exécutée dans cette session, avec son résultat.

## MUR 1 — contester l'existence (état réel du travail)

Points vérifiés sur GitHub (API, token PAT) :

- Les 6 dépôts `HarchCorp/*` existent, poussés 2026-12-04 (12 349 / 1 504 /
  184 / 261 / 44 / 29 KB), tous publics.
- Engine : tags `v0.2.1` `v0.2.2` + releases publiées ; commits signés
  `Verified: True` (chantiers 46/49).
- Sentinel : commits `fdf2680` (données) et `ab8eb65` (déploiement) signés
  Verified ; runs CI verts, y compris l'ingest 20:19 UTC après le run en
  échec 15:14.
- Site vivant : `harchsecurity.tech` 302 → `/en/` 200, 56 ko de HTML réel ;
  sentinel Pages 200 (dernier déploiement 20:29).

Défauts trouvés et corrigés au mur 1 :

1. **Le PAT stocké portait un `\r` final** → 401 « Bad credentials » sur
   toutes les requêtes API. Nettoyé (fichier `.gitcreds`, 40 caractères) ;
   auth vérifiée : login `Vitalcheffe`, id 95189778.
2. **Les 6 copies locales de travail avaient été effacées** (recyclage du
   sandbox ; répertoires vides). Re-clone des six dépôts (126/14/12/13/7/4
   commits), identité + signature GPG + wrapper réinstallés par dépôt,
   smoke-test : « Good signature from Vitalcheffe ».
3. **Le dépôt sandbox parent suivait les secrets** (`.gitcreds`, clés privées
   GPG, `.env`) dans son historique local. Retirés du suivi (`git rm
   --cached`), `.gitignore` renforcé. Aucun distant sur ce dépôt — aucune
   fuite externe.

## MUR 2 — contester la fonctionnalité (parcours réels)

Suites locales (exécutées, pas citées) :

- engine `pytest` : **87/87** ; sentinel `pytest` : **53/53** ;
  cryptomap `vitest` : **41/41** + `tsc --noEmit` OK + eslint OK ;
  cryptomap build + serve + **viewport 390px 3/3 routes 0px** + `/demo`
  graphique rendu (34 nœuds).
- Sécurité, suites API : `test_api_scan.py` **44/44**, `test_api_lead.py`
  **22/22**, `test_api_report.py` **52/52** (handlers réels sur socket,
  handshake TLS réel).
- Sécurité, navigateur contre production : `test_live_scan.py` **12/12**
  (verdict EN+FR, hôte mal formé, PDF réel `%PDF-`, mobile 375px zéro
  overflow), `test_live_contact.py` **12/12** (interception du POST, sans
  polluer les leads), `test_live_estate.py` **12/12**.
- `bash scripts/test_build.sh` : **302 pages, parité 150/150, sitemap 300
  URLs/0 doublon, 11/11 URLs** ; `e2e_critical_paths.py` **37/37** (12
  pages × 2 appareils, zéro erreur console, zéro 4xx/5xx).
- Sentinel vivant : flux 30 items, pubDates 2026-12-04 (jour courant),
  page CVE rendue (CVSS, provenance KEV/NVD).
- Docs : 23 liens Markdown internes, 0 cassé.
- **Production = HEAD** : `/en/` vivant et dist local reconstruit —
  hash normalisé identique (`a2e6391b7bdc`), texte intégral égal.

Défaut trouvé et corrigé au mur 2 :

4. **Crash des scripts de test vivants après succès** : `test_live_scan.py`
   et `test_live_contact.py` écrivaient leurs preuves vers un chemin obsolète
   (`/home/z/my-project/repos/…`, pré-recyclage) — les tests passaient mais
   l'évidence était perdue. Corrigé : chemin dérivé de `__file__`
   (`…/qa/live_scan.json`). Re-exécutés : 12/12 + 12/12, preuves persistées.
   (Première tentative de correctif elle-même boguée — `Path/"qa/"` perd le
   slash final, fichiers `qalive_*.json` — détectée en défiant le correctif,
   puis corrigie en `Path / "qa" / "live_scan.json"`.)

## MUR 3 — contester la qualité (VLM + contre-vérification DOM)

Captures plein-page vivantes (5 pages, desktop 1440 + mobile 390) + analyse
VLM (z-ai vision), chaque constat recoupé au DOM avant toute action —
méthode du chantier 45.

**Réfutés au DOM (artefacts de capture, aucune action)** :

- « Nav à mi-héros qui chevauche/rope le H1 » (pqc-assessment, « launch
  blocking » selon le VLM) : nav `position:fixed` y=0–80, H1 à y=426,
  chevauchement **0 px²**. Capture viewport confirmée par VLM : « No — nav
  ends at ~70px; H1 starts ~430px ». Artefact classique de capture cousue
  d'éléments sticky/fixed.
- « Filet parasite près du fil d'Ariane » : c'est le `border-bottom` 1px
  pleine largeur du fil d'Ariane — séparateur délibéré, rendu correct.
- « Cartes à opacité inégale / pied de page illisible » (footer mobile) :
  0 section `.reveal` non révélée ; les seules opacités < 1 sont le
  watermark SVG animé (délibéré) et un span design à .72.

**Réfuté par mesure (la priorité « contraste ≈ 3:1 » du backlog chantier 45)** :

- Sweep WCAG complet (p, li, a, span, summary, h2-h4, label) sur home /
  pqc-scan / pqc-assessment, desktop : **633 éléments mesurés, 0 échec AA**
  (4.5:1 corps, 3:1 grand texte), compositon alpha correcte des fonds
  translucides. Les « badges illisibles » `.badge--acc`/`.badge--lav`
  mesurés à ~11.8:1 une fois le fond 12 % réellement composé. Le constat
  « ≈ 3:1 » de l'audit du chantier 45 ne reproduit pas au pied à coulisseur ;
  l'entrée backlog correspondante est close par la mesure.

**Défaut réel trouvé, corrigé, puis le correctif défié (le mur exigeait les deux) — WCAG 2.5.8 AA :**

5. **Cibles tactiles < 24 px sur mobile (404px… 390px)** : 140 éléments
   interactifs mesurés à 390px → **20 échecs AA** (liens footer 17px,
   `.diag-out-sec-link` 16px, `.diag-reset` 22px, `.mega-all a` 20px).
   Correctif (main.css, media ≤640px, zéro changement typographique :
   padding vertical compensé par margin négative) → home à 0 échec.
   **Défi du correctif** : re-sweep sur 5 autres pages → **7 nouveaux échecs**
   (fil d'Ariane 15px, `.mega-panel-more` 17px, `.text-link` 21px) →
   correctif étendu → **9 pages × mobile : 0 échec sub-24px**. Les 58
   éléments entre 24 et 44px restent backlog design (protocole v22) — le
   minimum AA est garanti, pas l'optimum Apple/WCAG AAA.
   Validation après correctif : `test_build.sh` OK (302/150/300/11),
   `e2e_critical_paths` **37/37**, footer mobile vérifié au DOM (zéro
   section non révélée) + VLM (les défauts signalés réfutés = artefacts),
   desktop inchangé (media query ≤640px).

**Nouveaux constats design ajoutés au backlog (mesurés, pas corrigés — protocole v22)** :

6. **FAQ : colonne de 896 px (tête de section 56rem, liste 50rem) sur
   viewport 1440 — ~500 px vides à droite**, sur pqc-scan ET
   pqc-assessment (mesuré au DOM, confirmé VLM). Cohérent avec la mesure
   « section-head » du système, mais sans grille de droite : à trancher au
   protocole (composant latéral ou pleine largeur).
7. Écart de ~300 px entre le fil d'Ariane et l'eyebrow du héros
   (padding interne du héros, pqc-assessment) — rythme vertical à mesurer.

## Bilan

- Mur 1 : 3 défauts d'environnement trouvés et corrigés ; existence du
  travail confirmée sur GitHub.
- Mur 2 : 1 défaut (perte d'évidence des tests vivants) corrigé ;
  fonctionnalité bout-en-bout vérifiée réellement sur les six dépôts.
- Mur 3 : 3 constats VLM réfutés au DOM (artefacts), 1 réfutation de
  backlog par la mesure, 1 défaut réel d'accessibilité (WCAG 2.5.8)
  corrigé et re-défi sur 9 pages, 2 constats design ajoutés au backlog.

## Passe supplémentaire (le mur demandait de ne pas s'arrêter)

8. **Course non déterministe dans `test_live_contact.py` détectée après le
   déploiement du correctif WCAG** (échecs EN puis FR puis 12/12 sur trois
   exécutions) : le second envoi du formulaire à deux étapes entrait en
   course avec le piège temporel client (≥ 2,5 s) — attente de 700 ms
   seulement. Correctif : attente explicite 2,6 s avant l'envoi + 1,5 s
   après (même classe que le chantier 45 côté e2e). Vérifié : **3 exécutions
   consécutives 12/12**. Vérification post-déploiement : scan vivant 12/12,
   estate 12/12, production 0 sub-24px sur 5 pages.
