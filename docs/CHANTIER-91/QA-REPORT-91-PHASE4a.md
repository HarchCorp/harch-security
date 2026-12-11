# CHANTIER 91 — PHASE 4a : la rangée index « /0.1 » (modules plateforme)

> Session 38 · 2026-12-09 · portée : la section « The seven modules » de
> /platform (EN+FR) — la première application du pattern « Our Software »
> des références fondateur (photos 4–6 : bandes filet-1px, index mono
> /0.1, noms display géants, corps discret).

## 0. Déclencheur

Le fondateur a fourni 9 captures de référence Palantir
(`/home/z/my-project/upload/1-9.PNG`, archives VLM dans
`qa/chantier91/vlm/founder-refs/`). Les patterns extraits : nav 3 contrôles,
héro plein cadre, carousel de news à onglets, **rangées index « /0.1 » à
noms display géants** (photos 4–6), témoignages en carousel à labels mono
caps (photo 8), mega-menu 3 colonnes (photo 9). L'audit site qui suit
montre : la section modules = rangées statiques sans index, sans
interaction, nom h3 en 16px — le pattern le plus distinctif de la référence
n'était nulle part sur le site.

## 1. Ce qui a été livré

| Livrable | Détail |
|---|---|
| **La rangée index `pmod-row`** | `<details>` natif : résumé en grille `index mono /0.1–/0.7 · nom display clamp(2rem→4.2rem) · badge maturité + indicateur +/−`, corps « Today » dépliable — clavier et lecteurs d'écran sans JS (dégradation = contenu complet replié visible) |
| **CSS 91.12** (f91, append-only) | bandes filet 1px pleine largeur (zéro meuble de carte), index baseline-calé sur le nom display (top mesurés égaux), badges anatomie unique 30px × 7 (mesuré), focus-visible `outline-offset 4px`, acide réservé au badge LIVE (règle 91.10 : encre en light), responsive <1050px (index/badge sur la ligne 1, nom sur la ligne 2) |
| **Contenu strictement inchangé** | les 7 modules, leurs textes what/today et leurs états réels (3 live, 2 dev, 2 designed) passent à l'identique — seule la composition change |

## 2. Interactions vérifiées (fonctionnel, agent-browser)

| Test | Verdict |
|---|---|
| Clic sur le résumé → rangée ouverte, corps visible | ✅ (`open: true`, `offsetParent` non nul) |
| Clavier : focus sur le résumé + Enter → ouverture | ✅ (rangée 2 `open: true`) |
| Sans JS (dégradation) | ✅ par construction : `<details>` natif + corps pré-rendu par la build |
| FR mobile 390px : 7 rangées, overflow 0px | ✅ (`ovwX: 0`) |

## 3. Boucle VLM (5 passes + 1 réfutation)

| Passe | Verdict | Suite |
|---|---|---|
| v1 (état de test pollué par l'anneau de focus du test clavier) | 5/10 « boxed border sur la rangée 2 » | diagnostiqué : l'anneau `:focus` laissé par le test Enter — pas un défaut du design ; re-shoot propre |
| v2 (propre, rangées hors cadre) | 7.5/10 | scroll calé |
| v3 (rangées en cadre) | 7.5/10 — vrais défauts : badges d'anatomie inégale, index pas calé sur la base du nom, focus manquant | corrigés (91.12 : `padding-top .72rem` aligné, `min-height 1.9rem` + `display:inline-flex`, `:focus-visible` ajouté) |
| v4 (mesures : top index = top nom = 1020, badges 30px × 7) | 7.5/10 — « tagline header tronquée » | **réfuté au zoom** : « Subtext is complete… no ellipsis, no overlap » + DOM `clipped: false, ellipsis jamais déclenché` |
| v5 (rangées en cadre, post-fixes) | **8.5/10** — « list module itself is tight ; banding rhythm uniform ✓, lockup holds ✓, hierarchy clean ✓ » | — |

## 4. Batteries (tout vert)

build 336 pages · parité EN/FR 167 fichiers identiques · test_build 13/13 ·
faits DOM 16/16 (0 console, 0 overflow) · liens internes 0 mort ·
E2E 110/110 · FR mobile 390px `ovwX=0`, 7 rangées rendues.

## 5. Frontières honnêtes

- Une section transformée (modules plateforme) — le pattern `/0.1` est
  prêt à être appliqué aux autres listes (hub produits par domaine,
  services) : c'est le prochain pas de la même famille, pas encore fait.
- Les réclamations VLM « advisory wrap » et « flèche CTA 1px » du v4
  relèvent du chrome global (phase 1) : consignées, non masquées.
- Production non déployée — push sur `main` uniquement, déploiement soumis
  à l'approbation du fondateur.
