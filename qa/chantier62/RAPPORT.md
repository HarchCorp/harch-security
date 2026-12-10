# Chantier 62 — Rapport : consolidation responsive & audit typographique

**Date** : 2026-12-06 (session 13) — **Statut** : livré, commit signé,
prod vérifiée.

## 1. L'ordre du fondateur, suivi exactement

1. **Consolidation MQ** : 3 paires de blocs adjacents de même requête
   fusionnées (89 → 86 blocs), ordre de cascade intact — pixel 8/8
   pages = 0 px. Les blocs de même requête non adjacents restent en
   place : leur fusion exigerait un déplacement de règles (risque de
   cascade) pour un gain nul.
2. **Audit des polices réellement chargées** (l'exigence « réseau ≠
   déclaré » appliquée à la lettre — interception des requêtes) :
   - Figtree est une **fonte variable** : 1 fichier woff2 latin
     (20 156 o) couvre les 4 graisses 400/500/600/700 + latin-ext
     (10 280 o) = 2 fichiers.
   - IBM Plex Mono : 3 fichiers latin (400/500/600), ~11 Ko chacun.
   - 4-5 fichiers par page, ~65 Ko totaux.
3. **Suppression des redondances** : **aucune graisse fantôme**. Le
   croisement déclaré ↔ appliqué (computed styles de tous les
   éléments) ↔ téléchargé montre : Figtree 400/500/600/700 toutes
   utilisées (700 : 7 éléments home, 18 blog) ; Plex Mono 400/500/600
   toutes utilisées (le glossaire technique consomme massivement le
   mono 500). Rien à supprimer — c'est aussi un résultat.
   - Le latin-ext Figtree est téléchargé par anticipation sur les
     pages EN (aucun caractère EN ne l'exige). Décision : conservé —
     10 Ko sur CDN partagé et mis en cache, le restreindre par langue
     ajouterait de la complexité pour un gain dérisoire.
4. **Caractères FR/EN + crypto** (vérifiés en RENDU réel, mesure de
   largeur vs fallback) : é è ê ë à â ç ù û î ï ô É È À Ç Ù « » ’ —
   ↗ ↘ → ← × ± ≈ ≠ ≥ ≤ ° µ, hexadécimal, ponctuation code : **100 %
   couverts**. « œ » (189 pages FR) rend par Figtree via latin-ext
   (32,0 vs 32,7 px de largeur fallback) — le `document.fonts.check()`
   qui le dit « manquant » est un faux négatif connu sur les subsets
   unicode-range ; le rendu mesuré fait foi.
5. **Performance avant/après** : 0 requête et 0 octet de delta (les
   fusions économisent ~90 o de CSS). Références : home 15 req /
   8,68 Mo, pqc-scan 9 req / 426 Ko, blog 18 req / 816 Ko.
6. **Quatre preuves + inventaire rejoués** : pixel 8/8 = 0 px ;
   e2e 29/29 ; interactions 14/14 ; matrice 143/143 ; garde 0/300 ;
   inventaire couleurs = **129 occurrences** (nouvelle référence
   légitime : 127 du 61 + les 2 règles light olive ajoutées en fin de
   61 après la dernière génération d'inventaire).

## 2. Découverte majeure (pour le chantier 63)

La home pèse 8,68 Mo dont **7 151 + 903 Ko de vidéo** (real-dunes.mp4
+ real-sandstorm.mp4) = **93 % du poids de la page**. Les polices
(~65 Ko) sont marginales. Le prochain levier de performance est la
vidéo : encodage réservé aux largeurs d'écran, `poster` optimisé,
chargement différé hors viewport, ou réduction du bitrate.

## 3. Incident de session (résolu, documenté)

Un `git stash` mal maîtrisé a laissé les fusions MQ de côté pendant
une vérification ; détecté par l'inventaire (129 ≠ 127) et le compte
@media (89 ≠ 86), restauré sélectivement depuis le stash, stash
nettoyé. Leçon : vérifier `git stash list` après chaque pop. Également
identifié : `test_build.sh` arrête le serveur de dev — relancer le
serveur avant chaque suite.

## 4. Chantier 63 — la suite logique

La vidéo (93 % du poids home) : audit des encodages, dimensions
réelles servies vs affichées, stratégie poster/lazy. Toujours le
quartet de preuves + l'inventaire (référence 129).
