# CHANTIER 90 — RAPPORT FINAL
## Reconnaissance UX Palantir & supply chain d'intelligence design Harch

**Date** : 2026-12-09 · **Repo** : HarchCorp/harch-security · **Statut** : recherche complète, gate décision rendue · **Production** : non touchée (aucune modification du site — recherche pure, comme exigé)

---

## 1 — Mission exécutée

Étudier l'écosystème web public de Palantir en profondeur exceptionnelle, documenter ses systèmes visuels et d'interaction, reconstruire son architecture d'information comme modèle analytique, et transformer cette intelligence en une expérience **originale** Harch Security — traçable de bout en bout, pilotée par captures et preuves mesurées.

Cadre de probité respecté : accès public ordinaire uniquement, aucune mesure d'évasion (pas de VPN/proxy — accès direct), fréquence raisonnable (~1 page/s, 3,5 s d'attente par page), aucune fabrication d'observation, incertitudes étiquetées (mesuré / observé / estimé VLM / interprétation).

## 2 — Méthode : la supply chain en 5 murs

| Mur | Contenu | Résultat mesuré |
|---|---|---|
| 1 — Inventaire | sitemap.xml → 624 URLs publiques classées en 21 familles | 624 URLs ; 37 lignes enrichies (titre, structure DOM, parent, nav_entry, purpose) |
| 2 — Captures | agent-browser (Chromium 158) — campagnes déterministes | **96 captures** : 39 desktop 1440×1000, 20 mobile 390×844, 10 tablet 768×1024, 12 pleine-page, 15 états d'interaction — manifest PS-001→PS-096 |
| 3 — Faits | DOM mesuré par page (h1/h2/h3/p/img/video/svg/btn/a/table, bg/fg/fonte calculés, docH/docW) + tokens CSS calculés sur 16 pages | 38 jeux DOM + 16 jeux de tokens typographiques réels |
| 4 — Analyses | VLM sur 24 captures clés (toutes familles couvertes) | 24 JSON d'observation visuelle consolidés |
| 5 — Spécification | 3 sous-agents spécialisés + coordination → 20 livrables + traduction Harch | voir §4 |

## 3 — L'équipe de reconnaissance (telle que constituée)

- **PALANTIR_UX_RECONNAISSANCE** (agent principal) : campagnes de captures, faits DOM, tokens mesurés, consolidation VLM, manifests, coordination et intégration.
- **PALANTIR_INFORMATION_ARCHITECTURE** (sous-agent 90-A) : sitemap complet, inventaire enrichi, architecture de navigation, parcours utilisateurs, UX documentaire.
- **PALANTIR_VISUAL_SYSTEMS** (sous-agent 90-B) : couleur, typographie, layout/géométrie, système visuel maître, média, motion, responsive.
- **PALANTIR_INTERACTION_RESEARCH** (sous-agent 90-C) : catalogue de 32 interactions, 18 composants récurrents, graphe de références + matrice de priorisation.

## 4 — Les 20 livrables (tous existants, vérifiés)

| # | Livrable | Emplacement |
|---|---|---|
| 1 | PALANTIR-COMPLETE-SITEMAP.md | research/palantir/sitemap/ |
| 2 | PALANTIR-PAGE-INVENTORY.csv (624 URLs) | research/palantir/inventory/ |
| 3 | PALANTIR-SCREENSHOT-MANIFEST.csv (96 entrées) | research/palantir/manifests/ |
| 4 | PALANTIR-NAVIGATION-ARCHITECTURE.md | research/palantir/navigation/ |
| 5 | PALANTIR-VISUAL-SYSTEM.md | research/palantir/analysis/ |
| 6 | PALANTIR-TYPOGRAPHY-ANALYSIS.md | research/palantir/typography/ |
| 7 | PALANTIR-COLOR-ANALYSIS.md | research/palantir/color/ |
| 8 | PALANTIR-LAYOUT-GEOMETRY.md | research/palantir/architecture/ |
| 9 | PALANTIR-INTERACTION-CATALOG.md (32 interactions) | research/palantir/components/ |
| 10 | PALANTIR-COMPONENT-CATALOG.md (18 composants) | research/palantir/components/ |
| 11 | PALANTIR-MOTION-SPECIFICATION.md | research/palantir/motion/ |
| 12 | PALANTIR-MEDIA-ANALYSIS.md | research/palantir/media/ |
| 13 | PALANTIR-RESPONSIVE-SYSTEM.md | research/palantir/architecture/ |
| 14 | PALANTIR-DOCUMENTATION-UX.md | research/palantir/documentation/ |
| 15 | PALANTIR-USER-JOURNEYS.md (7 parcours) | research/palantir/architecture/ |
| 16 | PALANTIR-REFERENCE-GRAPH.md | research/palantir/analysis/ |
| 17 | HARCH-DESIGN-TRANSLATION-MATRIX.md (24 patterns priorisés) | research/palantir/analysis/ |
| 18 | HARCH-NEW-INFORMATION-ARCHITECTURE.md | research/palantir/architecture/ |
| 19 | HARCH-ART-DIRECTION-PROPOSAL.md | research/palantir/analysis/ |
| 20 | CHANTIER-90-FINAL-REPORT.md (ce document) | docs/CHANTIER-90/ |

**Plus** : contact sheet navigable (sitemap/CONTACT-SHEET.html), dashboard de couverture réel (manifests/COVERAGE-DASHBOARD.html), planches comparatives Palantir↔Harch (analysis/VISUAL-COMPARISON-BOARDS.html), synthèse VLM (analysis/VLM-SYNTHESE.md + vlm_all.json), tokens mesurés bruts (analysis/measured_tokens.jsonl), faits DOM bruts (manifests/dom_facts.jsonl), sitemap source (sitemap/sitemap.xml).

## 5 — Les 10 découvertes majeures (preuves en main)

1. **Header minimal à 3 contrôles** : logo + Get Started + Show Search + Show Navigation ; la barre de menu disparaît au repos [DOM, PS-001].
2. **La navigation globale est un overlay plein écran** à 3 colonnes, ouvert par clic, aria-expanded prouvé [PS-060, INT-001/CMP-02].
3. **Le footer est la vraie carte du site** : ~71 liens en 4 colonnes + sélecteur de pays [PS-059, DOM].
4. **/search est une page dédiée** (navigation réelle, résultats en direct) [PS-064/066, testé].
5. **Bichromie invariante mesurée 38/38 pages** : #FFFFFF/#1E2124, contraste calculé 16.18:1 (AAA) ; zéro accent dans l'UI [MES].
6. **Deux fontes de marque mesurées** (No.1 texte 16–46px, No.2 display 100px ls −2 % et micro-capitales 10px) ; **graisse 400 jusqu'au 100px** [MES].
7. **Le filet 1px est le seul séparateur** ; les index sont des lignes éditoriales pleine largeur, pas des cartes [OBS].
8. **Trois classes de profondeur documentaire mesurées** : hubs ≤ 3 écrans, standard 4–6, narratives 9–11 (aip : 15 677px) [MES docH].
9. **Documentation = sous-système autonome hors sitemap** : 3 volets, TOC droite active, « Copy Markdown », ⌘K affichée, 4 langues, 7 thèmes [DOM, PS-052–056].
10. **Défauts réels constatés chez la référence** : bouton carrousel « Next » intercepté par une image (PS-057) ; dropdown thème docs non ouvrable en 2 tentatives (PS-054/055) — la référence n'est pas parfaite, et ses fragilités orientent nos choix (carrousel écarté de la proposition Harch).

## 6 — La proposition Harch qui en découle (synthèse)

- **Matrice de traduction** : 24 patterns priorisés P1→P4, chacun ancré sur preuve + adaptation originale avec contenu réel Harch (modules M1–M5, 9 industries, 10 services, 31 capacités, glossaire 173, registre /proof).
- **Nouvelle IA** : header 3 contrôles, overlay « The Chain », footer-carte, /search dédié, /advisories, /learn en hub docs 2 onglets (Understand/Build), pages modules narratives.
- **Direction artistique** : discipline « 2 encres + 1 accent (acid réservé) », pairing 2 fontes open-source (échelle display 100px ls −2 % → micro-caps 10px +8 %), index à filets, 3 classes de profondeur, motion sobre, docs 3 volets + Copy spec. **Le différenciateur exclusif Harch : le registre d'empreintes /proof exposé en vedette** (ce que Palantir n'a pas).

## 7 — Limites honnêtement déclarées

- **Couverture** : 38/624 URLs capturées individuellement (échantillon représentatif des 21 familles — méthodologie déclarée dans le sitemap et le dashboard) ; partnerships (29) et events (11) non capturés ; /docs non crawlé en profondeur (hors sitemap, exploration d'entrée uniquement).
- **Motion** : captures statiques → aucun timing/easing mesurable ; toutes les valeurs temporelles de la proposition Harch sont des **propositions étiquetées**, pas des mesures Palantir.
- **Interactions non reproduites** : « Next » carrousel (interception), dropdown thèmes docs (2 tentatives échouées) — consignées dans le manifest.
- **Tablet** : 10 captures sans analyse VLM dédiée ; responsive 768 = inférences étiquetées.
- **Hex VLM** : estimations visuelles (± nuance) ; seuls les tokens computed styles sont mesurés.

## 8 — Gate de décision et phase suivante

La gate finale du Chantier 90 est atteinte : la bibliothèque de référence est inspectable (captures + manifest + dashboard), le raisonnement est traçable (24 patterns preuves en main), et la direction Harch est spécifiée sans toucher la production.

**Phase d'implémentation proposée (Chantier 91 — séparé, à scoper avec le fondateur)**, séquence P1 d'abord : (1) chrome global + footer-carte + bandeau advisory ; (2) index à filets + pages modules M1–M5 ; (3) /learn en 3 volets + Copy spec ; (4) /search. Validation à chaque mur par boucle VLM (protocole 87/88) EN+FR, contrastes mesurés, batteries e2e existantes.

Décisions fondateur attendues : pairing typographique (2 candidats), page campagne « countdown », création de /letters/, périmètre exact du 91.
