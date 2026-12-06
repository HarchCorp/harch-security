# Chantier 63 — Rapport : audit et optimisation vidéo

**Date** : 2026-12-06 (session 13) — **Statut** : livré, commit signé,
prod vérifiée. **Règle fondateur respectée : zéro dégradation de la
qualité visuelle — aucun octet vidéo n'a été ré-encodé, réduit ou
supprimé.**

## 1. Ordre imposé, respecté à la lettre

Mesures et captures de référence **verrouillées AVANT toute
modification** : 8 captures pixel + perf-avant.json (6 pages ×
desktop/mobile, avec dimensions DOM/affichage/intrinsèque).

## 2. Inventaire (mur 1 — exactitude)

10 vidéos MP4 H.264/AAC-less (muted), 48 pages sur 50 :

| Fichier | Résolution | Durée | Poids | Rôle |
|---|---|---|---|---|
| real-dunes.mp4 | 1280×720 @29,97 | 12 s | 7 152 Ko | hero products + **join-band home** |
| real-dust-phoenix.mp4 | 1280×720 @20 | 12 s | 3 496 Ko | (page industries — clip Pexels) |
| real-sandstorm.mp4 | 1280×720 @24 | 12 s | 904 Ko | hero home |
| ambient-{sahara,sky,terra,dusk,earth,night,void}.mp4 | 960×540 @25 | 6 s | 20-48 Ko | heroes pages internes |

## 3. Diagnostic (les deux vidéos de la home, étudiées séparément)

- **real-sandstorm (904 Ko)** : hero de la home, visible au
  chargement — légitime, doit jouer immédiatement.
- **real-dunes (7 152 Ko)** : servi sur la home **uniquement pour la
  section join-band (recrutement), située à 81 % de la hauteur** —
  invisible au chargement, mais téléchargé quand même : 82 % du poids
  de la page.
- Cause racine : `preload="metadata"` est **ignoré quand la vidéo est
  en autoplay** (le navigateur doit la lire → il la télécharge
  intégralement). Mobile téléchargeait strictement le même poids que
  desktop (8,68 Mo pour un viewport 390 px), et aucune considération
  d'économie de données n'existait.
- Encodage 1280×720 en `cover` sur 1440 px : upscale léger assumé,
  conservé (ré-encoder = toucher à la qualité = interdit).

## 4. Solution implémentée (prototype v17 du code, jamais branché)

Le commentaire de main.js décrivait déjà le protocole voulu : « poster
first, video source attached only when the layer enters the
viewport ». Il n'était pas implémenté. Il l'est désormais :

- `template.py` : plus d'`autoplay` HTML ni de `<source>` inline ;
  l'URL vit dans `data-ambient-src`, `preload="none"`, poster conservé.
- `main.js` (v17 FILM LAYER) : `IntersectionObserver` (marge
  d'anticipation 25 % du viewport) attache la source et lance la
  lecture à l'approche ; pause hors écran et onglet caché (économie
  CPU) ; `prefers-reduced-motion` et `navigator.connection.saveData` →
  poster seul ; vieux navigateurs sans IO → comportement d'avant.
- **Sans JS : poster statique élégant** (jamais de zone vide).

## 5. Résultats mesurés (mur 4 — performance)

| Page | Avant | Après | Delta |
|---|---|---|---|
| home EN/FR — desktop | 8 677 Ko | **1 527 Ko** | **-82 %** |
| home EN/FR — mobile | 8 677 Ko | **1 527 Ko** | **-82 %** |
| products | 7 626 Ko | 7 628 Ko | 0 (hero visible = joué) |
| pqc-scan / pricing / blog | 426/407/816 Ko | idem | 0 (heroes visibles) |

LCP (observer corrigé, injecté avant navigation) : 148-420 ms selon
pages. CLS 0,0000 partout, y compris pendant le cycle complet
load → scroll → démarrage vidéo (aucun reflow : le conteneur est
dimensionné avant et après).

## 6. Preuves d'identité (murs 2 et 3)

- Pixel-diff 8 pages : **7 pages = 0 px**. La home diffère sur ses
  deux zones vidéo uniquement (images en mouvement au moment de la
  capture + GOP H.264 non déterministe au seek) ; preuve
  déterministe associée (`scripts/proof_video_identity_63.py`) :
  vidéos neutralisées + reveals forcés → deux runs identiques à
  **1 px** près sur 12,7 M pixels.
- Comportemental : hero démarre au load (comme avant), join-band
  démarre au scroll avec son poster en attendant (expérience
  identique pour qui scrolle), pause hors écran.
- reduced-motion : zéro vidéo téléchargée, poster statique.
- Thème light : lecture vidéo et voile vérifiés (capture contrôlée).
- Batterie complète : e2e 29/29 desktop+mobile, interactions 14/14,
  contraste 143/143, garde anti-hybride 0/292, inventaire couleurs
  **129** (référence 62 inchangée — aucune couleur ajoutée).

## 7. Décisions documentées

- **Pas de ré-encodage** des 3 vidéos « real » (la qualité est la
  priorité absolue ; l'upscale 1280→1440 est assumé).
- **Pas de source multiple par breakpoint** : la complexité
  (encodages supplémentaires à maintenir) dépasse le gain une fois le
  chargement différé en place ; la home mobile ne télécharge plus que
  le hero (904 Ko) au chargement.
- `preload="none"` + attachement IO plutôt que `preload="metadata"` :
  même sur le hero, le premier octet vidéo arrive après le rendu du
  poster — le LCP s'appuie sur le poster, la lecture démarre dès
  données suffisantes (marge d'anticipation 25 %).
- dust-phoenix (3,5 Mo, clip Pexels industrie) : chargement différé
  acquis automatiquement par le même mécanisme.

## 8. Chantier 64 — suite logique proposée

Les images restent le 2e poste (home : ~340 Ko de stills/posters) :
audit des dimensions servies vs affichées (srcset/sizes), formats
AVIF/WebP avec fallback JPEG, et lazy-loading hors viewport. Mêmes
quatre murs, même inventaire de référence (129), même règle : aucune
dégradation visuelle.
