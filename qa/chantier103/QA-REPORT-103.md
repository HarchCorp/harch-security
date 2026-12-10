# Chantier 103 — « why is the website still the same? » : la réponse mesurée

Date : 2026-12-10 · Question du fondateur : le site ne ressemble pas
encore aux captures Palantir. Ce chantier est la réponse, mesurée.

## 0. Diagnostic (fait sur la production, pas deviné)

1. **Le déploiement est à jour** : `renderNext` du chantier 102 est
   servi en production, les 12 @font-face se chargent (200), le CSS
   est la feuille fingerprintée du restart. Rien n'est bloqué.
2. **Le manque est RÉEL et mesurable** — trois mesures, avant/après :

| Mesure (1440px) | Avant | Référent fondateur | Après |
|---|---|---|---|
| h1 x (home) | 208 (copy centrée) | ~43 (edge axis) | **44** |
| h1 x (pages) | 144 (container) | ~43 | **44** |
| noms de modules /0.1–/0.7 | 18px | 100–200px | **64px** (clamp 36→64) |
| titres A–Z (31 capacités) | 17px, sans-serif | display | **37px** Space Grotesk |

Le restart (chantier 100) avait gardé le squelette du layout
historique (container centré 76rem) et perdu la discipline d'échelle
des chantiers 91/93 : hiérarchie par la TAILLE, contenu sur l'axe
gauche bord à bord.

## 1. Le correctif (3 lignes de système, zéro page par page)

- `--container: 87rem` + `--gutter: 1.25rem` (au lieu de 76rem +
  clamp 3vw) → à 1440 : (1440−1392)/2 + 20 = **44px** du bord, la
  marge du référent, sur TOUTES les pages (un seul token).
- `.home-hero .hero-copy{margin-inline:0}` — le héros home arrive sur
  l'axe, comme les pages internes.
- `.pmod-name` : `clamp(2.25rem,4.5vw,4rem)` en Space Grotesk 500 —
  le nom géant du référent captures 4/5/6 ; la structure (filet +
  index mono + badge) ne bouge pas.
- `.az-main h3` : `clamp(1.6rem,2.6vw,2.5rem)` — les 31 capacités
  de la page produits passent à l'échelle display, descriptions
  14px : le contraste de taille qui fait la signature Palantir.

## 2. Vérifications (toutes vertes)

- Batterie `test_build.sh` : build 336, parité 167, sitemap 332,
  13/13 URLs.
- Tunnel scan (chantier 102) rejoué : **10/10**.
- Overflow : 0 — 7 lignes pmod + 31 lignes A–Z mesurées
  scrollWidth==clientWidth ; mobile 390 : sw==cw sur home/platform/
  products (36px module, 20px A–Z en clamp mobile).
- Thème : paper par défaut confirmé en contexte vierge (la bande
  sombre en haut est l'ADVISORY encre, volontaire — équivalent du
  bandeau d'annonce des captures 1/2).

Captures : `qa/chantier103/captures/` (home-axis, platform-pmod,
products-az).

## 3. Ce qui reste franchement éloigné du référent

Les captures 1 et 2 (hero plein écran avec média, carrousel à slides
adjacentes visibles) : notre héros home est texte + preuve + terminal
sur papier — pas un média plein viewport. Le chantier 93 avait
transcrit ces captures sur l'ancien front (sombre) ; le restart papier
les a volontairement écartées (zéro vidéo d'ambiance). Si le fondateur
veut le hero-média plein écran, c'est une décision de direction, pas
un bug : disons-le franchement plutôt que de le faire à moitié.
