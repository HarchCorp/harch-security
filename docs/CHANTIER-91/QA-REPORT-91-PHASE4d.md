# CHANTIER 91 — PHASE 4d : le catalogue A–Z rejoint la famille « /0.1 »

> Session 39 · 2026-12-10 · portée : la vue « A–Z catalog » du hub /products
> (EN+FR) — la quatrième liste du site entre dans la famille index.

## 0. Contexte de session — recyclage du bac à sable

Le bac à sable a été recyclé entre les sessions 38 et 39 : l'arbre de travail
local a disparu, le répertoire a été réinitialisé. Récupération complète :
`git fetch origin` + reset vers `origin/main` (cb52fca, phase 4c) — l'arbre
est restauré à l'identique. Batteries re-passées sur l'arbre récupéré :
build 336 · parité 167 · 13/13 · faits DOM 16/16 · **61068 liens internes,
0 mort** (les 20 replis `.jpg` des `<picture>` blog ont été régénérés par
`scripts/gen_still_variants_64.py`) · interactions M1/M2 + scanner
vérifiées vivantes au navigateur.

**Limite honnête de la session** : le recyclage a perdu la credential
GitHub (push → « could not read Username ») ET la clé GPG de signature.
Les commits 4409339 (fix chemins scripts) et 0c72ba2 (phase 4d) sont
tenus localement, non signés, push bloqué en attendant la restauration
de l'authentification. Aucune perte de contenu : tout est commité
localement et le dépôt distant est à jour jusqu'à cb52fca.

## 1. Ce qui a été livré

| Livrable | Détail |
|---|---|
| **La rangée produit `az-row`** | la grille uniforme de 31 cartes (v24 direction-68 : « grilles de cartes uniformes interdites ») devient 31 rangées filet-1px : index mono `/0.01`–`/0.31`, titre + claim, tag domaine + flèche ↗ à droite, la rangée entière est le `<a>` vers la page produit |
| **CSS 91.15** (f91, append-only) | grille 3 pistes `[index][titre+claim][domaine+flèche]`, focus-visible, hover (titre → ink-1, flèche ↗), responsive <1050px (index + flèche ligne 1, titre ligne 2, tag domaine masqué sur mobile) |
| **JS mis à jour** | le filtre sélectionnait `.az-card` — mis à jour vers `.az-row`, comportement identique |
| **Contraste** | index + tags domaine relevés ink-3 → ink-2 (5.76:1 → 11.47:1) |

## 2. Interactions vérifiées (fonctionnel, agent-browser)

| Test | Verdict |
|---|---|
| Vue A–Z activée → 31 rangées visibles | ✅ |
| Chip « Identity Security » → 4 rangées, 27 masquées | ✅ |
| Recherche « gateway » (tous domaines) → 1 rangée (AI Gateway, ai-security) | ✅ |
| Filtre + recherche combinés (identity + gateway) → 0 rangée | ✅ |
| Reset → 31 rangées | ✅ |
| ovwX 0 (desktop 1440px) | ✅ |

## 3. Boucle VLM (2 passes) — 2 allégations réfutées par mesure

| Passe | Verdict | Mesures |
|---|---|---|
| v1 (mauvais cadrage — liste sous le fold) | 5/10 « deliverable absent de la preuve » | re-scroll calé : `azTop` 2576 → 164 après activation de la vue |
| v2 (liste en cadre) | **7.2/10** — « row system solid · scannable left rail · domain tags good anchor » | — |

Réfutations : « SASE & Zero Trust tronqué en SALE » — mesuré
`scrollWidth == clientWidth`, `clipped: false`, `domRight` constant 1371
sur les 10 premières rangées (lecture erronée du VLM, pas un défaut) ;
« one-line rule broken on /0.07 » — les claims longs à 2 lignes (2 sur 31)
sont du vrai contenu ; la complétude du contenu prime sur l'uniformité de
rythme, décision consignée.

## 4. Batteries (tout vert)

build 336 pages · parité EN/FR 167 fichiers identiques · test_build 13/13 ·
faits DOM 16/16 (0 console, 0 overflow) · 61068 liens internes 0 mort ·
E2E 110/110 · ovwX 0 desktop.

## 5. État de la famille « /0.1 » après 4a–4d

| Liste | Rangées | Statut |
|---|---|---|
| Modules plateforme (/platform) | 7 | 4a — `<details>` dépliables |
| Domaines produits (hub /products) | 7 | 4b — cliquables, colonnes épinglées |
| Offres plateforme (/platform) | 5 | 4c — index épinglé |
| Catalogue A–Z (hub /products) | 31 | 4d — filtres + recherche intacts |

Un seul système sur les quatre grandes listes du site : filet 1px, index
mono épinglé, la rangée est le lien — EN+FR, mesuré à chaque étape.

## 6. Frontières honnêtes

- Push GitHub et signature GPG bloqués (credential perdue au recyclage) —
  commits locaux non signés en attente ; voir §0.
- Les nits VLM v2 restantes (claims 2 lignes sur 2 rangées) sont des
  décisions de contenu, pas des défauts.
- Production non déployée — pas de changement par rapport aux sessions
  précédentes.
