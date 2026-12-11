# Chantier 107 — « The Second Palantir Pass » : les 10 nouvelles captures copiées, contenu 100 % réel

Date : 2026-12-11 · Mandat fondateur : « copy all of this » — 10 captures
palantir.com nouvelles (upload/IMG_0041.png → IMG_0050.png), spec VLM
d'implémentation `research/palantir/analysis/second-intake/PATTERN-SPEC.md`
(10 patterns + GAP LIST, 6 directives copiables).

Ligne rouge tenue : la FORME est copiée, le contenu est celui du dépôt —
GROUPS réels de `content/site_data_products1.py` (7 familles, numérotation
/0.1 → /0.7 identique au hub /products), compteurs réels de
`viz87.facts_band_data()` (87 actifs, 18 impacts, 173 chemins, 69 contraintes,
37 packages, 2 relations), 5 couches réelles de `viz87._STEPS`, connecteurs
réels lus dans `cbom__reference.json` (adapter-source-code, engine-scan
v0.2.3). Aucun chiffre, client, témoignage ou logo inventé. Jamais touché :
vercel.json, api/, brand/, schéma base, Caddyfile. Couleurs crème du hero
figées (chantier 106) — inchangées, vérifiées.

## Fichiers modifiés

| Fichier | Nature | Volume |
|---|---|---|
| `site/src/harch/palantir107.py` | **NOUVEAU** — module du pass (docstring capture→emplacement, `signal_carousel`, `iso_scene`, `software_index`) | 311 lignes |
| `site/src/harch/build_site.py` | render_home : H1 sentence-case + rotor bas-de-casse, carrousel→P107, `software_index` après les cartes du registre, scène iso dans la salle des instruments | +28/−5 |
| `site/src/harch/template.py` | `_header` (tuiles carrées loupe/menu), `_footer` (pilules stadium), `vision_section` (lignes `.rv-ln`), `page()` (classe body `c107`), `hero_home` (suffixe de ponctuation hors mot rotatif) | +50/−15 |
| `site/src/harch/palantir93.py` | refactor : `signal_data(loc)` extrait du markup (données réelles partagées 93/107, zéro duplication possible) — sortie byte-identique | +57/−38 |
| `site/src/harch/assets/css/main.css` | bloc `/* ===== 107 (chantier) ===== */` en fin de feuille | +273 |
| `site/src/harch/assets/js/main.js` | bloc marqué 107 (SigNav, RevealLines, SwIndex) | +142 |
| `scripts/capture_107.py` | **NOUVEAU** — QA locale (mesures + captures) | 181 lignes |
| `qa/chantier107/` | rapport, `selfcheck.json`, captures | — |

## Ce qui a été appliqué (captures 0041 → 0050, directives 1 → 12)

1. **Carrousel signal** (0042/0043/0045/0046, directive 1 — plus fort delta) :
   `P107.signal_carousel` remplace `P93.signal_carousel` sur la home. Flèches
   `.sig-arrow` 3×3rem radius 0, fond `rgba(26,24,21,.72)`, bordure 1px
   `rgba(255,255,255,.14)`, glyphe ‹/› SVG, absolutes mi-hauteur, cachées
   ≤980px ; JS `track.scrollBy({left:±slide,behavior:'smooth'})` ; première
   slide `.sig-slide--bleed` (flex 0 0 100 %) à carte ancrée
   `1.25rem/1.25rem`, max-width 36rem, eyebrow `rgba(255,255,255,.45)`,
   titre `--display` sentence-case 400 `clamp(1.75rem,4vw,3rem)`, ↗ à la
   taille du texte ; frange d'aperçu `padding-inline-end:8vw` ; slides
   inactives `.is-off` opacité .55 ; titre plein cadre découpé en
   `.sig-ln` (fondu ligne par ligne à l'arrivée, décaliers 0/.18/.36 s).
   Filtrage par chips du 93 conservé tel quel (mêmes data-sig).
2. **Révélation ligne par ligne au scroll** (0044/0046, directive 2) :
   `template.vision_section` découpe le statement en `<span class="rv-ln">`
   (une par phrase, l'emphase pâle « every claim sourced »/« chaque
   affirmation sourcée » reste DANS sa ligne) ; CSS `.rv-ln{--ink-3} →
   .is-live{--ink-1}`, `.is-past{--ink-3}` ; JS 107.B (throttlé rAF) :
   ligne la plus proche du point focal 40 % du viewport = is-live ;
   reduced-motion → aucun JS, statement rendu comme avant.
3. **Scène isométrique 3D** (0044, directive 3) : `P107.iso_scene` dans la
   salle des instruments (id=instruments) — pyramide 5 étages = les 5 couches
   réelles discovery → CBOM → assessment → migration → orchestration, faces
   `--ink-*`, champ de cubes en quinconce, grille iso `--hairline`,
   pilules-connecteurs stadium à icônes monolines portant les VRAIS
   connecteurs (adapter-source-code, engine-scan · v0.2.3, paths · 173,
   tls scan · live), anneaux `--acid` pulsés (2.4 s, coupés en
   reduced-motion), labels `--mono` à droite de chaque étage avec leur fait
   compté ; repli ≤639.98px : liste index verticale `chain-m` (précédent 92).
   Aucun scrim global ; bande papier inchangée.
4. **Header « verre flottant »** (0042/0043/0045/0050, directive 4) :
   `.hdr` → `color-mix(in srgb, var(--paper) 78%, transparent)` +
   `backdrop-filter:blur(14px) saturate(1.1)` + hairline 50 % transparent ;
   repli opaque `@supports not (backdrop-filter:blur(1px))`.
   Mesuré desktop : `blur(14px) saturate(1.1)`, fond alpha .78.
   Logo/CTA lisibles sur le hero crème (couleurs inchangées).
5. **Pilules sociales stadium** (0050, directive 5) : `.footer-soc` =
   boutons empilés `border-radius:999px`, min-height 2.4rem, 1px
   `--hairline-2`, `--mono --fs-2xs` uppercase .08em, icône 16px en préfixe
   + libellé LINKEDIN / X / GITHUB — uniquement les 3 réseaux réels du
   dépôt, pas de STORE. aria-label et rel="noopener" conservés ; hover
   inversé encre/papier.
6. **Tuiles carrées segmentées** (toutes captures, directive 6) :
   Search/Menu deviennent deux tuiles 2.35rem radius 0 bord-à-bord (la
   droite sans bordure gauche), labels texte → aria-label, glyphes loupe +
   hamburger 3 traits inline ; tuile recherche masquée ≤599px (précédent).
   Get Started plein encre sur papier ; thème sombre : inversé
   `background:var(--paper); color:var(--ink-1)` (mesuré : bg rgb(21,20,18),
   texte crème).
7. **Vision à l'échelle héros** (0047, directive 7) : `.vision-sec`
   `min-height:88vh`, statement `clamp(3.2rem,5.5vw,4.5rem)` graisse 400
   lh 1.15 (mesuré 72px desktop), emphase pâle conservée ; ≤899px clamp
   resserré (2rem–3rem) pour tenir 5 lignes lisibles sur mobile.
8. **Chips + SEE** (0042, directive 8) : chips sentence-case `--sans`
   graisse 400, gris pâle `--ink-3`, active = encre pleine (104), wrap 2
   rangées déjà permis ; « SEE THE RECORD » = bouton rectangulaire outline
   1px radius 0 mono uppercase sur la rangée des tags (mesuré radius 0px,
   bordure 1px solid).
9. **c93-more 50/50** (0049, directive 9) : grille `1fr/1fr` (était
   1.25fr/.75fr), bande page gris clair `--paper-2` autour des cartes,
   cartes même hauteur (stretch), contenu centré (déjà 105), photo
   min-height élargie, LEARN MORE conservé.
10. **H1 hero sentence-case** (0041, directive 10) : EN « Post-quantum /
    security, / engineered ↗ », FR « Sécurité / post-quantique, / conçue ↗ »,
    rotor sur le mot central bas-de-casse (security/verifiable/published ;
    post-quantique/vérifiable/publiée), la virgule vit hors du mot cyclable
    (`hero_home` émet `hl-txt` + suffixe). CSS : graisse 400 (mesuré),
    `text-transform:none`, lh 1.02 (mesuré 122.4px), letter-spacing −.025em.
    Crème figée intacte (mesuré rgb(246,244,239) sur h1/CTA).
11. **« Our software » /0.x** (0048, directive 11) : `P107.software_index`
    inséré après `c93-record`, avant la bande chaîne — 7 rangées des VRAIES
    familles (GROUPS, /0.1 → /0.7 numérotation exacte du hub /products),
    nom géant `clamp(2.6rem,5.5vw,4rem)` display 400, index gris pâle
    aligné à droite calé sur le haut du titre qui s'assombrit au survol ET à
    l'arrivée (IntersectionObserver), tagline une ligne comptant les
    capacités réelles (PRODUCTS filtrés par domaine), hairlines pleine
    largeur, chaque rangée → SA page (u(loc, path)). Bilingue (« Nos
    logiciels »).
12. **Rayon carte-titre 5–8px** (0045, directive 12) : override ciblé
    `.c107-signal .sig-slide-card{border-radius:6px}` — le bloc 93 reste
    en place, non réécrit.

## Mesures (protocole 105 — chaque allégation VLM tranchée par mesure)

| Point de contrôle | Mesure |
|---|---|
| Build | 336 pages HTML, parité EN/FR 167+167, sitemap 332 URLs 0 doublon, 13/13 URLs servies |
| test_build.sh | **OK (vert)** |
| Console JS | **0 erreur** — EN desktop, FR desktop, mobile, 10 pages internes (method/products/platform/pqc-scan/proof… en 390px) |
| Mobile 390×844 | sw==cw sur home (34 pas de scroll, 0 violation) + 10 pages OK ; flèches cachées ; scène iso cachée, repli `chain-m` 5 items |
| Flèches carrousel | 2 rendues, visibles desktop / cachées ≤980px ; clic next → scrollLeft 1123px, 2 slides `.is-off`, chip pqc en vue |
| Slide plein cadre | largeur 1432px (piste 1560px), carte ancrée à 20px/20px, max-w 576px (36rem) |
| Vision reveal | `.has-rv` posé, ligne 2 is-live (encre pleine rgb(26,24,21)), ligne 1 is-past |
| Header verre | `backdrop-filter: blur(14px) saturate(1.1)` actif, fond alpha 78 % |
| Thème sombre | tokens suivent partout (iso, pills, statement, tuiles) ; Get Started inversé mesuré |
| Scène iso | labels : plus petit écart vertical +0.7px (pas de chevauchement), marge droite 71px (EN) / 41px (FR) au bord du panneau ; aucun texte hors viewBox |
| Pilules footer | 3 rendues : LINKEDIN, X, GITHUB ; rayon 999px mesuré |
| Our software | 7 rangées, /0.1 → /0.7, index à ras du bord droit (gap 0), 5 rangées `.is-in` à l'écran |

## Allégations VLM tranchées par la mesure

Réfutées (mesure DOM) : « titres des cartes M1–M5 tronqués » (scrollWidth ==
clientWidth sur les 5 titres, textes exacts « CBOM Explorer… Live TLS
scanner ») ; « labels collés au bord du panneau » (marge 41–71px mesurée) ;
« traits de rappel traversent la pyramide » (les leaders démarrent à 4–8px
au-delà de la silhouette à leur hauteur — calcul iso vérifié) ; « rectangle
flou parasite derrière le logo » = l'effet verre lui-même (directive 4).

Confirmées et corrigées (2) : blocs-labels droits se chevauchaient de 3px →
pas vertical des étages 20→26px + décalage du fait (+12.5) ; l'anneau r30
coupait la pilule live en son milieu → paire d'ellipses rx80/92 ry34/44 qui
englobe la pilule entière (rebuild + re-mesure : plus de chevauchement).

## Captures (qa/chantier107/captures/)

en-home-top.png (hero sentence-case + header verre + tuiles), en-home-signal.png
(carrousel plein cadre + flèches + peek), en-home-vision.png (reveal ligne
par ligne à l'échelle héros), en-home-software.png (index /0.1 → /0.7),
en-home-m.png (mobile 390), en-home-instruments.png (scène isométrique),
en-home-dark.png (thème sombre). Rapport mesures : selfcheck.json.

## Écarts assumés (avec la raison)

- **Sync des chips au scroll** : l'état « en vue » est porté par une classe
  visuelle `.is-view` (et non par `aria-pressed`, qui reste l'état du FILTRE
  posé au clic) — ne pas mentir aux lecteurs d'écran sur l'état pressé ;
  l'indication visuelle est la même que celle demandée.
- **Fondu/estompage posés sous `.has-sig-js` / `.has-rv`** (classes JS) :
  sans JS ou en reduced-motion, slides et statement rendent pleins et
  lisibles — la directive demandait l'état final réduit-motion « tout
  ink-1 » ; nous rendons l'état de repos lisible (encre 2) du statement.
- **Vision mobile** : clamp resserré ≤899px (2rem–3rem) — le plancher
  3.2rem du référent faisait 8+ lignes de 51px sur 390px.
- **Slide « plein cadre »** = pleine largeur de la piste (dans le
  .container 87rem), pas edge-to-edge viewport — discipline de grille du
  93 (le carrousel vit dans le container).
- **Champ de cubes** : tops `--paper-3` (token monochrome) au lieu d'un
  ton `--ink-*` — les étages de la pyramide restent strictement `--ink-*`,
  le champ doit rester plus quiet que la pyramide pour la lisibilité.
- **Comma du H1** : portée hors du mot rotatif (`hl-txt` + suffixe) pour
  survivre aux échanges du rotor sans disparaître.
- **Header verre sans « carte flottante »** (variante inset/radius de la
  directive 4) : la variante détachée casse le raccord sombre du hero —
  seul le verre translucide pleine largeur a été appliqué, comme capturé
  0043/0045/0050.

## Batterie

- `bash scripts/test_build.sh` : **OK** (build from scratch 336 pages,
  parité, sitemap, 13/13 URLs).
- `python3 scripts/capture_107.py` : toutes mesures vertes (selfcheck.json).
- Serveur QA 8088 arrêté après la session.

Non commis (l'orchestrateur commite) — arbre laissé avec les changements.

## Boucle finale VLM (protocole 105/106) — orchestrateur

12 captures post-build-définitif (`scripts/capture_107_final.py`, zones
ancrées sur les sélecteurs des nouvelles sections + FR + mobile + sombre),
VLM grille stricte (`scripts/vlm_107.py`, sorties `qa/chantier107/vlm/`).

### Allégations tranchées par mesure (`scripts/measure_107.py`)

**Confirmées et corrigées (3 défauts racine) :**
1. **Flèche ‹ chevauchait la carte-titre plein-cadre** — mesure : carte
   h=319 sur slide h=544 descendait sous le centre, chevauchement 1728 px²
   avec la flèche (top:50 %). Correctif : flèches à top:60 % (captures
   0043/0046 : légèrement sous le centre optique) + carte compactée
   (titre clamp 2.4rem max, padding 1rem) → h=220, chevauchement **0 px²**.
2. **Get started intercalé ENTRE les tuiles loupe|menu** (la paire segmentée
   était coupée : search 1262–1300, Get Started 1307–1431, menu 1438).
   Correctif : ordre référent restauré (template.py) — Get started PUIS la
   paire `[loupe|menu]` dans `.hdr-tiles` sans gap, bordure partagée —
   mesure finale : tuiles x=1401/1438 collées, Get Started avant.
3. **LEARN MORE pleine largeur** (w=560, texte à gauche → lu comme un bloc
   noir vide à côté du libellé ; le parent `.c93-more-card` est flex-column
   → align-items:stretch). Correctif : `align-self:flex-start` → w=198,
   bouton compact comme le référent 0049.

**Réfutées par mesure (documentées, non corrigées) :**
- « header opaque, verre invisible » — mesure : `backdrop-filter: blur(14px)
  saturate(1.1)` + fond `color-mix(paper 78 %)` appliqués ; la transparence
  est perceptible quand du contenu défile dessous (capture fix-footer :
  titres de colonnes vus flous SOUS le header — exactement le comportement
  du référent 0050). Sur le hero crème, verre-sur-crème = subtilité
  inhérente, pas un défaut.
- « mega-menu overlay ouvert sur le footer » — `navOvOpen=false` au chargement ;
  le VLM lisait les 6 colonnes DU FOOTER comme un overlay ; pilules mesurées :
  LINKEDIN 131×38, X 75×38, GITHUB 115×38, radius 999px — conformes.
- « ligne tronquée sous le bandeau (mobile) » — sw==cw==390, aucun overflow
  advisory (scrollWidth==clientWidth), H1 tient (right=370 ≤ 390).
- « espace avant la virgule du H1 » — textContent mesuré sans espace ;
  la virgule vit hors du mot rotatif (suffixe), l'écart vu par le VLM est
  le caret ou une frame mi-rotation.
- « bande coupée par le header » (signal) — artefact de scroll de capture,
  le header sticky couvre la section précédente (comportement standard).
- « flèche lime flottante hors du CTA » — aucun SVG dans les boutons hero ;
  le scroll-cue est le chrome préexistant validé en 106.
- « to-top chevauche la frange » — chrome flottant préexistant du site,
  standard, validé en 106.
- « ~200 px de vide iso » — écart mesuré label→SVG : 89 px, pas 200.
- « frange coupée en pleine lettre » — edge-peek volontaire (référent
  0045 fait pareil : la slide suivante dépasse, tronquée par le cadre).

### Re-vérification post-correctifs (4 re-captures + VLM)

- `fix-en-home-signal` : **« AUCUN » défaut** sur les points de contrôle
  (flèche/carte/netteté de l'écart, frange visible).
- `fix-en-home-top` : paire de tuiles collées confirmée, H1 sentence-case
  confirmé ; verre mesuré appliqué.
- `fix-en-home-more` : LEARN MORE compact confirmé, 50/50 confirmé.
- `fix-en-home-footer` : pilules confirmées ; le « chevauchement » signalé
  est le header sticky verre PAR-DESSUS le contenu en bas de page —
  comportement du référent (0050 : liens gris visibles sous le verre).
- Console JS : **0 erreur** ; mobile 390 : sw==cw, flèches cachées.

### Batterie finale

- `bash scripts/test_build.sh` : **OK** — build from scratch 336 pages,
  parité 167+167, sitemap 332 URLs / 0 doublon, 13/13 URLs servies.
- Fingerprint re-posé après le rebuild du gate (`main-d0211fc2e6.css`).
- Serveur QA 8088 : arrêté en fin de session.

**Verdict boucle : 3 défauts racine corrigés, 10 allégations réfutées par
mesure, batteries vertes. PASS.**

## Preuves d'acceptation live (orchestrateur, post-push b543202)

- **Déploiement Vercel confirmé par empreinte** : le HTML servi sur
  https://harchsecurity.tech/en/ est identique octet pour octet au build
  local — sha256[:16] = `31e570c07d4c308f` des deux côtés, 83711 octets,
  et le CSS servi porte le même hash de cache-busting que le build local
  (`main-d0211fc2e6.css`).
- **« Our software » servie en production** (index /0.1–/0.7 visible dans
  le HTML live), marqueurs `c107`/`hdr-tiles`/`sig-arrow` présents dans le
  HTML servi.
- **VLM final sur le LIVE** (2 captures production) :
  - live-final-home-top : coin header droit conforme (Get started puis
    tuiles loupe|menu collées à bordures partagées), H1 sentence-case
    « Post-quantum security, engineered » conforme — note 8,5/10 ;
  - live-final-signal : carrousel conforme (flèches ‹ › en tuiles carrées,
    slide plein-cadre, carte-titre compacte avec surtitre mono + ↗ + date,
    frange de la slide suivante visible à droite), chips et CTA conformes —
    note 8,5/10 ;
  - remarques résiduelles = chrome préexistant validé en 106 (pause vidéo,
    ticker, advisory), frange tronquée VOLONTAIRE (edge-peek du référent
    0045), « virgule espacée » déjà réfutée par mesure (textContent sans
    espace ; caret du rotor).
- **Verdict live : PASS.**
