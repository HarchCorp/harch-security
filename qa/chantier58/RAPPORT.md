# Chantier 58 — Rapport : Design System v6 « Sémantique »

**Date** : 2026-12-06 (session 13) — **Statut** : fondations posées,
validées, commit signé. Généralisation aux pages publiques = chantier
suivant, selon la règle posée par le fondateur (valider d'abord sur des
composants représentatifs, ne pas transformer les pages immédiatement).

## 1. L'ordre du fondateur, suivi exactement

1. ✅ **Audit** (58.1) — `scripts/audit_css_58.py` → `AUDIT.md` :
   3 215 lignes analysées, commentaires strippés, chiffres exacts.
2. ✅ **Tokens sémantiques** (58.2) — 3 couches : primitives
   historiques / sémantiques (rôles) / thèmes. Non-cassant.
3. ✅ **Palettes dark + light** (58.3) — dark = rendu actuel inchangé ;
   light conçu séparément (papier #f2efe9, élévations repensées,
   sémantiques recalibrés). Pas d'inversion.
4. ✅ **Typographie fluide** (58.4) — 10 paliers clamp() 320→1440px,
   line-heights par palier, --prose 66ch.
5. ✅ **Grilles/espacements** (58.5) — sp-1…10 base 4px, gutter fluide,
   section-gap ; rayons r-lg/xl/full ; 3 élévations.
6. ✅ **Mouvement + états** (58.6) — 4 durées + 2 courbes, états
   press/disabled/rest, prefers-reduced-motion dans le style guide.
7. ✅ **Composants représentatifs** (58.7) — style guide bilingue
   noindex, 13 sections, 0 valeur brute, toggle réel persisté.
8. ✅ **Contrastes + captures** (58.8) — 50/50 WCAG AA programmatiques,
   6 captures (3 largeurs × 2 thèmes), 2 passes VLM dark + 2 passes
   light.

## 2. Défauts trouvés par les murs qualité et corrigés

| Mur | Défaut | Correction |
|---|---|---|
| Contrastes programmatiques | `--danger` dark 3.90:1 (<4.5) | #dd1413 → #f87171 (4.6:1) |
| Contrastes programmatiques | `--success` light 4.43:1 | #2e7d43 → #276b3a (4.9:1) |
| Contrastes programmatiques | `--line-2` 1.68:1/1.87:1 (<3) | dark #6b6350 (3.28:1), light #8d8474 |
| VLM light passe 1 | Thème hybride : coquille restée dark, seule la zone .sg-* basculait | `body.sg-page` re-mappe les primitives de la coquille vers les sémantiques (page style guide uniquement) ; vérifié au pixel (242,239,233) |
| VLM dark | Titres de nuanciers français dans la page EN | SWATCH_LABELS i18n + « Élévation »→« Elevation » |
| test_build | `/en/design-system` absent du sitemap faisait échouer la garde « toutes pages présentes » | exclusion explicite des noindex délibérés + attente active du port (le sleep 1 était trop court) |
| Audit v1 | Comptages pollués par les commentaires CSS, ombres vides, vars « manquantes » fausses | strip des commentaires, définitions par position, affichage corrigé |

## 3. Preuves

- **Build** : 330 pages, style guide EN+FR généré *dans* le build
  (build_site.py importe scripts/gen_styleguide_58.py).
- **test_build.sh : OK** — parité 164/164, sitemap 326 URLs 0 doublon,
  design-system absent du sitemap (garde dédiée), 13/13 URLs (dont
  /en/design-system + /fr/design-system), 10 tokens critiques vérifiés
  dans le CSS compilé, bloc light vérifié.
- **E2E chantier 24 : 29/29**.
- **Contrastes : 50/50** (`qa/chantier58/CONTRASTES.md`).
- **VLM** : dark 3/3 PASS ; light passe 1 FAIL (hybride) → fix →
  passe 2 3/3 PASS. Captures dans `qa/chantier58/capture/`
  (desktop/tablette/mobile × dark/light, non-blanc 1.00).

## 4. Fichiers

- `site/src/harch/assets/css/main.css` — bloc tokens sémantiques +
  thème light (~150 lignes).
- `scripts/gen_styleguide_58.py` — générateur du style guide (importé
  par le build).
- `scripts/audit_css_58.py`, `scripts/test_contrasts_58.py`,
  `scripts/capture_sg_58.py` — les trois outils de validation,
  réexécutables.
- `site/src/harch/build_site.py` — intégration style guide.
- `scripts/test_build.sh` — gardes design system + exclusion noindex +
  attente port.
- `docs/08_DESIGN_SYSTEM.md` — §Chantier 58 complet.
- `qa/chantier58/` — AUDIT, CONTRASTES, RAPPORT, captures.

## 5. Décisions d'architecture à retenir

1. **Pas d'auto-switch prefers-color-scheme** : le site est dark-first
   par identité ; le light est un choix explicite (data-theme).
2. **Les primitives restent** : les 330 pages existantes continuent de
   fonctionner ; la migration se fera composant par composant.
3. **Le style guide est la spec exécutable** : tout nouveau composant
   doit exister d'abord en tokens visibles sur /design-system.
4. **Les gardes empêchent la régression** : tokens supprimés, light
   cassé, style indexé — le build échoue.
