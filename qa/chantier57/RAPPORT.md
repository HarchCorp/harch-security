# Chantier 57 — Rapport : le système d'icônes de la marque

**Date** : 2026-12-06 (session 13) — **Statut** : terminé, validé, commit signé.

## 1. Objectif

Le brief fondateur (§1) exige le système logo complet : symbole seul
dark/light/mono, lockup symbole + wordmark, variante compacte nav,
favicon et icônes applicatives, variantes petites tailles — le tout
vectoriel, reconnaissable à très petite taille, sans détails superflus.

## 2. Ce qui a été fait

### 2.1 Le générateur unique — `scripts/gen_brand_icons.py`

Tous les assets dérivent de la géométrie approuvée (neuf points, 7
brillants = H) par un seul script : aucune dérive possible entre
variantes. Le wordmark du lockup est extrait de Figtree (police variable
Google, axe poids) en chemins SVG par fontTools — lockups autonomes,
sans dépendance de police.

### 2.2 Les assets produits — inventaire exact (correction)

**11 fichiers générés** (le « 13 » de la première version de ce rapport
était une erreur de comptage incluant favicon.svg, préexistant — voir
`VERIFICATION.md` §4) :

- **Racine** : `favicon-16.png`, `favicon-32.png` (fallbacks PNG),
  `apple-touch-icon.png` (180 px, carrelage complet — copie renommée
  d'`apple-touch-icon-180.png` pour la convention iOS).
- **Assets** : `icon-192.png`, `icon-512.png` (PWA, zone sûre maskable
  80 %), `apple-touch-icon-180-white.png` (variante claire),
  `mark-dark.svg` / `mark-light.svg` / `mark-mono.svg` (symbole seul),
  `lockup-dark.svg` / `lockup-light.svg` (lockup horizontal avec wordmark
  vectorisé : Harch 600 + Security 400 à .82, cap 12.4/32, gap 11 u).

**12 URL de marque vérifiées en production** (les 11 ci-dessus +
`favicon.svg` préexistant) : md5 et commandes de re-vérification dans
`VERIFICATION.md`.

### 2.3 La règle petite taille

Sous 24 px les deux points pâles disparaissent dans l'anti-aliasing : la
variante 16 px affiche les sept points du H seuls, agrandis ×1.18 — le H
reste lisible dans l'onglet. Documenté §12.2 du doc d'identité.

### 2.4 Le câblage

- `_head()` (template.py) : SVG → PNG 32 → PNG 16 → apple-touch 180.
- `build_site.py` : copie les 11 fichiers générés + favicon.svg vers
  `dist/`.
- `test_build.sh` : échoue si un fichier manque ou si le lien
  apple-touch est absent du head construit.

## 3. Défauts trouvés par le mur qualité VLM et corrigés

1. **Wordmark du lockup inversé** (passe 1) : les coordonnées glyphe
   TrueType montent, le SVG descend — scale Y négatif ajouté à la
   transformation. Corrigé, re-validé PASS.
2. **Contraste du lockup light insuffisant** (passe 1 et 2) : le symbole
   restait ivoire sur fond clair dans le lockup ; encre #1a1815 appliquée
   au symbole ET au texte. Corrigé, re-validé PASS.
3. **Planche d'icônes** : labels qui se chevauchaient — refaite (défaut
   de l'outil de QA, pas des assets, mais re-vérifiée proprement).

## 4. Validation

| Vérification | Résultat |
|---|---|
| SVG bien formés (5 fichiers) | parse XML OK |
| VLM lockup dark (wordmark droit, alignement) | **PASS** |
| VLM lockup light après fix contraste | **PASS** |
| VLM marks seuls dark/light | **PASS / PASS** |
| VLM planche d'icônes (16 lisible, aucun cassé) | **PASS** |
| Build | 328 pages, 13 icônes dans dist/ |
| test_build.sh | parité 163/163, sitemap 326/0 doublon, 11/11 URLs, assets icônes OK |
| E2E chantier 24 | **29/29** |

Captures : `qa/chantier57/capture/` (lockups rendus sur fonds réels,
marks, planche d'icônes).

## 5. Fichiers touchés

- `scripts/gen_brand_icons.py` (nouveau) — générateur unique.
- `site/src/harch/assets/` — 12 nouveaux fichiers (PNG + SVG).
- `site/src/harch/template.py` — head : 3 nouvelles balises link.
- `site/src/harch/build_site.py` — copie des icônes au build.
- `scripts/test_build.sh` — 13 assets critiques + lien apple-touch.
- `docs/research/06-brand-identity.md` — §12 (système logo).
- `qa/chantier57/RAPPORT.md` — ce rapport.
