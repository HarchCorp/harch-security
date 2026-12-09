# PALANTIR — Graphe de références (Page → Section → Composant → Interaction → Pattern → Adaptation Harch)

> Tâche **90-C** · Sous-agent `PALANTIR_INTERACTION_RECONNAISSANCE` · Commanditaire : Harch Security
> Croise : `components/PALANTIR-INTERACTION-CATALOG.md` (INT-001…INT-032), `components/PALANTIR-COMPONENT-CATALOG.md` (CMP-01…CMP-18), manifest 96 captures (PS-001…PS-096), 24 VLM, 38 pages `dom_facts.jsonl`, faits automation.
> Étiquettes de preuve : `[AUTOM]` automation (observation directe) · `[CAPTURE]` capture PS · `[VLM]` analyse visuelle · `[DOM]` mesure · `[INFÉRENCE]` déduit.

## 1. Table maîtresse des relations

Chaque ligne = un chemin complet Page → Section → Composant (CMP) → Interaction (INT) → Pattern visuel → Adaptation Harch.

| Page (PS) | Section | CMP | INT | Pattern visuel | Adaptation Harch |
|---|---|---|---|---|---|
| Accueil (PS-015/048/076) | Bandeau d'annonce | 01 | 009 | Barre noire pleine largeur + lien souligné + × | Bulletin PQC (advisories, publications) |
| Accueil | Header | 01 | 001, 006, 025 | Logo + 3 boutons carrés 1px | Header 3 contrôles + barre flottante mobile |
| Accueil | Hero vidéo | 03 | 022, 024 | Vidéo plein viewport sans texte, CTA blanc | Vidéo chiffrement + pause + reduced-motion |
| Accueil | Featured News | 04 | 010, 011 | 9 onglets + Previous/Next | Carrousel « Publications » 4-6 onglets |
| Accueil | Footer | 16 | 032 | 4 colonnes, petites caps, sélecteur pays | 4 colonnes M1-M5 + cookies CNIL |
| Accueil→overlay (PS-060) | Navigation globale | 02 | 001-003, 031 | 3 colonnes sombres, items géants, ↳ | Overlay Modules M1-M5 + preuve + quick links |
| Accueil mobile (PS-061/063) | Overlay mobile | 02 | 004, 005 | Colonne unique, labels caps, ↳ | Idem mobile, arborescence modules |
| /search (PS-033/064-066) | Recherche | 17 | 006, 007 | Page légère, champ + résultats live | /recherche groupant doc + CBOM + pubs |
| /platforms/ (PS-030) | Hero | 05 | — | « Platforms » géant + mission à droite | Hub Plateforme typographique |
| /platforms/ | Liste produits | 05 | 016 | Filets fins, visuel sombre + Explore → | Une entrée par module M1-M5 |
| /platforms/apollo/ (PS-003), /careers/ (PS-006), /newsroom/ (PS-023) | Header produit | 06 | 008 | Fil d'Ariane « / Apollo », « Palantir / Newsroom » | Breadcrumb « Harch / M1 » |
| /platforms/apollo/ (PS-003) | Hero produit | 06 | 026 | Titre display + valeur droite + CTA plein | Page module : promesse + « Demander une démo → » |
| /platforms/foundry/ (PS-013) | Nav produit | 06 | 027 | Dropdowns ⌄ + « Start Building Now » | Nav secondaire module + « Commencer le scan → » |
| /offerings/ (PS-026) | Index | 07 | 016 | Lignes 3 colonnes, ↳, Learn More → | Index secteurs (finance, défense, télécoms) |
| /offerings/defense/ (PS-024) | Hero secteur | 08 | 026 | Lockup co-brandé, titre tronqué au fold | Page secteur « L'avantage post-quantique » |
| /impact/ (PS-018) | Hero + galerie | 09 | 016 | Manifeste + 41 images | Index Preuves « de l'exposition à la résilience » |
| /impact/airbus/ (PS-016) | Hero étude | 10 | 023 | Équation « Airbus + Palantir » + vidéo | « Client + Harch » + schéma animé PQC |
| /blog/ (PS-005) | Index catégories | 11 | 016 | 5 catégories à filets + flèches | Blog Harch 4-5 catégories techniques |
| /newsroom/ (PS-023) | Nav catégories | 11 | 016 | Barre horizontale + 2 cartes | Newsroom communiqués/mentions |
| /q3-2026-letter/ (PS-020) | Sélecteur de langue | 12 | 018 | Liste à filets, flèches → | Notes FR/EN de recherche |
| /contact/ (PS-008) | Hero + zone conversion | 13 | 025 | « Contact Us » géant, colonne unique | Contact + formulaire court (limite L6 observée) |
| /docs/ (PS-010) | Barre 2 niveaux | 14 | 021, 019, 020, 030 | Recherche ⌘K, switchers, breadcrumb ⌄ | Hub doc : docsets + 3 thèmes |
| /docs/ (PS-053) | Toggle audience | 14 | 013 | Actif noir/blanc, inactif gris | « CAPACITÉS/DÉVELOPPEURS » |
| /docs/ (PS-056) | Sidebar | 14 | 012 | Sections dépliables | Sidebar Modules/SDK/Conformité |
| /docs/ (PS-054/055) | Switcher thème | 14 | 020 | Dropdown (resté fermé — limite L2) | Thème clair/sombre/system |
| /docs/** (PS-052) | 3 volets | 15 | 015, 028, 029 | Sidebar + TOC droite + Copy Markdown | Spécifications CBOM 3 volets + copie MD |
| /privacy-and-security/ (PS-032) | Accordéons | 15* | 017 | Filets pleine largeur + icône « + » | Conformité PQC dépliable |
| Toutes pages | CTA/boutons | 18 | 025-027 | Outline 1px / plein noir / texte souligné ↗ | Nomenclature 3 niveaux Harch |

*PS-032 (privacy) : accordéon observé via VLM — apparenté au langage de CMP-15 (filets) sans en être une instance de doc.

## 2. Diagramme hiérarchique du système

```
PALANTIR.COM (38 pages mesurées dom_facts — 624 URLs découvertes au sitemap)
│
├── [CHROME GLOBAL — 38/38 pages, identique]
│   ├── Bandeau d'annonce ─────────── INT-009 ── barre noire + lien souligné + ×
│   ├── Header minimal (CMP-01) ───── INT-001/006/025 ─ logo + 3 boutons carrés
│   │   └── Overlay navigation (CMP-02)
│   │       ├── Desktop 3 colonnes ── INT-001/002/003/031 ─ items géants + ↳ + preuves
│   │       └── Mobile 1 colonne ──── INT-004/005 ─ labels caps + barre flottante
│   ├── Footer 4 colonnes (CMP-16) ── INT-032 ─ petites caps + pays US/UK/JP + cookies
│   └── Système CTA (CMP-18) ─────── INT-025/026/027 ─ outline / plein / texte ↗
│
├── [ACCUEIL]
│   ├── Hero vidéo (CMP-03) ───────── INT-022/024 ─ immersion, zéro texte au fold
│   ├── Carrousel Featured News (CMP-04)
│   │   ├── 9 onglets ─────────────── INT-010 ─ « Warp Speed » capturé
│   │   └── Next ──────────────────── INT-011 ─ INTERCEPTE (limite L1)
│   └── → Show Search → /search (CMP-17) ─ INT-006/007 ─ résultats live « ontology »
│
├── [BOUTIQUE PRODUIT — arborescence plateformes]
│   ├── /platforms/ hub (CMP-05) ─── INT-016 ─ liste à filets + Explore →
│   └── /platforms/{aip,foundry,gotham,ontology,apollo}/ (CMP-06)
│       ├── breadcrumb produit ─────── INT-008
│       ├── hero display + valeur ─── INT-026 ─ Request a demo →
│       └── nav produit dropdowns ──── INT-027 ─ Start Building
│
├── [OFFRIR PAR SECTEUR]
│   ├── /offerings/ index (CMP-07) ── INT-016 ─ lignes ↳ / description / Learn More
│   └── /offerings/{defense,financial-services}/ (CMP-08) ─ lockup + titre tronqué
│
├── [PREUVES CLIENTS]
│   ├── /impact/ index (CMP-09) ──── INT-016 ─ manifeste + galerie 41 images
│   └── /impact/{airbus,cleveland-clinic}/ (CMP-10) ─ INT-023 ─ équation + lecteur
│
├── [CONTENU ÉDITORIAL]
│   ├── /blog/ + /newsroom/ (CMP-11) ─ INT-016 ─ catégories à filets
│   └── /q3-2026-letter/ (CMP-12) ── INT-018 ─ sélecteur langue EN/FR/DE
│
├── [CONVERSION]
│   └── /contact/ (CMP-13) ────────── INT-025 ─ « Contact Us » géant (form non vu — L6)
│
└── [DOCUMENTATION — hors sitemap, explorée manuellement]
    ├── /docs/ hub (CMP-14)
    │   ├── recherche ⌘K ───────────── INT-030
    │   ├── switchers version/langue ─ INT-019/021 ─ Documentation/Apollo/Gotham ; EN/JP/KR/ZH
    │   ├── switcher 7 thèmes ──────── INT-020 ─ dropdown fermé (limite L2)
    │   ├── toggle audience ────────── INT-013 ─ CAPABILITIES/DEVELOPERS
    │   └── sidebar dépliable ──────── INT-012 ─ Capabilities déployée
    └── /docs/** 3 volets (CMP-15)
        ├── TOC droite (nav.ptcom-design__toc) ── INT-015
        ├── Copy Markdown ──────────── INT-028 ─ signature LLM-ready
        └── Send feedback flottant ─── INT-029
```

## 3. INDEX CHERCHABLE — par pattern visuel

| Pattern | Pages où il apparaît | Composants | Preuve |
|---|---|---|---|
| Nav masquée au repos / overlay | **Toutes les pages** (contrôle du header) ; captures de référence PS-060/061 | CMP-01, CMP-02 | `[AUTOM]` |
| Bandeau d'annonce noir détachable | Toutes les pages capturées (24/24 VLM) | chrome global | `[VLM 24/24]` |
| Monochromie stricte (zéro accent UI) | 24/24 pages analysées | tous | `[VLM 24/24]` |
| Hero typographique monumental + colonne droite | About, Offerings, Platforms, Impact, Blog, Newsroom, Contact, Foundry, Letter, Explained, Use-cases | CMP-05/06/07/09/11/12/13 | `[VLM]` |
| Filets horizontaux fins comme séparateurs | Blog, Newsroom, Letter, Offerings, Platforms, Privacy | CMP-07/11/12 | `[VLM]` |
| Chevron ↳ comme glyphe de lien/sous-item | Overlay nav, Offerings, Use-cases, Docs spotlight | CMP-02/07 | `[VLM]` |
| Cartes héro clair/foncé | /docs uniquement | CMP-14 | `[VLM docs]` |
| Vidéo de fond / lecteur vidéo | Accueil, AIP (10 vidéos), Gotham (8), Airbus, biomanufacturing | CMP-03/10 | `[DOM][VLM]` |
| Icônes dans cadres carrés 1px | Header toutes pages, docs | CMP-01/14 | `[VLM]` |
| Boutons outline 1px sans rayon | Toutes pages | CMP-18 | `[VLM 24/24]` |
| Fond anthracite sombre | Overlay nav, Offerings, Defense, nav mobile | CMP-02/07/08 | `[VLM]` |
| Vert forêt accent (doc) | /docs pages | CMP-14/15 | `[VLM docs-architecture]` |
| Accordéons à filets + « + » | Privacy | page légale | `[VLM]` |
| Fil d'Ariane produit | Apollo, Careers, Newsroom, docs | CMP-01/06/14 | `[VLM]` |

## 4. INDEX CHERCHABLE — par interaction

| Interaction | Où elle se produit | Pages non concernées |
|---|---|---|
| INT-001/002 Ouvrir/fermer nav | Depuis toutes les pages (header) — démontré sur l'accueil | — |
| INT-006/007 Show Search → /search | Depuis toutes les pages — démontré sur l'accueil | — |
| INT-009 Fermeture bandeau | Toutes les pages | — |
| INT-010/011 Carrousel | **Accueil uniquement** | 37 autres pages |
| INT-012-015, 020, 021, 028-030 Docs | **/docs et pages docs** | reste du site |
| INT-016 Learn More → | Hubs : offerings, platforms, impact, blog, newsroom | pages produit (CTA direct) |
| INT-017 Accordéons | Privacy | — |
| INT-018 Sélecteur langue lettre | Letter | docs = autre mécanique (INT-019) |
| INT-022 Pause vidéo | Accueil (hero) | pages produit vidéos = lecteurs standards |
| INT-023 Lecteur vidéo | Impact studies | — |
| INT-025 Get Started | Header, toutes pages | — |
| INT-026/027 CTA produit | Pages produit, industrie, accueil | — |
| INT-032 Sélecteur pays/cookies | Footer, toutes pages | — |

## 5. INDEX — composants partagés vs uniques

| Partagés (chrome global, 38 pages) | Uniques (une instance) | Variantes (n instances) |
|---|---|---|
| CMP-01 Header · CMP-02 Overlay · CMP-16 Footer · CMP-18 CTA | CMP-03 Hero vidéo · CMP-04 Carrousel · CMP-05 Hub plateformes · CMP-07 Index offerings · CMP-09 Index impact · CMP-12 Lettre · CMP-13 Contact · CMP-14 Hub docs · CMP-17 Recherche | CMP-06 ×5 (AIP/Foundry/Gotham/Ontology/Apollo) · CMP-08 ×2 (defense/financial) · CMP-10 ×2 (Airbus/Cleveland) · CMP-11 ×2 (blog/newsroom) · CMP-15 ×N (pages docs) |

## 6. Patterns adaptés à Harch vs à repenser

### À adopter quasi tels quels
1. **Nav masquée + overlay éditorial** (CMP-02) — l'overlay qui contient preuve et actualité transposé vers Modules M1-M5 + dernier cas client.
2. **Recherche à page dédiée** (CMP-17) — un `/recherche` unique regroupant doc, CBOM, publications.
3. **Doc 3 volets + Copy Markdown** (CMP-15) — exactement le besoin Harch pour des specs lisibles et LLM-ready.
4. **Index à lignes et filets** (CMP-05/07/09) — catalogues sobres pour solutions/preuves.
5. **Header 3 contrôles + barre flottante mobile** (CMP-01).
6. **Nomenclature CTA 3 niveaux** (CMP-18).
7. **Bandeau d'annonce détachable** — canal advisories PQC.

### À adapter (structure gardée, contenu Harch)
- Page produit (CMP-06) → page module avec promesse mesurable (« marcher un vrai CBOM »).
- Étude de cas (CMP-10) → « Client + Harch » avec schéma animé du flux CBOM→évaluation→migration.
- Hub docs (CMP-14) → docsets Documentation/Plateforme/Scanner, mais **3 thèmes au lieu de 7** (INT-020 : le switcher à 7 entrées est surdimensionné, et sa bascule n'a même pas pu être reproduite — L2).

### À repenser / ne pas reproduire
- **Hero 100 % vidéo sans aucune proposition de valeur au fold** (CMP-03) — l'audience Harch découvre la marque : garder une vidéo courte mais avec promesse minimale ; l'analyse VLM le signale elle-même comme risque.
- **Carrousel 9 onglets** (CMP-04) — réduire à 4-6 ; corriger l'interception du bouton Next (L1 : un contrôle ne doit jamais être recouvert).
- **Information portée par la seule opacité** (INT-031) — garantir un état actif contrasté/souligné.
- **Switcher 7 thèmes** (INT-020) — remplacer par clair/sombre/system.
- **Contraste faible des mentions légales** en surimpression vidéo `[VLM home]` — accessibilité.
- **Formulaire contact non observable au chargement** (L6, form=0 `[DOM]`) — chez Harch, formulaire court immédiatement visible.

## 7. Matrice de priorisation des patterns pour Harch (impact × effort)

Impact sur la crédibilité/conversion B2B Harch (1-5) × effort d'implémentation (1-5, 5 = coûteux). Priorité = zone impact/effort.

| Pattern source | Impact | Effort | Priorité | Justification |
|---|---|---|---|---|
| Header 3 contrôles + nav overlay éditorial (CMP-01/02) | 5 | 3 | **P1** | Signature UX forte, une seule mécanique à construire ; `aria-expanded` prouvé accessible |
| Système CTA 3 niveaux (CMP-18) | 4 | 1 | **P1** | Quasi gratuit : 3 styles CSS + nomenclature |
| Bandeau d'annonce détachable (INT-009) | 4 | 1 | **P1** | Canal advisories PQC immédiat |
| Index à lignes/filets (CMP-05/07/09) | 4 | 2 | **P1** | Listes de modules/solutions/preuves en HTML sobre |
| Doc 3 volets + Copy Markdown (CMP-15) | 5 | 3 | **P1-P2** | Cœur de crédibilité technique Harch ; effort doc tooling |
| Recherche dédiée /recherche (CMP-17) | 4 | 3 | **P2** | Index statique suffisant au lancement |
| Page produit/module asymétrique (CMP-06) | 4 | 2 | **P2** | Transposition directe avec contenus M1-M5 |
| Hub docs + toggle audience (CMP-14) | 4 | 4 | **P2** | Docusaurus-like ; ne pas copier 7 thèmes ni 4 langues |
| Étude de cas vidéo/schéma (CMP-10) | 3 | 4 | **P3** | Dépend d'assets média clients |
| Hero vidéo immersion (CMP-03) | 3 | 5 | **P3** | Coût média élevé ; version réduite avec promesse |
| Carrousel à onglets (CMP-04) | 2 | 3 | **P3-P4** | Marginal ; risque d'interception à éviter |
| Switcher langues multiples (INT-018/019) | 2 | 4 | **P4** | FR d'abord ; structure i18n prête, exécution différée |

**Séquence recommandée** : P1 (chrome global + CTA + bandeau + index) → P2 (doc 3 volets + recherche + pages modules) → P3/P4 (média, carrousel, i18n).

## 8. Limites héritées

L1 bouton Next intercepté (PS-057) · L2 dropdown thème fermé (PS-055) · L4 animations non mesurées · L5 VLM `aip` corrompu · L6 form=0 sur /contact `[DOM]` · L7 scroll-spy TOC et i18n non vérifiés · L8 Docusaurus = inférence · Taille d'échantillon : 38/624 URLs capturées, interactions démontrées uniquement sur l'accueil et /docs `[AUTOM]`.
