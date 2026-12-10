# Palantir.com — Architecture de navigation complète

**Chantier 90 — sous-agent PALANTIR_INFORMATION_ARCHITECTURE (tâche 90-A).**
Preuves : captures PS-001..PS-096 (`manifests/PALANTIR-SCREENSHOT-MANIFEST.csv`), faits DOM (`manifests/dom_facts.jsonl`), analyses VLM (`analysis/VLM-SYNTHESE.md`), faits de navigation vérifiés par automation. Chaque affirmation est étiquetée : *observation directe* (capture/DOM), *mesuré* (comptage), *estimation* (VLM), *interprétation* (déduction non prouvée).

**Objectif de ce document** : spécifier le système de navigation de palantir.com de façon qu'un ingénieur puisse le reconstruire sans revisiter le site.

---

## 1. Vue d'ensemble — un système à trois étages

| Étage | Composants | Portée |
|---|---|---|
| **1. Chrome permanent** | bandeau d'annonce global + header minimal (logo + 3 contrôles) | toutes les pages marketing |
| **2. Nav déclenchée** | overlay « Main » plein écran (nav + vedette + quick links), page dédiée `/search` | actions à la demande |
| **3. Nav de profondeur** | footer 4 colonnes (~71 liens), sous-navs contextuelles (product sub-nav, catégories newsroom, ancres careers), sidebar/TOC docs | découverte secondaire, par page |

Principe directeur *(interprétation à partir de l'ensemble des observations)* : **la navigation est cachée par choix esthétique**. Aucune barre de menu au repos ; la hiérarchie d'information est portée par la typographie des pages (titres monumentaux), et l'accès global est délégué à deux gestes explicites (« Show Navigation », « Show Search ») plus au footer. La palette est monochrome noir/blanc sur toutes les familles capturées *(estimation VLM convergente sur 24 pages)* ; le glyphe `↳` est le signe typographique des liens de second niveau *(observation directe, PS-060)*.

---

## 2. Chrome permanent — bandeau d'annonce + header minimal

### 2.1 Bandeau d'annonce global *(observation directe sur les 24 pages VLM + interactions)*

- Barre noire pleine largeur **au-dessus du header**, présente sur toutes les pages capturées (home, about, offerings, impact, careers, docs, privacy, letters, contact, search…).
- Contenu pendant la reconnaissance : « Read CEO Alex Karp's Letter to Shareholders » — lien souligné + bouton de fermeture `×`.
- *Interprétation* : bandeau éditorial piloté (mise en avant trimestrielle de la lettre actionnaire) ; c'est le seul élément de navigation « pousse » du site.
- Cible : lettre trimestrielle en cours (`/q3-2026-letter/`, famille letters).

### 2.2 Header desktop minimal *(observation directe — PS-015, PS-060 ; DOM)*

```
┌──────────────────────────────────────────────────────────────────────┐
│ [bandeau d'annonce — « Read CEO Alex Karp's Letter to Shareholders » ×]│
├──────────────────────────────────────────────────────────────────────┤
│ (logo Palantir)                        [Get Started] [🔍] [≡]          │
│                                          (plein/outline) (Search)(Nav)│
└──────────────────────────────────────────────────────────────────────┘
```

- **À gauche : logo uniquement.** **À droite : exactement 3 contrôles** : bouton `Get Started` (CTA commercial unique), bouton `Show Search` (icône loupe), bouton `Show Navigation` (icône menu). Chaque icône est dans un **cadre carré bordé 1 px séparé** *(estimation VLM : langage « blueprint »)*.
- Le header est translucide/flottant sur les pages à vidéo ou visuel plein écran (home, Sovereign AI) *(estimation VLM, PS-015/PS-035)*.
- **Aucune liste de sections, aucun mega-menu déroulant au repos, aucun lien produit visible** — c'est la signature du site.

**Spécification de reconstruction** : bandeau dismissible (persistant tant que non fermé — comportement de persistance non testé, *interprétation*), header en flex 2 zones (logo / groupe de 3 contrôles), icônes dans des boutons carrés `border:1px` sans remplissage.

---

## 3. L'overlay « Main » — navigation globale plein écran *(observation directe PS-060 desktop, PS-061/PS-063 mobile ; VLM nav-open)*

### 3.1 Structure d'écran (desktop, 3 colonnes)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ logo Palantir                          [Get Started]  [🔍]  [✕ Close Nav]     │
├───────────────────────────┬───────────────────────────┬─────────────────────┤
│ NAVIGATION (col. 1)       │ LATEST NEWS (col. 2)      │ OFFERINGS (col. 3)  │
│ Sovereign AI              │ [NEWSROOM ↳] (haut droit)│ paragraphe pitch    │
│   ↳ AIP                   │ 2 cartes presse (source + │ « Our platforms are │
│   ↳ Foundry               │  date, vignette 16:9,      │ used throughout the  │
│   ↳ Gotham                │  titre, résumé, lien       │ public, private and │
│   ↳ Ontology              │  « Read Here ↳ »…)         │ non-profit sectors »│
│   ↳ Apollo                │───────────────────────────│ ↳ Learn more about  │
│ Offerings                 │ LATEST IMPACT             │ AIP                 │
│ Impact Studies            │ IMPACT STUDY // TAMPA     │ OFFERINGS / VIEW ALL│
│ Documentation             │ GENERAL HOSPITAL (img)    │ OFFERINGS ↳         │
│ Careers                   │ VIEW ALL IMPACT STUDIES ↳ │─────────────────────│
│ Newsroom                  │                           │ QUICK LINKS (col. 3 │
│ Palantir Explained        │                           │ bas) :              │
│                           │                           │ About Palantir      │
│                           │                           │ Blog                │
│                           │                           │ Investor Relations  │
│                           │                           │ Letters from the CEO│
│                           │                           │ Privacy & Civil Lib.│
│                           │                           │ Information Security│
│                           │                           │ Cloud Partners      │
│                           │                           │ Palantir Learning   │
│                           │                           │ Customer Success Svc│
│                           │                           │ Palantir Apparel    │
│                           │                           │ Contact             │
└───────────────────────────┴───────────────────────────┴─────────────────────┘
```

### 3.2 Inventaire exact des items et cibles

| Zone | Item | Cible (URL réelle) | Famille |
|---|---|---|---|
| Main (col. 1) | **Sovereign AI** (top-level) | `/protect-your-sovereignty/` | product-initiative |
| | ↳ AIP · Foundry · Gotham · Ontology · Apollo | `/platforms/aip/` · `/platforms/foundry/` · `/platforms/gotham/` · `/platforms/ontology/` · `/platforms/apollo/` | platforms |
| | Offerings | `/offerings/` | offerings-hub (CSV : content-editorial) |
| | Impact Studies | `/impact/` | impact-studies |
| | Documentation | `/docs/` | **hors sitemap** |
| | Careers | `/careers/` | careers |
| | Newsroom | `/newsroom/` | newsroom |
| | Palantir Explained | `/palantir-explained/` | thought-leadership |
| Vedette (col. 2) | NEWSROOM ↳ · VIEW ALL OFFERINGS ↳ · VIEW ALL IMPACT STUDIES ↳ + 2 cartes d'actualités + 1 étude en vedette | `/newsroom/`, `/offerings/`, `/impact/` | — |
| Quick links (col. 3) | 11 items (liste ci-dessus) | `/about/`, `/blog/`, IR *(externe — interprétation)*, `/newsroom/letters/` *(interprétation)*, `/pcl/` *(interprétation)*, `/information-security/`, `/partnerships/cloud/`, *(URLs Learning/Apparel non vérifiées)*, `/customer-success-services/`, `/contact/` | families variées |

**Comportements observés / mesurés** :
- Les sous-items Sovereign AI apparaissent **indentés avec le glyphe ↳**, sans être déployés au clic — l'arborescence est affichée à plat *(observation directe PS-060)*.
- **État hover documenté** (PS-062) : le survol de « Sovereign AI » met en valeur l'item ; l'item « Documentation » est rendu en opacité atténuée dans la capture *(estimation VLM : état secondaire/désactivé)* — *interprétation possible : lien externe au domaine marketing traité comme mineur.*
- Fermeture : bouton « Close Navigation » en croix, en haut à droite *(observation directe)*.
- Items de nav en corps géant (~40-48 px, *estimation VLM*) : la nav est traitée comme une page éditoriale, pas comme un menu utilitaire.
- Les cartes d'actualité intègrent source + date (« THE TIMES, JUNE 9 2026 », « CNBC, JULY 1, 2026 ») *(estimation VLM sur PS-060)* — la nav fait aussi **curation de contenu**.

**Spécification** : overlay plein écran au-dessus de la page (pas de push de contenu), grille 3 colonnes (nav ~1/3, vedette ~1/3, quick links ~1/3), filets horizontaux fins entre zones, fermeture par ✕ et (non testé) touche Échap, `↳` préfixe les sous-liens. Ordre Main strict : Sovereign AI(+5 sous-items) → Offerings → Impact Studies → Documentation → Careers → Newsroom → Palantir Explained *(observation directe ; « Careers » visible sur mobile PS-061)*.

---

## 4. La recherche — page dédiée, pas un overlay *(observation directe PS-064, PS-065, PS-066, PS-096 ; DOM /search)*

- Le bouton « Show Search » du header **navigue** vers `https://www.palantir.com/search/` — page complète, historique distinct — au lieu d'ouvrir un panneau *(vérifié par automation)*.
- Faits DOM de `/search` *(mesuré, dom_facts ligne 38)* : `h1:0`, `h2:3`, `form:1`, `button:11`, `a:9` — une page utilitaire squelettique (titre absent, un formulaire, résultats).
- La recherche fonctionne : requête « ontology » testée, résultats listés *(observation directe PS-066)*.
- *Interprétation* : choix anti-overlay assumé — la recherche est une destination (deep-linkable, revenable via back), cohérent avec le refus des menus déroulants. Pour Harch : évaluer ce pattern (coût d'une navigation complète vs avantage SEO/lien partageable).

---

## 5. Le footer — second niveau de navigation *(observation directe PS-059 ; VLM letter.json footer)*

```
┌─────────────┬─────────────┬─────────────┬─────────────┐
│ OFFERINGS   │ IMPACT STUD.│ CAPABILITIES│ DOCUMENTS   │
│ ~29 liens   │ ~15 liens   │ ~14 liens   │ ~13 liens   │
│ (verticales │ (études     │ (AI + ML,   │ (Developer  │
│  industrie) │  clients)   │  AIP for    │  Community, │
│             │             │  Developers)│  Platform   │
│             │             │             │  Doc., …)   │
├─────────────┴─────────────┴─────────────┴─────────────┤
│ © 2026 Palantir Technologies Inc. — All rights reserved│
│ [US ▾] pays : US / UK / JP      [social : LinkedIn X …]│
└────────────────────────────────────────────────────────┘
```

- 4 colonnes thématiques, en-têtes en petites capitales grises espacées *(observation directe + estimation VLM)*. Comptages : Offerings ~29, Impact Studies ~15, Capabilities ~14, Documents ~13 *(mesuré à l'écran, fiabilité moyenne — comptage manuel sur PS-059)*.
- Colonne Offerings ↔ famille `offerings` (67 pages) ; Impact Studies ↔ `impact-studies` (36) ; Capabilities ↔ plateformes/capacités Foundry + use-cases AIP ; Documents ↔ `/developers/`, `/docs/`, documents de confiance.
- **Sélecteur de pays US/UK/JP** → `/`, `/uk/` (30 pages), `/jp/` (59 pages) *(mesuré)*.
- Réseaux sociaux : liens externes *(observation directe)*.
- Rôle structurel : le footer est **le seul endroit où l'ensemble du catalogue industriel (29 verticales) est exposé d'un coup** — l'overlay Main n'expose que le hub `/offerings/` *(interprétation synthétique)*.

---

## 6. Navigation dans la documentation /docs *(observation directe PS-010, PS-046, PS-052–PS-056, PS-074, PS-090 — détail dans PALANTIR-DOCUMENTATION-UX.md)*

Système indépendant du site marketing, à 3 niveaux :
1. **Barre supérieure** : logo + switcher « Documentation » (dropdown Documentation/Apollo/Gotham), **recherche centrale avec raccourci clavier affiché (⌘K)**, lien « API Reference ↗ », switcher de langue (EN + JP/KR/ZH observés), switcher de thème (7 thèmes).
2. **Barre de sections** : Capabilities ▾ · Getting started · Architecture center · Platform updates ▾.
3. **Pages intérieures 3 volets** : sidebar gauche (nav locale réductible) + contenu central (breadcrumb + H1 + bouton « Copy Markdown ») + TOC droite (« CONTENTS », entrée active accentuée) ; bouton « Send feedback » flottant.
- Onglet d'audience **CAPABILITIES / DEVELOPERS** sur le hub.
- **Rupture de registre** : la docs introduit une couleur d'accent (vert actif — *estimation VLM*), des switchers et un ⌘K, tous absents du site marketing *(observation directe comparative)*.

---

## 7. Navigation mobile (390×844) *(observation directe PS-061, PS-063, PS-076)*

```
┌──────────────────────────┐
│ logo                     │
│ NAVIGATION               │
│ Sovereign AI             │
│   ↳ AIP                  │
│   ↳ Foundry              │
│   … ↳ Apollo             │
│ Offerings                │
│ Impact Studies           │
│ Documentation            │
│ Careers                  │
│ Newsroom                 │
│ Palantir Explained       │
│ LATEST NEWS              │
│ [NEWSROOM ↗] + carte     │
├──────────────────────────┤
│ [✕][🔍]      [Get Started]│ ← barre d'actions flottante basse
└──────────────────────────┘
```

- Overlay **plein écran colonne unique**, mêmes items et sous-items ↳ que desktop *(observation directe)* — parité stricte desktop/mobile de la structure Main.
- **Barre d'actions flottante en bas** : fermeture + recherche à gauche, CTA Get Started à droite *(observation directe PS-061)* — inversé par rapport au header desktop (3 contrôles en haut) : en mobile, l'accès nav/search descend au pouce.
- Accueil mobile (PS-076) : hamburger + recherche **regroupés en bas à gauche**, CTA isolé en bas à droite *(estimation VLM home-m)* — le chrome mobile est en bas d'écran, pas en haut *(observation directe)*.
- Hiérarchie par **opacité/luminance** du texte, pas par couleur *(estimation VLM nav-open-m)*.

---

## 8. Sous-navigations contextuelles de deuxième niveau *(observation directe par page)*

| Page | Sous-nav observée | Rôle |
|---|---|---|
| `/newsroom/` (PS-023) | barre de catégories : Media Coverage, Press Releases, Blog, Letters from the CEO, Thought Leadership, Investor Relations News | filtre thématique du hub |
| `/careers/` (PS-006) | ancres secondaires : Open Positions, Getting Hired, Students and Early Talent, Life at Palantir | nav interne de page |
| `/platforms/foundry/` (PS-013) | sous-ligne : About the Ontology, Industries… | nav produit contextuelle |
| `/platforms/apollo/` (PS-003) | sous-ligne : Product, Explore Solutions… (→ `/platforms/apollo/product/`) | idem |
| `/offerings/defense/` (PS-024) | menu horizontal : Palantir Gotham, Defense Solutions ⌄, Discover by Service ⌄, Start Building ⌄ | nav d'offre sectorielle (le seul endroit avec dropdowns ⌄) |
| `/palantir-explained/` (PS-029) | nav thématique : Principles, Technologies, AI Ethics, PCL Thought Leadership (section PCL) | nav de série éditoriale |
| docs (PS-052) | sidebar gauche + TOC droite + onglets | voir §6 |
| `/blog/` (PS-005) | index de catégories listées (5) + bouton « Explore All Blog Posts » | nav par thématiques |
| `/q3-2026-letter/` (PS-020) | sélecteur de langue en liste de lignes (English / Français / Deutsch → flèches) | sélection de version |

**Pattern récurrent** *(observation directe, 9 pages)* : le deuxième niveau de nav est **contextuel à la page** (rubriques locales au-dessus du contenu), jamais global. Le seul système global de rubriques est dans l'overlay Main + le footer. Breadcrumbs observés sur : newsroom (« Palantir / Newsroom »), careers, apollo, docs, PCL/explained *(observation directe respective)*.

---

## 9. Cohérence cross-familles — invariants mesurés

1. **Chrome identique** sur 38/38 pages DOM testées : bandeau d'annonce + logo + Get Started + search + nav (comptage boutons 11-31 selon pages, cohérent avec le pattern 3-contrôles) *(mesuré, dom_facts)*.
2. **CTA « Get Started » présent sur toutes les pages capturées** *(observation directe)* — c'est le seul CTA global, redondant avec la nav : conversion permanente.
3. **Aucune page capturée n'expose de menu horizontal global au repos** ; les seuls dropdowns `⌄` observés sont sur `/offerings/defense/` et la docs *(observation directe)*.
4. **Sous-arbres locaux par famille** : chaque hub porte sa propre nav locale (newsroom catégories, offerings liste, impact grille, platforms liste) *(observation directe)* — architecture « hub-and-spoke » généralisée *(interprétation)*.
5. **Glyphe ↳** : sous-items nav, liens « Learn more », puces de fonctionnalités (use-cases AIP), liens vedette de l'overlay *(observation directe multiple)*.
6. Monochromie stricte hors médias et docs *(estimation VLM convergente)*.

---

## 10. Spécification de reconstruction (règles condensées)

1. Rendu au repos = bandeau annonce (1 lien + fermeture) + header : logo | [Get Started][Search][Nav]. Rien d'autre.
2. « Show Navigation » → overlay plein écran 3 colonnes (nav Main géante / vedette éditoriale / quick links), items exacts §3.2 dans cet ordre, sous-items ↳ visibles sans déploiement, fermeture ✕.
3. « Show Search » → **navigation** vers `/search` (page dédiée, formulaire + résultats).
4. Footer 4 colonnes (Offerings/Impact Studies/Capabilities/Documents) + copyright + sélecteur pays (US/UK/JP) + sociaux.
5. Chaque hub porte une nav contextuelle propre (catégories, ancres, sous-nav produit) ; breadcrumbs sur newsroom/careers/apollo/docs.
6. Docs = sous-système distinct : barre (switcher produit + recherche ⌘K + langue + thème) / sections / 3 volets intérieurs ; accent couleur réservé aux états actifs.
7. Mobile : overlay colonne unique (parité Main), barre flottante basse ([✕][🔍] + Get Started), chrome mobile en bas d'écran sur l'accueil.
8. Liens internes de second niveau préfixés `↳`, CTA en boutons outline 1 px, aucune couleur d'accent sur le chrome marketing.

**Captures de référence** : header/overlay PS-015, PS-060, PS-061, PS-062 (hover), PS-063 ; recherche PS-033, PS-064, PS-066, PS-096 ; footer PS-059 ; carrousel/hero PS-057, PS-058 ; docs PS-010, PS-046, PS-052–PS-056, PS-074, PS-090 ; mobile PS-076, PS-061.

**Limites** : cibles de clic non vérifiées pour Get Started et 4 quick links (IR, Palantir Learning, Apparel Store, Letters from the CEO) — étiquetées *interprétation* ; comportements Échap/focus de l'overlay non testés ; persistance du bandeau après fermeture non testée.
