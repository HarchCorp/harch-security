# Chantier 179 — llms.txt v3 : la recherche, indexée pièce par pièce

## Le constat

Le llms.txt (la porte machine pour les moteurs de réponse, chantier 118) listait
les hubs — /blog, /resources — mais AUCUN article individuel : les treize
essais et guides étaient invisibles pour tout moteur qui lit llms.txt. La
requête acheteuse servie au 178 (« how much does a pentest cost ») n'était pas
découvrable par la porte machine.

## La fermeture

La section Research porte maintenant deux sous-sections générées depuis les
données articles elles-mêmes (WRITING / GUIDES) — le titre, le dek (la thèse
en une phrase) et l'URL de chaque pièce :

- **Notes from the lab** — les 8 essais, du positionnement au prix ;
- **Field guides** — les 5 guides, vendor-neutral.

Généré, pas maintenu à la main : l'index ne peut pas dériver de ce que le
site sert réellement — chaque nouvel article est dans llms.txt au prochain
build, automatiquement.

## Les preuves

- tsc net, build 56/56 ;
- /llms.txt servi : 8 075 octets, les 8 essais et les 5 guides présents
  (13/13 slugs vérifiés), chaque ligne « titre — thèse : URL » ;
- les 13 URLs indexées répondent 200 (vérifié par la ronde du 178 pour les
  routes articles).

## Ce que ce chantier n'est pas

Pas un changement de contenu : les descriptions sont les deks réels des
articles, pas des résumés réécrits pour la machine — la porte machine sert
la même chose que la porte humaine.
