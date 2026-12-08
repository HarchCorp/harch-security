# AUDIT-83 — Audit du site existant (preuves, avant toute décision)

> Chantier 83, 2026-12-09. Méthode protocole v22 : mesurer avant de changer.
> Preuves : 15 captures (`qa/chantier83/audit/`, 1920×1040 desktop + 375×812
> mobile, serveur local sur build 330 pages) + 3 analyses VLM structurées +
> vérification DOM programmatique (`dom_facts.json`, `scripts/capture_83.py` et
> `scripts/verifie_dom_83.py` côté my-project). Aucune décision « à l'œil ».

## 1. État constaté (faits DOM/CSS mesurés)

| Fait | Valeur mesurée | Source |
|---|---|---|
| Système en production | v23 « Harmattan » (replication harmattan.ai) + v24 « Direction » partiellement appliqué depuis 69 (échelle typo 9 rôles, nav 5+1 entrées, méta mono) | docs v23/v24 + DOM |
| Palette :root | ink `#0c0c0c`, band `#1d1c1a`, band-2 `#26231e`, paper `#eee9e5`, paper-2 `#e4ded4`, sand `#dbd6c9`, taupe `#baae9b`, taupe-deep `#a2957f`, olive `#71865d`, acid `#fcff55`, error ; + textes d/l 3 niveaux, hairlines, accent | main.css :root (37 tokens) |
| Typographie | Figtree (titres/corps) + IBM Plex Mono (labels/valeurs) confirmés chargés ; 9 rôles v24 (Display 64/68 … Data mono 14/20) | DOM computed styles + v24 §2 |
| Grille / conteneur | conteneur 82 rem, 12 colonnes, lecture 68ch | tokens :root + v24 §3 |
| Breakpoints actuels | 500 / 760 / 900 / 1049 / 1050 / 1250 / 1500 px (7 media queries) | main.css |
| Mouvement actuel | 93 déclarations `transition`, 14 `@keyframes` (heroLine, caretBlink, searchIn, diagIn, hlUp, secIn, pulseDot, auroraDrift1-4, orbSpin, sigFaint, sigBreath) ; navbar hide-on-scroll 420 ms ; boutons .3s cubic-bezier(.37,0,.63,1) ; nav .5s cubic-bezier(.65,0,.35,1) | main.css + v23 §1.3 |
| Navigation top | 6 entrées : Post-Quantum (mega), Platform (simple), Products (mega), Solutions (mega), Services (mega), Resources (mega) | DOM nav_top |
| Footer | 7 colonnes, 27 liens, email visible, mentions légales présentes | DOM footer_cols |
| Home | H1 « POST-QUANTUM SECURITY ENGINEERED » 3 lignes ; 14 sections (vision → join) ; hero CTAs « Scan one endpoint free » + « PQC assessment — published fees » ; widget blog flottant ; terminal démo scan | DOM + captures 01/02 |
| Offre | /pqc-assessment : hero CTAs « Scan one endpoint free » (→ scanner gratuit) + « Book the Baseline tier » (→ contact?topic=audit) ; tiers .tier-card | DOM assess_hero_anchor |
| Scanner | /pqc-scan : formulaire SOUS le hero (top ≈ 1312 px) ; CTA hero « Learn more » en premier | DOM scan_form_pos/scan_hero_ctas |
| Mobile | overflow 0 px à 375 ; drawer avec 6 entrées + CTA plein largeur | capture m1/m2 + mesure |

## 2. Verdicts VLM (analyses structurées — /tmp/vlm83_*.json, retranscrits)

### 2.1 Home (01/02/03) — points confirmés
1. Ordre de lecture hero correct (H1 → sous-titre mono → CTA) MAIS le CTA
   principal blanc concurrence le terminal démo : 3 blocs clairs sur fond
   chargé, œil partagé.
2. 4 zones concurrentes dans le hero (titre, 2 CTA, terminal, popup blog
   bas-droit qui chevauche le terminal) — perception « banner ad » + risque
   de clic erroné.
3. Duo sépia désert + mono + jaune **reconnaissable, pas générique**
   (« pas générique type dark-blue cybersecurity ») — le motif flèche ↘
   (logo, titre, CTA, terminal) crée un vrai fil identitaire.
4. Transition dark→beige (vision)→dark sans raccord — effet « 3 sites
   différents ».
5. Footer : bandeau GET IN TOUCH au-dessus ; **capture partielle** — le vrai
   footer a 7 colonnes/27 liens/email/légal (DOM) → l'observation VLM
   « footer sans colonnes » est un **artefact de cadrage, réfuté par DOM**.

### 2.2 Hubs (11/05/06) — points confirmés
6. Anti-catalogue : les 3 hubs ont des structures DISTINCTES (menu-reveal /
   panneau+stepper / hero-CTA) — le risque n'est PAS la grille interchangeable
   mais l'**asymétrie de densité** (Services riche, Crypto quasi vide).
7. Hub Products : le viewport est dominé par le bandeau STATUS — le mega porte
   toute l'info ; duplication mega / raccourcis au-dessus du H1.
8. Incohérence d'entrée : « Cryptographic Intelligence » attaché à l'onglet
   Post-Quantum MAIS référencé depuis le mega Products avec flèche externe —
   deux sémantiques.
9. Double flèche ↗↘ indiscernable ; chevron d'onglet sans affordance claire.
10. Distinction Platform / Products / Solutions implicite pour un visiteur neuf.

### 2.3 Offre + mobile (07/08/09/m2) — points confirmés
11. L'offre payante : le CTA hero « Scan one endpoint free » part vers le
    scanner GRATUIT — le tunnel payant n'a pas de CTA primaire dans le hero
    (« Book the Baseline tier » existe mais second) ; pas d'ancre vers les tiers.
12. Scanner : label « FREE SCAN — NO SIGNUP » excellent levier ; MAIS le
    formulaire est sous le viewport hero (≈ 1312 px) et « Learn more » est
    visuellement primaire — inverser la hiérarchie attendue.
13. Style guide : design system documenté et exécutable (tokens sémantiques
    nommés, WCAG AA automatisé) — « maturité rare, à préserver comme contrat
    visuel ».
14. Mobile drawer : structure et tap targets corrects ; ~60 % vide sous les
    CTA ; labels sans sous-indices (ambiguïté Products/Solutions/Services) ;
    fermeture non visible sur la capture.

### 2.4 Réfutations / nuances (discipline capture ≠ fait)
- « Footer sans colonnes ni email » → **réfuté** par DOM (7 colonnes, 27
  liens, email visible) — artefact de cadrage, capture prise au-dessus du
  footer complet.
- « Pas de CTA hero » (backlog historique) → **obsolète** : 2 CTA existent
  (DOM) ; le problème actuel est la HIÉRARCHIE (point 1), pas la présence.
- « Badge REPRESENTATIVE·DEMONSTRATION = signal vaporware » → à traiter comme
  un problème de VOCABULAIRE (« demo interactive » / « recorded run »), pas
  de preuve : la page scanner est RÉELLE et LIVE.

## 3. Décisions sur preuves (garder / corriger / évoluer)

### 3.1 GARDER (identité — pas de remplacement arbitraire)
1. **Palette désert + discipline acide** (acid réservé CTA conversion unique /
   carrés actifs / tags) — distinctive, mesurée, cohérente avec les
   interdits v24.
2. **Figtree + IBM Plex Mono** et l'échelle 9 rôles v24 (déjà appliquée).
3. **Split button ↘** (label + carré d'icône) — signature identitaire
   réutilisée (logo, titres, CTA, terminal).
4. **Navbar translucide flottante** (hide-on-scroll 420 ms) + mega à onglets.
5. **Terminal de scan dans le hero home** — la meilleure preuve produit du
   site (réel, honnête, différenciant).
6. **Bandeaux d'honnêteté** (STATUS in development / défensif / no client
   track record) — à considérer comme COMPOSANTS de design de première
   classe, pas des cautères.
7. **Footer 7 colonnes + barre mono** — structure saine.
8. **Overflow mobile 0 px** — mur à préserver tel quel.

### 3.2 CORRIGER (déficits UX démontrés)
1. Hiérarchie hero home : CTA principal doit dominer (poids acide UNIQUE
   par écran — remettre la discipline v24 « 1 acid/écran » au centre).
2. Widget blog flottant : chevauche le terminal → repositionner / regrouper.
3. Offre payante : CTA primaire dans le hero = voir les tiers / book
   (le scan gratuit devient CTA secondaire sur cette page-là, uniquement).
4. Scanner : remonter le formulaire dans le hero (input + bouton), « Scan »
   primaire et « Learn more » secondaire — le tunnel commence au viewport 1.
5. Raccord dark→beige : bande de transition partagée (hairline + numéro de
   section), pas de collision frontale.
6. Mega : affordances (chevron ▾), suppression de la duplication
   raccourcis/mega sur Products, une seule sémantique de flèche par entrée.
7. Drawer mobile : sous-indices par entrée, fermeture visible, densification
   (liens secondaires : langue, contact, scan).
8. Hub Products : index A–Z sous le hero (le mega seul ne fait pas une page).

### 3.3 ÉVOLUER (chantiers 83→84, direction v25)
1. Unifier le point d'entrée « Cryptographic Intelligence » (Post-Quantum
   = l'entrée canonique ; Products n'exporte plus qu'un lien nommé
   « branche spécialisée », même destination).
2. Documenter les rôles des 6 entrées (une ligne par onglet dans le mega).
3. Système de mouvement formalisé (tokens durées/easings, 14 keyframes
   curés, reduced-motion) — cf. v25-motion.md.
4. Modules interactifs ancrés données réelles 77–81 — cf. v25-modules.md.
5. Typo hero mono : le sous-titre hero passe en sans-serif scannable ;
   le mono reste pour labels/valeurs/terminal.

## 4. État de sortie

L'audit est clos : le site existant n'est ni remplacé ni disqualifié —
l'identité v23/v24 est **confirmée comme base v25** avec 8 corrections
démontrées et 5 évolutions structurantes. Les livrables de conception
(v25) suivent.
