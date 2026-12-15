# Chantier 112 — Media Ledger (registre des médias réels)

> Registre des sources, licences et auteurs de tous les médias réels intégrés
> au site par le Chantier 112 (remplacement intégral du média désert v23).
> La page publique d'attribution est `/media-credits` (EN/FR, générée depuis
> `site/src/harch/data/media_credits.json`). Le manifeste de traitement
> complet vit dans `qa/chantier112/media-manifest.json`.
> Ce registre remplace `footage-ledger-v23.md` (clips désert retirés —
>凤凰/dunes/CNC : Phoenix_DustStorm.webm CC BY 3.0, Imperial Sand Dunes PD,
> CNC_Plasma_Cutting CC0 — crédits d'époque conservés dans l'historique git).

## Vidéos (3 clips réels, pipeline fetch_footage.py)

| Scène | Fichier d'origine | Auteur | Licence | Usage site |
|---|---|---|---|---|
| real-systemtwo | [Unveiling IBM Quantum System Two.webm](https://commons.wikimedia.org/wiki/File:Unveiling_IBM_Quantum_System_Two.webm) | IBM Research | CC BY 3.0 | Hero d'accueil (boucle d'ambiance) + stills |
| real-fiber | [Fiber Optic Filament Tips (Free to Use Stock Video Footage).webm](https://commons.wikimedia.org/wiki/File:Fiber_Optic_Filament_Tips_(Free_to_Use_Stock_Video_Footage).webm) | Jeffrey Beach | CC BY 3.0 | Hub produits (scène) + cartes réseau |
| real-quantum | [Building an IBM Quantum computer in hyperspeed.webm](https://commons.wikimedia.org/wiki/File:Building_an_IBM_Quantum_computer_in_hyperspeed.webm) | IBM Research | CC BY 3.0 | Stills R&D/quantique + cartes blog/glossaire |

Dérivés déclarés : coupes 12 s, étalonnage doux, h264 1280×720 crf 22,
posters 1152×720, 12 stills 1152×720 (re-sélection par netteté — variance du
Laplacien, `scripts/still_sharpen_112.py`), variantes `-card.webp` 640×1134
et `-thumb.webp` 480×300.

## Photographies (34 slots, 1920×1104 / 864×1152 / 1920×724)

Source : Wikimedia Commons (majorité), Openverse (rawpixel CC0), plateforme
libre via image-search. Chaque entrée : fichier, origine, auteur, licence —
détail exhaustif dans `media_credits.json` et sur `/media-credits`.

- **9 catégories glossaire** (cat-*) : cryostat quantique, allées de centres
  de données, baies sombres, NOC, brassage réseau, terminal biométrique,
  poste de travail, façade brutaliste (CC0), racks aériens.
- **9 secteurs** (ind-*) : pylones THT, tours financières au crépuscule,
  bloc opératoire, ligne d'assemblage robotisée, centre logistique, campus
  universitaire, bâtiment administratif, port à conteneurs, équipe PME.
- **8 couvertures blog** (blog-*) : macro puce quantique, macro carte mère,
  **porte de coffre-fort bancaire (chantier 117 : remplace le « couloir
  datacenter » du 112 — l'image d'origine provenait d'une recherche web avec
  filigrane « Unsplash+ » répété, donc PAS sous licence libre ; nouvelle
  image : Buffy May, CC BY-SA 2.0, Reserve Bank Museum Wellington, QC VLM
  « rendu éditorial haut de gamme »)**, bibliothèque de bandes, registres
  reliés, Casablanca moderne, techniciens en inspection, professionnel au
  bureau.
- **Bande recrutement** (band-join.jpg) : salon de bureau moderne.
- **Nouveaux slots structurels** : platform-hero (brassage), hero-datacenter
  (allée sombre symétrique — aussi crypto-intelligence), company-about
  (espace de travail moderne), careers-hero (développeur au poste — Pexels
  License, aucune attribution exigée, registre 117 explicité).
- ~~**Bibliothèque** (lib-*) : rackbay, allées b/c — réserves pour placements
  futurs.~~ **Purgées au chantier 117** : trois fichiers sans provenance
  enregistrée, listés « — / — / — » sur la page publique /media-credits —
  retirées du registre et du dépôt (récupérables dans l'historique git).

## Conformité

- Aucune ressource propriétaire d'un concurrent republiée : le dossier
  concurrentiel (`qa/chantier112/research/competitor-media.md`) sert de
  référence de style uniquement.
- Aucun hotlink externe : tout est hébergé localement (licences libres le
  permettent).
- Attribution : ligne de crédits dans le pied de page + page dédiée
  `/media-credits` avec lien vers chaque fichier d'origine (exigence CC BY).
- 0 média généré par IA ne subsiste dans `assets/img/` ni `assets/video/`.
