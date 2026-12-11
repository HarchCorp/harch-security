# Chantier 108 — Synthèse VLM « cohérence inter-pages », groupe EN desktop

- **Périmètre** : 37 captures desktop EN (1600×900, viewport, pli inclus) — `qa/chantier108/captures/en-*.png`
- **Harnais** : `scripts/vlm_108.py en` → sorties individuelles `qa/chantier108/vlm/<capture>.vlm.json` + `vlm_synthese_en.json` (37/37 analysées, 0 erreur ; reprise sur erreur 429 via driver local `run_rest.py`).
- **Moyenne générale** : **7,47 / 10** — min 5 (en-services, en-products-mid), max 9. Onze captures ≥ 8,5 ; six ≤ 6,0.
- **Date** : 2026-… (audit du 11/12, session VLM terminée).

> ## ⚠️ Règle d'adjudication — lire avant toute action
> Le VLM **peut se tromper** (précédent chantier 107 : 10 allégations réfutées par mesure). **Rien ci-dessous n'est une vérité absolue** : chaque allégation est marquée **« à vérifier par mesure »** (AVPM). Les familles les plus exposées aux faux positifs — **texte tronqué, chevauchement, élément non stylé, colonne vide** — sont précisément celles qui dominent ce rapport. Trois vérifications rapides ont déjà été faites par inspection source/méthode (voir §Adjudications rapides) : une allégation réfutée, une confirmée, un gros artefact de capture identifié.

---

## a. Tableau — capture → note /10 → anomalies (résumé court)

| Capture | /10 | Anomalies signalées par le VLM (résumé) |
|---|---|---|
| en-home | 7,5 | ticker mono gris sur vidéo sombre illisible (×2 lignes) ; coquille « ADVISOIRY » **(réfutée, voir §Adjudications)** ; assemblage flèches des 2 CTA jumeaux incohérent |
| en-home-mid | 7 | rangée de compteurs (87·18·173…) rognée verticalement en haut ; carte carrousel droite texte tronqué (« Cryptograp… ») — *probable peek de carrousel* |
| en-products | 7 | carte 5 « Orchestrati… » tronquée ; label carte 1 « Discovery » décentré ; chevrons collés aux cartes 3-4 ; lien advisory fondu dans la phrase |
| en-products-mid | **5** | titre display géant masqué par le header + bloc flouté à droite du logo ; numéros /0.4 /0.5 collés aux titres géants ; souligne épaisse jusqu'au bord droit |
| en-product-xdr | 7 | légende mono ~illisible sous l'illustration hero ; bande noire verticale collée au bord gauche (bloc STATUS) ; « Orchestrat… » tronqué + chevrons débordants (chaîne) |
| en-product-xdr-mid | 6 | paragraphe hero recouvert par le header collant (H1 masqué) ; trou vertical ≈230 px ; footer non vérifiable |
| en-solutions | 8 | carte STATUS pleine largeur débordant la gouttière (bord à x≈0) ; grande zone vide en bas sans fermeture ni footer |
| en-services | **5** | items « Services by stage » gris sombre sur fond noir quasi invisibles (anomalie majeure) ; item 1 sans hairline et décalé ; métrique « 10 SERVICES · 5 STAGES » gris clair sur crème ; panneau coupé en bas |
| en-services-mid | 6 | bloc « SERVICES INVOLVED » + chips passant sous le header (moitié masquée/floutée) ; colonnes tronquées par le header |
| en-industries | 6,5 | « Sectors profiled » : gris très faible sur noir ; panneau tronqué en bas sans padding ; hero déséquilibré (colonne gauche vide, titre à mi-hauteur) ; label désaligné |
| en-blog | 9 | pastille grise débordante sur la flèche de « Contact us » (incohérence boutons jumeaux) — seul défaut réel |
| en-blog-article | 6,5 | traînée grise floue derrière le logo (header) ; sommaire « 1. / 2. » gris clair peu lisible ; colonne article étroite ~270 px + moitié droite vide ; vide ≈150 px sous « View all » |
| en-blog-article-mid | 6 | texte d'article visible/translucide à travers le header + bloc grisé flou ; moitié droite entièrement vide sur toute la hauteur |
| en-glossary | 9 | élément sombre « entamé » au bas de capture (non concluable — pli) — sinon rien |
| en-resources | 6,5 | pastilles rouges de catégorie (●BLOG) chevauchant labels/titres (cartes 2-5) ; descriptifs de cartes soulignés comme des liens ; cartes coupées au pli |
| en-platform | 9 | zones vides ≈90-120 px autour du manifeste (marginal, degré de certitude moyen) — sinon AUCUN |
| en-platform-mid | 6 | grand titre derrière le header flottant ; « The stratified chain — 77 to 81 » rendu en texte brut collé (« Assessment18 impacts ») ; grands vides |
| en-method | 8 | écart anormal ≈90 px entre les 2 CTA du hero + flèche détachée ; moitié droite de l'intro vide |
| en-method-mid | 6,5 | carte PHASE 3 sous le header (titre masqué) ; titre « What you receive, per type of work » gris clair — contraste insuffisant |
| en-proof | 9 | minuscule initiale de paragraphe « every M1–M4 module… » **(confirmée par source)** — sinon AUCUN |
| en-pricing | 8 | colonne de texte étroite + vide vertical excessif ≈200 px ; texte du CTA serré au bord gauche |
| en-pricing-mid | 6,5 | header masquant « Engagement estimator » + bande grise floue ; lien « Reset » brut souligné chevauchant une hairline ; vide ≈200 px avant « Engagement models » |
| en-contact | 9 | largeurs de cartes « Channels » hétérogènes (mineur) — sinon rien |
| en-about | 6,5 | H2 collés aux paragraphes (« How we work », « Language and reach ») ; colonne droite vide ≈1000 px ; hiérarchie de titres ambiguë |
| en-careers | 9 | flèche ↘ de « Contact us » flottant hors du bloc noir (asymétrie des CTA) — sinon rien |
| en-newsroom | 8,5 | compartiments flèches de tailles différentes dans le hero ; hiérarchie CTA inhabituelle (pas de vert acide, « Get started » relégué) |
| en-compliance | 8,5 | zone morte ≈200 px+ entre l'intro et « Frameworks » — sinon AUCUN |
| en-crypto-intelligence | 9 | barre verticale noire collée au bord gauche (bloc STATUS) ; bas de capture = pli, non imputable |
| en-pqc | 9 | titre de section 01 centré alors que le corps est à gauche (à confirmer) — sinon AUCUN |
| en-pqc-roadmap | 8 | sommaire « IN THIS PAGE » : liens bruts soulignés natifs + collés au bord gauche hors gouttière (élément non stylé ?) |
| en-pqc-scan | 9 | texte « click to open » coupé à mi-hauteur au bas de capture (à vérifier — probablement le pli) |
| en-pqc-assessment | 8 | bloc RESULT fortement indenté → colonne gauche vide ; affleurement gris derrière le CTA (faible certitude) |
| en-get-started | 7 | section « Three ways to move » apparemment vide de ses cartes/contenu ; sous-titre minuscules hors hiérarchie typographique |
| en-partners | 8 | flèches ↘ des 2 boutons hero détachées/décalées (tuile dépassant le bouton) ; liens de cartes « ↗ » nus sans libellé |
| en-support | 8 | colonne droite vide ≈400 px dans l'intro ; espace mort important sous les CTA |
| en-privacy | 7 | H2 « Purpose and retention », « Your rights », « Cookies » collés aux paragraphes précédents (marge quasi nulle) |
| en-terms | 7 | H2 « Use », « Trademarks », « Liability » plaqués sans marge ; dernière ligne « Liability » rognée au pli |

---

## b. Défauts récurrents / inter-pages — **à vérifier par mesure (AVPM)**

Classés par priorité (inter-pages d'abord). Sévérité **estimée** si l'allégation se confirme.

### F1 — « Contenu masqué par le header verre » (chevauchement + bloc flou derrière le header)
- **Localisation** : haut de chaque vue « -mid », derrière la barre de header (contenu flouté/gris) ; aussi « traînée grise » derrière le logo sur 2 vues top.
- **Captures** : en-products-mid, en-product-xdr-mid, en-services-mid, en-blog-article-mid, en-platform-mid, en-method-mid, en-pricing-mid (7 « chevauchements ») + en-blog-article, en-pqc-assessment (« fantômes » flous).
- **Sévérité si réel** : bloquant (titres/contenus masqués). **MAIS — verdict d'adjudication prioritaire : très probablement un ARTEFACT DE CAPTURE, pas un défaut** : les vues « -mid » sont prises après `window.scrollTo(0, N)` (`scripts/capture_108.py:85-88`) et le header est un verre `backdrop-blur` sous lequel « le contenu défile estompé dessous » **par design** (`main.css:2664-2670`). Le VLM a lu le design comme un défaut. → AVPM résiduelle légère (vérifier qu'aucun contenu réel n'est illisible au scroll en usage, hors zones estompées).

### F2 — Contraste insuffisant (gris sur noir ; gris clair sur crème)
- **Localisation** : ① panneaux noirs : panneau « Services by stage » du hero services ; panneau « Sectors profiled » du hero industries. ② crème : ticker mono bas du hero home ; sommaire d'article (1./2.) ; titre « What you receive, per type of work » (method-mid) ; métrique « 10 SERVICES · 5 STAGES » (services top).
- **Captures** : en-services, en-industries, en-home, en-blog-article, en-method-mid.
- **Sévérité si réel** : **dégrade → bloquant** sur « Services by stage » (liens de service quasi invisibles — page notée 5/10). Signal fort : les occurrences services/industries/home sont des vues top (scroll 0), pas des artefacts de pli. → AVPM : mesurer les ratios de contraste réels (accessibilité AA) de ces 5 endroits.

### F3 — Chaîne à 5 étapes : carte 5 « Orchestration » tronquée + chevrons collés
- **Localisation** : bande « THE CHAIN EVERY DOMAIN SERVES » (hub produits) et « chaîne cryptographique » (page XDR), cartes 3-5.
- **Captures** : en-products, en-product-xdr (détection double et indépendante — même libellé « Orchestrat… »).
- **Sévérité si réel** : dégrade (coupure de contenu dans le SVG). **Signal ambigu** : le chantier 92 a déjà mesuré et corrigé exactement ce point (boîte 108 u., pas 124, gap 16 — `docs/CHANTIER-92/QA-REPORT-92.md:35`) ; possible récidive sur une autre instance du composant (`viz87.py` mini vs full) ou sur-lecture VLM. → AVPM : mesurer la largeur rendue du texte « Orchestration » dans les deux instances.

### F4 — Moitié droite de page vide (prose calée à gauche)
- **Localisation** : sections d'intro/prose de pages éditoriales — colonne droite inutilisée sur toute la hauteur du bloc de texte.
- **Captures** : en-blog-article, en-blog-article-mid, en-about, en-method, en-compliance, en-support, en-terms, en-pqc-assessment (RESULT indenté), en-solutions (bas).
- **Sévérité si réel** : mineur → dégrade (déséquilibre de grille). Possible **asymétrie éditoriale volontaire** du système (le motif est constant). → AVPM : trancher intention vs bug (comparer au gabarit voulu ; probablement PAS un défaut).

### F5 — Rythme vertical : H2 collés au paragraphe précédent + grandes zones vides
- **Localisation** : ① pages légales/prose : « Purpose and retention »/« Your rights »/« Cookies » (privacy), « Use »/« Trademarks »/« Liability » (terms), « How we work »/« Language and reach » (about) — marge haute quasi nulle. ② vides inter-sections ≈150-230 px : platform, platform-mid, compliance, pricing, pricing-mid, support, solutions, get-started, product-xdr-mid.
- **Sévérité si réel** : **dégrade** (scannabilité des pages légales) / mineur (vides). Les H2 collés (3 pages, vues top) = signal réel fort ; les « vides » sur vues -mid peuvent être des sections non révélées (fade-in au scroll en 500 ms) → artefact possible. → AVPM : mesurer les `margin-top` réels des H2 légaux ; refaire les vides avec animations désactivées.

### F6 — Assemblage incohérent des flèches de boutons (tuile flèche détachée/décalée)
- **Localisation** : duos de boutons jumeaux des hero (CTA + secondaire) — flèche dans une tuile tantôt intégrée, tantôt détachée/flottante, tailles différentes.
- **Captures** : en-home, en-blog, en-careers, en-method, en-newsroom, en-partners, en-contact, en-pricing (texte serré à gauche).
- **Sévérité si réel** : mineur. Fréquence élevée (8 pages) mais perception pixel du VLM à prendre avec prudence. → AVPM : screenshot zoomé d'un duo de boutons ; si une seule variante de composant existe, la plupart de ces allégations tombent.

### F7 — Bande noire verticale collée au bord gauche du viewport (blocs STATUS)
- **Localisation** : bord gauche x≈0, hauteur du bloc STATUS — en-product-xdr (~y=580-750), en-crypto-intelligence (toute la hauteur du bloc).
- **Sévérité si réel** : dégrade (élément orphelin qui casse l'alignement). Deux pages → même composant probable. → AVPM.

### F8 — Sommaire « In this page » rendu cru (liens bruts, hors gouttière)
- **Localisation** : sommaire de pqc-roadmap (collé au bord gauche extrême, soulignements natifs) ; sommaire d'article blog (gris pâle).
- **Sévérité si réel** : dégrade. Nuance : le composant est stylé dans le code (`nav.f88-toc`, `build_pqc.py:341-348`) et prévoit un état no-JS « liens statiques classiques » — l'état capturé peut être l'état scrollspy non activé. → AVPM : rendre la page avec JS activé et délai plus long.

### F9 — Éléments de lien isolés non stylés
- **Localisation** : lien « Reset » (estimateur de tarifs, plaqué sous le CTA, chevauchant une hairline) ; liens « ↗ » nus sans libellé (bas des cartes « Partner programs »).
- **Captures** : en-pricing-mid, en-partners.
- **Sévérité si réel** : mineur. → AVPM.

---

## c. Défauts UNIQUES les plus graves (AVPM)

1. **en-platform-mid — « The stratified chain — 77 to 81 » rendu en texte brut collé** : « 77**Discovery**authorized runs… », « 79**Assessment**18 impacts… » — numéros/noms/descriptions collés sans séparateur ni grille, « Assessment18 » avalé. **Bloquant si réel** (liste illisible). Soupçon d'artefact : module à montage différé (index au scroll) non exécuté en 500 ms — même famille que F5②. → AVPM en priorité absolue.
2. **en-resources — pastilles rouges chevauchant labels + descriptifs soulignés** : sur cartes 2-5, les badges ●BLOG mordent sur les titres soulignés, et tous les descriptifs sont soulignés comme des liens. Dégrade fort si réel (hub illisible). → AVPM.
3. **en-get-started — section « Three ways to move » vide de son contenu** : grands vides au-dessus/dessous d'un paragraphe seul ; les cartes « Three ways » attendues sont absentes. Bloquant si réel (contenu manquant) ; probable pli/révélation différée. → AVPM.
4. **en-industries — hero déséquilibré** : colonne gauche vide sur toute la hauteur du panneau droit (titre à mi-hauteur) + panneau noir tronqué en bas sans padding de fermeture. Dégrade si réel. → AVPM.
5. **en-home — coquille « ADVISOIRY »** : **réfutée par mesure** (voir §Adjudications) — VLM a mal lu le bandeau. Rien à corriger.
6. **en-proof — minuscule initiale** « every M1–M4 module… » : **confirmée par mesure** (`build_v4.py:1410`) — micro-défaut de contenu, correction triviale.
7. **en-pqc-assessment — bloc RESULT décalé** : indenté d'une colonne, laissant la colonne gauche vide (alignement rompu entre sections de même nature) + affleurement gris douteux derrière le CTA. Dégrade si réel. → AVPM.
8. **en-blog-article — traînée grise floue derrière le logo** (dans le header) : probablement le même blur verre que F1 → AVPM avant toute correction.

---

## d. Familles PROPRES (« AUCUN » défaut structurel — notes 8,5-9)

Le VLM répond explicitement « AUCUN chevauchement / troncature / carte cassée / lien brut / colonne vide / contraste illisible » sur :

- **Glossaire** (en-glossary, 9) — recherche, chips lettres/familles, tout conforme.
- **Plateforme — haut** (en-platform, 9) — manifeste + chrome propres.
- **Preuve** (en-proof, 9) — registre sha256, tableau mono impeccable (hors la micro-coquille confirmée).
- **Contact** (en-contact, 9) — formulaire multi-étapes, cartes Channels.
- **Carrières** (en-careers, 9) — hero + cartes Details.
- **Crypto-intelligence** (en-crypto-intelligence, 9) — hors la bande noire F7.
- **PQC hub + scan** (en-pqc 9, en-pqc-scan 9) — landing et outil de scan propres.
- **Blog index** (en-blog, 9) — un seul défaut mineur (pastille flèche).
- **Newsroom** (8,5) et **Conformité** (8,5) — quasi parfaites (une zone morte sur compliance).
- Et dans une moindre mesure (8) : solutions, method, pricing, pqc-roadmap, pqc-assessment, partners, support.

**Familles fonctionnellement propres mais pénalisées par un unique défaut récurrent** : pages légales (privacy/terms → F5), hubs à cartes (products/xdr → F3).

---

## Adjudications rapides déjà faites (lecture source / méthode — hors mesure navigateur)

| Allégation VLM | Vérification | Verdict |
|---|---|---|
| « ADVISOIRY » coquille (en-home) | `rg "ADVISOIRY"` sur tout le dépôt : introuvable ; source = `k = "Advisory"` (`template.py:474`) | **RÉFUTÉE** — mauvaise lecture du bandeau uppercase par le VLM |
| Minuscule « every M1–M4… » (en-proof) | trouvée à `build_v4.py:1410` (builder vivant, cf. `scripts/test_build.sh`) | **CONFIRMÉE** — vrai défaut de contenu |
| Chevauchements header/contenu (7 vues -mid) | `capture_108.py:85-88` : `scrollTo(0,N)` puis capture viewport ; `main.css:2664-2670` : header verre `backdrop-blur`, contenu « estompé dessous » par design | **TRÈS PROBABLEMENT RÉFUTÉE** (artefact de capture / design assumé) — reste AVPM résiduelle |
| « Tronqué en bas de capture » (glossary, contact, terms, pqc-scan, crypto-intel, blog, pricing-mid, get-started…) | captures = viewport 900 px, pas full-page | **ARTEFACT DE PLI** — non imputables à la page (le VLM le reconnaît lui-même le plus souvent) |
| Compteurs home-mid « rognés verticalement » | scrollTo(1600) coupe un élément en haut du viewport | probable artefact — AVPM légère |
| « Orchestration » tronqué (×2) | chantier 92 a déjà mesuré/corrigé cette géométrie (`QA-REPORT-92.md:35`) | NON TRANCHÉE — AVPM obligatoire (récidive possible sur l'instance mini) |

---

## Recommandations de vérification (ordre proposé)

1. **F2 contraste** — mesurer les ratios réels des 5 occurrences (services by stage, sectors profiled, ticker home, sommaires gris) : c'est la famille au meilleur rapport sévérité/crédibilité.
2. **U1 stratified chain** (platform-mid) et **U3 three ways** (get-started) — re-capturer avec délai d'animation long / `prefers-reduced-motion` : si le contenu apparaît, artefact ; sinon vraie casse.
3. **F3 Orchestration** — mesurer la largeur du texte rendu sur les deux instances de la chaîne.
4. **F5 H2 collés** — mesurer les marges réelles sur privacy/terms/about (3 pages concordantes, vues top : forte crédibilité).
5. **F7 bande noire STATUS** — inspecter le composant pleine-largeur (2 pages concordantes).
6. **Captures complémentaires** : aucune capture ne montre le footer (viewport 900 px, pages hautes) → l'audit VLM ne couvre ni colonnes de footer, ni pilules LINKEDIN/X/GITHUB, ni signature. Prévoir des captures dédiées bas-de-page avant de conclure sur le « chrome » global.

*Résumé exécutif : système visuel globalement cohérent (moyenne 7,47/10, aucune page < 5). Les notes basses (5-6) des vues « -mid » proviennent majoritairement d'un artefact de capture (header verre + scroll), déjà documenté ici. Les vrais candidats défauts à mesurer en priorité : contraste des panneaux sombres (services/industries), « Orchestration » tronqué, H2 collés des pages légales, et les 3 uniques graves (stratified chain collé, resources chevauchant, get-started vide).*
