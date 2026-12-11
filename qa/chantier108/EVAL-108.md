# Chantier 108 — Évaluation globale de l'expérience Harch Security

Date : 2026-12-11 · Mandat fondateur : « une véritable évaluation globale du site »
— toutes les familles de pages, tous les composants partagés, toutes les
interactions, desktop/tablette/mobile, performances, accessibilité, cohérence
visuelle entre pages, cohérence EN/FR, liens et destinations réels —
« identifier les défauts qui dégradent réellement l'expérience, puis les
traiter par priorité ».

Règle fondateur appliquée : jamais améliorer un chiffre de QA au détriment de
la qualité réelle. Chaque allégation tranchée par mesure. Chantier 107
conservé comme base validée — rien n'a été détruit pour recommencer.

---

## 1. Périmètre couvert

| Axe | Couverture | Outil |
|---|---|---|
| Familles de pages | 15 familles (home, produits×39, glossaire×51, PQC×12, services×10, industries×9, solutions×8, blog×8, partenaires, 27 pages racine) | inventaire + rendu |
| Composants partagés | header verre, footer+sociaux, recherche, nav overlay, thème, advisory, to-top, carrousel, rotor, reveal, index /0.x, scène iso, m1-m4, f88, v26-*, cform, est, gl, blog, lib, jr, sec-chips, xp | batterie interactions |
| Rendu | 332 pages × 3 viewports (1600, 768, 390) = **996 chargements** | `eval108_render.py` |
| Liens réels | 25 638 liens internes + 32 externes testés HTTP + ancres + hreflang + canonical + sitemap | `eval108_links.py` |
| Accessibilité | 334 pages : 15 contrôles statiques + contraste des tokens | `eval108_a11y.py` |
| Parité EN/FR | 167 paires : structure, liens, images, descriptions, fuites de langue | `eval108_parity.py` |
| Interactions | 51 tests cliquables/frappe sur les 20+ systèmes interactifs | `eval108_interactions.py` |
| Performances | poids par page, timings, polices, requêtes (996 passes) | rendu + perf |
| Cohérence visuelle | 52 captures (37 EN, 15 FR/mobile/sombre) + boucle VLM 2 subagents | `capture_108.py`, `vlm_108.py` |
| Adjudication | chaque allégation VLM re-mesurée au DOM | `measure_108.py` |

## 2. Ce que l'évaluation a trouvé de SAIN (base 107 confirmée)

- **0 erreur console, 0 pageerror, 0 réponse 4xx, 0 requête échouée** sur les
  996 chargements, les trois viewports, les deux locales.
- **0 débordement horizontal** sur les 332 pages à 768px et 390px (la question
  « 390 seulement ne prouve rien » est close : c'est mesuré partout).
- **0 lien interne cassé** sur 25 638 liens ; hreflang/canonical exacts ;
  sitemap 332 URLs 0 doublon, bidirectionnel.
- **Accessibilité de base intégralement verte** : lang, titres, descriptions,
  viewport, 1 h1, hiérarchie sans saut, alt sur toutes les images, skip-link
  sur les 334 pages, noopener partout, aucun tabindex positif, médias
  décoratifs cachés.
- **Contraste AA vérifié par calcul** : ink-1 16,12:1 · ink-2 8,65:1 ·
  ink-3 4,89:1 (le correctif chantier 101 tient) · acid/encre 11,53:1.
- **Parité structurelle EN/FR** : 167/167 paires, images identiques,
  descriptions traduites, liens symétriques (switcher excepté, par design).
- **Performances** : p50 71 Ko/page, p90 73 Ko, p50 169 ms (serv. local),
  polices auto-hébergées sous-ensembles 56 Ko, JS 29 Ko, zéro tiers.
- **Interactions** (après correctifs) : 51/51 — le formulaire contact
  multi-étapes, l'estimateur, les 4 modules plateforme, le glossaire, le
  blog, les wizards, les tablists, le tri, la copie de preuve, le theme
  toggle persistant, l'advisory persistant, le carrousel (flèches, chips,
  balayage tactile), le rotor (borné à la visibilité du hero — comportement
  voulu), le changement de langue conservant la page.

## 3. Défauts réels trouvés — et corrigés (par priorité)

### P0/P1 — cassaient réellement l'expérience

1. **La recherche n'ouvrait JAMAIS, et verrouillait la page** (334 pages).
   Mesure : clic sur la tuile loupe → panneau `display:none` (le CSS exige
   `.is-open` que le JS ne posait jamais ; il ne basculait que l'attribut
   `hidden` de la racine), `body.overflow=hidden` posé, focus jamais attéri
   (mesuré `activeElement = BUTTON.hdr-tile`), **Échap mort** (écouteur sur la
   racine, hors portée du focus) → page figée sans issue. Correctif : le JS
   pose/retire `is-open` sur panneau+backdrop, Échap écouté au niveau
   document tant qu'ouvert. Re-mesure : panneau `block`, focus au champ,
   12 résultats « quantum », Échap restaure le scroll.
2. **Graphe m2 (plateforme) : 79 arêtes invisibles** — `stroke:none` mesuré
   sur les 79 lignes : les règles `.mod-edge*` avaient été perdues par la
   lignée CSS (elles existent encore dans `main_old_99.css.bak`). Correctif :
   règles restaurées aux tokens courants. Re-mesure : tracé (première arête
   du chemin actif en acide), clic d'arête → panneau de preuve.
3. **Filtre des solutions inopérant** — le JS pose `.is-hidden` que plus
   aucune règle CSS ne définissait : les 8 cartes restaient affichées. Mesure
   post-correctif : 5 masquées, 3 visibles, chip active.
4. **Sommaire de pages détail non stylé** — le JS pose `nav.toc` (7 liens
   avec spy de sections) sur ~140 pages (articles blog, pages produit) ;
   aucune règle `.toc` : rendu brut, statique, pleine largeur, APRÈS le
   footer. Confirmé aussi par le VLM (« liens bruts hors gouttière »).
   Correctif : rail flottant fixe discret (176px, masqué <1280px).
5. **Lien social GitHub mort** — `github.com/harchsecurity` → 404 réel
   (GitHub est autoritaire) ; l'organisation réelle est HarchCorp (le dépôt
   lui-même vit dedans). Corrigé vers `github.com/HarchCorp` (200).

### P2 — dégradations réelles

6. **Boutons-dots de l'assistant v26 sans nom accessible** (solutions +
   get-started, EN/FR) — boutons vides. Corrigés : « Step 1 of 2 / Étape 1
   sur 2 », etc.
7. **Scroll-cue du hero pointant une ancre inexistante** — `href="#facts"`
   alors que la bande des faits porte `id="figures"` : cue mort. Corrigé.
8. **Six rangées du graphe d'exposition « boutons » inertes** (home) —
   `role="button" tabindex="0" aria-label` sans aucun couplage DistBars
   (aucune page ne les couple) : promesse d'interactivité fausse, mensonge
   aux lecteurs d'écran. Corrigé : rangées inertes (attributs retirés).
9. **Citations NSA tronquées** (6 occurrences EN/FR : pqc/ai, faq, timeline)
   — `…/Article-View/Article/` sans identifiant. Remplacées par le communiqué
   réel vérifié : « NSA Advises Immediate Transition to Post-Quantum
   Cryptography… » (2 déc. 2026, PP-26-4956, Article/4662430).
10. **Fallback JPEG des cartes inexistant** — `<img src="…-card.jpg">` pour
    des fichiers jamais générés (seul le WebP existe) : image cassée pour les
    navigateurs sans WebP. Fallback redirigé sur le still d'origine.
11. **Étiquette inversée du bouton de fermeture de recherche** —
    « Open search » sur le bouton CLOSE (334 pages). Corrigée (« Close
    search » / « Fermer la recherche »).

### P3 — documentés, non corrigés (pas de dégradation d'expérience)

12. **Titres doublés** — « …| Harch Security | Harch Security » (platform,
    scanner). Corrigés aussi (micro-correctif sûr).
13. **fr/platform : simulation produit en anglais** — l'anglais provient de
    l'artefact épinglé réel `ecnull_case.json` (mesuré). Décision de
    provenance assumée : les charges utuelles enregistrées restent dans leur
    langue d'enregistrement ; à trancher avec le fondateur si la traduction
    du « chrome » de simulation est souhaitée.
14. **~11 Mo de vidéos jamais référencées dans dist/** (real-dunes 7 Mo,
    real-dust-phoenix 3,5 Mo, ambient-* 250 Ko — seuls leurs stills sont
    utilisés). Hygiène de déploiement, zéro impact utilisateur.
15. **4 tables registre sans `<th>`** (method, proof × 2 locales) — tables
    clé/valeur ; gain d'accessibilité marginal.
16. **Liens X/LinkedIn non vérifiables depuis le bac à sable** (authwall 200
    côté LinkedIn, 404 bot côté X) — laissés tels quels (déclarés réels par
    le fondateur) ; seul GitHub était vérifiable et a été corrigé.

## 4. Allégations VLM tranchées par mesure (protocole 107)

~40 allégations des deux subagents VLM, toutes re-mesurées. **Réfutées** :
cartes « Three ways » absentes (3/3 présentes et visibles — artefact de
viewport), console « Services by stage » illisible (ink-3 sur papier, 4,89:1),
« Sectors profiled » trop faible (même mesure), bande noire STATUS (aucun
élément), chaîne « Assessment18 » collée (aucun élément tel), ticker illisible
(composant introuvable tel que décrit — chrome validé 106), H2 collés (96px de
padding de section mesurés), lien advisory rogné à 390 (tient : right=319 ≤
390, sw==cw), advisory sombre acide-sur-crème (lien encre 16:1 sur crème),
« Orchestrat… » tronqué (réfuté déjà en 107 par scrollWidth). **Confirmée** :
le sommaire brut (nav.toc) — corrigé. Le footer n'était visible sur aucune
capture (viewport) — audité par ailleurs : liens mesurés, pilules conformes
(107).

## 5. Écarts assumés

- La barre d'action mobile « recouvrant le bas » (2 captures) : artefact de
  capture statique ; `padding-bottom` présent, aucune allégation ne survit au
  scroll réel.
- Le contraste du hero sur zones photo claires : chrome préexistant validé
  en 106 (scrims mesurés .45/.74).
- Les VLM moyennes (7,4-7,5/10) ne mesurent pas un défaut : elles mesurent
  la sévérité d'une grille exigeante sur des captures de viewport ; seules
  les anomalies CONCRÈTES ont été suivies, et presque toutes réfutées.

## 6. Batteries (post-correctifs, build définitif)

- `bash scripts/test_build.sh` : **OK** — 336 pages, parité 167+167, sitemap
  332/0 doublon, 13/13 URLs.
- `scripts/eval108_render.py` × 6 passes : **996 chargements, 0 erreur, 0
  4xx, 0 débordement** (une passe mobile interrompue par un crash de
  navigateur d'épuisement mémoire — re-passée seule : propre).
- `scripts/eval108_interactions.py` : **51/51**.
- `scripts/eval108_links.py` : 0 cassé, 0 ancre morte, 0 asset manquant,
  hreflang/canonical exacts (404 excepté, par design), sitemap bidirectionnel.
- `scripts/eval108_a11y.py` : 0 violation sur les 15 contrôles ; contraste AA
  intégral.
- `scripts/eval108_parity.py` : 167/167 ; aucune fuite de traduction hors
  provenance artefact.

## 7. Verdict

Le Chantier 107 avait livré une reproduction visuelle fidèle et une base
saine ; l'évaluation 108 confirme la solidité structurelle (liens, parité,
rendu, accessibilité de base, performances) — et a mis au jour **cinq
ruptures fonctionnelles réelles qui s'étaient glissées dans la lignée CSS/JS**
(recherche, arêtes m2, filtre solutions, sommaires, lien GitHub) : exactement
la catégorie « visuellement fidèle ≠ fonctionnel » que le fondateur
soupçonnait. Ces cinq ruptures sont corrigées et re-mesurées ; le reste est
documenté, priorisé, ou réfuté par mesure.
