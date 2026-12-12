# QA-REPORT-113 — CHANTIER 113 « PRIORITY-FIRST VISUAL EXPERIENCE »

> Rapport final. Protocole : captures réelles → analyse VLM → implémentation →
> vérification VLM → gel par vague. Signature Vitalcheffe, poussée PAT,
> vérification production. **Verdict global : PASS.**

## 0. Ce que ce chantier a changé de méthode

Le chantier 112 avait réparti l'effort média sur tout le site. Le 113
inverse : **la home et les premières pages du parcours reçoivent
l'excellence d'abord, la profondeur ensuite, par vagues contrôlées**
(A : home, B : Tier 2, C : parcours commercial). Aucune campagne
d'acquisition indiscriminée. Zéro photographie forcée — les pages
conversion/instruments restent typographiques par décision documentée.

## 1. Matrice de priorité 356 pages (livrable 1)

`priority-matrix.md` + `.json` (générés par script, mesures de liens réelles).

| Tier | Pages | Contenu | Vague |
|---|---|---|---|
| 1 | 1 | home | **A — gelée, VLM PASS** |
| 2 | 16 | platform, proof, pqc-scan, pqc-assessment, get-started, method, contact, crypto-intelligence, pqc, products, solutions, services, industries, demo, pricing, blog | **B — gelée, VLM PASS** |
| 3 | 84 | 45 produits, 8 solutions, 11 services, 10 industries, 11 PQC, 4 partenaires, resources | **C (cœur) — gelée ; 38 pages produits profondes → D** |
| 4 | 22 | 8 articles + 14 pages de soutien | E — fonctionnelles, pas de défaut identifié |
| 5 | 55 | 50 glossaire + 5 légal/structurel | F — système de couvertures par catégorie assumé |

Critères (aucune statistique de trafic inventée, annoncé explicitement) :
proximité de navigation + fréquence de liens home mesurée (platform 16,
proof 14, pqc-scan 10, industries 6, method 6) + importance commerciale.

## 2. Carte des parcours utilisateurs (livrable 2)

Parcours d'argent (mesuré sur les liens réels) :

- **Scan gratuit** : home hero → /pqc-scan (M5 live) → rapport → contact
- **Évaluation publiée** : home hero → /pqc-assessment (tarifs) → contact
- **Découverte plateforme** : nav 02 → /platform (M1–M4) → /proof (registre)
- **Centre de connaissances** : nav 01 → /pqc → 11 sous-pages → /blog
- **Programme complet** : nav 03–06 → hubs → sous-pages → services → contact
- **Conversion latérale** : home « signal » carrousel → articles NIST/RSA → registre

Toutes ces pages Tier 1–2 sont visuellement validées (vagues A–B).

## 3–4. Audit global des images répétées (livrables 3–4)

`duplicate-audit.md` + `.json` — 356 pages scannées, 102 fichiers hashés
(dHash + aHash 64 bits), 40 assets logiques, usage par page EN/FR mappé.

Constats : (a) 8 réutilisations hub→article (saines par conception) ;
(b) 8 couvertures par catégorie du glossaire (système délibéré, Tier 5) ;
(c) **défaut réel : `cat-cloud.jpg` ≡ `hero-datacenter.jpg` (dHash d=0,
même photo, 6 pages sans rapport) + ligne de crédit vide** — FERMÉ en
vague B (remplacement + suppression) ; (d) triple stills fibre quasi
identiques sur la home (d=1–6) — FERMÉ en vague A ; (e) 36 fichiers
média morts — **supprimés** (liste : `dead-media-removed.json`), récupérables
par git.

## 5. Plan d'allocation média unique Tier 1–2 (livrable 5)

| Slot | Asset unique | Statut |
|---|---|---|
| Home hero | vidéo IBM Quantum System Two (CC BY 3.0) | conservé (validé 106–112) |
| Home carrousel ×3 | couverture NIST wide + couverture RSA + archive B&W « register » (PD) | **neuf — Wave A** |
| Home interlude 1 | installation cryostat IBM System One — Fraunhofer (CC BY 2.0) | **neuf — Wave A** |
| Home interlude 2 | câblage en baie (Jemimus, CC BY 2.0) | **neuf — Wave A** |
| crypto-intelligence hero | Enigma macro (CC BY-SA 2.0) | **neuf — Wave B** (remplace le doublon) |
| Hub PQC hero | piège à ions doré NIST (PD) | **neuf — Wave B** |
| Platform hero | brassage réseau (112) | conservé, VLM PASS |
| Blog hub ×8 | couvertures d'articles (112) | conservé, motif sain |
| Tier 2 sans photo | pqc-scan, proof, pricing, contact, demo, get-started, method, hubs | **décision documentée : typographie/instruments** |

Règle appliquée : une image ≠ une page sans raison éditoriale ; les
couvertures d'articles affichées sur leurs propres cartes carrousel =
connexion éditoriale délibérée (clause « clear editorial reason »).

## 6–7. Avant/après home et Tier 2 (livrables 6–7)

- Home : `evidence/before/` (5 vues, VLM avant : « monotonie, 1–2 photos,
  carrousel-bug ») vs `evidence/after/` (5 vues, VLM final : **PASS**,
  « une structure de page reconnaissable, pas un champ uniforme »).
- Tier 2 : `evidence/waveB/` (22 chargements, 0 console) — crypto-hero et
  pqc-hero avant/après documentés dans `wave-b-report.md`.

## 8. Sources et licences (livrable 8)

- `site/src/harch/data/media_credits.json` — **39 images** (4 familles
  nouvelles ce chantier, entrées complètes : titre, auteur, licence, URL
  Commons, usage EN/FR) + page publique /media-credits EN/FR.
- Recherche : API Commons (extmetadata, licences vérifiées) — 3 rounds,
  ~40 candidats, QC VLM, rejets documentés dans les rapports de vague.
- Aucun média concurrent republié ; aucun hotlink ; tout hébergé localement.

## 9. Rapports par vague (livrable 9)

`wave-a-report.md` · `wave-b-report.md` · `wave-c-report.md` — chacun :
modifications, médias acquis (avec rejets), contrôles VLM par round,
correctifs, gel. Vagues D/E/F explicitement reportées avec justification.

## 10. Pages en attente d'enrichissement (livrable 10)

- **Wave D** : 38 pages produits profondes (au-delà des 7 en vedette nav),
  7 solutions restantes, 10 services restants — aucune n'a de défaut
  bloquant ; enrichissement diagrammatique à la demande.
- **Wave E/F** : articles, glossaire, légal — fonctionnels et professionnels ;
  le système de couvertures par catégorie du glossaire est un choix assumé.
- Point unique de la home : tronçon « Laboratoire → api_ecdsa_p2 » (le plus
  calme visuellement — noté non bloquant par le VLM).

## Vérifications finales (post-vague C, build propre)

- `test_build.sh` : **OK** — 358 pages HTML, parité EN/FR 178/178, sitemap
  354 URLs 0 doublon, 13/13 URLs servies, assets critiques présents.
- 0 erreur console sur toutes les captures (3 viewports, EN+FR).
- Audit de doublons re-joué : 0 référence non résolue ; média mort purgé
  (36 fichiers) ; la home ne référence plus AUCUN still fibre.
- `.viz-clbl` text-anchor:middle : correctif transversal vérifié VLM.

## Chiffres du chantier

- Images acquises : **6 familles réelles neuves** (2 interludes, register
  archive, NIST wide, Enigma, ion-trap) — toutes sous licence libre
  vérifiée (CC BY/CC BY-SA/PD), toutes QC VLM.
- Images remplacées : hero crypto-intelligence (doublon), 3 stills carrousel.
- Fichiers morts supprimés : 36 (+ 3 du doublon hero-datacenter).
- Diagrammes originaux créés : 2 (+ 1 grille isométrique gravée sur 45 pages).
- Pages visuellement revalidées par VLM : home (5 rounds), 6 Tier 2 en
  détail, 3 Tier 3 cœur — toutes PASS.
- Ergonomie : zéro régression (routes, parité, navigation intacts).

## Vérification production (post-push 7858ee3 — harchsecurity.tech)

- Poussée PAT : `dece0df..7858ee3 main -> main` (2 commits signés
  Vitalcheffe : 560aeac feat + 7858ee3 qa).
- Déploiement Vercel confirmé : /en/ → 200.
- **13 médias neufs sondés → tous 200** : interlude-quantum (base/-960/-640),
  interlude-cabling (×3), crypto-hero (×2), pqc-hero (×2),
  blog-nist-8547-wide (×2), signal-register (.jpg + -card.webp).
- Média mort confirmé 404 en production : hero-datacenter (×2),
  still-fiber-03, still-quantum-04.
- Vidéo hero en lecture sur le live : readyState 4, w=1280, paused=false.
- 2 interludes présents dans le HTML servi ; **chargement de la photo
  interlude prouvé dans le navigateur** (img complete=true,
  naturalWidth=1600, variant 960w servie) — un premier échec VLM sur
  capture full-page était un artefact lazy-load (images `loading=lazy`
  non chargées hors viewport lors de la capture), réfuté par la capture
  viewport réel + état de chargement mesuré.
- 0 erreur console sur le live.
- VLM live : hero **PASS** · interlude **PASS** (« photographie visible en
  plein écran, bien chargée, eyebrow/déclaration/crédit lisibles »).

**Verdict live : PASS — le chantier 113 est accepté en production.**
