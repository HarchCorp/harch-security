# Chantier 170 — la ronde de production et la voix du muted

La ronde : 106 captures sur harchsecurity.tech (desktop 1440 + mobile 390),
zéro erreur console, zéro requête en échec sur les 17 pages sondées. La
relecture visuelle a remonté cinq candidats ; quatre sont morts sous la
preuve DOM, le cinquième était vrai — et il était plus profond que le footer.

## Les quatre faux positifs, écarts avec preuves

- **« CTA blanc-sur-blanc »** — le walk du header (200px de pas, tone lu à
  chaque frame) : en état stable, le bouton est ink sur papier le jour,
  blanc sur nuit la nuit. Les frames litigieuses sont les transitions 160ms
  attrapées au vol.
- **« Badge Web app clippé »** — scrollWidth 329 = clientWidth 329.
- **« Déséquilibre du same-bar »** — trois tuiles 382×382, hauteurs égales.
- **« Wordmark gris plat »** — la rampe 0.6→0.95 est le dessein (plancher
  effectif ≈ 6.4:1), réglée sur deux chantiers.

## Le vrai défaut : cream-3 sous le seuil

Les liens du footer lisaient **4.02:1** (#71717a sur #0c0d10) — sous le
4.5:1 du WCAG AA pour du 12px. Et le problème dépassait le footer : c'est
la couleur de ~800 micro-labels sur tout le site (numéros de section,
kickers, chips, chrome des mocks).

- **Le footer** — `.tree-row` passe de cream-3 à cream-2 (7.58:1), les
  glyphes ├─ └─ de .55 à .8 (5.19:1 — la décoration porte son poids), les
  trois paragraphes small et la ligne « open source » montent à cream-2.
- **Le token, scopé** — `.night { --color-cream-3: #82828b }` : 5.1:1 sur
  nuit, 4.79:1 sur le chrome night-2 des mocks, 4.65:1 sur night-3 —
  toujours la voix la plus discrète de la rampe (cream-2 lit 7.1:1),
  jamais en concurrence. Le papier garde #71717a (4.63:1 sur #fafafa) :
  le token ne bouge que là où il vit sur le sombre.

## Les pièges de la mesure, dits

- Le premier balayage site-wide mesurait contre le nuit de la section —
  les textes posés sur surfaces imbriquées (boutons, cartes) lisaient
  1.0:1. Le second résout le fond réel (remontée jusqu'au premier parent
  opaque) ; il reste sourd aux fonds en `background-image` (gradients
  Tailwind) et aux couleurs `color-mix`/oklab que le canvas ne normalise
  pas — ces entrées ont été tranchées à la main, dans le code.
- Les animations Reveal lues au vol font lire des opacités de mi-course :
  les textes « 1.00:1 » du /security et du /compare étaient des frames
  d'animation ; l'état posé est correct (kicker-acid blanc sur nuit, h1
  ink sur papier) — vérifié au code et à l'image.

## Les vérifications

- `tsc --noEmit` net, `next build` net à chaque passe.
- Le footer mesuré nœud par nœud : plus aucune entrée sous 4.5:1
  (libellés 7.58, glyphes 5.19).
- Relecture visuelle du footer : lisible, la hiérarchie tient, « subdued,
  not dimmed to illegibility ».
- Production saine avant la passe : 0 erreur console sur 17 pages × 2
  viewports.
