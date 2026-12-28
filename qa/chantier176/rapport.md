# Chantier 176 — l'article que le rapport attendait

## Le choix

Après le 175, le constat des leviers restés autonomes : Search Console attend
toujours le token du fondateur, les clics Vercel sont founder-gated, la FR
violerait la parité d'URL, et IndexNow est servi (174). Reste le contenu sur
le chemin de l'argent — et la lacune mesurée : trois piliers portent le
produit, deux avaient leur article (174 : la sévérité ; 175 : les lentilles),
le troisième n'en avait aucun — **le rapport**, le livrable lui-même. La
requête acheteuse (« what should a penetration test report contain »,
« pentest report sample ») est servie par des listicles de concurrents qui
gardent leurs rapports derrière des formulaires ; ici, le rapport d'exemple
est public, découpé, et chaque affirmation y est re-dérivable au desk. C'est
l'article que le site est le mieux placé au monde pour gagner.

## L'article

**« The pentest report, section by section: what each part must carry — and
the five questions that expose a hollow one »** (/blog/what-a-pentest-report-must-contain,
12 min) — la thèse : *un rapport de pentest n'est pas un document, c'est une
pile d'affirmations ; chaque affirmation est portée par une preuve ou c'est
de la décoration.* Le parcours :

- les trois espèces qui partagent le nom (le PDF décoré, le dump de scanner,
  la structure d'affirmations) ;
- le finding, champ par champ (table des 8 champs, F-001 en exemple filé) ;
- la preuve est des paires, pas des captures d'écran (les trois paires de
  F-001 en bloc de code : owner 200, outsider 200, retest 403) ;
- la ligne d'origine — orders.ts:41, PR #482, PR #512, le retour du refactor ;
- la sévérité, argumentée (renvoi au 174, le flip PR:N→L = 8.2→7.1 recalculé
  par le moteur du site) ;
- la fermeture par retest (la garde de F-001 en 5 lignes, 12 retests / 11
  passés / l'échec qui a attrapé la régression) ;
- les deux sections que personne n'inclut : les candidats droppés (C-017,
  C-021, citations de scope attachées) et la déclaration de couverture
  (214 endpoints, 4 flows, 4 dépôts, 3 comptes cloud en lecture seule,
  plafond 60/min, 484 233 requêtes, 0 dérive de périmètre) ;
- les cinq questions qui exposent un rapport creux, et la fermeture vers le
  rapport d'exemple et le desk.

Sources vérifiées avant citation — la discipline du 175 reconduite : le PDF
NIST SP 800-115 **téléchargé et lu** (nvlpubs.nist.gov), les deux citations
sont verbatim de §8.1 (« Mitigation recommendations, including the outcome of
the root cause analysis, should be developed for each finding ») et §8.2
(« Upon completion of analysis, a report should be generated that identifies
system, network, and organizational vulnerabilities and their recommended
mitigation actions » + « should include test methodology, test results,
analysis »). PTES écarté : pentest-standard.org ne répondait pas au moment
de la vérification — jamais cité.

## La discipline des faits (le piège de l'article eût été le fait faux)

`scripts/verify_report_article.ts` — 43 vérifications, chaque fait Meridian
ré-dérivé du canon avant l'écriture : les 3 paires de F-001 avec leurs
labels exacts, les deux 200 et le 403 tenant_scope_denied, orders.ts:41 /
findUnique / PR #482 / PR #512, les 5 lignes de la garde (68d → day 03 →
Nov 11 → 21d → now), les 12/11 retests, les PR #491/#495/#496 des trois
fermés, C-017 et C-021 mot pour mot, les 214/4/4/3 du scope, le plafond
60/min, les 484 233 requêtes, la clause de limites de l'attestation, les 9
lignes du PACKAGE, le handling (secrets, engagement+30 jours), les deux
scores recalculés par lib/cvss.ts (8.2, et le flip 7.1), les 7 liens
internes, la note d'honnêteté. **Pris en vol deux fois** : le label réel est
« session A · owner » (pas « session A · the owner ») et la ligne de garde
réelle dit « high · CVSS 8.2 » (pas « high · 8.2 ») — l'article corrigé sur
les deux points avant le build. **43/43 OK, exit 0.**

## La ronde machine et la ronde VLM

- **tsc 0 · build 55/55 statiques** (une page de plus que le 175) ;
- **qa176_browser.py — 16/16** : mobile 390 zéro erreur console + 0px de
  débordement, desktop zéro erreur console, les 9 liens internes à 200, les
  deux sources primaires liées, les 4 FAQ opérables, **le bloc de code sans
  débordement** (machine-checké après le défaut réel attrapé : l'annotation
  de 72 caractères dépassait de 18px — restructurée en deux lignes, le
  pattern du 175), les 8 champs du tableau, la garde de 5 lignes, les `<em>`
  sans astérisques, les deux citations NIST dans le corps, la carte à
  l'index, sitemap et feed porteurs de l'URL, les cibles de conversion à 200 ;
- **vlm_176.py — 6 captures** : 4 PASS direct ; **2 A_CORRIGER récusés au
  DOM** (`vlm_refutations.json`) — (1) « alignement bancal du tableau » :
  mesuré, les trois cellules des 8 lignes partagent le même top à 0px près,
  le VLM lisait les baselines de texte wrappé comme un décalage de colonnes ;
  (2) « header collant recouvre le contenu » : la capture figeait une frame
  mi-défilement sous le header collant opaque (comportement standard) — le
  chemin réel des ancres (clic sommaire) atterrit avec 55px de clearance
  via le scroll-margin 7.5rem existant sur .sec-head.

## Le câblage du chemin de conversion (l'hôte de l'article)

L'article vit au /blog, mais son hôte naturel est /products/pentest — la
page du rapport d'exemple qu'il dissèque. Le constat : la page produits
agents porte une bande de lecture (TEASERS), la page pentest n'en avait
aucune, et les trois essais du livrable (176, 174, 175) flottaient sans
point d'entrée depuis la page qui les sert. La section « Read further —
Three essays on reading a report » ajoutée après le rapport d'exemple, au
pattern exact de la page agents (cartes panneau, kicker/titre/dek/CTA).
Vérifiée : zéro erreur console desktop, les trois cibles à 200, 0px de
débordement à 390px, la carte rendue — ronde VLM PASS (« la grille est
alignée, aucune troncature ni débordement »).

## Les preuves

- `npx tsx scripts/verify_report_article.ts` → **43/43 OK, exit 0** ;
- `npm run build` → exit 0, 55 pages statiques ;
- `python3 scripts/qa176_browser.py` → **16/16 PASS** ;
- `python3 scripts/vlm_176.py` → 4/6 PASS direct + 2 récusations mesurées.

## La preuve production

- déployé à ~40s du push (`1bfee0d`) : l'article à 200, l'annotation
  corrigée servie (« — until a refactor reverted the check »), la section
  read-further présente sur /products/pentest, la carte à l'index /blog,
  sitemap et feed porteurs de l'URL ;
- **prod-browser — 5/5** : mobile 390 zéro erreur console + 0px de
  débordement, desktop zéro erreur console, le bloc de code sans débordement
  (deux lectures à l'état stable), les 8 champs du tableau, les 4 FAQ —
  et l'artefact consigné : la première passe lisait 7/8 parce que la mesure
  de débordement prise 300ms après le clic FAQ attrapait un Reveal en
  pleine transition (la classe documentée au chantier 170) — chaque lecture
  à l'état stable (300/600/1200/2000ms, chargement à froid) mesure 598/598 ;
- **IndexNow — 200 OK** : les 45 URLs du sitemap vivant soumises (la 45e est
  l'article), la clé servie et vérifiée avant l'envoi.

## Ce que l'article n'est pas

Pas une claim d'engagement live : Meridian est une fiction assumée, dite
dans l'introduction comme dans la FAQ. Pas un catalogue de prix : les cinq
questions servent l'acheteur, pas le devis. Pas une promesse : chaque
nombre cité est dérivable du canon par script, et l'article se termine en
envoyant le lecteur vérifier lui-même — le rapport d'exemple, puis la
chaîne depuis les octets.

## Le piège d'outillage consigné

Le build tué par SIGPIPE : `npm run build | grep … | head -3` a interrompu
le build mi-course, et le `next start` suivant servait l'ancien contenu
alors que le HTML sur disque portait le nouveau — douze minutes perdues à
poursuivre un fantôme de cache avant de lire EADDRINUSE dans le log : le
premier serveur (PID 1248) tenait encore le port 3111, le pkill n'ayant tué
que le wrapper. Consigné : jamais `| head` sur un build ; tuer les
`next-server` par PID, pas par pattern.
