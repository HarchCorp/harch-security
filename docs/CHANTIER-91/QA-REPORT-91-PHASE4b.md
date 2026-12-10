# CHANTIER 91 — PHASE 4b : la famille « /0.1 » étendue — la liste des domaines (hub produits)

> Session 38 · 2026-12-09 · portée : la section « Mission capabilities » du
> hub /products (EN+FR) — les sept domaines rejoignent la famille index
> « /0.1 » livrée en 4a.

## 1. Ce qui a été livré

| Livrable | Détail |
|---|---|
| **La rangée domaine `caps-row`** | la liste statique `<li>` (icône + titre + compteur, SANS lien) devient une rangée index CLIQUABLE : grille `index mono /0.1–/0.7 · nom display clamp(1.5rem→2.4rem) · compteur capacités · icône domaine`, filets 1px, rangée entière = `<a>` vers la page du domaine (7 liens réels, pages vérifiées existantes) |
| **CSS 91.13** (f91, append-only) | colonne compteur+icône ÉPINGLÉE (mesuré : x constants 1203/1346 sur les 7 rangées — voir §3 la chasse au défaut), focus-visible, hover (nom → ink-1, icône translate ↗), responsive <1050px |
| **Contenu inchangé** | 7 domaines, compteurs réels 5/6/3/5/5/4/3 (somme 31 = cohérent avec le titre « thirty-one »), aucune fabrique |

## 2. Défauts trouvés et corrigés (boucle VLM + mesure DOM)

| # | Défaut | Preuve | Correction |
|---|---|---|---|
| 1 | **PRÉEXISTANT — icônes de domaines invisibles depuis l'origine** : le svg `.ico` n'a AUCUNE règle de taille hors contextes dédiés (mega/cartes) — dans cette liste il se collapsait à 0×0 | VLM P1 : « icons missing » + mesure `svgW:0, svgH:0` | `.caps-arrow svg{width:1.25rem;height:1.25rem}` — re-mesuré 20×20 |
| 2 | Compteurs « texte le plus sombre de la rangée » (ink-3, 5.76:1) | VLM P1 | ink-2 (11.47:1) |
| 3 | **Colonne droite éparpillée** : compteurs à des x variables (814–973) selon la longueur du titre | VLM P2 + mesure | restructuration en grille 4 pistes + `display:contents`… qui ne suffisait pas → |
| 4 | La rangée restait ragged malgré la grille : l'`<a>` rétrécissait à sa largeur de contenu car le parent `<li>` v23 est `display:flex` | piste 2 calculée à 302px = largeur du titre (la piste 1fr n'avait pas de place) | `width:100%` sur `.caps-row` — re-mesuré : **x constants 1203/1346 sur les 7 rangées** (défaut racine : le rétrécissement flex, pas la grille) |
| 5 | `margin-left:auto` hérité de la règle v23 `.caps-txt em` poussait le compteur à la fin de sa piste | chasse au rag §3 | supprimé |

## 3. La chasse au défaut (consignée — pédagogie de la mesure)

Mesures intermédiaires pendant la correction : em.x [928…814] → restructure
grille → [944…875] → dump `gridTemplateColumns: 72px 302px 152px 51px` — la
piste 1fr ne prenait PAS l'espace libre : l'`<a>` avait rétréci
(contenu-max) dans le `<li>` flex v23 → `width:100%` → **[1203×7, 1346×7]**.
Chaque étape tranchée par `getBoundingClientRect`, pas à l'œil.

## 4. Allégation réfutée

VLM P1 : « counts sum to 32, one row is wrong (mismatch with 'thirty-one') » —
les données réelles : 5+6+3+5+5+4+3 = **31** ✓ (le comptage du VLM avait
inventé un 5 à la place du 4 d'Identity Security).

## 5. Batteries (tout vert)

build 336 · parité EN/FR 167 · test_build 13/13 · faits DOM 16/16 (0 console,
0 overflow) · liens 0 mort · E2E 110/110 · ovwX 0 en desktop et mobile 390px.

## 6. VLM (3 passes)

P1 6.5/10 (icônes invisibles + compteurs sombres + colonne éparpillée) →
P2 8/10 (icônes 20px ✓, compteurs ink-2 ✓, arithmétique confirmée) →
P3 **8/10** : « shared vertical line PASS · banding + lockup PASS · no
layout regressions; the pinned-column fix holds ».

## 7. Frontières honnêtes

- La liste des services (psvc) et l'index A–Z gardent leur v23 — la famille
  « /0.1 » est prête pour eux, c'est le prochain pas non fait ici.
- VLM P3 note des nits (alignement optique ±1px, filet du heading) —
  consignés, non corrigés.
- Production non déployée — push main uniquement.


---

# SUPPLÉMENT — PHASE 4c : les cinq offres (psvc, /platform)

> Même session, même famille : la section « What the platform delivers ».

## Livré

- `psvc-row` rejoint la famille « /0.1 » : index mono `/0.1`–`/0.5` épinglé à
  gauche (CSS 91.14, f91 append-only), titre + description dans la colonne
  principale, flèche ↗ à droite, la rangée reste le lien. Contenu inchangé.
- Alignement mesuré APRÈS polissage : **arrow/index/h3 tops égaux sur chaque
  rangée** (14905/15006/15107/15208/15309 — pitch constant 101px).

## VLM : 8/10 — « index column alignment ✓ · row family consistency ✓ · no
broken states, clipping, or contrast failures ; copy and hairlines are clean ».
Nits initiaux (arrow optical height, index ±2px) corrigés et re-mesurés.

## Batteries : build 336 · parité 167 · 13/13 · DOM 16/16 · liens 0 mort ·
E2E 110/110.
