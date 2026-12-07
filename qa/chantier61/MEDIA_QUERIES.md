# Chantier 61.5/61.6 — Cartographie des media queries

89 `@media` dans `main.css`. Les 3 breakpoints du Design System (58) :
**649.98 / 899.98 / 1049.98 px** (+ requêtes de comportement :
`prefers-reduced-motion`, `pointer`, `hover` — hors périmètre).

## Répartition finale

| Requête | Nombre | Statut |
|---|---|---|
| max-width:1049.98px | 22 | DS (tablette) |
| max-width:899.98px | 17 | DS (mobile large) |
| min-width:1050px | 16 | DS (desktop) |
| max-width:649.98px | 13 | DS (mobile) — dont **4 fusionnés** (3× 640px, 1× 639.98px) |
| prefers-reduced-motion | 6 | comportement (a11y), conservé |
| max-width:559.98px | 2 | micro-palier mobile, conservé (grilles 1 col) |
| pointer/hover | 4 | comportement, conservé |
| min-width:1050 + max-width:1269.98 | 2 | sous-palier desktop (nav dense), conservé |
| max-width:1250px | 1 | cas unique (.toc), conservé |
| max-width:500px | 1 | micro-palier (h1 2.5rem), conservé |
| max-width:499.98px | 1 | micro-palier (strips phone), conservé |
| min-width:900px (+range) | 2 | DS-adjacent (cards-3), conservé |
| min-width:1500px | 1 | grand écran (.term-grid), conservé |

## Décisions

1. **Fusion 640/639.98 → 649.98** (4 blocs) : la fenêtre 641-649 px
   recevait un état hybride — drawer mobile + font-size 16px desktop.
   Désormais mobile complet dans cette fenêtre (font 15px, hero
   compact, cibles tactiles élargies). Seul delta visuel voulu du
   chantier ; reflow vérifié (home 11 008 → 10 270 px de haut à 645px,
   rendu mobile propre, aucun débordement).
2. **Micro-paliers conservés** (559.98, 500, 499.98, 1250, 1500) :
   ajustements de layout précis, mesurés sur le référent — la
   normalisation mécanique vers 650/1050 aurait changé le rendu
   (règle fondateur : pas d'uniformisation artificielle).
3. Les requêtes de comportement (reduced-motion, pointer, hover) ne
   sont pas des breakpoints : hors périmètre.

## Vérification résolutions (61.6)

- 15 résolutions sur la home (375→1440) : invariants de bascule
  vérifiés (font-size 15/16 bascule exactement à 650 ; drawer ≤1049 ;
  pill nav ≥1050 ; zéro overflow).
- 4 gabarits (home, services, contact, pqc-scan) × 7 résolutions
  (375/480/640/768/1024/1280/1440) : **28/28 sans débordement
  horizontal**.
- Le comportement drawer ≤1049px est préexistant (vérifié sur HEAD) —
  la tablette garde son drawer, inchangé.
