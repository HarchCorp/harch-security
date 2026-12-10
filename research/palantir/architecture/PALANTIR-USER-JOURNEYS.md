# Palantir.com — Parcours utilisateurs tracés de bout en bout

**Chantier 90 — sous-agent PALANTIR_INFORMATION_ARCHITECTURE (tâche 90-A).**
Preuves : `sitemap/sitemap.xml` (624 URLs — les parcours citent des URLs réelles), captures PS (`manifests/PALANTIR-SCREENSHOT-MANIFEST.csv`), faits DOM (`manifests/dom_facts.jsonl`), VLM (`analysis/VLM-SYNTHESE.md`). Étiquettes : *observation directe* / *mesuré* / *estimation* / *interprétation*.

Sept parcours sont reconstruits à partir des liens et structures observés. Les étapes marquées **[non capturée]** désignent des pages dont l'existence est prouvée par le sitemap mais dont le rendu n'a pas été vérifié : le trajet est alors *interprétation documentée*, pas observation.

---

## Parcours A — Découverte corporate → plateforme (visiteur non averti)

| Étape | URL | Preuve |
|---|---|---|
| 1. Entrée | `https://www.palantir.com/` | PS-015 / PS-048 |
| 2. Hero vidéo (aucun texte de positionnement visible au-dessus du pli ; H1 DOM « Sovereign AI Systems for Every Decision » rendu à 18 px — *mesuré tokens*) | `/` | PS-015 + measured_tokens |
| 3. Scroll → section « Our Software » (H2 mesuré) + carrousel « Featured News » 9 onglets (ShipOS, Warp Speed, Systems Migration, DevCon 7, AIPCon 11, Interoperability, Maven Smart System, TITAN, Chain Reaction) | `/` | PS-057, PS-058 |
| 4. Ouverture nav → Main → « Sovereign AI » | overlay | PS-060 |
| 5. Page campagne | `/protect-your-sovereignty/` | PS-035 |
| 6. Sous-item ↳ | `/platforms/aip/` (ou `/platforms/foundry/`, `/platforms/gotham/`, `/platforms/ontology/`, `/platforms/apollo/`) | PS-002/013/014/027/003 |
| 7. (variante hub) | `/platforms/` — liste des 5 plateformes, liens « Explore AIP → » | PS-030 |
| 8. Profondeur | `/platforms/apollo/product/`, `/platforms/foundry/dynamic-scheduling/` | PS-004, PS-012 |

**CTAs rencontrés** : « Get Started » (header, permanent) ; flèche de scroll ; bouton Pause vidéo ; onglets du carrousel ; « Explore AIP → » (hub platforms) ; « Request a demo → » (Apollo) ; « Learn more ↳ ».
**Frictions observables** :
- Le clic « Next » du carrousel a été **intercepté par une image** lors du test automation (PS-057 — *observation directe*) : cible de clic partielle.
- Aucun libellé au-dessus du pli : le premier contenu textuel significatif est sous le hero *(observation directe + estimation VLM)* — repérage de l'offre repoussé d'un écran.
- La nav produit exige 2 gestes (ouvrir l'overlay, puis cliquer) — coût assumé par choix esthétique *(interprétation)*.

## Parcours B — Industrie → offering → impact study (décideur sectoriel)

| Étape | URL | Preuve |
|---|---|---|
| 1. Entrée | `/` ou `/newsroom/` | PS-015 / PS-023 |
| 2. Overlay Main → « Offerings » | `/offerings/` | PS-026 |
| 3. Ligne verticale (liste éditoriale : titre / description / Learn More →) — ex. « ↳ Anti-Money Laundering » | `/offerings/anti-money-laundering/` **[non capturée]** | structure de liste PS-026 + sitemap |
| 3'. (variante capturée) Défense | `/offerings/defense/` | PS-024 |
| 4. Sous-arbre offre (menu local : Gotham, Defense Solutions ⌄, Discover by Service ⌄, Start Building) | `/offerings/defense/army/`, `/offerings/defense/navy/`, `/offerings/defense/air-space/` **[non capturées]** | sitemap + PS-024 |
| 5. Retour nav → « Impact Studies » | `/impact/` — « Enterprise Transformation — from Insight to Impact » | PS-018 |
| 6. Étude client | `/impact/airbus/` (ou `/impact/cleveland-clinic/`, `/impact/tampa-general-hospital/`…) | PS-016 / PS-017 |
| 7. Sortie conversion | CTA « Request a demo » / « Get Started » → `/contact/` | PS-008 |

**CTAs** : « Learn More → » (chaque ligne d'offrande) ; « Explore All Blog Posts » (hub) ; CTA démo des pages solution ; « Get Started » permanent.
**Frictions** : le hub Offerings est une **liste non filtrable** (aucun filtre industrie/region observé — *observation directe*) ; 29 verticales = 8-10 écrans de scroll *(estimation)* ; passage offerings → impact studies = retour à l'overlay (pas de lien offerings→études du même secteur observé — *interprétation*).

## Parcours C — Développeur → documentation → getting started

| Étape | URL | Preuve |
|---|---|---|
| 1. Entrée (marketing) | `/developers/` — « Palantir for Developers » (0 H1, 146 liens) | PS-009 |
| 2. Passage docs | `https://www.palantir.com/docs/` (hors sitemap !) | PS-010 / PS-046 |
| 3. Hub docs : toggle audience | onglets « CAPABILITIES / DEVELOPERS » | PS-053 |
| 4. Sections : Capabilities (AI Platform (AIP), Data connectivity & integration, Model connectivity & development, Ontology), Getting started, Architecture center, Platform updates (Announcements, Release notes) | `/docs/…` | PS-056 |
| 5. Page intérieure 3 volets (sidebar + contenu + TOC) — ex. Architecture center/Overview | PS-052 | |
| 6. Recherche docs (⌘K) ou sortie | « API Reference ↗ », Developer Community (footer Documents) | PS-010, PS-059 |

**CTAs** : cartes « LEARN MORE ↗ » (Discover what's new / Build AI agents with AIP) ; « ↳ Learn more » des spotlights ; « Copy Markdown » ; « Send feedback ».
**Frictions** : la bascule de **thème sombre a échoué** au test (dropdown resté fermé — PS-055, *observation directe*) ; entrée docs dépend du clic « Documentation » de l'overlay ou du footer — **aucun lien docs dans le header au repos** *(observation directe)* ; rupture de registre visuel complète entre marketing et docs (accent vert, switchers) *(observation directe)* — coût cognitif de transition *modèle*.
**Point structurel majeur** : l'arborescence `/docs/**` est **absente du sitemap.xml** (0 « docs » — *mesuré*) : le référencement de la documentation repose entièrement sur les liens internes.

## Parcours D — Candidat carrières

| Étape | URL | Preuve |
|---|---|---|
| 1. Entrée | overlay Main → « Careers » | PS-061 |
| 2. Landing | `/careers/` — statement typographique monumental (« NEED THE WORLD'S SMARTEST PEOPLE. »), H1:0 mesuré | PS-006 |
| 3. Ancres locales | Open Positions · Getting Hired · Students and Early Talent · Life at Palantir | PS-006 |
| 4. Postes | `/careers/open-positions/` **[non capturée]** | sitemap |
| 5. Préparation entretien (essais) | `/careers/getting-hired/the-phone-interview/`, `/careers/getting-hired/writing-good-code/`, `…/solving-technical-problems/`, `…/analyzing-the-efficiency-of-code/`, `…/navigating-open-ended-questions/`, `…/working-inside-existing-systems/` (6 essais) **[non capturées]** | sitemap |
| 6. Programmes | `/careers/students/`, `/careers/meritocracy-fellowship/`, `/american-tech-fellowship/` **[non capturées]** | sitemap |

**CTAs** : « Get Started » (hors-sujet recrutement, présent quand même — *observation directe*) ; navigation par ancres ; liens internes du hub.
**Frictions** : 18 des 19 pages carrières sont des **pages non capturées** (seule la landing a été vérifiée — limite de reconnaissance déclarée) ; le CTA global commercial coexiste avec un parcours recrutement (pas de CTA postuler observé au-dessus du pli de `/careers/` — *observation directe*).

## Parcours E — Journaliste / analyste → newsroom → communiqué

| Étape | URL | Preuve |
|---|---|---|
| 1. Entrée | overlay Main → « Newsroom » | PS-060 |
| 2. Hub média | `/newsroom/` — barre de catégories : Media Coverage, Press Releases, Blog, Letters from the CEO, Thought Leadership, Investor Relations News | PS-023 |
| 3. Index communiqués | `/newsroom/press-releases/` (93 URLs : 1 index + 92 articles) | sitemap (mesuré) |
| 4. Communiqué | `/newsroom/press-releases/hertz-partners-with-palantir-to-drive-operational-excellence/` | PS-031 |
| 5. (variante presse) | `/newsroom/media/die-welt-8-4-2023/`, `/newsroom/media/lesechos/2-2-2023-francais/` (8 pages media, certaines bilingues) | sitemap |

**CTAs** : 2 grandes cartes d'entrée (Media Coverage / Press Releases) ; liens de catégories ; aucun CTA de téléchargement de kit presse observé *(observation directe sur PS-031 : communiqué long-format sans press kit visible)*.
**Frictions** : pas de pagination ni filtre observés sur le hub *(observation directe)* ; l'accès à un communiqué précis passe par la recherche (`/search`) ou l'index chronologique *(interprétation)*.

## Parcours F — Investisseur → lettre trimestrielle

| Étape | URL | Preuve |
|---|---|---|
| 1. Entrée | **bandeau d'annonce global** « Read CEO Alex Karp's Letter to Shareholders » (visible sur toutes les pages capturées) | PS-001..PS-039 |
| 2. Page passerelle | `/q3-2026-letter/` — titre + date, sélecteur de langue en liste | PS-020 |
| 3. Version | `/q3-2026-letter/en/`, `/fr/`, `/de/` | sitemap (mesuré) |
| 4. (variante archive) | `/newsroom/letters/` — hub (52 pages : annuelles 2022-2024, lettres CEO historiques) | sitemap |
| 5. (variante IR) | quick links « Investor Relations » → site IR externe *(URL non vérifiée — interprétation)* | PS-060 |

**CTAs** : le bandeau lui-même (1 clic depuis n'importe quelle page) ; lignes de langue fléchées.
**Frictions / constats** : le corpus lettres est **dupliqué en 2 emplacements** (racine trimestrielle 49 pages + archive newsroom 52 pages — *mesuré*), risque canonique SEO *(interprétation)* ; le bandeau réclame la fermeture (×) sur chaque page — attention intrusive légère *(observation directe)*.

## Parcours G — Conversion : contact / « Get Started »

| Étape | URL | Preuve |
|---|---|---|
| 1. Déclencheur | bouton « Get Started » du header (présent sur les 38 pages DOM testées) | dom_facts |
| 2. Cible présumée | `/contact/get-started/` *(cible de clic non vérifiée — interprétation ; page présente au sitemap)* | sitemap |
| 3. Variante démo produit | CTA « Request a demo → » (page Apollo) → `/contact/` | PS-003 → PS-008 |
| 4. Formulaire | `/contact/` — « Contact Us » monumental ; formulaire structuré (2 H1, 26 H3 — formulaire long) ; zone sous le pli | PS-008, dom_facts |
| 5. Confirmation | `thank-you`/`form-submission-thank-you` : seulement `/jp/form-submission-thank-you/` et `/uk/email-subscription/` existent en localisé — **aucune page merci à la racine** *(mesuré)* | sitemap |

**CTAs** : « Get Started » (header), « Request a demo → » (produits), « Contact » (quick links + footer).
**Frictions** : le formulaire est **sous le pli** du titre monumental (capture PS-008 : zone vide sous le titre — *estimation VLM*) ; conversion en 2 pages (get-started → formulaire) *modèle* ; aucun « chat / calendly / phone » observé sur les captures *(observation directe — absence)*.

---

## Synthèse comparative

| Parcours | Longueur (clics observés) | CTA global croisé | Friction dominante | Confiance |
|---|---|---|---|---|
| A découverte→plateforme | 3-4 | Get Started ×2 | hero sans texte ; carrousel Next intercepté (PS-057) | haute (étapes capturées) |
| B industrie→offrande→impact | 4-6 | Learn More ×3+ | liste non filtrable ; pas de pont offerings↔impact | moyenne (branches non capturées) |
| C dev→docs | 3-5 | LEARN MORE ↗ / ⌘K | /docs hors sitemap ; thème non commutable (PS-055) | haute (hub+3 volets capturés) |
| D carrières | 2-4 | aucun dédié | 18/19 pages non capturées (limite) ; H1:0 | moyenne |
| E journaliste | 3 | catégories | pas de filtre/pagination observés | haute sur hub+communiqué |
| F investisseur | 1-3 | bandeau global | duplication racine/newsroom (49+52) | haute |
| G conversion | 2-3 | Get Started / Request a demo | formulaire sous le pli ; pas de page merci racine | haute sur /contact/, moyenne sur /contact/get-started/ |

**Constats structurants pour Harch** *(interprétation synthétique)* :
1. Tous les parcours longs commencent par **l'overlay Main** — sa structure (7 items + 5 sous-items) est le goulot d'étranglement volontaire de la découverte.
2. La **conversion est toujours à 1 clic** (« Get Started » permanent) — cohérent avec un modèle B2G/B2B à cycle long, la demande arrivant par le haut du funnel éditorial.
3. Les **archives (newsroom 103, lettres 101 = 33 % du site) ne reçoivent aucune nav dédiée** au-delà du hub et de la recherche : découverte par index chronologique.
4. Le **seul « pont » marketing→produit technique** documenté est `/developers/` → `/docs/` (parcours C) : frontière explicite entre site commercial et documentation, à répliquer pour Harch.
