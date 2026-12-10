```json
{
  "verdict": "pass",
  "defauts": [
    {
      "id": "sha-tronque",
      "gravite": "mineur",
      "quoi": "Le sha256 de provenance est tronqué (e8bbcf4f75a0…) sans moyen visible de copier/voir la valeur complète, ce qui affaiblit la vérifiabilité de la méta de provenance.",
      "ou": "Ligne de méta « assessment asm_b1101ea347 · 2026-12-08 · sha256 e8bbcf4f75a0… » au-dessus des chips de filtre"
    }
  ],
  "points_forts": [
    "Chips de filtre par classe d'exposition complètes avec compteurs cohérents (28+14+2+5+34+4 = 87) et chip active (quantum-exposed) clairement désignée visuellement.",
    "Champ de recherche rempli (« rsa ») et compteur de lignes synchronisé (16 / 87 rows · quantum-exposed · « rsa »), sous-ensemble cohérent des 28 quantum-exposed.",
    "Table structurée avec les cinq colonnes exigées (ID, KIND, ALGORITHM·FAMILY, EXPOSURE CLASS, BASIS) et colonne BASIS explicitant la raison de chaque classe.",
    "Méta de provenance visible (assessment, date, sha256) placée à proximité immédiate des filtres.",
    "Aucun débordement : les contenus longs de la colonne BASIS et les identifiants tiennent dans leurs cellules, la table reste dans le conteneur central.",
    "Dots colorés sur les chips et la colonne exposure class facilitent le scanning par classe."
  ]
}
```