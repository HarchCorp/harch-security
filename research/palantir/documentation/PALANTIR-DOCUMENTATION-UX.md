# Palantir.com — Le système de documentation (/docs)

**Chantier 90 — sous-agent PALANTIR_INFORMATION_ARCHITECTURE (tâche 90-A).**
Preuves : captures PS-010 (hub desktop), PS-046 (hub pleine page), PS-052–PS-056 (interactions docs), PS-074 (mobile 390×844), PS-090 (tablette 768×1024) ; faits DOM (`manifests/dom_facts.jsonl`, ligne 25) ; VLM (`vlm/docs.json`, `vlm/docs-architecture.json`) ; faits de navigation vérifiés par automation. Étiquettes : *observation directe* / *mesuré* / *estimation* / *interprétation*.

**Fait fondateur** : `https://www.palantir.com/docs/` **n'apparaît pas dans sitemap.xml** (624 URLs, 0 correspondance « docs » — *mesuré*). Le système de documentation est un sous-domaine logique du domaine marketing, mais **déconnecté du plan de découverte XML** et doté de sa propre UI.

---

## 1. Position dans l'écosystème — comment on y entre et on en sort

### 1.1 Entrées observées

| Entrée | Mécanisme | Preuve |
|---|---|---|
| Nav globale → « Documentation » | item de l'overlay Main (rendu en opacité atténuée — *estimation VLM*) | PS-060 |
| Footer → colonne Documents (« Platform Documentation ») | lien de second niveau | PS-059 |
| Page marketing `/developers/` | « Palantir for Developers » (0 H1, **146 liens**) est la passerelle brandée | PS-009, dom_facts |
| Lien « API Reference ↗ » | lien externe du header docs (sortie directe vers la référence d'API) | PS-010 |

### 1.2 Sorties observées

- **« API Reference ↗ »** (header docs) — sortie vers la référence d'API *(observation directe PS-010 ; hébergement externe non vérifié — interprétation)*.
- **Developer Community** — référencée dans la colonne Documents du footer marketing *(observation directe PS-059/letter.json ; URL non vérifiée)*.
- **Retour marketing** : le logo du header docs ramène au domaine racine *(comportement attendu non testé — interprétation)*.

*Interprétation structurelle* : la documentation est traitée comme un **produit autonome** avec ses propres audiences (CAPABILITIES vs DEVELOPERS), non comme une rubrique du site corporate. La page `/developers/` joue le rôle de **sas marketing → technique**.

---

## 2. Le hub /docs — anatomie complète *(observation directe PS-010/PS-046 ; estimation VLM pour les styles)*

### 2.1 Double barre d'en-tête

```
┌───────────────────────────────────────────────────────────────────────────┐
│ [logo] Documentation ▾   [ 🔍 Search documentation  ⌘K ]  API Reference ↗ │
│                         (switcher : Documentation / Apollo / Gotham)       │
│                            (langue : EN ▾ — JP/KR/ZH observés)              │
│                            (thème : 7 — System, light, lightBlue, lightGold,│
│                             dark, darkMint, darkSalmon)                     │
├───────────────────────────────────────────────────────────────────────────┤
│ Capabilities ▾   Getting started   Architecture center   Platform updates ▾ │
└───────────────────────────────────────────────────────────────────────────┘
```

1. **Barre principale** : logo + switcher « Documentation » (déroule Documentation / Apollo / Gotham — bascule entre les trois docs de plateforme) ; **champ de recherche central** avec raccourci clavier affiché en permanence (icône ⌘/flèche + K) ; lien « API Reference ↗ » ; **switcher de langue** (EN + JP/KR/ZH) ; **switcher de thème à 7 valeurs** (System, light, lightBlue, lightGold, dark, darkMint, darkSalmon — palette de marque testée par le sélecteur).
2. **Barre de sections (rubriques de niveau 1)** : Capabilities ▾ · Getting started · Architecture center · Platform updates ▾.

**Faits DOM du hub** *(mesuré, dom_facts ligne 25)* : `h1:0`, `h2:11`, `h3:5`, `p:8`, `img:12`, `button:31`, `a:55`, `form:1`. Un hub **squelettique** (8 paragraphes de texte seulement) dont la valeur est navigate : 31 boutons (switchers, onglets, sélecteurs) pour 55 liens.

### 2.2 Corps du hub

- **Titre de section « Explore Foundry & AIP »** avec **toggle d'audience segmenté CAPABILITIES / DEVELOPERS** à droite (actif = fond noir/texte blanc) *(observation directe PS-053)* — même information, deux lectures selon le rôle.
- **Deux cartes héro 50/50** : « Discover what's new in the platform » (fond bleu clair) et « Build AI agents & automations with AIP » (fond bleu marine foncé), chacune avec CTA « LEARN MORE ↗ » et illustration isométrique *(estimation VLM ; observation directe des libellés)*. *Interprétation* : les deux cartes fonctionnent comme démonstration implicite des registres clair/sombre.
- **« Product spotlight »** : grille de 3-4 cartes avec **captures d'écran produit authentiques** (workspace AIP carte du monde, Model Studio, Flow Capture, Pipeline Builder + Databricks), liens « ↳ Learn more » *(observation directe + estimation VLM)*.

### 2.3 Sections de la sidebar Capabilities *(observation directe PS-056)*

Section **Capabilities** déployée dans la sidebar du hub :

| Sous-section | Contenu attendu |
|---|---|
| **AI Platform (AIP)** | capacités agent/LLM de AIP |
| **Data connectivity & integration** | ingestion, pipelines |
| **Model connectivity & development** | développement de modèles |
| **Ontology** | couche sémantique (objets/actions/liens) |

Les autres rubriques observées dans la barre de sections : **Getting started** (onboarding), **Architecture center** (architecture de référence), **Platform updates** avec ses deux sous-sections **Announcements** et **Release notes** *(observation directe des libellés)*.

---

## 3. Les pages intérieures — layout 3 volets *(observation directe PS-052)*

```
┌── barre docs (logo / switcher / ⌘K / API ↗ / langue / thème) ──────────────┐
├── onglets sections ── Capabilities | Getting started | [Architecture center] │
├──────────────┬───────────────────────────────────────────┬──────────────────┤
│ SIDEBARE     │ CONTENU                                    │ TOC             │
│ (nav locale) │  breadcrumb : Architecture center /        │ CONTENTS         │
│              │  Overview                                  │  (sommaire de    │
│ ARCHITECTURE │  ─────────────────────────────             │   la page,       │
│ CENTER       │  H1 « Overview » (≈40 px, graisse légère)  │   indenté,       │
│ ▸ Overview ← │  paragraphes introductifs                  │   entrée active  │
│   AIP Foundry│  illustration pleine largeur (diagramme    │   en accent +    │
│   and Apollo │   concentrique FDE feedback)               │   flèche)        │
│   The        │  [Copy Markdown] (en haut à droite)        │                  │
│   Ontology   │  [Send feedback] flottant bas-droit        │                  │
│   system…    │                                             │                  │
└──────────────┴───────────────────────────────────────────┴──────────────────┘
```

**Composants observés** :
- **Sidebar gauche** : titre de rubrique en capitales espacées (« ARCHITECTURE CENTER »), icône de réduction, items de pages dont l'actif est sur fond gris clair avec flèche. Items observés : Overview (actif), AIP Foundry and Apollo, The Ontology system *(observation directe PS-052)*.
- **Fil d'Ariane + actions** : breadcrumb en haut du contenu, bouton **« Copy Markdown »** qui copie la page entière en markdown — signature moderne orientée LLM/agents *(observation directe)*.
- **TOC droite** (« CONTENTS ») : entrées hiérarchisées par indentation, entrée active en **vert + flèche** *(estimation VLM)*.
- **Bouton « Send feedback » flottant** en bas à droite, persistant *(observation directe)*.
- Illustrations diagrammatiques monochromes intégrées au flux éditorial *(estimation VLM)*.

**Rupture de registre chromatique** : la documentation introduit un **accent vert foncé** (onglet actif, TOC active, boutons — *estimation VLM*) alors que tout le site marketing est strictement monochrome noir/blanc *(observation directe comparative sur 24 captures)*. Les thèmes light/dark + le sélecteur 7 palettes n'existent **que** dans la docs *(observation directe)*.

---

## 4. La recherche de la documentation

- **Champ de recherche central proéminent** dans la barre docs, avec **raccourci clavier ⌘K affiché inline** dans le champ *(observation directe PS-010/PS-052)*.
- Système **distinct** de la recherche du site marketing : « Show Search » du header palantir.com navigue vers `/search/` (page dédiée plein site — PS-064/PS-066) ; la recherche docs est locale au hub.
- Le hub docs contient 1 formulaire (recherche — *mesuré*) contre 11 boutons pour `/search`.
- *Interprétation* : deux moteurs parallèles — recherche marketing (index du site) et recherche docs (index documentaire) ; le second est le seul exposant ⌘K.

---

## 5. Architecture center, Getting started, Platform updates — rôles observés

| Rubrique | Rôle observé | Preuve |
|---|---|---|
| **Architecture center** | pages de référence en 3 volets ; sidebar locale (Overview, AIP Foundry and Apollo, The Ontology system…) ; diagrammes d'architecture (vue « FDE feedback » concentrique) | PS-052 |
| **Getting started** | rubrique onboarding développeur (parcours C du document User Journeys) | barre de sections PS-010 |
| **Platform updates ▾** | sous-sections **Announcements** et **Release notes** — journal des versions de plateforme | barre de sections PS-010 |
| **Capabilities ▾** | les 4 domaines de capacités (AIP, data connectivity, model connectivity, Ontology) | PS-056 |

---

## 6. Responsive et interactions testées

| État | Résultat | Preuve |
|---|---|---|
| Hub desktop (1440×1000) | stable, layout décrit §2 | PS-010, PS-046 |
| Onglet CAPABILITIES actif | toggle segmenté rendu | PS-053 |
| Sidebar Capabilities déployée | sous-sections visibles | PS-056 |
| Page 3 volets (Architecture center) | sidebar + contenu + TOC | PS-052 |
| **Bascule thème sombre** | **échec au test** : le dropdown du thème est resté fermé (capture PS-055 « tentative de bascule thème sombre (dropdown resté fermé — thème clair) », 2 tentatives PS-054/PS-055) | PS-054, PS-055 |
| Mobile 390×844 | capturé, non analysé VLM | PS-074 |
| Tablette 768×1024 | capturé, non analysé VLM | PS-090 |

**Friction mesurée** : le switcher de thème — pièce maîtresse du système (7 thèmes) — n'a pas pu être actionné par l'automation (dropdown non ouvert en 2 tentatives). Limite de reconnaissance déclarée : comportement JS réel du sélecteur non vérifié.

---

## 7. Relation marketing ↔ documentation — le modèle complet

```
  SITE MARKETING (monochrome, nav cachée)         DOCUMENTATION (accent vert, switchers)
  ─────────────────────────────────                ──────────────────────────────────────
  /  → overlay Main ──« Documentation »──────────▶  /docs/  (hub ⌘K, onglets audiences)
  footer colonne Documents ──« Platform Doc. »───▶  /docs/
  /developers/ (« Palantir for Developers »)────▶  /docs/  (+ API Reference ↗, Developer Community)
       ▲                                                 │
       └───────────── logo / retour ─────────────────────┘ (interprétation)
```

- **Une seule frontière, trois portes** : nav Main, footer, `/developers/` *(toutes observations directes des entrées)*.
- **Aucun bouton docs dans le header au repos** du site marketing *(observation directe)* — cohérent avec le principe « nav cachée » généralisé.
- Les **langues ne se recouvrent pas** : footer marketing = US/UK/JP (locales géographiques) ; docs = EN/JP/KR/ZH (langues documentaires) *(observation directe des deux switchers)* — deux stratégies de localisation distinctes par intention *(interprétation)* : locale commerciale vs traduction technique.

---

## 8. /docs hors sitemap — implications SEO

| Fait | Preuve | Implication |
|---|---|---|
| `/docs/**` absent de sitemap.xml | *mesuré* (0/624) | la documentation n'est pas signalée aux crawlers par le plan XML |
| Entrée principale par liens internes (nav Main, footer, /developers/) | *observation directe* | la découverte dépend uniquement du maillage interne et du crawl de liens |
| Sitemap marketing uniforme (priority 0.7 / daily partout) | *mesuré* | aucune hiérarchie déclarée entre marketing et technique |
| Hub docs à 55 liens / 31 boutons | *mesuré* | hub riche en liens sortants vers l'arborescence doc |

*Interprétations (non prouvées)* : (1) Palantir traite la doc comme un actif produit (fenêtre séparée de l'audience développeur) et non comme un actif d'acquisition SEO ; (2) un robots.txt/noindex sur /docs ne peut être exclu — non testé ; (3) le choix est défendable pour une doc versionnée volatile (Announcements/Release notes), mais il prive le domaine des richesses sémantiques des pages Capabilities/Ontology, très citables pour un sujet comme la cybersécurité. **Pour Harch** : décider explicitement la position (in/out du sitemap) des futures docs — pour un jeune acteur, l'indexation de la doc technique est généralement un levier d'autorité ; Palantir peut se la permettre parce que son autorité de domaine est déjà établie.

---

## 9. Synthèse transposable pour Harch (liste de décision)

*(Interprétations/recommandations dérivées des observations ci-dessus — pas des faits palantir.com.)*

1. **Sas marketing→docs dédié** (pattern `/developers/`) : une page brandée à 100+ liens qui fait la transition narrative avant la doc pure.
2. **Hub doc à double audience** (toggle CAPABILITIES/DEVELOPERS — adaptable « PROTOCOLS/SDK ») : même corpus, deux lectures.
3. **Recherche centrale ⌘K affichée inline** — l'affichage du raccourci dans le champ est un standard dev-first à copier.
4. **3 volets + Copy Markdown + TOC active + Send feedback flottant** : le kit de lecture 2026 pour documentation technique ; « Copy Markdown » est un geste LLM-friendly immédiatement transposable.
5. **Switcher de thème et langues** dans le header doc : audience internationale technique dès le jour 1.
6. **Journal de versions à deux flux (Announcements / Release notes)** : à dupliquer pour un produit de sécurité (bulletins / CVE).
7. **Accent chromatique unique réservé au sous-système doc** : la docs peut s'écarter du monochrome marketing pour se rattacher au produit — hiérarchie visuelle par sous-système.
8. **Décision sitemap explicite** pour `/docs/**` — ne pas laisser faire par défaut ce que Palantir fait par choix.

---

## 10. Limites de la reconnaissance sur /docs

- Captures analysées VLM : 2 (hub + page Architecture center) ; 4 captures d'interaction supplémentaires non analysées par VLM (PS-053/054/055/056) mais décrites au manifest.
- Thème sombre/7 palettes : libellés observés dans le sélecteur, rendus non vérifiés (dropdown jamais ouvert).
- Docs Apollo / Gotham (switcher) : non visitées — le switcher Documentation/Apollo/Gotham n'a pas été basculé.
- Recherche docs : existence et placeholder observés ; résultats non testés (la recherche testée par automation est celle de `/search`, site marketing).
- Arborescence complète /docs (nombre réel de pages) : inconnue — hors sitemap et non crawlée au-delà du hub et d'une page intérieure.
