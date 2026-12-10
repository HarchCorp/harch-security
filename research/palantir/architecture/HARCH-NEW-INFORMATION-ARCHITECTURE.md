# HARCH-NEW-INFORMATION-ARCHITECTURE — Nouvelle architecture d'information de harchsecurity.tech

> Chantier 90 · WALL 4. L'architecture ci-dessous transpose la **logique** du système Palantir observé (nav cachée + footer-sitemap + hub-and-spoke + docs autonomes + recherche dédiée — cf. `navigation/PALANTIR-NAVIGATION-ARCHITECTURE.md`, `sitemap/PALANTIR-COMPLETE-SITEMAP.md`) avec les contenus, produits et terminologie **Harch réels, vérifiés dans le dépôt** (site_data_*.py, build_modules.py, f88). Rien n'est inventé : ce qui manque est marqué « à créer ».

## 1 — Principes structurants dérivés de la reconnaissance

1. **Le contenu au-dessus de la ligne de flottaison** (header 3 contrôles — PS-001) : le chrome disparaît, la promesse commence immédiatement.
2. **La navigation globale est un moment éditorial** (overlay plein écran — PS-060) : le menu raconte la chaîne de transformation, il n'énumère pas des rubriques.
3. **Le footer est la carte réelle du site** (~71 liens, 4 colonnes — PS-059) : la nav de rattrapage est exhaustive et vérifiée.
4. **Hub-and-spoke généralisé** : chaque famille a son hub avec nav locale propre ; le seul système global est overlay + footer.
5. **La recherche est une destination** (/search dédié — PS-064) et non un gadget.
6. **La documentation est un sous-système autonome** avec son registre UI propre (3 volets, TOC, ⌘K — PS-052–056).
7. **Un canal « push » unique** (bandeau détachable — observable sur toutes les pages) réservé à ce qui compte vraiment.

## 2 — Carte cible de harchsecurity.tech (EN/FR en subtrees /en/, /fr/)

### Chrome global (toutes pages)
- **Header repos** : lockup Harch · « Get started » (solid) · « Search » · « Menu » (aria-expanded). Topbar actuelle (incident 24/7) migre dans le bandeau.
- **Bandeau détachable** : « Advisory » — prochaine échéance réglementaire (NIST/CNSA) + lien /advisories/. Fermable, mémorisé.
- **Footer carte complète** : 6 colonnes — Platform (M1–M5 + API & Integrations) · Solutions (8) · Industries (9) · Services (10) · Learn (PQC knowledge center 12 sous-pages + Glossaire 173 + Méthode) · Company (About, Proof, Pricing, Contact, Advisories, Careers à créer) + switch EN/FR + mentions.

### Arborescence cible

```
/                                Accueil (narrative 9-11 écrans : la chaîne)
/advisories/                     Hub advisories PQC (NIST/CVE/échéances)      [à créer — P2]
/search/                         Recherche dédiée (glossaire+modules+standards) [à créer — P2]
/protect-the-countdown/          Page campagne manifeste (thèse 2030/2035)      [optionnelle — P3]

/platform/                       Hub plateforme — index à filets des modules
/platform/m1-cbom-explorer/      Page module narrative (métrique réelle /proof)
/platform/m2-path-walker/
/platform/m3-approval-flow/
/platform/m4-migration-sequencer/
/platform/m5-live-tls-scanner/   (= /pqc-scan/ actuel, outil live conservé)
/platform/api-integrations/       API & Integrations (docs orientées build)

/solutions/                      Hub (8 solutions, mécanisme 3 actes conservé)
/solutions/{slug}/               (existant, à relooker en index à filets)

/industries/                     Hub index à filets (9 industries)
/industries/{slug}/              Chaîne de menace 5 étapes + exigences (f88 conservé)

/services/                       Hub index à filets (10 services)
/services/{slug}/                Canvas service stepper (f88 conservé)

/method/                         Méthode 5 phases (existant)
/proof/                          Registre d'empreintes (existant — le différenciateur)

/learn/                          HUB DOCS 2 onglets : Understand | Build        [restructuré — P1]
  ├─ /learn/pqc/                 PQC knowledge center 12 sous-pages (3 volets)
  ├─ /learn/glossary/            Glossaire 173 termes (recherche instantanée)
  ├─ /learn/standards/           Fiches NIST FIPS 203/204/205, CNSA 2.0
  └─ /learn/api/                 Référence API & spécifications CBOM         [à consolider]

/blog/                           Hub éditorial (8 articles instrumentés 88)
/letters/                        Lettres du fondateur (EN/FR)                 [à créer — P3]
/resources/                      Ressources (existant)
/company/about/                  About + timeline chantiers (existant)
/contact/                        Wizard 3 étapes (88, conservé)
/pricing/                        Pricing published-fee (existant)
```

**Parents/nav_entry** : chaque page hub est point d'entrée overlay « Menu » ; les pages détail sont enfants de leur hub ; le footer double toutes les entrées.

### L'overlay « Menu » (spécification)

| Colonne | Contenu |
|---|---|
| Main (items échelle display) | Platform · Solutions · Industries · Services · Learn · Company |
| Sous-items révélés | Platform ↳ M1 CBOM Explorer, M2 Path Walker, M3 Approval Flow, M4 Migration Sequencer, M5 Live TLS Scanner, API & Integrations |
| Vedette (preuve vivante) | Dernier artefact du registre /proof (sha256 tronqué + compteur de modules publiés) + advisory courante |
| Quick links | Method · Proof · Pricing · Glossary · Advisories · Contact · About |

Mobile : même contenu en drawer plein écran + barre flottante bas d'écran (« Get started » + « Scan »).

## 3 — Parcours utilisateurs cible (tracés sur l'architecture réelle)

| Parcours | Chemin cible | Point d'entrée actuel → cible |
|---|---|---|
| Décideur pressé | Home → Industries/{secteur} → Solutions → Wizard contact | idem (chaînes f88 conservées) |
| Ingénieur curieux | Home → M5 scanner (outil gratuit) → /learn/pqc → API | /pqc-scan → /learn/m5 → /learn/api |
| Dirigeant soumis à échéance | Bandeau advisory → /advisories/ → M1 CBOM Explorer → demo | nouveau |
| Apprenant PQC | Footer Glossaire → /learn/glossary/{terme} → articles 88 | glossary existant |
| Candidat/ partenaire | Footer Company → About timeline → Contact (topic pré-rempli) | topic pré-rempli 88 conservé |
| Recherche directe | « Search » → /search?q= → résultats groupés | nouveau |

## 4 — Différences assumées avec Palantir (par choix)

1. **2 langues** (EN/FR subtrees existants) et non des miroirs jp/uk complets : le besoin Harch est EN/FR natif — le switcher reste de première classe.
2. **Pas de carrousel Featured News** : Palantir a lui-même un défaut d'interception (PS-057) ; la vedette Harch est une **preuve vivante** (registre /proof), pas une actualité.
3. **Pas de 7 thèmes docs** : dark/paper + contraste élevé — 3 maximum.
4. **Un accent acide réservé** aux actions-outils et verdicts (B1 de la matrice) : Harch n'est pas bichrome blanc/noir ; sa discipline chromatique est ink/paper + un seul accent, mesurée sur le même standard de contraste (≥ 12:1 corps, AAA sur titres).
5. **Le registre /proof reste le cœur différenciant** : Palantir n'a rien d'équivalent publiquement ; Harch l'expose en vedette partout (overlay, footer, pages modules).

## 5 — Ce qui existe déjà et n'est PAS à refaire (vérifié dans le dépôt)

- Moteur de build multi-pages EN/FR + i18n subtrees + thème dark/light + tokens (main.css).
- Mécanismes f88 : solutions 3 actes + wizard, chaînes de menace sectorielles, canvas services, lecture instrumentée d'articles, datasheet 31 capacités, carte territoire 12 sous-pages, timeline, contact 3 étapes, conversion qualifiée par topic.
- Outils : /pqc-scan (M5), registre /proof, glossaire, viz87/viz88.

## 6 — Ce qui manque (à construire — phase suivante, séparément)

- Template header 3 contrôles + overlay Menu (A1/A2, P1) · footer recalibré carte (A4) · bandeau advisory + hub /advisories (A5, P1/P2) · /search (A3, P2) · pages modules M1–M5 en narrative C1 (P1) · layout docs 3 volets sur /learn/** (D1, P1) · index à filets sur les hubs (B4, P1) · pairing 2 fontes (B2, P1).

## 7 — Statut de la proposition

Cette architecture est une **proposition fondée sur preuves**, soumise à la décision du fondateur (gate finale du Chantier 90). L'implémentation est un phase séparée, scoping : cf. `HARCH-ART-DIRECTION-PROPOSAL.md` pour la direction visuelle et `CHANTIER-90-FINAL-REPORT.md` pour le plan d'exécution.
