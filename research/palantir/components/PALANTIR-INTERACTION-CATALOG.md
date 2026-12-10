# PALANTIR — Catalogue des interactions observées

> Tâche **90-C** · Commanditaire : Harch Security · Captures 2026-12-09, aucun screenshot additionnel.
> Preuves : manifest 96 captures (PS-001…PS-096, dont 15 interactions PS-052…PS-066), 24 analyses VLM (`vlm_all.json`), 38 pages (`dom_facts.jsonl`), faits automation browser.

## 0. Méthode et niveaux de preuve

Étiquettes : `[AUTOM]` vérifié par automation browser (observation directe) · `[CAPTURE]` visible sur capture PS · `[VLM]` analyse VLM · `[DOM]` mesuré dans dom_facts (double `json.loads`) · `[INFÉRENCE]` déduit. Convention : une action `[INFÉRENCE]` = contrôle observé, clic non exécuté par la reconnaissance. Captures statiques ⇒ **animations toutes « inférées »** sauf mention contraire. Aucun code propriétaire Palantir reproduit ; `nav.ptcom-design__toc` est cité comme fait DOM observé.

## 1. NAVIGATION

### INT-001 — Ouvrir la navigation globale (« Show Navigation »)

| Champ | Valeur |
|---|---|
| Page source | Accueil `palantir.com/` — PS-060 `[CAPTURE]` |
| Composant | Overlay nav plein écran (CMP-02) |
| État initial | Header au repos : logo + 3 boutons (« Get Started », « Show Search », « Show Navigation ») `[AUTOM]` |
| Action | Clic « Show Navigation » |
| État résultant | Overlay plein écran `[AUTOM]` : Main (Sovereign AI ↳ AIP/Foundry/Gotham/Ontology/Apollo, Offerings, Impact Studies, Documentation, Careers, Newsroom, Palantir Explained) + vedettes (NEWSROOM, VIEW ALL OFFERINGS, VIEW ALL IMPACT STUDIES) + Quick links (11) + « Close Navigation » (structure 3 colonnes : CMP-02) |
| Animation / transition | Fondu ou glissement, non chronométré `[INFÉRENCE]` |
| Responsive | Desktop 3 colonnes (PS-060) ; mobile colonne unique (INT-004, PS-061) `[CAPTURE]` |
| Accessibilité observée | **`aria-expanded="false"` observable (« Show Navigation [expanded=false] ») — PREUVE d'accessibilité** `[AUTOM]` |
| Pertinence Harch | Élevée — préserve l'immersion du hero |
| Adaptation Harch | Overlay : Modules M1–M5 en liens principaux, Offerings, Preuves, Documentation, vedettes « VIEW ALL », quick links (CBOM, /pqc-scan) ; `aria-expanded` conservé |

### INT-002 — Fermer la navigation (« Close Navigation »)

| Champ | Valeur |
|---|---|
| Page source | Accueil — PS-060 (état ouvert) |
| Composant | Bouton « Close Navigation » + croix `[AUTOM][VLM]` |
| État initial | Overlay ouvert (INT-001) |
| Action | Clic « Close Navigation » / croix |
| État résultant | Retour au header au repos `[INFÉRENCE]` |
| Animation / transition | Inverse de l'ouverture `[INFÉRENCE]` |
| Responsive | Identique desktop/mobile |
| Accessibilité observée | Libellé textuel explicite — bon standard `[AUTOM]` |
| Pertinence Harch | Élevée |
| Adaptation Harch | « Fermer la navigation » + resynchronisation `aria-expanded` ; focus renvoyé au bouton d'ouverture |

### INT-003 — Survol d'un item de nav (Sovereign AI)

| Champ | Valeur |
|---|---|
| Page source | Accueil, overlay ouvert — PS-062 `[CAPTURE]` |
| Composant | Item « Sovereign AI » |
| État initial | Item au repos dans la liste géante `[VLM]` |
| Action | Survol pointeur |
| État résultant | État survolé capturé (PS-062) ; nature du changement non isolée |
| Animation / transition | Transition d'opacité probable (VLM : hiérarchie « par luminance ») `[INFÉRENCE]` |
| Responsive | Desktop uniquement (pas de survol tactile) `[INFÉRENCE]` |
| Accessibilité observée | Rien de plus |
| Pertinence Harch | Moyenne |
| Adaptation Harch | Hover = soulignement + accent unique ; équivalent focus clavier visible |

### INT-004 — Ouvrir la navigation en mobile

| Champ | Valeur |
|---|---|
| Page source | Accueil — PS-061 (390×844) `[CAPTURE]` |
| Composant | Overlay mobile plein écran |
| État initial | Barre flottante : hamburger+loupe fusionnés à gauche, « Get Started » blanc à droite `[VLM home-m]` |
| Action | Tap hamburger |
| État résultant | Menu plein écran : label NAVIGATION, liens géants, sous-liens ↳, LATEST NEWS, barre flottante persistante `[VLM nav-open-m]` |
| Animation / transition | Cascade d'apparition suggérée par la dégressivité d'opacité `[INFÉRENCE]` |
| Responsive | Variante mobile de CMP-02 |
| Accessibilité observée | Boutons croix/loupe/CTA libellés `[VLM]` |
| Pertinence Harch | Élevée — arborescence ↳ lisible |
| Adaptation Harch | Item « Plateforme » dépliable : M1 CBOM, M2 dépendances, M3 approbation, M4 migration, M5 scan ↳ |

### INT-005 — Item « Sovereign AI » mobile et sous-liens ↳

| Champ | Valeur |
|---|---|
| Page source | Accueil, nav mobile — PS-063 `[CAPTURE]` |
| Composant | Item + sous-liens indentés (glyphe ↳) |
| État initial | Sous-liens AIP, Foundry, Gotham, Ontology, Apollo visibles `[VLM nav-open-m]` |
| Action | Tap sur un sous-lien (non exécuté) |
| État résultant | Navigation vers la plateforme cible `[INFÉRENCE]` |
| Animation / transition | Non observée |
| Responsive | Glyphe ↳ remplace retrait/chevron `[VLM]` |
| Accessibilité observée | Hiérarchie par indentation et luminance |
| Pertinence Harch | Élevée |
| Adaptation Harch | Repris tel quel pour l'arborescence modules |

### INT-006 — « Show Search » → page de recherche dédiée

| Champ | Valeur |
|---|---|
| Page source | Accueil — PS-064 `[CAPTURE]` |
| Composant | Bouton loupe du header → `/search` |
| État initial | Header au repos |
| Action | Clic « Show Search » `[AUTOM]` |
| État résultant | **Navigation vers la page dédiée `/search`** (pas un panneau déroulant) — champ + résultats en direct `[AUTOM]` |
| Animation / transition | Changement de page `[AUTOM]` |
| Responsive | Idem mobile (loupe de la barre flottante) `[VLM home-m]` |
| Accessibilité observée | Bouton nommé « Show Search » `[AUTOM]` |
| Pertinence Harch | Élevée — simplifie le header |
| Adaptation Harch | `/recherche` : docs + CBOM + publications, résultats en direct |

### INT-007 — Recherche en direct sur `/search`

| Champ | Valeur |
|---|---|
| Page source | `/search` — PS-064/065/066 `[CAPTURE]` |
| Composant | Page recherche (champ + résultats live) |
| État initial | Page chargée, champ vide (PS-064) |
| Action | Saisie « ontology » `[AUTOM]` |
| État résultant | Résultats affichés en direct (PS-066) `[AUTOM][CAPTURE]` |
| Animation / transition | Mise à jour au fil de la saisie `[AUTOM]` |
| Responsive | Tablet PS-096 `[CAPTURE]` |
| Accessibilité observée | DOM : 1 `<form>`, 11 boutons, 9 liens, page 1000 px de haut `[DOM]` |
| Pertinence Harch | Élevée |
| Adaptation Harch | Recherche frontale sur index statique Harch (docs, glossaire, CBOM public) |

### INT-008 — Fil d'Ariane produit (breadcrumb)

| Champ | Valeur |
|---|---|
| Page source | `/platforms/apollo/` PS-003, `/careers/` PS-006, `/newsroom/` PS-023 `[VLM]` |
| Composant | Breadcrumb dans le header (« / Apollo », « Palantir / Newsroom ») |
| État initial | Segment racine + segment courant |
| Action | Clic segment parent `[INFÉRENCE]` |
| État résultant | Navigation parente `[INFÉRENCE]` |
| Animation / transition | Aucune observée |
| Responsive | Inchangé mobile `[VLM]` |
| Accessibilité observée | Libellés texte |
| Pertinence Harch | Moyenne |
| Adaptation Harch | « Harch / Plateforme / M1 » sur pages profondes |

### INT-009 — Fermeture du bandeau d'annonce (×)

| Champ | Valeur |
|---|---|
| Page source | Toutes pages — bandeau « Read CEO Alex Karp's Letter to Shareholders » `[VLM 24/24]` |
| Composant | Bandeau noir pleine largeur + × |
| État initial | Bandeau visible au-dessus du header |
| Action | Clic × (contrôle observé) |
| État résultant | Bandeau masqué ; persistance par cookie probable `[INFÉRENCE]` |
| Animation / transition | Fermeture instantanée ou glissement `[INFÉRENCE]` |
| Responsive | Identique mobile `[VLM home-m]` |
| Accessibilité observée | Croix à libellé probable `[INFÉRENCE]` |
| Pertinence Harch | Élevée — canal d'alerte |
| Adaptation Harch | Bandeau « Bulletin » PQC : advisories, publications NIST, notes Harch |

## 2. EXPLORATION

### INT-010 — Onglet du carrousel « Featured News » (« Warp Speed »)

| Champ | Valeur |
|---|---|
| Page source | Accueil, Featured News — PS-058 `[CAPTURE]` |
| Composant | Carrousel : 9 boutons-onglets (ShipOS … Chain Reaction) + Previous/Next `[AUTOM]` |
| État initial | Onglet par défaut actif |
| Action | Clic « Warp Speed » `[AUTOM]` |
| État résultant | Onglet sélectionné, contenu affiché `[AUTOM][CAPTURE PS-058]` |
| Animation / transition | Non observée |
| Responsive | Onglets défilants probable en mobile `[INFÉRENCE]` |
| Accessibilité observée | 9 `<button>` natifs `[AUTOM]` ; rôle onglet probable `[INFÉRENCE]` |
| Pertinence Harch | Moyenne-élevée |
| Adaptation Harch | Carrousel « Publications Harch » : onglets = notes, whitepapers, advisories |

### INT-011 — Bouton « Next » du carrousel — LIMITE

| Champ | Valeur |
|---|---|
| Page source | Accueil — PS-057 `[CAPTURE]` |
| Composant | Bouton Next du carrousel |
| État initial | Carrousel au repos |
| Action | Clic Next `[AUTOM — tenté]` |
| État résultant | **Clic intercepté par une image superposée — état initial inchangé (PS-057)** `[AUTOM]` |
| Animation / transition | Non évaluable — interaction non reproduite |
| Responsive | Non testé |
| Accessibilité observée | Non évaluable |
| Pertinence Harch | Limite documentée, pas un pattern |
| Adaptation Harch | À ne pas reproduire : zéro intercepteur sur les contrôles |

### INT-012 — Section de sidebar docs dépliable (Capabilities)

| Champ | Valeur |
|---|---|
| Page source | `/docs/` — PS-056 `[CAPTURE]` |
| Composant | Sidebar doc, sections dépliables |
| État initial | Sections repliées |
| Action | Clic « Capabilities » `[AUTOM]` |
| État résultant | Section déployée, pages filles visibles `[AUTOM][CAPTURE]` |
| Animation / transition | Dépliage instantané ou animé `[INFÉRENCE]` |
| Responsive | Sidebar probablement repliée en mobile (PS-074) `[INFÉRENCE]` |
| Accessibilité observée | Contrôle bouton ; état étendu non relevé |
| Pertinence Harch | Élevée |
| Adaptation Harch | Sidebar : Modules / SDK / Conformité, état persistant |

### INT-013 — Onglets CAPABILITIES / DEVELOPERS

| Champ | Valeur |
|---|---|
| Page source | `/docs/` — PS-053 `[CAPTURE]` |
| Composant | Toggle segmenté d'audience |
| État initial | CAPABILITIES actif `[AUTOM]` |
| Action | Clic d'onglet (état actif capturé) `[AUTOM]` |
| État résultant | Actif = fond noir / texte blanc ; inactif = clair / gris `[VLM docs]` |
| Animation / transition | Bascule instantanée probable `[INFÉRENCE]` |
| Responsive | Maintenu tablet (PS-090) `[CAPTURE]` |
| Accessibilité observée | Contraste fort de l'état actif `[VLM]` |
| Pertinence Harch | Élevée — double audience |
| Adaptation Harch | « CAPACITÉS / DÉVELOPPEURS » (CBOM vs SDK) |

### INT-014 — Onglets de rubriques docs

| Champ | Valeur |
|---|---|
| Page source | `/docs/` PS-010 + Architecture center PS-052 `[CAPTURE]` |
| Composant | Nav secondaire du hub (Capabilities, Getting started, Architecture center, Platform updates) |
| État initial | Rubriques listées, chevrons ⌄ |
| Action | Clic « Architecture center » `[AUTOM — page atteinte]` |
| État résultant | Page chargée, onglet actif souligné + coloré (vert) `[VLM docs-architecture]` |
| Animation / transition | Navigation entre pages |
| Responsive | Idem mobile/tablet |
| Accessibilité observée | Onglet actif distinct `[VLM]` |
| Pertinence Harch | Élevée |
| Adaptation Harch | Rubriques : Architecture / Démarrage / Modules / Mises à jour |

### INT-015 — Table des matières de page (TOC droite)

| Champ | Valeur |
|---|---|
| Page source | Architecture center — PS-052 `[CAPTURE]` |
| Composant | TOC droite — classe `nav.ptcom-design__toc` observée `[AUTOM]` |
| État initial | Entrées hiérarchisées, label CONTENTS, entrée active verte avec flèche `[VLM]` |
| Action | Clic ancre `[INFÉRENCE]` |
| État résultant | Défilement à la section ; suivi d'entrée active `[INFÉRENCE]` |
| Animation / transition | Surlignage actif probable `[INFÉRENCE]` |
| Responsive | TOC masquée en mobile (3 volets → 1) `[INFÉRENCE]` |
| Accessibilité observée | Liens d'ancres natifs `[DOM]` |
| Pertinence Harch | Élevée |
| Adaptation Harch | TOC droite sur spécification CBOM et guides migration |

### INT-016 — Liens « Learn More → » des index en lignes

| Champ | Valeur |
|---|---|
| Page source | `/offerings/` PS-026, `/platforms/` PS-030 `[VLM]` |
| Composant | Lien d'action de ligne (titre / description / Learn More →) |
| État initial | Lien souligné pleine largeur avec flèche `[VLM]` |
| Action | Clic `[INFÉRENCE]` |
| État résultant | Navigation vers l'offre/plateforme `[INFÉRENCE]` |
| Animation / transition | Translation de flèche au survol probable `[INFÉRENCE]` |
| Responsive | Lignes empilées mobile (PS-083/084) `[CAPTURE]` |
| Accessibilité observée | Libellé textuel |
| Pertinence Harch | Élevée |
| Adaptation Harch | « En savoir plus → » sur chaque ligne d'offre Harch |

## 3. DIVULGATION D'INFORMATION

### INT-017 — Accordéons « + » (Privacy Statement)

| Champ | Valeur |
|---|---|
| Page source | `/privacy-and-security/` — PS-032 `[CAPTURE]` |
| Composant | Accordéons pleine largeur à filets fins, icône « + » `[VLM]` |
| État initial | Sections repliées ; 321 paragraphes dans le DOM `[DOM]` |
| Action | Clic « + » (contrôle observé) |
| État résultant | Dépliage du contenu légal `[INFÉRENCE]` |
| Animation / transition | Rotation + → × probable `[INFÉRENCE]` |
| Responsive | Idem mobile |
| Accessibilité observée | Questions-titres comme libellés |
| Pertinence Harch | Élevée |
| Adaptation Harch | Accordéons : politique de sécurité, conformité PQC, divulgation de vulnérabilités |

### INT-018 — Sélecteur de langue de la lettre (EN/FR/DE)

| Champ | Valeur |
|---|---|
| Page source | `/q3-2026-letter/` — PS-020 `[CAPTURE]` |
| Composant | Liste de lignes (texte + flèche →) par langue `[VLM letter]` |
| État initial | English, Français, Deutsch listés, filets |
| Action | Clic langue `[INFÉRENCE]` |
| État résultant | Version linguistique de la lettre `[INFÉRENCE]` |
| Animation / transition | Aucune observée |
| Responsive | Identique mobile (PS-080) `[CAPTURE]` |
| Accessibilité observée | Libellés = noms de langue |
| Pertinence Harch | Moyenne |
| Adaptation Harch | Sélecteur FR/EN pour notes et whitepapers |

### INT-019 — Switcher de langues docs (EN/JP/KR/ZH)

| Champ | Valeur |
|---|---|
| Page source | `/docs/` `[AUTOM]` |
| Composant | Sélecteur de langue du hub docs |
| État initial | EN actif (badge compact) `[VLM docs]` |
| Action | Sélection langue (contrôle observé, bascule non capturée) `[AUTOM]` |
| État résultant | Doc dans la langue cible `[INFÉRENCE]` — corroboration : accueil JP réel (PS-019) `[CAPTURE]` |
| Animation / transition | Dropdown `[INFÉRENCE]` |
| Responsive | Idem |
| Accessibilité observée | Badge « EN » |
| Pertinence Harch | Moyenne |
| Adaptation Harch | FR prioritaire, EN ensuite |

### INT-020 — Switcher de thème docs (7 thèmes)

| Champ | Valeur |
|---|---|
| Page source | `/docs/` `[AUTOM]` |
| Composant | Sélecteur de thème : light, lightBlue, lightGold, dark, darkMint, darkSalmon, system `[AUTOM]` |
| État initial | Thème clair (PS-055) `[CAPTURE]` |
| Action | Tentative de bascule sombre `[AUTOM — tenté]` |
| État résultant | **Dropdown resté fermé — thème clair inchangé (PS-054/055)** `[CAPTURE]` — LIMITE L2 |
| Animation / transition | Non évaluable |
| Responsive | Non testé |
| Accessibilité observée | Icône lune dans bouton encadré `[VLM docs]` |
| Pertinence Harch | Faible-moyenne — 7 thèmes surdimensionnés |
| Adaptation Harch | Thème clair / sombre / system (3) |

### INT-021 — Switcher de version docs (Documentation / Apollo / Gotham)

| Champ | Valeur |
|---|---|
| Page source | `/docs/` `[AUTOM]` |
| Composant | Sélecteur de version/produit (breadcrumb déroulant « / Documentation ⌄ ») `[VLM docs]` |
| État initial | « Documentation » actif |
| Action | Ouverture dropdown (contrôle observé) `[AUTOM]` |
| État résultant | Choix du docset Apollo ou Gotham `[AUTOM]` |
| Animation / transition | Menu déroulant `[INFÉRENCE]` |
| Responsive | Idem |
| Accessibilité observée | Chevron ⌄ visible |
| Pertinence Harch | Élevée |
| Adaptation Harch | Docsets « Documentation / Plateforme / Scanner » |

## 4. CONTRÔLE MÉDIA

### INT-022 — « Pause background video » (hero accueil)

| Champ | Valeur |
|---|---|
| Page source | Accueil — PS-015/048/076 `[CAPTURE]` |
| Composant | Contrôle pause du hero vidéo (bouton circulaire à contour) `[VLM]` |
| État initial | Vidéo de fond en lecture |
| Action | Clic « Pause background video » `[AUTOM — contrôle observé]` |
| État résultant | Vidéo stoppée `[INFÉRENCE]` |
| Animation / transition | Changement d'icône probable `[INFÉRENCE]` |
| Responsive | Présent mobile `[VLM home-m]` |
| Accessibilité observée | **Libellé observable « Pause background video »** — bon libellé accessible `[AUTOM]` |
| Pertinence Harch | Élevée — consentement mouvement |
| Adaptation Harch | Pause + respect `prefers-reduced-motion` |

### INT-023 — Contrôles du lecteur vidéo (étude Airbus)

| Champ | Valeur |
|---|---|
| Page source | `/impact/airbus/` — PS-016 `[CAPTURE]` |
| Composant | Lecteur : play/pause, timecode 00:00, overlays texte/logos `[VLM]` |
| État initial | Vidéo au repos, légendes superposées |
| Action | Lecture `[INFÉRENCE]` |
| État résultant | Lecture avec timecode `[INFÉRENCE]` |
| Animation / transition | Non observée |
| Responsive | Lecteur pleine largeur mobile (PS-077) `[CAPTURE]` |
| Accessibilité observée | Contrôles standards |
| Pertinence Harch | Moyenne |
| Adaptation Harch | Vidéo démo plateforme avec micro-labels thématiques PQC |

### INT-024 — Flèche de scroll descendante du hero

| Champ | Valeur |
|---|---|
| Page source | Accueil — PS-015/076 `[CAPTURE]` |
| Composant | Indicateur circulaire bordé blanc en bas du hero `[VLM]` |
| État initial | Flèche statique visible |
| Action | Clic `[INFÉRENCE]` |
| État résultant | Défilement vers le contenu `[INFÉRENCE]` |
| Animation / transition | Pulsation probable `[INFÉRENCE]` |
| Responsive | Idem mobile |
| Accessibilité observée | Non évaluable |
| Pertinence Harch | Faible |
| Adaptation Harch | Indicateur discret vers le contenu M1 |

## 5. CONVERSION

### INT-025 — CTA « Get Started » (header, toutes pages)

| Champ | Valeur |
|---|---|
| Page source | 38/38 pages `[DOM][VLM 24/24]` |
| Composant | Bouton outline 1px sans remplissage `[VLM]` |
| État initial | Visible en permanence à droite du header |
| Action | Clic `[INFÉRENCE]` |
| État résultant | Destination non vérifiée `[INFÉRENCE]` |
| Animation / transition | Inversion fond/bordure au survol probable `[INFÉRENCE]` |
| Responsive | Rectangle blanc bas-droit en mobile `[VLM home-m]` |
| Accessibilité observée | Libellé explicite |
| Pertinence Harch | Élevée — CTA unique permanent |
| Adaptation Harch | « Commencer » → qualification (scan CBOM ou démo) |

### INT-026 — CTA « Request a Demo → »

| Champ | Valeur |
|---|---|
| Page source | `/platforms/apollo/` PS-003 `[VLM]` + accueil `[AUTOM]` |
| Composant | Bouton plein noir avec flèche → |
| État initial | Bouton primaire du hero |
| Action | Clic `[INFÉRENCE]` |
| État résultant | Formulaire/destination démo `[INFÉRENCE]` |
| Animation / transition | Translation de flèche probable `[INFÉRENCE]` |
| Responsive | Idem mobile |
| Accessibilité observée | Libellé explicite |
| Pertinence Harch | Élevée |
| Adaptation Harch | « Demander une démo → » plein noir sur pages modules |

### INT-027 — CTA « Start Building → » / « Start Building Now »

| Champ | Valeur |
|---|---|
| Page source | Accueil `[AUTOM]` ; `/platforms/foundry/` PS-013 `[VLM]` |
| Composant | CTA développeur (bouton/lien fléché) |
| État initial | Visible en zone hero/produit |
| Action | Clic `[INFÉRENCE]` |
| État résultant | Espace dev / docs `[INFÉRENCE]` |
| Animation / transition | Non observée |
| Responsive | Idem mobile |
| Accessibilité observée | Libellé explicite |
| Pertinence Harch | Élevée — double piste démo/dev |
| Adaptation Harch | « Commencer le scan → » (M5) et « Lire la doc → » (CBOM) |

## 6. FEEDBACK

### INT-028 — « Copy Markdown » (page docs)

| Champ | Valeur |
|---|---|
| Page source | Architecture center — PS-052 `[CAPTURE]` |
| Composant | Bouton d'action d'entête de page docs |
| État initial | Visible à côté du fil d'Ariane `[VLM]` |
| Action | Clic `[INFÉRENCE]` |
| État résultant | Copie de la page en Markdown au presse-papiers `[INFÉRENCE]` |
| Animation / transition | Confirmation éphémère probable `[INFÉRENCE]` |
| Responsive | Idem |
| Accessibilité observée | Libellé textuel |
| Pertinence Harch | **Très élevée — signature « LLM-ready »** |
| Adaptation Harch | « Copier en Markdown » sur chaque page doc + specs CBOM (contexte agents) |

### INT-029 — « Send feedback » flottant (docs)

| Champ | Valeur |
|---|---|
| Page source | Architecture center — PS-052 `[CAPTURE]` |
| Composant | Bouton flottant vert foncé bas-droit `[VLM]` |
| État initial | Persistant pendant la lecture |
| Action | Clic `[INFÉRENCE]` |
| État résultant | Ouverture d'un canal de retour `[INFÉRENCE]` |
| Animation / transition | Non observée |
| Responsive | Idem |
| Accessibilité observée | Libellé explicite |
| Pertinence Harch | Moyenne |
| Adaptation Harch | Retour docs Harch (issue ou e-mail), sobre |

### INT-030 — Recherche docs avec raccourci ⌘K affiché

| Champ | Valeur |
|---|---|
| Page source | `/docs/` PS-010, PS-052 `[CAPTURE]` |
| Composant | Champ de recherche central du hub docs |
| État initial | Placeholder « Search documentation » + hint raccourci (flèche + K) dans le champ `[VLM]` |
| Action | Focus + saisie (clic ou raccourci) `[INFÉRENCE]` |
| État résultant | Recherche dans la doc `[INFÉRENCE]` |
| Animation / transition | Focus renforcé probable `[INFÉRENCE]` |
| Responsive | Idem tablet (PS-090) `[CAPTURE]` |
| Accessibilité observée | Raccourci annoncé visuellement ; raccourci réel non testé `[INFÉRENCE]` |
| Pertinence Harch | Très élevée — attendu d'une audience dev |
| Adaptation Harch | Recherche ⌘K sur la doc Harch (modules, SDK, PQC) |

## 7. ÉTATS COMPLEXES

### INT-031 — Gradation d'opacité des items de navigation

| Champ | Valeur |
|---|---|
| Page source | Overlay desktop PS-060, mobile PS-061 `[CAPTURE]` |
| Composant | Liste de nav géante |
| État initial | Luminances différenciées : « Documentation » plus grisé (desktop) ; liens en opacité dégressive (mobile) `[VLM]` |
| Action | Survol / focus |
| État résultant | Item au blanc plein + révélations successives `[INFÉRENCE VLM]` |
| Animation / transition | Cascade probable `[INFÉRENCE]` |
| Responsive | Variantes desktop/mobile capturées |
| Accessibilité observée | Vigilance : info portée par la seule luminance (à vérifier, pas preuve) |
| Pertinence Harch | Moyenne |
| Adaptation Harch | État actif = soulignement/accent contrasté, pas seulement opacité |

### INT-032 — Sélecteur de pays + « Cookie Settings » (footer)

| Champ | Valeur |
|---|---|
| Page source | Accueil, footer — PS-059 `[CAPTURE]` |
| Composant | Footer 4 colonnes + sélecteur pays (US/UK/JP) + réseaux sociaux + « Cookie Settings » `[AUTOM]` |
| État initial | Footer en bas de page (capture au scroll) |
| Action | Sélection pays / ouverture cookies `[INFÉRENCE]` |
| État résultant | Version régionale / panneau cookies `[INFÉRENCE]` |
| Animation / transition | Non observée |
| Responsive | Colonnes empilées probable `[INFÉRENCE]` |
| Accessibilité observée | Libellé « Cookie Settings » explicite |
| Pertinence Harch | Élevée — conformité RGPD |
| Adaptation Harch | Sélecteur pays minimal + réglages cookies CNIL |

## 8. Limites documentées

| # | Limite | Preuve |
|---|---|---|
| L1 | Clic « Next » intercepté par une image — transition non reproduite (INT-011) | PS-057 `[AUTOM]` |
| L2 | Bascule thème sombre : dropdown resté fermé (INT-020) | PS-054/055 `[AUTOM]` |
| L3 | Fermetures (bandeau, nav) : contrôles observés, effet non re-capturé | `[VLM]/[AUTOM]` |
| L4 | Animations et durées jamais mesurées (captures statiques) | — |
| L5 | Analyse VLM `aip` corrompue (erreur JSON) — page non décrite | `vlm_all.json` |
| L6 | `/contact/` : 0 `<form>` au chargement initial — formulaire non observé | `dom_facts.jsonl` |
| L7 | Scroll-spy TOC, dropdowns pays/cookies, i18n JP : non vérifiés | `[INFÉRENCE]` |
| L8 | Moteur docs Docusaurus **probable** (inférence), non confirmé | `[INFÉRENCE]` |

## 9. Constantes transverses

1. Header identique sur les 38 pages `[AUTOM]` ; DOM : la plupart des pages 15–17 boutons et 115–171 liens (exceptions : accueil 98 boutons, docs 31, initiatives produit 11–18 boutons et 4–12 liens).
2. Trois interactions démontrées de bout en bout : nav overlay, `/search` live, onglet carrousel `[AUTOM]` ; zéro accent couleur UI — soulignements, opacité, filets `[VLM 24/24]`.
3. Accessibilité : preuves directes (`aria-expanded` ; libellés « Pause background video », « Show Search », « Close Navigation ») ; le reste non évaluable sur captures statiques.
