# v25-motion.md — système de mouvement (chantier 83)

> Motion design pour le chantier 84. État mesuré : 93 transitions et 14
> keyframes dans main.css (audit-83). Le v25 formalise le DROIT de bouger :
> **le mouvement = retour + continuité, jamais ornement** (interdit v24
> reconduit). Tokens dans `v25-tokens.css` §mouvement.

## 1. Tokens (exécutables)

| Token | Valeur | Usage |
|---|---|---|
| `--dur-instant` | 120 ms | hover de liens, carrés ■, focus |
| `--dur-fast` | 200 ms | chips, badges, tags |
| `--dur-std` | 300 ms | boutons, champs, tabs |
| `--dur-nav` | 420 ms | navbar hide-on-scroll, drawer, mega |
| `--dur-reveal` | 420 ms | reveals au scroll (stagger 60 ms/enfant) |
| `--dur-slow` | 600 ms | panneaux plein cadre, transition de thème |
| `--ease-ui` | cubic-bezier(.37,0,.63,1) | états interactifs (mesuré v23) |
| `--ease-nav` | cubic-bezier(.65,0,.35,1) | nav/mega (mesuré v23) |
| `--ease-content` | cubic-bezier(.22,.61,.36,1) | apparition de contenu |

## 2. Le répertoire des 14 keyframes — curation v25

| Keyframe | Rôle v25 | Décision |
|---|---|---|
| `caretBlink` | curseur du hero (signature « ligne de commande ») | GARDÉ (step 1s) |
| `heroLine` | apparition des 3 lignes du H1 home | GARDÉ |
| `searchIn` | champ de recherche | GARDÉ |
| `diagIn` / `secIn` / `hlUp` | entrées de sections/diagrammes | GARDÉ (reveal) |
| `pulseDot` | point « breathing » du logo Signal | GARDÉ (sigBreath parent) |
| `sigFaint` / `sigBreath` | logo sonar — identité lente | GARDÉ (3–6 s, discret) |
| `orbSpin` | nœud du logo | GARDÉ si discret, sinon suppression au 84 |
| `auroraDrift1–4` | fond ambient des scènes | GARDÉ (alternative statique si video absente) |

AUCUNE nouvelle keyframe décorative au 84. Une animation qui n'est ni
retour (état), ni continuité (transition de contexte), ni preuve (terminal
en train de « tourner ») est un bug.

## 3. Comportements scroll (règles)

1. **Navbar hide-on-scroll** : translateY(-4.5rem) en défilement descendant,
   retour à l'arrêt, 420 ms ease-nav — GARDÉ (existant).
2. **Reveal au scroll** : `.reveal-stagger` enfants en cascade 60 ms,
   420 ms ease-content, UNE seule passe (jamais de re-trigger) ; le mur
   e2e reveal-visibility (8 pages × 2 devices) reconduit.
3. **Sommaire sticky** (template technique) : active section suivie par
   IntersectionObserver, soulignement hairline — pas de scrollspy animé.
4. **Parallax : aucun** (mesuré v23 : aucun n'existe ; l'interdit reste).
5. **Ancres** : scroll doux 300 ms UNIQUEMENT si `prefers-reduced-motion`
   non actif — sinon saut immédiat.

## 4. Interactions composants (états)

| Composant | Repos | Hover (120 ms) | Actif/Ouvet (300–420 ms) |
|---|---|---|---|
| Split button ↘ | fond plein | 80 % alpha (v23) + carré d'icône avance 2 px | label souligné |
| Onglet mega | caret masqué | chevron ▾ apparaît, entrée papier 80 % | pilule papier, panneau 420 ms |
| Terminal scan | statique | — | ligne de résultat qui « tape » (caret), 200 ms/ligne |
| Badges états | statique | — | potential : pointillé respire 2 s (inferred ≠ confirmed, visible) |
| Drawer mobile | fermé | — | slide 420 ms + overlay voile ink 60 % |
| Theme toggle | — | cross-fade 600 ms, zéro flash (inline pre-paint conservé) |

## 5. Ambiances (médias plein cadre)

- Boucles ffmpeg 18–45 KB existantes : GARDÉES, poster fallback, charge
  différé `video[poster]` après LCP.
- `prefers-reduced-motion` : vidéos PAUSÉES sur poster, reveals visibles
  immédiatement, caret figé — contenu intégral accessible sans mouvement
  (mur existant reconduit, testé e2e).

## 6. Performance (bornes)

- Aucune animation ne touche `width/height/top/left` — transform/opacity
  uniquement (audit au 84 : grep + review).
- Stagger plafonné : 8 enfants max par groupe, 480 ms total.
- Animation d'entrée UNIQUEMENT au premier scroll-into-view.

## 7. Ce que le 84 doit vérifier (critères d'acceptation motion)

1. `prefers-reduced-motion` coupe TOUT le décoratif, contenu visible.
2. Deux acides visibles / décor animé / parallax introduit = refus.
3. Chaque nouvelle transition cite son token (pas de valeur inline).
4. e2e reveal-visibility + interactions 14/14 repassés verts.
