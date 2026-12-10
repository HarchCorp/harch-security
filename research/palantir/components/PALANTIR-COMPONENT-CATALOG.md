# PALANTIR — Catalogue des composants récurrents

> Tâche **90-C** · Sous-agent `PALANTIR_INTERACTION_RECONNAISSANCE` · Commanditaire : Harch Security
> Complément du `PALANTIR-INTERACTION-CATALOG.md` (IDs INT) ; mêmes preuves : manifest 96 captures (PS-001…PS-096), 24 analyses VLM, 38 pages `dom_facts.jsonl`, faits automation browser. Captures du 2026-12-09.
> Étiquettes : `[AUTOM]` observation directe automation · `[CAPTURE]` visible sur capture PS-xxx · `[VLM]` décrit par analyse VLM · `[DOM]` mesuré dans dom_facts · `[INFÉRENCE]` déduit.
> **Aucun code propriétaire Palantir n'est reproduit** (la classe `nav.ptcom-design__toc` est citée comme fait DOM observé uniquement).

## CMP-01 · Header minimal à navigation cachée

| Champ | Valeur |
|---|---|
| Captures | PS-001…PS-039 (39 captures desktop, 38 URLs), PS-067+ (mobile), PS-087+ (tablet), PS-060/061 (états) |
| Structure | Bandeau d'annonce noir au-dessus ; logo gauche ; à droite 3 contrôles dans des cadres carrés 1px : « Get Started » (outline), « Show Search », « Show Navigation » `[AUTOM][VLM 24/24]` |
| Comportement | Nav masquée au repos ; recherche et nav ouvertes via boutons dédiés (INT-001, INT-006) ; fil d'Ariane produit sur pages internes `[VLM]` |
| Responsive | Desktop : 3 contrôles alignés à droite. Mobile : barre d'actions **flottante en bas** — hamburger+loupe fusionnés à gauche, « Get Started » blanc à droite `[VLM home-m]` |
| Pages | 38/38 pages — DOM : la plupart 15–17 boutons et 115–171 liens (accueil 98 boutons, docs 31, initiatives produit 11–18 / 4–12 liens) |
| Principe de design | Minimalisme extrême : le chrome s'efface, la page porte le message ; actions globales réduites à trois |
| Opportunité Harch | Header 3 contrôles (« Demander une démo », recherche, nav) ; en mobile, barre flottante basse ; lien permanent vers /pqc-scan (M5) |

## CMP-02 · Overlay de navigation globale (mega-menu plein écran)

| Champ | Valeur |
|---|---|
| Captures | PS-060 (desktop), PS-061/063 (mobile), PS-062 (hover) |
| Structure | Desktop 3 colonnes `[VLM nav-open]` : (1) NAVIGATION — items géants avec sous-liens ↳ (Sovereign AI → AIP, Foundry, Gotham, Ontology, Apollo ; puis Offerings, Impact Studies, Documentation, Careers, Newsroom, Palantir Explained) `[AUTOM]` ; (2) LATEST NEWS — 2 cartes presse + LATEST IMPACT (étude Tampa General) ; (3) OFFERINGS (pitch + vedettes NEWSROOM, VIEW ALL OFFERINGS, VIEW ALL IMPACT STUDIES) + QUICK LINKS (11) + « Close Navigation » `[AUTOM][VLM]`. Fond gris-charbon sombre, filets fins, monochrome `[VLM]` |
| Comportement | Ouverture/fermeture via INT-001/002 ; hover avec gradation d'opacité (INT-003/031) ; `aria-expanded` observable `[AUTOM]` |
| Responsive | Mobile : colonne unique, label NAVIGATION, sous-liens ↳, LATEST NEWS, barre flottante `[VLM nav-open-m]` |
| Pages | Disponible depuis toutes les pages (contrôle du header) `[AUTOM]` |
| Principe | Le menu traité comme une page éditoriale : la nav **contient** de l'actualité et de la preuve, pas seulement des liens |
| Opportunité Harch | Overlay 3 volets Harch : (1) Plateforme — M1 Explorateur CBOM, M2 Marcheur de dépendances, M3 Approbation gouvernée, M4 Séquenceur de migration, M5 Scanner /pqc-scan ; (2) dernières publications + dernier cas client ; (3) quick links (CBOM, conformité, contact). Chevron ↳ conservé comme glyphe signature |

## CMP-03 · Hero vidéo plein écran (accueil)

| Champ | Valeur |
|---|---|
| Captures | PS-015 (desktop), PS-076 (mobile), PS-092 (tablet), PS-048 (full) |
| Structure | Vidéo de fond plein viewport, tons ambrés, **aucun texte de positionnement au-dessus du pli** ; mention légale centrée en bas, flèche de scroll, bouton pause `[VLM home]` |
| Comportement | Contrôle « Pause background video » (INT-022) `[AUTOM]` ; flèche de scroll (INT-024) `[VLM]` |
| Responsive | Mobile : ~90 % de l'écran pour la vidéo, barre d'actions flottante `[VLM home-m]` |
| Pages | Accueil (6 `<video>` `[DOM]`) ; lecteurs vidéo ailleurs (AIP : 10 vidéos, Gotham : 8 `[DOM]`) |
| Principe | Immersion d'abord : l'atmosphère du média remplace le pitch ; la palette de la page vient du film, pas de l'UI |
| Opportunité Harch | Hero vidéo sombre (visualisation de chiffrement, particules) avec CTA unique + pause/reduced-motion ; accent froid unique au lieu de l'ambre |

## CMP-04 · Carrousel « Featured News » à onglets

| Champ | Valeur |
|---|---|
| Captures | PS-057 (repos), PS-058 (onglet « Warp Speed » sélectionné) |
| Structure | 9 boutons-onglets (ShipOS … Chain Reaction) + Previous/Next `[AUTOM]` ; contenu associé sous les onglets |
| Comportement | Sélection d'onglet = changement de contenu (INT-010) `[AUTOM]` ; bouton Next intercepté par une image — limite documentée (INT-011) `[AUTOM]` |
| Responsive | Non capturé en mobile — hypothèse : onglets défilants `[INFÉRENCE]` |
| Pages | Accueil uniquement `[AUTOM]` |
| Principe | Preuve sociale rythmée : les actualités produit deviennent navigation |
| Opportunité Harch | Carrousel « Publications Harch » (notes techniques, advisories PQC) — 4-6 onglets suffisent ; garantir l'accessibilité clavier et l'absence d'intercepteur |

## CMP-05 · Hub de plateformes (liste éditoriale de produits)

| Champ | Valeur |
|---|---|
| Captures | PS-030 (desktop), PS-084 (mobile), PS-095 (tablet) |
| Structure | Hero typographique « Platforms » géant à gauche + mission en 5 lignes à droite ; puis liste verticale rythmée par des filets fins : visuel sombre à gauche (~40 %), titre + paragraphe + lien « Explore AIP → » souligné pleine largeur à droite `[VLM platforms-hub]` |
| Comportement | Liens Explore (INT-016) ; pas de cartes, pas d'ombres `[VLM]` |
| Responsive | Entrées empilées en mobile `[CAPTURE PS-084]` |
| Pages | `/platforms/` (16 boutons, 120 liens, 9 images `[DOM]`) |
| Principe | Catalogue = sommaire de journal : chaque produit est un article, pas une carte marketing |
| Opportunité Harch | Hub « Plateforme » : une entrée par module M1–M5 (visuel monochrome sombre + logo produit superposé + « Explorer M1 → ») ; filets fins, zéro carte |

## CMP-06 · Page produit plateforme

| Champ | Valeur |
|---|---|
| Captures | PS-002 (AIP), PS-013 (Foundry), PS-014 (Gotham), PS-027 (Ontology), PS-003 (Apollo), PS-004 (Apollo/product) ; mobile PS-068/069/075, tablet PS-088/089/091, full PS-041/042/047 |
| Structure | Header 2 niveaux (CTA/icônes + nav produit : Industries ⌄, Capabilities ⌄, Learn X ⌄, Start Building Now) ; hero asymétrique : titre display du produit + proposition de valeur en colonne droite ; puis sections bandes, capacités en icônes monoline, 2 `<form>` par page `[DOM]` |
| Comportement | Dropdowns produit, CTA plein « Request a demo → » (INT-026), « Start Building Now » (INT-027) `[VLM]` |
| Responsive | Nav produit empilée, hero monocolonne `[CAPTURE PS-068+]` |
| Pages | 5 plateformes + variantes (AIP : 23 boutons/131 liens/10 vidéos ; Gotham : 24/161 ; Ontology : 38 images/16 sections `[DOM]`) |
| Principe | Le produit nommé typographiquement énorme, la promesse à droite ; preuve produit plus bas |
| Opportunité Harch | Page par module (M1 CBOM Explorer…) : titre display + promesse droite (« L'inventaire réel de vos actifs cryptographiques ») ; nav secondaire ; captures réelles de l'interface |

## CMP-07 · Index offerings/industries (liste à lignes)

| Champ | Valeur |
|---|---|
| Captures | PS-026 (hub), PS-051 (full), PS-083 (mobile), PS-094 (tablet) |
| Structure | Fond sombre `[VLM offerings-hub]` ; titre « Offerings » géant + intro déportée à droite ; lignes pleine largeur en grille 3 colonnes fixes : « ↳ Anti-Money Laundering » / description une phrase / « Learn More → » ; filets fins |
| Comportement | Liens Learn More (INT-016) ; préfixe ↳ systématique `[VLM]` |
| Responsive | Lignes empilées `[CAPTURE PS-083]` |
| Pages | `/offerings/` (2 h1, 15 h2, 146 liens `[DOM]`) |
| Principe | Index exhaustif lisible en un regard : titre / promesse / action sur une ligne |
| Opportunité Harch | Index « Solutions par secteur » (finance, défense, télécoms, santé) avec grille fixe : ↳ secteur / description / « En savoir plus → » |

## CMP-08 · Page industrie/secteur

| Champ | Valeur |
|---|---|
| Captures | PS-024 (defense), PS-025 (financial), PS-082 (mobile) |
| Structure | Fond anthracite ; lockup co-brandé « Palantir \| Defense » centré ; nav secondaire (Gotham, Defense Solutions ⌄, Discover by Service ⌄, Start Building ⌄) ; titre monumental « The Software Advantage » coupé par le bas du viewport `[VLM offerings-defense]` |
| Comportement | 3 dropdowns ⌄, CTA outline, bandeau d'annonce détachable `[VLM]` |
| Responsive | Empilement de la nav, lockup réduit `[CAPTURE PS-082]` |
| Pages | `/offerings/defense/` (2 forms, 9 sections `[DOM]`), `/offerings/financial-services/` |
| Principe | La promesse sectorielle d'abord, les produits ensuite ; continuité suggérée par le titre tronqué |
| Opportunité Harch | Page secteur : « L'avantage post-quantique — Finance » ; lockup Harch \| secteur ; menu « Solutions par besoin » |

## CMP-09 · Index impact (études de cas)

| Champ | Valeur |
|---|---|
| Captures | PS-018 (desktop), PS-050 (full), PS-078 (mobile), PS-093 (tablet) |
| Structure | Hero « Enterprise Transformation — from Insight to Impact » géant + colonne droite « Powering critical decision-making… See our deployments in action. » ; puis galerie de cas (41 images, 31 svg `[DOM]`) `[VLM impact-hub]` |
| Comportement | Entrées cliquables vers les études `[INFÉRENCE]` |
| Responsive | Grille 2 colonnes desktop → empilée mobile `[CAPTURE PS-078]` |
| Pages | `/impact/` (18 boutons, 138 liens `[DOM]`) |
| Principe | La preuve d'impact comme catalogue visuel, adossée à un manifeste typographique |
| Opportunité Harch | Index « Preuves » : hero « De l'exposition à la résilience » + cartes de missions Harch (inventaire CBOM, migration M4 achevée…) |

## CMP-10 · Page étude de cas

| Champ | Valeur |
|---|---|
| Captures | PS-016 (Airbus), PS-017 (Cleveland), PS-049 (full), PS-077 (mobile) |
| Structure | Titre en équation « Airbus + Palantir » monumental (~60 %) + sous-titre à droite ; lecteur vidéo pleine largeur avec logos, timecode, micro-labels en surimpression ; 2 `<form>` (CTA) `[DOM][VLM impact-airbus]` |
| Comportement | Contrôles du lecteur (INT-023) ; CTA demo en pied `[VLM]` |
| Responsive | Lecteur pleine largeur mobile `[CAPTURE PS-077]` |
| Pages | `/impact/airbus/`, `/impact/cleveland-clinic/` |
| Principe | Le partenariat comme équation typographique ; la vidéo comme preuve plutôt que capture d'écran |
| Opportunité Harch | Études « Client + Harch » avec lecteur ou schéma animé du flux PQC (CBOM → évaluation → migration) et micro-labels (KEM, conformité, coût) |

## CMP-11 · Hub blog / newsroom

| Champ | Valeur |
|---|---|
| Captures | Blog PS-005/043/070 ; Newsroom PS-023/081 ; press-release PS-031 |
| Structure | Blog : hero « Palantir Blog » 100 % typographique + mission à droite + index de 5 catégories à filets avec flèches → + « Explore All Blog Posts » `[VLM blog]`. Newsroom : nav par catégories horizontale + hero asymétrique + 2 grandes cartes (Media Coverage, Press Releases) `[VLM newsroom]` |
| Comportement | Catégories cliquables, carte d'entrée de flux `[VLM]` |
| Responsive | Listes empilées `[CAPTURE PS-070/081]` |
| Pages | `/blog/` (33 h2, 30 images `[DOM]`), `/newsroom/` |
| Principe | Le hub est un sommaire, pas une galerie ; aucune vignette produit |
| Opportunité Harch | « Harch Blog » (Recherche, Cryptographie post-quantique, Conformité, Menaces) + newsroom 2 voies : communiqués / mentions |

## CMP-12 · Lettre éditoriale (hub de lettre aux actionnaires)

| Champ | Valeur |
|---|---|
| Captures | PS-020 (desktop), PS-080 (mobile) |
| Structure | « Letter to Shareholders » monumental + date en regard ; filet pleine largeur ; sélecteur de langue en liste : English / Français / Deutsch avec flèches → ; footer 4 colonnes décrit dans la même page `[VLM letter]` |
| Comportement | Accès aux versions linguistiques (INT-018) ; double point d'entrée (bandeau global + page dédiée) `[VLM]` |
| Responsive | Liste empilée identique `[CAPTURE PS-080]` |
| Pages | `/q3-2026-letter/` (page courte : hauteur 1892 px, 15 paragraphes `[DOM]`) |
| Principe | Un document officiel traité comme page marketing sobre : « legal as brand » |
| Opportunité Harch | « Lettre du fondateur » ou notes trimestrielles PQC ; versions FR/EN ; liste à filets |

## CMP-13 · Page contact / conversion

| Champ | Valeur |
|---|---|
| Captures | PS-008 (desktop), PS-045 (full), PS-073 (mobile) |
| Structure | « Contact Us » h1 monumental (>100 px), colonne unique, whitespace dominant ; 26 h3 dans la page `[DOM]` |
| Comportement | CTA Get Started header ; **aucun `<form>` détecté au chargement initial (form=0) — formulaire non observé, limite L6** `[DOM]` |
| Responsive | Colonne unique conservée `[CAPTURE PS-073]` |
| Pages | `/contact/` (hauteur 4715 px `[DOM]`) |
| Principe | La conversion par la sobriété : le titre suffit, le formulaire reste discret |
| Opportunité Harch | « Nous contacter » + formulaire court (secteur, besoin PQC, e-mail) en colonne gauche ; jamais de formulaire interstitiel |

## CMP-14 · Hub documentation + sidebar + switchers

| Champ | Valeur |
|---|---|
| Captures | PS-010 (desktop), PS-046 (full), PS-074 (mobile), PS-090 (tablet), PS-053/054/055/056 (états) |
| Structure | Barre 2 niveaux : logo + breadcrumb « / Documentation ⌄ » + **recherche centrale** avec raccourci ⌘K affiché + « API Reference ↗ » + switcher langue EN + toggle thème ; nav secondaire (Capabilities ⌄, Getting started, Architecture center, Platform updates ⌄) ; toggle CAPABILITIES/DEVELOPERS ; 2 cartes héro (claire/foncée) ; spotlight produits avec captures réelles `[VLM docs]` |
| Comportement | Switchers : versions Documentation/Apollo/Gotham, langues EN/JP/KR/ZH, 7 thèmes (light, lightBlue, lightGold, dark, darkMint, darkSalmon, system) `[AUTOM]` ; sidebar dépliable (INT-012) ; onglets audience (INT-013). Moteur docs **Docusaurus probable — inférence** (thèmes/langues classiques), non confirmé |
| Responsive | Sidebar probablement masquée en mobile `[INFÉRENCE — PS-074]` |
| Pages | `/docs/` (31 boutons — 2ᵉ page la plus boutonnée après l'accueil, 1 form recherche, 55 liens `[DOM]`) |
| Principe | La doc comme produit de première classe : recherche permanente, audience switchable, thème switchable |
| Opportunité Harch | Hub doc Harch : recherche ⌘K centrale ; toggle « CAPACITÉS/DÉVELOPPEURS » ; docsets « Documentation / Plateforme / Scanner » ; thèmes clair/sombre/system (3, pas 7) |

## CMP-15 · Page de documentation 3 volets

| Champ | Valeur |
|---|---|
| Captures | PS-052 (Architecture center) |
| Structure | 3 volets : sidebar gauche (~300 px, label ARCHITECTURE CENTER + icône de réduction) / contenu central (fil d'Ariane, h1, illustration diagrammatique) / TOC droite (~250 px, label CONTENTS, entrée active verte avec flèche) ; barre supérieure avec recherche ⌘K `[VLM docs-architecture]`. TOC droite = classe `nav.ptcom-design__toc` observée `[AUTOM]` |
| Comportement | « Copy Markdown » (INT-028), « Send feedback » flottant (INT-029), TOC ancres (INT-015) `[VLM]` |
| Responsive | 3 volets desktop → 1 colonne mobile `[INFÉRENCE]` |
| Pages | Pages internes `/docs/**` (Architecture center capturée) |
| Principe | Lecture longue confortable : navigation locale + sommaire de page + actions utilitaires |
| Opportunité Harch | Pages longues Harch (spécification CBOM, guides M3/M4) en 3 volets avec « Copier en Markdown » — signature LLM-ready |

## CMP-16 · Footer 4 colonnes

| Champ | Valeur |
|---|---|
| Captures | PS-059 (scroll bas accueil) ; décrit aussi dans PS-020 (VLM letter) |
| Structure | 4 colonnes : copyright « © 2026 Palantir Technologies Inc. / All rights reserved. » + OFFERINGS / IMPACT STUDIES / CAPABILITIES / DOCUMENTS, en-têtes en petites capitales grises espacées `[VLM letter]` ; sélecteur pays US/UK/JP, réseaux sociaux, « Cookie Settings » `[AUTOM]` |
| Comportement | Sélecteur pays + cookie settings (INT-032) `[AUTOM][CAPTURE PS-059]` |
| Responsive | Colonnes empilées probable `[INFÉRENCE]` |
| Pages | Toutes les pages `[AUTOM]` |
| Principe | Le footer comme annuaire institutionnel sobre, pas comme dépotoir à CTA |
| Opportunité Harch | Footer Harch : © + colonnes PLATEFORME (M1-M5) / PREUVES / RESSOURCES (CBOM, doc) / SOCIÉTÉ ; sélecteur pays minimal + réglages cookies CNIL |

## CMP-17 · Page de recherche dédiée

| Champ | Valeur |
|---|---|
| Captures | PS-033 (desktop), PS-096 (tablet), PS-064/065/066 (états : ouverte, saisie, résultats) |
| Structure | Page légère (hauteur doc 1000 px, 1 form, 11 boutons, 9 liens `[DOM]`) : champ de recherche + résultats en direct `[AUTOM]` |
| Comportement | Ouverte via « Show Search » (INT-006) ; requête « ontology » testée → résultats live (INT-007) `[AUTOM]` |
| Responsive | Fonctionne tablet `[CAPTURE PS-096]` |
| Pages | `/search` (hors sitemap principal, explorée manuellement `[AUTOM]`) |
| Principe | Une seule page de recherche pour tout le site : la recherche n'est pas un widget mais une destination |
| Opportunité Harch | `/recherche` : un champ, résultats groupés (Doc, Publications, CBOM, Modules) ; cible des ⌘K docs |

## CMP-18 · Système CTA / boutons

| Champ | Valeur |
|---|---|
| Captures | PS-003 (Request a demo plein), PS-030 (Explore → souligné), PS-053 (toggle), toutes pages (Get Started outline) |
| Structure | 2 traitements : **outline 1px** sans rayon (Get Started) vs **plein noir avec flèche →** (Request a demo) ; liens textuels en capitales soulignées « LEARN MORE ↗ » ; liens « ↳ Learn more » minuscules ; souligné pleine largeur sur « Explore X → » `[VLM apollo/docs/platforms-hub]` |
| Comportement | Hiérarchie action primaire (plein) / secondaire (outline) / tertiaire (texte souligné) `[VLM]` |
| Responsive | Maintenus partout `[CAPTURE mobile ×20]` |
| Pages | 38/38 pages (la plupart 15–17 boutons `[DOM]` ; exceptions : accueil 98, docs 31, initiatives 11–18) |
| Principe | Trois niveaux de force pour un seul langage : noir, contour, texte — aucune couleur |
| Opportunité Harch | Nomenclature : « Demander une démo → » plein noir ; « Commencer » outline ; « En savoir plus ↗ » capitales soulignées ; accent Harch unique réservé au focus/états |

## Récapitulatif des 18 composants

| ID | Composant | Partagé ? | Interactions clés (INT) |
|---|---|---|---|
| CMP-01 | Header minimal | Oui (38 pages) | 001, 006, 025 |
| CMP-02 | Overlay navigation | Oui (global) | 001-005, 031 |
| CMP-03 | Hero vidéo | Accueil | 022, 024 |
| CMP-04 | Carrousel à onglets | Accueil | 010, 011 |
| CMP-05 | Hub plateformes | Unique | 016 |
| CMP-06 | Page produit plateforme | ×5 variantes | 026, 027, 008 |
| CMP-07 | Index offerings | Unique | 016 |
| CMP-08 | Page industrie | ×2 capturées | 026 |
| CMP-09 | Index impact | Unique | 016 |
| CMP-10 | Étude de cas | ×2 capturées | 023 |
| CMP-11 | Hub blog/newsroom | ×2 variantes | 016 |
| CMP-12 | Lettre éditoriale | Unique | 018 |
| CMP-13 | Contact/conversion | Unique | 025 |
| CMP-14 | Hub docs + switchers | Unique | 012, 013, 019, 020, 021, 030 |
| CMP-15 | Page docs 3 volets | Docset | 015, 028, 029 |
| CMP-16 | Footer 4 colonnes | Oui (global) | 032 |
| CMP-17 | Recherche dédiée | Unique | 006, 007 |
| CMP-18 | Système CTA/boutons | Oui (global) | 025, 026, 027 |
