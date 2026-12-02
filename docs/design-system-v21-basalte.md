# Design system v21 « Basalte »

> Passée de v10 « Chergui » (harmattan-grade, footage cinématique, jaune acide)
> à v21 « Basalte » : retenue éditoriale de niveau market-leader (CrowdStrike /
> Palantir / harmattan). Réponse au feedback fondateur de décembre 2026.

## Ce qui a été supprimé (feedback utilisateur, intégralement)

| Élément retiré | Raison |
| --- | --- |
| Vidéos de fond (39 Mo de footage Pexels) | « J'aime pas du tout les vidéos » |
| Ticker « Vigie / Veille H24 24/7 » défilant | « Ça date d'avant l'IA… je déteste » |
| Bandeau « Posture opérationnelle » sous chaque hero | « On s'en fout de ça » |
| Strip cinéma 3 scènes + timecode 00:00 + play/pause | « Pourquoi il y a un timer qui bouge ? » |
| Claims « Images réelles, aucune image générée par IA » | « Qu'est-ce que je m'en fous ? » |
| Argument bilingue « EN · FR » (partout) | « J'aime pas que notre argument soit ça » |
| « Voir clair dans la tempête » | « Je suis pas trop fan » |
| Jaune acide `#fcff55` | « Beaucoup trop flashy, fait jeu vidéo » |
| Console HUD (feu tricolore, toggles, badge LIVE, sparklines) | « Tous les UI là, ça fait jeu vidéo » |
| Échelle fluide 1vw (tout gonflé) | « Tout est trop gros, trop proche de l'écran » |

## Ce qui a été conservé / affiné

- **Multi-domaines par conception** (rail des 7 domaines + line-art par domaine) — aimé du fondateur.
- Base sombre chaude `#0c0c0c` + rythme sections beiges `#eee9e5` (ADN harmattan).
- Navigation pilule flottante + méga-menus, sourcils mono ■, boutons split-cell.
- Parité EN/FR 1:1 (page par page, sans en faire un argument marketing).

## Le nouveau système

### Palette
- Accent interactif : **periwinkle `#a6adff`** (remplace l'acide) — liens, CTA,
  hovers, sélection, focus.
- Ton « données / positif » : **sage `#71865d`** — points d'état, boucle fermée.
- Chaleur : sable `#d8b878` uniquement dans l'aurora et les arts SVG.
- Texte sombre `#f3f1ec` / `#c9c6bf` / `#8f8b82` sur encre `#0c0c0c`.

### Typographie
- **Base fixe 16px** (fin de l'échelle fluide 1vw qui gonflait tout à 19-20px).
- Titres en **casse de phrase** (plus de TOUT EN CAPITALES) : hero
  `clamp(2.2rem, 3.4vw, 3.1rem)`, pages `clamp(1.8rem, 2.6vw, 2.5rem)`,
  sections `clamp(1.3rem, 1.8vw, 1.75rem)`.
- Corps 1rem/1.5, sourcils mono 11px, stats mono 12px.
- Container 82rem (93rem avant) — recul général de la composition.

### Mouvement (lent, sobre, réduit-motion aware)
- **Aurora** : 4 blobs dérivants (periwinkle / sage / sable / ardoise, 38-52s)
  + anneau orbital en line-work (3 cercles pointillés + arcs + nœuds) tournant
  en 64-110s côté droit du hero. Zéro marquee, zéro timer.
- **Logo « Prisme »** : orbite pointillée en rotation 32-46s, nœud losange qui
  respire 4.2s, H incliné -10°, dégradés sage→periwinkle (orbite) et
  periwinkle homogène (glyphe).
- Reveal au scroll + stagger de cartes conservés.

### Composants nouveaux
- `aurora()` — remplace film_layer (aucune vidéo n'est plus déployée).
- `layer_diagram()` réécrit en diagramme éditorial : 3 mouvements
  (Poser les contrôles / Opérer la veille / Prouver les résultats) + boucle
  fermée « détecter → contenir → corriger → apprendre », specs numérotées
  en hairline. Zéro console mock.
- `console_art()` dépouillé : étiquette mono + lignes d'état (plus de HUD).
- Hero interne : grille alignée en haut, respiration verticale resserrée.

### Copy
- Hero FR : « La sécurité qui se prouve. » / EN : « Security that proves
  itself. » — sous-titre « Produits, solutions et services, conçus comme un
  seul programme ».
- Preuves factuelles : 7 domaines · 31+ capacités · 9 secteurs (plus de
  « 24/7 » ni « EN · FR » en hero).
- Stats éditoriales : 7 / 31+ / 9 / 44 (glossaire).

## Vérification

- 252 pages régénérées, 0 erreur JS au chargement, 0 occurrence de
  ticker/film/trust-band/aip/news-card/« EN · FR » dans `dist/`.
- Contrôle visuel VLM (Playwright 1440×900) : home 8.5/10, produits 8/10
  « enterprise premium », plus aucun élément « jeu vidéo » signalé.
