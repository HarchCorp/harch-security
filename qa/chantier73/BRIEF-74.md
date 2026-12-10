# Brief de transition — Chantier 74 : Cryptographic Data Foundation

**Mandat** (programme 73-84) : construire le modèle de données commun, les
contrats et la couche de preuves. Le chantier 73 a posé les contrats TSF
v1.0.0 (HarchCorp/harch-tsf) — le 74 les fait vivre.

## Ce qui existe déjà (baseline vérifiée)

- `harch-tsf/contracts/` : 6 schémas validés + validateur offline
  (`validator/tsf.py`) + 17 tests + exemples réels dérivés du dataset
  engine v0.2.3.
- `harch-tsf/registry/transformation.json` : 16 composants, 8 couches —
  l'oracle de vérité du programme.
- Moteur : inventaire + registre métier testés e2e (lab, 19 actifs).
- Le contrat d'engagement v1.0.0 existe (authorization first-class).

## Livrables attendus du 74

1. **Persistance TSF** : un store versionné (fichiers ou SQLite — décision
   ADR à écrire) qui stocke assets/observations/dependencies/engagements
   en documents TSF validés, avec historique par `supersedes` (jamais
   d'écrasement).
2. **Conversion engine → TSF** : un adaptateur qui convertit le dataset
   engine (inventory/register/graph/report v0.2.3) en documents TSF
   validés, sans perte — et le test de round-trip qui prouve qu'aucune
   information ne se perd.
3. **Le test de sync KB** : le mécanisme qui détecte la dérive entre la
   KB vendored du site (api/scan.py) et la KB du moteur — posé au 74,
   il rend la classe de défaut « copie vendored sans point de sync »
   impossible à reintroduire. (La resync effective reste un livrable 82 ;
   si le 74 touche la KB du site, il resync.)
4. **Multi-tenancy et versionning** : chaque engagement isole ses
   données ; l'inventaire d'un client ne fuit jamais chez un autre
   (modèle + tests).
5. **Mise à jour du registre** : les composants concernés gagnent leur
   nouvelle maturité AVEC preuves.

## Critères d'acceptation

| Critère | Seuil |
|---|---|
| Contrats TSF inchangés ou versionnés additivement | pas de breaking |
| Conversion engine→TSF : round-trip sans perte | test vert |
| Test de sync KB site↔moteur | posé et exécuté |
| Tests TSF ≥ 17 existants + nouveaux | tous verts |
| Registre à jour avec preuves | validé composant par composant |
| Si le site est touché : régression complète (B1-B4, e2e 109, murs 71) | PASS |

## Hors périmètre 74

Discovery multi-sources (75), CBOM (76), assessment (77), tout UI.
