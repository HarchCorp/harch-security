# Chantier 175 — l'article que les trois pages produits attendaient

## Le choix

Après le 174, l'évaluation des leviers restés autonomes : Search Console
attend le token du fondateur, les clics Vercel sont founder-gated, la FR
violerait la parité d'URL. Reste le levier le plus direct : **le contenu sur
le chemin de l'argent**. Le constat : trois pages produits portent le nom
des lentilles — /products/black-box-pentest, /products/white-box-pentest,
/products/pentest — et aucun contenu du site ne sert la recherche qui les
précède (« black box vs white box », « grey box penetration testing »,
« types of penetration testing »). L'acheteur qui compare les lentilles
n'avait rien à lire ici. C'est la plus grosse lacune de contenu du chemin
de conversion.

## L'article

**« Black box, white box, grey box: what each pentest finds — and what it
misses »** (/blog/black-box-white-box-grey-box, 10 min) — la thèse qui
n'appartient qu'à ce site : *les trois noms décrivent une seule variable —
ce que le testeur sait en entrant — et cette variable ne change pas la
profondeur du test, elle change quels findings existent du tout.* La
preuve, c'est le corpus Meridian lu lentille par lentille :

- la marche extérieure (run 041) : quatre findings — F-001 (deux sessions,
  un ordre), F-003, F-004, F-005 — et la démonstration de ce que la
  lentille ne peut pas voir : F-002, la politique de bucket qu'aucun flow
  ne renvoie jamais ;
- la lecture de code : ce qu'elle trouve (file:line, le PR qui a introduit)
  et ce qu'elle ne prouve pas (la reachability — le replay en deux
  sessions est le fait que le diff n'explique que) — avec le retour de
  F-001 comme histoire de drift déployé : le dépôt disait *fixed*,
  l'application disait *open* ;
- le tableau des trois readouts (la marche / la lecture de config / le
  retest nocturne) — aucune ligne ne contient la vérité seule ;
- le gris déclaré contre le gris accidentel : le scope Meridian est gris et
  le dit (214 endpoints marché, 4 dépôts lus, 3 comptes cloud en lecture
  seule, plafond 60 req/min, staging exclue par écrit) ;
- les drops : C-017 (pas reproduit, jamais rapporté), C-021 (hors scope,
  citation attachée) — ce qu'aucune lentille ne devrait rapporter ;
- le choix par le risque, avec les liens vers les trois pages produits, et
  le callout final vers le desk.

Sources vérifiées avant citation : le WSTG d'OWASP (définition du grey
box : « partial knowledge of the application ») et le NIST SP 800-115
(« Many tests use both white box and black box techniques — this
combination is known as gray box testing »).

## La discipline des faits (le piège de l'article eût été le fait faux)

`scripts/verify_lens_article.ts` — 22 vérifications, chaque fait Meridian
ré-dérivé du canon avant l'écriture : les cinq findings (titre, sévérité,
score, run d'origine), le record du run 041, la paire de sessions F-001,
la ligne de code (orders.ts:41, PR #482 → #512), le comeback du refactor,
le run 052 et le rôle cloud en lecture seule, l'absence d'Authorization
header, le chemin d'objet cité, les quatre nombres du scope, les deux
drops, les cinq findings et douze paires d'evidence. **22/22 OK, exit 0.**

## Les deux défauts que la ronde VLM a attrapés (et leur portée)

1. **Les punchlines coupées au bord droit** — les annotations des deux
   blocs de code (« ← the finding », « ← the policy, not the app »)
   dépassaient la largeur du bloc à 1600px (scrollWidth 672/688 > 598).
   Correctif : les blocs restructurés — requête et réponse sur des lignes
   distinctes, l'annotation seule sur sa ligne, l'URL S3 coupée à la
   frontière bucket/chemin. **Machine-checké désormais** : le test QA
   échoue si un `pre.code-block` déborde.

2. **Les astérisques littéraux — un bug du 174 découvert en passant.** Le
   formateur inline (`lib/inline.tsx`) ne connaissait que `**gras**` et
   `` `code` `` — tout `*italique*` rendait avec ses astérisques. Non
   seulement mes 8 spans, mais **les 5 spans de l'article du 174 déjà en
   production** (« rounds *toward the analyst* », « *rises* »…) rendaient
   littéraux. Correctif systémique : la branche italique ajoutée au
   formateur (l'inventaire exhaustif des contenus —
   `scripts/italic_inventory.py` — confirme 13 spans intentionnels, zéro
   collision, les autres correspondances étant des commentaires de code) ;
   la règle `.prose-harch em` posée ; les 5 spans du 174 réparés par
   effet. **Machine-checké** : le test QA compte les `<em>` et échoue sur
   toute paire d'astérisques résiduelle dans le corps.

3. Les deux captures re-ancrées après deux rounds VLM : le piège du
   smooth-scroll en vol (déjà consigné aux chantiers 126/141) attrapé une
   troisième fois — `scroll-behavior:auto` injecté, ancres mesurées, pas
   devinées.

## Les preuves

- **tsc 0 · build 54/54 statiques** (une page de plus que le 174) ;
- **probe_lens_article.py — 43/43** : la colonne vertébrale des 7 sections,
  chaque fait du corpus dans le rendu, les 2 sources externes, les 6 liens
  internes (3 pages produits + desk + 2 articles), la note d'honnêteté
  (« fictional target, stated as such »), le FAQPage JSON-LD, l'index blog
  avec la carte et sa cover, sitemap et feed porteurs de l'URL, les 3
  pages produits toujours 200 ;
- **qa175_browser.py — 10/10** : mobile 390 zéro erreur console + 0px de
  débordement, desktop zéro erreur console, les 7 liens internes à 200,
  les 4 FAQ opérables, les 2 blocs de code rendus **sans débordement**,
  les italiques en `<em>` **sans astérisques résiduels**, la carte
  présente à l'index ;
- **VLM 3 rounds** — r1 : 2 défauts réels attrapés (coupure, astérisques)
  + 2 cadrages ; r2 : les correctifs confirmés, le cadrage smooth-scroll
  attrapé ; r3 : 2/2 PASS (top avec titre/dek/key points, table 4
  colonnes propre) ;
- **le 174 réparé en passant** : les 5 `<em>` de the-severity-argued
  vérifiés dans le rendu (« rounds <em>toward the analyst</em> »).

## Ce que l'article n'est pas

Pas une claim d'engagement live : le corpus est Meridian, fiction assumée,
et l'article le dit dans son introduction comme dans sa conclusion. Pas un
catalogue de prix : le choix se fait par le risque, pas par le devis. Pas
une promesse : chaque nombre cité est dérivable du canon par script, et
le callout envoie le lecteur vérifier lui-même au desk.
