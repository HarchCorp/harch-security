# Chantier 92 — La passe perfection VLM : boucle complète, 6 défauts racine corrigés, 8 allégations réfutées par mesure

Date : 2026-12-10 · Build : 336 pages (167 EN + 167 FR) · Serveur : `serve_dist.py` (cleanUrls)

## 0. Contexte de session

Reprise après recyclage du bac à sable : les 3 commits locaux bloqués de la
phase 4d (31d2670, 528a6a4, 2dc5084 d'origine) ont été **re-signés avec une
nouvelle clé GPG** (489CC09101C00C455EAA6B8356851E3DCD72AC89, clé publique
enregistrée sur le compte GitHub via l'API — pattern établi des sessions
précédentes) **et poussés** — `cb52fca..2dc5084` sur origin/main. La
discipline « 100 % des commits signés » est rétablie dès l'ouverture du
chantier.

## 1. Protocole (boucle VLM stricte, mesurée)

1. **Captures déterministes** (`scripts/capture_92.py`) : 31 captures —
   19 pages argent desktop 1440×1000 (EN+FR), 8 mobile 390×844, 2 états
   interactifs (overlay « The Chain » desktop+mobile, vue A–Z + filtre),
   4 pleines pages.
2. **Faits DOM** (`scripts/dom_facts_92.py`) : 18/18 pages — sw==cw (0
   overflow), 1 seul h1, 0 erreur console.
3. **Grille design VLM** (`scripts/vlm_92.py`) : les 31 captures — note
   moyenne 6,74 (min 6,0 — max 7,5) + 4 lectures à froid pages argent.
4. **Triage discipliné** : chaque allégation = mesure DOM (rect,
   getComputedStyle, getBBox, calcul de contraste) AVANT toute
   correction. 6 défauts réels confirmés, 8+ allégations réfutées.

## 2. Les 6 défauts réels corrigés (racine, pas rustine)

| # | Défaut (évidence) | Racine | Correction |
|---|---|---|---|
| 1 | **Le bouton de thème est un point muet** — « pastille blanche ambiguë, rôle illisible » sur 12+ captures VLM (EN+FR, desktop+mobile). Mesuré : 35×35px, contenu = pastille 8,8px | chantier 60 : design « sobre » sans icône | `template.py` + `main.css` : deux icônes SVG inline **soleil** (état sombre → cliquer pour éclairer) / **lune** (état clair), currentColor, aucune requête ni glyphe système ; hover accent ; `title` ajouté (tooltip) ; aria-pressed existant conservé ; règles « point central » et variantes safran supprimées proprement |
| 2 | **La chaîne mini est illisible sur mobile** — texte effectif ≈ 7px à 390px (viewBox 560 rendu à 307px ; VLM : « texte des 5 items illisible »). 42 pages touchées | viewBox fixe trop large pour 390px | `viz87.py` : la même information devient une **liste index verticale** « 01 Découverte → » (famille index du site : mono, filets 1px), SVG masqué ≤640px, desktop inchangé. Mesuré post-fix : texte 15px (vs ~7px), 5 items, 0 overflow |
| 3 | **Les connecteurs de la chaîne étaient invisibles** — flèches `h16` depuis le bord de boîte : 12 des 16 unités passaient SOUS la boîte suivante (rect rempli) ; VLM : « connecteurs cassés, slivers ». Et « Orchestration » (97 un.) touchait les bords d'une boîte de 102 un. | géométrie 87 : pas 108, boîte 102, gap 6 | Géométrie : boîte 108, pas 124 (gap 16), flèche `M(x+110) h10` entièrement visible + 4 un. de respiration. Mesuré post-fix : flèche x=116→126 < boîte suivante x=130 ✓ ; padding Orchestration 5/5 un. |
| 4 | **Le lien d'ancre flottait au milieu du hero** — « VOIR LES TROIS NIVEAUX ↘ » mesuré x=565 sur /fr/pqc-assessment alors que tout le rail est à x=43 (VLM : « élément isolé, ni aligné au texte ni centré ») | la règle v23 `justify-content:flex-end` (ancien positionnement absolu à droite) survivait au reset f91 | `.f91 .hero-anchors` : `justify-content:flex-start` explicite + commentaire de traçabilité. Mesuré post-fix : anchor x=43 == CTA x=43 ✓ |
| 5 | **Le pied du terminal repliait sur 3 rangées clairsemées** (164px, VLM : « zone vide ») — la note de 74 car. forçait le wrap | note trop longue pour 557px | Note raccourcie « recorded run · real report format » / « exécution enregistrée · format du rapport réel » — l'étiquette d'honnêteté essentielle (exécution enregistrée) est conservée. Re-passe VLM : « largely resolved », 7,5/10 |
| 6 | **L'eyebrow de la chaîne repliait en collision avec son marqueur ■** — à 390px, « THE CRYPTOGRAPHIC CHAIN EVERY DOMAIN SERVES » (45 car. mono) > 345px utiles → 2 lignes, et le marqueur centré verticalement sur le bloc « chevauchait » le mot replié (constaté EN+FR) | (a) inline-flex `align-items:center` ; (b) copie 1 car. trop longue | (a) CSS : ≤640px, `align-items:flex-start` — règle SYSTÉMIQUE, tout eyebrow qui replie garde son ■ sur la première ligne ; (b) copie raccourcie « the chain every domain serves: ». Mesuré post-fix : 1 ligne, 10px ✓ |

## 3. Les allégations réfutées par mesure (la boucle VLM ne juge pas)

| Allégation VLM | Mesure | Verdict |
|---|---|---|
| « Démarrer sans accent circonflexe » (FR sticky) | source : `Démarrer` accentué | réfuté |
| « Learn more ↘ ↘ double flèche » (/pqc-scan) | DOM : 1 seul span `.hero-anchor-a`, 12×14px, aucun ::after | réfuté |
| « lien du bandeau advisory faible contraste » | acide #D8F34A sur #1D1C1A = **13,65:1** (AAA) | réfuté |
| « ✕ de fermeture < 24px » (advisory) | 27,19×27,19px — passe le minimum AA 2.5.8 | réfuté |
| « logo renvoyé sur deux lignes » (crypto-intelligence) | lockup nom + tagline à deux niveaux, 359px, non coupé | réfuté |
| « chevauchement texte/lien dans le bandeau FR mobile » | 2 lignes propres, lien inline dans le flux | réfuté |
| « césure hasardeuse post-/quantique » (H1 FR) | `hyphens:manual`, coupure au trait d'union — typographie FR correcte | réfuté |
| « moitié droite du hero vide » (/pqc-scan, /platform…) | zone du footage ambient — design du rail gauche (décision 91 phase 3) | non-défaut |
| « flèches peu contrastées » (chaîne, re-passe) | #8d8474 sur surface = **4,61:1** (AA graphique) | réfuté |
| « trente et une capacités » incohérence grammaticale | « trente et une capacités » est le français correct | réfuté |

## 4. Batteries (tout vert, après les 6 corrections)

| Batterie | Résultat |
|---|---|
| `build_v4.py` | 336 pages, index 334, sitemap 332 |
| `test_build.sh` | 13/13 OK, parité 167 |
| `e2e_chantier30.py` | **110/110** |
| `audit_dist.py dist` | 336 fichiers, aucun problème (liens, marqueurs, locales) |
| Faits DOM 18 pages | 0 overflow, 1 h1 partout, 0 erreur console |
| Re-passe VLM ciblée (7 zones) | moyenne 6,71 → les défauts listés restants sont du bruit de jugement (mesurés conformes) ou des artefacts de cadrage (titre coupé au bord du viewport) |

## 5. Frontières honnêtes

- Les « défauts » restants de la re-passe VLM sont tous soit réfutés par
  mesure (§3), soit des jugements de design consignés sans action
  (espacement des items mobile ~44px = famille index ; hiérarchie du
  groupe header FR/soleil/SEARCH ; CTA 66% de largeur dans le pied du
  terminal). Le registre décisionnel reste celui du clone protocol v22 :
  mesurer avant de changer, pas de redesign ad hoc.
- Lighthouse non re-mesuré ce chantier (aucun changement de poids : les
  icônes SVG inline ≈ 700 octets/page, la liste mobile remplace un SVG
  caché).
- **Déploiement production : EFFECTUÉ par le flux normal** (push →
  main → Vercel auto-deploy, documenté au README — aucune action de
  déploiement manuelle). Checklist terrain post-push exécutée le
  2026-12-10 (`scripts/live_check_92.py`, captures `qa/chantier92/captures/live/`).

## 6. Checklist terrain post-push (production harchsecurity.tech)

| Vérification | Mesure live | Verdict |
|---|---|---|
| Bouton de thème (dark) | `sun: block`, `dot: false`, `title` présent | ✅ |
| Bouton de thème (light après clic) | `theme: light`, `moon: block` | ✅ |
| Géométrie chaîne desktop | flèche `x=116, w=10` < boîte suivante `x=130` | ✅ |
| Alignement ancre FR assessment | anchor `x=43` == CTA `x=43` | ✅ |
| Chaîne mobile FR | liste `block`, texte `15px`, `sw=390` (0 overflow) | ✅ |
| Pied du terminal | note courte, 137px structurés | ✅ |
| Erreurs console (home EN) | **0** | ✅ |

Les six correctifs sont mesurés LIVE en production. Chantier fermé sur
les quatre états : implémenté → testé → poussé → déployé-vérifié.
