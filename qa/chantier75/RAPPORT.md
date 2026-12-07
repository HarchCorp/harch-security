# Chantier 75 — balayage VLM de la production + fermeture du doublon /platform

**Mandat fondateur (message direct, 2026-12-08)** : « screenshot and VLM
analyse the website, it needs to be perfect — start working on the website,
continue what already exist ». Le chantier est donc un chantier SITE ;
la direction « Discovery Infrastructure » proposée pour le 75 est décalée
au chantier suivant. Exécution directe sur `main` (commits signés, workflow
établi), suite exacte du 74 (HEAD au départ : `99d9e5d`, verified).

## 1. Protocole (établi, chantiers 67/71)

- Captures LIVE de harchsecurity.tech, Chromium 1440×900 + 390×844,
  thèmes sombre (défaut) + clair (4 pages clés), attente 2600 ms
  (héros vidéo + lazy), état `.reveal` forcé (une vraie visite défile),
  DOM `innerText` sauvé par page pour le recoupement anti-hallucination,
  erreurs console collectées. Script : `scripts/capture_live_75.py`.
- Corpus : 16 pages desktop (argent + clés, EN + miroir FR), 6 mobiles,
  4 claires = **26 captures, 0 erreur JS**.
- VLM (`z-ai vision`) : grille design chantier-67 sur les 26 captures
  (`scripts/vlm_live_75.py`) + mur C lecture à froide sur 7 pages argent.

## 2. Mur C (lecture à froide, la barre fondateur) — 7/7 pages à 4/4

| Page | Q1 vend | Q2 à qui | Q3 livrables | Q4 commencer |
|---|---|---|---|---|
| en-home, en-offre, en-produit, en-platform | ✓ | ✓ | ✓ | ✓ |
| fr-home, fr-offre, fr-produit | ✓ | ✓ | ✓ | ✓ |

Protocole exact du 71 (pleine page pour Q1/Q4 ; les DEUX bandes de la page
dans UNE requête pour Q2/Q3). Fidélité vérifiée : la variante « une bande
par requête » (sans le contexte de l'autre moitié) donnait 23/28 — faux
négatifs du protocole, pas régressions du site ; refidélisé → 28/28.

## 3. Défaut réel trouvé par le VLM, confirmé au DOM, corrigé

- **/platform : « Today: Today: » / « Aujourd'hui : Aujourd'hui : » sur
  les 7 cartes modules, EN + FR.** Le rendu émet déjà l'étiquette en gras
  (`<b>Today:</b> %s`) tandis que les chaînes de données portaient leur
  propre préfixe « Today: … » — doublon visible en production depuis le 73.
- Correction : 14 chaînes nettoyées dans `build_v4.py` (préfixe retiré des
  données ; l'étiquette du rendu reste). Vérifié dans le dist reconstruit :
  0 occurrence du doublon, 7 étiquettes correctes par page, captures
  après-correction dans `capture-apres/` (première carte lue :
  « Today: the engine's collectors are tested end-to-end… »).

## 4. Réfutations au DOM (artefacts de capture, pas des défauts)

- Home : « badge blog flottant masquant le héros » — le term-grid vit à
  y=8465 (bas de page), le héros à y≤900 : aucune intersection.
- fr-home : « toast flottant avec croix » — aucun élément toast dans le DOM.
- Contact : classe déjà documentée au 51 (« toast jamais renvoyé » = au
  repos renvoyé).

## 5. Filet objectif sur 16 pages live

0 image cassée (naturalWidth), 0 lien interne mort (174 uniques testés),
exactement 1 `h1` par page, 0 erreur console JS.

## 6. Déploiement du 74 — limite FERMÉE par preuve live

`https://harchsecurity.tech/api/scan?host=harchsecurity.tech` répond
`kb_version: engine-v0.2.3+tls-ext (generated, sha 9ebf4afacab6)` —
la production tourne sur la KB générée du 74 (« la production garde
l'ancienne KB » est résolu). Pages en parité d'octets avec HEAD, modulo
la couche de fingerprint `/assets/cache/` (vercel.json, chantier 65).

## 7. Dette design mesurée (routée au protocole de clone — PAS de
redesign ad hoc, règle fondateur)

- FAQ : colonne 800px dans une section de 1354px (≈553px vides à droite)
  sur les deux pages pqc — dette mesurée du 50, toujours présente
  (`mesures-dom.json` ; `.faq{max-width:50rem}` cohérent avec la mesure
  de lecture `.prose` 46rem → arbitrage design au clone protocol).
- Page-hero v23 `min-height:72svh` : « vide » breadcrumb→eyebrow = 455px
  mesuré — composition cinématique intentionnelle.
- Monotonie des grilles de cartes (home 03→09, services, milieu produit) —
  chantier 67 direction / plan 68-72+, pas de campagne globale.
- Micro-caps mono 10-11px (`.625rem` ×26, `.6875rem` ×53) — brief-72 :
  « à vérifier en contexte de page ».
- /platform : carte Harch Inventory plus dense, 7e carte orpheline dans la
  grille 3 colonnes, badge « In engineering » olive faible contraste.
- Home zone FIPS : bords gauches mixtes (tête x=100 / prose centrée /
  tableau pleine largeur x=43) — rythme à arbitrer par mesure.

## 8. Alignements de vérité (docs)

- README + en-tête main.css : l'échelle « fixed 16px » mentionne désormais
  la mesure mobile réelle (15px < 650px) — item d'état fermé.
- `TODAY = 2026-12-08` : lastmod sitemap poussé au changement de contenu
  réel (politique debout suivie).
- Dette « Google Fonts @import » : DÉJÀ FERMÉE — preconnect + `<link>` en
  place depuis un chantier antérieur (l'entrée d'état était périmée).

## 9. Murs sur le build modifié

- `test_build.sh` : OK — build 330 pages, parité EN/FR 166 fichiers,
  sitemap 330 URLs / 0 doublon, 13/13 URLs servies.
- e2e : **109/109**. KB sync : **10/10**. Hybride : **0/292**.
  Contrastes : **143/143**. `audit_dist` : propre (334 fichiers).
- Vérification locale après-correction : 0 doublon /platform EN+FR,
  7 étiquettes par page (`capture-apres/`).

## 10. Vérification LIVE après déploiement (commit 6496e1a, push 20:53 UTC)

- Vercel a déployé en ~2 min : à 20:55:39, la production sert la version
  corrigée (`<b>Today:</b> the engine's collectors…` EN ;
  `<b>Aujourd'hui :</b> les collecteurs…` FR — entité `&#x27;`).
- Captures live après-déploiement : `capture-apres/en-platform-live.png`
  et `fr-platform-live.png` — 0 doublon, 7 étiquettes correctes par page.
- Garde scan live (`scripts/test_live_scan.py`) : **12/12** — scans réels
  de harchsecurity.tech + github.com + google.com, chemin d'erreur,
  PDF téléchargé (%PDF-), mobile 375px. NOTE : le check « algorithme
  certificat classifié » était BUGGÉ depuis le 74 (il cherchait le jeton
  brut `deprecated_2030` que l'interface ne rend jamais ; la preuve
  commitée du 74 montrait déjà ok:false). Corrigé ce chantier : le mur
  teste désormais le verdict RENDU (« deprecated after 2030 »). Le
  scanner lui-même était et reste correct.
- Garde héros live (`scripts/test_live_hero.py`) : **4/4** (EN/FR ×
  desktop/mobile, CTA visibles, 65px, zéro overflow) — captures
  chantier51 régénérées sur la production déployée.
- Badge GitHub du commit 6496e1a : **Verified (valid)** via l'API
  (clé de session 6EE58C35D4149897, enregistrée sur le compte).

## 11. Limites restantes (honnêtes)

- Les dettes design du §7 restent ouvertes par décision (gouvernées par le
  clone protocol) — elles ne sont pas « corrigées » ici et nous ne
  prétendons pas le contraire.
- La lecture à froide reste une PROXY automatisée de la barre humaine
  (brief-72 §1 : test utilisateur réel avec 3-5 lecteurs humains).
- Le « 100 % parfait » visuel est un horizon : les murs objectifs sont
  verts et la compréhension 4/4, mais la dette design mesurée ci-dessus
  reste le vrai chantier visuel suivant.
