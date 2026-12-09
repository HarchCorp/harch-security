# Palantir.com — Sitemap hiérarchique complet (palantir.com)

**Chantier 90 — reconnaissance UX pour Harch Security.** Document produit par le sous-agent PALANTIR_INFORMATION_ARCHITECTURE (tâche 90-A).

**Sources de preuve** : `sitemap/sitemap.xml` (624 `<url>` — comptage mesuré), `inventory/PALANTIR-PAGE-INVENTORY.csv` (624 lignes, 21 familles — classification mesurée), `manifests/PALANTIR-SCREENSHOT-MANIFEST.csv` (96 captures PS-001..PS-096), `manifests/dom_facts.jsonl` (38 pages), `analysis/VLM-SYNTHESE.md` (24 analyses visuelles), faits de navigation vérifiés par automation.

**Convention d'étiquettes de confiance** : *observation directe* (vu en capture/DOM), *mesuré* (comptage sur sitemap/CSV), *estimation* (VLM, valeurs approchées), *interprétation* (déduction non prouvée).

---

## 1. Vue d'ensemble du domaine

| Indicateur | Valeur | Confiance |
|---|---|---|
| URLs dans le sitemap XML | **624** | mesuré (`grep -c '<loc>'` = 624) |
| Familles d'information classées | **21** | mesuré (inventaire CSV) |
| Profondeur maximale observée | **5 niveaux** (ex. `/jp/solutions/public/defense/solutions/`) | mesuré |
| Format du sitemap | 1 seul `<urlset>` plat (pas de sitemap index) | observation directe (en-tête XML) |
| Priorité / fréquence | `priority=0.7` et `changefreq=daily` **uniformes sur les 624 URLs** | mesuré |
| `lastmod` | 4 valeurs distinctes, toutes dans la même seconde (`2026-12-07T19:04:35.608/.609/.610/.611Z`) → horodatage de génération, pas de fraîcheur réelle | mesuré |
| Page hors sitemap majeure | **`https://www.palantir.com/docs/`** (0 occurrence de « docs » dans le sitemap) | mesuré |

L'arborescence ci-dessous regroupe les 624 URLs en **8 pôles** (certains hubs changent de famille CSV : `/platforms/` et `/offerings/` sont classés content-editorial dans l'inventaire). Les listes longues sont données par **structure + échantillon + compte exact** ; les listes courtes sont exhaustives.

### Arbre racine (structure logique, comptes mesurés)

```
palantir.com (624 URLs, sitemap plat)
├── ACCUEIL & SYSTÈME (5)
│   ├── / .................................................. racine (root-home, 1)
│   ├── /search/ /500/ /pagenotfound/ /sitemap/ .......... utilitaires (system, 4)
│   └── [hors sitemap] /docs/ ............................. hub documentation (observation directe)
├── PLATEFORMES — « Sovereign AI » (31)
│   ├── /protect-your-sovereignty/ .......................... campagne d'entrée (1)
│   ├── /platforms/ ......................................... hub catalogue (1)
│   ├── /platforms/{aip,foundry,gotham,ontology,apollo}/ .... 5 pages produit (5)
│   ├── /platforms/aip/{agentcamp,bootcamp,defense}/ ........ (3)
│   ├── /platforms/apollo/{content-hub,get-started,product,solutions}/ (4)
│   └── /platforms/foundry/** ............................... 17 URLs (page produit +
│       16 capacités : data-integration + pipeline-builder, digital-twin,
│       dynamic-scheduling, foundry-ontology, foundry-rules, integrations + 4 sous-
│       intégrations, marketplace, open-architecture, plans, process-mining, streaming)
├── OFFRES PAR INDUSTRIE (68 : hub + 67 famille offerings)
│   └── /offerings/ → 37 verticales (31 à page unique + 4 multi-pages + 2 sous-arbres) :
│       ├── /offerings/defense/** .......................... 12 pages (army, navy, air-space,
│       │   community, news, secure-collaboration/{capabilities,contact,features},
│       │   solutions, systems-integration)
│       ├── /offerings/palantir-for-builders/** ............ 15 pages (startups, SMBs,
│       │   building-blocks, news, service-providers/{10-x, codestrap, ethicrithm,
│       │   forgesight, fourth-age, foxtrot, ontologize, proxet, sibyl})
│       └── verticalités 1-page : anti-money-laundering, crypto, energy, insurance,
│           intelligence, retail, semiconductors, supply-chain, utilities, health…
├── PREUVES CLIENTS (36 + 29)
│   ├── /impact/ ........................................... hub (1)
│   ├── /impact/{airbus, cleveland-clinic, tampa-general-hospital, sompo×2,
│   │   world-food-programme, swiss-re, ringier, kindermorgan, jacobs, …} (35)
│   └── /partnerships/ → 29 pages partenaires (aws, microsoft, databricks, oracle,
│       snowflake, google-cloud, deloitte, pwc, bain, accenture, fujitsu, …)
├── ÉDITORIAL & CAMPAGNES (105 net)
│   ├── content-editorial 48 (dont /platforms/ et /offerings/ déjà comptés ci-dessus) :
│   │   /explore/** (6), /pcl/** (10), /new-homepage/, /interoperability/,
│   │   /trust-in-data/, interviews, tribunes, éditorial PCL…
│   ├── /product-initiative/45 (dont /protect-your-sovereignty/ déjà compté) :
│   │   campagnes racines : shipos, warpspeed, titan, migration, chain-reaction,
│   │   sovereign, sovereignaios, alpha, army-vantage, foundation/** (16), rubix,
│   │   security-forge, unlock, veterans, …)
│   ├── /use-case-aip/9 : /aip-for-{asset-maintenance-scheduling, ehs-risk-management,
│   │   maintenance-assistance, program-knowledge-management, …}
│   ├── /thought-leadership/3 : /insights/, /master-classes/, /palantir-explained/
│   ├── /developers/2 : /developers/, /aip/developers/
│   └── /blog/ (1)
├── NEWSROOM & LETTRES (204)
│   ├── /newsroom/ (hub) → /newsroom/press-releases/** (93), /newsroom/media/** (8),
│   │   /newsroom/thought-leadership/ (1)
│   └── Lettres actionnaires : 101 pages en 2 emplacements
│       ├── /qX-YYYY-letter/{en,fr,de} au niveau racine (49 pages, 12 trimestres 2023-2026
│       │   + /2022-annual-letter/)
│       └── /newsroom/letters/** (52 pages : hub + annuelles + lettre-CEO historiques)
├── LOCALISÉ (91)
│   ├── /jp/** (59) : accueil, solutions/** (27), platforms/** (17), casestudies (7),
│   │   about, alpha, contact, home, newsroom, privacy, form-submission-thank-you
│   ├── /uk/** (30) : accueil, careers, contact, defence, explore/** (7), government (3),
│   │   whitepapers, get-started, request-a-meeting…
│   └── /in-defense-of-europe/{en,fr} (2)
└── INSTITUTIONNEL (55)
    ├── /careers/** (19) : careers, open-positions, getting-hired/** (6 essais),
    │   life-at-palantir, students/** (3), meritocracy-fellowship, american-tech-fellowship…
    ├── /legal-policy-trust/14 : privacy-and-security, terms, cookies, information-security,
    │   human-rights, climate-pledge, responsible-disclosure, us-public-policy-positions…
    ├── /events/11 : aipcon, devcon/** (5 éditions + archives), hannover
    ├── /market-studies/6 (hub + études annuelles 2024-2026 + /download/)
    ├── /about-company/3 : /about/, /attributes/, /first-breakfast/
    └── /contact-conversion/2 : /contact/, /contact/get-started/
```

*(Les comptes par famille sont mesurés sur l'inventaire ; certains pôles regroupent plusieurs familles CSV.)*

---

## 2. Sous-arbres détaillés par famille

### 2.1 Newsroom — 103 pages *(mesuré)*

| Sous-section | Compte | Échantillon d'URLs réelles |
|---|---|---|
| Hub | 1 | `/newsroom/` |
| Press releases | 93 | `/newsroom/press-releases/hertz-partners-with-palantir-to-drive-operational-excellence/` *(capturée, PS-031)* ; `/newsroom/press-releases/army-selects-palantir-to-build-titan-program-competitive-prototype/` ; `/newsroom/press-releases/cdc-partners-with-palantir-to-bolster-the-fight-against-covid-19/` |
| Media coverage | 8 | `/newsroom/media/die-welt-8-4-2023/`, `/newsroom/media/lesechos/2-2-2023-francais/`, `/newsroom/media/lobs3-13-2023/english/` |
| Thought leadership | 1 | `/newsroom/thought-leadership/` |

Structure observée du hub *(observation directe, PS-023)* : barre de catégories **Media Coverage, Press Releases, Blog, Letters from the CEO, Thought Leadership, Investor Relations News**, deux grandes cartes d'entrée (Media Coverage / Press Releases). 93 communiqués = 1 page index + 92 articles.

### 2.2 Lettres aux actionnaires — 101 pages *(mesuré)*

Double système d'URLs pour le même corpus *(observation directe sur le sitemap)* :

- **Racine, motif trimestriel** : `/q3-2026-letter/` *(capturée, PS-020)* + `/q3-2026-letter/{en,fr,de}/` — 12 trimestres couverts (q3-2023 → q4-2025, q1/q2/q3 2026), 4 pages chacun (passeur + 3 langues).
- **Sous `/newsroom/letters/`** (52) : hub + lettres annuelles 2022-2024 (`/newsroom/letters/2023-annual-letter/{en,fr,de}/`) + lettres CEO historiques datées (`/newsroom/letters/letter-to-shareholders/november-7-2022/{en,fr,de}/`, `/newsroom/letters/in-defense-of-europe/{en,fr}/`, `/newsroom/letters/aip-in-action/`…).

La page passeur trimestrielle affiche un **sélecteur de langue en liste** (English, Français, Deutsch) — observation directe PS-020/VLM `letter`. *Interprétation* : la version racine est la porte « marketing », la version newsroom est l'entrée « archive ».

### 2.3 Sous-sites localisés — 91 pages *(mesuré)*

| Locale | Compte | Structure |
|---|---|---|
| **JP** | 59 | `/jp/` (accueil) + `/jp/home/` + sous-arbres propres : `solutions/**` (27 — y compris `public/defense/solutions/` à 5 niveaux), `platforms/**` (17, miroir partiel de l'anglais), `casestudies/**` (7), `about`, `alpha`, `contact`, `newsroom`, `privacy`, `form-submission-thank-you` |
| **UK** | 30 | `/uk/` (accueil) + `careers`, `contact`, `defence`, `explore/**` (7), `government` (3), `healthcare`, `retail`, `get-started`, `request-a-meeting`, whitepapers (`workforce-optimisation`, `carbonreductionplan`)… |
| Campaign | 2 | `/in-defense-of-europe/{en,fr}/` |

*Interprétation* : JP est une **localisation complète** (hub solutions propre), UK est un **sous-site commercial ciblé** (défense + gouvernement + finance publique). Le sélecteur pays du footer (US/UK/JP — observation directe PS-059) est cohérent avec ces trois locales.

### 2.4 Offerings — 67 pages *(mesuré)*

Hub `/offerings/` *(capturé, PS-026)* : liste éditoriale en lignes à filets — titre / description / `Learn More →`. 37 verticales : ~31 d'une page (anti-money-laundering, crypto, energy, insurance, intelligence, iot, life-sciences, procurement, retail, semiconductors, supply-chain, utilities…), 4 multi-pages (financial-services, federal-health, health, supply-chain) + 2 sous-arbres profonds : `defense/**` (12) et `palantir-for-builders/**` (15, dont un annuaire de 9 « service providers »). *Interprétation* : le pattern « une verticale = une page » maximise les pages de destination SEO par industrie.

### 2.5 Content-editorial / product-initiative / autres éditoriaux — 108 pages *(mesuré)*

- **content-editorial (48)** : `/explore/**` (biomanufacturing, navy, oil-and-gas, retail, telecommunications — *PS-011*), `/pcl/**` (10 pages Privacy & Civil Liberties Engineering), tribunes (« Palantir is not a data company »), `/interoperability/`, `/security-advisories/log4j-vulnerability/`.
- **product-initiative (45)** : campagnes racine — `/shipos/` *(PS-034)*, `/warpspeed/` *(PS-039)*, `/titan/` *(PS-037)*, `/chain-reaction/` *(PS-007)*, `/migration/` *(PS-022)*, `/sovereignaios/` *(PS-036)*, `/protect-your-sovereignty/` *(PS-035)*, `/foundation/**` (16 pages), `/alpha/`, `/army-vantage/`, `/rubix/`, `/security-forge/`…
- **use-case-aip (9)** : `/aip-for-asset-maintenance-scheduling/` *(PS-038)* + 8 variantes (ehs-risk-management, wastewater-system-optimization, public-consultation-analysis…).
- **thought-leadership (3)** : `/palantir-explained/` *(PS-029 — série numérotée d'épisodes)*, `/insights/`, `/master-classes/`.
- **developers (2)** : `/developers/` *(PS-009)*, `/aip/developers/`.
- **blog (1)** : `/blog/` *(PS-005 — hub de catégories uniquement dans le sitemap)*.

### 2.6 Institutions & services — 59 pages *(mesuré)*

- **careers (19)** : `/careers/` *(PS-006)* + `open-positions`, `getting-hired/**` (6 articles : the-phone-interview, writing-good-code, solving-technical-problems…), `life-at-palantir`, `students/**`, `meritocracy-fellowship`, `american-tech-fellowship`, `infrastructure`.
- **legal-policy-trust (14)** : `/privacy-and-security/` *(PS-032)* + `data-request/`, `terms-and-conditions`, `cookie-statement`, `information-security`, `human-rights`, `modern-slavery-statement`, `climate-pledge`, `responsible-disclosure`, `us-public-policy-positions`…
- **events (11)** : `/aipcon/`, `/devcon/` + 4 éditions archivées + `devcon-submit`, `devcon-archive`, `hannover`.
- **market-studies (6)** : `/market-studies/` + 4 études annuelles + 2 `/download/`.
- **about-company (3)** : `/about/` *(PS-001)*, `/attributes/`, `/first-breakfast/`.
- **contact-conversion (2)** : `/contact/` *(PS-008)*, `/contact/get-started/`.
- **system (4)** : `/search/` *(PS-033)*, `/500/`, `/pagenotfound/`, `/sitemap/`.

### 2.7 Hors sitemap : la documentation *(observation directe)*

`https://www.palantir.com/docs/` et son arborescence (Capabilities, Getting started, Architecture center, Platform updates, ~50 liens dans le DOM du hub : `a:55`) **n'apparaissent pas dans le sitemap.xml** (0 correspondance « docs »). Le hub docs est atteint depuis la nav Main (« Documentation ») et le footer (colonne Documents). *Implication SEO — interprétation* : la documentation technique est dé-indexée du plan de découverte XML ; elle vit hors du système marketing. Voir `research/palantir/documentation/PALANTIR-DOCUMENTATION-UX.md`.

---

## 3. Table des liens croisés observés (nav ↔ familles)

Toutes les cibles ci-dessous sont *observations directes* (overlay PS-060/PS-061, footer PS-059, carrousel PS-057/PS-058, docs PS-010/PS-052-056).

| Point d'entrée UI | Items observés | Familles/URLs cibles |
|---|---|---|
| **Header → « Show Navigation »** (overlay Main) | Sovereign AI (top-level) | → `/protect-your-sovereignty/` (product-initiative) |
| | Sovereign AI ↳ AIP / Foundry / Gotham / Ontology / Apollo | → `/platforms/*` (platforms) |
| | Offerings | → `/offerings/` |
| | Impact Studies | → `/impact/` |
| | Documentation | → `/docs/` (**hors sitemap**) |
| | Careers · Newsroom · Palantir Explained | → `/careers/` · `/newsroom/` · `/palantir-explained/` |
| | Contenu en vedette : NEWSROOM · VIEW ALL OFFERINGS · VIEW ALL IMPACT STUDIES | → `/newsroom/` · `/offerings/` · `/impact/` |
| | Quick links (11) : About Palantir, Blog, Investor Relations, Letters from the CEO, Privacy & Civil Liberties, Information Security, Cloud Partners, Palantir Learning, Customer Success Services, Palantir Apparel Store, Contact | → `/about/`, `/blog/`, IR *(externe, interprétation)*, `/newsroom/letters/`, `/pcl/` *(interprétation)*, `/information-security/`, `/partnerships/cloud/`, *(URLs non vérifiées pour Learning/Apparel Store — interprétation : externes)*, `/customer-success-services/`, `/contact/` |
| **Header → « Show Search »** | Navigation **vers la page** `/search/` (pas un overlay) | → system |
| **Header → « Get Started »** | CTA unique du header | → `/contact/get-started/` *(cible non vérifiée au clic — interprétation)* |
| **Bandeau d'annonce global** (toutes pages capturées) | « Read CEO Alex Karp's Letter to Shareholders » | → `/q3-2026-letter/` (letters) |
| **Home → carrousel « Featured News »** (9 onglets) | ShipOS, Warp Speed, Systems Migration, DevCon 7, AIPCon 11, Interoperability, Maven Smart System, TITAN, Chain Reaction | → `/shipos/`, `/warpspeed/`, `/migration/`, `/devcon/…`, `/aipcon/…`, `/interoperability/`, `/titan/`, `/chain-reaction/` (product-initiative/events/content-editorial) |
| **Footer col. Offerings (~29 liens)** | verticales industrie | → offerings (67) |
| **Footer col. Impact Studies (~15)** | études clients | → impact-studies (36) |
| **Footer col. Capabilities (~14)** | AI + ML, AIP for Developers… | → platforms/capacités + use-case-aip |
| **Footer col. Documents (~13)** | Developer Community, Platform Documentation… | → `/developers/`, `/docs/` (hors sitemap) |
| **Footer sélecteur pays** | US / UK / JP | → `/`, `/uk/`, `/jp/` (localized-home) |
| **Docs → onglets/switchers** | Documentation/Apollo/Gotham ; EN/JP/KR/ZH | → arborescence `/docs/**` (hors sitemap) |

**Constat structurel** *(interprétation à partir des comptes ci-dessus)* : la nav overlay Main référence **7 destinations internes + 1 hors-sitemap** ; le footer référence **~70 destinations** — c'est le footer, et non le header, qui couvre l'information. Le header n'expose **aucune section produit au repos**.

---

## 4. Couverture de la reconnaissance — statistiques honnêtes

**38 pages investiguées avec faits DOM (`dom_facts.jsonl`), dont 37 appartiennent au sitemap (5,9 %) et 1 hors sitemap (/docs).** Répartition des 96 captures : 39 desktop, 20 mobile, 10 tablet, 12 pleine page, 15 interactions (*mesuré, manifest PS*). 24 pages analysées visuellement (VLM), 16 pages avec tokens CSS mesurés.

| Famille | Sitemap | Capturées | Couv. | Familles non couvertes |
|---|---|---|---|---|
| root-home · blog | 1+1 | 1+1 | 100 % | — |
| developers · contact-conversion | 2+2 | 1+1 | 50 % | — |
| platforms | 29 | 7 | 24 % | — |
| system | 4 | 1 (/search) | 25 % | — |
| thought-leadership · about-company | 3+3 | 1+1 | 33 % | — |
| product-initiative | 45 | 7 | 16 % | — |
| market-studies | 6 | 1 | 17 % | — |
| use-case-aip | 9 | 1 | 11 % | — |
| impact-studies | 36 | 3 | 8 % | — |
| legal-policy-trust | 14 | 1 | 7 % | — |
| content-editorial | 48 | 3 | 6 % | — |
| careers | 19 | 1 | 5 % | — |
| offerings | 67 | 2 | 3 % | — |
| newsroom | 103 | 2 | 2 % | **partnerships (29) et events (11) : 0 capture** |
| letters-shareholder | 101 | 1 | 1 % | — |
| localized-home | 91 | 1 (/jp) | 1 % | — |

**Méthodologie d'échantillonnage** *(déclarée)* : échantillon dirigé « un représentant par famille » (toutes les 21 familles sont couvertes au niveau famille, y compris system via /search ; les 0 % ci-dessus concernent partnerships/events dont les *pages* n'ont pas été ouvertes alors que les familles sont documentées par le sitemap et le footer). Les types de pages suivants ont été considérés comme interchangeables après vérification structurelle : communiqués de presse (93, template unique vérifié sur 1 exemplaire + comptes DOM de la famille), lettres trimestrielles (48, template passeur vérifié), pages use-case AIP (9, template vérifié sur 1), verticales offerings (~31 pages 1-page, échantillon de 2). **Limites assumées** : profondeur 4-5 (jp/solutions, offerings/defense/secure-collaboration, platforms/foundry/integrations) vue uniquement par sitemap, jamais capturée ; contenus des pages partenaires et événements non vérifiés visuellement ; l'état `:hover` des items de nav documenté sur 1 capture (PS-062).

---

## 5. Observations pour le référencement de structure (synthèse Harch)

1. **Sitemap plat uniforme** — 624 URLs dans un seul fichier, `priority` et `changefreq` identiques partout, `lastmod` généré à la seconde près : aucune hiérarchie de fraîcheur déclarée aux crawlers *(mesuré)*. *Interprétation* : le sitemap sert d'inventaire, pas de signal de priorité.
2. **La documentation est déconnectée du sitemap** — `/docs/` absent du plan XML alors que c'est la destination « Documentation » de la nav principale *(observation directe)*.
3. **Duplication de corpus** — lettres actionnaires présentes en 2 emplacements (racine trimestrielle + archive `/newsroom/letters/`) *(mesuré)* ; `/in-defense-of-europe/` existe en version racine `/{en,fr}` ET en version `/newsroom/letters/` *(mesuré)*.
4. **Corpus statique dominant** — 204/624 URLs (newsroom+lettres) sont des archives horodatées ; 6,1 % seulement des pages sont « hubs » d'interaction *(mesuré, interprétation du rôle)*.
5. **Géographie = sous-arbres dédiés**, pas de paramètres de locale : `/jp/` (59) et `/uk/` (30) dupliquent l'architecture plutôt que traduire les mêmes URLs *(mesuré)*.

*Document suivant : `research/palantir/navigation/PALANTIR-NAVIGATION-ARCHITECTURE.md` (spécification de reconstruction), `research/palantir/architecture/PALANTIR-USER-JOURNEYS.md` (parcours), `research/palantir/documentation/PALANTIR-DOCUMENTATION-UX.md` (système docs).*
