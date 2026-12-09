# INTERACTION-ARCHITECTURE — WALL 2 : les systèmes d'interaction v26

> 87 ajoute une couche de **primitives d'interaction réutilisables** au
> `main.js` existant (déjà ~20 systèmes). Contrat commun : état réel,
> clavier, ARIA approprié, responsive, `prefers-reduced-motion`, états
> loading/empty/error quand le contenu est dynamique, provenance affichée
> quand une donnée réelle est manipulée. Aucun shell décoratif.

## 1. Le registre des primitives (implémentation v26)

| Primitive | Contrat d'interaction | Pages |
|---|---|---|
| `TerminalPlayer` | machine à états (idle→typing→lookup→verdict), replay au clic, exposes le verdict stylisé du dataset épinglé, CTA « run yours » | home |
| `ScrollChron` | récit à étapes ; IntersectionObserver révèle l'étape active ; progression (rail) ; pause clavier | home, about |
| `StepWizard` | étapes navigables (prev/next/dots/jump), état persistant pendant la session, reset | get-started, contact, pqc/roadmap |
| `ChipFilter` (existant M1) | chips comptées + compteur contextuel | étendu : industries, produits, blog, glossaire |
| `TableExplorer` | tri multi-colonnes + recherche + pagination virtuelle (20/page) | pqc/algorithms, M1 |
| `Timeline87` | jalons scrollables, filtre par époque, sources visibles | pqc/timeline, home |
| `NeedSelector` | questions en cascade → recommandation déterministe locale (matrice de correspondance publiée dans la page) | solutions, get-started |
| `Comparator` | sélection 2–3 items en vis-à-vis, colonnes verrouillées | products, M4 |
| `EvidencePanel` | clic sur un fait → panneau latéral de preuve (sha256, source, date) | /proof, M2 |
| `VerdictTeach` | verdict d'analyse → explication pédagogique dépliable | pqc-scan |
| `SessionHistory` | localStorage : scans de session listés + comparaison 2 runs | pqc-scan |
| `DistBars` | barres de distribution cliquables → filtrage du tableau lié | M1, platform |
| `TreeWalk` | arbre de dépendances : nœud cliquable → chemin surligné + compteur de sauts | M2, produits |
| `Accordion` (existant) | `<details>` natif accessible — étendu aux specs produits | datasheets |
| `CopyChip` | clic copie (fingerprint, commande QA) avec feedback « copied » | /proof, method |

## 2. Densité : l'ambition ~15/page, appliquée où elle sert

Comptage par famille (PAGE-BY-PAGE-REDESIGN §1–11) : home 16 ;
pqc-scan 14 ; platform (modules inclus) 20+ ; pqc/algorithms 12 ;
produits hub 10 ; page produit 10 ; solutions 8 ; industries 8 ;
method 8 ; get-started 8 ; glossary 6 ; blog 5 ; /proof 6. Les pages
de lecture pure (legal) n'en reçoivent pas plus — la densité suit
l'usage.

## 3. Règles de comportement

1. **Aucun état simulé** : une interaction qui montre un résultat le
   calcule depuis un dataset réel embarqué/épinglé, ou délègue à
   l'API réelle (scan). Les exemples lab portent `v26-truth=lab`.
2. **Provenance adjacente** : chaque interaction manipulant des
   données réelles expose sa source (artefact + sha256 + date) dans
   le panneau ou sous la figure — pattern M1 (85) généralisé.
3. **Dégradation no-JS** : le contenu pré-rendu au build reste lisible
   (tabs = sections empilées, terminal = verdict statique affiché,
   filtres = liste complète) — l'expérience 85 « six étapes
   pré-rendues » devient la règle v26.
4. **Clavier d'abord** : chaque primitive interactive est atteignable
   en Tab, opérable en touches (flèches/Espace/Esc), avec focus
   visible ; `aria-expanded`/`aria-selected`/`role` posés.
5. **Mobile = recomposition** : rails horizontaux scrollables, tables
   en mode fiches empilées (pattern M4 85), jamais de scroll-x de
   contenu.
6. **Zéro fuite console, zéro 404 d'asset** — la batterie le vérifie.

## 4. Instrumentation (honnête)

Les interactions n'ajoutent AUCUN tracker tiers. Un compteur
d'utilisation local (optionnel, localStorage) peut afficher « vous avez
exploré 4 modules » — jamais d'exfiltration.
