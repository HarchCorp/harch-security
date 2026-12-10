```json
{
  "verdict": "pass",
  "defauts": [
    {
      "id": 1,
      "gravite": "mineur",
      "quoi": "Continuité du rail rompue : les positions 04 à 10 sont absentes entre les cartes 03 et 11, sans indice visuel (ellipsis, compteur « +7 ») signalant la troncature",
      "ou": "Rail horizontal de packages"
    },
    {
      "id": 2,
      "gravite": "mineur",
      "quoi": "Dernière carte (17, gp_e047…) tronquée au bord droit de la capture sans affordance de scroll visible (flèche, scrollbar ou fondu de bord)",
      "ou": "Extrémité droite du rail"
    },
    {
      "id": 3,
      "gravite": "mineur",
      "quoi": "Contraste faible des libellés d'étiquettes (READINESS, GOVERNANCE, etc.) en gris sombre sur fond noir, proche du seuil de lisibilité WCAG",
      "ou": "Colonne d'étiquettes de la fiche package"
    }
  ],
  "points_forts": [
    "La fiche couvre toutes les exigences : identifiant du package (gp_fbeab49964), position (01), readiness (blocked, badge visible), deux raisons de blocage (b-not-assessable-dependents, b-upstream-unresolved) chacune avec sa base explicite (scenario scn_79c7f8b631 ; schedule hard edges), facteurs de priorité détaillés (f-exposure-class, f-key-size-below-published-minimum, f-confirmed-dependency-breadth), périmètre (confirmed scope : 14 assets) et empreinte (scope fingerprint e7c958c6cf5c1826)",
    "Filtres all 37 / blocked 15 / pending 22 visibles avec compteurs, état actif (blocked) clairement distingué par contour",
    "Aucune date de calendrier : le contrat « An order, never a calendar — no dates, no resources » est affirmé et respecté dans toutes les données affichées",
    "Hiérarchie typographique efficace : fiche dominante avec titre en gras, sections (BLOCKING REINGS en rouge), bases en retrait grisé ; rail compact et scannable avec statut blocked en rouge cohérent",
    "Sélection syncronisée entre rail et fiche : la carte 01 sélectionnée correspond à la fiche affichée",
    "Chaîne de dépendances (hard edges) restituée en clair sous la fiche, renforçant l'auditabilité de l'ordre"
  ]
}
```