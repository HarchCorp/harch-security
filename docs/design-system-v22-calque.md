# Design system v22 « Calque »

> Passée de v21 « Basalte » à v22 « Calque » : fin de l'accent unique, logo
> sans lettres, heroes vidéo d'ambiance full-bleed, et surtout — le protocole
> de clonage mesuré qui gouvernera toutes les évolutions à partir des
> screenshots fondateur. Réponse au feedback de décembre 2026.

## Ce qui a été supprimé (feedback utilisateur, intégralement)

| Élément retiré | Raison |
| --- | --- |
| Accent periwinkle `#a6adff` global (~115 usages CSS + template) | « Faut pas qu'on ait une couleur… faut pas que tu mettes du violet partout » |
| Logo « Prisme » (sheared **H** + gradient) | « J'aime pas les lettres. Je préfère des formes bizarres, des ondes, des ronds » |
| Aurora SVG (orbit violette) en fond de hero | Remplacée par la vidéo d'ambiance |
| `_DOMAIN_ACCENT` avec acide `#fcff55` résiduel | Plus aucune couleur criarde |

## Le nouveau système

### 1. Zéro couleur de marque — des scènes d'ambiance

Le chrome UI (boutons, liens, focus, sélection) est **neutre** : ivoire
`#f3f1ec` sur encre `#0c0c0c`. La couleur ne vit que dans les **ambiances** —
comme les références : tantôt Sahara, tantôt terre, tantôt ciel.

Chaque page porte `data-scene` sur `<body>`, inféré de sa route
(`template.py: scene_for`) :

| Scène | Teinte du glow / nœud logo | Routes |
| --- | --- | --- |
| `sahara` | `#d8b878` sable chaud | accueil, pricing |
| `earth` | `#c1ae99` strates minérales | products, partners, compliance |
| `sky` | `#97b4ce` couche nuageuse | solutions |
| `dusk` | `#baa494` sable rosé | services, company, support |
| `terra` | `#9a7c65` latérite | industries |
| `night` | `#7a8185` nuit grise | resources, blog |
| `void` | `#e9e4db` neutre | contact, get-started, legal |

Les scènes teintent uniquement : les hovers glows (`--acc-rgb`), le nœud du
logo (`--sig-node`) et la vidéo du hero. Boutons et liens restent ivoire —
plus jamais « une couleur ».

### 2. Logo « Signal » — formes, zéro lettre

`template.py: logo_svg()` — ondes sonar concentriques (3 arcs), orbite
pointillée en rotation 36 s, nœud qui respire (4.6 s), pointe de flèche sur
l'orbite. Monochrome `currentColor` ; seul le nœud prend la teinte de la
scène. Favicon accordé.

### 3. Heroes vidéo d'ambiance, larges

- 7 boucles MP4 générées par ffmpeg (`scripts/gen_ambient_videos.py`) :
  champs de couleur dérivants, sourds, sans objet — 960×540, ~6 s, 18–45 Ko.
- Full-bleed `object-fit:cover`, voile gradient mesuré (haut/bas), micro-grille
  de précision par-dessus.
- `prefers-reduced-motion` → la vidéo se coupe (poster seulement).
- Home = scène `sahara` ; chaque page interne = sa scène (substitution dans
  `page()`, zéro changement côté appelants).

### 4. Le protocole de clonage — la gouvernance

`docs/clone_protocol_v22.md` est le prompt d'exécution permanent :
mesure au pied à coulisse (`scripts/screenshot_intake.py` : palette, cap-
heights, graisse, interlignage, marges, boutons, zones média, overlay),
normalisation @1440, agrégation par vote multi-captures, tokens sans nombre
magique, puis re-mesure de NOTRE rendu avec tolérances chiffrées (±5 % typo,
ΔE < 8 fonds, etc.). **Tout screenshot fondateur suivant passe par ce
protocole.**

## Vérification (preuve, pas impression)

- Build : 252 pages, 7 vidéos + posters déployés.
- QA layout programmatique : 20 pages × 2 viewports (375/1440) — zéro
  débordement horizontal, h1 unique, logo présent, vidéo de scène correcte.
- QA intake sur nos propres captures (24 captures) : zéro teinte violette
  résiduelle détectée, fonds par scène conformes, vidéo qui joue (zones hero
  teintées mesurées vs base de scène).
- Proportionnalité hero : marge gauche 94px (6.5 %), zone droite dégagée
  0.8 % de pixels clairs — la composition « large » est en place.
