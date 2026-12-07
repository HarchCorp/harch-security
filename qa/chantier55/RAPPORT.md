# Chantier 55 — La transformation post-quantique de la page d'accueil

Date : 2026-12-06 (session 12). Mission fondateur : « COMPLETE HARCH SECURITY
WEBSITE TRANSFORMATION — Primary focus: Post-Quantum Cryptography (PQC) ».

## Ce qui a changé

1. **Logo « Lattice-H »** (`template.py::logo_svg`, `favicon.svg`,
   `og-default.png` + `scripts/gen_og_default.py`) — le H tracé sur un réseau
   de points : la géométrie même des cryptosystèmes sur réseau (ML-KEM, ML-DSA).
   Nœud central accentué (teinte de scène, respiration), huit points en
   scintillement décalé (7,5 s), motion réduite respectée. Remplace la marque
   « Signal » (v22) — abstraite et interchangeable.
2. **Navigation PQC-first** (`template.py::_nav`) — item « Post-Quantum » en
   tête (méga deux colonnes Apprendre/Agir + bande centre/branche) ; Services
   quitte la barre (colonne « Offres & entreprise » du méga Ressources, footer
   intact). Le compte d'items navbar reste 4 (fidélité SCR-004).
3. **Page d'accueil réécrite** (`build_site.py::render_home`) — le hero
   « POST-QUANTUM SECURITY, ENGINEERED » (SÉCURITÉ POST-QUANTIQUE — CONÇUE),
   sous-titre mono FIPS→scan, preuves mesurées ; manifeste vision PQC d'abord ;
   sections numérotées 01-06 dans le système du centre (pqc-sec) : pourquoi le
   calendrier a bougé (liste datée sourcée du hub + cartes timeline/FAQ), les
   normes (found_cards), la pratique (prac_cards), le contexte entreprise
   (ent_cards), où commencer (scan/offre/contact), le reste du programme
   (3 cartes — le rail produits reste sur /products). Notes : NIST IR 8547 +
   inventaire cryptographique + glossaire (compteur dynamique).
4. **SEO maison** — titre home « Post-quantum cryptography, engineered |
   Harch Security » (plus de doublon de marque), meta descriptions PQC EN/FR,
   og:image:alt PQC, tagline topbar PQC.

## Vérification (tout rejoué après chaque correction)

- Build : 328 pages HTML, parité EN/FR 163/163, sitemap 326 URLs / 0 doublon.
- `bash scripts/test_build.sh` — exit 0 (« 328 pages », « 11/11 URLs OK »).
- `python3 scripts/e2e_chantier30.py` — **109/109** (dont porte hero-cta
  chantier 51 : scan + tarifs publiés visibles ×2 locales ; compteur
  glossaire 50 ; lien home→NIST IR 8547 ×2 ; reveal 8 pages).
- Débordements mesurés au DOM (Playwright) : body 0 px à 390/500/768/1440,
  EN+FR, hero inclus.
- **VLM (z-ai vision, captures 1440/390)** — trois passes. Défauts trouvés par
  le VLM puis **corrigés** :
  1. carte « cryptanalyse IA » dupliquée (sections 01 et 02) → remplacée par
     la carte FAQ en 01 ;
  2. hero coupé à 390 px (« POST-QUANTUM » = 480 px mesuré > viewport) →
     token mobile du référent appliqué (2.5rem ≤ 500 px, doc v23 §1.1) ;
     l'ancienne mise en cache CSS (clamp min 4.6rem) masquait l'écart entre
     le CSS et le token documenté ;
  3. virgules des lignes 2 du hero (descendantes en conflit à interlignage
     0.7) → supprimées ;
  4. widget vision pointait vers la note Zero Trust (hors sujet sur une
     home PQC) → note inventaire cryptographique ;
  5. grille 3+1 avec cellule orpheline (section normes) → convention du
     site appliquée (cards-2 pour 2 et 4 cartes) ;
  6. rail produits en double de la section « reste du programme » + bande
     vide → rail retiré de la home (vit sur /products).
  Scores finaux : EN 1440 — 4/4/4~5/4/4, « no orphan/empty cells detected » ;
  FR 1440 — 4/4/5/4 ; EN 390 — 3/3/4/3 (densité mobile, composants du
  système, non bloquant).
- Artefacts : `qa/chantier55/capture/` (9 PNG + manifeste),
  `qa/chantier55/vlm/*.json` (passes VLM).

## Limites / files d'attente (non bloquant, protocole clone)

- Les deux widgets blog (hero + vision) sont la signature v23 (SCR-004/006) ;
  le VLM les lit comme du « bruit » — gouvernés par le protocole, pas de
  changement ad hoc.
- Densité mobile de la timeline (composant partagé use-list) — idem.
- L'image du bloc recrutement et le contraste du CTA secondaire du hero sur
  vidéo claire — existants, au backlog design (chantiers 33/34).
- Le méga « Post-Quantum » au-dessus d'un hero très clair : panel translucide
  mesuré du référent ; à réévaluer si le protocole clone l'exige.

## Vérification production (2026-12-06, post-push 504d541)

- Déploiement Vercel observé ~2 min après le push : titre home
  « Post-quantum cryptography, engineered | Harch Security » en ligne.
- 10 URLs production vérifiées 200 : /en/, /fr/, /en/pqc, /en/pqc-scan,
  /en/pqc-assessment, /en/pqc/standards, /favicon.svg (nouveau Lattice-H
  servi), /assets/og-default.png (régénéré), /sitemap.xml, /robots.txt.
- DOM production : logo lattice dans la nav, hero POST-QUANTUM, méga
  Post-Quantum (centre + scan), 6 sections numérotées + « Why the schedule
  moved », meta description et og:image:alt PQC — tous vérifiés.
- VLM production (live-home-en-1440, capture 1440) : **PASS** — 4/4/4/4,
  « No clipped text, no empty grid cells, no broken images ». Trois notes :
  (1) les deux widgets blog empilés — signature v23 (SCR-004/006),
  gouvernés par le protocole clone ; (2) « paragraphe tronqué » — faux
  positif vérifié au DOM (phrase complète : « …backed the call the same
  day. ») ; (3) répétition scan/tarifs entre hero et section 05 — entonnoir
  de conversion volontaire (chantier 51).
- Captures : live/live-home-en-1440.png, live/live-home-en-390.png.
