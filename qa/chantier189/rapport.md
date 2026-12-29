# Chantier 189 — les quatre pages au niveau de la référence

29 déc. 2026 · précédé du scan A→Z (Excel : Méthode / Scan Trident / Scan Harch / Mapping 1-1 / Spécif. animations / Plan).

## Ce qui a été fait

Quatre pages reconstruites dans la grammaire de la référence, la voix de Harch, et la
partition motion existante (score.ts) — la mécanique copiée, jamais le texte :

- **/products** (189-a) — le Tour scroll-spy monté avec les 4 ways + mocks du kit
  (ScanReport, FindingDetail, PrReview, CloudGraph) ; le manifesto display ;
  la grille de 10 surfaces de livraison marquées « planned » ; FAQ 3→6.
- **/products/pentest** (189-b) — la pile de 8 pages de rapport au hero
  (ReportStack : entrée 70ms/couche, flottement 6s ±3px IO-gated, hover) ;
  le showcase scroll-chorégraphié (rail 01–08, légendes stagger 0.15s+i×40ms,
  barres de sévérité scale 0.7s/0.2s, dossier vertical sous lg) ; livrables ×6 ;
  méthodologie ×5 (NIST/OWASP/CIS — références publiques) ; la comparaison
  one-time vs continuous ; FAQ 4→8. ReportShell inchangé, opérable, en dessous.
- **/defend** (189-c) — la console Defend (DefendConsole) : toolbar + posture
  Monitor/Defend 400ms, popover 5 défenses, KPI cliquables (le rouge filtre),
  cour pixel-yard (rAF dt≤0.05, traînées 9 frames, 240 ticks pré-seedés, IO),
  rail decoy 6 niveaux, scrubber 24h cliquer/glisser + retour « live », table
  de 11 sessions dont les compteurs des chips sont CALCULÉS depuis les
  données ; bande lab nuit ×6 stats (CountUp) captionnée « illustrative » ;
  wizard→2 cartes (deploy + posture) ; cross-sell 4 ways ; FAQ 4→6.
- **/government** (189-d) — le mur Greek-key en canvas (PixelWall : bande
  pleine, une porte 7 cellules, révélation 8 pas/680ms, voies ouvertes dessus/
  dessous, cône de gouttière 170px, file une-par-une, éventail après la porte,
  RO + IO + reduced-motion statique) ; 4 cartes contrôles NIST (CA-8/RA-5/
  SA-11/SI-2, « evidence only ») ; GovModes — le diagramme 4 modes avec
  paquet animé 1.6s linéaire ×3, le dernier bouton (« Block address ») étant
  l'argument de la page rendu cliquable ; FAQ 4→5 ; bloc sources <details>
  (GAO, Hack the Army, Boingo, Cloudflare CGNAT, NIST SC-26 — cités nom +
  domaine, aucun lien profond inventé).

## QA

- tsc 0 erreur · build OK, tout statique
- 4 routes 200 · 0 erreur console · 0 px de débordement à 390px
- VLM : products CLEAN, console PASS ; pile hero vérifiée au DOM (77px de
  clair avec la colonne texte) ; mur vérifié pixel par pixel (bande, porte,
  jambages, cône, file) après deux itérations de géométrie
- prefers-reduced-motion : chaque animation a son fallback écrit

## Dette laissée

Aucune nouvelle. Le scrubber ne rejoue pas encore le canvas (la ligne de
replay dit l'heure ; la cour rejoue en direct seulement) — noté pour le
chantier 190 si la page gagne une vue replay dédiée.
