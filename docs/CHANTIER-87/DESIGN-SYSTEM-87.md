# DESIGN-SYSTEM-87 — v26 « Salle des instruments » (WALL 2)

> La reconstruction garde le générateur déterministe et l'ADN de marque
> (ivoire sur encre, mono des sourcils, acid = conversion unique) et y
> superpose la couche v26 : compositions par page, visualisation de
> données cryptographiques, et hiérarchies éditoriales propres. La v21–25
> reste le socle compatible (aucun composant existant cassé) ; la v26
> s'active par classes `v26-*`.

## 1. Ce qui est conservé de la marque (identité, pas prison)

- Encre `#0c0c0c` / papier `#eee9e5` — le chrome neutre continue de
  dominer ; **aucune couleur de marque globale** (protocole v22 intact).
- Acid `#fcff55` — strictement réservé : CTA de conversion unique par
  écran + carrés actifs. Jamais sur fond clair (règle 68).
- Figtree + IBM Plex Mono ; échelle 16px (15px <650px) ; titres
  sentence-case.
- Scènes `[data-scene]` (sahara/earth/sky/dusk/terra/night/void) — les
  héros continuent de teinter.
- Étiquettes d'honnêteté (implemented/in-development/long-term) —
  promues au rang de **composant de marque visible** (badge `v26-truth`).

## 2. Ce que la v26 ajoute (les manques de l'audit §3)

### 2.1 Tokens v26 (nouveaux, calibrés)

```
--v26-viz-*       : 6 teintes neutres-serrées pour la dataviz
                    (ivoire, olive #71865d, barkhan #c1ae99, gobi #7a8185,
                     taupe #baae9b, error #dd1413) — AA sur leurs fonds.
--v26-accent-rgb  : teinte de scène dérivée pour glows (existant étendu).
--dur-*, --ease-* : existants v25, étendus (voir MOTION-SYSTEM.md).
--v26-prose      : 62ch max ; --v26-step-gutter : 2rem.
```

### 2.2 Primitives de composition (fin de la grammaire unique)

| Primitive | Usage | Remplace |
|---|---|---|
| `v26-hero-split` | hero éditorial asymétrique 5/7 | `hero()` uniforme |
| `v26-band` | bande pleine largeur, numéro mono | `section()` répétée |
| `v26-chron` | récit scrollé vertical à étapes | sections équivalentes |
| `v26-panel` | panneau technique bord-gauche (2px scène) | `cards()` en grille |
| `v26-ledger` | table registre mono, lignes cliquables | tables statiques |
| `v26-figure` | figure légendée (SVG/canvas + caption source) | `<img>` posée |
| `v26-strip` | ruban horizontal scrollable de chips/cards | grilles 3×n |
| `v26-aside` | encart latéral de preuve dans le corps | listes plates |

### 2.3 Composants de marque nouveaux

- **Badge de transparence** `v26-truth` (implemented / in-development /
  long-term / lab-proven / live) — placé adjacent au fait qualifié.
- **Signature d'empreinte** `v26-fp` — petite pastille mono affichant
  un sha256 tronqué, avec title complet, cliquable vers /proof.
- **Diagramme de chaîne** `v26-chain` — le squelette SVG
  discovery→CBOM→assessment→migration→orchestration, réutilisé en
  miniature (produits) et en récit complet (home).
- **Dataviz générée au build** (viz87.py) : barres de distribution
  (exposition), arbre de dépendances (paths), timeline (standards),
  radars de readiness — SVG inline, déterministe, bilingue.

### 2.4 Échelle typographique éditoriale

4 étapes éditoriales existantes conservées ; ajout : `--v26-lead`
(20/30 sans-serif pour ledek de section) et `--v26-micro` (12.5px mono
pour captions de figures). Titres de familles distincts : home
reste 5rem uppercase ; hubs reçoivent 3.25rem sentence-case (fini le
même gabarit) ; pages produit 2.5rem (échelle datasheet).

### 2.5 Contraste & accessibilité

Toute paire nouvelle doit passer AA sur les deux thèmes avant commit
(script contrastes étendu aux paires v26 — la batterie 85 devient
batterie 87). Touch targets ≥ 44px ; focus visible (ring existant) ;
`prefers-reduced-motion` couvre chaque animation v26 (règle §4).

### 2.6 Ce qui est interdit (le « generated SaaS look »)

Glassmorphism, gradients décoratifs, cards arrondies uniformes,
icônes emoji, ombres portées génériques, une seule couleur d'accent
déclinée partout. Le luxe v26 = matière (encre/papier), rythme,
données réelles visibles, et l'acid unique qui ne trompe jamais
sur ce qui convertit.
