# Chantier 178 — l'article du prix : la question acheteuse, servie honnêtement

## Le choix

Après le 177 (le treillis complet), le parcours acheteur relit : le site
répond à « what should a pentest report contain » (176), « how is severity
argued » (174), « black box vs white box » (175) — mais à LA question que
chaque acheteur pose en premier, « how much does a pentest cost », il ne
répond nulle part. Aucune page /pricing (l'architecture 1:1 du reference ne
la porte pas), aucun article. La requête est servie partout ailleurs par des
price-lists clickbait qui comparent des objets différents sous un même nom.

La thèse que ce site est le mieux placé pour tenir : **un prix de pentest
est trois multiplications — le périmètre × le standard de preuve × la
politique de retest — et le devis le moins cher est celui qui a silencieusement
rétréci l'une des trois.** La fourchette du marché n'est pas du bruit,
c'est de l'information.

## L'article

**« What a penetration test costs: the three variables behind every quote —
and the five questions that expose a cheap one »**
(/blog/what-a-pentest-costs, 11 min) :

- la réponse honnête d'abord : le tableau des fourchettes marché, 7 types de
  test × 2 guides vendeurs lus et vérifiés le jour même (Invicti, FireCompass) ;
- les trois multiplications, chacune portée par le canon : le périmètre
  comptable (214 endpoints, 4 flows, 4 dépôts, 3 comptes, 484 233 requêtes,
  plafond 60/min), le standard de preuve (reproduit depuis une session
  propre — les drops C-017/C-021 comme reçus), le retest (12 run · 11 passed,
  l'échec qui attrape la régression) ;
- pourquoi le même produit attire des devis 5x — les quatre coupes
  silencieuses (le périmètre, le standard, le retest en facture séparée,
  la lentille) ;
- les six lignes qu'un devis sérieux porte — le tableau, avec pour chacune
  « ce que son absence veut dire » ;
- les cinq questions qui exposent un devis pas cher ;
- « What we charge — said plainly » : pre-pilot, pas de prix publié, la
  cohorte 01 début 2027, les prix publics avec les termes — et ce qui est
  déjà fixé (le standard publié, le retest armé au filing, le scope écrit,
  la démo gratuite).

## La discipline des faits

`scripts/verify_pricing_article.ts` — **45 vérifications** : chaque nombre
Meridian ré-dérivé du canon (214/4/4/3, 484 233, 60/min, 12·11, les deux
drops), chaque fourchette marché vérifiée VERBATIM contre les valeurs lues
des deux guides le jour de l'écriture (14 intervalles exacts), les deux
sources liées et elles seules, les interdits d'honnêteté (aucun prix Harch
inventé — 5 patterns bannis cherchés), la position pre-pilot/cohort 01/
early 2027 cohérente avec le site, les 8 liens internes sur des routes
réelles, les 4 FAQ dont la première est la requête acheteuse mot pour mot.
**45/45 OK, exit 0.**

## Le câblage

La bande de lecture de /products/pentest devient les trois questions
d'argent : le rapport (le livrable), la sévérité (le score), le prix (le
devis) — l'essai lentilles vit sur les pages black-box/white-box qu'il
sert (le treillis du 177 reste complet : 13 essais, 13 avec un chez eux,
zéro orphelin — vérifié).

## La ronde machine et la ronde VLM

- **tsc 0 · build 56/56** (une page de plus que le 177) ;
- **qa178_browser.py — 29/29** : mobile 390 zéro erreur console + 0px de
  débordement, desktop zéro erreur console, le tableau marché (7 lignes, 3
  colonnes, 4 fourchettes testées verbatim, aucun débordement), le tableau
  des lignes de devis (6 lignes), le sommaire 6 sections, la liste 4 items,
  les cinq questions 5 items, les 4 FAQ opérables, les 8 routes internes à
  200, les deux sources liées, la carte à l'index /blog, sitemap et feed
  porteurs, la bande pentest portant la carte prix (et plus la lentilles) ;
- **vlm_178.py — 4/5 PASS + 1 récusation prouvée** : les deux premiers FAIL
  étaient des défauts de CADRAGE de capture (le haut d'article hors cadre
  après le défilement QA ; la grille /blog sous le pli) — reprises
  (scripts/qa178_retake.py), PASS aux deux. Le troisième : le « glyphe
  orphelin 7 » est le compteur « 7 rows » de la bande d'exhibit
  (components/reading/essay.tsx, `{s.rows.length} rows`) — le même élément
  qui avait PASSé la ronde du 176 sur ses tableaux « 8 rows » / « 5 rows ».
  Réfutations consignées : vlm_refutations.json.

## Ce que l'article n'est pas

Pas un price-list : aucune fourchette n'est la nôtre, les deux sources sont
des guides vendeurs cités comme tels, et la section « What we charge » dit
exactement ce que le site dit partout — pre-pilot, les prix publics avec
les termes de la cohorte. Pas un comparatif de concurrents nommés : aucun
vendor n'est cité comme exemple de devis pas cher. Pas une promesse : les
cinq questions s'appliquent à nous au même titre (« ours included, when we
publish ours »).

## Les preuves

- `npx tsx scripts/verify_pricing_article.ts` → **45/45 OK, exit 0** ;
- `npm run build` → exit 0, **56 pages statiques** ;
- `python3 scripts/qa178_browser.py` → **29/29 PASS** ;
- `python3 scripts/vlm_178.py` → 4/5 PASS + 1 récusation au code.
