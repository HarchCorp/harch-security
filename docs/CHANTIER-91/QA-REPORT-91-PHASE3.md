# CHANTIER 91 — PHASE 3 : les héros internes reconstruits (une seule famille)

> Session 37 · 2026-12-09 · portée : **la composition des page-heroes de
> TOUTES les familles internes** (platform, pqc, products, solutions,
> industries, services, resources, get-started, pricing, contact, about,
> blog, glossaire + sous-pages) — 111 pages portent le hero standard, 3 les
> variantes historiques (`--caps`, `--center`, `--compact`) : toutes
> rejoignent la famille f91.

## 0. Méthode (la même que les phases 1–2)

Chaque allégation est tranchée par **mesure DOM**
(`getBoundingClientRect` + `getComputedStyle` via agent-browser) puis par
boucle VLM sur captures. `scripts/measure_page_heroes_91.py` (nouveau)
relève la géométrie des heroes sur 13 pages.

## 1. Constat mesuré de la baseline (avant phase 3)

| Défaut | Mesure DOM (1440px) |
|---|---|
| **3 bords gauches par hero** | `hero-copy` v23 = `display:flex; align-items:flex-end; justify-content:space-between` → eyebrow x=43, **h1 x=784**, **CTA x=1028–1134** sur platform, pqc, resources, get-started, pricing, contact (VLM : « five different left edges in one viewport ») |
| h1 indenté sur les hubs | industries, services : eyebrow x=43 mais **h1 x=176** |
| Contenu chargé en bas de vitrine | `min-height:72svh; align-items:flex-end` → eyebrow à y=669 sur un viewport de 1000px (~67 % de hauteur morte au-dessus) |
| Variantes fracturées | `--caps` (products : uppercase 7.2rem, **CTA `display:none` — zéro interaction**, claim caché), `--center` (solutions : composition centrée isolée, eyebrow x=675, h1 x=414, CTA x=542), `--compact` (blog) |
| Fils d'Ariane redondants | Home → Page d'un seul cran : « Post-quantum readiness » breadcrumb + eyebrow + h1 = le VLM compte « four ways of saying you are here » |
| Hub produits sans kicker | eyebrow absent (« no eyebrow, no kicker, no subline » — VLM baseline) |
| Hub solutions sans claim | le claim vivait « dans les sections suivantes » (v23 SCR-007) — lisible comme « a stub » face à ses pairs (VLM) |

## 2. Ce qui a été livrit

### 2.1 CSS `91.11` (couche f91 — `main.css`, append-only comme les phases 1–2)

- **L'axe unique** : `.hero-copy` redevient un flux en bloc — eyebrow, h1,
  claim, paire CTA sur l'axe 43 du header, **mesuré 43/43/43/43 sur les 13
  pages sondées** (plateforme pqc products solutions industries services
  resources get-started pricing contact + home + fr).
- **Contenu en haut** : `min-height:0`, padding-bottom `clamp(2.6rem,5vw,4.2rem)`
  (étoffé après le retour VLM « CTA truncates at the fold ») — le hero n'est
  plus une vitrine à fond perdu, la vidéo d'ambiance reste (opacité .5,
  voile latéral).
- **La paire CTA unifiée** : solide / contour, flèche PLATE currentColor
  par mask (le même glyphe que le héros home), hauteurs mesurées 81/81,
  écart constant 12px.
- **Le fil hairline** sous le hero (référence : filet séparateur unique).
- **Eyebrow mono sans le carré décoratif** v23, contraste relevé
  `--ink-2` (11.47:1, mesuré — l'ink-3 de la première passe valait 5.76:1).
- **Variantes neutralisées** : `--caps`, `--center`, `--compact`,
  `--tool` partagent désormais la même construction.
- **Light** : primaries encre-sur-papier (16.18:1), outline encre, l'acide
  reste réservé au sombre (règle olive documentée en 91.10 conservée).
- **Ancres ↘ du pqc-assessment** : rangée mono sur le rail (plus les
  pilules translucides flottantes — 3e langage de carte du VLM baseline).

### 2.2 Builder (3 corrections racine)

| Fichier | Correction |
|---|---|
| `template.py` | **fil d'Ariane à un cran supprimé** (Home → Page = redondant avec eyebrow+h1 ; le JSON-LD reste émis — seules les pages avec un cran réel intermédiaire gardent le fil visible : products/, solutions/, industries/… hubs traversés) |
| `build_site.py` (products hub) | eyebrow « Products / Produits » ajouté dans le hero (le hub était le seul sans kicker) ; CTA secondaire « The specialized branch » → « **Enter the specialized branch** » (grammaire parallèle — le VLM : « a pair should be parallel ») |
| `build_site.py` (solutions hub) | claim réel ajouté (« Eight outcome programs, assembled from real capabilities… »), variante `--center` retirée de l'appel — le hub rejoint la famille standard |

## 3. Défauts trouvés et corrigés à la racine (boucle VLM + mesure DOM)

| # | Défaut | Trouvé par | Correction |
|---|---|---|---|
| 1 | **P0 préexistant — paire CTA amputée partout** : la règle v23 (ligne 2411) `.v23 .page-hero .hero-cta .btn-outline{display:none}` cachait le bouton CONTOUR sur tous les héros internes — la paire n'existait visuellement qu'à moitié (VLM phase-3 v1 : « no pair — FAIL, half a family », 6.5/10) | VLM platform v1 + mesure (btn2 = 0,0,0,0) | `.f91 .page-hero .hero-cta .btn-outline{display:inline-flex}` — paire restaurée, mesurée 81/81, écart 12px, même axe |
| 2 | CTA « tronqué au pli » (VLM platform v1) | VLM | padding-bottom porté à `clamp(2.6rem,5vw,4.2rem)` — re-mesure : CTA à y=363+81=444 < 1000px, ~150px d'air sous la paire (VLM v2 : « well above the fold ✅ ») |
| 3 | Hub solutions « stub » sans claim | VLM solutions v1 (7/10 : « rhythm broken ») | claim réel + variante --center retirée → VLM v2 : 8/10 « rhythm complete ✓ » |
| 4 | Eyebrow contraste faible sur vidéo | VLM products final (7/10 : « nearly disappears ») | `--ink-2` 11.47:1 calculé (l'ink-3 valait 5.76:1) |
| 5 | CTA secondaire g non-parallèle (« noun phrase ») | VLM products final | « Enter the specialized branch » — VLM re-passe : « parallel grammar fixed ✅ », 8.6/10 |
| 6 | Rythme serré claim→CTA / écart paire 11px | VLM solutions v2 | margin-top 1.9rem, gap .75rem — re-mesuré : gapEyeH1 16 / gapClaimCta 31 / pairGap 12 |

### Allégations réfutées par la mesure (consignées comme fausses alertes)

| Allégation VLM | Réfutation DOM |
|---|---|
| FR products : « H1 barely legible, dark green on dark » | computed `rgb(243,241,236)` sur `#0c0c0c` = **17.33:1** ; crop zoomé re-soumis au VLM : « bright ivory, clearly legible — prior claim false » |
| Products : « chain card clipped at right edge » | `overflowX = 0` (documentElement) ; carte 5 entière à l'écran |
| Products : « arrows are chevrons / dropdown affordances » | le mask est le glyphe plat ↗ (`M7 7l10 10M17 9v8H9`, stroke 2.4) — identique au héros home |
| Platform light : « link advisory presque invisible » | computed `rgb(20,19,17)` sur papier = 16.18:1 |
| PQC : « 01/01 pagination indicator meaningless » | conservé volontairement (registre mono du pager terminal — ressort du périmètre hero, noté pour la phase produit) |

## 4. Batteries (tout vert après corrections)

| Batterie | Verdict |
|---|---|
| Build complet (`build_v4.py`) | 336 pages HTML, sitemap 332 URLs 0 doublon |
| `test_build.sh` (from scratch) | build OK 336 / parité EN-FR **167 fichiers identiques** / 13/13 URLs servies |
| Faits DOM (`dom_facts_91.sh`, 16 pages) | **16/16 PASS** — 0 erreur console, overflow horizontal 0px, chrome + 3 fontes chargées |
| Liens internes (`check_f91_links.py`) | 336 pages, **0 lien mort** |
| E2E (`e2e_chantier30.py`) | **110/110 vérifications passées** |
| Géométrie des heroes (`measure_page_heroes_91.py`) | axe unique 43/43/43/43 sur 13 pages sondées (json : `page_hero_geometry.json`) |
| VLM phase 3 (14 analyses) | platform 8/10 → (paire restaurée) « one axis ✅, pair ✅, fully on screen ✅ » ; pqc 8/10 ; solutions 7→8/10 ; products final **8.6/10 PASS** ; mobile 390px 8.3/10 (« mobile execution is strong ») ; light 7.5/10 (contraste vérifié par calcul : 16.18/9.88/18.1) ; FR produits vérifié par crop zoomé (17.33:1) |
| Captures | `qa/chantier91/captures/f91-heroes/` — 18 captures (11 familles EN desktop + FR platform/products + light ×2 + mobile ×3) |

## 5. Frontières honnêtes

- **Les sous-corps des pages ne sont pas encore reconstruits** — cette
  phase couvre la composition des heroes (le premier écran de chaque
  famille). Les sections sous le hero gardent leur v23/f88 (c'est le
  périmètre de la phase produit M1–M5 et des révisions section par
  section).
- Le VLM light relève un « right half empty » sur le hero platform — la
  colonne 44rem est un choix de famille (rail gauche documenté) ; l'espace
  droit porte la vidéo d'ambiance. Consigné, pas masqué.
- Les réclamations VLM « nav GET STARTED competes » / « FR toggle
  ambigu » relèvent du chrome (phase 1 livrée, à revisiter en phase
  navigation fine si le fondateur le demande).
- **Production non déployée** — commits poussés sur `main` uniquement,
  déploiement soumis à l'approbation du fondateur (règle constante).
