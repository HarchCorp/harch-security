# AUDIT-88 — WALL 1 : l'audit intégral des familles restées 84/85

> Chantier 88 — Complete Experience Reconstruction. Audit exécuté le
> 2026-12-09 sur `harch-security` @ `38fa68e` (clôture 87), build rejoué
> vert avant audit (336 pages HTML, parité EN/FR 167/167, sitemap 332 URLs
> 0 doublon, 13/13 URLs servies). Sources : lecture des rendus réels
> (`build_site.py` 3 082 l., `build_v4.py` 1 519 l., modules de données),
> inventaire URL complet (167 pages/locales), couches v26 existantes
> (`main.js` 2 198 l., `main.css` 4 699 l., `viz87.py` 328 l.).

## 1. Inventaire complet (167 pages/locale, chaque URL classée)

| Famille | Pages | État réel | Verdict 88 |
|---|---|---|---|
| `index` (home) | 1 | **87** : terminal vivant, faits, chaîne scrollée, salle, figures | conservé (référence) |
| `proof`, `pqc-scan`, `get-started`, `method` | 4 | **87** : ledger, pédagogie verdicts, entonnoir matrice, registre | conservé |
| `pqc/algorithms`, `pqc/timeline` | 2 | **87** : table triable, figure SVG | conservé |
| `platform` | 1 | **85+87** : modules M1–M4 interactifs + pager M1 | conservé |
| `pqc` hub + 10 sous-pages restantes | 11 | hub 54 ; sous-pages lecture 1 colonne | **pqc hub quadrants + sous-pages à reconstruire** |
| `products` hub + 7 groupes + 31 capacités | 39 | hub 87 (rail + chaîne mini) ; **31 pages détail : 0 interaction** | **datasheet interactive à construire** |
| `solutions` hub + 8 | 9 | hub : 1 système (chips) ; **détails : 0 interaction** | **sélecteur de besoin + 3 actes à construire** |
| `industries` hub + 9 | 10 | hub : 1 système (matrice chips) ; **détails : 0 interaction** | **trieur d'exigences + chaîne d'attaque à construire** |
| `services` hub + 10 | 11 | hub : 1 système (parcours jr) ; **détails : scope statique, 0 interaction** | **canvas de service à construire** |
| `blog` hub + 8 articles | 9 | hub : chips + recherche (ok) ; **articles : 0 interaction, prose dense** | **lecture instrumentée à construire** |
| `resources` + glossary 50 | 51 | lettres ; **pas de recherche instantanée** | recherche à construire |
| `contact` | 1 | formulaire 2 étapes réel (22/22) | qualification 3 étapes à construire |
| `pricing` | 1 | estimateur est (chips → modèle) existe | à relier + table comparative |
| `company` about/careers/newsroom/contact | 4 | prose + stack values | about : timeline chantiers à construire |
| `partners` hub + 3 | 4 | 0 interaction | maillage à construire |
| `support`, `compliance`, légal | 5 | lecture | maillage proof à construire |

## 2. Le constat central (mesuré sur le code réel)

**Grammaire unique résiduelle** — `render_solution`, `render_industry`,
`render_service`, `render_product`, `render_blog_post` partagent le même
squelette : `hero()` + bandeau statut + prose + `cards()`/`list_block()` +
related + `faq()`. C'est exactement la grammaire `section→cards` que
l'audit 87 (§3.1) désignait comme défaut bloquant — elle reste servie
sur **67 pages détail × 2 locales = 134 fichiers** (solutions 8,
industries 9, services 10, produits 31, articles 8, partenaires 3...).

**Densité interactive** — hors les hubs (1 système chacun) : les pages
détail offrent accordéon FAQ + hover cards. L'ambition ~15 interactions
de la page 87 n'existe nulle part dans ces familles.

**Substance disponible non exprimée** — les modules de données portent
déjà `rules` (inclus/exclu/prérequis) pour les 10 services, `process`,
`deliver`, `priorities` par secteur, `caps`/`uses` par produit, sections
d'articles. La matière du canvas interactif existe ; elle est rendue
en listes plates.

**Vide visuel spécifique** — aucune figure par famille : un secteur
n'a pas de diagramme de menace, une solution n'a pas de schéma de
mécanisme, un service n'a pas de vue d'interface, un produit n'a pas de
carte de dépendances. `viz87.py` (7 générateurs) ne sert que home/proof/
scan/timeline/products hub.

## 3. Ce que 88 hérite (les actifs à réutiliser)

1. **Primitives v26 prêtes** (`main.js`) : TerminalPlayer, ScrollChron,
   StepWizard (+ matrice publiée), TableExplorer (tri+pagination),
   DistBars (figure↔filtre), EvidenceDrawer, VerdictTeach, CopyChip,
   NeedSelector — déployées sur 9 URLs seulement.
2. **viz87.py** : 7 générateurs SVG déterministes bilingues, tout est
   compté depuis les artefacts épinglés (zéro valeur inventée).
3. **Conventions d'honnêteté** : bandeaux statut, badges, frontières —
   à préserver à l'identique dans chaque nouveau canvas.
4. **Générateur déterministe** : parité EN/FR par construction, rebuild
   0,3 s, batteries reproductibles (109/109 + 96/96 à maintenir vertes).

## 4. Décisions d'architecture (WALL 1 → WALL 2)

1. **Pas de nouvelle famille de templates** : les rendus familiaux sont
   réécrits **en place** (mêmes signatures `render_*(loc, s)`, mêmes
   routes, mêmes slugs) — la parité et le sitemap restent garantis par
   construction, les batteries 30/85 rejouent sans modification de
   contrat (hors extensions de compteurs).
2. **Extension des données, jamais d'invention** : chaque nouveau module
   interactif (chaîne d'attaque, mécanisme, étapes de process, dépendances)
   est **dérivé des données existantes** (priorités, rules, caps, uses,
   related) ou **compté depuis les artefacts épinglés** — même règle
   que viz87 : zéro valeur fabriquée.
3. **Couche v27 = v26 généralisée** : les primitives interactives sont
   les mêmes (StepWizard, ChipFilter, TableExplorer, EvidenceDrawer) ;
   la couche visuelle ajoute les signatures de famille (5 compositions
   distinctes) sans casser v21–26 (aucun composant existant modifié).
4. **Les 31 pages produit reçoivent un datasheet généré** : spécifications
   comparées (vs frères du groupe), carte de dépendances (related →
   mini-graphe), accordéon capacités — tout dérivé, aucune page
   artisanale invalide.
5. **Conversion qualifiée partout** : chaque CTA de famille porte son
   topic pré-rempli (`?topic=assessment|incident|audit|partner`) —
   le formulaire contact reçoit une 3e étape récap avant envoi réel
   (api/lead 22/22 inchangé).

## 5. Ordre d'exécution (murs 2→3)

Fondations JS/CSS/viz88 (W2) → solutions (hub+8) → industries
(hub+9) → services (hub+10) → produits détail (31+7) → blog (8) →
pqc hub + sous-pages → glossary/about/partners/support/compliance →
parité FR intégrale en continu (générateur : chaque nouveauté naît
bilingue) → batteries W4 → production W5.
