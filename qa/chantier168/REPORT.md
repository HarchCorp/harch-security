# Chantier 168 — Azure rejoint le CLOUD

La limite dite au chantier 152-160 — « Azure n'a pas de logo libre dans
simple-icons » — était un cul-de-sac de nomenclature : le pack v13 a retiré
la marque, mais `microsoftazure.svg` vivait dans les v11/v12 sous licence
CC0, la même que tous les autres marks du fichier. L'audit originel listait
« GitHub, VS Studio, AWS, Google, Azure » — la boucle devait porter les cinq.

## Ce qui a été fait

- `components/fx/logos.tsx` — le mark Azure (simple-icons v12, CC0) rejoint
  le fichier de record, avec la note d'origine : retiré des packs
  ultérieurs, conservé ici.
- `components/home/runs.tsx` — la carte CLOUD porte maintenant cinq marks :
  AWS · Azure · GCP · K8s · Terraform. La rangée se recentre sur l'axe
  exact de la carte (la vraie largeur de 14px du mark, pas une estimation),
  et le pas se resserre de 22 à 20px quand une cinquième marque se joint —
  la rangée respire autant que celle du CODE.

## Les mesures

- CLOUD : logos à 299/319/339/359/379 (pas 20px), carte 287→405 — marges
  12px de chaque côté, centré au pixel. Douze marks au total sur la carte
  (4 CODE + 5 CLOUD + 3 TICKETS).
- Les rangées CODE et TICKETS se recentrent aussi (marges 19/19 et 30/30 —
  l'ancienne formule portait un biais de 1,5px à gauche).
- Zéro erreur console, zéro requête en échec sur / (desktop 1440 et mobile
  390 — à 390 la carte vit derrière l'accordéon, vérifiée au DOM).
- Relecture visuelle : cinq logos lus, l'Azure en deuxième position, aucun
  clipping, aucun artefact de rendu.

## Les vérifications

- `tsc --noEmit` net, `next build` net.
- Le faux départ attrapé : le premier test servait un build périmé (un
  `next-server` d'une session antérieure tenait le port 3000) — le process
  tué, le build propre relancé, les mesures refaites sur le bon serveur.
