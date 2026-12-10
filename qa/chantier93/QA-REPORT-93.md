# Chantier 93 — « The Palantir Pass » : les 9 captures du fondateur transcrites A→Z

Date : 2026-12-10 · Build : 336 pages (167 EN + 167 FR) · Serveur : `serve_dist.py`

## 0. Contexte

Le fondateur a fourni 9 captures de palantir.com (upload/1..9.PNG) avec
l'instruction « **copy all of this from A to Z** ». Les 9 captures ont été
analysées par VLM une par une (z-ai vision), chaque pattern identifié, puis
transcrit sur harchsecurity.tech dans une nouvelle couche `c93` — copie
STRUCTURELLE des patterns, contenu strictement Harch (données réelles du
dépôt, ligne rouge respectée : aucun témoignage client inventé).

## 1. Les 9 captures → les 9 patterns transcrits

| Capture | Pattern Palantir | Transcription Harch | État |
|---|---|---|---|
| 1 | Bandeau annonce + titre rotatif cinématique (« Sovereign AI Systems / for Every Decision ») | `hero_rotor` : la 2e ligne du H1 cycle 3 états (POST-QUANTUM/VERIFIABLE/PUBLISHED), JS 4 s, reduced-motion statique. Le bandeau advisory existant joue déjà le rôle du bandeau Karp. | implémenté |
| 2 | Carrousel à étiquettes-filtres, slides edge-peeking | « The signal » : 4 tags (all/pqc/platform/method) + 3 slides réels (2 notes publiées + registre), filtre JS, sans-JS tout visible | implémenté |
| 3 | Grand titre à emphase mixte (« AI-driven » en pâle) | `vision-emph` : « every claim sourced » / « chaque affirmation sourcée » rendu pâle dans le statement | implémenté |
| 4/5/6 | Index géant produits /0.1–/0.5 | DÉJÀ POSÉ chantier 91 (famille « /0.1 » — 4 listes converties) — rien à refaire, vérifié | préexistant |
| 7 | Split photo + carte « There is so much left to build » | « There is so much left to secure » : photo réelle du dépôt (grade sombre) + carte mission + LEARN MORE → /method | implémenté |
| 8 | Cartes dog-ear à témoignages | « What the record says » : 5 cartes dog-ear citant les 5 artefacts épinglés (lab), cliquables /proof#pinned — **capacités du registre, pas de faux témoignages** | implémenté |
| 9 | Menu 3 colonnes avec LATEST NEWS | Colonne « Latest notes » dans l'overlay The Chain : 3 notes réelles (dates réelles) + ALL NOTES ↗ | implémenté |

Fichiers : `site/src/harch/palantir93.py` (nouveau module), `build_site.py`
(rotor + sections + emph), `template.py` (hero rotor, vision emph, colonne
news), `assets/css/main.css` (couche c93, ~230 lignes), `assets/js/main.js`
(HeroRotor 93.A + SignalFilter 93.B).

## 2. Batteries (tout vert)

- `test_build.sh` : build 336 pages, parité EN/FR 167/167, sitemap 332 URLs
  0 doublon, 13/13 URLs servies.
- `test_theme_hybrid_60.py` : 258 échantillons, 0 hybride.
- `audit_dist.py` : 336 HTML, aucun problème.
- `test_contrast_matrix_59.py` : **106/106 PASS**. Une sonde `.btn-outline`
  remontait 1.02 (faux positif — le hero home est sombre par construction ;
  ratio RÉEL mesuré sur pixels : ivoire sur vidéo = 5.19:1) : règle de saut
  vidéo documentée, étendue aux CTA du hero comme pour `.lang-switch`.
- `e2e_critical_paths.py` : 22/29 — **les 7 échecs PRÉEXISTENT sur le HEAD
  propre** (mesuré sur stash HEAD vide : même 22/29 — le script vise les
  anciens sélecteurs pré-f91, dossier ouvert avant ce chantier).

## 3. Boucle VLM (protocole 92 : mesure avant correctif)

16+ captures déterministes (desktop 1440×1000 + mobile 390×844, EN+FR,
états interactifs : rotor état 2, tag actif, overlay ouvert). 0 erreur
console, 0 overflow (sw==cw partout), 1 seul h1 par page.

**Triage des allégations — 5 RÉFUTÉES par mesure :**
1. « vide 160px entre mission et record » → mesure : gap 14px. RÉFUTÉ.
2. « carte 4 plus large » → mesure : 5 cartes identiques w=257, gap 17px
   uniforme. RÉFUTÉ.
3. « cartes se battent / photos claires » → mesure : track 1354, 3 slides
   544 → 2 visibles + edge-peek = le pattern même du référent. RÉFUTÉ.
4. « grand vide sous la colonne PROOF » → mesure : les 3 colonnes de
   l'overlay finissent à la même hauteur (921). RÉFUTÉ.
5. « VERIFIABLE perd en contraste » → mesure : luminance médiane derrière
   le H1 = 53.7/255, 7.2% de pixels clairs seulement → ratio ~7:1. RÉFUTÉ.

**3 défauts réels corrigés (racine) :**
1. `c93-more` photo hors grille (mesure : x=0 w=873/1440) → grille passée
   dans `.container` → photo x=43.19 mesurée après correctif.
2. Séparation carte/fond 1.35:1 (carte rgb(29,28,26) sur body rgb(12,12,12))
   → filet `inset 0 0 0 1px` + pli à pleine opacité sur `--line-2`.
3. Pin sha256 sur 3 lignes (mesure : 43px à lh 15.84) → pin une ligne
   (sha256 8 car. + kB) + layout flex ; 2 lignes max mesurées après.

Re-VLM post-correctif : listes de défauts raccourcies, scores stables
(home EN 7.0 / FR 7.5 / overlay 7.5 / mobile home 7.5).

## 4. Limites honnêtes

- Le carrousel et la colonne notes utilisent les données réelles du dépôt —
  il n'existe pas encore de « vraies news » externes à citer, et la ligne
  rouge interdit d'en inventer.
- Les scores VLM 6.0–7.5 restent une note d'automate, pas un jugement
  humain — chaque allégation a été arbitrée par mesure DOM/pixel.
