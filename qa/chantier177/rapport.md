# Chantier 177 — le treillis de lecture, complété

## Le constat

Après le 176, l'audit du maillage interne : **trois pages produits sur sept
n'avaient aucune bande de lecture**, et deux essais vivaient sans chez eux.

- `/products/web-app-pentesting` — la page produit la plus dénudée : ZÉRO lien
  d'article (pas de bande, pas de guide, rien) ;
- `/products/black-box-pentest` et `/products/white-box-pentest` — une bande
  « Field guides » générique (le MÊME trio ai-pentest / continuous /
  cloud-paths sur les deux pages), pendant que l'essai écrit POUR elles au 175
  (les trois lentilles) n'y était jamais lié ;
- `anatomy-of-an-idor` — orphelin complet : lié nulle part hors de l'index ;
- `source-code-assisted-pentest` — lié seulement depuis le hub /resources,
  jamais depuis la page white-box qu'il sert.

La lacune était structurelle : le 175 avait fermé le chemin article → pages
produits, mais pas pages produits → article. Le maillage n'était pas un
treillis, c'était un peigne.

## La fermeture

Trois bandes « Read further », au pattern exact du 176 (SectionHead + cartes
panneau pilotées par les données de l'article : catégorie en kicker, titre,
dek, CTA « Read the note »), une par page, chacune spécifique à SA lentille :

- **black-box** — « The outside view, dissected. » : les trois lentilles (ce
  que la vue extérieure trouve et ne peut pas trouver, compté), l'IDOR (le
  finding extérieur classique, requête par requête), la sévérité argumentée
  (comment ce que l'extérieur yield obtient son score). Le trio générique
  sortait — chaque carte restante sert la lentille.
- **white-box** — « The code read, dissected. » : les trois lentilles, le
  guide source-assisted (enfin chez lui), dependency-confusion (la lecture du
  manifest — le fichier que chaque build truste).
- **web-app** — « Three notes from the web surface. » : l'IDOR (le contrôle
  d'autorisation qui n'est pas là), le SSRF (le fetch d'URL qui ouvre sur le
  cloud), le rapport section par section (comment les deux doivent être
  portés, preuve attachée). La bande s'assoit après le bloc FAQ, avant la
  fermeture.

## Le treillis après (vérifié par script, chaque slug contre chaque page)

12 essais/guides, 12 avec au moins un chez eux contextuel :

- ai-penetration-testing → pr-review, white-box (tour explore)
- anatomy-of-an-idor → black-box, web-app (était orphelin)
- black-box-white-box-grey-box → black-box, pentest, white-box
- choosing-an-ai-pentesting-platform → agents, cloud-security
- cloud-attack-path-analysis → cloud-security
- continuous-penetration-testing → agents, pr-review
- dependency-confusion → pr-review, white-box
- source-code-assisted-pentest → white-box (était hub-only)
- ssrf-the-door-to-your-cloud → cloud-security, web-app
- the-offensive-turn → agents
- the-severity-argued → black-box, pentest
- what-a-pentest-report-must-contain → pentest, web-app

Zéro orphelin. Zéro page produit sans bande. La page pentest garde sa bande
du 176 — les sept pages produits portent maintenant le même module de
lecture, chacune avec SES essais.

## La casse mobile attrapée au vol (le défaut préexistant)

La ronde QA 390px sur web-app a échoué : **65px de débordement horizontal**.
La sonde DOM (scripts/qa177_spill_probe.py) + la même sonde contre la
production (scripts/qa177_prod_probe.py) l'ont localisé : **défaut
préexistant, servi en production depuis des chantiers** — la section « Two
modes, one queue » : la ligne de commande `truncate` (white-space: nowrap)
dans une carte d'item de grille sans `min-w-0` souffle la piste implicite
de la grille au-delà du viewport (carte 419px dans un 390px). Même mécanique
en aval : les grilles `lg:grid-cols-[1fr_1.2fr]` des sections proof-gate et
delivered dont les pistes single-column héritent du min-content des mocks
(Terminal, FindingDetail).

Le correctif, au pattern établi du dépôt (`min-w-0`, voir resources /
compare / about) : sur les items de grille — les Reveal des cartes MODES,
les deux `div.hairline-t`, les deux Reveal des colonnes droites. Six
ajouts, zéro changement de rendu desktop (les colonnes lg sont explicites,
le fix n'agit que sur la colonne implicite mobile).

## Les preuves

- `npx tsc --noEmit` → exit 0 ;
- `npm run build` → exit 0, 55 pages statiques ;
- `python3 scripts/qa177_browser.py` → **33/33 PASS** : les trois pages à
  390px zéro erreur console + **0px de débordement** (le wa réparé), les
  trois pages desktop zéro erreur console, chaque bande présente une fois,
  exactement 3 cartes par bande, les kickers des cartes sont les catégories
  d'articles (pas de « Field guide » résiduel), les 9 hrefs à 200, la bande
  wa assise après le bloc FAQ, l'ancienne bande générique disparue de
  black-box et white-box ;
- `python3 scripts/vlm_177.py` → **6/6 PASS** (les trois bandes desktop :
  cartes de même hauteur, alignées, aucun texte coupé, flèches CTA visibles ;
  les trois bandes mobiles : empilement propre, aucun coupé au bord).

## La production

Vérifiée après déploiement : les trois bandes servies sur harchsecurity.tech,
la casse mobile réparée en production, les 3 URLs re-soumises à IndexNow.

## Ce que ce chantier n'est pas

Pas du nouveau contenu : les douze essais existaient déjà — c'est le
maillage qui manquait. Pas une refonte : le module de lecture est celui du
176, au pixel près ; seules les sélections sont spécifiques à chaque page.
Pas une claim : chaque carte montre la catégorie, le titre et le dek réels
de l'article qu'elle sert.
