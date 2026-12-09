# 91A-C — RAPPORT DE COMPARAISON VISUELLE

> Chantier 91A. La boucle d'évaluation devait **défier** les prototypes, pas les approuver automatiquement. Méthode : 17 rendus clés évalués par VLM avec un prompt d'attaque systématique (défauts réels : alignement, hiérarchie, espacement, coupures, contraste, zones mortes, facilités génériques), en 3 rondes — chaque défaut confirmé a été corrigé à la racine et re-vérifié. Le détail brut est dans `prototypes/chantier-91a/shots/vlm/*.json` (verdicts JSON), les planches dans `shots/CONTACT-SHEET.html` et `shots/COMPARISON-BOARDS.html`.

## 1 — Les trois rondes de la boucle

**Ronde 1 — états initiaux.** Les trois directions « passent le logo-swap test » (le VLM qualifie LEDGER de « authored, not generated », ATHENAEUM « portfolio-grade », INSTRUMENT « decisively not the generic dark-cyber look — a laboratory ledger, not a dashboard »). Mais la ronde 1 a trouvé des défauts réels, tous corrigés depuis :

| Défaut trouvé (gravité) | Correction à la racine |
|---|---|
| Titres tronqués **au milieu d'un mot** partout chez C (gravité 5) | helper `cut()` à frontière de mot + purge des mots-outils en fin de coupe |
| **Colonne de lecture de ~110px** sur les pages docs C (gravité 5) | racine trouvée : une règle `.docs::before { content: "" }` parasite devenait **item de grille** et décalait les trois volets — supprimée |
| Table M1 : colonne BASIS écrasée à 141px, chevauchements | `table-layout: fixed` + largeurs de colonnes maîtrisées (basis 40%) |
| Panneau de fiche vide au chargement (trou noir) | pré-sélection de la première ligne au chargement |
| Overlay « The Chain » : 40–55 % de zone morte | items agrandis (nav-size par direction), sous-liste Platform ouverte par défaut, barre de gouvernance en pied, grille centrée |
| Accordéons : état +/− ambigu (« + + ») | glyphe +/− unifié par CSS ::before, sur les trois directions |
| Onglets Understand/Build non différenciés | états retravaillés (bord, gold 3px, opacité) |
| Surlignage recherche quasi invisible | fond doré à 0.32 + filet, sur les deux langues |
| Champs coupés, filets qui touchent les bords | respiration hero/meta, kiker sans filet en mobile |
| Contraste des encres méta B et C sous 4.5:1 | `#85806F` (4.89:1) et `#95907D` (5.04:1) — batterie re-PASS 12/12 |

**Ronde 2 — après corrections.** 8/17 « solide », les défauts restants sont majoritairement des artefacts de pli de viewport (cartes coupées par la limite basse de la capture — la page continue en dessous) et le VLM commence à contredire ses propres verdicts ronde 1 sur des rendus identiques.

**Ronde 3 — confirmation.** Les verdicts basculent à nouveau sur plusieurs rendus inchangés (a-home passe de « solide » à « à corriger » sans modification entre les rondes) : **la variance d'évaluation VLM est documentée et assumée** — c'est la limite de l'instrument, pas une régression. Les défauts persistants réels ont été traités (voir §2).

## 2 — Ce qui reste, honnêtement

1. **Artefacts de pli** (les captures coupent les contenus à la frontière du viewport — M4/M5 de la grille instruments, verdicts M5, bas des pages docs). Ce ne sont pas des défauts de mise en page : les contenus existent sous le pli. Le contact sheet pleine-page les montre entiers.
2. **Barre mobile d'actions** (A6) : elle chevauche par définition le contenu en bas de viewport et duplique les CTA du hero — c'est le pattern assumé de la matrice (les pouces atteignent le bas, pas le haut), la production Palantir fait de même. À valider par le fondateur.
3. **Air éditorial résiduel** dans l'overlay (B/C) : l'air entre la colonne d'items et la barre de gouvernance subsiste en partie — assumé comme respiration éditoriale (leçon « le vide comme matériau » du chantier 90).
4. **Rail modules en mobile** : tronqué à droite avec masque de fondu — l'affordance de scroll reste perfectible.

## 3 — Comparaison avant/après (production ↔ prototypes)

Les 12 paires sont dans `shots/COMPARISON-BOARDS.html` (production à gauche, prototype à droite, 1440×1000 identiques). Lecture de directeur artistique :

| Axe | Production actuelle (v26) | Prototypes 91A |
|---|---|---|
| **Palette** | sombre chaud + acide `#fcff55` (rejeté) | trois systèmes sans acide, un accent mesuré par direction, contrastes 13.4–15.7:1 |
| **Typo** | Figtree unique (échelle bridée) | appariements à deux voix + mono par direction, display 72–96px ls négatif, micro-caps +13 % |
| **Séparateurs** | cartes, rayons, glows | filet 1px exclusivement, rayons 0 |
| **Densité** | modules isolés dans de grands vides (rejeté) | index pleine largeur, tableaux réels, télémétrie permanente |
| **Preuve** | /proof existe mais en page | expression continue : colophon de une, registre d'engagement, vedette d'overlay, barre de gouvernance, sha256 sur chaque instrument |
| **Produit** | pages plateformes générales | les instruments M1–M5 lisent les artefacts réels dans la page, filtrables |
| **Docs** | pages PQC riches sans registre documentaire | 3 volets, TOC active, Copy spec, sources citées, ⌘K |
| **Navigation** | 8 entrées + topbar | header 3 contrôles au repos + overlay « The Chain » + footer-carte + /search dédiée |

## 4 — Verdict d'ensemble de l'évaluation

Les trois directions sont **originales, distinctes, et tenues** : chaque système est reconnaissable au premier rendu (le test du logo-swap est passé trois fois). Les défauts structurels trouvés par la boucle ont été corrigés à la racine (grille C, tables B, coupures C, contrastes 12/12). Ce qui subsiste est documenté et mineur. Les prototypes ne sont pas des maquettes : **36 pages navigables, EN/FR, sur données réelles vérifiées par sha256**.

La recommandation et la décision qui en découle : `91A-D-DECISION-GATE.md`.
