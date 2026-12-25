# Chantier 124 — QA evidence (le grand virage offensif)

Site v2 (Next.js) — revue visuelle par modèle de vision (VLM), même méthode que les chantiers 108+.

## Preuves VLM (`preuves-vlm/`)

| Fichier | Contenu | Verdict |
| --- | --- | --- |
| `11-hero-fixed.png` | Hero desktop 1440 — recomposition pleine largeur | SHIP |
| `21-killchain.png` | Section kill-chain + stepper (contrastes corrigés) | PASS (après fixes) |
| `22-proof.png` | « Evidence is the product » + rail « What every finding carries » | PASS |
| `23-status.png` | Cartes de statut honnêtes (rangée mono en pied) | PASS |
| `24-labnotes.png` | Notes from the lab — carte vedette avec points clés | PASS |
| `25-cta.png` | CTA final acide | PASS (après recomposition du titre) |
| `31-killchain-diagram.png` | Diagramme cadré — lisibilité 5 nœuds, pill sans chevauchement | PASS |
| `41-m-hero.png` | Mobile 390 — hero (avant fixes devtools) | — |
| `46-m-menu-fixed.png` | Mobile — drawer corrigé (hors `<header>`, viewport complet) | PASS |
| `48-m-hero-clean.png` | Mobile — hero final propre | SHIP |
| `*-teams.png`, `index.png`, `enterprise.png`, `startups.png` | Pages solutions (revue par l'agent) | 5/5 PASS |

## Corrections issues de la revue

- Drawer mobile sorti du `<header>` (le `backdrop-blur` faisait du header le containing block du
  `position: fixed` — drawer figé à 68 px et interceptant les clics).
- Contrastes des nœuds inactifs du kill-chain (couleurs explicites au lieu d'opacité).
- Pill « REPRODUCED WITH PROOF » repositionnée (plus de chevauchement avec les labels).
- Texte sombre-sur-sombre dans les panneaux d'artefacts (listes sans couleur explicite).
- Titrage du CTA final recomposé sur deux lignes ; rationnement de l'acide ; bouton email renforcé.
- `devIndicators: false` (la bulle « N » des devtools masquait le bouton « HOW IT WORKS » en mobile).
- Honeypot + time-trap + plafonds vérifiés sur `/api/lead` (3/3 curl : rejet, rejet, succès).

Build de production : `npm run build` — 38 routes, 0 erreur TypeScript, pages statiques.
