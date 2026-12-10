# Brief de transition — Chantier 71

**Objet : étendre le template commercial aux pages d'offre, puis le template
produit.** Les quatre bloquants B1-B4 sont fermés et prouvés (murs 70) ; la
mesure de réussite reste l'expérience du prospect (verdict fondateur 69).

## 1. Pages d'offre — /pqc-assessment et /pricing

La home démontre le pattern : proposition → preuve technique (terminal,
tableau FIPS) → bénéfices → cas d'usage → différenciation → un CTA.
L'appliquer à :
- `/pqc-assessment` : ce que l'évaluation contient, ce que le client reçoit
  (livrables concrets), les tarifs publiés visibles sans scroll interminable ;
- `/pricing` : les modèles d'engagement avec leurs prix — honnêteté du site :
  chaque prix publié doit rester vérifiable.

## 2. Template produit — /products et une page de domaine pilote

La maquette 68 `produit.html` (console crédible plutôt que wireframe) est la
référence. Pilote : le domaine PQC (`/products/` domaine correspondant), avec
panneau console simulé honnête (les capacités étiquetées implémenté/en
développement/long terme).

## 3. Critères d'acceptation du 71

| Critère | Seuil | Mur |
|---|---|---|
| Parcours offre : home → assessment → contact | 4/4 | extension de verifie_parcours_prospect.py |
| Échelle v24 tenue | 50/50 | verifie_direction_68.py |
| Nav tenue | 50/50 | verifie_nav_68.py |
| B3/B4 tenus | 8/8 + PASS | verifie_parcours_b3.py / --b4 |
| Aucune régression | e2e 109, contrastes 143, hybride 0 | suites existantes |
| 1 CTA primaire par écran sur les pages refondues | mesuré | extension du mur prospect |

## 4. Matériel VLM 70 (défauts réels restants, à traiter en contexte)

- footer dense (6 colonnes) : envisager un regroupement 4 colonnes (déjà
  identifié au 68) ;
- labels micro-caps des numéros de section : vérifier lisibilité ≥ 12px ;
- le juge VLM lit mal les pages sombres longues : toute allégation VLM doit
  passer par une mesure DOM avant correction (règle établie 69/70).

## 5. Hors périmètre 71

- thème clair public (inchangé) ;
- nouvelles images informatives (B4 : registre prêt, aucune image informative
  aujourd'hui).
