# Chantier 59.6 — Interactions et états réels

Computed styles des vrais composants publics (home, services), deux thèmes, états repos/hover/focus. Navigateur Chromium headless, transitions laissées terminer.

| Test | Résultat | Détail |
|---|---|---|
| [dark] btn-primary repos | PASS | bg=rgb(243, 241, 236) color=rgb(20, 19, 17) |
| [dark] btn-dark repos | PASS | bg=rgb(12, 12, 12) |
| [dark] btn-outline repos | PASS | color=rgb(243, 241, 236) |
| [dark] btn-primary hover change le fond | PASS | rgb(243, 241, 236) → rgb(255, 255, 255) |
| [dark] btn-outline focus-visible anneau | PASS | outline=2px rgba(233, 228, 219, 0.9) |
| [dark] .card hover change le fond | PASS | rgb(29, 28, 26) → rgb(38, 35, 30) |
| [dark] card-link focus révèle card-more | PASS | opacity=1 |
| [light] btn-primary repos | PASS | bg=rgb(30, 28, 26) color=rgb(243, 242, 239) |
| [light] btn-dark repos | PASS | bg=rgb(12, 12, 12) |
| [light] btn-outline repos | PASS | color=rgb(20, 19, 17) |
| [light] btn-primary hover change le fond | PASS | rgb(21, 20, 18) → rgb(42, 38, 32) |
| [light] btn-outline focus-visible anneau | PASS | outline=2px rgba(20, 19, 17, 0.85) |
| [light] .card hover change le fond | PASS | rgb(253, 252, 249) → rgb(244, 241, 234) |
| [light] card-link focus révèle card-more | PASS | opacity=1 |

**14/14 PASS.**
