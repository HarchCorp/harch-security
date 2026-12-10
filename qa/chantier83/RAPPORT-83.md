# RAPPORT-83 — Website Experience & Design System (clôture)

> Chantier 83 clôturé le 2026-12-09 (session 31). Conception uniquement —
> AUCUN fichier du site modifié (git : 0 modification sous site/, api/,
> scripts/). Le 84 implémente v25.

## 1. Ce qui a été exécuté

1. **Reprise après recyclage sandbox** — clones restaurés (harch-security
   `274c67a`, harch-tsf `8ca1c30` = clôture 82 distante Verified), build
   du site (334 pages) et serveur local.
2. **Audit sur preuves** (le mur fondateur « décider sur preuves ») :
   - 15 captures 1920×1040 + 375×812 (`qa/chantier83/audit/`) ;
   - 3 analyses VLM structurées archivées (`qa/chantier83/vlm/`) ;
   - vérification DOM programmatique (`dom_facts.json` : nav, footer, CTA,
     tokens :root, breakpoints, keyframes) ;
   - verdicts croisés VLM ↔ DOM : **1 artefact de cadrage réfuté** (footer
   « sans colonnes » — le vrai footer a 7 colonnes/27 liens/email), **1
   backlog obsolète clos** (« pas de CTA hero » — 2 CTA présents, le
   problème est la hiérarchie), **12 constats confirmés** (AUDIT-83 §2).
3. **Décisions garder/corriger/évoluer** sur preuves (AUDIT-83 §3) : 8
   éléments d'identité GARDÉS (palette désert, Figtree+Plex Mono, split
   ↘, navbar translucide, terminal scan, bandes honnêteté, footer 7 col,
   overflow 0), 8 corrections démontrées, 5 évolutions.
4. **v25 « Parcours » livré** — 7 fichiers :
   - `docs/design-system-v25-parcours.md` (master : position « Signal du
     désert », palette+discipline acide, typo 9 rôles + Subhero, grille,
     composants+états, navigation 6 rôles, 3 parcours, 8 archétypes,
     responsive 7→4 breakpoints, murs de garde) ;
   - `docs/design/v25-tokens.css` (81 tokens exécutables, drop-in 84) +
     `v25-tokens.json` (miroir machine) ;
   - `docs/design/v25-pages.json` (23 pages clés : fonction, identité,
     parcours, sections, CTA primaire, preuve — les ~307 autres héritent
     de l'archétype) ;
   - `docs/design/v25-motion.md` (tokens durées/easings, curation des 14
     keyframes, règles scroll, reduced-motion, bornes perf) ;
   - `docs/design/v25-modules.md` (M1 CBOM Explorer, M2 Dependency Path
     Walker, M3 Governed Approval Flow, M4 Migration Sequencer, M5 =
     le scanner LIVE comme modèle — contrat commun « données réelles
     harch-tsf uniquement ») ;
   - `docs/design/v25-modules-manifest.json` (empreintes sha256 des 4
     artefacts témoins à exporter au 84).

## 2. Validation exécutée (batterie sur le site NON TOUCHÉ)

- `build_v4.py` → exit 0 : 334 pages, index 332, sitemap 330 URLs.
- `bash scripts/test_build.sh` → OK : 334 pages, parité 166/166, 330 URLs
  0 doublon, 13/13 URLs servies.
- `python3 scripts/e2e_chantier30.py` → **109/109** (incl. hero-cta
  chantier 51 ×2 locales, reveal-visibility, overflow mobile).
- Capture mobile : overflow 0 px à 375.
- git status : uniquement les nouveaux fichiers docs/design + qa/chantier83
  — zéro modification du site.

## 3. Décisions clés consignées (pour le 84 — exécutable)

1. Identité v23/v24 CONFIRMÉE comme base v25 — pas de remplacement
   arbitraire (le fondateur : « auditer le site existant et décider sur
   preuves » — fait, l'identité est distinctive et mesurée).
2. UNE action acide par écran, la conversion de la page — discipline
   resserrée (deux acides visibles = bug, mur v24 reconduit).
3. Hiérarchies corrigées : offre payante = CTA book au hero (le scan
   devient secondaire SUR CETTE PAGE) ; scanner = formulaire dans le hero,
   « Scan » primaire ; hero home = CTA acide dominant + widget blog replié.
4. Navigation : Post-Quantum = entrée canonique unique de la branche
   Cryptographic Intelligence ; rôles des 6 entrées affichés dans les
   megas ; index A–Z sur le hub Products ; drawer mobile densifié.
5. Responsive : 7 → 4 breakpoints (500/760/1050/1500) ; tap targets ≥ 44
   px = bug bloquant du 84 (58 éléments < 44 px mesurés).
6. Modules : M1+M2 prioritaires 84, M3/M4 statiques puis interactifs au 85 ;
   M5 (scanner LIVE) reste l'unique exécution — les modules consomment
   des JSON FIGÉS À LA BUILD avec empreintes enregistrées.

## 4. Limites (honnêteté de clôture)

1. Le 83 est de la CONCEPTION : l'expérience réelle ne sera prouvée qu'au 84
   (captures + VLM + DOM sur le site implémenté). Les corrections listées
   sont spécifiées, PAS encore livrées au public.
2. `v25-pages.json` couvre 23 pages clés : les ~307 pages restantes
   héritent d'archétypes — chaque page implémentée au 84 exige sa passe
   de spécification (extension du même fichier).
3. Les deux tests de couleur (matrice contraste 143/143, thème hybride)
   n'ont pas été re-exécutés : ils n'ont pas de sens sur une conception
   sans code ; ils sont bornes d'acceptation du 84 (§8 master).
4. Tap targets 44 px, fontes preconnect, suppression des breakpoints
   900/1250 : mesurés/spécifiés, exécution au 84.
5. La validation terrain reste un axe parallèle distinct (périmètre
   autorisé) — rien ici ne la remplace.

## 5. État de sortie

Chantier 83 clos : le système v25 « Parcours » est livré et directement
exploitable par l'agent de développement du 84 (tokens, pages, motion,
modules, manifeste d'artefacts). Prochaine étape validée par le fondateur :
**84 — Website Implementation** (navbar/menus fonctionnels, pages v25,
animations, modules interactifs M1–M5, responsive réel, QA visuelle avec
captures desktop/mobile).
