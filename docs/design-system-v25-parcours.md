# Design system v25 « Parcours » — le site experience system (chantier 83)

> Décembre 2026. v25 = **v23 Harmattan + v24 Direction, consolidés et étendus au
> parcours complet** (navigation, pages, motion, modules, responsive) sur
> preuves de l'AUDIT-83. v25 est la **cible du chantier 84** ; v23 reste en
> production jusqu'à livraison. Sources : audit 83 (captures + VLM + DOM),
> `docs/design-system-v23-harmattan.md`, `docs/design-system-v24-direction.md`.
> Fichiers exécutables compagnons : `docs/design/v25-tokens.css`,
> `v25-tokens.json`, `v25-pages.json`, `v25-motion.md`, `v25-modules.md`.

## 0. Positionnement artistique (décision, sur preuve)

**« Signal du désert »** : la profondeur d'un terminal, la lumière d'un désert.
Une identité de cybersécurité qui n'emprunte RIEN au registre générique du
secteur (pas de dark-blue, pas de gradients néon, pas de boucliers). Les
faits sont la matière première visuelle : empreintes SHA-256, verdicts NIST,
états confirmed/potential, bandes d'honnêteté. Le site doit se lire comme
**un instrument de mesure, pas un catalogue**.

Interdits reconduits (v24 §1) : hexagones, motifs cryptographiques
abstraits, dégradés décoratifs, grilles de cartes uniformes, animations
d'ornement, acid sur fond clair, corps < 15 px.

## 1. Palette & discipline de couleur (GARDÉE, discipline resserrée)

| Rôle | Token | Valeur | Usage |
|---|---|---|---|
| Encre | `--ink` | `#0c0c0c` | fond principal dark |
| Surface +1 | `--band` | `#1d1c1a` | surfaces secondaires (terminal, cartes sombres) |
| Surface +2 | `--band-2` | `#26231e` | surfaces imbriquées, encadrés |
| Papier | `--paper` | `#eee9e5` | sections claires (vision, cta-band) |
| Papier 2 | `--paper-2` | `#e4ded4` | surfaces imbriquées claires |
| Sable | `--sand` | `#dbd6c9` | zébrage table, séparateurs clairs |
| Taupe | `--taupe` | `#baae9b` | outline secondaire, badges info |
| Taupe deep | `--taupe-deep` | `#a2957f` | texte tertiaire clair, icônes |
| Olive | `--olive` | `#71865d` | conforme / ok (états) |
| Acide | `--acid` | `#fcff55` | LA couleur de conversion — règles §4 |
| Error | `--error` | `#dd1413` | non conforme, quantum-vulnerable |
| Texte dark→light | `--txt-d/-2/-3`, `--txt-l/-2` | 3 niveaux par thème | hiérarchie texte |
| Hairlines | `--hairline` / `--hairline-l` | `#2b2925` / `#d8d1c4` | filets 1 px |

Scènes ambiantes (sahara/earth/sky/dusk/terra/night/void) : inchangées — la
couleur émotionnelle vit dans les médias plein cadre, jamais dans le chrome UI.
Thème clair `[data-theme="light"]` : remap sémantique uniquement (le mur
« jamais une page hybride » reste).

**Règle acide v25 (la seule couleur de marque) :** un composant acide est
toujours LA conversion de l'écran (CTA scan, CTA book, carré ■ actif, tag
blog). Deux acides visibles simultanément = bug (mur v24 reconduit). En thème
clair, l'action primaire s'inverse ink/paper.

## 2. Typographie (v24 entérinée, un ajout)

Échelle 9 rôles v24 inchangée : Display 64/68 700 (H1 home, unique), H1 44/50
700, H2 30/36 600, H3 20/28 600, H4 16/22 600, Corps 16/26 400 (jamais
< 15 px), Corps S 14/20, Méta mono 12/16 500 MAJ tracking .08em, Data mono
14/20. Mobile : H1 44→36, H2 30→24, corps 16 inchangé.

**Ajout v25 (correction audit §3.3.5) :** `Subhero` — 18/28 400 Figtree,
max 2 lignes, pour les sous-titres de hero (remplace le mono majuscules
illisible du hero home ; le mono reste aux labels, valeurs, terminal).

## 3. Grille, espacement, rayons

- Conteneur **82 rem**, 12 colonnes, gouttière 24 desktop / 16 mobile, marge
  1.5 rem. Lecture plafonnée **68ch**.
- Échelle fermée : **4, 8, 16, 24, 40, 64, 96, 120 px**. Section standard
  96/96 desktop, 64/64 mobile.
- Rayons : 4 px (petits), 8 px (panneaux/cartes). Boutons split .25 rem.
- Alignement : titres, corps et tables d'une colonne partagent la même
  origine X (mur v24).
- Raccord sombre→clair : bande de 24 px avec hairline + numéro de section
  mono — supprime la collision frontale constatée (audit §2.1.4).

## 4. Composants & états (v25 complète le v24)

- **Actions** — primaire acide (unique par écran ; theme clair → ink/paper),
  secondaire outline taupe, tertiaire lien souligné. Split button ↘ gardé
  comme signature ; sémantique unique par flèche : ↘ = action interne/ancrage,
  ↗ = hub séparé. Un composant n'affiche jamais les deux.
- **Champs** — label 14/600, aide 14, champ mono 14, états ok olive / error
  rouge en mono 13. Focus : outline 2 px taupe + offset 2 px (visible sur les
  deux thèmes).
- **Table data** — en-têtes mono 12 MAJ, valeurs mono 14, zébrage sand 4 %,
  hairline, défilement horizontal dans conteneur. Jamais d'écrasement.
- **Badges** — olive = conforme, error = non conforme, taupe = info, neutre
  = n/a. Les états des données 77–81 (confirmed / potential / inferred) ont
  leurs badges DÉDIÉS : confirmed = olive plein, potential = taupe pointillé,
  inferred = sable italique — jamais promus l'un en l'autre (mur 78 rendu
  visuel).
- **Bande d'honnêteté** — composant de première classe : band-2, filet
  gauche olive 3 px, méta mono 12, icône ■ olive. Statuts : in development /
  laboratory prototype / scoped engagement / defensive-only.
- **Terminal** — composant signature : band, mono 14, prompt olive,
  verdicts colorés (error = quantum-vulnerable), badge « recorded run ·
  demonstration » (vocabulaire corrigé : jamais « representative » seul).
- **Kicker ■** — carré plein 8–10 px + mono MAJ 12 tracking .08em avant
  chaque titre de section.
- **Navigation** (§5), **drawer** (§7), **footer** 7 colonnes + barre mono.

## 5. Navigation & architecture de l'information

### 5.1 Six entrées, six rôles explicites (affichés dans le mega)

| Entrée | Rôle (une ligne dans le mega) | Mega |
|---|---|---|
| **Post-Quantum** | « The specialized branch — knowledge center, standards, free scan » | oui : 12 pages connaissance + scan + offre |
| **Platform** | « Harch Transformation System — the 77–81 machine, told honestly » | non (page produit) |
| **Products** | « Seven security domains — in development, none in commercial operation » | oui : 7 domaines + A–Z |
| **Solutions** | « Eight scenario packages mapped to your situation » | oui : 8 + industries |
| **Services** | « Assess, transform, operate — the engagement method » | oui : 10 services |
| **Resources** | « Glossary, blog, documentation » | oui |

Règles issues de l'audit : (a) Post-Quantum = l'unique point d'entrée canonique
de la branche Cryptographic Intelligence ; le mega Products affiche « the
specialized branch ↗ » avec la même destination, jamais deux libellés pour
la même chose ; (b) suppression de la duplication raccourcis-hub/mega sur
Products ; (c) chevron ▾ sur tout onglet ouvrable, état ouvert = pilule
papier (garde v23) ; (d) mega footer : « All … (A–Z) » à gauche, une action
seule à droite (aujourd'hui double flèche indiscernable).

### 5.2 Parcours visiteurs (UX architecture)

Trois parcours types, servis par un seul tunnel de conversion :

1. **Curieux → preuve (30 s)** : hero home → Free TLS scan (no signup) →
   verdict réel. Conversion primaire du site = ACIDE.
2. **Responsable sécurité → évaluation (payante)** : scan → offre
   published-fee → tiers → Book (contact?topic=audit).
3. **Décideur / veille → autorité** : Post-Quantum knowledge center →
   standards/timeline → blog → offre.

Règles : chaque page porte exactement UNE action primaire (§4) ; toute page
de tunnel expose l'étape suivante au viewport 1 ; les chiffres d'inventaire
sont toujours DATÉS et SOURCÉS (méta mono), jamais promotionnels.

### 5.3 Sitemap v25 (conception — implémentation 84)

Inchangé en structure (330 pages, bilingue, déterministe) ; pages clés
retravaillées page par page dans `v25-pages.json`. Le hub Products gagne un
index A–Z ; /platform devient la vitrine des modules 77–81 (5.4).

## 6. Page architecture — 8 archétypes (extension des 4 templates v24)

| Archétype | Structure | Pages |
|---|---|---|
| Commercial (v24) | Hero 7/5 + preuve interactive + bande 3 chiffres datés + sections 1 promesse/1 preuve + CTA finale | home, offre |
| Technique (v24) | En-tête documentaire (kicker, méta mono datées, empreinte), sommaire sticky, 68ch, tables, encadré olive | pages connaissance PQC |
| Produit (v24) | 3 bénéfices mesurables mono, tableau specs, schéma SVG, déploiement 4 étapes — grille de cartes proscrite | /platform, domaines produits |
| Documentaire (v24) | Date en méta, 68ch centré, zéro CTA avant la fin | blog |
| **Hub (v25)** | Hero typé + index structuré (pas grille uniforme) + bande honnêteté | products/solutions/services/industries/resources |
| **Offre (v25)** | Hero prix/périmètre daté + tiers comparables (table data) + conversion ancree | /pqc-assessment, /pricing |
| **Outil (v25)** | Formulaire DANS le hero + méthode + charte défensive | /pqc-scan |
| **Contact (v25)** | Intake par topic + routes alternatives | /contact, /get-started |

Spécification page par page (fonction, identité, parcours, sections, CTA,
preuve) : **`v25-pages.json`** — 23 pages clés couvertes, les ~307 autres
héritent de l'archétype.

## 7. Responsive (v25 — consolidation)

- Breakpoints v25 : **500** (mobile), **760** (tablette), **1050** (seuil
  desktop), **1500** (large) ; 900/1250 supprimés au 84 (7 → 4, en deux
  vagues compatibles).
- Mobile : drawer §7.2 + barre d'action basse (v24 : conservée) ; tap
  targets ≥ 44 px (58 éléments < 44 px aujourd'hui — bug bloquant 84) ;
  overflow 0 px = mur reconduit.
- Tablet : grilles 2 colonnes, mega → drawer, héros 16:10 plein cadre.
- Desktop : 12 colonnes, mega complet, terminal hero home.
- Drawer mobile : entrées avec sous-indices (7 domaines, 8 solutions…),
  CTA (Get started + Contact) en bas, fermeture X visible, liens
  secondaires (langue, scan gratuit).

## 8. Accessibilité & performance (bornes du 84)

- Contrastes : matrice 143/143 maintenue (murs 60) ; tout nouveau composant
  entre au respect AA avant livraison.
- `prefers-reduced-motion` : toute animation décorative coupée, contenu
  visible (mur existant reconduit).
- Fontes : `@import` → `<link rel=preconnect>` + `<link>` (backlog connu —
  exécuté au 84, non-blockant conception).
- Images/vidéos : loops 18–45 KB existantes, poster fallback, lazy.

## 9. Ce que le 84 ne peut PAS faire (murs de garde)

1. Inventer un client, un résultat, un partenaire, un chiffre non sourcé.
2. Créer une seconde couleur de marque ou un gradient décoratif.
3. Mettre deux acides visibles sur un écran.
4. Simuler une donnée de plateforme — les modules ne lisent QUE les
   artefacts réels harch-tsf (v25-modules.md).
5. Casser la parité EN/FR ou le déterminisme du build (330 pages, 0 doublon).
6. Toucher api/scan.py (LIVE) sans repasser test_live_scan 11/11.
