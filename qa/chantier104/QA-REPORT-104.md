# Chantier 104 — « No, copy all of this. Go go go. »

Date : 2026-12-10 · Direction du fondateur : les 9 captures du référent
sont LA cible. Le restart chantier 100 (papier pur, zéro média) les avait
écartées — ce chantier les copie toutes, mesures à l'appui.

## Patterns appliqués (un par capture, mesure 1440×1000)

| Capture | Pattern | Mesure après |
|---|---|---|
| 1 | Hero plein écran : vidéo de fond, titre clair, scroll cue circulaire, contrôle pause | hero 1000/1000 svh, vidéo `ambient-real-sandstorm.mp4` en lecture, h1 papier #f6f4ef weight 500, cue + pause présents, x=44 |
| 2 | Rail d'étiquettes produits + SEE ALL, chip sélectionnée inversée | 4 chips, `is-on` = fond #1a1815 / texte papier, SEE THE RECORD ↗ présent |
| 3 | Énoncé plein écran, emphase grise pâle sur le mot-charnière | (chantier 93 — vision_section, inchangé, vérifié) |
| 4/5/6 | Rangées produits bandées pleine largeur : texte court à gauche, NOM GÉANT à droite, alternance de tons, filigrane | 7 bandes full-bleed (left=0, w=1440), noms **100.8px** Space Grotesk 500, alternance #efedee6/papier, filigrane lettre géante opacité .04 |
| 7 | Split deux panneaux : photo gauche / carte blanche droite | photo x=44 w=818 / carte #f6f4ef w=491 (chantier 93 c93-more, vérifié img chargée) |
| 8 | Cartes témoignages à coin coupé, fuite à droite | (chantier 93 record_cards — c93-ear, inchangé, vérifié) |
| 9 | Méga-menu sombre 3 colonnes, connectors elbow, OFFERINGS | overlay #1a1815 ouvert, sous-liens ⌐, kicker « Offerings — live register » |

## VLM (le même instrument que les chantiers 91/93)

- **home-cin** : « full-viewport hero over a moody dusk cityscape, extreme
  contrast ~100px+ headline vs small mono utility, left column anchored
  bottom-left, generous negative space » — conforme à la capture 1.
  Défaut détecté : contraste du petit texte mono sur les zones ciel clair
  → **scrim renforcé** (0.5/0.3/0.68 au lieu de 0.42/0.18/0.62).
- **mega-menu** : « three-column overlay, dark charcoal, single acid-lime
  accent, hairline rules » — conforme à la capture 9.
- **products-bands** : « extreme contrast ~80px headline vs tiny mono
  labels » — conforme aux captures 4/5/6.

## Vérifications

- Batterie `test_build.sh` : OK (sitemap 332, 13/13 URLs).
- Tunnel scan `e2e_next_102.py` : **10/10**.
- Mobile 390 : sw==cw sur home + products ; hero 844 svh ; bandes 35.2px ;
  méga-menu ouvert, colonnes scrollables, pas d'overflow.
- Reduced-motion : vidéo non lancée (poster statique) ; no-js : poster.
- Captures : `qa/chantier104/captures/` (home-cin, mega-menu, products-bands).

## Décisions assumées

- Le terminal v26 vit dans l'écran 2 (`.hero-rest`) — la capture 1 montre
  un écran plein, pas une section partagée. CTA/proof restent dans
  l'écran 1 : ce sont les conversions.
- Les vidéos d'ambiance reviennent (7 scènes du dépôt) : autoplay géré en
  JS only, muted, playsinline, poster immédiat — aucun média externe.
- La chip « sélectionnée inversée » suit la capture 2 (fond encre).
