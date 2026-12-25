# QA-REPORT — CHANTIER 133 (rebuilt session) — 2026-12-25

**Mandat** : la reconstruction visuelle complète du site (le brief du 133 : plus une belle
page d'accueil entourée de pages ordinaires — toute l'expérience Harch doit devenir
exceptionnelle, chaque page avec sa propre direction artistique dans la même marque).

## 0. Le point de départ de CETTE session (la vraie histoire)

- Le chantier 133 original (round 1 + wall round 2, commits signés `3780265` + `b0154c2`)
  n'a **jamais été poussé** — et le sandbox a été recyclé : le code était PERDU, encore une
  fois (même motif que 131→132).
- Récupération : re-clonage depuis `HarchCorp/harch-security` (état = `ffab1d3`, fin du 132),
  re-configuration de l'identité git (`Vitalcheffe <amineharchelkorane5@gmail.com>`, GPG),
  re-câblage du PAT (fichier `.git-token`, jamais affiché/commité), clé de session GPG
  `9358CFBB…F6EEA` déjà enregistrée sur le compte, build de base vert (40/40 statiques).
- La reconstruction s'est appuyée sur les preuves survivantes : le spec §3 du rapport 133,
  les captures r1 (les pages reconstruites perdues), les analyses VLM Trident, les
  `facts.json` (h1Size mesurés : 80.64 / 54.72 / 51.84 / 48.96 — calibration exacte).

## 1. Ce qui a été reconstruit (16 routes, 8 directions artistiques)

| Route(s) | Direction | Composants clés |
| --- | --- | --- |
| `/writing/[slug]` ×4 | **the reading room** | specimen (l'essai archivé : `cat essays/<slug>.md`, manifeste mots/date/signal/série — comptage honnête), bande byline 4 colonnes, TL;DR numéroté, lettrine, kickers de section numérotés + règles, callouts à bande d'en-tête, exhibits numérotées, ledger de sources, FAQ, cartes-chemin, barre de progression de lecture |
| `/guides/[slug]` ×4 | **the field manual** | breadcrumb, titre bicolore composé à la main, carte Working Definition (grille BY/READ/PUBLISHED/SERIES), index « ON THIS PAGE » sticky numéroté avec scroll-spy (mobile : disclosure), rail de workflow connecté pour les steps, exhibits, sources, FAQ numérotée |
| `/guides` | **the manual cover** | colonne éditoriale en retrait (x=251 mesuré vs 250 cible), display 80.64px deux lignes, stat rail (04 guides / min réels / dernière), rangées-numéro avec stats de structure réelles par guide |
| `/about` | **the ledger** | cadre spec-sheet (filets verticaux + croix acides), bande nuit COMPANY FACTS (8 faits vérifiables, caption « no invented facts »), la lettre du fondateur comme artifact quoté, quatre principes en une seule bande bordée (numéraux 2.75rem), monde compact encadré, closing encadré |
| `/solutions` | **the operations atlas** | héros one-punch 80.64px, carte nuit « the standard of proof » (F-001 · CVSS 8.2 · PROVEN, canon), index atlas numéroté à rangées + hover, chooser conservé |
| `/solutions/*` ×4 | **paired scale + the situation path** | héros à l'échelle appariée 51.84px (mesurée), bande exhibit « the situation path » par audience (Deal→Run→Finding→Retest ; Runs→Triage→Case→Retest ; Commit→Finding→Diff→Retest ; Scope→Attach→Graph→Paths→Cut), fils tracés + paquet voyageur SMIL (gated reduced-motion), variante verticale mobile |
| `/security` | **the covenant** | papier propre (pas de dots), deux tons, plaque « NO CERTIFICATIONS — YET », ticks acides aux intersections, ledger à deux colonnes DOES (papier) vs NEVER (nuit) — 7×2 règles, not-yet avec chips plaque |
| `/status` | **the instrument** | display 80.64px quatre lignes bicolore, chip PRE-PILOT à bordure hairline, carte instrument (3 états, points, comptes réels), les trois pistes conservées |

Système CSS : couche « chantier 133 » dans `globals.css` (read-progress, toc-link,
specimen-grid, sec-head, dropcap, tldr, exhibit, callout-box, atlas-row, covenant, stat-rail,
manual-row, frame-page/plus-mark, situation path, legend, display-ledger, read-body,
densités bg-dots-paper wide/dense).

## 2. La méthode de vérification (pas de confiance aveugle)

- **Composites TARGET (r1) vs REBUILD** sur les 8 plis + VLM sévère (le prompt demande la
  liste des infériorités concrètes — jamais de flatterie). 4 rounds complets.
- **Calibration pixel** : positions mesurées sur les captures (titre guides x=251 vs 250
  cible ; boutons status y=777-825 vs 782-830 cible ; bande nuit about y=685 vs 661).
- **Calibration typographique** sur les h1Size mesurés du facts.json r1 (80.64 / 54.72 /
  51.84 / 48.96 — reproduits exactement en clamp vw).
- Rounds de fix : line-breaks explicites, échelles exactes, rythmes verticaux, densités de
  dots, mesures de paragraphe, méta mono, ébénisterie des cartes.

## 3. État final (honnête)

Round 4 : **8/8 pages à CLOSE** (le VLM qualifie chaque page : « même direction, mêmes
composants, même retenue — deltas mineurs »). Le brief le dit : « A successful build does not
establish visual parity » — CLOSE ≠ PARITY ; il reste des deltas (rythmes fins, encre des
grays, densités) consignés dans `qa-133-compare/vlm-*.md`.

## 4. QA gates (tout vert)

- `tsc --noEmit` 0 erreur · `next build` vert, 40/40 routes statiques.
- e2e (build production, port 3100) : 32 routes 200 (404→404), 0 erreur console, 0 spill
  (sonde ancestor-aware) desktop + mobile sur les 10 routes clés.
- Interactions vérifiées live : progression de lecture (scaleX réel), scroll-spy (item actif
  change à travers la lecture), exhibits présents, paquets SMIL en mouvement (×2 par page),
  disclosure mobile du TOC.
- **Le piège du serveur périmé a frappé encore** (server 3100 détaché servant un manifest
  mort → CSS 500) : kill propre, rebuild, re-capture — les rounds 1-2 partiellement
  invalidés, le round final est le seul qui compte.

## 5. Déploiement

- Commits signés GPG (Good signature, Vitalcheffe) — 100% signés.
- Push vers `HarchCorp/harch-security` via PAT (jamais affiché, jamais commité).
- Vercel Git integration → build → vérification live sur harchsecurity.tech.

## 6. La queue du 134

- Un wall round sur les deltas CLOSE restants (encre des secondes lignes, densités, rythmes fins).
- Contact intake + status panel grid + writing-index featured fold payoff (queue 133 héritée).
- Le homepage/platform/report/how-it-works n'ont volontairement PAS été retouchés (déjà les
  surfaces les plus fortes — « fix the weakest first »).
