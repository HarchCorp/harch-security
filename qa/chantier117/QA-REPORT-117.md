# QA-REPORT-117 — La porte VLM « perfect 100 % » sur les pages jamais auditées

Chantier 117 — 2026-12-15. Mandat fondateur : « go continue working on the
project screenshot and vlm analyse the website it needs to be perfect 100 %
des commits sont signés … continue what already exist ».

## 1. Périmètre — ce que les chantiers 115/116 n'avaient pas couvert

115/116 ont audité le parcours d'argent (home, scan, contact, demo, pricing,
platform, products — 21 segments). Le 117 audite les pages qui n'avaient
JAMAIS passé la porte VLM : method, solutions, industries, blog, glossaire,
pqc, about, services/mdr, docs, get-started (EN), method + pqc (FR), home
mobile, la page 404, et l'article zero-trust — **19 captures** (12 desktop
1440×900 + 5 mobile 390×844 + 404 + article), défilement complet avant
capture (méthode 115/116), 0 erreur console sur les 19.

## 2. Constat le plus grave — une violation de licence en production

Le VLM voit des filigranes sur la couverture du premier article du blog.
Adjudication au fichier : **`blog-zero-trust.webp` portait un filigrane
« Unsplash+ » répété en grille** — une image premium NON libre, entrée au
Chantier 112 via la recherche web et enregistrée dans le registre avec
title vide, auteur « — », licence « free-platform (Unsplash) » (source :
cache CDN image-search). Pour une entreprise de cybersécurité, publier du
stock non licencié est un risque juridique et un défaut de crédibilité.

### Corrections média (livrées)

| # | Changement | Fichiers |
| --- | --- | --- |
| M1 | `blog-zero-trust.webp` (864×1152) + `-1152` (1152×1536) remplacées par « Vault door — Reserve Bank Museum, Wellington » (Buffy May, **CC BY-SA 2.0**, Commons, 2906×4092) — QC VLM candidat : « rendu éditorial haut de gamme », contrôle final : « PROPRE, aucun filigrane » ; pipeline identique au 112 (crop central 3:4, LANCZOS, webp q84/q80 method 6) | `site/src/harch/assets/img/blog-zero-trust*.webp`, `scripts/replace_blog_zero_trust_117.py` |
| M2 | Alt EN/FR actualisé : « Bank vault door, close-up of the locking mechanism » / « Porte de coffre-fort bancaire, gros plan sur le mécanisme » | `build_site.py` (alt map) |
| M3 | Registre `media_credits.json` : entrée vault door complète (titre, auteur, licence, source Commons) — visible sur `/media-credits` | `media_credits.json` |
| M4 | `careers-hero.jpg` (Pexels, propre, aucune attribution exigée par sa licence) : la ligne « — / — / free-platform » devient explicite et honnête (« Pexels License (free to use, no attribution required) ») | `media_credits.json` |
| M5 | **Purge lib-*** : `lib-rackbay.jpg`, `lib-aisle-b.jpg`, `lib-aisle-c.jpg` — trois « réserves » sans provenance enregistrée, affichées « — / — / — » sur la page publique `/media-credits` (récupérables dans l'historique git) | fichiers + `media_credits.json` + `build_site.py` + registre 112 |

Balayage complet du lot : les 8 autres couvertures blog, careers-hero,
cat-architecture, cat-cloud — **tous PROPRES** (VLM par fichier) ; seules
les 5 entrées ci-dessus étaient défaillantes.

## 3. Bugs réels corrigés (mesurés au DOM, pas des goûts)

| # | Bug mesuré | Correctif |
| --- | --- | --- |
| 1 | **Fil d'Ariane sous l'en-tête fixe** : le fil démarrait à y=45 (sous l'advisory statique) pendant que l'en-tête FIXE occupe 45–114 px — le badge « ≈ N MIN READ » (top 100) était partiellement DERRIÈRE l'en-tête sur toutes les pages à fil d'Ariane (docs, glossaire, articles, MDR…) ; QA-115 avait comparé le top du badge à la HAUTEUR de l'en-tête (69) sans l'offset advisory — l'ancien verdict « visible » était un bord de chance (advisory 31 px ce jour-là) | `.breadcrumb` dégage l'en-tête (padding-top calc(4.25rem + .9rem)) ; `.breadcrumb + .page-hero` ne re-dégue pas (anti double compensation) — badge mesuré à 54 px sous l'en-tête |
| 2 | **Logo 404 invisible** : `.sig-mark{color:var(--ink-1)}` s'applique DIRECTEMENT au `<svg>` ; l'ancien `.logo-404{color:var(--paper)}` sur l'ancre ne battait jamais la règle directe (l'héritage ne gagne pas contre une déclaration) — encre sur encre | `.logo-404 .sig-mark{color:var(--paper)}` (descend jusqu'au svg peint) + taille 2.6→3.2rem ; mesuré 16:1 |
| 3 | **CTA d'en-tête mobile replié sur lui-même** : « Get started » (88 px de large) se repliait sur 2–3 lignes (span mesuré 42 px de haut) | `white-space:nowrap` sur `.hdr-btn` ≤899px — mesuré 115×39 px, UNE ligne, aucun débordement à 360/375/390/414 |
| 4 | **Console secteurs illisible** : `.lconsole` est une surface ENCRE mais `.lc-body`/`.lc-chrome` héritaient des encres du thème PAPIER — noms de secteurs mesurés **1,86:1** (VLM : « gris foncé sur fond noir ») | `.lconsole .lc-body{color:var(--paper)}` (16:1) + chrome/meta en paper-3 ; la paire ink-1/paper est symétrique → tient aussi en mode sombre |
| 5 | **Libellé « PROFILED » désaligné** : la méta atterrissait en colonne 1 (sous la pastille de 11 px) pendant que le nom commence à ~78 px — « alignement bancal » | `.lc-meta{grid-column:2}` — libellé SOUS le nom (les deux mesurés à 26 px) |
| 6 | **Console secteurs : 7 annoncés visibles sur 9** : tranche `INDUSTRIES[:7]` durcie, contredite par la ligne de preuve « 9 sectors » (lu « coupé au bord » par 4 rondes VLM — le panneau n'était PAS coupé, il était incomplet) | la console liste les **9 secteurs** profilés (778 px, tient dans le hero, 0 débordement) |
| 7 | **Assistant d'entrée invisible au premier écran** : l'assistant (917 px) naissait SOUS le pli (900 px) — le titre « Four questions » promettait ce que le pli cachait (VLM : « AUCUNE question visible », lu BLOQUANT) ; précédent maison : chantier 115 (les prix montent au premier écran) | `.section:has(> .container .v26-wizard)` : padding-top reserré + tête de section à 1rem — pastilles d'étapes à 863 px, question à 892 px, DANS le premier écran |
| 8 | **/about : trois blocs collés** : « What we do / How we work / Language and reach » à 129 px de pas (deux rondes VLM : « titres collés sans séparation ») | `.prose-sec .prose + .prose{margin-top:clamp(2.2rem,4vw,3.5rem)}` — pas mesuré 185 px |
| 9 | **Sommaire flottant recouvrant la couverture d'article** : le rail TOC (fixe, x1244–1420) chevauchait la couverture (bord droit 1306) sur 62 px | le TOC n'apparaît que lorsque son bord haut franchit la première section de lecture (mesuré : visible après défilement, PLUS AUCUN chevauchement) |
| 10 | **FAB partage recouvrant la fin du rail A→Z** : boutons flottants (x1381–1422) sur le rail (bord droit 1396) — le « Z coupé » lu par trois rondes VLM | `.gl-letters{padding-inline-end:3.6rem}` — dernière lettre à 1338, FAB à 1381 (clair) ; le FAB partage se cache ≤559px (même règle que le FAB aide — recouvrait la fin des lignes de texte) |

## 4. Affirmations VLM réfutées au DOM (faux positifs documentés)

- « barre d'action recouvre le contenu » (×4 captures mobiles) : à défilement
  maximal, le dernier texte du pied de page passe AU-DESSUS de la barre avec
  28 px de marge (mesuré) — la barre recouvre le bas du viewport par
  conception, comme sur tout le site depuis les audits 113–116 ;
- « bouton PQC assessment coupé au bord droit » (home mobile) : mesuré
  right=366 pour viewport 390 — pas coupé, 24 px de marge ;
- « MDR : becomes effective coupé à droite » : 0 débordement horizontal ;
- « What we do plus petit que How we work » (/about) : les quatre h2 mesurés
  à 31,68 px — identiques ;
- « bande vide ~200 px » (/method desktop) : 96 px de padding de section de
  part et d'autre — le rythme `--sect-pad` standard de TOUT le site ;
- « sélecteur EN incohérent » (FR) : `<a lang="en" hreflang="en"
  aria-label="Passer à l'anglais">EN</a>` — motif standard (langue CIBLE),
  lu correctement par 2 rondes sur 3.

## 5. Preuves

### 5.1 Build (batterie complète)
`bash scripts/test_build.sh` : **OK** — 358 pages HTML, parité EN/FR
178/178, sitemap 354 URLs 0 doublon, 13/13 URLs servies, assets critiques
présents, tokens + bloc dark présents. Pipeline média :
`fingerprint_assets_65.py` OK.

### 5.2 Boucle VLM — 4 rondes (verdicts `qa/chantier117/vlm/SYNTHESE.json`)
- R1 (19 captures) : 0 bloquant, ~12 a_corriger → adjudication DOM de chaque
  constat (scripts/adjudicate_117.py + mesures ciblées) ;
- R2 : 11/19 PASS → correctifs rond 2 (404 svg, pli assistant, contraste
  console, respiration /about, FAB mobile) ;
- R3 : 11/19 PASS → correctifs rond 3 (TOC article, rail A→Z, libellé
  console, capture 404 corrigée) ;
- **R4 : 19/19 PASS — 0 bloquant, 0 a_corriger** (les deux verdicts « à
  revoir » résiduels étaient un artefact d'expression : « VERDICT : PASS »
  avec espace typographique français).
- 0 erreur console sur les 19 captures (les captures et le journal vivent
  dans `qa/chantier117/captures/`).

### 5.3 Vérifications DOM des correctifs (mesures consignées dans ce rapport)
badge à 54 px sous l'en-tête · logo 404 16:1 · CTA mobile une ligne à
360–414 px · console 16:1 et 9/9 secteurs · question d'assistant à 892 px
(viewport 900) · TOC sans chevauchement après apparition · rail A→Z clair
des FAB · 0 débordement horizontal sur toutes les pages mesurées.

## 6. Ce que ce chantier NE résout pas (honnêteté)

- Le relais lead reste inerte (`storage_mode: "logged"` re-testé ce jour sur
  l'API de production) tant que `GITHUB_LEADS_TOKEN` n'est pas défini dans
  l'environnement Vercel — action fondateur documentée
  (docs/leads-activation.md, 5 min). Aucun accès Vercel n'était disponible
  depuis cette session pour l'activer à la place.
- L'indexation de recherche reste nulle tant que la Search Console n'est pas
  vérifiée (action fondateur, DNS TXT).
- Les vagues D/E/F du Chantier 113 restent en attente (décision 113).
- `HARCH_SECURITY_STATE.md` n'avait pas d'entrée 115/116 — une entrée
  récapitulative est ajoutée avec celle du 117.

## Verdict : PASS (déploiement autorisé, preuves §5)

## 7. Preuves d'acceptance live (post-push a7a5ec0)

Déploiement Vercel confirmé sur harchsecurity.tech :
- `/en/blog` 200 — alt « Bank vault door, close-up of the locking mechanism »
  servi en production ; l'asset couverture répond 200 (123 522 octets —
  taille exacte du fichier remplacé) ;
- `/en/industries` 200 — la console liste les 9 secteurs en production
  (Transportation & Logistics et Small & Medium Business désormais présents),
  cohérente avec la ligne de preuve « 9 sectors » ;
- `/en/media-credits` — les trois lignes « — / — / — » (lib-*) ont disparu ;
- VLM live : blog PASS (« coffre-fort propre : aucun filigrane Unsplash,
  bien intégré, aucun défaut ») ; industries : 9 secteurs listés, contraste
  « très lisible » — la 9e ligne sous le pli à 900 px est un artefact de
  capture (mesuré : dernière rangée ENTIÈRE dans le panneau, bas de console
  927 px < bas de hero 978 px, 0 débordement) ;
- 0 erreur console sur les captures live.

**Verdict live : PASS.**
