# Chantiers 161-167 — la ronde VLM et ses sept corrections

La reprise commence par un audit neuf : chaque section de la production est
capturée, soumise à la relecture visuelle, notée. Sept chantiers en sortent,
un par section jugée en dessous de la barre. Chacun suit la même loi :
coder, mesurer, re-vérifier — et écarter les faux positifs avec des preuves
au DOM, pas avec des impressions.

## La table avant/après

| # | Section | Avant | Après | Ce qui a été fait |
|---|---------|-------|-------|-------------------|
| 161 | L'operating loop | 3/10 | 9/10 | le halo sous le trait actif, la plaque HARCH devenue la porte (aucune ligne ne croise le nom), le chip dit une fois, la fenêtre d'artefact à hauteur naturelle avec coupes compactes (PR review, finding), les cinq étapes tiennent sous 900px |
| 162 | Le kill chain | 5/10 | 8.5/10 | la route non éclairée lit « à venir » (trace graphite + rail pointillé sur toute la route), 46 unités de ciel mort rendues, les halos ne lavent plus les labels, les captions retrouvent leur voix, pb-24 |
| 163 | Les modules (white-box) | 6/10 | 8/10 | le débordement déclaré était un faux positif (preuve DOM : l'icône source vit hors du cadre interne, jamais hors de la carte) — la section reste à 8/10 mesuré |
| 164 | Les deux menus | 5-9/10 | 8/10 | Solutions restructuré à la grammar exacte du reference (BY NEED + BY COMPANY + carte SAMPLE REPORT + barre de pied), Platform nettoyé (4+4, l'overview en pied), quatre illustrations pixel nouvelles, chaque note tenue sur une ligne (mesuré 17px, titres 24px) |
| 165 | Le lab | 8/10 | propre | la colonne des barres 84→120px (mesuré : 113/86/78/75px suivent les pourcentages), la statique pleine largeur sur grille 2%, les captions du banc à cream-2 |
| 166 | Le same bar | 7/10 | carré | les trois tuiles deviennent carrées (aspect-square, socle remplit, illustrations recentrées, le sceau posé avec son ombre) |
| 167 | Le footer | 5/10 | signé | la grille en calque voilé à 50% fondu avant le wordmark, la rampe HARCH SECURITY se lève (0.6→0.95) |

## Les preuves, pas les impressions

- La capture « pleine page » montrait des sections vides : artefact de
  capture (les animations ne tournent pas hors viewport). Re-captures
  viewport à chaque fois.
- Les captions « coupées » du kill chain : l'animation Reveal prise au vol
  (0.65s). Vérifiées stabilisées.
- Les labels « serif » : Space Grotesk mal lu à petite taille.
- Les brackets « incohérents » entre cas : le pas de l'auto-advance.
- Le « dropdown bloqué » : l'état laissé ouvert par la sonde elle-même.
- La grille `grid-cols-[1fr_84px_74px]` du banc : le CSS dev était périmé —
  en production la grille existait ; c'est l'élargissement à 120px qui a été
  mesuré et validé en build propre.

## Les vérifications

- `tsc --noEmit` net et `next build` net à chaque chantier.
- Mesures DOM : les cinq étapes de la boucle tiennent (829-872px ≤ 900),
  les barres du banc suivent leurs pourcentages, les colonnes du banc
  303/120/74px, les cartes du menu alignées au pixel (457=457=457).
- Rondes VLM : boucle 9/10 (étapes 01 et 03) et 9/10 mobile 390px, kill
  chain 8.5/10, menus 8/10, lab propre, tuiles carrées, footer intentionnel.
- Zéro débordement horizontal sur 390px.

## Les limites, dites

- 29/44 vs 28/44 au banc se lisent proches — c'est la donnée honnête ;
  les nombres portent la différence.
- La Research nav reste une page seule (/lab), sans sous-catégorie — la
  grammar du reference.
- Les illustrations pixel du menu restent naïves par choix — « fait par un
  enfant avec des petits carrés », la demande originelle.
