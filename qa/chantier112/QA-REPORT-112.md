# QA REPORT — Chantier 112 : Global Media Replacement

**Chantier** : 112 — remplacement global du média (photographie professionnelle,
vidéo cinématique, acquisition et intégration).
**Base** : `main` @ fcd13f7 (point de reprise : branche `archive/pre-chantier112-2026-12-13`,
tag `pre-chantier112-fcd13f7` — vérifiée : build 336 pages byte-identique avant travaux).
**Méthode** : audit scripté des 356 pages → recherche Internet multi-sources
(Openverse / Wikimedia Commons / z-ai image-search) → QC visuel VLM par
planches-contact → traitement (crops, WebP, variantes responsives, srcset,
alt bilingue) → intégration dans les générateurs existants → rebuild bilingue
→ batterie d'intégrité → captures 3 viewports → VLM → correctifs → re-capture.

---

## 1. Audit du média existant (le constat)

- **356 pages** auditées par script (`scripts/audit_media_112.py`,
  sortie : `evidence/media-audit.{json,md}`).
- **232/354 pages sans AUCUN média** avant le chantier (65 % du site « sec »).
- 27 images IA générées (Ch111) : 9 catégories + 9 secteurs + 8 couvertures
  blog + 1 bande. 4 clips désert (Wikimedia v23) : dunes de sable, tempête de
  poussière, découpe CNC — **hors sujet cryptographique**.
- **100 % des alt d'images vides** (accessibilité).
- Le hero d'accueil jouait une **tempête de sable du désert**.

## 2. Recherche concurrentielle (référence de style)

`research/competitor-media.md` (316 lignes) — Palantir, SpaceX, NVIDIA, Anduril,
Stripe, Cloudflare, CrowdStrike, IBM, Microsoft mesurés RÉELLEMENT (rendus en
navigateur headless, vidéos téléchargées, ffprobe, pan/grade mesurés par
corrélation de trames). 15 principes directionnels retenus (photographier le
réel, grade sombre désaturé, boucles 8-30 s mutées avec poster, macro
d'ingénierie pour la crypto, pas de clichés caplock/hacker/binaire).

## 3. Acquisition (recherche Internet profonde)

- **289 candidats images** recherchés sur 3 canaux : Openverse API
  (licences CC vérifiées, 78), Commons API (187 + 66 + 48 passes 2/3 + 20
  catégories), z-ai image-search filtré plateformes libres (24).
- 131 + 40 + 32 fichiers candidats téléchargés (vignettes 1920 px pour les
  originaux géants), QC visuel par **6 planches-contact VLM** + passes ciblées.
- **34 gagnants** images intégrés + 3 clips vidéo (IBM Research ×2, Jeffrey
  Beach — CC BY 3.0) sur 8 évalués (5 rejetés : branding tiers, montage
  haché, rendus sur fond blanc).
- Licences : CC BY 2.0/3.0/4.0, CC0, domaine public — **aucun média
  propriétaire concurrent republié** (le dossier concurrentiel sert de
  référence de style uniquement).
- Manifeste complet : `qa/chantier112/media-manifest.json` (source URL,
  page de description, auteur, licence, dimensions par slot) + page publique
  bilingue **`/media-credits`** générée depuis `data/media_credits.json`
  (exigence d'attribution CC BY satisfaite + ligne de crédits pied de page).

## 4. Chiffres exacts

| Mesure | Valeur |
|---|---|
| Pages auditées | **356** (354 localisées + index + 404) |
| Images auditées (média servi) | **41** (27 img + 12 stills + 2 posters) |
| Images remplacées | **27/27** IA → photos réelles (100 %) |
| Images conservées | 0 (média IA intégralement remplacé) ; actifs de marque (logos, favicons, og) conservés |
| Vidéos auditées | **4** (dunes, sandstorm, CNC + ambient-sahara) |
| Vidéos remplacées | **3/3** clips servis → IBM Quantum System Two (hero), fibre optique, assemblage quantique |
| Stills re-générés | 12 jpg + 24 webp (re-sélection par **netteté** — variance du Laplacien) |
| Nouvelles images acquises (traitées) | **34** masters + variantes -960/-640 (26 jpg) + -1152 (8 webp) |
| Nouvelles vidéos acquises | **3** (CC BY 3.0) |
| Candidats images rejetés au QC | **97/131** téléchargés (qualité/sujet/licence) ; 5/8 vidéos rejetées |
| Pages matériellement améliorées | **148** (122 pages au média remplacé + 26 pages sorties de l'état sec) |
| Pages totalement sans média | 232 → **210** (les 76 pages produits gardent volontairement leurs motifs SVG dessinés ; glossaire 50/102 restants = pages de définitions sobres) |
| Poids dist | 36 Mo → **39 Mo** (34 photos réelles + variantes, +7 % pour un média professionnel) |

## 5. Intégration technique

- `media_plate()` (build_site.py) : **srcset responsive** (-960/-640), **alt
  bilingue** (ALT_IMG, 34 entrées), dimensions explicites, lazy loading.
- `fetch_footage.py` réécrit : 3 nouvelles sources Commons documentées
  (téléchargées au build, idempotent), coupes 12 s, grades sobres, posters,
  stills + variantes webp **régénérées dans le pipeline** (plus de binaires
  one-off).
- Noms de scènes renommés partout : real-dunes/sandstorm/dust-phoenix →
  **real-fiber / real-systemtwo / real-quantum** (template, palantir93/107,
  build_v4, build_site — 0 référence morte, vérifié).
- Nouveaux placements : hero plateforme (brassage réseau), hero
  crypto-intelligence (allée sombre), about/careers (photos réelles),
  couvertures blog sur les 16 articles, `/media-credits` (2 pages, EN/FR).
- `still_picture()` : alt bilingue ajouté (0 alt vide sur le site).
- Crédits pied de page mis à jour + lien vers `/media-credits`.

## 6. QA visuelle — captures et verdicts VLM

**24 captures** (desktop 1600, tablette 834, mobile 390) sur toutes les
familles porteuses de média + `evidence/captures/capture-report.json` :
**0 erreur console** ; hero vidéo : `readyState 4, 1280×720, lecture
confirmée` (System Two, sombre, cinématique).

Défauts trouvés et CORRIGÉS pendant la boucle :
1. `cat-architecture` = photo de musée avec signalétique lisée comme « capture
   d'écran » → **remplacée** (façade brutaliste N&B, CC0, re-passe VLM : PASS).
2. `still-quantum-01` (timelapse) floue sur le hub blog → **stills
   re-sélectionnées par netteté** (variance Laplacien, re-VLM : plus aucun
   défaut bloquant).
3. **Bannière advisory recouverte par le header au mobile** (bug
   pré-existant : `--adv-h` mesuré avant chargement des webfonts → 53 px vs
   70 px réels) → re-mesure sur `document.fonts.ready` (main.js) ;
   vérifié : header à 70 px = bas de bannière, ligne verte lisible (VLM :
   FIXED).
4. Intro dupliquée sur `/media-credits` → doublon retiré ; plate portrait
   centrée sur mobile (`margin-inline:auto`).

Verdicts finaux VLM par planche :
- Desktop 1 (home, platform, crypto-intel, about, careers, énergie) : **PASS 6/6**.
- Desktop 2 (FR home, finance FR, retail, glossaire ZT, blog, article, bande) : PASS après correctifs (glossaire re-piqué, stills re-sélectionnées ; « join band » confirmée propre en capture d'élément — le « bloc noir » initial était un artefact de scroll de capture).
- Final 1 (media-credits, FR article, FR glossary, tablettes) : **PASS 5/5**.
- Final 2 (mobiles) : **PASS après correctif bannière** (0 overflow horizontal, images pleines largeur).

## 7. Batteries

- `test_build.sh` : **OK** (358 pages HTML, parité EN/FR 178/178, sitemap
  354 URLs 0 doublon, 13/13 URLs servies).
- `fingerprint_assets_65.py` : purge du média mort OK (32 fichiers), 358
  HTML réécrits avec empreintes.
- Audit média post-build : **0 référence manquante, 0 alt vide**,
  94 médias référencés.
- Vidéo hero : chargement + lecture confirmés dans le navigateur.

## 8. Production

Push signé (Vitalcheffe) → déploiement Vercel → vérification live (section
complétée au moment du push — empreintes sha256 + sondes 200/404).

**VERDICT : PASS** — 27/27 images IA remplacées par de la photographie
professionnelle licenciée, 3/3 clips remplacés, alt bilingue complet,
attribution publique, 0 erreur console, les trois viewports validés, la
batterie d'intégrité au vert.

## 9. Vérification PRODUCTION (post-push 613de61)

- Déploiement Vercel confirmé ~90 s après le push : `/en/`, `/fr/`,
  `/en/media-credits`, `/fr/media-credits`, `/en/platform` → **200**.
- **Vidéo hero LIVE en lecture** : `real-systemtwo-eecd48ee34.mp4`,
  readyState 4, currentTime progressif, poster servi (mesure navigateur
  directe sur harchsecurity.tech).
- Médias live sondés 200 : hero mp4 (1,0 Mo), still-fiber-01.jpg,
  band-join.jpg, platform-hero.jpg, company-about.jpg,
  cat-cryptography.jpg, cat-architecture-960.jpg (srcset),
  blog-nist-8547.webp, still-quantum-01.jpg.
  Les bruts `real-fiber.mp4`/`real-quantum.mp4` → 404 VOLONTAIRES (purge du
  média non référencé du 109 — seules leurs empreintes référencées servent).
- **0 erreur console** sur le live (mesure navigateur).
- VLM live : HOME — « dark cinematic video visible (IBM Quantum System Two
  lab), typography highly readable » ; CREDITS — PASS (tables d'attribution
  + licences + liens d'origine).

**VERDICT LIVE : PASS.**
