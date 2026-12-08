# BRIEF-83 — Website Experience & Design System

> Verdict fondateur codifié avant exécution (session 31, 2026-12-09). Ce brief est
> la spécification contraignante du chantier 83. Tout écart est documenté dans le
> RAPPORT-83 avec sa raison.

## 1. Décision stratégique (verbatim fondateur)

> « Je choisis la Direction produit. Le prochain chantier doit être le frontend
> de Harch Security. »
> « Le 82 clôt la phase de consolidation des fondations. C'est maintenant le
> moment de rendre Harch visible, compréhensible et utilisable. »
> Décision finale : **82 clôturé → 83 Website Experience & Design System →
> 84 Website Implementation → 85 Interactive Product Experience →
> 86 Application Frontend**. La validation terrain avance en axe parallèle avec
> un périmètre autorisé.

## 2. Périmètre du 83 (conception, pas code)

| Domaine | Travail attendu |
|---|---|
| Brand & Art Direction | Identité visuelle, direction artistique, cohérence graphique |
| Navigation | Navbar, mega menus, navigation mobile, architecture des pages |
| Design System | Typographie, couleurs, grilles, spacing, composants, états |
| UX Architecture | Parcours visiteurs, hiérarchie de l'information, conversion |
| Page Architecture | Structure et contenu de chaque page |
| Motion Design | Principes d'animation, transitions, interactions et scroll |
| Interactive Modules | Concepts de démonstrations et visualisations cryptographiques |
| Responsive | Expérience desktop, tablette et mobile |

Le 83 produit des **livrables directement exploitables par l'agent de
développement** (le 84) : tokens exécutables, données de pages machine-lisibles,
spécifications de navigation, motion et modules. Pas un document de 150 pages.

## 3. Contraintes stratégiques (murs du 83)

1. **Ne pas remplacer arbitrairement l'identité actuelle** — auditer le site
   existant et décider sur preuves (protocole v22 : mesurer avant de changer).
2. **Ne pas coder avant d'avoir défini une direction artistique cohérente.**
3. **Pas de site générique de cybersécurité** — cartes interchangeables,
   gradients, illustrations interchangeables proscrits (v24 §1 interdits).
4. **Chaque page a une fonction, une identité et un parcours.**
5. **Les modules interactifs reflètent les capacités réelles des chantiers
   77–81** — données réelles de harch-tsf (exemples témoins), jamais inventées.
6. **Aucun faux client, faux résultat, faux partenaire, faux KPI.**
7. Le résultat est jugé sur **l'expérience réelle** (audit VLM + DOM + captures),
   pas sur le nombre de composants ou de tests.

## 4. Architecture produit (borne de terminologie)

| Strate | Rôle | Frontière |
|---|---|---|
| **Public Website** (harchsecurity.tech) | Présentation, services, expertise, démonstrations, contact | Ce que le 83 conçoit, le 84 construit |
| **Harch Transformation Platform** | CBOM, Discovery, Assessment, Migration, Orchestration (77–81) | Racontée au public — modules interactifs à données réelles, jamais simulée en production |
| **Harch AI** | Agents sur données réelles, fonctionnalités autorisées, résultats traçables | Hors périmètre 83 — tracée pour 85/86 |

Le site vitrine et l'application ne doivent pas être confondus : le 83 conçoit
le site vitrine qui RACONTE la plateforme ; il ne la remplace pas.

## 5. Livrables attendus (contrat du 83)

1. `qa/chantier83/BRIEF-83.md` — ce brief (verdict codifié avant exécution).
2. `qa/chantier83/AUDIT-83.md` — audit du site existant sur preuves
   (captures 1920/375 + VLM + DOM), décisions garder/fair/évoluer.
3. `docs/design-system-v25-parcours.md` — système v25 « Parcours » :
   direction artistique, tokens, navigation, responsive, discipline CTA.
4. `docs/design/v25-tokens.css` + `v25-tokens.json` — tokens exécutables.
5. `docs/design/v25-pages.json` — architecture de chaque page
   (fonction, template, sections, CTA, preuve).
6. `docs/design/v25-motion.md` — système de mouvement (tokens durées/easings,
   comportements, reduced-motion).
7. `docs/design/v25-modules.md` — concepts des 5 modules interactifs ancrés
   sur les données réelles 77–81.
8. `qa/chantier83/RAPPORT-83.md` — clôture, exécution de la preuve, limites.
9. Batterie site repassée verte sur le build **non touché** (le 83 ne modifie
   AUCUN fichier du site — conception uniquement).
10. `MASTER_ECOSYSTEM_STATE.md` + `HARCH_SECURITY_STATE.md` synchronisés,
    commit signé Vitalcheffe, GitHub Verified.

## 6. Hors périmètre (bornes du 83)

- Aucune modification de code du site (main.css, template.py, data modules) —
  réservée au 84.
- Aucun nouveau moteur interne, aucune API supplémentaire.
- Aucune revendication terrain/production — la validation terrain est un axe
  parallèle distinct.
