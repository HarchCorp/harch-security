# Chantier 108 — Évaluation globale de l'expérience : 5 ruptures fonctionnelles réparées

Date : 2026-12-11 · Mandat fondateur : évaluer TOUT le site (familles,
composants, interactions, desktop/tablette/mobile, performances,
accessibilité, cohérence visuelle, EN/FR, liens réels), puis traiter par
priorité les défauts qui dégradent réellement l'expérience. Jamais améliorer
un chiffre de QA au détriment du produit réel. Base 107 conservée intacte.

Rapport d'évaluation complet : `qa/chantier108/EVAL-108.md`.

## Couverture mesurée

| Batterie | Résultat |
|---|---|
| Rendu 332 pages × 3 viewports (1600/768/390) | **996 chargements : 0 console, 0 pageerror, 0 4xx, 0 débordement** |
| Liens | **25 638 internes : 0 cassé** ; ancres, hreflang, canonical, sitemap exacts |
| Accessibilité (334 pages, 15 contrôles) | **0 violation** ; contraste AA intégral (ink-3 4,89:1) |
| Parité EN/FR | **167/167** ; images, liens, descriptions symétriques |
| Interactions | **51/51** après correctifs (avant : 4 systèmes cassés) |
| VLM cohérence | 52 captures, 2 subagents, ~40 allégations → **1 confirmée** (sommaires), le reste réfuté par mesure |
| Performances | p50 71 Ko/page · 169 ms ; homes 1,3 Mo (vidéo hero 903 Ko — design) |

## Les 5 ruptures fonctionnelles trouvées et corrigées

1. **Recherche morte + page verrouillée** (334 pages) : le CSS affiche
   `.search-panel/.search-backdrop` via `.is-open` ; le JS ne posait que
   l'attribut `hidden` de la racine → rien de visible, `body overflow:hidden`
   posé, Échap hors de portée du focus → **page figée sans issue**. Corrigé
   (JS : classes + Échap document). Re-mesure : panneau block, focus au
   champ, 12 résultats « quantum », Échap restaure tout.
2. **Arêtes du graphe m2 invisibles** (plateforme EN/FR) : règles
   `.mod-edge*` perdues par la lignée CSS (survivent dans
   `main_old_99.css.bak`) → 79 lignes à `stroke:none`. Restaurées aux tokens
   courants ; re-mesure : tracées, clic d'arête → preuve.
3. **Filtre solutions inopérant** : `.sol-card.is-hidden` posée par le JS
   sans règle CSS → 8 cartes toujours affichées. Règle restaurée ;
   re-mesure : 3 visibles / 5 masquées.
4. **Sommaires de pages détail rendus bruts après le footer** (~140 pages :
   articles blog, pages produit) : `nav.toc` posé par le JS, aucun style →
   liste de liens statique pleine largeur sous le footer. Rail flottant
   restauré (fixed, 176px, <1280px masqué).
5. **Lien social GitHub 404** : `github.com/harchsecurity` n'existe pas
   (mesure HTTP) ; l'organisation réelle est HarchCorp. Corrigé.

## Autres correctifs (P2)

- Dots de l'assistant v26 nommés (solutions + get-started, EN/FR) ;
- scroll-cue du hero : `#facts` → `#figures` (l'ancre morte mesurée) ;
- six rangées du graphe d'exposition : promesse d'interactivité retirée
  (role=button/tabindex sans couplage DistBars — aucune page ne les couple) ;
- 6 citations NSA tronquées → communiqué réel vérifié (PP-26-4956,
  2 déc. 2026, Article/4662430) ;
- fallback JPEG des cartes blog/hero → still d'origine (les `-card.jpg`
  n'existent pas, seul le WebP est généré) ;
- étiquette du bouton close de recherche inversée (« Open search ») →
  « Close search » / « Fermer la recherche » ;
- titres doublés « | Harch Security | Harch Security » (platform, scanner).

## Fichiers modifiés

| Fichier | Nature |
|---|---|
| `site/src/harch/assets/js/main.js` | recherche : classes is-open + Échap document |
| `site/src/harch/assets/css/main.css` | bloc 108 : `.sol-card.is-hidden`, `.mod-edge*`, `.toc` (rail flottant) |
| `site/src/harch/template.py` | sch_close (label close), hero-scroll #figures, soc() GitHub → HarchCorp, still_picture fallback |
| `site/src/harch/build_site.py` | dots v26 étiquetés (×2 émetteurs) |
| `site/src/harch/build_v4.py` | suffixes de titre doublés retirés (platform, scanner) |
| `site/src/harch/viz87.py` | rangées d'exposition non interactives |
| `site/src/harch/palantir93.py` | fallback JPEG de la photo c93 |
| `content/site_data_pqc.py` | 6 URL NSA réelles |
| `scripts/eval108_*.py`, `capture_108.py`, `vlm_108.py`, `measure_108.py` | harnais d'évaluation (7 scripts) |
| `qa/chantier108/` | EVAL-108.md, rapports batteries, captures, VLM, adjudications |

## Allégations VLM réfutées par mesure (extrait)

Cartes « Three ways » absentes (3/3 présentes — artefact viewport) ·
consoles gris-sur-noir illisibles (ink-3 sur papier 4,89:1) · bande STATUS
(élément introuvable) · « Assessment18 » collé (aucun) · H2 collés (96px de
padding de section) · advisory rogné à 390 (right=319 ≤ 390, sw==cw) ·
advisory sombre illisible (encre 16:1 sur crème) · « Orchestrat… » tronqué
(réfuté dès 107) · colonne vide pricing (risque de réfutation signalé —
mesuré propre).

## Écarts assumés documentés (non corrigés)

fr/platform : simulation en anglais depuis l'artefact épinglé réel
(`ecnull_case.json` — provenance) · ~11 Mo de vidéos jamais référencées dans
dist (hygiène) · 4 tables registre sans th (marginal) · X/LinkedIn non
vérifiables depuis le sandbox (GitHub seul vérifiable — corrigé).

## Batterie finale

- `bash scripts/test_build.sh` : **OK** (336 pages, 167+167, 13/13).
- 996 chargements : **0 défaut** · interactions **51/51** · liens **0 cassé**
  · a11y **0 violation** · parité **167/167**.
- Captures de preuve : `qa/chantier108/captures/fix-*.png` (recherche
  ouverte, arêtes m2 + preuve, solutions filtrées, rail TOC).

## Preuves d'acceptation live (orchestrateur, post-push 42d3e21)

- **Déploiement Vercel confirmé par empreinte** : le HTML servi sur
  https://harchsecurity.tech/en/ est identique octet pour octet au build
  local — sha256[:16] = `ecf1ad29ac1bc337` des deux côtés, 83 364 octets
  (était `31e570c07d4c308f` avant le push, 83 711 octets).
- **Les cinq correctifs re-mesurés SUR LA PRODUCTION** :
  1. recherche : panneau `block` + backdrop `block`, focus au champ, **12
     résultats « quantum », 0 erreur console**, Échap referme et restaure le
     scroll (`overflow:""`) ;
  2. graphe m2 : 79 arêtes tracées (échantillon du chemin actif en acide
     rgb(181,224,46)), clic d'arête → panneau de preuve ;
  3. filtre solutions : **3 visibles / 8** après « Access & mobility 3 » ;
  4. rail TOC sur article blog : `position:fixed`, 176 px, 7 liens visibles ;
  5. pilule sociale GitHub : `https://github.com/HarchCorp`.
- **Marqueurs 108 servis** : le CSS live `main-4282b97d55.css` contient les
  trois règles restaurées (`.sol-card.is-hidden`, `.mod-edge{stroke…}`,
  `.toc{position:fixed…`) ; le JS live `main-35bc44ef76.js` contient les deux
  correctifs (`is-open` posé sur panneau/backdrop, Échap au niveau document).
- **Verdict live : PASS.**
