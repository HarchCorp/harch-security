# Brief de transition — Chantier 72

**Objet : étendre le pattern produit/offre vérifié au 71, puis passer la
barre humaine.** Les murs A/B/C/D sont verts et reproductibles
(`scripts/verifie_structure_offre_71.py`, `verifie_structure_produit_71.py`,
`verifie_lecture_froide_71.py`, `verifie_coherence_71.py`).

## 1. La barre humaine (priorité fondateur)

La lecture à froid mur C est une PROXY automatisée (VLM questions fermées +
recoupement DOM). Le 72 doit organiser le premier test utilisateur réel :
3 à 5 lecteurs froids humains, mêmes 4 questions, pages home/offre/produit,
EN et FR. Le protocole existe déjà — seul le lecteur change. Critère :
compréhension 4/4 chez ≥ 80 % des lecteurs.

## 2. Étendre le template produit

Le scanner PQC est le pilote. Deux suites possibles, dans l'ordre :
- les pages produits restantes (30 capacités) : trop pour un chantier —
  choisir 2-3 capacités phares par domaine et appliquer le template 6 blocs
  avec étiquettes d'honnêteté réelles (implémenté/en développement/long terme) ;
- les pages services prioritaires : pqc-readiness d'abord (le cœur PQC du
  catalogue), avec le parcours 7 blocs du mur A.

## 3. Nettoyage VLM (dette connue)

Le protocole reveal-corrected a résolu les « sections vides ». Restent du
matériel 68/70 : footer 6 colonnes dense, micro-caps ≥ 12px à vérifier.
À traiter en contexte de page, pas en campagne globale (leçon 69-71).

## 4. Critères d'acceptation du 72

| Critère | Seuil | Mur |
|---|---|---|
| Test utilisateur humain (si lecteurs disponibles) | 4/4 chez 80 % | protocole mur C, lecteurs humains |
| Pages produit/service refondues : murs A ou B | PASS chaque page | murs 71 |
| Lecture à froide des pages refondues | 4/4 | verifie_lecture_froide_71.py (--pages) |
| Régression complète | B1-B4, e2e 109, contrastes 143, hybride 0, responsive, parité | suites existantes |

## 5. Hors périmètre 72

- thème clair public ; nouvelles images informatives (registre B4 prêt) ;
- refonte globale du footer (à traiter avec les gabarits 73+).
