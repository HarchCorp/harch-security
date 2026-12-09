# 91A-D — PORTE DE DÉCISION

> Chantier 91A. Le fondateur exige de voir le rendu avant d'engager la reconstruction des 330+ pages : les trois prototypes sont livrés, navigables (`prototypes/chantier-91a/dist/`), inspection locale immédiate (`python3 -m http.server` dans `dist/`, ou ouverture directe de `a/en/index.html`). **Aucun déploiement en production n'a lieu tant que la direction n'est pas explicitement acceptée** — le site public n'a pas été modifié d'un octet.

## Les trois directions, l'une contre l'autre

| Critère | A — LEDGER | B — INSTRUMENT | C — ATHENAEUM |
|---|---|---|---|
| **Postulat** | Harch parle en publication d'ingénierie | Harch se lit comme une console d'instruments | Harch publie comme une bibliothèque |
| **Le geste mémorable** | « Cryptography has a deadline. » en Fraunces 96px sur ivoire, l'oxyde sur un seul mot | la bande de télémétrie des 5 artefacts réels, en permanence | le chapitre « The post-quantum library. » sur vert bouteille, dorure aux tampons |
| **Risque** | le papier lumière éloigne de l'identité sombre actuelle ; exige une rédaction éditoriale tenue | sombre — mais sans aucun cliché cyber (VLM : « laboratory ledger, not a dashboard ») ; le vert établi depuis v21 disparaît | vert profond inhabituel — le plus audacieux des trois ; exige la discipline typographique la plus fine |
| **Portée naturelle** | corporate : une, hubs, pages éditoriales | produit : instruments, données, preuve | connaissance : docs, cours, références |
| **VLM (rondes)** | « authored, not generated » — « logo-swap pass » | « decisively not generic dark-cyber » — 8.4/10 initial | « portfolio-grade » — registre documentaire crédible |

## La recommandation (soumise à la décision du fondateur)

**Recommandation : la combinaison justifiée B + C pour le cœur, A pour la face corporate — mais une décision de fontes unique.**

1. **INSTRUMENT (B) pour tout le périmètre produit et preuve** : la plateforme, les modules M1–M5, /proof, le scanner, les datasheets. Raison : l'identité « salle d'instruments » EST le produit Harch (les instruments y lisent leurs artefacts réels dans la page) ; la télémétrie permanente des sha256 est le différenciateur que Palantir n'a pas. La nuit bleutée sans glow est résolument non-générique.
2. **ATHENAEUM (C) pour tout le périmètre connaissance** : /learn, docs 3 volets, glossaire, recherche, références. Raison : le registre documentaire (3 volets, TOC, Copy spec, sources citées, lettrines) est la traduction directe des patterns D1/D2/D4 du chantier 90 — et c'est là que Harch est le plus sérieusement différenciant (173 termes, 12 chapitres réels).
3. **LEDGER (A) comme registre de la face corporate** : la une, solutions, industries, services. Raison : le papier ivoire + l'oxyde donnent la voix éditoriale que le fondateur demande (« manifeste ») et le territoire désertique y reste, en rouille, sans l'acide rejeté. MAIS si le fondateur veut un site entièrement sombre, A se transposera en une nuit chaude (encre/papier inversés, l'oxyde restant l'accent) — le système est conçu pour.

**L'invariant quelle que soit la décision** : le trio typographique doit rester UN ensemble de marque (parmi Fraunces/Archivo/PlexMono, SpaceGrotesk/PlexMono, Newsreader/Archivo/PlexMono) ; la nomenclature CTA à 3 niveaux ; le filet 1px ; le header 3 contrôles + overlay « The Chain » + footer-carte + bandeau advisory (les patterns P1 du chantier 90, déjà implémentés dans les trois prototypes — ils sont indépendants de la direction chromatique).

## Ce que le fondateur doit regarder (parcours d'inspection suggéré)

1. `dist/index.html` — le portique des trois directions.
2. **A** : ouvrir la une, déplier les 3 actes d'une solution et la chaîne de menace d'un secteur, ouvrir l'overlay « The Chain », comparer avec la production (`COMPARISON-BOARDS.html`).
3. **B** : filtrer M1 par « quantum exposed », sélectionner un actif, ouvrir M2 chercher « ec-256 », M4 lire les 5 vérifications, naviguer M1→M5 au clavier (touches 1–6).
4. **C** : ouvrir le hub, basculer Understand/Build, lire une section de la page standards (Copy spec), taper « 2030 » dans /search, filtrer le glossaire, scroller l'article.
5. Le mobile de chacun (390px) et les planches avant/après.

## Ce qui n'est PAS décidé ici (et ne le sera pas sans instruction)

- La reconstruction des 330+ pages (chantier 91 proprement dit) — PAS ENGAGÉE. Le périmètre exact, la séquence et les murs de validation se scoperont après acceptation de la direction.
- La transposition de A en nuit chaude (si le fondateur refuse le papier).
- Le verrouillage définitif des fontes (les trois appariements sont ouverts et auto-hébergés ; un choix de marque doit être fait).
- Toute publication sur harchsecurity.tech.

## Options de décision

- **Option 1** — B+C pour le cœur, A pour le corporate (recommandé) : trois registres, une maison.
- **Option 2** — B seul partout (plateforme en vitrine universelle) : le plus cohérent système unique, le moins éditorial.
- **Option 3** — A seul partout (journal intégral) : le plus manifeste, exige la rédaction la plus forte.
- **Option 4** — refus des trois : nouvelle ronde de directions (les tokens et le build sont prêts à porter d'autres systèmes en quelques heures).

Décision attendue du fondateur : direction (ou combinaison) retenue + fontes + transposition éventuelle de A. Ensuite seulement, le chantier 91 (implémentation production) sera scopingé.
