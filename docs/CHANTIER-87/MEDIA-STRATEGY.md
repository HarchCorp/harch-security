# MEDIA-STRATEGY — WALL 2 : la matière visuelle du site 87

> Audit média (AVANT) : 7 vidéos ambient (18–45 Ko) + 28 stills webp
> (dunes/sable/CNC) — beaux, génériques, et **non cryptographiques** :
> aucun visuel du site ne parle du sujet. La stratégie 87 renverse la
> matière : la cryptographie devient le matériau visuel premier.

## 1. La hiérarchie des sources visuelles (l'ordre d'usage)

1. **Générées au build (viz87.py, SVG déterministe)** — distributions
   d'exposition, arbres de dépendances, chaîne, timeline, empreintes :
   la matière première visuelle du site devient SES PROPREES données
   réelles. Avantages : bilingue, léger, honnête (chaque figure porte
   sa source), unique sur le marché.
2. **Trame cryptographique générée (CSS/SVG)** — motifs discrets
   dérivés d'empreintes réelles (hex pattern ≤ 5% opacité, règles 68
   maintenues : jamais sur mobile, jamais décoratif sans donnée).
3. **Stills ambient existants** — conservés là où le récit parle de
   terrain/infrastructure (industries, company) ; recadrés en
   compositions asymétriques (`v26-figure` avec légende sourcée),
   plus jamais posés en rectangle dans une card.
4. **Vidéos ambient** — héros uniquement, poster + reduced-motion
   (protocole 63 inchangé).
5. **Génération d'images IA** — interdite par défaut ; tolérée
   UNIQUEMENT si elle produit un actif conceptuel cohérent clairement
   étiqueté, jamais une pseudo-preuve (aucune « capture produit »
   inventée, aucun « datacenter client », aucun dashboard fantôme).
   87 s'en tient aux sources 1–4 : zéro image générée ajoutée.

## 2. Intégration (fin du rectangle posé)

- `v26-figure` : pleine largeur, crop masqué, légende mono avec
  source — la figure est signée comme un document.
- Compositions asymétriques : texte chevauchant la marge de l'image
  (desktop), empilement vertical (mobile).
- **Image→diagramme** : le still d'un datacenter peut porter un
  surcalque SVG (points chauds cryptographiques) — le média enseigne.
- Les vidéos d'ambiance ne changent pas (acte 1 du hero uniquement).

## 3. Performance

- SVG inline < 40 Ko, `currentColor` quand possible ; pas de
  rasterisation de figures.
- Les stills gardent le système 64 (picture/webp/thumb/card).
- Aucune nouvelle requête tierce ; les figures sont dans le HTML
  (zéro requête) — le CLS des figures est réservé au CSS (aspect-ratio).

## 4. Ce que la stratégie refuse (le look « stock cyber »)

Aucun hooded hacker, aucun cadenas néon, aucun circuit bleu, aucun
« cerveau IA ». Le lexique visuel de Harch = empreintes, arbres,
distributions, chaînes, matrices — le langage réel de la discipline.
