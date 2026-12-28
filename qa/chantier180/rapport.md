# Chantier 180 — la fold, composée : le hero ancré, la hiérarchie rendue, le hub doté

## Le constat

Le reset visuel demandait une refonte exécutoire, pas cosmétique. L'audit VLM
ouvrant (captures 1440/390, verdicts francs, `qa/chantier180/rapport.md`) :

- **hero desktop 6,5/10** (référence concurrente 7,5) : cinq objets flottants
  sans logique de grille, la fenêtre produit coupée par accident, ligne 2 du
  display disparue dans le dither, contraste d'échelle nul — « rien n'est
  grand, rien n'est petit » ;
- **le défilement lu comme un collage** : « collaged screens, not one
  composed scroll » — carte orpheline sur 200 px de vide, texte coupé aux
  plis, le diviseur pixel répété à l'identique huit fois (« un tour, pas un
  système ») ;
- **hero mobile 6,5/10** : les points traversent l'affiche, la carte
  d'inventaire coupée à mi-élément se lit comme un bug de z-index, deux
  pilules égales se battent, « Request access » doublé ;
- **hub /products : premium 7, information design 4/10** — « promet quatre
  modules, n'en montre aucun » sur 300 px de texture morte.

## La fermeture

**A — le hero, un anchor et une hiérarchie** (`components/home/hero.tsx`,
`hero-cards.tsx`) : display poussé à 72 px sur mesure 57 rem ; ligne 2 encre
réelle (#e4e6ec, 500) ; les cinq objets flottants réduits à deux cartes
amarrées — le badge 9.1 encadre le coin haut-gauche, la carte IDOR pend du
coin haut-droit — la carte « open findings » retirée (la console porte déjà
la file), les micro-chips « agent · live / authz · probing » et le chip
pont retirés ; le bandeau tracker caché sous lg ; la bande d'aperçu
recadrée à 210 px sur une frontière propre (chrome + en-tête du run +
l'affichage findings), fondu raccourci.

**B — la piscine de lecture** (D8, le correctif mobile racine) : le plan
pointé ne va plus en plein là où le texte siège — masque aminci à 35 %
sur la bande de lecture, tout le plan à 45 % sous sm, et une vraie piscine
sombre (rgba(10,11,14,0.62), z-1) derrière toute la colonne badge → CTA.
La même piscine équipe les stack heroes (`components/page.tsx`).

**C — le hub doté** (`app/products/page.tsx`) : les quatre portes tiennent
dans le hero — index 01–04 (black-box / white-box / code review / cloud),
hairline, flèche au repos à 40 % ; le 300 px de texture morte fermé
(`bottom="tight"`) ; la copie nav unifiée (« Request access », plus de «
Book a demo » concurrent) ; les fragments de code fantômes du champ
retirés des stack heroes (`PixelField glyphs={false}`).

**D — la couture rendue système** : les coutures intérieures passent au
diviseur 64 px (cinq des huit), les arrivées majeures gardent les 160 px ;
le journal du run ne descend plus sous 0,55 d'opacité (la « bouillie grise »
des audits), le dither des cartes pixel-art remonté, la paire de liens de
l'operating loop rassemblée en une rangée signée.

## Les preuves

- tsc net, build 56/56 ;
- ronde 17 routes : 17 × 200, zéro erreur console ;
- 390 px : scrollWidth 390 exact sur / et /products, aucun débordement ;
- l'arbitre est le VLM, boucle complète avant → après :
  - hero desktop **6,5 → 9/10** (« clear to 9, one docking refinement from
    10 ») ;
  - hero mobile **6,5 → 8,5/10** (les quatre échecs racine déclarés FIXÉS) ;
  - défilement complet **8/10** — « reads as a top-tier B2B security site,
    closer to Snyk/Wiz caliber than to a startup template » ; le dither
    « fonctions as brand signature rather than tic » ;
  - hub /products **premium 7 → 8,5 ; information design 4 → 8/10** — «
    credible top-tier B2B security hub. Shippable. »
- captures avant/après dans `qa/chantier180/captures/`.

## Le piège d'outillage consigné (la leçon du jour)

Un `next start` orphelin (le kill du wrapper npx ne tue pas le serveur
enfant — la leçon du 176, retombée dedans) a servi le build PRÉCÉDENT dont
le rebuild avait supprimé le chunk CSS : page non stylée, « débordement »
5 288 px fantôme, une heure de diagnostic. Tuer par PID, vérifier le chunk
CSS (200, pas « Internal Server Error »), avant toute mesure.

## Ce que ce chantier n'est pas

Pas de nouveau contenu, pas de nouvelle affirmation produit : chaque
changement est un fait d'exécution (échelle, contraste, amarrage, couture).
Les micro-dettes consignées pour un prochain chantier : la piscine du hub
(+1 cran sous « a repository »), le contraste du bouton « Platform status »
au bord de la piscine, la zone du walk sticky de l'operating loop
(« dead zone » à ~50–60 % du défilement), les cartes TrustBar à marges
inévennes (~80 %), les colonnes sitemap inégales du footer.
