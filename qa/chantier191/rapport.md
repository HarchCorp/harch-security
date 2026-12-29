# Chantier 191 — la famille /solutions : les liens refermés

29 déc. 2026 · suite du 190. Excel : Plan 191 (8 feuilles).

## Le constat

La famille était déjà équipée (PathSection, DealDesk, EstateMap, RetestLedger,
CodeToCloud ; l'index porte son propre hero « How would they get in? » et la
carte F-001 canon). Le défaut n'était pas visuel : l'audit de liens A→Z a
trouvé TROIS liens auto-référentiels sur /solutions — l'atlas « For security
teams » et « For engineering teams », et le chooser « fleet of services »,
pointaient tous sur /solutions lui-même. Le relink noté dans l'agent-ctx du
builder n'était jamais atterri.

## Refermé

- security teams → /products — la couverture continue, quatre voies ;
- engineering teams → /products/pr-review — findings as objects ;
- fleet of services → /solutions/web-app — la surface continue.

Vérifié au DOM après rebuild : atlas [/solutions/startups, /products,
/products/pr-review, /solutions/enterprise], chooser [/solutions/startups,
/solutions/web-app, /demo].

## QA

- tsc 0 · build 56/56
- sweep 20 captures (10 pages solutions × 1440/390) : 0 erreur console,
  0 px de débordement
- audit liens site entier : 0 lien mort, 0 auto-référentiel restant ;
  les 2 faux positifs du premier passage étaient un bug du script d'audit
  (replace("app","") mordait « web-app »), pas du site

## Dette

Aucune. Prochain chantier : les pages de support (/attack, /compare,
/how-it-works, /enterprise, /about, /integrations, /security, /partner,
/blog, /resources, /demo) — scan r129 déjà en main pour chacune.
