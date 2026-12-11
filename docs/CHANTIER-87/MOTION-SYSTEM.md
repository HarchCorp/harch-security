# MOTION-SYSTEM — WALL 2 : le système de mouvement v26

> Le mouvement devient une partie du produit : il explique des systèmes
> techniques (chaîne, dérive, scan), il ne décore pas. Toutes les
> animations sont GPU-friendly (transform/opacity), respectent
> `prefers-reduced-motion` (coupe systématique : contenu complet
> immédiatement visible), et n'entravent jamais l'accès à
> l'information (aucun scroll-hijack, aucune attente forcée).

## 1. Tokens de mouvement (calibrés, étendus des v25)

```
--dur-fast:140ms   hover/micro-interactions        --ease-ui:cubic-bezier(.2,.7,.2,1)
--dur-med:280ms   révélations de panneau           --ease-out:cubic-bezier(.16,1,.3,1)
--dur-slow:560ms   transitions de composition       --ease-expo:cubic-bezier(.87,0,.13,1)
--dur-hero:840ms   entrée cinématique du hero       --ease-flow:cubic-bezier(.65,.05,.36,1)
--dur-type:70ms   frappe du terminal (par caractère)
distances de reveal : 14px (panneaux) / 28px (sections) — jamais plus.
stagger : 40ms par enfant, plafond 8 enfants.
```

## 2. Grammaire (une raison d'exister chacune)

| Animation | Ce qu'elle explique |
|---|---|
| **Entrée de page** (hero-copy + art, 840ms expo, +1 cran de haut) | « cette page commence » — une seule fois |
| **Reveal section** (280ms, +14px, IntersectionObserver 12% once) | lecture séquentielle |
| **Chaîne scrollée** : chaque étape s'allume quand elle entre, le connecteur SVG se dessine (`stroke-dashoffset`, 560ms) | la chaîne cryptographique EST un parcours |
| **Terminal** : frappe caractère par caractère (70ms), verdict apparaît en fondu | la chaîne d'exécution d'un scan |
| **Dérive** : l'empreinte change → un flash discret bording l'actif entré en dérive | ce qu'est une dérive de périmètre (M3) |
| **Barres de distribution** : croissance de hauteur (560ms expo) une fois à l'entrée du viewport | la répartition d'exposition |
| **Morphing de rail** : la sélection d'un chip déplace le souligné au transform (pas de reflow) | la filtre actif |
| **Drawer/panneau preuve** : slide + fade (280ms), focus piégé, Esc ferme | l'inspection d'une preuve |
| **Micro-interactions** : boutons (transform scale .98 au clic), copie → « copied » 1 400ms | confirmation d'action |
| **Nav méga** (420ms ease-nav existant), drawer mobile, burger→X | navigation 84 conservée |

Interdits : rebonds génériques, parallaxe > 2 couches, autoplay vidéo
des bloqs sans contrôle, toute animation non justifiable par le
tableau ci-dessus.

## 3. Ordonnancement (le voyage, pas les snippets)

1. **Ensemble cohérent par page** : chaque page déclare une chorée
   hero→sections (delays 0/80/160/240ms max).
2. **Continuité d'état** : une interaction qui ouvre un panneau
   n'anime pas le fond (rien qui « saute » sous le focus).
3. **Scroll = narrateur** : la chaîne home avance avec le scroll
   (progression lue à 12% de marge) ; aucune autre section ne
   réagit au scroll en continu (pas de parallaxe permanente).
4. **Reprise après onglet inactif** : toutes les animations en
   `animation`/`transition` CSS pur sauf l'orchestration JS
   (rAF, annulée proprement).

## 4. Accessibilité & performance

- `@media (prefers-reduced-motion: reduce)` : toutes durées → 1ms,
  la chaîne s'affiche complète, le terminal rend son verdict
  immédiatement.
- `content-visibility:auto` sur les sections profondes (platform)
  pour limiter le coût de layout ; SVG animés ≤ 60 ko.
- Budget Lighthouse mobile maintenu (86+ avant, ≥ 86 après — la
  batterie compare à baseline AVANT 87).
