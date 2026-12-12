# Chantier 113 — Wave B : le parcours visiteur primaire (Tier 2, 16 pages)

> **Verdict : PASS — gel de la Wave B.** 22 chargements de pages Tier 2
> mesurés (EN+FR, desktop+mobile) : **0 erreur console**. VLM : 5 pages
> revues en détail, toutes PASS après correctif.

## Défaut éliminé (l'audit de doublons n°1 du Tier 2)

`hero-datacenter.jpg` — **photo strictement identique (dHash d=0) à
`cat-cloud.jpg`** utilisée sur 6 pages glossaire sans rapport, ET **sans
enregistrement de provenance** (ligne vide dans media-credits : double
violation des règles 112/113). Traitement :

- crypto-intelligence reçoit un **héros neuf et unique** : la machine
  Enigma du National WWII Museum (macro rotors + tableau de connexions).
- la famille `hero-datacenter` (3 fichiers) est **supprimée** du dépôt ;
  la photo légitime continue d'exister en un seul exemplaire canonique
  (`cat-cloud.jpg`, CC0, crédité) pour son usage assumé par catégorie du
  glossaire (Tier 5).

## Héros acquis (recherche en ordre de priorité, Tier 2)

| Fichier | Origine | Auteur | Licence | Page | Pourquoi |
|---|---|---|---|---|---|
| `crypto-hero.jpg` | [National WWII Museum Dec 2015 — Enigma machine up close.jpg](https://commons.wikimedia.org/wiki/File:National_WWII_Museum_Dec_2015_-_Enigma_machine_up_close.jpg) | Andrea Hager | **CC BY-SA 2.0** | crypto-intelligence | L'histoire de « casser la cryptographie » sans cliché cadenas — QC VLM 8/10 (« textures riches, atmosphère sombre historique ») |
| `pqc-hero.jpg` | [Gold Ion Trap (6029437325).jpg](https://commons.wikimedia.org/wiki/File:Gold_Ion_Trap_(6029437325).jpg) | **NIST** | **Public domain** | hub PQC (nav 01) | Le centre de connaissances construit sur les normes NIST, illustré par un instrument réel du NIST — QC VLM 9/10 |

Rejets documentés : Enigma Harvard (6/10, reflets + panneau rouge intrusif),
Enigma Scotland (7/10, flash/orange/amateur), Enigma Varsovie ×2 (4 et
6/10, vitrine/noyée), piège à ions « Ion Trapping » NIST (retenu en
runner-up), Chalmers quantum computer (4/10, smartphone).

## Correctif transversal découvert par la revue Tier 2

`.viz-clbl` (libellés des cartes de la chaîne SVG « mini ») : le texte
était ancré à gauche alors que le générateur le pose au CENTRE des cartes
(x+54 d'une carte de 108) — « Orchestration » débordait de 8 px de sa
bordure et se lisait « Orchestrat » (confirmé VLM sur /products).
Correctif : `text-anchor:middle` (les deux variantes — chaîne et
dependency-mini — partageaient le même bug d'intention).

## Pages Tier 2 sans photographie — décision assumée

pqc-scan (l'instrument de scan live EST le visuel), proof (le registre
sha256 est la preuve — typographie forte assumée), pqc-assessment (tarifs
publiés), method, get-started, contact, demo, pricing (pages de conversion
au formulaire), hubs products/solutions/services/industries (grilles de
cartes — leurs enfants Tier 3 sont enrichis en Wave C/D). **Aucune
photographie forcée** — directive 113 : « Do not force photography into
every section. » VLM : proof et pqc-scan explicitement PASS « sans photo,
choix assumé et réussi ».

## Contrôles

- VLM détaillé : crypto-intelligence PASS · hub PQC PASS · platform PASS
  (réserve mineure : saturation) · proof PASS · pqc-scan PASS · products
  FAIL → chain-fix → PASS.
- FR : les deux héros neufs PASS (captures /fr/).
- test_build.sh : **OK** (358 pages · parité 178/178 · sitemap 354-0 ·
  13/13 URLs).
- Audit de doublons re-joué : plus AUCUNE ressource partagée entre pages
  sans raison éditoriale ; les 16 réutilisations restantes sont les
  8 motifs sains hub→article et les 8 couvertures par catégorie du
  glossaire (système délibéré, Tier 5).
