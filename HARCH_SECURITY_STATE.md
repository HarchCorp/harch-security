# HARCH_SECURITY_STATE.md

## Status — 2026-12-29: CHANTIER 193 — LA VAGUE 3 : LES NEUF PAGES RESTANTES AU NIVEAU

**Mandat** : « go continue working more and more till you did every page
perfectly » — quatrième vague de la journée.

**Le scan, enrichi d'abord** : `c193_scan_remaining.py` — probe DOM enrichi
sur les 9 pages restantes (c193_profile.json : squelette h1/h2/h3+y,
accordéons, canvases, keyframes, CTA, texte par section) + captures + VLM
structurelle par région ; /partner reprobe. Excel → 11 feuilles : « Scan
Trident v3 » (43 lignes de décomposition) + « Plan chantier 193 ». **Verdict
de vague** : demo/blog/partner/compare AU-DELÀ de la référence — les modules
manquants se concentraient sur cinq pages.

**Six modules, montés dans la grammaire du kit** : (a) **/security — le
panneau ACCESS LOG** : « Spot every probe in your own logs », 8 rangées de la
run 041 qui s'encrent une à une (340 ms, IO 0,3, reduced-motion statique),
x-harch-request-id copiable au clic (vérifié clipboard), la rangée F-001 et
le retest 403 surlignés — la FAQ le disait, le module le montre ;
(b) **/enterprise — « Talk to the founder »** : SessionForm étendu (props
topic/interestAreas/labels, topic « pilot » dans l'allow-list /api/lead), 4
chips sujets mono-sélection + la carte formulaire ; (c) **/resources — les
rayonnages** : TOC groupé 01 The methods / 02 Cloud and buying + « Where Harch
fits » en 3 cartes produits ; (d) **/about — la bande dessinée** : SignalField
(premier service) sous « Understand the path. Verify the fix. » — texte sur
nuit pleine, champ en strip dessous, gain 0,55 ; (e) **/integrations — « 05 —
Defend, preview »** : la 5e catégorie (Monitor mode / Defend mode / Canary
routes / Session wall), CategoryLink → /defend ; (f) **/compare — #table** :
l'ancre + le CTA hero « See the comparison ».

**La leçon de vague, consignée** : le premier montage de la bande /about
lavait les CTA — les alphas du canvas, calibrés pour un hero haut,
empilaient les crêtes en bande quasi solide (mesuré : rgb(170,170,171) derrière
les boutons). Fix mesuré : composition de la référence (texte dessus, diagramme
dessous) + prop `gain`. Et : la capture pleine page ne scrolle pas — armer le
scroll avant de capturer, sinon la VLM juge une page aux Reveals éteints.

**QA** : tsc 0 · build 56/56 · sweep re-deroulé après le dernier build :
47/47 clean en 390 ET 1440 · VLM 6/6 PASS sur les modules (captures dans
qa/chantier193/) · interactions vérifiées (chips, formulaire /demo inchangé,
copy chip → clipboard).

**Où en est le site** : /products complète (10) + /attack + /solutions (10) +
les quatre pages 189 + les six modules 193 — **chaque route au niveau de la
référence ou au-delà**, sweep 47/47 pour le prouver. **La suite est du grain
fin** : micro-dettes 190, ronde VLM mobile, et la re-lecture page par page à
la lumière du scan v3.

## Status — 2026-12-29: CHANTIER 192 — /ATTACK AU NIVEAU + LE SWEEP FINAL 47/47

**Mandat** : « go continue working more and more till you did every page
perfectly » — troisième vague de la journée.

**Le scan parlait** : le r129 relève sous « See what one flaw can reach »
un cluster à ONGLETS (Solution / Reproduction / Network requests /
Analysis) que notre kill chain n'avait pas — la chaîne était racontée, le
case file absent. **FindingDetail** (le kit 129 : dial CVSS, delta
ledger, quatre vrais onglets) monté en cluster deux colonnes sous
l'AttackPath. Zéro nouveau composant — la grammaire de la référence, la
pièce du kit.

**La leçon de capture, consignée** : la première lecture VLM jurait le
panel absent et le texte à 0,1 d'opacité — le DOM a montré 5 tabs
présents, opacités 0,98/0,94 : la capture photographiait le reveal en
cours. Re-capture à 1,6 s de settle : opacités 1/1, « PANEL fully
rendered (dial 8.2, header, chips, tabs) », DEFECTS none. Mesurer avant
de changer — deux fois dans la même journée.

**LE SWEEP FINAL** : 47 routes × 2 viewports (1440/390) — **47/47 clean** :
200 · 0 px de débordement · 0 erreur console, articles compris.

**La production, vérifiée dans le HTML** : ModeSwitch servi sur
/products/web-app-pentesting (« MODE 01 · BLACK-BOX »), le case file sur
/attack (« The finding the chain filed · retest live »), les liens
refermés sur /solutions (href="/products/pr-review") — trois chantiers
dans le déploiement live.

**Où en est le site** : /products complète (10 pages) + /attack +
/solutions (10 pages) + les quatre pages 189 au niveau de la référence ;
le sweep 47/47 garantit qu'aucune page n'est cassée. **Reste au scan** :
/compare, /enterprise, /integrations, /security, /demo, /about,
/partner, /blog, /resources — structures solides, modules signature à
évaluer un par un (r129 en main).

## Status — 2026-12-29: CHANTIER 191 — LA FAMILLE /SOLUTIONS : LES LIENS REFERMÉS

**Mandat** : « till you did every page perfectly » — la famille /solutions
passe au niveau après les six pages produit.

**Le constat** : la famille était déjà proche du niveau (PathSection,
DealDesk, EstateMap, RetestLedger, CodeToCloud montés ; l'index a son
propre hero « How would they get in? ») — mais l'audit de liens A→Z a
trouvé TROIS liens auto-référentiels sur /solutions : l'atlas « For
security teams » et « For engineering teams » pointaient sur /solutions
lui-même, et le chooser « fleet of services » aussi. Le fix que le
builder avait noté dans son agent-ctx n'était jamais atterri.

**Refermé** : security teams → /products (la couverture continue, quatre
voies) · engineering teams → /products/pr-review (findings as objects :
la ligne, le diff, la gate) · fleet of services → /solutions/web-app (la
surface continue que son propre label décrit). Vérifié au DOM : les 4
rangées atlas et les 3 rangées chooser portent leurs vraies cibles.

**QA** : sweep 20 captures (10 pages solutions × 1440/390) : 0 erreur
console, 0 px de débordement · audit liens site entier : 0 mort, 0
auto-référentiel restant (les 2 faux positifs étaient un bug de script —
replace("app","") mordait « web-app »).

**Excel** : 8 feuilles — le Plan 191 consigné (liens + sweep + le
prochain chantier : les pages de support /attack, /compare,
/how-it-works, /enterprise, /about, /integrations, /security, /partner,
/blog, /resources, /demo, scan r129 déjà en main).

## Status — 2026-12-29: CHANTIER 190 — LES SIX PAGES PRODUIT AU NIVEAU DE LA RÉFÉRENCE

**Mandat** : « go continue working more and more till you did every page
perfectly » — la suite directe du 189 (les quatre pages nommées), la même
méthode étendue aux six pages produit restantes.

**Le scan, étendu** : les captures DOM r129 (profile.json par page — sections,
keyframes, tabs, accordions, sticky, SMIL) minées pour les six pages ;
l'Excel A→Z porte maintenant 7 feuilles (Méthode · Scan Trident 68 lignes ·
Scan Harch · Mapping 1-1 · Spécif. animations · Plan 189 · **Plan 190**).

**Sept modules neufs, un par page + le band agents** (components/mocks/,
partition du score, IO-gated, reduced-motion gardé) :
- **ModeSwitch** (/products/web-app-pentesting) — les deux modes en UN tab :
  encre glissante mesurée (RO + 0,24s --ease-harch), commande retapée par
  tab, fenêtre run/trace qui suit. CrossLinker monté, FAQ 4→6 ;
- **SlackMention** (/products/agents) — one mention, a straight answer :
  le beat de frappe 0,9s UNE fois, la réponse F-001/F-002 proof ✓ ;
- **ThreeCommands** (/products/agents) — le terminal MCP : 3 commandes,
  copy-to-clipboard, « then ask your agent » typée. + rangée ticket,
  + section « How it starts » ;
- **SigninReplay** (/products/black-box-pentest) — signs in / walks / proves
  en 3 fenêtres ; la marche du milieu s'encre pas à pas (340ms, une fois) ;
- **RepoRoom** (/products/white-box-pentest) — arbre + code + le finding sur
  SA ligne ; « walked — nothing filed » est un état de première classe ;
- **RoleToFix** (/products/cloud-security) — l'accordéon details qui marche
  une course concrète : rôle read-only → route 01 → cut mergé → retest ;
- **AfterComment** (/products/pr-review) — 3 beats sur tabs nuit (comment /
  fix / recheck), la 403 pulse une fois, le merge s'ouvre sur la preuve.

**La correction prise en vol** : la barre de tabs d'AfterComment était SANS
fond nuit — le tab actif blanc illisible sur la page claire. VLM l'a vu,
DOM l'a confirmé, une ligne l'a fermé. Deuxième ronde : DEFECTS none.

**QA** : tsc 0 · build 56/56 · 12 captures (6 pages × 1440/390) : 0 erreur
console, 0 px de débordement · ronde VLM 7 modules — 1 vrai défaut corrigé,
les autres findings réfutés au DOM (mesurer avant de changer) · le piège du
serveur orphelin (leçon 180) retombé une fois et refermé par le vrai PID.

**Dette** : aucune nouvelle. Prochain chantier naturel : la famille
/solutions (index + 9 pages) puis les pages de support (/attack, /compare,
/how-it-works, /enterprise) au même niveau.

## Status — 2026-12-29: CHANTIER 188 — LA PASSÉ AU CINÉMA (Motion, la partition)

**Mandat** : « anime plus, plus interactif, plus de modules UX — mais
mathématique, contrôlé comme une équipe de cinéma avec le matériel total ;
trouve une bibliothèque avec plein de kits. Et la barre de navigation : un
seul endroit d'où tout part, centrée dans tous les cas, un flou très très
mince derrière quand elle s'ouvre. »

**La bibliothèque** : Motion 15 (l'ex-framer-motion — le standard React).
Un seul ajout de dépendance ; tout roule sur des transforms composited,
rien ne re-flow.

**Le score (components/motion/score.ts)** — la feuille de musique unique :
- **EASE** — les deux voix du CSS (--ease-harch, --ease-express) + la règle
  du cinéma : les sorties plus raides que les entrées ([.4, 0, .2, 1]) ;
- **DUR** — l'échelle de Carbon en secondes (0.07/0.11/0.15/0.24/0.4),
  miroir 1:1 des tokens --dur-* : les deux passes ne peuvent plus diverger ;
- **SPRING** — cinq oscillateurs harmoniques amortis (x″ = −(k/m)x − (c/m)x′),
  un job chacun : ink (k520 c44 — le glide), panel (k300 c30 — le morph),
  press (k640 c36 — le clic), magnet (k240 c20 — le retour), glide (k90 c24
  — le dolly) ;
- **variants** — megaScene/megaColumn/megaFooter (le rideau de colonnes),
  drawerList/drawerItem (le tiroir qui suit la coulisse).

**La nav, repensée** :
- **UNE scène partagée, centrée** : le panneau ne court plus après son
  déclencheur — Platform et Solutions partent du même point mort-centre
  (mesuré : centre scène 720 = centre container 720). Le contenu crossfade
  en place (AnimatePresence popLayout), la surface morphe sa hauteur au
  ressort panel ;
- **le givre mince** : 3px de blur + voile d'encre 12% derrière la scène
  ouverte, surface givrée 12px/92% — reduced-motion : voile plein, zéro blur ;
- **l'encre qui glisse** : UN hairline 1.5px (layoutId + ressort ink),
  parfaitement centré sous le label propriétaire — le pointeur gagne, la
  route tient. Mesuré : PLATFORM x=505 → SOLUTIONS x=623 → RESEARCH x=750 ;
- le chevron tourne au ressort press, le tiroir mobile joue la partition
  (slide scene/harch + stagger 45ms des rangées), « Request access » est
  magnétique.

**Les nouveaux instruments** :
- **Magnetic** (fx/magnetic.tsx) — la loi entière : x = clamp(Δx·s, −r, r),
  deux ressorts pour le retour. Vérifié au DOM : matrix(1, 0, 0, 1, 1.84,
  −0.34) sous le pointeur, retour −0.07 → 0. CTA nav (s 0.16, ±5px) et
  bouton du FinalCta (s 0.22, ±10px) ;
- **Parallax** (fx/parallax.tsx) — le dolly : y = −d → +d sur la
  progression de section, lissé au ressort glide. Le halo trio (±34px) et
  le ray sheen (±18px) du héros gagnent de la profondeur ;
- **InkHeadline** (home/ink-headline.tsx) — la statement se développe
  comme une pellicule : une seule variable --stmt-p écrite par frame
  (rAF, zéro re-render — le pattern du walk), opacité_i = .13 +
  .87·clamp(0, p·n − i, 1) calculée en CSS pur. Mesuré : p=0.2916, n=11 →
  [1, 1, 1, .31, .13…] — la formule vit dans le navigateur ;
- **MotionProvider** (motion/provider.tsx) — MotionConfig
  reducedMotion="user" à la racine : la passe Motion entière cède au
  prefers-reduced-motion, même contrat que les gardes CSS.

**Les petites erreurs bêtes, fermées** :
- runs.tsx lisait window.innerWidth AU RENDER (pile-ou-face
  d'hydratation : serveur rend mobile, desktop hydrate) → matchMedia
  dans un effect ;
- kill-chain : 5 cubic-bezier(.32,.72,0,1) hardcodés inline →
  var(--ease-harch) ;
- FinalCta, la seule section sans entrée, rejoint la chorégraphie
  (Reveal 0/120/180 + bouton magnétique) ;
- le givre : Lightning CSS déduplique un backdrop-filter écrit à la main
  avec son préfixe et ne garde que -webkit- (cassé) — le pattern maison
  (déclarer le standard, laisser le minifier préfixer) rétablit les deux.

**QA** : tsc 0 · build 49 statiques + 1 API (inchangé) · 0 erreur console ·
1440/390 zéro débordement · DOM : centrage 720/720, blur(3px)/blur(12px)
en cascade, encre 505→623→750, magnétisme matrix exact, statement p·n−i
vérifié · ronde VLM : nav/menu desktop 7 (les trois findings = artwork
préexistant du ticker, bascule nuit voulue, cartes coupées par le cadre de
la capture), mobile 8 / tiroir 8.5 « premium and calm », FinalCta 8.5
« defect-free », mega-menu relu 8/10.

**Micro-dettes ouvertes** (non bloquantes) : la bande pixel du ticker
relue « clipped » par la VLM au zoom (artwork préexistant, densité du
beam à cette frame — candidate au protocole « mesurer avant de changer ») ;
le tiroir mobile laisse de l'air sous les boutons (top-anchored, assumé).

## Status — 2026-12-29: CHANTIER 187 — LA VAGUE DE MONTÉE EN GAMME

**Mandat** : « comment améliorer cette version de A à Z, la faire passer de
6/10 à 9/10 — sans rien changer, juste en améliorant et upgradant ce qui
existe. Renseigne-toi sur reddit, github, les blogs d'IBM, de Figma. »

**La recherche** (consignée, appliquée) : benchmarks sécurité (CrowdStrike/
Wiz/Snyk/Vanta — la preuve vérifiable là où l'acheteur se juge), IBM Carbon
motion (l'échelle de durées 70/110/150/240/400ms, productive vs expressive),
Nielsen Norman (les micro-interactions 100–500ms, feedback immédiat), les
tendances B2B 2026 (« hover states that confirm responsiveness without
demanding attention »), les scroll-driven animations CSS (compositor 60fps,
zéro JS, dégradation propre).

**Livré, six chantiers sur la base du 180.1** :
- **A** — les durées tokenisées (--dur-micro…--dur-scene) + --ease-express ;
- **B** — les états sur les surfaces silencieuses : FeatureGrid (index qui
  s'encre + hairline qui se dessine), .faq-q, .evrow (l'about-band répond),
  TrustBar .lift, walk inactif 70→80 ;
- **C** — la dead zone du walk est MORTE : --walk-p écrit en continu (DOM
  direct, rAF, zéro re-render — mesuré 0.4122 → 0.4648 pour +120px), le
  .walk-rail et la .walk-strip répondent à chaque pixel ; la nav gagne sa
  barre de lecture CSS scroll-driven (tone-aware, piste pleine largeur —
  la leçon VLM de la ronde 1) ;
- **D** — la preuve vivante : donut-draw (l'arc CVSS se dessine au montage),
  points « reproduced »/« critical » en battement, le balayage de
  l'about-band bat ;
- **E** — les cinq dettes du 180 fermées : piscine du hub +1 cran (« a
  repository » de retour sur l'encre), ghost nuit .35→.48, lignes de base
  TrustArt harmonisées (labels y=170, ombres cy=152), walk (cf. C), colonnes
  footer 1.3fr/0.85fr (les tracks suivent le contenu). Plus : l'air du hub
  150→112px, text-pretty contre l'orpheline « attached. », lien console
  mobile #c5c7cd ;
- **F** — @view-transition { navigation: auto }, garde reduced-motion.

**QA** : tsc 0 · build 56/56 · 5 routes 200 · 0 erreur console · 1440/390
zéro débordement · ronde VLM 1 (héros 8, hub 8.5, trust 8, mobile 8, walk 8,
footer 6 = artefact mega-menu à la capture) → 4 enseignements corrigés →
ronde 2 : **hub 9, footer 9, walk 9 — « CLEAN » ×2** · les dither bands
relues « signature de marque, pas flaguées ».

**La production, vérifiée** (post-push 3b17fd7, ~75s) : nav-progress timeline
`scroll(root)` active, walk-p 0.4999 + rail scaleY(0.4999) mesurés au DOM,
donut-draw en lecture, `@view-transition` et `animation-timeline` servis dans
le bundle, bordure ghost #ffffff7a en cascade, 1.3fr live, 0 débordement.
Les tokens @theme non référencés sont tree-shakés par Tailwind v4 — aucun
CSS mort servi.

**Micro-dettes restantes** (aucune bloquante) : l'orpheline « attached. »
est atténuée par text-pretty (support partiel Firefox) ; le contraste des
liens footer relit 7.58:1 au mesurage (chantier 170) — le VLM le juge
« low-ish » au coup d'œil, la mesure prime.

## Status — 2026-12-28: CHANTIER 180 — LA FOLD, COMPOSÉE

**Mandat** : le reset visuel — « go big or nothing ». L'exécution, pas le
cosmétique : la qualité d'expérience réelle arbitrée par boucle VLM
avant/après, la référence concurrente comme étalon, jamais copiée.

**Le constat d'ouverture** (VLM, captures 1440/390) : hero desktop 6,5/10 —
cinq objets flottants, fenêtre coupée par accident, ligne 2 du display
dissoute, « rien n'est grand, rien n'est petit » ; le défilement lu comme
« collaged screens, not one composed scroll » ; hero mobile 6,5/10 — les
points traversent l'affiche, une carte coupée à mi-élément, deux pilules
égales ; hub /products — premium 7, information design **4/10** (« promet
quatre modules, n'en montre aucun »).

**Livré** : le hero à un anchor (display 72 px, ligne 2 encre réelle, deux
cartes amarrées aux coins — le badge 9.1 et la carte IDOR — la carte
« open findings », les micro-chips et le chip pont retirés) ; la piscine de
lecture (le plan pointé s'amincit sur la bande de texte, vraie piscine
sombre derrière badge → CTA, les stack heroes dotés) ; le hub /products
doté de ses quatre portes dans le hero (index 01–04, flèche au repos, les
300 px de texture morte fermés, copie nav unifiée « Request access »,
fragments fantômes retirés du champ) ; la couture rendue système (diviseurs
64 px à l'intérieur, 160 px aux arrivées majeures ; le journal du run
planché à 0,55 d'opacité — la « bouillie grise » des deux audits).

**QA** : tsc 0 · build 56/56 · ronde 17 routes 17 × 200, zéro erreur
console · 390 px : scrollWidth 390 exact sur / et /products · VLM la
boucle complète : hero desktop **9/10** (« clear to 9, one docking
refinement from 10 »), hero mobile **8,5/10** (les quatre échecs racine
FIXÉS), défilement complet **8/10** — « reads as a top-tier B2B security
site, closer to Snyk/Wiz caliber » —, hub /products premium **8,5** ·
information design **8/10** (« shippable »). Captures avant/après dans
`qa/chantier180/captures/`, le détail pièce par pièce dans
`qa/chantier180/rapport.md`.

**Le piège consigné** : un `next start` orphelin (kill du wrapper npx ≠ kill
du serveur — la leçon du 176, retombée dedans) servait l'ANCIEN build dont
le chunk CSS avait été supprimé par le rebuild : page non stylée,
« débordement » 5 288 px fantôme. Tuer par PID, vérifier le chunk CSS 200
avant toute mesure.

**Micro-dettes ouvertes** (prochain chantier) : la piscine du hub +1 cran
sous « a repository » ; contraste du bouton « Platform status » au bord de
la piscine ; la « dead zone » du walk sticky de l'operating loop
(~50–60 % du défilement) ; les cartes TrustBar à marges inégales (~80 %) ;
les colonnes sitemap inégales du footer.

## Status — 2026-12-28: CHANTIER 176 — L'ARTICLE QUE LE RAPPORT ATTENDAIT

**Mandat** : continuer le travail le plus impactant, sans attendre. Après le
174 (la sévérité) et le 175 (les lentilles), le troisième pilier du livrable
n'avait pas d'article — le rapport lui-même. La requête acheteuse (« what
should a penetration test report contain ») est servie par des concurrents
qui gardent leurs rapports derrière des formulaires ; ici le rapport
d'exemple est public, découpé, et chaque affirmation re-dérivable au desk.

**Livré** : « The pentest report, section by section: what each part must
carry — and the five questions that expose a hollow one »
(/blog/what-a-pentest-report-must-contain, 12 min) — la thèse : un rapport
est une pile d'affirmations, chaque affirmation est portée par une preuve
ou c'est de la décoration. Le finding champ par champ (8 champs, F-001 en
exemple filé), la preuve en paires pas en captures (owner 200 · outsider
200 · retest 403), la ligne d'origine (orders.ts:41 · PR #482 · PR #512 ·
le comeback cité au commit), la sévérité argumentée (le flip PR:N→L
recalculé par lib/cvss.ts : 8.2→7.1), la fermeture par retest (la garde de
F-001 en 5 lignes ; 12 retests, 11 passés, l'échec qui a attrapé la
régression), les deux sections que personne n'inclut (les droppeds C-017 /
C-021 et la couverture : 214 endpoints · 4 flows · 4 dépôts · 3 comptes ·
60/min · 484 233 requêtes · 0 dérive), les cinq questions qui exposent un
rapport creux. Sources vérifiées dans le PDF lui-même : NIST SP 800-115
§8.1 (root cause par finding) et §8.2 (methodology, results, analysis),
citées verbatim ; PTES écarté — le domaine ne répondait pas, jamais cité.

**La discipline des faits** : `scripts/verify_report_article.ts` — 43
vérifications, chaque fait Meridian ré-dérivé du canon — **43/43 OK**,
dont deux écarts pris en vol avant le build (« session A · owner », pas
« the owner » ; « high · CVSS 8.2 », pas « high · 8.2 »).

**Le câblage** : /products/pentest reçoit « Read further — Three essays on
reading a report » (176 · 174 · 175) au pattern de la page agents — les
trois essais du livrable désormais servis depuis la page du rapport
d'exemple qu'ils expliquent.

**QA** : tsc 0 · build 55/55 · browser 16/16 (mobile 390 : 0 erreur, 0px ;
desktop : 9 liens 200, 2 sources liées, FAQ opérables, le bloc de code
sans débordement après correction réelle — l'annotation de 72 chars
dépassait de 18px) · VLM 4 PASS + 1 PASS au regex corrigé (le deux-points
français) + 2 A_CORRIGER récusés au DOM (les 8 lignes du tableau à 0px de
delta ; l'ancre sommaire à 55px de clearance — la capture avait figé une
frame mi-défilement sous le header collant) · production 5/5 (l'artefact
de frame de transition consigné : la mesure 300ms après le clic FAQ
attrapait un Reveal en vol — la classe du 170) · IndexNow 45 URLs, 200 OK.

**Le piège d'outillage consigné** : jamais `| head` sur un build — le
SIGPIPE l'a tué mi-course et le serveur suivant servait l'ancien contenu
alors que le HTML sur disque portait le nouveau ; tuer les `next-server`
par PID, pas par pattern (le pkill n'avait tué que le wrapper).

## Status — 2026-12-28: CHANTIER 175 — L'ARTICLE QUE LES TROIS PAGES PRODUITS ATTENDAIENT

**Mandat** : continuer le travail le plus impactant, sans attendre. Le
constat : trois pages produits portent le nom des lentilles (black-box,
white-box, pentest) et aucun contenu ne sert la recherche qui les précède
(« black box vs white box », « grey box penetration testing »). La plus
grosse lacune de contenu du chemin de conversion.

**Livré** : « Black box, white box, grey box: what each pentest finds — and
what it misses » (/blog/black-box-white-box-grey-box, 10 min) — la thèse :
les trois noms décrivent une seule variable, ce que le testeur sait en
entrant, et elle change quels findings *existent*. La preuve, le corpus
Meridian lu lentille par lentille : la marche extérieure (4 findings, et
F-002 invisible par principe), la lecture de code (file:line, le PR
introducer — et ce qu'elle ne prouve pas : la reachability, le comeback de
F-001 comme drift déployé), le tableau des trois readouts, le gris déclaré
contre le gris accidentel (le scope Meridian est gris et le dit), les drops
(C-017, C-021), le choix par le risque avec les liens vers les trois pages
produits, le callout vers le desk. Sources vérifiées avant citation : WSTG
OWASP (« partial knowledge »), NIST SP 800-115 (« this combination is known
as gray box testing »).

**La discipline des faits** : `scripts/verify_lens_article.ts` — 22
vérifications, chaque fait Meridian ré-dérivé du canon (les cinq findings,
le record du run 041, la paire de sessions, orders.ts:41, PR #482 → #512,
le comeback, le run 052 et le rôle cloud, le scope en quatre nombres, les
deux drops, 5 findings / 12 paires) — **22/22 OK**.

**Les deux défauts que la ronde VLM a attrapés** : (1) les punchlines des
deux blocs de code coupées au bord droit (scrollWidth 672/688 > 598) —
blocs restructurés, annotation seule sur sa ligne, **machine-checké**
désormais (le QA échoue si un `pre.code-block` déborde) ; (2) **un bug du
174 découvert en passant** : le formateur inline ne connaissait pas
`*italique*` — mes 8 spans ET les 5 spans de the-severity-argued déjà en
production rendaient avec leurs astérisques littéraux. Correctif
systémique (`lib/inline.tsx` + `.prose-harch em`), l'inventaire exhaustif
(`scripts/italic_inventory.py`) confirmant 13 spans intentionnels et zéro
collision — le 174 réparé par effet, **machine-checké** (le QA compte les
`<em>` et échoue sur toute paire d'astérisques résiduelle).

**QA** : tsc 0 · build 54/54 (une page de plus) · probe 43/43 (sections,
faits, sources, 6 liens internes, honnêteté, JSON-LD, index/sitemap/feed,
3 pages produits 200) · browser 10/10 (mobile 390 : 0 erreur, 0px ;
desktop : 0 erreur, 7 liens 200, FAQ opérables, blocs sans débordement,
`<em>` sans astérisques) · VLM 3 rounds (2 défauts réels r1 → corrigés ;
le piège smooth-scroll des 126/141 re-attrapé en r2 → `scroll-behavior:auto`
+ ancres mesurées ; r3 : 2/2 PASS).

## Status — 2026-12-28: CHANTIER 174 — LE SEO, SES DEUX LEVIERS AUTONOMES

**Mandat** : après le 173, continuer le travail le plus impactant sans
attendre. L'évaluation : FR écartée (les routes /fr/* violeraient la parité
d'URL du 171), les clics Vercel founder-gated, Search Console attend le
token du fondateur. Deux leviers autonomes : l'indexation et le contenu.

**A — IndexNow** : la clé générée par nous, servie à la racine
(public/{key}.txt, vérifiée servie en production avant la soumission), et
42 URLs postées à l'API partagée — **202 Accepted**. /defend exclue
(noindex, jamais soumise). Script conservé : scripts/indexnow_submit.py.

**B — the severity, argued** (/blog/the-severity-argued, 11 min) : la
longue traîne CVSS (« vector explained », « how is the score calculated »),
écrite avec la formule FIRST ouverte et chaque exemple calculé par le
moteur réel du site — la discipline arithmétique d'abord : chaque nombre
vérifié par script (scripts/verify_cvss_article.ts), chaque flip re-dérivé
du champ cvssVector du canon (F-001 8.2 : ISS 0.657, impact 4.22,
exploitability 3.89, roundup 8.2 ; les contestations 7.1 / 6.5 / 9.1 — la
contestation monte — / 7.5 / 5.3). Le callout envoie le lecteur argumenter
lui-même à /demo#desk-argue.

**QA** : tsc 0 · build 53/53 · l'article 200 avec les 14 nombres vérifiés
présents · index blog, sitemap, feed automatiques · mobile 0px spill ·
0 erreur console · VLM PASS.

## Status — 2026-12-28: CHANTIER 173 — THE AGENT'S DESK : THE PRODUCT, OPERABLE

**Mandat** : « Front 1 — make the Harch Agent product REAL. » Tourner
`/products/agents` (la promesse de livraison MCP) en une expérience que le
visiteur opère lui-même — dans `/demo`, sans ressusciter `/console/workbench`,
sans toucher l'architecture d'URL du 171.

**L'enquête d'abord** (« do not blindly trust the previous assessment ») :
les moteurs existaient (`lib/chain.ts`, `lib/cvss.ts` intacts mais orphelins ;
`lib/hql.ts` et les trois stations récupérables du git `c1c90e1` avec leur
couche de données balayée) ; le cadre, les données, les liens morts et le
toast, tout devait être rebâti.

**Livré** : `/demo` gagne **the agent's desk** — section nuit entre the
standard et the machine room. Le strip corpus (compteurs dérivés du canon),
le roster des six agents (kestrel, azim, recon, crawler, fuzzer, verifier),
et quatre stations : **interrogate** (la grammaire HQL réelle — lexer, parseur,
évaluateur, self-test 14 assertions dans la page), **follow** (le graphe :
27 nœuds, 23 arêtes, dérivés des champs du canon), **verify** (SHA-256 par
WebCrypto, la forge attrapée à la première divergence avec sa cascade),
**argue** (CVSS 3.1 de la spec FIRST, chaque levier contestable, le delta
quantifié). **Le fil conducteur** : un finding cliqué à la ligne de requête
ou au readout du graphe atterrit à la station argue, leviers remis à son
filing. L'honnêteté voyage : Meridian est une fiction assumée ; les
instruments sont le comportement réel du produit. `/products/agents` croche
le desk (`/demo#desk`) ; llms.txt le décrit.

**Le bug que la ronde a attrapé** : la sonde géométrique du graphe — écrite
pour les collisions de labels vues par le VLM — a révélé que **les clics et
le survol des nœuds étaient morts depuis le chantier 151** (les handlers sur
le rect hit-target, le rect visuel par-dessus interceptait tout). Correctif :
les événements sur le `<g>`. Les collisions de labels réglées par la
géométrie : chaque label assis sur sa propre bézier à un x de gouttière
(bissection), la colonne PR reculée (gouttière « introduced by » 26→106px),
les arêtes même-colonne bouclant par la gouttière, les cartes solides — les
longues arêtes passent sous elles. Re-sonde : zéro collision sur les 27
sélections.

**QA** : tsc 0 · build 52/52 (le compte du 171 — aucune route changée) ·
**interact.json 44/44** (presets, erreur avec position, self-test 14/14, le
fil conducteur, forge e05 + cascade, sévérité 8.2→7.1→reset, mobile 390 :
0 erreur console, 0px spill) · clics souris/clavier vérifiés post-correctif ·
deep links sondés · 6 routes 200 · **VLM 8/8 PASS** · le piège du serveur
périmé (172) re-attrapé et contourné : kill par le port avant chaque sonde.

## Status — 2026-12-27: CHANTIER 151 — THE WORKBENCH : THE INSTRUMENTS BECOME REAL

**Mandat** : « make Harch extraordinary — meaningful capabilities, not impressive-looking
representations of capabilities that do not exist. » Le point de départ : le chantier 150
avait fait des instruments d'excellents *objets visuels*, mais deux affirmations du produit
n'étaient pas encore *démontrées* — la chaîne de preuves (« each block is sha256 of its
canonical JSON… verify() walks the whole chain from the bytes ») se jouait en animation
 minutée, et les sévérités (8.2 · 9.1 · 7.4 · 6.5 · 3.1) étaient des nombres sans
arithmétique derrière eux.

**Livré** : `/console/workbench` — le quatrième module de la console, quatre stations,
toutes réelles dans le navigateur. **01 · the query line** (`lib/hql.ts`) : un vrai
langage d'interrogation du corpus — lexer, parseur récursif descendant (where / and / or /
not / parenthèses / =, !=, >, >=, <, <=, contains, in / order by / limit), évaluateur sur
cinq domaines (findings · runs · evidence · agents · candidates), erreurs nommées avec
leur position, temps mesuré, et un **self-test de 14 assertions réelles** exécuté dans la
page (14/14 — c'est lui qui a attrapé le bug du parseur : word() n'avançait pas le
pointeur). **02 · the relationship graph** : l'engagement en un objet connecté — 27 nœuds,
23 arêtes, chacun dérivé des champs du canon ; hover, clic, clavier, lectures, et les deux
traces (la vie entière de F-001 ; F-002 ouverte, critique). Le premier rendoi superposait
tous les nœuds à l'origine — le piège du chantier 150 (l'animation CSS transform écrase
l'attribut transform SVG) ; corrigé selon la convention du dépôt (coordonnées absolues sur
les enfants), re-vérifié. **03 · the chain, verified from the bytes** (`lib/chain.ts`) :
sérialisation canonique des 12 paires, **SHA-256 par WebCrypto**, chaque bloc scellant le
digest de son prédécesseur, la tête de chaîne affichée, la vérification recalculée depuis
les octets — et **l'expérience de la forge** : on édite les octets d'une paire, on la
forge, et le vérificateur nomme la première divergence (e08 forgée → divergence e08) **et
la cascade après elle**. La page evidence exécute désormais le même vérificateur réel
(`?verify=1` l'auto-lance) — l'animation minutée est morte. **04 · the severity, argued**
(`lib/cvss.ts`) : la formule CVSS 3.1 de la spec FIRST, calibrée pour que **chaque vecteur
reproduise exactement le score déposé** (vérifié par recherche exhaustive des 1296
vecteurs avant d'écrire le canon) ; les huit leviers exposés avec le glossaire de la spec,
le score recalculé en direct, le delta contre le dépôt = la contestation, quantifiée — et
les jambes contestables nommées à voix haute (F-001 : PR:N contre « any registered
session » — flip : 8.2 → 7.1 ; F-003 : AC:H — flip et la contestation *monte* 7.4 → 9.1 ;
F-005 : jambes contredites par sa propre repro, 3.1 → 5.3). Le desk de l'engagement
linkera désormais : « argue it in arithmetic ».

**QA** : tsc 0 · build 62/62 statiques · **24 routes en production locale, 0 erreur
console** · le balayage d'interactions complet (requêtes, self-test 14/14, graphe, chaîne,
forge attrapée e08, sévérité 8.2 → 7.1 → 8.2 → 3.1) · **performance mesurée** : workbench
60 fps, pire écart 17 ms, 0 long task, **rafIdle 61 = le plancher du display — aucun coût
ambiant ajouté** ; toutes les routes console inchangées vs le final 150 · deux rondes VLM
(le défaut de nœuds superposés attrapé en r1, corrigé, re-noté 7/10).

## Status — 2026-12-25: CHANTIER 133 (REBUILT) — THE FULL-SITE VISUAL RECONSTRUCTION : THE READING ROOM, THE FIELD MANUAL, THE LEDGER, THE ATLAS, THE COVENANT, THE INSTRUMENT

**Mandat** : plus une belle page d'accueil entourée de pages ordinaires. **Le point de
départ réel** : le 133 original (rounds 1+2, commits `3780265`/`b0154c2`) n'a jamais été
poussé et le sandbox a été recyclé — le code était perdu ; reconstruit depuis `ffab1d3`
sur les preuves survivantes (spec du rapport, captures r1, VLM Trident, facts.json).
**Livré** : 16 routes reconstruites, 8 directions artistiques distinctes dans la même
marque papier/encre/acide — essays en « reading room » (specimen `cat essays/<slug>.md`
avec manifeste honnete : mots réels, TL;DR numéroté, lettrine, exhibits numérotées,
sources en ledger, progression de lecture + scroll-spy), guides en « field manual »
(Working Definition, index ON THIS PAGE sticky numéroté, rail de workflow connecté,
disclosure mobile), guides-index en « manual cover » (colonne éditoriale en retrait,
stat rail, rangées avec stats de structure réelles), about en « ledger » (cadre
spec-sheet, bande nuit des 8 faits vérifiables, la lettre du fondateur comme artifact),
solutions-hub en « operations atlas » (one-punch 80.64px, carte nuit du standard de
proof F-001 CVSS 8.2 canon, index atlas), les 4 pages audience à l'échelle appariée
51.84px + « situation path » animée par audience (SMIL, gated), security en « covenant »
(plaque no-certifications, ledger DOES papier vs NEVER nuit), status en « instrument »
(légende à points + comptes réels). **Méthode** : composites r1-vs-rebuild + VLM sévère
×4 rounds + calibration pixel (titre guides x=251 vs 250 ; h1Size reproduits : 80.64 /
54.72 / 51.84 / 48.96). **QA** : tsc 0, build 40/40 statiques, e2e 32 routes 200, 0
console, 0 spill (desktop+mobile), interactions vérifiées (progression, scroll-spy,
exhibits, SMIL, disclosure). Round final : 8/8 CLOSE — pas PARITY (le brief le
demandait : honnêteté sur ce qui reste). **Déploiement** : commits GPG signés 100%,
push via PAT (jamais imprimé), Vercel → harchsecurity.tech vérifié live. **Piège
consigné** : le server 3100 périmé a resservi un manifest mort (CSS 500) — kill propre
avant chaque capture ; voir qa/chantier133-r/QA-REPORT-133.md.

---

## Status — 2026-12-25: CHANTIER 130 — THE THREE FLAGSHIP EXPERIENCES : THE REPORT READER, THE ENGAGEMENT CONSOLE, FOUR DISTINCT SOLUTION DEMOS — ONE CANON

**Mandat** : « The flagship report reader / The engagement dashboard journey / Solutions pages » + continue
au-delà. **Livré** : (1) `/report` — le lecteur de rapport flagship : rail de sommaire sticky avec scroll-spy,
filtres sévérité/statut réels, paires requête/réponse DÉPLIABLES, chaînes d'attaque, diffs + remediation,
chronologies de custody, navigation prev/next + flèches clavier, impression (flip des tokens CSS vers papier),
copie-JSON réelle ; (2) EngagementConsole sur /how-it-works — scrubber 5 jours (auto 8s, clic épingle),
roster d'agents, ledger des findings qui évolue, segments de remediation, run log typé, fin sur le beat
d'honnêteté « day 68 — came back » ; (3) quatre démos DISTINCTES par page solution : DealDesk (startups),
RedTeamOps (security teams), DeliverySurfaces (engineering), EstateMap (enterprise) ; (4) cohérence :
components/canon.ts = source unique (F-001 IDOR canon #482/#512, F-002 exports, F-003 invoices #491,
F-004, F-005, C-017/C-021 dropped, HR-041, run 041→061), mega-menu + footer + sitemap + homepage +
black-box tour → /report, report → strip histoire (console/triage/finding). **QA** : tsc 0, build 40/40
static, e2e 0 fail (33/38 + 5 vercel-only), sweep 14 route×viewport : 0 erreur console, 0 spill (sonde
ancestor-aware), interactions vérifiées live (filtres, tabs, expand, flèches, scrubbers, pins, clipboard),
VLM : report 7.5/10 ship, console ship, estate 9/10, dealdesk 8/10, re-revues mobile confirmées.

---

## Status — 2026-12-25: CHANTIER 126 — LA PASSATION WORLD-CLASS : 6 RONDES DE FIX MESURÉES, LA MACHINE GEO RENDUE, 38/38 LIVE

**Mandat** : « it needs to be perfect 100 % » — auditer le site v2 livré au 124 au standard « entreprise internationale de cybersécurité que un CTO/CISO mondial prendrait au sérieux », corriger ce qui est réel, réfuter ce qui est faux — par MESURE, jamais sur parole de modèle de vision. **La méthode** : capture live Playwright (desktop 1440 + mobile 390, défilement fin pour déclencher les reveals, erreurs console collectées) → revue VLM au standard world-class → tri de chaque allégation par crop dédié + mesure DOM → fix → re-capture → re-revue. **Les ronde**s : r1 (14 pages, ~400 constats bruts) → r2 (4 pages) → r3 (10 pages, certification) → r4-r6 (ciblées). **CONSOMMÉ PAR LA MESURE, CORRIGÉ** : (1) le pied de page — l'arbre à 5 colonnes vivait dans ~700px, presque chaque libellé plié en deux lignes, et le filigrane HARCH franchissait la rangée des liens légaux sur CHAQUE page : restructuré (marque / arbre pleine largeur à 200px par colonne, 0 plié mesuré, filigrane 0.03 terminant AU-DESSUS de la barre basse) ; (2) les sections argent (ClosingCta, FinalCta) dépendaient d'un Reveal à observateur d'intersection — un déclenchement manqué laissait une bande noire VIDE de ~600px avant le pied de page (constaté sur le live) : elles rendent désormais inconditionnellement ; (3) le Reveal lui-même : vérification à chaque trame de scroll (rAF) en plus de l'IO — un saut rapide ne ratera plus jamais une section — ET la garde no-JS : `[data-reveal]` ne cache rien sans JavaScript (html.js, script inline avant première peinture) — 40 éléments invisibles sans JS → 0 ; (4) les héros solutions laissaient la moitié droite du premier viewport vide — ScopeCard honnête (scope écrit / lecture seule / preuve rejouée / retest) sur les 4 pages, desktop ; (5) la console de l'agent coupait ses textes à 390px (en-tête, constats) — en-tête responsive, truncate intérieur, libellés raccourcis — 0 rognage mesuré ; (6) les comptes du mock se contredisaient (« Open findings — 07 » pour 2 constats) — 02 partout + « 12 fixed / 30d » ; (7) la puce Pre-pilot de la ScopeCard portait le vert du vivant — neutre comme toutes les autres ; (8) le bandeau final de /status pointait vers /status (bouton mort) — ClosingCta à secondaire contextuel ; (9) la légende de /status définit « pre-pilot » (le terme n'est plus un quatrième mot en dehors de la légende des trois) ; (10) la lettre d'annonce ne porte plus le bandeau qui annonce la lettre ; (11) le bandeau d'annonce tient UNE ligne à 390/768/1280/1440 (compact sous lg, phrase complète à partir de lg — il s'entassait sur 3 lignes à 390) ; (12) points clés d'articles : 14px par item (avant ~7px), ligne d'auteur « By Amine Harchelkorane — founder » ; (13) contact : écart héros→formulaire resserré ; (14) tiroir mobile fermé = inert. **LA MACHINE GEO RENDUE** (perdue dans le rewrite v2, reconstruite) : robots.ts accorde NOMMÉMENT 15 crawlers de moteurs de réponse (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-User, Claude-SearchBot, anthropic-ai, Google-Extended, PerplexityBot ×2, DuckAssistBot, Amazonbot, Applebot-Extended, meta-externalagent, YouBot) ; **llms.txt** à la racine (faits copiables et vérifiables — pré-pilote assumé, le standard à trois règles, pages clés, RSS) ; **FAQPage JSON-LD** sur le home et chaque FaqBlock — les moteurs qui le lisent reçoivent les mêmes réponses honnêtes que les visiteurs. **RÉFUTÉS PAR CROP/MESURE (consignés)** : « deux polices dans le héros plateforme » (même fonte, poids différents), « bande vide 600px sur /writing » (cartes présentes, 80px d'écart normal), « casse incohérente » (tout minuscule, cohérent), « glyphes cassés » (la marque Signal rendue propre — artefact d'aliasing), « nav coupée / bandeau tronqué en haut » (artefact de capture mi-scroll : scroll-behavior:smooth + attente 250ms → le script attend 900ms), « dates futuristes » (décembre 2026 = le mois courant — le modèle de vision ignore le calendrier, documenté trois fois), « pill chevauchant la section enterprise » (bandeau propre entre sections), « READ THE WRITING circulaire en pied de page » (le pied de page se répète sur tout site — standard). **La cohérence du temps verbal** : les pages plateforme disaient « Harch attacks what you ship » au présent à côté de puces « Pre-pilot » — alignées sur la voix des solutions (« is being built to… », code-review/cloud/agents « planned »), how-it-works gagne sa puce de statut ; security gagne l'engagement de conception concret (en-tête x-harch-request-id sur chaque requête, adresses fixes publiées pour l'allowlist au pilote) ; la pillule du home troque « global from day one » contre « scope in writing » (chaque claim vérifiable). **Vérifié final** : build 0 erreur (38 routes), typecheck 0 erreur, **E2E live 38/38** (32 routes + marqueurs, 5 redirections vercel.json, honeypot /api/lead, garde honnêteté), 0 erreur console sur les captures finales, CI/CD verte à chaque push (6 déploiements ce chantier). Outillage : scripts/capture_126.py (BASE + OUT paramétrables, défilement fin, attente smooth-scroll), measure_126.py (débordements, filigrane, pliages, zones vides), vlm_126.sh (lot VLM réutilisable). Preuves : qa/chantier126/ (captures r1/r2/r3/final, vlm ×3 lots + triage, e2e-live-final.json, QA-REPORT-126.md).

## Status — 2026-12-25: CHANTIER 125 — LE 404 DE PRODUCTION : DIAGNOSTIC COMPLET, LE PROJET `harchsecurity`, LE HIJACK v1 DES ROUTES /api/* FERMÉ, LA CI/CD REBRANCHÉE

**L'incident** : harchsecurity.tech servait 404 NOT_FOUND depuis le push v2 du chantier 124 (constaté par le fondateur à 01:45 UTC, ~3 min après la promotion). **Diagnostic mesuré, étape par étape** : commits poussés et signés ✓ ; build Vercel SUCCESS ✓ ; déploiement production READY+PROMOTED avec alias corrects (harchsecurity.tech DANS la liste) ✓ ; DNS basculé par le fondateur de Cloudflare vers les NS Vercel (ns1/ns2.vercel-dns.com) pendant l'incident — re-vérification forcée par API (nsVerifiedAt) et zone parfaite (ALIAS @ → cible Vercel, ALIAS * sauvage, TXT google + DKIM Resend + CAA intacts) ✓ ; www.harchsecurity.tech 307 vivant, sous-domaines frères (app/docs/lab.harchsecurity.tech, autres projets) 200 — mais l'apex renvoie x-vercel-error: NOT_FOUND : **l'entrée routeur (hôte apex → projet) était absente de l'edge**. Toutes les réécritures API ont échoué : re-attach du domaine au projet ×3, assignation d'alias directe (v2 aliases), 2 déploiements production neufs (Git + API), cycle promote/rollback, PATCH domaine. **La cause** : la promotion v2 (Next.js remplaçant le site statique Python v1) a cassé la liaison edge du couple (apex × projet `harch-security`) ; état bloqué côté plateforme. **Le fix** : projet Vercel NEUF `harchsecurity` (prj_GlO8mkg3nrpCRTU02pLt1TbRHOUA) ; déploiement prebuilt local (`vercel pull` → `vercel build --prod` → `vercel deploy --prebuilt --prod`) ; domaine détaché de l'ancien projet, rattaché au nouveau → **200 LIVE en ~20 secondes** — la liaison fraîche s'écrit normalement, c'était le couple qui était mort. E2E live complet : **38/38** (32 routes + marqueurs de contenu, 5 redirections vercel.json, honeypot /api/lead, garde honnêteté). **LE HIJACK v1 DÉCOUVERT SUR LE LIVE** : sans exclusions, le zéro-config Vercel construisait ENCORE les fonctions Python v1 (api/scan.py, api/report.py, api/lead.py v1.1.0-chantier114) et les montait à /api/* — /api/scan répondait 400, /api/report 200, et **le formulaire v2 POSTait à l'API v1** (contrat de réponse faux, validation v1). Fix : .vercelignore réécrit — /api /content /site /data /brand /docs /qa /scripts, pyproject.toml, uv.lock, .python-version, *.md exclus du DÉPLOIEMENT (tout reste dans git pour l'histoire) ; v2 n'importe rien de ces chemins (contenu dans lib/content/, assets dans public/). Rebuild : sortie sans fonctions Python ; live : **/api/lead 405 sur GET (la route v2 seule propriétaire), /api/scan 404, /api/report 404**, /en /fr 308, /pqc-scan 301→/status. **CI/CD REBRANCHÉE** : le domaine vit sur `harchsecurity`, sans lien Git (la connexion GitHub manque sur le compte Vercel — action dashboard : Settings → Login Methods → GitHub) — workflow GitHub Actions `.github/workflows/deploy.yml` (npm ci → vercel pull → build --prod → deploy --prebuilt --prod) + secrets VERCEL_TOKEN/VERCEL_ORG_ID/VERCEL_PROJECT_ID posés chiffrés via l'API GitHub : **chaque push sur main redéploie la production**. L'ancien projet `harch-security` garde l'intégration Git et continue de construire — il ne sert rien. **Hygiène domaine** : auto-renew ON ($49, expire 2027-11-28 — il était OFF) ; NS définitivement chez Vercel (zone zeit.world, serviceType transition external→zeit.world) ; enregistrements email Resend (DKIM resend._domainkey, CNAME send/rsend → forge.rmta.net) préservés ; **le routage email Cloudflare (SPF v=spf1 include:_spf.mx.cloudflare.net) est mort avec la bascule NS** — à reconfigurer si des adresses @harchsecurity.tech étaient réellement actives (le SPF de l'ère Cloudflare ne servait plus dès la bascule). Outillage : scripts/e2e_v2_production.py (BASE paramétrable, sans-suivi des redirections, garde honnêteté à motifs de claim), scripts/check_domain_live.py, scripts/set_gh_secrets.py, zone-backup-2026-12-25.json. Preuves : qa/chantier125/QA-REPORT-125.md.

## Status — 2026-12-22: CHANTIER 123 — LE SCANNER SE SOUVIENT AUSSI (la mémoire courte du haut du tunnel)

**Réassessment post-122 (mandat : « Find the next biggest opportunity, and keep building »)** : le Compte Recensement a la mémoire complète — mais le SCANNER (/pqc-scan, le haut du tunnel et la page à plus forte autorité) oubliait chaque visiteur anonyme : aucune raison de revenir, aucun pont vers le compte. **Livré** : « RECENT SCANS — IN THIS BROWSER » sur /pqc-scan (EN/FR) — les derniers scans de CE navigateur (localStorage `harch.scans.v1`, ≤12, dédupliqués), badge de verdict, date, compte à rebours recalculé au rendu, « Scan again » (repassage en mode hôte unique, scan relancé sans retaper), « Add to Census estate » (/account/estate?hosts=), et le lien du rapport citable UNIQUEMENT tant que le jeton vit (6 h — pas de lien mort, l'honnêteté 121) ; ligne d'alerte « N expiring within 30 days » (accord singulier EN+FR) — la raison de revenir ; note d'honnêteté (rien côté serveur ; le compte garde la mémoire complète). **Fix i18n trouvé au passage** : les badges du tableau des constats étaient codés en dur en anglais depuis le chantier 38 (la page FR les affichait en anglais) — localisés, gate E2E. **Vérifié** : build 462 pages / audit_dist 0 problème (l'outil ignore désormais les href construits par le JS inline — documenté dans le script) ; **E2E qa123_scanner.py 17/17, 0 erreur console** (panneau vierge caché → scan → rangée → dédoublonnage → alerte 30 j → scan-again → lien estate → jeton expiré : aucun lien offert → clear → FR complet) ; **VLM 5/5 PASS** (3 itérations) ; **réfuté par mesure** : « 28 days au lieu de 20 » — dump DOM = 20, référence non recollée transcrite 2-0, artefact de raccord de capture pleine page (connu depuis le 50) ; **défaut réel corrigé** : « 1 expirent sous 30 jours » → formes singulières EN+FR (+ forme EN manquante qui laissait la ligne nue, attrapée par le gate E2E). Robustesse : échappement d'attribut sûr pour le localStorage arbitraire, scroll-margin-top sur le panneau. Preuves : qa/chantier123/ (QA-REPORT-123.md, e2e_report.json, captures ×5 + dom-at-capture.json, vlm/SYNTHESE.json).

## Status — 2026-12-22: CHANTIER 122 — LA MÉMOIRE DU PARC : LE RECENSEMENT SE SOUVIENT

**Mandat fondateur (Chantier 122) : « BUILD THE MEMORY OF THE CRYPTOGRAPHIC ESTATE. Make the history genuinely useful, make changes understandable, give customers a compelling reason to return regularly. Be completely honest about what is operational, what depends on unavailable infrastructure, and what is only planned. »** Le Compte Recensement passe d'un inventaire statique à un produit qui se souvient : **coffre v2** (migration v1→v2 sans perte : last_visit, journal ≤150 événements, score_history ≤120 jours, historique ≤30 mesures/hôte, étiquettes MSP), **moteur de diff** (chaque mesure traverse historique → diff → journal → score → rendu ; événements localisés : renouvellement +N j, expiration avancée -N j, EXPIRÉ, hybride PQ perdu/gagné, changements TLS/émetteur, constats QV, échecs/reprises), **la ronde** (re-scans automatiques des mesures >7 j à l'ouverture, ≤8/visite, séquentielles et visibles ; à la fin, le bandeau « depuis votre dernière visite » se recalcule SANS rechargement — prouvé E2E), **bandeau du matin** (hôtes modifiés / expirent sous 30 j / expirés / hybrides PQ perdus), **tendance deux courbes** (pression QV ambre + couverture PQ verte, un point/jour, SVG inline, rétrocompatible), **tiroirs d'historique** (6 mesures, deltas, étiquette, rapport citable chantier 121), **rapport de parc HTML autonome** (chiffres + tendance + journal + tableau + ligne « comment lire le verdict » + méthodologie — l'artefact de gouvernance), **mur-facturation** (6e hôte → demande d'activation de bloc, topic `block` via /api/lead, facturation manuelle par e-mail), **i18n complet EN+FR** (le coffre reste neutre en langue). **Ligne deux couches** (r2) : le cas mixte (certificat QV + hybride PQ — le cas d'école mesuré du produit) se lit sans friction, sur l'écran du parc ET dans le rapport de parc — l'audit VLM du digest le lisait comme une incohérence avant la ligne. **QA a trouvé 6 défauts réels, tous corrigés** : (1) panneau de reprise /account cassé depuis le 118 (cont_d manquant au payload — « Cannot read properties of undefined », les deux langues) ; (2) verdict mensonger « no migration pressure » sur un scan en échec ; (3) **3 liens comparaison morts sur /fr/pqc-scan EN PRODUCTION depuis le 120** (slugs FR vs pages publiées aux slugs EN) ; (4) sommaire flottant nav.toc qui recouvrait Re-scan/Remove des premières lignes (allégation VLM CONFIRMÉE au DOM, 54×28 px — exclut désormais les écrans noindex) ; (5) chemin interne du dépôt (docs/CHANTIER-118/A2Z-MAP.md) affiché sur écran public ; (6) verdicts codés en dur en anglais. **Réfuté par mesure** : « contraste illisible » de la section privacy (corps 15,12:1, note 4,59:1 — AA atteint, scripts/measure_contrast_122.py). **Honnêteté d'infrastructure affichée** : la note sous la ronde dit la phase 2 (planification serveur + alertes e-mail) ; le consentement à la création du compte dit ce qu'il fait ; .ics dans VOTRE calendrier fonctionne même sans nous. **Vérifié** : build 462 pages / sitemap 454 / 0 doublon ; audit_dist 0 problème (le scan marqueurs-parasites ignore désormais le code <script>, contenu rendu toujours couvert — documenté) ; **E2E navigateur qa122_estate.py 46/46, 0 erreur console** (parcours complet, scan RÉEL harchsecurity.tech, ronde → bandeau sans rechargement, exports inspectés, mur+block, FR complet) ; API lead 24/24 (+block), scan 43/43, report 82/82 ; **VLM 8/8 PASS** (3 itérations de boucle, coffre peuplé de 5 mesures TLS réelles + fixtures antérieures documentées — disclosure au rapport QA). Preuves : qa/chantier122/ (QA-REPORT-122.md, e2e_report.json, captures ×8, vlm/SYNTHESE.json, artifacts). Workbench : estate_js_122.txt + splice/sync/iterate dans /home/z/my-project/scripts/.

## Status — 2026-12-21: CHANTIER 120 — LA SURFACE COMPARAISONS : 3 PAGES PROGRAMMATIQUES EN/FR + LES TROUS DU GLOSSAIRE FERMÉS

Suite directe du chantier 119 (lentille CISO — visuel) et du « Next » du 118 (comparaisons, trous glossaire — rapports SEO 01/02). (1) LES 3 COMPARAISONS (build_compare.py, NOUVEAU — 454 pages au total, +6) : /compare/ssl-labs-alternatives, /compare/pqc-readiness-checkers, /compare/tls-ssl-checkers — EN/FR, indexables, self-canonical, hreflang via le mécanisme v4, sitemap 0.8 (446 URLs, 0 doublon), JSON-LD Article + FAQPage, fil d'Ariane Resources. La MATRICE : 8 outils (SSL Labs, internet.nl, Mozilla Observatory, CryptCheck, ImmuniWeb, Hardenize, SSL Shopper, Harch), 6 colonnes (gratuit, inscription, verdict PQ, pages indexables, langue, note sourcée) — un fait documenté par cellule, chaque ligne LIANT sa source (robots.txt ou page outil, ouverts et vérifiés en recherche — harch-seo/02 §1), datée « verified 21 December 2026 ». AUCUN benchmark inventé : ce que chaque outil fait est documenté par sa propre page ; les limites de Harch sont DANS la matrice (pages de rapport par scan = feuille de route, 40 profils seulement, propriétés publiées uniquement). L'ANGLE MESURÉ : 29/40 sites phares négocient X25519MLKEM768 (Index PQC, 21/12/2026) — la donnée qu'aucun listicle concurrent n'a. Contenu UNIQUE par page (pas de traduction molle) : ssl-labs-alternatives = pourquoi sortir de SSL Labs (3 raisons documentées) ; pqc-readiness-checkers = les 3 couches qu'un contrôle PQC doit voir (kex, signatures, inventaire) ; tls-ssl-checkers = les 4 profondeurs de contrôle. MAILLAGE INTERNE : la page outil /pqc-scan (haute autorité) lie les 3 comparaisons dans sa section CTA ; chaque page lie ses 2 sœurs + l'Index PQC + le scanner. (2) LE GLOSSAIRE COMPLÉTÉ : les 2 trous critiques (rapport 02 §6 : « tls-1-3, hybrid-key-exchange → 404 vérifiés ») fermés — tls-1-3 (RFC 8446 : RSA kex supprimé, FS obligatoire, 1 RTT, 0-RTT) et hybrid-key-exchange (X25519+ML-KEM = FIPS 203, « safe if EITHER resists », X25519MLKEM768 déployé Chrome/Firefox/CDN) — 52 termes, related croisés avec les slugs existants (ml-kem, harvest-now-decrypt-later, nist-ir-8547, cryptographic-agility). (3) CONVENTION : chemins IDENTIQUES EN/FR pour /compare/* (comme tout le site : /fr/pricing, /fr/account) — le mécanisme hreflang v4 suppose l'équivalence stricte ; le premier essai (slugs traduits) a produit un canonical FR faux + une URL sitemap morte, corrigé avant tout push. (4) QA : test_build.sh OK (454 pages, parité 226, sitemap 446/0, 22/22 URLs) ; captures serve_dev 0 erreur console ; VLM matrice PASS (« cleanly structured, no truncation or overlap, professional » — le « wash-out » initial était l'animation .reveal non déclenchée, pas un défaut). **Next : guides how-to (check-certificate-expiration…), annuaires externes (rapport 01 §2), IndexNow post-déploiement, phase 2 Blob/email du compte.**

## Status — 2026-12-21: CHANTIER 119 — LA LENTILLE CISO : L'ENTREPRISE CRÉDIBLE AU PREMIER VIEWPORT (4 rondes VLM live, 5 pages × 2 langues, 0 → PASS)

Mandat fondateur : « GO BIG. GO DEEP. DO THE WORK. — Harch Security doit devenir une entreprise de cybersécurité sérieuse, internationalement crédible… compréhensible par des dirigeants, réellement utile aux équipes techniques. » (1) LA MÉTHODE : capture live production (9 pages EN/FR, 0 erreur console) → audit VLM au standard « CISO de banque » → fix → re-audit, jusqu'à 0 défaut bloquant. L'audit initial a produit **22 constats** sur home/scan/account/estate/pricing — dont 5 qui tuaient la crédibilité entreprise : (a) le consentement du compte disait « the founder sees who opened an account » (lu comme anti-signal : « could kill the conversion »), (b) le badge « ≈ 3 MIN READ » sur l'OUTIL de scan le faisait lire comme un article de blog, (c) les boutons à cellule flèche se lisaient « two detached buttons / broken UI » sur 5 pages, (d) ~55 % d'espace mort à droite des formulaires (scan + compte), (e) « Census account » jamais défini. (2) LES FIXES GLOBAUX (template.py + main.css + main.js) : cellule flèche TRANSPARENTE sur les 6 variantes de bouton (le corps traverse, un seul objet — verdict final « one single continuous block, PASS ») ; bandeau advisory : phrase ponctuée + séparateur matériel avant « read the standards ↗ » (plus de « 2035read » collé) ; logo : em Security à contraste renforcé ; pill langue : pas de soulignement trompeur ; --fs-hero 120px → 92px max (le titre cesse d'être le mur) ; ligne rotor du H1 en display:block (le « security , » à gap est mort — le suffixe virgule vivait en item flex anonyme) ; hero-proof vidéo à .85 ; badge temps de lecture exclu des outils/écrans (pqc-scan, pqc-assessment, pqc-index, account) ; pillule « 13 pages » du hero remplacée par « prix publiés — sans appel commercial ». (3) LE SCAN (build_v4.py) : la charte du scan occupe la moitié droite du hero — 4 lignes VRAIES et vérifiables (une poignée de main, aucun sondage, rien stocké — le code de api/scan.py est public et log_message y est supprimé —, aucun compte requis), jargon « no-store » réécrit en langage direct (« the scan function's code is public — and it keeps nothing »), onglet « Estate — up to 5 hosts » → « Multiple hosts — up to 5 », secondaire du hero → la page produit (« How this scanner works ») au lieu d'un renvoi commercial. (4) LE COMPTE (build_account.py + site_data_offers.py) : panneau de définition à droite du formulaire (« The account, defined » : un compte = un parc, 3 puces, prix publié, résidence des données) ; consentement réécrit en déclaration de traitement professionnelle (« I agree to a minimal server record — my e-mail and the date… Nothing else is sent. ») avec « Privacy policy » LIÉ vers /privacy (le texte mort était lu « overpromise ») ; « Name or alias (for the record) » → « Name or company (optional) » ; privacy_d FR/EN réécrite sans la phrase fondateur ; bande de prix orpheline supprimée (le prix vit dans le panneau) ; hero /account/estate : le claim dit le produit au lieu de répéter le prix ; boutons FAB (partage/aide) retirés des 2 écrans d'application. (5) LES TARIFS (build_v4.py) : bande de prix au PLEIN conteneur (hors hero-copy 64rem — la « coupe de tableau » au bord droit est morte) ; « 0 → €9/month » → « €0 → €9/month » ; « EN / FR » remplacé par « No sales call » dans la ligne de preuve ; « Request a demo » DÉMOTÉ hors du hero (un seul CTA primaire — l'audit tenait le co-égal pour une friction que « No sales call » promet d'absenter) ; cartes libellées « Baseline assessment » avec unité explicite. (6) LE HOME (build_site.py) : sous-titre capitalisé sans « engineered » répété, CTA secondaire épelé (« Post-quantum assessments — fixed fees ») et descendu au format standard (plus de co-égal), preuve « published prices — no sales call ». (7) VLM : 3 rondes → r1 (8 constats résolus sur 5 pages, 3 restants : seam outline, co-égal tarifs, wrap des puces) → r2 (6 fixes ciblés) → r3 (pricing PASS « deliberate icon affordance », scan PASS, account : seam acid) → r4 final : account « one single continuous block — PASS ». 0 erreur console sur 9 captures locales (serve_dev, Vercel-fidèle). (8) Batteries : test_build.sh OK (444 pages, parité 221, sitemap 436/0, 22/22 URLs). **Next : comparaisons programmatiques (ssl-labs-alternatives, tls-checkers), trous du glossaire (tls-1-3, hybrid-key-exchange), annuaires (rapport 01 §2), phase 2 Blob/email — le chantier 120 ouvre la surface SEO.**

## Status — 2026-12-21: CHANTIER 118 — LA CARTE A→Z : LE COMPTE RECENSEMENT, LE CHEMIN PUBLIÉ, L'INDEX PQC MESURÉ + LA MACHINE GEO

Mandat fondateur : « concentre-toi sur un seul produit, rends les arguments réels — des arguments qu'on doit créer. Pourquoi mes taux et prix sont affichés ? C'est à toi de décider. Un seul type de compte. Comment tout se gère de A à Z — la connexion, la première connexion, la création de compte, le marketing, tout. Crée une map, cartographie la zone, dessine le chemin par lequel on les fait passer. » (1) LA CARTE d'abord, écrite AVANT d'implémenter : docs/CHANTIER-118/A2Z-MAP.md — diagnostic complet, LA décision (un type de compte : le Compte Recensement ; prix publiés 0 €/9 €/1 900 € ; mur = 6e hôte), LE chemin en 10 étapes, la machine SEO/GEO, le cycle de vie A→Z ; 4 rapports de recherche subagent (GEO 55 URLs vérifiées / SEO programmatique / mots-clés EN+FR / comptes-pricing) dans /home/z/my-project/harch-seo/. (2) LE correctif fondateur : les prix au PREMIER viewport de /pricing — bande de prix dans le hero (Scanner €0 · Census 0→€9/mois · Baseline €1,900), l'audit VLM hérité (« PUBLISHED FIXED FEES » sans chiffre visible) contredit par VLM re-audit PASS. (3) LE COMPTE : /account + /account/estate (EN/FR, noindex,follow, hors sitemap par design — exemption enseignée à la batterie) — coffre local sans mot de passe (théâtre refusé, dit sur la page), enregistrement serveur minimal via api/lead.py (topic signup), bandeau de synthèse (hôtes/expiration/QV/PQ — JS sur données réelles), tableau du parc (comptes à rebours, verdicts, X25519MLKEM768 ✓), score de parc → évaluation, suggestions crt.sh, exports .ics J-30/14/7/1 + CSV + fichier de parc, compteur N/5, MUR au 6e hôte adjacent au formulaire ; E2E navigateur réel exécuté (signup → estate → 3 scans réels 74/38/85 jours → mur « Your 6th host opens a block ») via scripts/serve_with_api.py (serve_dev + les VRAIS modules API) — 0 erreur console. (4) LA FALAISE DANS LE SCANNER : blocs « SAVE THE ESTATE » juste après le verdict (position corrigée sur audit VLM pleine page : PASS) — les hôtes scannés partent vers /account?hosts=. (5) L'INDEX PQC Harch, MESURÉ : scripts/measure_pqc_index.py re-scanne 42 sites phares avec le scanner de PRODUCTION — 40/42 mesurés, 29 hybride X25519MLKEM768, 36 TLS 1.3, médiane 83 jours ; les 2 manqués NOMMÉS avec leur erreur ; données commises (data/pqc-index/), build hors-ligne déterministe ; /pqc-index (EN/FR, JSON-LD Dataset, dénominateur 40/42 expliqué) + 80 profils /tls/<hostname>/ (VLM PASS : « CTAs contextuels excellents ») ; 2 bugs réels d'api/scan.py corrigés au passage (SAN = tuple de paires, l'accès .get échouait silencieusement — lemonde 1 SAN, lefigaro 20). (6) GEO : robots.txt autorise NOMMÉMENT 13 crawlers d'IA (corpus + RAG), llms.txt à la racine (faits copiables : prix, FIPS 203/204/205 du 2024-08-13, RSA/ECC 2030/2035 — sans illusion, Google ne le lit pas), SoftwareApplication price 0 sur le scanner, titres/metas branchés sur les requêtes prioritaires (« Free TLS scanner — post-quantum readiness check » / « Scanner TLS gratuit »), fil d'Ariane scanner corrigé « Home / Post-quantique / Scan », sitemap +86 URLs hreflang (436 total, 0 doublon). (7) VLM : 6 verdicts (pricing PASS, scanner pleine page PASS, profil PASS, index PASS conditionnel→corrigé, estate mur/score/exports PASS après 5 correctifs réels : compteur « 5/5 — the next host opens a block », mur adjacent au formulaire, bandeau de synthèse au premier viewport, noms d'hôtes nowrap (vérifié DOM), CTA « Add hosts » neutre) ; les truncations au bord bas des captures viewport = artefacts de cadrage, réputés par captures pleine page et mesures DOM. (8) Batteries : test_build.sh OK (444 pages, parité 221, sitemap 436/0, 22/22 URLs dont /llms.txt + les 4 nouvelles familles), API 43/43 + 22/22. Rapport : qa/chantier118/QA-REPORT-118.md. **Next : comparaisons (ssl-labs-alternatives…), guides, annuaires (rapport 01 §2), IndexNow post-re-mesure, trous du glossaire (tls-1-3, hybrid-key-exchange), phase 2 Blob/email.**

## Status — 2026-12-15: CHANTIER 117 — LA PORTE VLM « PERFECT 100 % » SUR LES PAGES JAMAIS AUDITÉES (+ violation de licence fermée)

Mandat fondateur : « go continue working on the project screenshot and vlm analyse the website it needs to be perfect 100 % — continue what already exist ». (1) Périmètre : les 19 pages/composants que les chantiers 115/116 n'avaient jamais soumis à la porte VLM (method, solutions, industries, blog, glossaire, pqc, about, services/mdr, docs, get-started EN ; method + pqc FR ; home mobile ; 404 ; article zero-trust) — défilement complet avant capture, 0 erreur console sur les 19. (2) CONSTAT GRAVE : `blog-zero-trust.webp` portait un filigrane « Unsplash+ » répété en grille — image premium NON libre entrée au 112 via la recherche web (registre : title vide, auteur « — », « free-platform (Unsplash) »). Remplacée par « Vault door — Reserve Bank Museum, Wellington » (Buffy May, CC BY-SA 2.0, Commons) — QC VLM « rendu éditorial haut de gamme » + contrôle final PROPRE ; alt EN/FR et registre complets. Balayage du lot : les 8 autres couvertures + careers-hero + cat-architecture/cloud tous PROPRES. `careers-hero.jpg` (Pexels, propre) voit sa ligne de registre explicitée ; les 3 « réserves » lib-* sans provenance (affichées « — / — / — » sur /media-credits public) sont purgées (récupérables dans l'historique). (3) DIX bugs réels corrigés, tous mesurés au DOM : fil d'Ariane sous l'en-tête fixe (badge « ≈ N MIN READ » partiellement derrière l'en-tête sur toutes les pages à fil — l'adjudication du 115 comparait le top du badge à la HAUTEUR de l'en-tête sans l'offset advisory) ; logo 404 encre-sur-encre (règle .sig-mark directe sur le svg, héritage inefficace — 16:1 désormais) ; CTA « Get started » mobile replié sur 2–3 lignes (nowrap, vérifié 360–414 px) ; console secteurs 1,86:1 (paire symétrique ink-1/paper, tient en mode sombre) ; libellé « profiled » désaligné (grid-column:2) ; console secteurs 7/9 (tranche [:7] contredisant la ligne de preuve « 9 sectors ») ; assistant /get-started né sous le pli (pastilles à 863 px, question à 892 px pour un viewport 900 — précédent 115 : les prix au premier écran) ; /about trois blocs à 129 px de pas (185 px désormais) ; TOC flottant recouvrant la couverture d'article (n'apparaît plus qu'après la première section) ; FAB partage sur la fin du rail A→Z (le « Z coupé » de trois rondes — rail dégagé + FAB caché ≤559px comme le FAB aide). (4) Faux positifs réfutés au DOM et documentés (barre d'action par conception — 28 px de marge à fin de défilement ; « PQC assessment coupé » right=366/390 ; h2 /about identiques à 31,68 px ; rythme --sect-pad standard ; sélecteur « EN » = langue cible, aria-label complet). (5) Preuves : test_build.sh OK (358 · 178/178 · sitemap 354-0 · 13/13) ; boucle VLM 4 rondes → **19/19 PASS, 0 bloquant, 0 a_corriger** (qa/chantier117/vlm/SYNTHESE.json) ; rapport qa/chantier117/QA-REPORT-117.md ; outillage réutilisable : scripts/capture_117.py, vlm_117.py, adjudicate_117.py, replace_blog_zero_trust_117.py. (6) Commits SIGNÉS rétablis (clé RSA-4096 F958F180145DFA8B, clé publique uploadée sur le compte GitHub — la clé du 114 n'a pas survécu au recyclage sandbox, comme documenté au 114 §5). (7) Restent fondateur : GITHUB_LEADS_TOKEN toujours absent de l'env Vercel (storage_mode « logged » re-testé ce jour — docs/leads-activation.md, 5 min), Search Console non vérifiée (DNS TXT), vagues D/E/F du 113 en attente.

## Status — 2026-12-13/14: CHANTIERS 115/116 — LE PREMIER ÉCRAN D'ARGENT + AUDIT VISUEL COMPLET (entrée récapitulative ajoutée au 117 — ces chantiers n'avaient pas mis à jour ce fichier)

115 (mandat : « make HS HARCH SECURITY generate real money ») : les trois niveaux à tarif publié (Baseline 1 900 € / Estate 4 900 € / Regulated 12 500 € HT) montent dans le PREMIER écran de /pricing en cartes tier-card ; ligne de preuve hero-proof sous le hero des pages de conversion (pricing/contact/demo) ; /products CTA « PQC knowledge center » ; badge « temps de lecture » retiré des pages de conversion. Diagnostic honnête : relais lead inerte tant que GITHUB_LEADS_TOKEN n'est pas défini ; zéro indexation de recherche. Rapport : qa/chantier115/QA-REPORT-115.md — verdict PASS. 116 : audit visuel VLM complet du parcours d'argent — 0 bloquant / 0 a_corriger sur 21 segments (7 pages EN+FR) après 4 itérations capture→audit→fix ; bugs réels corrigés : viz87.dependency_mini (dicts interpolés en « api_ecdsa_p256.k » géant), blast_radius (JSON brut déversé — BLOQUANT ×2), terminal hero statique sans-JS, StepWizard étapes superposées, offer-strip CTA en barre pleine largeur, m3-dot glyphes superposés, méga-menu colonne sombre en couleurs papier, cta-band invisible, lecture des figures labo (dimensions intrinsèques), still mission 2,5/255 de luminance remplacée, footer 23 liens scindé + signature 12px, M2 rail plafonné 8 chemins + légende, M4 grille dense, flèches orphelines toutes étiquetées, grilles 10 cartes orphelines → 2 colonnes, contrastes fs-2xs 11→12px. Commit : d8f5a1b (signé).

## Status — 2026-12-13: CHANTIER 114 — LE DERNIER KILOMÈTRE DU REVENU (mandat : « make Harch generate real money »)

Mandat fondateur : ne plus s'arrêter à planifier/rapporter — trouver ce qui compte pour le revenu et l'exécuter. (1) Diagnostic mesuré EN PRODUCTION ce jour : scan live OK (TLS 1.3 + X25519MLKEM768 + ECDSA deprecated_2030 rendu par l'API sur harchsecurity.tech lui-même), les 3 API vivantes, l'offre publiée intacte (€1 900/€4 900/€12 500) — MAIS un lead de test soumis au /api/lead réel répond `storage_mode: "logged"` : chaque lead ne vivait que dans les logs de fonctions Vercel que personne ne lit. Le visiteur croyait avoir contacté l'entreprise ; personne n'était notifié. Le dernier kilomètre du revenu cassé silencieusement. (2) Correctif : relais GitHub dans api/lead.py (v1.1.0-chantier114) et api/report.py (v1.2.0-chantier114) — quand `GITHUB_LEADS_TOKEN` est défini dans l'env Vercel, chaque lead OUVRE AUSSI un ticket privé dans HarchCorp/harch-security → e-mail au propriétaire en quelques secondes (la chaîne GitHub par défaut). Inertie totale sans la variable (zéro appel réseau — prouvé par test). Chaîne de stockage : relais → Blob (si BLOB_STORE_ID) → logged ; le relais n'échoue jamais le stockage ; le jeton n'apparaît jamais dans une sortie. (3) Preuves : 18/18 tests (scripts/test_relay_114.py — inertie, mock 201, repli 401, spam sans réseau, report.py miroir) + non-régression 22/22 (test_api_lead.py) et 52/52 (test_api_report.py) + test RÉEL de bout en bout (scripts/test_relay_live_114.py) : le jeton du remote git (jamais affiché) a ouvert le ticket QA « Lead HAR-A19E5AB1A6 — other — Harch QA — chantier 114 » dans le dépôt privé via le chemin de code exact qui tournera sur Vercel — le fondateur a reçu l'e-mail correspondant. (4) Activation : docs/leads-activation.md — 5 minutes dans le dashboard Vercel (jeton dédié scope repo → `GITHUB_LEADS_TOKEN` → redeploy → curl de vérification) ; inventaire mesuré des env vars du revenu (SCAN_TOKEN_SECRET actif par dérivation Vercel ; Blob et Resend optionnels au même endroit). (5) Commit non signé ce chantier : la clé GPG privée n'a pas survécu au recyclage du sandbox (l'export .asc = clé publique seulement) — identité Vitalcheffe conservée, signature à restaurer comme au 110 (clé publique : download/vitalcheffe-signing-key-2026-12-13.asc). (6) Suite revenue : kit de prospection sortante (prospects réels + séquence e-mail EN/FR + scan public du candidat comme accroche) en cours de production — le scan public rend chaque premier e-mail vérifiable.
## Status — 2026-12-13: CHANTIER 112 — GLOBAL MEDIA REPLACEMENT (photographie professionnelle, vidéo cinématique, acquisition et intégration)

Mandat fondateur : « The current photography and video quality is unacceptable » — programme complet d'acquisition de média réel. (1) Baseline de reprise : branche `archive/pre-chantier112-2026-12-13` + tag `pre-chantier112-fcd13f7`, rebuild vérifié byte-identique avant travaux. (2) Audit scripté des 356 pages (`scripts/audit_media_112.py`) : 232/354 pages sans AUCUN média, 27 images IA (Ch111), 4 clips désert v23 (dunes/tempête/CNC — hors sujet PQC), 100 % des alt vides, hero d'accueil = tempête de sable. (3) Recherche concurrentielle RÉELLE (`qa/chantier112/research/competitor-media.md`) : 9 homepages rendues headless, vidéos ffprobed, grade/pan mesurés → 15 principes directionnels (photographier le réel, grade sombre désaturé, boucles mutées 8-30 s, macro d'ingénierie). (4) Acquisition multi-canal : Openverse API (licences CC vérifiées), Wikimedia Commons API (4 passes + catégories), z-ai image-search filtré plateformes libres → 289 candidats, 203 téléchargés, QC visuel VLM par 9 planches-contact → 34 gagnants + 3 clips (IBM Quantum System Two hero / fibre optique / assemblage quantique — IBM Research & Jeffrey Beach, CC BY 3.0). Manifeste de provenance complet (`media-manifest.json`) + page publique bilingue **`/media-credits`** (attribution CC BY satisfaite) + crédits pied de page mis à jour. (5) Intégration : `media_plate()` gagne srcset responsive (-960/-640), alt bilingue (34 entrées), les 3 scènes vidéo renommées real-fiber/systemtwo/quantum partout (0 référence morte), `fetch_footage.py` réécrit (variantes still webp régénérées DANS le pipeline — fini les binaires one-off), stills re-sélectionnées par NETTETÉ (variance Laplacien — le still-quantum du hub blog était flou), nouveaux placements : hero plateforme, hero crypto-intelligence, about, careers, couverture sur les 16 articles, `/media-credits` ×2. (6) Correctifs QA trouvés par la boucle VLM : cat-architecture (signalétique de musée lisible comme « capture ») → remplacée par la façade brutaliste N&B CC0 ; bannière advisory recouverte par le header au mobile (bug PRÉ-EXISTANT : `--adv-h` mesuré avant webfonts → 53 px vs 70 px réels) → re-mesure sur `document.fonts.ready` (main.js) ; intro dupliquée /media-credits supprimée ; plate portrait centrée mobile. (7) Preuves : `test_build.sh` OK (358 HTML · parité 178/178 · sitemap 354-0 · 13/13 URLs), 24 captures 3 viewports **0 erreur console**, vidéo hero prouvée en lecture (readyState 4, 1280×720), audit final : 0 référence manquante, 0 alt vide, 94 médias référencés, 148 pages matériellement améliorées (122 média remplacé + 26 sorties de l'état sec). Avant/après : `evidence/before-after.jpg`. Rapport : `qa/chantier112/QA-REPORT-112.md`. Registre des licences : `docs/design/media-ledger-112.md` (relève `footage-ledger-v23.md` — clips désert retirés, historique git intact).

## Status — 2026-12-12: CHANTIER 110 — COHÉRENCE DE LANGUE EN↔FR, BOUT EN BOUT (l'axe que l'outil du 108 ne voyait pas)

Mandat : « Go continue working on the website delete every old thing » (suite) + dump par le fondateur du contenu servi de la home EN — qui expose du FRANÇAIS dans « The chain, end to end » au milieu d'une page 100 % anglaise. (1) Baseline mesurée avant tout changement : ecf1ad29… == live (état 109). (2) L'outil du 108 (eval108_parity) ne regardait qu'UN sens (anglais dans FR) — scripts/audit_lang110.py ajoute la direction manquante (FR dans EN, tier accents + mots fonctionnels) sur les 336 pages : 2 fuites réelles confirmées, tout le reste adjudiqué par mesure (fr/platform 233 mots = artefact épinglé verbatim — écart assumé 108 ; CNDP = nom propre ; design-system = guide interne FR miroir noindex ; glossaire 42/40 boutons = lettres dérivées des données ; homographes ; « 36 · 32 % » = mislecture VLM, le HTML dit 28). (3) Correctifs racine : viz87._STEPS porte désormais la description EN (chain_diagram full lisait le FR des deux côtés) ; build_site._chain_facts loc-aware aligné sur la salle des instruments ; viz87.exposure_distribution branche enfin les libellés FR écrits au 87 (la table L les portait, le code ne lisait que l'élément EN) ; readiness FR « packages » cohérent avec sa propre légende ; lisibilité mobile des figures par le procédé du 92 (SVG masqué sous 640 px, liste .viz-m lisible 14,4 px AVEC barres proportionnelles aux couleurs réelles — la nature graphique survit ; portée #figures uniquement) ; compteurs desktop 6,48 → 8,63 px effectifs, 0 débordement getBBox. (4) Preuves : byte-scope — 332 pages changées uniquement par la signature footer (mécanisme 105, le CSS a changé), 0 page avec autre contenu, en/index.html + fr/index.html seuls contenus modifiés ; VLM ×4 : en-chain « 100 % EN » 5/5 étapes, fr-figures libellés FR compteurs lus, mobile « lisibles sans zoom, barres différenciables » ; ≈15 allégations VLM, 3 confirmées par mesure, 12 réfutées ; test_build.sh OK (336 · 167/167 · sitemap 332-0 · 13/13). Rapport : qa/chantier110/QA-REPORT-110.md. Live vérifié ~75 s après le push 2eb8b35 (VERDICT : PASS) : /en/ chaîne 100 % anglaise (0 fuite FR), /fr/ libellés d'exposition français (0 fuite EN), .viz-m servi, CSS fingerprint main-422ce093ed 200 contenant les règles 110, JS 200, diff live↔local = références fingerprintées uniquement (zéro différence de contenu). Note : clé GPG de signature renouvelée (3E86F6C8, ed25519, même identité) — l'ancienne 354692DC perdue avec le recyclage sandbox ; clé publique exportée download/vitalcheffe-signing-key-2026-12-12.asc, à enregistrer sur GitHub pour restaurer les badges Verified.

## Status — 2026-12-12: CHANTIER 109 — « GO CONTINUE WORKING ON THE WEBSITE DELETE EVERY OLD THING » (hygiène totale, pages byte-identiques)

Mandat fondateur : continuer le site ET retirer tout l'ancien. Règle de fer du 108 respectée à la lettre : jamais sacrifier le produit réel — ici le site servi reste BYTE-IDENTIQUE, seul le mort part. (1) Baseline mesurée AVANT tout changement : rebuild complet → dist/en/index.html sha256 ecf1ad29ac1bc337… (83 364 octets) == HTML servi sur harchsecurity.tech, sitemap.xml byte-identique au live (la build est déterministe). (2) Cartographie des dépendances AVANT chaque suppression (imports de build croisés avec les scripts supprimés → gen_styleguide_58 restauré — dépendance de build_site.py ; artefacts épinglés canoniques dans site/src/harch/data/ ; fingerprint_assets_65.py = étape du buildCommand Vercel). (3) Supprimé : 584 fichiers, 471 635 lignes — research/ (245 fichiers, 74 Mo de captures de référence et crawls dont le langage vit désormais dans le site + docs v25), preuves QA 60/106/107 + e2e_report.json (le 108 reste LA preuve courante ; chantier65 reste, régénéré à chaque build), 148 scripts one-off (22 outils vivants conservés : build/batterie/production/harness 108/suites API/intake/gpg), 71 docs dépassés (00–10, 24–34, CHANTIER-87..92, v10/v21/v22, phases design — conservés : clone_protocol_v22, v23/v24/v25, ADRs, manifestes v25, dictionnaire généré), data/ racine (doublons octet-identiques des artefacts épinglés), 13 fichiers de média mort (ambient-*/poster-* sans référence — ambient-sahara.mp4 conservé : fallback de fetch_footage), main_old_99.css.bak, RESET_REPORT.md (reset défait par la reprise), Caddyfile. Tout récupérable via l'histoire git, zéro force-push. (4) Correctif de fond — l'écart assumé du 108 « ~11 Mo de vidéos jamais référencées dans dist » est FERMÉ : real-dunes (7,3 Mo) + real-dust-phoenix (3,6 Mo) + ambient-* étaient copiés dans dist SANS référence ET re-hachés dans /assets/cache/ (doublement : ~23 Mo servis pour rien). Correctif dans fingerprint_assets_65.py (post-build du buildCommand — donc après l'écriture de TOUTES les pages, base + v4) : scan des références /assets/video/… sur tout le HTML/CSS/JS/JSON/XML construit → purge de dist/assets/video de tout fichier non référencé ; piloté PAR LES RÉFÉRENCES (modes dégradés couverts, scan vide = repli, jamais pire qu'avant). Premier essai dans build_site.py RÉFUTÉ PAR LA MESURE : les pages v4 s'écrivent APRÈS build_site.main() → 13 stills référencés manquaient (2 pages blog non identiques) → correctif déplacé post-build complet, edit réverti — leçon : le filtre vit au dernier étage de la chaîne. (5) Preuves : 336/336 HTML byte-identiques à la baseline (0 changé), homes == live (ecf1ad29/07ee1d13), 67 fichiers retirés de dist (33 médias morts + 33 copies hachées + 1 .bak), 0 ajouté, dist 42 Mo → 19 Mo (−23 Mo, −55 %, pages identiques) ; test_build.sh OK (336 · parité 167 · sitemap 332-0 · 13/13) ; API 43/43 ; servage local : médias vivants 200, morts 404. Rapport : qa/chantier109/QA-REPORT-109.md. Sandbox racine nettoyé pareil (scripts reset-era, tool-results, preuves root, rapports obsolètes ; .env/.git-push-token/.gnupg désindexés du dépôt local de sécurage — intacts sur disque, jamais imprimés).

## Status — 2026-12-11 (suite): CHANTIER 106 — REPRISE DEPUIS LE CHECKPOINT + BOUCLE VLM « PERFECT 100 % » (mandat fondateur)

Après le reset (entrée ci-dessous), le fondateur ordonne la reprise du travail sur le site existant (« go continue working on the project … screenshot and vlm analyse the website it needs to be perfect 100 % … continue what already exist go go go »). Exécuté : (1) restauration de l'implémentation depuis archive/pre-reset-2026-12-11 (ec3f07ec) — site/ (99 fichiers, __pycache__ et les 14 modules de contenu exclus, restés canoniques dans content/), scripts/ (153), les 36 docs chantier ; qa/ (1 380 fichiers de preuves historiques) et prototypes/ (162) restent dans l'archive uniquement ; build_v4.py importe le contenu depuis content/ (zéro duplication — blobs vérifiés identiques). (2) Baseline vérifiée : build local BYTE-IDENTIQUE au live (sha256 dist/en/index.html ffbbfcd1… == HTML servi sur harchsecurity.tech ; idem fr/ 017e3eb0…). (3) Boucle VLM fondatrice (protocole 105) : 15 captures 1600×900 + mobile 390, grille stricte référent Palantir, chaque allégation tranchée par mesure DOM/pixels — 12 allégations réfutées par la mesure, 7 classes de défauts réels confirmées et corrigées : vidéos hero en 404 SUR LE LIVE (préfixe ambient- systématique alors que les fichiers réels sont real-*.mp4 — la footage v23 ne jouait jamais en production) ; contraste hero-sub 2.92:1 → 6.23:1 (scrim renforcé + couleur opaque) ; fuite [hidden] écrasé par display:grid (textarea « parc » visible sous l'onglet SINGLE HOST + .scan-results + .to-top → garde [hidden]{display:none!important}) ; bouton to-top mort (is-on jamais togglé → vivant, mesuré) ; thème sombre : h1/CTA/chrome noirs sur la footage (var(--paper) inversé → crème figée #f6f4ef) ; vidéos page-heroes mortes mais téléchargées (~3.5 Mo/page interne → émission retirée, seul home garde <video>) ; bouton thème VIDE en sombre (sélecteur :not([data-theme=dark]) sans préfixe html matchait body → lune jamais affichée). (4) Batteries TOUT VERT sur l'état final : build 336 / parité 167 / sitemap 332-0 / 13-13 URLs / audit_dist 336 aucun problème / e2e_next_102 10-10 (0 erreur console) / API 117-117 / mobile 390 sw==cw / 0 fuite [hidden] / toggle soleil-papier lune-sombre mesurés. Preuves : qa/chantier106/ (23 captures, 15+8 verdicts VLM, measure.json, QA-REPORT-106.md). Commits signés Vitalcheffe, push PAT, déploiement Vercel re-activé (buildCommand valide à nouveau).

## Status — 2026-12-11: WEBSITE IMPLEMENTATION RETIRED (full reset, founder mandate)

The legacy website implementation is retired completely. All development on it stopped: no Chantier 91 phase 4, no further CSS or visual layers, no module redesigns, no motion work, no A–Z index work. Removed from the working tree: the deterministic site generator (site/), the chantier-91a prototypes (162 files), the accumulated QA evidence (1,380 files), the pipeline scripts (149 of 154) and the website-specific docs (36) — 1,818 files, 523,445 lines, recoverable only through the checkpoint refs. Preserved: the three product serverless functions (api/, 117/117 tests green post-reset), the 14 content source modules (content/), SEO and pinned reference data (data/), the brand identity (brand/ — Signal marks, lockups, fonts), all research including Chantier 90 captures (research/), the foundation documentation (docs/) and the platform foundation branch (feature/foundation-r1). Recovery checkpoints pushed BEFORE deletion: archive/pre-reset-2026-12-11 + tag reset-recovery-2026-12-11 (the real pre-reset state, ec3f07ec — the founder's referenced 02651a8 was dangling after the 2026-12-10 main rebuild; it was fetched by SHA and re-anchored as archive/chantier91-state-02651a8 with its 188-commit ancestry). Production untouched: nothing deployed, nothing removed from the live Vercel deployment. Full detail: RESET_REPORT.md. The next website will be reconstructed from A to Z in a separate effort on this clean baseline.

---

## CHANTIER 121 — LA LIGNE DE PREUVE (2026-12-21)

**Mandat fondateur (Mission 121) : « Build something that serious organizations would genuinely want to use and pay for. »** Diagnostic : la carte A→Z promettait « rapports partageables » (étape 8) — ils N'EXISTAIENT PAS (la FAQ comparaisons l'admettait : « on the roadmap »). Un scan ne laissait aucune preuve citable. Deuxième constat : les données sectorielles (7 banques mesurées, toutes en certificat QV) dormaient dans measurements.json sans page pour le lecteur bancaire.

**(1) L'API rapport (api/report.py, +3 formats)** : `format=html` — page de rapport publique CITABLE, rendue depuis le jeton HMAC signé uniquement (rien de forgé ne peut y entrer), autonome (CSS inline, zéro requête externe), noindex + X-Robots-Tag (elle expire après 6 h — un moteur indexerait un verdict mort), l'expiration affichée sur la page, un hôte par URL (règle de citation). `format=cbom` — nomenclature cryptographique CycloneDX 1.6 : chaque algorithme annoncé par l'hôte devient un cryptographic-asset (primitive, OID exact, parameterSetIdentifier, cryptoFunctions), le verdict NIST IR 8547 en property par asset ; parc = 1 service par hôte. `format=pdf` inchangé. Probe : `html:true, cbom:true, version 1.3.0-chantier121`. Validation : les CBOMs passent le validateur STRICT CycloneDX 1.6 officiel (cyclonedx-python-lib 11.14, tests 10/10).

**(2) Le panneau de preuve dans le scan (build_site.py + main.css)** : « CITE THIS VERDICT » — copie de l'URL du rapport (clipboard + repli honnête), ouverture (GET), téléchargement CBOM (POST → attachment). L'URL est reconstruite du jeton VIVANT dans le DOM — un scan expiré ne peut pas être cité. Le CBOM parc (5 jetons) reste disponible en mode multi-hôtes. Le bouton long passe seul sur sa rangée — grid avec gap (le wrap flex collé se lisait « élément cassé »).

**(3) Les coupes sectorielles (build_pqc_index.py)** : /pqc-index/banking, /telecom, /media, /retail — EN/FR, sitemap 0.8, JSON-LD Dataset, hreflang. Chaque page RECOMPTE depuis measurements.json (7/9 banques mesurées, 4/7 hybride PQ, 7/7 certificat QV ; retail : 7/7 PQ — le seul secteur complet ; les 2 banques manquées NOMMÉES avec leur erreur). Copy sectoriel écrit pour le lecteur du secteur (rétention bancaire = harvest-now-decrypt-later ; médias = protection des sources ; CDN = retail passée la première). Liens depuis l'Index (« The sector cuts »).

**(4) Les CBOMs statiques** : /cbom/<hostname>.json — 40 fichiers générés au build depuis les mesures (40/40 validation strict CycloneDX 1.6), liés depuis chaque profil /tls/<host>/ (« Machine-readable »).

**(5) L'honnêteté réalignée** : FAQ comparaisons — « on the roadmap » remplacé par le fait (existe, expire après 6 h) ; llms.txt documente les deux formats + les 40 CBOMs statiques. serve_with_api.py délègue /api/report complet (jetons émis par le scan local — sys.modules api.report enregistré avant le chargement du scan).

**Batteries** : test_api_report.py 83/83 (33 nouveaux : HTML citable, CBOM, chemins HTTP, single-token-only, 401/400). test_api_scan.py 43/43, test_api_lead.py 22/22, test_build.sh OK (462 pages, parité 230, sitemap 454/0 doublon, 29/29 URLs — secteurs + CBOMs). E2E capture : scan réel → jeton dans le DOM → panneau de preuve → page publique rendue (titre correct) ; 11 captures, 0 erreur console. VLM : **10/10 PASS** (1 itération de fix : grid du bouton CBOM).

**Next** : phase 2 du compte (sync serveur + alertes e-mail quand Blob/MX), re-mesure trimestrielle de l'Index (les coupes recomptent seules), répandre les 4 pages sectorielles comme aimants à citations bancaires, paiement du bloc 9 € (Stripe quand le fondateur ouvre le compte).


---

## Status (pre-reset, 2026-12-10 — historical)

Healthy — **336-page** deterministic bilingual site + **two live serverless functions**, build/tests/E2E green; **Chantier 91 phases 1–3 (2026-12-09, sessions 36–37 — Full Frontend Transformation): PHASE 1 — the global chrome rebuilt to the Palantir reference (f91 « The Chain » layer live on ALL pages EN+FR: dismissible ADVISORY band with the real NIST IR 8547 deadline, minimal header, full-screen nav overlay with the 6 real pinned-artifact counters, footer-as-map 78 verified links, self-hosted Archivo/Space Grotesk/Plex Mono). PHASE 2 — the home hero rebuilt to the one-left-axis discipline (single x=43 rail, unified CTA pair, VLM 8.5–9/10). PHASE 3 (session 37) — ALL internal page-heroes (111 standard pages + the 3 historical variants --caps/--center/--compact, 114 hero sections across platform/pqc/products/solutions/industries/services/resources/get-started/pricing/contact/about/blog families) are rebuilt into ONE family: the measured baseline had THREE left edges per hero (eyebrow x=43, h1 x=784, CTA x=1028–1134 — v23 hero-copy as bottom-aligned space-between flex), bottom-loaded 72svh vitrine heroes, a hidden outline CTA everywhere (pre-existing v23 rule display:none — the pair was amputated on every internal page), a products hub with NO CTA and NO eyebrow, a solutions hub with no claim and its own centered composition, and single-crumb breadcrumbs echoing the h1. All fixed at the root: CSS layer 91.11 (append-only) puts eyebrow→H1→claim→CTA on the single left axis (measured 43/43/43/43 on 13 pages), restores the full CTA pair (81/81 heights, flat mask arrow, 12px gap), top-aligns content, adds the hairline separator, neutralizes the variant fractures; builder fixes retire the --center variant, add the products eyebrow + parallel-grammar CTAs, add the real solutions claim, and suppress single-crumb breadcrumbs (JSON-LD preserved). Batteries all green after fixes: build 336 / parity 167 / sitemap 332-0-dup / 13/13 URLs / DOM facts 16/16 (0 console, 0 overflow) / links 0 dead on 336 pages / E2E 110/110. VLM loop: platform 6.5→8/10 (pair restored + fold breathing), pqc 8/10, solutions 7→8/10 (claim added), products final 8.6/10 PASS, mobile 390px 8.3/10, light legibility verified by computed-color contrast math (16.18:1 ink-on-paper, 11.47:1 eyebrow), one VLM claim about the FR H1 contrast refuted at pixel level (17.33:1 measured + zoomed re-review). Report: docs/CHANTIER-91/QA-REPORT-91-PHASE3.md; geometry evidence qa/chantier91/captures/f91/page_hero_geometry.json; 14 VLM verdicts in qa/chantier91/vlm/heroes/.** Next: M1–M5 product walkthrough deepening and the motion pass. **PHASE 4d (session 39, post-recycle): the A–Z catalog joins the '/0.1' family — the uniform 31-card grid (v24 anti-pattern) becomes 31 indexed rows (mono /0.01–/0.31, title+claim, domain+arrow right, rows are links); filter chips and search verified in-browser (chip→4 rows, search→1, combined→0, reset→31); JS selector updated. VLM 2 passes: 'row system solid, scannable left rail' — 2 claims refuted by measurement ('SASE truncated' — scrollWidth==clientWidth; forced one-line claims rejected to preserve content). Sandbox recycle recovery: repo re-fetched from origin/main, batteries re-run green (61068 links 0 dead), 20 <picture> jpg fallbacks regenerated, script paths fixed; NOTE: GitHub push credential + GPG signing key lost in recycle — commits 4409339 and 0c72ba2 held locally unsigned, push blocked pending credential restoration. Report: qa/chantier91/vlm/heroes/vlm_az*.json.** **PHASE 4c (session 38): the platform's five service offerings (psvc) join the '/0.1' index family — mono /0.1–/0.5 pinned left, title+description in the main column, ↗ arrow right, rows are links; arrow/index/title tops measured EQUAL on every row (14905/15006/15107/15208/15309, pitch 101px constant). VLM 8/10 ('index column alignment ✓, row family consistency ✓, no broken states'). Report: docs/CHANTIER-91/QA-REPORT-91-PHASE4b.md §supplement.** **PHASE 4b (session 38): the products hub domain list joins the '/0.1' family — the static icon+title list becomes 7 clickable index rows (grid idx/name/count/icon, hairline bands, constant pinned columns measured x=1203/1346 across all 7 rows) linking to the real domain pages. Root-defect fixed: the domain icons had been invisible since origin (svg .ico has no size rule outside mega/cards — collapsed 0x0, measured; now 20x20). Two real defects chased and fixed by measurement (flex-shrunk <a> in the v23 flex <li> — width:100% was the root fix after the gridTemplateColumns dump revealed the 1fr track collapsing to title width; margin-left:auto legacy pushing counts). VLM 3 passes 6.5→8/10 ('shared vertical line PASS, banding+lockup PASS, no layout regressions'); VLM count-mismatch claim refuted by data (real sum 31 = heading). Report: docs/CHANTIER-91/QA-REPORT-91-PHASE4b.md.** **PHASE 4a (session 38): the platform's 'The seven modules' section is rebuilt to the founder's Palantir reference pattern (photos 4–6 'Our Software'): full-width hairline-banded rows with mono /0.1–/0.7 index baseline-locked to giant display module names, uniform 30px maturity badges (live acid / engineering / designed), one-line descriptions, native details/summary expansion (keyboard + a11y without JS, degradation = full content visible) — content strictly unchanged. Founder's 9 reference screenshots analyzed with VLM and archived (qa/chantier91/vlm/founder-refs/). VLM loop 5 passes: 8.5/10 final ('banding rhythm uniform, lockup holds, hierarchy clean'); 2 claims refuted at pixel/DOM level (keyboard-test focus ring misread as 'boxed border'; header tagline 'truncated' — actually complete, clipped:false measured + zoomed VLM reversal). Report: docs/CHANTIER-91/QA-REPORT-91-PHASE4a.md.**

## Chantier 91 phase 3 (session 37) — what exactly changed

1. Measured baseline first (`scripts/measure_page_heroes_91.py`, new permanent instrument): three left edges per hero on platform/pqc/resources/get-started/pricing/contact; indented h1 on industries/services; the --caps hub with CTA display:none; the --center hub as an isolated composition; products hub without eyebrow/claim-visible. All confirmed at getBoundingClientRect level, then cross-checked against 3 fresh VLM baseline critiques.
2. CSS layer 91.11 in main.css (append-only, same pattern as 91.10): hero-copy back to block flow on the header's left axis; min-height:0 (no more 72svh vitrine); unified CTA pair with flat currentColor mask arrow; hairline under hero; mono eyebrow without the decorative square; light-theme mappings measured (16.18:1); hero-anchors become a mono row on the rail.
3. Pre-existing major defect root-fixed: the v23 rule hiding the outline CTA on ALL internal heroes (the pair was half-missing site-wide) — restored, measured 81/81 with constant 12px gap.
4. Builder: single-crumb breadcrumbs suppressed (trail length ≤1; JSON-LD kept); products hub eyebrow + verb-led secondary CTA ("Enter the specialized branch"); solutions hub real claim + --center retired.
5. Refuted at the DOM/pixel level during the loop: FR H1 "barely legible" (17.33:1 measured; zoomed crop re-reviewed — VLM reversed itself), chain-card clipping (overflowX=0), "chevron" arrows (the mask is the flat ↗ glyph).
6. Report docs/CHANTIER-91/QA-REPORT-91-PHASE3.md; captures qa/chantier91/captures/f91-heroes/ (18); VLM verdicts qa/chantier91/vlm/heroes/ (14).

## Chantier 91 phase 1 (session 36) — what exactly changed

1. The 91A prototype mistake is NOT continued: work happens on the real site (template.py + assets), single website, single identity — per the founder's mandate.
2. Baseline evidence first: 4 VLM critiques of production (home/platform/pqc/products — qa/chantier91/vlm/baseline-*.json) with recurring defects identified (resting nav clutter, dead zones, capture-artifact lesson: scroll-reveal sections render as voids in full-page captures).
3. f91 chrome layer (A1/A2/A4/A5 + fonts) — template.py HTML, main.css layer appended via idempotent marker ==[f91]== (source: scripts/f91_css.py), main.js ES5 module appended (header state, advisory dismiss + --adv-h measurement, overlay open/close/ESC/focus-trap/scroll-lock).
4. Three real defects root-fixed during the loop (invalid `body.has-advisory` descendant selector hiding the header under the advisory band — P0 found by VLM; focus() failing during the 280ms visibility transition; acid-on-paper contrast 1.07:1 → 8.63:1 in light theme with computed-color verification) + 2 pre-existing defects fixed (localeless SVG dep-map links, /proof #pinned self-anchor).
5. New permanent batteries: check_f91_links.py (all internal hrefs + anchors across 336 pages — 0 dead), dom_facts_91.sh (16 pages: console/overflow/chrome/fonts), capture_91.sh (19 captures incl. interactive states).
6. GPG session keyring lost to sandbox recycle: new signing key 360FE13C (Vitalcheffe <amineharchelkorane5@gmail.com>) — all 91 commits signed.

## Chantier 87 (session 35) — what exactly changed

1. Sandbox recycle absorbed: repos re-cloned from remotes (harch-security @ c465e78 clôture 86), GPG session keyring intact (key 6EE58C35D4149897), baseline battery re-passed BEFORE any write.
2. New docs/CHANTIER-87/ (11 documents): AUDIT (WALL 1: repo audit with measured DOM facts + production audit + the VLM frame-artifact lesson re-confirmed), COMPETITIVE-INTELLIGENCE, EVALUATION-INTELLIGENCE (official public criteria of Black Hat Startup Spotlight 2026 + Cybersecurity Awards 6 weighted criteria, mapped honestly — customer impact = assumed blind spot, never fabricated), PAGE-BY-PAGE-REDESIGN (13 families), DESIGN-SYSTEM-87 (v26 tokens/components), INTERACTION-ARCHITECTURE (15 primitives with contracts), MOTION-SYSTEM, MEDIA-STRATEGY, IMPLEMENTATION-PLAN, QA-REPORT, RAPPORT-87.
3. New generator viz87.py (deterministic bilingual SVG dataviz from the pinned artifacts: exposure distribution, chain mini+full, fingerprint visual, readiness bars, standards timeline, dependency sample, facts band) + v26 CSS layer (+~400 lines) + v26 JS layer (+~380 lines: TerminalPlayer, ScrollChron, StepWizard with published weight matrix, TableExplorer, DistBars, VerdictTeach, CopyChip).
4. All new interactions are pre-rendered degraded (no-JS readable), keyboard-operable, ARIA-labelled, reduced-motion covered, provenance-adjacent — the 85 guarantees generalized.
5. Evidence: qa/chantier87/ (17 captures, 10 structured VLM analyses with 2 correction loops, dom_facts_avant.json + dom_facts_apres.json, capture/vlm scripts reusable).

## Chantier 85 (session 33) — what exactly changed

1. Sandbox recycle absorbed BEFORE any write: working copies were gone — harch-security re-cloned from the remote `bf458a7` (84 terrain closure, Verified), harch-tsf `8ca1c30`, harch-crypto-engine re-cloned for the KB battery; the GPG session keyring at /home/z/my-project/.gnupg survived (key `6EE58C35D4149897`, uid Vitalcheffe); baseline build re-passed on the untouched sources (334 pages, parity 166/166) before any edit.
2. New frozen artifact ecnull_case.json (10 766 bytes, sha256 48136231ab9f… pinned in docs/design/v25-modules-85-manifest.json): DETERMINISTIC extraction (scripts/extract_ecnull_case_85.py — re-run = identical bytes, demonstrated) of the chantier-81 founder case from the recorded store versions 1/5/6/7/8/9 of orc_796ace4e81; PINS now 5 artifacts, each verified at EVERY build.
3. M3 Governed Approval Flow — interactive replay: six pre-rendered stages (badges governance/validity/readiness, scope fingerprint, 13-asset scope with the 11 drift-entered assets marked, 5-entry verbatim decision log incl. the scope-drift entry signed by orchestration-1.0.0 and both human decisions by Vitalcheffe, blocking reasons with basis), prev/next/6 dots/reset navigation, per-stage store version cited, plain-language caption per stage; no-JS degradation = the six stages stacked (build-pre-rendered, zero client rendering).
4. M4 Migration Sequencer — interactive: 37 button-cards + 37 pre-rendered package sheets (readiness, governance, computed priority + factors, depends_on, coordination group, confirmed scope + fingerprint, work package, scenario, blocking reasons with code+detail+basis) + readiness filter (all 37 / blocked 15 / pending 22); the six preconditions cited; « an order, never a calendar » — no planning dates (provenance date 2026-12-08 only).
5. M1 CBOM Explorer — the 87-asset lab dataset explorer on the pinned assessment artifact: exposure-class chips (6 real classes with counts), id search, contextual row counter (« 16 / 87 rows · quantum-exposed · « rsa » »), every row carries its recorded basis (provenance per datum), block-level provenance (assessment + sha256) at the TOP (VLM correction), 27 recorded unknowns rendered as the dataset's own blind-spots panel.
6. M2 Path Walker — edge-proof: click an SVG edge → proof panel (relation id, endpoints, state, evidence); click a rail hop button → the same proof (the mobile affordance); click a source node → restart the walk from it; non-source nodes refused with a recorded message. Plain-language intro per module (guarantee 4).
7. Assets: main.css chantier-85 block (m3-* stages/nav/badges/log, m4-* controls/sheets, m1-* dataset/chips/dots, m2-proof), main.js three new state machines (m3 stage replay + reset, m4 sheet + filter, m1 dataset filter/search) + the m2 proof extension; motion via existing v25 tokens (--dur-fast/--ease-ui on interactive states), NO new decorative keyframes, prefers-reduced-motion covers the new controls.
8. Battery: build 334/330-URL-0-dup/parity 166/166, test_build 13/13, pins 5/5, DOM facts 41/41 EN+FR, e2e interactions 94/94 (real clicks, desktop 1280 + mobile 375 touch), e2e_chantier30 109/109 (local cleanUrls server added — the naive http.server 404'd clean URLs, the 7 initial failures were a server artifact, root-caused), api 43+22+52, kb 10/10, contrasts 27/27 (both themes), overflow mobile 0 px, tap targets ≥ 44 px, console clean.
9. Evidence: qa/chantier85/ — BRIEF-85 (the founder's verdict codified: 4 modules + 5 guarantees + the no-demo-as-client-scan wall), RAPPORT-85, audit/ (14 captures incl. interactive states + FR parity), vlm/ (structured SYNTHESE), dom_facts.json, e2e_interactions_85.py + json, contrastes_85.py + json.

## Chantier 84 (session 32) — what exactly changed

1. M5 first (the only server execution): /pqc-scan hero rebuilt as the v25 « Outil » archetype — the form (hostname + acid Scan button) sits IN the hero at viewport 1 (top 513px measured), « Learn more » demoted to a tertiary link under the form, « FREE SCAN — NO SIGNUP » eyebrow kept; api/scan.py untouched (43/43 + live).
2. Conversion hierarchy (audit §3.2.3 closed): /pqc-assessment hero primary = « Book the Baseline tier » ACIDE → contact?topic=audit, scan demoted to outline ON THIS PAGE, anchor ↘ « View the three tiers » → #tiers added to the tiers section; same acid-conversion pass on pqc hub, platform, products, solutions, services, industries, get-started, pricing, contact (Send), 404 (rescue = the scan).
3. Home hero: primary CTA acid + secondary outline (the white no longer competes with the terminal), Subhero sans-serif 18/28 replaces the mono-uppercase subtitle, blog widget docked INSIDE .hero-art under the terminal (one line, « replié » — zero overlap), navbar pill back to ivory chrome (VLM-confirmed double-acid defect, root-caused in the correction loop).
4. Navigation: one-line ROLE at the head of each mega (six roles), Post-Quantum = canonical Cryptographic Intelligence entry (Products mega band exports « The specialized branch ↗ » to /pqc; the PQC mega band carries a SINGLE action), chevron ▾ always visible on openable tabs, Platform stays a plain link (no caret), drawer densified (nav-sub indices per entry, drawer-links scan+lang, burger→X z-index 210 above the veil — the real close-visibility defect).
5. Modules M1–M4 on /platform (build_modules.py + data/): 4 pinned artifacts (sha256 verified at every build — a byte drift refuses it), chain 77→81 diagram + dated lab figures table (87 assets / 18 impacts / 173 paths / 69 constraints / 37 packages / 15 blocked), M1 interactive (pre-rendered fiches, blind spots first-class), M2 interactive (token-compressed 173 paths inline 18 KB, SVG presentation, per-hop rail with relation id/state/evidence), M3 static (the founder case: human approval Vitalcheffe, drift 1802cdee→c561c41d, stale, re-approval), M4 static (37 positions, 8 hard edges, « an order, never a calendar »).
6. Responsive: breakpoints 7→4 (500/760/1050/1500), tap targets ≥44px on the touch zone (the 58-element v25 blocker closed: skip/brand/ht-cta/join-roles/chip-route/module buttons), overflow 0px maintained.
7. Seams: 24px junction bands (hairline + mono section number) at the vision section edges — positioned on the media-band bottom edge after the VLM correction loop identified the true collision point.
8. Motion: v25 tokens merged (--dur-*/--ease-*), mega 420ms ease-nav, no new decorative keyframes, prefers-reduced-motion covers the new components.
9. Evidence: qa/chantier84/ — BRIEF-84 (five founder requirements + three walls codified before execution), RAPPORT-84, audit/ (23 captures incl. interactive module states), vlm/ (structured analyses + correction-loop re-verifications), dom_facts.json (37/37), contrastes_v25.json (new pairs AA, acid-on-light interdit enforced), lighthouse/ (vs pre-84 same-server baseline).

## Chantier 68 (session 17) — what exactly changed

1. ARTISTIC DIRECTION, not implementation: binding spec (DIRECTION-68.md), 4 hi-fi mockups (qa/chantier68/maquettes/), component board, 9 full-res captures, VLM-rated 3 times with the exact 67 rubric (6.7 → 6.6 → 6.8; baseline 6.4; comparable pages all +1). Zero production file modified (git diff dist/ + site/ empty by construction).
2. Founder arbitration encoded: A+B mandatory foundations, C secondary signature with hard caps (§3: hash kicker/divider/hero trame carry REAL verifiable data — SHA-256 of normalized content, 4/4 verified; zero hexagons, zero abstract patterns, ≤8% opacity, banned on mobile).
3. Mockup iterations driven by measured defects, not by the VLM score: light-theme acid contrast (acid never on light background — rule written into §1.3), 2030/2035 duplication replaced by a single 2024→2030→2035 timeline, product hero 7/5 with TLS handshake diagram, technique-mobile 290px horizontal overflow fixed (grid blowout, article.read min-width:0), product KPIs stacked single-column at 390px, FR switcher visible, bottom action bars in the page language.
4. The 4 blockers of 67 each got an objectively testable acceptance criterion + threshold + verification script + wave (anomalies.json → chantier_68.bloquants_critere_acceptation), status 'not started' — B1 typo wave 68 target defined (table §1.1), B2 services nav wave 69, B3 submit label wave 70, B4 img alt wave 72+.
5. Deliverables: DIRECTION-68.md (spec), 4 mockups, captures/ (9 PNG full-res), BRIEF-69.md (transition: scripts BEFORE code, shell scope, acceptance table), DIRECTION-ARTISTIQUE-68.pdf (8 p, FR, QA 11 pass / 1 documented warning: TOC density 34% inherent to 7 chapters, no filler added; sha256 db8f90f8…), scripts (capture_maquettes_68.py, injecte_hash_68.py v2 verify-mode, agrege_vlm_68.py, rapport_68_corps.py).
6. VLM honesty record: judge never exceeds 8, ±1 run noise, two geometrically-refuted allegations (product hero overlap — rectangles disjoint; report cover orphan dash — absent from extracted text). Score is a trend indicator; measurable criteria decide.

## Chantier 67 (session 16) — what exactly changed

1. UX/UI AUDIT of the production site (measurement only, zero site file modified — pixel-diff 0 px maintained by construction). Three instruments: scripted DOM audit (52 pages EN/FR top + 2 blog articles), VLM visual analysis of 28 full-page captures (desktop 1440 / mobile 390 × dark/light × EN/FR), and 6 scripted user journeys (prospect→contact, blog reader, EN→FR switch). All raw data in qa/chantier67/.
2. KEY FINDINGS (see qa/chantier67/anomalies.json — 4 blocking, 12 major, 5 minor): typographic scale fragmented (H1 4 sizes, H3 4 sizes, body 12px on 27 pages, H1 weight 600 lighter than H2 700); /en/services and /fr/services orphan pages (no nav link points to them); contact submit button has no text label; 22/22 images missing alt; 3 different FR labels for the same contact CTA; mega-menu PQC exposes 16 links with the free tool buried at #5; 5 competing CTAs above the home fold. VLM visual score: mean 6.4/10 (min 5, max 7) — clean but undistinguished.
3. JOURNEYS: all 6 pass functionally (desktop+mobile); header top-level = Post-Quantum · Products · Solutions · Resources · FR · Get started; blog articles lack visible dates; FR text 15-29% longer than EN without layout recalibration.
4. DIRECTION HYPOTHESES for chantier 68 (to be decided): A) mathematical rigor (strict visible grid, 8px spacing scale, unified type scale), B) editorial hierarchy (typed templates: commercial/technical/product/documentary pages), C) sober cryptographic texture (subtle hex fingerprints / prime-series ornaments <5% opacity). Explicit anti-goal: generic AI design (gradients, uniform rounded cards, gratuitous animations).
5. REFACTOR PLAN: 68 direction (spec + static home mockup in the 3 axes), 69 shell (header/nav/footer, /services anchor, CTA hierarchy), 70 key pages (home, contact, pqc-scan), 71 product pages (lazy 7350KB, CLS mdr), 72+ long tail (blog dates, alt everywhere). Each wave validated by the same before/after protocol as this audit.
6. Two LLM-synthesis claims rejected after verification (theme-inconsistency false positive — light captures were intentional test variants; mean score 5.9 → corrected 6.4). Report: qa/chantier67/AUDIT-UX-67.pdf (8 pages, French, QA PASS) + copy in download/.

## Chantier 66 (session 15) — what exactly changed

1. Measurement-only session (no site/code change): 66.1 baseline performance + 66.2 cache observation start.
2. 66.1 LABO (Lighthouse 12.8.2, simulate, Moto G + slow 4G): mobile home 86 (LCP 3375 ms, variance ±25 ms over 3 runs, LCP element = hero title text), pqc-scan 98, products 96 (7350 Ko transferred!), mdr 94 (CLS 0.116 — above 0.1 threshold), blog 98; desktop 99-100. 12 runs JSON in qa/chantier66/lighthouse/.
3. 66.1 TERRAIN: CrUX unavailable (PSI 429 quota ×3, API needs key, site under sample threshold) — honest finding documented in terrain-constat.txt; real INP to be measured later.
4. 66.1 SYNTHETIC (Chromium real network, N=5 fresh contexts, mobile emulated): TTFB ~25 ms, LCP 168-552 ms, CLS mdr confirmed 0.082 (real signal), INP proxy 16-100 ms (good range), full data in synthetique.json.
5. 66.2 cache observation: observe_cache_66.py (read-only) + 2 day-0 snapshots + daily cron 09:00 Casablanca (job 565426). Day-0: CDN HIT 4/4 fingerprinted, 304 5/5 families, 0×404 on 7 legacy URLs, revisit 14/14 from browser cache 0 Ko. NO cache rule touched during observation (founder constraint).
6. Future arbitrations backed by data (backlog): products 7350 Ko videos without lazy (candidate #1), mdr CLS ambient hero shift (reserve space), home mobile LCP 3.4 s (video weight, decision on field data when CrUX available). Chantier 67 proposal: wait J+7 of cache observation then arbitrate, with items 1-2 as prioritized backlog.

## Chantier 65 (session 14) — what exactly changed

1. 65.1 dead code: domain_rail() proven dead on every axis (0 direct call, no dynamic dispatch, second data-rail emitter loop_strip alive → rail JS kept, keyboard kept). Removed: 75 lines template.py + 130 CSS blocks (dcard/.rail-* minus xp-rail/loop) = -11.2 Ko CSS. Pixel: 7/8 pages 0 px, home 0 px outside video hero. Inventory 129→122 / 75→74 (documented: #0b0a09 dead-only + 6×#000 in dead rules). New reference 122/74.
2. 65.2 cache diagnosis (measured in prod): no cache rules in vercel.json → Vercel default max-age=0 must-revalidate everywhere; CDN HIT + 304 OK; browser: 6 revalidations/visit, 902 Ko hero redownloaded; URLs not fingerprinted.
3. 65.2 fix per founder rule (never long-cache a mutable): fingerprint_assets_65.py in buildCommand (93 assets → /assets/cache/<name>-<sha1:10>, originals kept, 330 HTML + CSS url/image-set + JS fetch rewritten; og-image + root favicons stay mutable with 304 revalidation) + vercel.json /assets/cache/(.*) = max-age=31536000 immutable; serve_dev.py emulates both headers for local tests.
4. Proofs: end-to-end invalidation (CSS edit → hash changed → new URL, old still 200); local faithful re-measure: visit 2 = 15/15 from browser cache, 0 Ko network (was 6 revalidations); /en/blog nav = 8 shared from cache. Walls on final state: build 13/13, e2e 29/29, hybrid 0/290, interactions 14/14, contrast 143/143, inventory 122/74, pixel 7×0 + home hero-only.
5. Process incident (documented): invalidation test used git checkout on main.css → reintroduced dead code silently; caught by inventory (129 vs 122), re-applied, all suites replayed green. Lesson: never git-checkout a modified file without stash.

## Chantier 64 (session 13) — what exactly changed

1. References locked BEFORE any change (qa/chantier64/): pixel captures + perf-images baseline measuring DOWNLOADED weight (not repo stock) across 6 pages × desktop/mobile. Key finding: LCP is textual on every measured page — no image is LCP.
2. Audit (usage, not stock): home served 2 decorative 110×66 thumbnails as 1152×720 JPEG (×10); blog served 9 portrait 448×793 cards as 1152×720 landscape (×2.6 + CSS crop); vision-sec decorative band downloaded 1152×720 (34.4 Ko) for a 1440×250 strip; posters (first screen), PNG icons, SVG logos: untouched (founder's rules).
3. Variants generated (gen_still_variants_64.py): thumb 480×300, card 640×1134 (cover-cropped at generation), band 1440×360 @35%; WebP q82 + same-size JPEG fallback. Originals kept in repo.
4. Wiring: `still_picture()` helper (template.py) — hero thumbnails NOT lazy (in-viewport, founder's rule), blog cards keep their existing lazy; dark glossary tile; vision band via CSS image-set(). Fallback statically proven (every <picture> has both files).
5. Dead code found: domain_rail()/DOM_IMG (dcards) is no longer called by any page — flagged for 65.
6. Quality proof (proof_images_quality_64.py, vs worktree of a197506): blog cards 38.1 dB / 1.33% perceptual-threshold pixels, vision band 43.9 dB / 0.22%, hero vignette 99 dB (identical).
7. Results: home -103.6 Ko (1 527.2→1 423.7), blog -192.2 Ko (817.6→625.4, -23%), other pages +0.2 Ko (CSS), desktop = mobile. LCP 148-324 ms stable, CLS 0. Walls: e2e 29/29, interactions 14/14, contrast 143/143, hybrid 0/292, build 13/13, inventory 129, pixel 7/8 pages 0 px (home diff = hero video frames + the two intended webp thumbnails, 2 px noise elsewhere).

## Chantier 63 (session 13) — what exactly changed

1. `template.py` `ambient_video()` — no more `autoplay`/inline `<source>`; URL moved to `data-ambient-src`, `preload="none"`, poster kept (static poster without JS).
2. `main.js` — v17 FILM LAYER implemented (the protocol was documented in a comment but never wired): IntersectionObserver (rootMargin 25%) attaches the source and plays on approach; pause off-screen and on hidden tab; reduced-motion and saveData keep the poster; no-IO browsers fall back to the old behavior.
3. Root cause fixed: `preload="metadata"` was ignored due to autoplay — the home downloaded real-dunes.mp4 (7 152 Ko) for the join-band section at 81% page height (82% of page weight), identical on mobile (390px).
4. Results (references locked BEFORE any change — qa/chantier63/): home EN/FR desktop AND mobile 8 677 → 1 527 Ko (-82%); visible-hero pages unchanged (products 7 628 Ko — the hero must play); LCP 148-420 ms (observer injected before navigation); CLS 0; no reflow when a video starts. Zero video bytes re-encoded — visual identity preserved (deterministic proof: 1 px / 12.7 M; 7 pages 0 px pixel-diff).
5. Proofs: e2e 29/29, interactions 14/14, contrast 143/143, hybrid 0/292, build 13/13, color inventory 129 (unchanged). Scripts: perf_video_63.py (LCP via add_init_script), proof_video_identity_63.py.
6. NOT done on purpose: no re-encoding, no multi-breakpoint sources (complexity > gain once deferred), upscale 1280→1440 cover kept.

## Chantier 62 (session 13) — what exactly changed

1. `main.css` — 3 adjacent same-query MQ pairs merged (89→86 blocks), cascade order intact, dark pixel 8/8 = 0 px. No behavior change.
2. Typography audit (network interception, not declarations): Figtree is a variable font (1 file covers 400-700; latin 20 156 o + latin-ext 10 280 o), IBM Plex Mono 3 files; 4-5 woff2/page ≈ 65 Ko. NO ghost weights: all declared weights are actually applied and downloaded. latin-ext preloaded on EN pages — kept (CDN-shared 10 Ko, complexity > gain). FR/EN/crypto/scientific glyph coverage verified by real rendering (œ renders via Figtree; fonts.check() false-negative on unicode-range subsets explained).
3. Perf baseline established (scripts/perf_62.py): home 15 req/8.68 Mo (93% = video 7 151+903 Ko — the real perf lever, flagged for 63), pqc-scan 9 req/426 Ko, blog 18 req/816 Ko. Before/after delta: 0 req, 0 bytes.
4. Color inventory reference moves to **129 legitimate occurrences** (61's 127 + the 2 late-61 light olive rules); replayable guard unchanged.
5. Session incident (fixed): a mishandled git stash left the MQ fusions out of the working tree mid-verification — detected via inventory (129≠127) and @media count (89≠86), selectively restored, stash dropped. Note: test_build.sh kills the dev server — restart before each suite.
6. Proofs: pixel 8/8 = 0 px, e2e 29/29, interactions 14/14, contrast 143/143, hybrid guard 0/300, build 13/13. qa/chantier62/ (RAPPORT.md, perf-avant/apres.md).

## Chantier 61 (session 13) — what exactly changed

1. `main.css` — 182 color literal replacements in 5 waves (309→127 raw occurrences): F7/F8 exact-value → existing tokens; F2 verdict tokens `--scan-*` (dark historical values, light = 58 semantics, AA); F3/F4 100 translucent veils → thémable bases `rgba(var(--ink-rgb),α)`/`--ivory-rgb`; F5 button cells `--cell-*`; explorers family accents → dedicated themed tokens + AA olive. MQ: 4 blocks (640×3, 639.98) merged into DS 649.98 (kills the 641-649 hybrid window: mobile drawer + desktop font).
2. New tools: `scripts/inventaire_hex_61.py` (replayable raw-color inventory = regression guard for the 127-legitimate-residue baseline), `scripts/migrate_familles_61.py`, `scripts/migrate_veils_61.py`.
3. `qa/chantier61/`: INVENTAIRE_HEX.md, FAMILLES.md (8 families, motivated CONSERVÉ/ALIAS/TOKEN decisions), MEDIA_QUERIES.md, RAPPORT.md.
4. Founder's rule « no mechanical replacement » enforced and it bit twice: pixel diff caught an unrequested value change (incident-box border restored to exact historical value); explorer accents needed dedicated themed tokens to stay readable in light.
5. Proofs: dark pixel diff 8 pages × 0 px at EVERY wave; build 13/13, e2e 29/29, interactions 14/14, contrast 143/143, hybrid guard 0/300; 15 home widths + 28 template×width combos, zero horizontal overflow, font 15/16 switch lands exactly at 650px.

## Chantier 60 (session 13) — what exactly changed

1. `main.css` — primitive remap block under `[data-theme="light"]` (aliases only, with anti-collision warning comment) + ~30 targeted light overrides (header/nav/mega/drawer/veil/grid/cta-band incl. `.v23` counters/forms/widget-blog/toast/lang-switch per page type) + theme-toggle styles; 8 background usages moved `--ink-2`→`--surface-1` (prod 58 regression repair).
2. `template.py` — inline pre-paint script in `<head>` (localStorage 'harch-theme'); theme-toggle button in header; `home-hero` body class (is_home) for video-scoped ivory controls.
3. `main.js` — toggle logic (aria-pressed, persistence).
4. `site_data_core.py` — i18n labels EN+FR.
5. `gen_styleguide_58.py` — sg toggle now uses the unified 'harch-theme' key.
6. New walls: `scripts/test_theme_hybrid_60.py` (0/300), `scripts/test_interactions_60.py` (14/14), `scripts/capture_light_60.py` (10 templates light); `test_contrast_matrix_59.py` extended to 8 contexts × 21 shell probes (143/143) with own-background composition + documented video case.
7. `docs/08_DESIGN_SYSTEM.md` §Chantier 60 + `qa/chantier60/` (RAPPORT, GARDE_HYBRIDE, INTERACTIONS, capture-light ×10, capture-avant/après).

## Chantier 59 (session 13) — what exactly changed

1. `main.css` — buttons/cards dark rules now reference semantic tokens (same values, zero visual change); 5 cta-band v23 arrow overrides restored to historical cell colours after the mask experiment; 26 `[data-theme="light"]` rules for the migrated families; focus-visible added to `.btn`, `.card-link`, `.term-card>a`.
2. `scripts/capture_public_59.py` (new) — before/after pixel diff with frozen animations + deterministic video frame; tolerance documented (0.0008%, measured mask-AA residue zero after technique rollback).
3. `scripts/test_interactions_59.py` (new) — real-state interaction tests, both themes.
4. `scripts/test_contrast_matrix_59.py` (new) — the exhaustive really-used combinations matrix (founder's vigilance point).
5. `scripts/gen_styleguide_58.py` — sg light shell fix: header `.btn-acid` ink/paper + cell #2a2620, lang-switch readable.
6. `docs/08_DESIGN_SYSTEM.md` §Chantier 59 + `qa/chantier59/` (RAPPORT, INTERACTIONS, MATRICE_CONTRASTES, captures avant/après).

## Chantier 58 (session 13) — what exactly changed

1. `main.css` — semantic token block + `[data-theme="light"]` block (~150 lines, after :root, before scenes; scenes untouched).
2. `scripts/gen_styleguide_58.py` (new) — bilingual noindex style guide, 13 sections, real toggle, imported by `build_site.py` (style guide now built with the site).
3. `scripts/audit_css_58.py` (new) — CSS audit → `qa/chantier58/AUDIT.md`.
4. `scripts/test_contrasts_58.py` (new) — WCAG 2.2 AA contrast tests, 50 pairs, reads values from main.css → `qa/chantier58/CONTRASTES.md`; exit 1 on failure.
5. `scripts/capture_sg_58.py` (new) — comparative captures dark/light × desktop/tablet/mobile.
6. `scripts/test_build.sh` — design-system guards (10 tokens, light block, noindex, sitemap exclusion, /en|fr/design-system served), active port wait, noindex pages excluded from the sitemap-completeness loop.
7. `docs/08_DESIGN_SYSTEM.md` — §Chantier 58 (audit → architecture → scales → style guide → contrasts → validation → what remains). `qa/chantier58/` — AUDIT, CONTRASTES, RAPPORT, captures.

## Chantier 57 (session 13) — what exactly changed

1. `scripts/gen_brand_icons.py` (new) — single generator: PNG tiles (Pillow, small-mode), symbol SVGs, lockups (Figtree variable font → SVG paths via fontTools instancer; cap 12.4/32, gap 11 u, Security at .82).
2. `site/src/harch/assets/` — 11 new files (favicon-16/32.png, apple-touch-icon-180.png + white, icon-192/512.png, mark-dark/light/mono.svg, lockup-dark/light.svg).
3. `template.py` — `_head()` icon links (SVG, PNG 32/16, apple-touch 180).
4. `build_site.py` — copies root PNGs + assets icon set to dist/.
5. `scripts/test_build.sh` — brand icon files + apple-touch link guarded.
6. `docs/research/06-brand-identity.md` — §12 logo system (variants table, small-size rule, clear space, min sizes, color rules, wiring). `qa/chantier57/` — RAPPORT + VERIFICATION (md5 prod) + captures.

## Chantier 56 (session 13) — what exactly changed

1. `template.py` — `logo_svg()` = nine-dot mark (`sig-dim` group: 2 faint dots; `sig-h` group: 7 bright dots in wave order — left stem top→bottom, crossbar center, right stem bottom→top). No strokes, no node, currentColor only.
2. `assets/css/main.css` — `.sig-*` block rewritten (`sigBreath` 7 s wave + `sigFaint` 11 s shimmer); `--sig-node` removed (root var, 7 scene definitions, comment updated).
3. `assets/js/main.js` — honeypot fake-success path resets `data-mailto` href to "#" (pre-existing leak fixed).
4. `assets/favicon.svg` — nine-dot tile, monochrome ivory on ink. `scripts/gen_og_default.py` + regenerated `og-default.png` (ivory tagline). `scripts/capture_chantier56.py` + `qa/chantier56/` — QA captures (12) + RAPPORT.md. `docs/research/06-brand-identity.md` — §11 chantier-56 addendum.

## Chantier 55 (session 12) — what exactly changed

1. `template.py` — `logo_svg()` = Lattice-H mark (lattice points shimmer, scene-tinted breathing center node); `_head()` og:image:alt PQC; `_nav()` Post-Quantum mega first + Services into Resources mega; `vision_section()` widget → cryptographic-inventory note.
2. `build_site.py` — `render_home()` rewritten PQC-first (hero/vision/01-06/notes/join; program = compact secondary section; product rail stays on /products); `import site_data_pqc` for verified reuse; `_link_cards` local helper applying the 2-and-4-cards `cards-2` convention.
3. `site_data_core.py` — nav `post_quantum` label, `meta_desc_home` PQC EN/FR, topbar tagline PQC.
4. `assets/css/main.css` — `.sig-lattice` shimmer keyframes (replaces sig-orbit/sig-wave); `@media (max-width:500px){.v23 .hero-home h1{font-size:2.5rem}}` (documented v23 mobile token; fixes DOM-measured 480px hero overflow at 390px).
5. `assets/favicon.svg` — Lattice-H tile. `scripts/gen_og_default.py` + regenerated `og-default.png`. `scripts/capture_chantier55.py` — QA captures. `qa/chantier55/RAPPORT.md` — evidence. `docs/research/06-brand-identity.md` — §10 chantier-55 identity addendum (PQC-first + mark rationale).

**Chantier 54 reconstruction (2026-12-06, session 11) — environment recovery + knowledge center rebuilt.** (1) **Damage**: the sandbox recycle destroyed the six working copies, the GPG secret keys, `.gitcreds`, the 10 unpushed signed commits of sessions 8–10 and their bundles — the GitHub remotes held the session-7 state (verified per repo: latest commit `c68a812` on harch-security, pushed 2026-12-05T20:01Z). (2) **Recovery**: repos re-cloned; new GPG key generated, public key registered via API (`admin:gpg_key`), signed-commit smoke test on a temporary branch — GitHub `verified=True`, branch deleted; PAT stored only in `.gitcreds` (gitignored). (3) **Rebuild**: `site_data_pqc.py` (2 200+ lines, EN/FR) + `build_pqc.py` renderer + nav/footer/scene/search wiring + minor CSS (`.pqc-n` section rail, `.pqc-src` sourcing block, `.pqc-cmd` command blocks); the tutorial page links the OpenSSL experiment path and cites the harch-crypto-lab repository. (4) **Not rebuilt (queued honestly)**: the ~12 additional pages the lost original referenced — store-now-decrypt-later, hybrid key exchange, quantum computer vs RSA, inventory, agility, cloud-infra split, certificates/PKI, legacy apps, telecom, software vendors, board briefing, government — each card link was dropped rather than faked; they are the rebuild queue, not pages that exist. (5) **VLM/DOM protocol applied**: « empty card grids » claim REFUTED at the DOM (capture taken before the 2.4 s reveal safety-net; all grids opacity 1 after); real defect found — mid-word description truncation from naive `[:110]` slicing — fixed with word-boundary cut + ellipsis; 4-card source grids moved to the `cards-2` 2×2 layout. Evidence: `qa/chantier54-rec/` (16 captures 1440+390, VLM JSONs ×5).

**Chantier 51 (2026-12-05): conversion — hero CTA + glyph fix.** Decision design-owner under autonomy mandate, from the chantier-45 VLM audit (« hero sans CTA primaire — confirmé critique », open since chantiers 33/34). (1) CSS: at ≥1050px only `hero-proof`/`hero-links` remain hidden; the CTA row is centered (`justify-content:center`) in the v23 centered composition. (2) Funnel: home hero primary → free scan (PLG entry), secondary → published-fee offer; the in-development platform demo stays served by the navbar acid CTA and in-page sections (honesty preserved). (3) Measure-first protocol: `scripts/measure_hero_cta.py` caliper before/after (1440+390, EN+FR): before desktop CTA `display:none`/buttons 0×0; after VISIBLE everywhere, one line per button, overflow 0px, row center offset +0px, gap sub→CTA 32px. (4) Two VLM claims refuted at the DOM as capture artifacts (secondary button « clipped at x1440 » — measured row 316→1124, overflow 0; row « off-center » — +0px); one real observation routed to backlog (outline hairline discreet on bright video zones — treatment constant site-wide, no ad-hoc fix). (5) Live verification after deploy: `scripts/test_live_hero.py` — 4/4 (both locales, both viewports: visibility, targets, labels, family heights 81/65px) + production VLM pass (`qa/chantier51/vlm-live-en.json`): both buttons visible, single-line, no collisions, clean composition. (6) Pre-existing defect found by the live VLM pass: the blog widget's close × was invisible (`font-size:0` nullified `.85em` bar width) — fixed to `.85rem`, verified live. Evidence: `qa/chantier51/` (RAPPORT.md, avant/après JSON+PNG, live captures + JSON, VLM ×3).

**Chantier 51 suite (2026-12-05) : passe VLM des 4 pages d'argent + corrections d'honnêteté.** Capture plein-page + VLM de /pqc-assessment, /pqc-scan, /pricing, /contact (1440+390, `qa/chantier51/sweep/`), chaque affirmation recoupée au DOM. **Réel, corrigé et live** : (1) le panneau de succès du contact disait FAUXSEMENT « Your mail client is opening » sur le chemin serveur (depuis le chantier 37) et son bouton restait `href="#"` (lien mort sur le chemin heureux) — un panneau PAR chemin (« Request received » / recours « Message prepared »), bouton mailto vivant partout ; (2) la carte « Your data stays yours » + la page méthode (2 endroits) décrivaient encore le formulaire mailto « rien n'est stocké » — remplacés par la description exacte (serveur, ni traceurs ni IP ni empreinte, conservé pour répondre, supprimé sur demande) ; (3) lede « at the address below » → adresse explicite ; (4) bandeau tarifs « One defined scope… one published fee » vs « three tiers » → « Each tier: … » (EN/FR). **Réfuté au DOM** : toast jamais refermé (masqué au repos), champ message manquant (formulaire 2 étapes), onglet Estate mort (mode réel 12/12), contraste des lignes d'aide du scan (mesuré 4,51–5,01, AA réussi), débordement ~1300px (0px à 1280/1440). e2e 106→109 (titre « Request received », texte serveur sans « mail client », href mailto vivant). Flux FR vérifié manuellement de bout en bout. (1) Environment repaired after sandbox recycle: stored PAT had a trailing `\r` → every GitHub API call returned 401 (fixed; auth re-verified); all six local working copies were wiped (re-cloned, per-repo identity + GPG signing rewired, signed-commit smoke test green); the sandbox parent repo tracked secrets in its local history (untracked, gitignore hardened — no remote, no external leak). (2) Live-evidence defect: `test_live_scan.py`/`test_live_contact.py` wrote QA evidence to a stale pre-recycle path and crashed after passing (first path fix was itself buggy — `Path/"qa/"` drops the trailing slash — caught by challenging the fix); now derived from `__file__`; re-run 12/12 + 12/12 with evidence persisted. (3) WALL 3 VLM pass with DOM cross-check: the "nav overlaps H1 (launch-blocking)" full-page-capture claim REFUTED (fixed nav y=0-80, H1 y=426, overlap 0px²; viewport VLM confirms); footer "uneven opacity" REFUTED (0 unrevealed sections; only deliberate watermark SVG < 1). (4) The chantier-45 backlog claim "body contrast ≈ 3:1" REFUTED BY MEASUREMENT: 633 text elements swept with correct alpha compositing → 0 WCAG AA failures. (5) REAL defect fixed — WCAG 2.5.8 AA touch targets: 20 sub-24px interactive elements at 390px (footer links 17px, `.diag-out-sec-link` 16px, `.diag-reset` 22px, `.mega-all a` 20px; + after challenging the fix: breadcrumbs 15px, `.mega-panel-more` 17px, `.text-link` 21px) → mobile-only hit-area expansion in `main.css` (≤640px, padding + negative margin, zero typographic change) → 9 pages × mobile = 0 sub-24px; the 58 targets between 24–44px stay in the design backlog. (6) New measured design backlog: FAQ 896px column leaves ~500px empty on 1440 (both pqc pages); ~300px breadcrumb→eyebrow gap on pqc-assessment. Validation: `test_build.sh` 302/150/300/11 OK, e2e 37/37, live tests 12/12 ×3, production byte-identical to local HEAD build. Evidence: `qa/wall_method_2026-12-05.md`.

**Chantier 45 (2026-12-05): the invisible grids fixed + QA hardening + honesty closure.** (1) **Production bug, confirmed in DOM**: the CSS hide rules `html.js .reveal-stagger>*` and `html.js .will-fade` (specificity 0,2,1) outranked the reveal rules `.reveal-stagger.is-in>*` / `.will-fade.is-in` (0,2,0) — since the html.js scoping change, ALL staggered card grids and will-fade elements stayed at opacity 0 for every JS user: the three fee tiers on `/pqc-assessment`, the six-outcome cards and the services cards on the home, sitewide. The JS adds `is-in` correctly; the CSS never applied it. Fixed in `main.css` (reveal rules carry `html.js`; reduced-motion fallback likewise). New e2e gate: on 8 key pages × 2 devices, after the forceReveal timers, every `.reveal-stagger` child and `.will-fade` must be at computed opacity 1 — this check fails on the pre-fix build. (2) Sitemap `<loc>` uniqueness now asserted in `test_build.sh` AND e2e (the `e63e5f2` bug class can no longer pass a gate). (3) Honesty bands extended: solutions hub + the 8 solution pages, industries hub + the 9 industry pages — same markup family as products/services, EN/FR balanced; closes the 2026-12-04 audit finding "solutions/industries without label". (4) The three dead Wave-1 scripts deleted (`audit_bilingual_seo.py`, `visual_sweep.py`, `audit_routes.py`). (5) Dead `README` constant removed from `build_site.py` (~40 lines, never read). (6) Sitemap `lastmod` bumped to 2026-12-05 (meaningful content change; still deterministic). (7) **First structured VLM audit of the live site** (5 full-page screenshots desktop+mobile, z-ai vision, DOM cross-check): confirmed the invisible-grid bug; design findings (hero CTA placement, contrast floor, mobile tap targets, stats framing, CTA unification) routed to the clone-protocol backlog, NOT ad-hoc fixed — see `qa/vlm_audit_2026-12-05.md`. (8) e2e contact-flow flakiness fixed deterministically: the 2.5 s client time-trap now gets an explicit 2.6 s wait (the check previously passed only by incidental machine slowness). Verified: build 302 pages, `test_build.sh` 11/11 + 300 URLs/0 doublon, e2e **104/104**, `audit_dist` clean.

**Chantier 44 (2026-12-05): the contact channel works + outbound email automation built.** Evidence-driven fix: the founder's inbox (checked via the connected Gmail) proves `amine@harchcorp.com` is LIVE — Cloudflare Email Routing forwards it to amineharchelkorane5@gmail.com (the Vercel notification emails arrive that way). The site's published address `contact@harchsecurity.tech` was dead (no MX, Chantier 37). All references (core data, topbar ×2, contact page routing ×4, build metadata, PDF CTA ×2, build UA) now point to `amine@harchcorp.com` — mail from visitors now provably lands in a mailbox that gets read. Also: (a) `api/report.py` gained an outbound email path — when `REPORT_EMAIL_API_KEY` is set, the "email me this report" step ALSO delivers the rendered PDF via a Resend-compatible HTTPS call (pure stdlib, base64 attachment, Bearer auth); storage happens FIRST so a send failure never loses the lead; the API response and the page now say exactly whether the email went out (never fakes a send); `REPORT_EMAIL_FROM` allows switching the verified sender once the domain is verified at the provider. Until the key is set, behavior is unchanged and honest. (b) robots.txt now disallows `/assets/video/` for crawlers — the multi-MB ambient videos were a needless edge-request burn for search bots (mitigation for the Vercel free-tier CDN-request limit that is at 100%, see founder actions). Verified: 52/52 report API tests (15 new: not-configured honest, mock transport 200 → real base64 PDF attached + Bearer + to/subject/filename, transport 500 → lead preserved + manual-reply note + failure logged), build 11/11, scan 44/44, lead 22/22, e2e 102/102.

**Chantier 43 (2026-12-05): self-serve PDF report + a lost-lead bug fixed.** Two things shipped together. (1) **Critical fix**: in single-host mode the scan page never placed the result token in the DOM, so every "Email me this report" submission went out WITHOUT the token → silent 401 → **every report lead was lost** (estate mode was unaffected; found by e2e interception, which now asserts the token is in the request body). The token holder (`<i data-scan-token>` hidden) is inserted after every successful scan. (2) **Self-serve PDF report**: `api/report.py` now renders a downloadable A4 PDF directly from the HMAC-signed token payload (`format=pdf`, POST or GET) — nothing stored, no email required, no account; the PDF renders ONLY what the signed token carries (host, verdict, compact findings, KB version), so an edited report cannot carry the signature chain. The PDF generator is pure stdlib (base-14 Helvetica/Helvetica-Bold, AFM-width text wrapping, findings table, per-host sections, estate summary, schedule + honesty copy, published-fee CTA, footer page numbers). Tokens now carry compact findings (surface code / value ≤96 chars / normalized verdict, ≤8 rows) + KB version; `check_token` structurally validates them. Scan page: "Download the PDF report" button + privacy note (EN/FR). Verified: **37/37** report API tests (16 new: PDF render EN/FR/estate/no-findings, oversize + non-normalized verdicts rejected, HTTP 200/pdf, filename, forged 401, no-token 400, 6-tokens 400, GET path), **102/102 e2e** (13 new: token holder in DOM, token sent with report request, locale sent, PDF button + request body, estate PDF), build 11/11, scan 44/44, lead 22/22. PDF inspected: pdftoppm renders; pdftotext -layout shows correct verdict/table/wrapping in EN and FR.

**Chantier 41 (2026-12-04): estate scan live (rung 3).** `/pqc-scan` now has two modes — single host (unchanged, no-JS fallback intact) and **Estate — up to 5 hosts**: client-side validation/dedupe, *sequential* scans with progress line, per-host blocks (verdict + findings), aggregated estate summary (X/Y quantum-vulnerable, X/Y PQ key exchange), client-side CSV export (no server round-trip). The report step sends the *batch* of tokens; `api/report.py` accepts `tokens` (≤5, strict validation, per-host dedupe, 401 on any forged token) and stores a `pqc-scan-report-estate` lead with per-host verdicts + estate summary. Bug caught by e2e before ship: the submit button was hidden in estate mode (whole row hidden instead of just the input). Verified: 21/21 report API, 97/97 e2e, 44/44 scan API, 22/22 lead API, live browser 12/12 + live API estate flow (harchsecurity.tech + github.com batch → estate lead stored).

**Chantier 39 (2026-12-04): scan → lead bridge live.** `/api/scan` now issues an HMAC-signed result token (6 h TTL, no PII; secret derived from Vercel's auto-injected runtime env — zero dashboard setup). The scan page renders an "Email me this report" step when a token exists: the request stores a lead with the scan verdict attached (source=pqc-scan-report, host, qv count, PQ-KEX flag) — a lead pre-qualified by the tool itself. Verified live end-to-end (scan → token → report request stored).

**Chantier 38 (2026-12-04): the scanner now covers BOTH layers.** Recon: DigiCert's PQC Checker tests only the key-exchange layer (no cert signature/key analysis, no NIST IR 8547 framing). `/api/scan` now also probes the transport layer — one extra handshake offering ONLY X25519MLKEM768: negotiated ⇒ quantum-safe KEX today; failed ⇒ classical only. Verified live: harchsecurity.tech (Vercel) = PQ transport + quantum-vulnerable RSA cert — the textbook mixed case; github.com = classical only (3 qv findings). The free tool now exceeds the incumbent's capability on both layers.

**Chantier 37 (2026-12-04): the money path fixed.** Root cause found live: `harchsecurity.tech` has NO MX record — `contact@harchsecurity.tech` could not receive mail, so the mailto-only contact form silently destroyed every lead at the last step. New `api/lead.py` (Vercel Python function): server-side submission with client-anti-spam ported (time-trap 2.5 s + honeypot, spam answered indistinguishably from success), per-field validation, storage cascade (Vercel Blob when `BLOB_STORE_ID` set → logged fallback in function logs), no IP/cookie/fingerprint; privacy policy + form note rewritten to match (GDPR honesty). Verified: 22/22 API tests, 89/89 e2e, **live 12/12** (`scripts/test_live_contact.py`) + production API paths (valid 200+ref / invalid 400 / spam 200-ok / oversize 400-size). Founder TODO for durable storage: create a Blob store → set `BLOB_STORE_ID`; for email: add an MX record.

## What the project is

The bilingual (EN/FR) corporate website of Harch Security (AI-native cybersecurity company, HarchCorp), generated deterministically from structured data by pure Python (no dependencies), auto-deployed to https://harchsecurity.tech by Vercel on every push to `main`. The former "Harch Platform" operator app was removed in Chantier 34; the Cryptographic Intelligence branch was extracted to its own 4-repo ecosystem in Chantier 32 (this repo keeps its public page).

## Architecture map

- `site/src/harch/build_v4.py` — entry point (what Vercel runs): idempotent footage pipeline (`fetch_footage.py`, degrades gracefully to placeholders) → `build_site.main()` → v4 pages (pricing, support, compliance, blog hub + 8 posts, crypto-intelligence) → **`build_pqc.py` (chantier 54: `/pqc` knowledge center, 13 pages × 2 locales)** → search index (`dist/assets/js/search-index.json`, 326 entries) → sitemap update.
- `site/src/harch/site_data_pqc.py` — the knowledge-center content (hub + 12 pages, EN/FR, all sourced).
- `site/src/harch/build_site.py` — base build: home, products (7 domain groups + 31 capability pages), solutions (8), industries (9), services (10), resources + glossary (50 terms), partners (3), company (4), legal (2), get-started, method — EN and FR, 134 paths per locale.
- `site/src/harch/template.py` — shared chrome: head/nav/footer, hero (ambient-video), design components, v22 "Calque" scene system (`data-scene`: sahara/earth/sky/dusk/terra/night/void).
- `site/src/harch/site_data_*.py` — the structured data (core/UI, products1+2, solutions+industries, services, sections, glossary, crypto, method, misc).
- `dist/` — generated output (gitignored; Vercel `outputDirectory`).
- `scripts/` — `test_build.sh` (build + integrity + 11 URLs), `serve_dev.py` (Vercel-faithful cleanUrls server), `e2e_chantier30.py` (51-check Playwright E2E), plus many historical one-off QA/report scripts.
- `docs/` — founder context, audit baseline, design systems (v22 "Calque" is governing + `clone_protocol_v22.md`), chantier reports (24, 30–34), historical platform docs (bannered).

## What works

- Build: `python3 site/src/harch/build_v4.py` — **328 HTML pages** (164 EN / 164 FR), fast when footage is cached, byte-identical on re-run (verified by checksums).
- `bash scripts/test_build.sh` — 328 pages, EN/FR parity 163/163, all pages in sitemap, sitemap 326 URLs / 0 doublon (chantier 45 gate), critical assets present, 11/11 URLs served — exit 0.
- `python3 scripts/e2e_chantier30.py http://127.0.0.1:8088` (against `serve_dev.py`) — **109/109** checks pass (chantier 45: +sitemap uniqueness, +reveal visibility, contact time-trap made deterministic).
- Independent audit (agent script, see "Tests & verification"): 27,446 internal links all resolve; 0 broken; 0 locale-concat hrefs; per-page canonical + hreflang cluster (en/fr/x-default) correct on all 294 content pages; robots.txt + sitemap coherent; EN/FR structural parity (links/imgs/headings/sections) identical on all 147 pairs; single h1 per page; honesty bands on products (31), product domains (7), services (10), hubs, crypto, get-started — balanced 41/41 EN/FR.
- Design tokens v22: Figtree + IBM Plex Mono via `@import`, fixed 16px scale, `data-scene` on every page, sentence-case headlines — in place.

## What is broken or incomplete

- Nothing blocking. First build in a clean sandbox without cached Wikimedia footage + network may take minutes (download backoff) — normal, and it degrades to placeholders if impossible.
- Subdomains for the crypto ecosystem repos not yet assigned to Vercel projects (founder action; Chantier 34 report, "Limites et suites").
- Design items deferred to backlog (Chantier 33/34): spacing rhythm, footer balance, hero CTA placement, mobile text density on the crypto page — govern via `docs/clone_protocol_v22.md`, do not redesign ad hoc.

## Work completed this session (2026-12-05 — chantiers 45, 50)

Chantier 50 (WALL METHOD) executed the three walls with full evidence in
`qa/wall_method_2026-12-05.md`: environment restored (PAT `\r` fix, six
re-clones, secrets untracked), all live/e2e tests actually re-run (12/12 ×3,
37/37, 44/44, 22/22, 52/52, 87/87, 53/53, 41/41), three VLM claims refuted
at the DOM (capture artifacts), the contrast backlog item closed by
measurement, the WCAG 2.5.8 sub-24px touch-target defect fixed and
challenge-extended to 9 pages, two measured design items added to the
backlog, and the stale evidence-path defect in the live test scripts fixed.

All verified by re-running build + test_build.sh + e2e + audit_dist before commit:

1. `main.css` — reveal CSS specificity fix (`html.js` on the reveal rules + reduced-motion fallback): every `.reveal-stagger` child and `.will-fade` visible again; production impact — fee tiers on `/pqc-assessment`, outcome/services cards on the home were invisible for all JS users.
2. `scripts/e2e_chantier30.py` — +sitemap-uniqueness gate, +reveal-visibility gate (8 pages × 2 devices, after forceReveal), contact time-trap wait made deterministic (2.6 s); 104/104.
3. `scripts/test_build.sh` — sitemap `<loc>` uniqueness assertion (300 URLs, 0 doublon).
4. `build_site.py` — honesty bands on solutions hub + 8 solution pages + industries hub + 9 industry pages (EN/FR balanced); dead `README` constant removed; `TODAY` → 2026-12-05.
5. Deleted `scripts/audit_bilingual_seo.py`, `scripts/visual_sweep.py`, `scripts/audit_routes.py` (dead Wave-1, hardcoded to the removed Next.js dev server).
6. `qa/vlm_audit_2026-12-05.md` — first structured VLM audit of the live site (method + confirmed bug + capture artifacts + design backlog routed to clone protocol).

## Work completed in previous sessions (chantiers 35–44, 2026-12-04/05)

All verified by re-running build + test_build.sh + 51/51 E2E + independent audit before commit:

1. `e63e5f2` — `fix(seo)` : sitemap v4 URLs duplicated (each of the 13 v4 paths was recorded once per locale in the writing loop, then emitted once per locale again → every v4 URL twice; 320 `<url>` blocks → 294, zero duplicates; final print now correctly says 26 new pages). Site: `site/src/harch/build_v4.py`.
2. `5472f06` — `fix(contenu — honnêteté)` : the 7 product-domain pages (`/en|fr/products/{network-security,sase-zero-trust,endpoint-xdr,security-operations,cloud-security,identity-security,ai-security}`) claimed "Complete coverage across N capabilities" with no honesty label while the hub and all 31 capability pages carry one; added the standard "In development / En développement" status band (same markup/copy family as the products hub). Site: `site/src/harch/build_site.py` (`render_group_hub`).
3. `fa1c3cf` — `fix(build)` : (a) `_default_out()` returned the repo root instead of its `dist/`, so the README-documented `python3 site/src/harch/build_site.py` dumped 300+ files at the repo root and overwrote the production `vercel.json` with the generator's embedded stale copy (verified live: the embedded copy lacks the `pip install imageio-ffmpeg` fallback from commit 44cd502 — a push after such a run would have broken the Vercel build); (b) removed the stale embedded `VERCEL` constant and its write into `dist/` (it was publicly served at `/vercel.json` — 200 — with outdated content). README output-dir sentence updated.
4. `ebe48f4` — `feat(commerce — chantier 35)` : **first published fees on the site** — new page `/pqc-assessment` (EN/FR): fixed-fee Post-Quantum Exposure Assessment, three tiers (Baseline €1,900 / Estate €4,900 / Regulated €12,500 ex. VAT), each with scope, deliverables list, duration and explicit defensive boundary; honesty status band ("Scoped engagements — delivered today"; CryptoMap = laboratory prototype; no client track record claimed); market-benchmark section sourced from same-day research; full fee credited to a follow-on engagement within 60 days. Conversion wiring: hero + tier CTAs → `/contact?topic=audit` (preselects the intake form), offer strip on `/pricing` and on `/services/pqc-readiness`, Resources mega-menu + footer links, sitemap priority 0.9 with hreflang. New module `site_data_offers.py`, renderer `render_pqc_offer` (build_v4.py), `.tier-*`/`.offer-strip` CSS. E2E extended: 65/65.
5. `7a87366` (+`c89c0bd` deploy fix, `f7093fb` QA fix) — `feat(commerce — chantier 36)` : **first self-service product, LIVE in production** — free Post-Quantum TLS Scan at `/pqc-scan` (EN/FR) backed by `api/scan.py`, a Vercel Python function (BaseHTTPRequestHandler, pure stdlib): user enters a hostname → ONE TLS handshake → certificate facts read from the DER (signature-algorithm OID, SPKI algorithm OID, RSA modulus bits — hand-rolled TLV/OID walker, no dependencies) + negotiated cipher + TLS version + expiry, each classified against the vendored engine KB (NIST IR 8547: quantum-vulnerable → deprecated 2030 / disallowed 2035; PQC standards → no migration). Defensive-only charter explicit; results never stored (no-store, no disk, no logs). Page: no-JS fallback (plain GET to the API), in-place JS render (color-coded verdict, findings table, KB-version + defensive note), privacy charter, CTA → the paid offer; funnel wired into the offer hero (scan = primary CTA), crypto-intelligence hub engage card, mega-menu, footer, sitemap 1.0. Deploy fix: `vercel.json functions` + `pyproject.toml` (`tool.vercel.entrypoint`) were required — the bare `api/` dir was NOT picked up (verified live 404 before / 200 after). QA fix caught live: HTML `pattern` attribute invalid under Chromium's `v`-flag regex (unescaped `-`). Verification: 39/39 `scripts/test_api_scan.py` (classifier, OID maps, real DER, HTTP handler 400/dns/refused/timeout), 84/84 e2e (incl. intercepted JS flow), **11/11 `scripts/test_live_scan.py` against production** (real scans of harchsecurity.tech/github.com/google.com rendered in place, EN+FR, error path, mobile 375px zero overflow), test_build 300 pages / parity 149/149.

## Tests & verification (commands + results)

Chantier 45 (2026-12-05):

- `python3 site/src/harch/build_v4.py` → exit 0; 302 HTML pages, search index 300 entries, sitemap 300 URLs.
- `bash scripts/test_build.sh` → exit 0: "build OK (302 pages html)", "parité EN/FR : 150 fichiers", "sitemap : 300 URLs, 0 doublon", "11/11 URLs OK".
- `python3 scripts/serve_dev.py 8088` + `python3 scripts/e2e_chantier30.py http://127.0.0.1:8088` → exit 0, "104/104 vérifications passées".
- `python3 scripts/audit_dist.py dist` → "Aucun problème détecté" (302 fichiers HTML).
- Live-browser proof pre-fix: `/en/pqc-assessment` → three `.tier-card` computed opacity 0 (production); post-fix local: opacity 1,1,1; home outcome + services cards opacity 1.

Previous sessions:

- `python3 site/src/harch/build_v4.py` → exit 0; "HTML pages per locale: 134 — total: 268", "Search index: 294 entries", "v4 build complete: 26 new pages".
- Determinism: full `dist` checksum tree identical across two consecutive builds (`f665ce9a…`).
- `bash scripts/test_build.sh` → exit 0: "build OK (296 pages html)", "parité EN/FR : 147 fichiers", "sitemap : toutes les pages EN présentes", "assets et pages critiques OK", "11/11 URLs OK".
- `python3 scripts/serve_dev.py 8088 &` + `python3 scripts/e2e_chantier30.py http://127.0.0.1:8088` → exit 0, "51/51 vérifications passées".
- `python3 scripts/audit_dist.py dist` → "Aucun problème détecté".
- Independent audit (`/home/z/my-project/scripts/agent1_audit.py dist`): all clean except one known false positive (root redirect page `dist/index.html` canonicalizes to `/en/`, correct for a locale-negotiation redirect).
- Sitemap duplicate check: 294 `<loc>`, 294 unique, 0 duplicates (was 320/294/26 before fix 1).

## Findings not yet fixed (ranked)

1. **Design backlog with fresh VLM evidence (2026-12-05, `qa/vlm_audit_2026-12-05.md`)**: hero has no primary CTA (confirmed critical by the audit; "hero CTA placement" backlog since chantiers 33/34); inventory-style stats; CTA-style unification; FAQ 896px column leaves ~500px empty on 1440 + ~300px breadcrumb→eyebrow gap (chantier 50, measured). ~~body contrast ≈ 3:1~~ CLOSED by chantier-50 measurement (633 elements, 0 WCAG AA failures with correct alpha compositing); ~~mobile tap targets~~ sub-24px AA minimum fixed in chantier 50 — the <44px enhancement level (FR switcher, carousel arrows, domain rows; 58 elements) remains open. All governed by `docs/clone_protocol_v22.md` — measure before changing, no ad-hoc redesign.
2. **Google Fonts via CSS `@import`** (render-blocking; `<link rel=preconnect>` + `<link>` would be faster) — design-system change, govern via clone protocol.
3. **`html{font-size:15px}` at ≤640px** (main.css) deviates from the documented "fixed 16px scale" — likely an intentional v23 mobile measure; align docs or CSS.
4. **Sitemap `lastmod` is a constant** (now 2026-12-05) — deterministic by design; update on meaningful content changes (standing policy, followed this chantier).
5. **Solutions Explorer filter hides cards via `.sol-card.is-hidden`** (opacity 0 by design) — the e2e reveal gate deliberately checks `.reveal-stagger>*` which never includes filtered state; if the filter ever reuses the reveal classes, the gate needs a scope exception.

## Blockers & access limitations

- None blocking. Live-site visual QA (screenshot + VLM + DOM cross-check) is now a routine step — executed this chantier, evidence in `qa/vlm_audit_2026-12-05.md`.
- First-run footage generation needs network to Wikimedia (HTTP 429 backoff handled; observed ~15 min in a cold sandbox); cached afterwards in `site/src/harch/assets/.footage-cache/` (gitignored).
- GitHub access works token-authenticated (PAT): API reads/writes, tags, releases verified this session.

## Exact next steps (ranked)

1. After this push: verify the Vercel deploy live — fee tiers visible on `/en/pqc-assessment` (screenshot + computed opacity), home outcome/services cards visible, e2e reveal gate concept against production.
2. Design-owner decisions, now with VLM evidence (`qa/vlm_audit_2026-12-05.md`): hero CTA placement, contrast floor, mobile tap targets, CTA unification — measure via clone protocol first.
3. Founder actions (unchanged): create the 3 Vercel projects (app/lab/docs), set `BLOB_STORE_ID` for durable lead storage, Search Console verification.
4. Font loading (preconnect + link vs @import) via clone protocol.
5. Roadmap rank 4: composite PQC classification alignment (engine `risk.py` KB ↔ cryptomap `risk.ts` KB, `classify("ml-kem-768")` diverges) + parity vectors.
