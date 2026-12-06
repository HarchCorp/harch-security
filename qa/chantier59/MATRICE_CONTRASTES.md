# Chantier 59.7 — Matrice de contraste des combinaisons réelles

**Réponse au point de vigilance du fondateur** : cette matrice n'est pas une sélection — chaque ligne est une combinaison réellement rendue par le navigateur sur les pages du site, computed styles à l'appui.

Contextes :
- **public + dark** : la seule combinaison en production (aucune page publique ne pose data-theme) — tout doit passer ;
- **style guide + dark/light** : le véhicule de validation des deux thèmes (sa coquille migre avec les composants) — tout doit passer ;
- **public + light** : NON supportée à ce stade, cause racine mesurée et documentée (coquille non migrée) — ce n'est pas un échec de composant.

| Contexte | Thème | Page | Combinaison | Ratio | Seuil | Résultat | Détail |
|---|---|---|---|---|---|---|---|
| public | dark | en | .btn-primary · texte | **16.45:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[243, 241, 236] |
| public | dark | en | .btn-dark · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en | .btn-outline · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en | .card h3 · texte | **15.09:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[29, 28, 26] |
| public | dark | en | .card p · texte | **9.98:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[29, 28, 26] |
| public | dark | en | .card-more · texte | **5.01:1** | 4.5:1 | PASS | fg=[143, 139, 130] bg=[29, 28, 26] |
| public | dark | en | .badge · texte | **15.09:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[29, 28, 26] |
| public | dark | en | .btn-primary · flèche (non-texte) | **16.45:1** | 3.0:1 | PASS | glyphe=[243, 241, 236] cellule=[20, 19, 17] |
| public | dark | en | .btn-dark · flèche (non-texte) | **14.13:1** | 3.0:1 | PASS | glyphe=[238, 233, 229] cellule=[29, 28, 26] |
| public | dark | en | .btn-outline · flèche (non-texte) | **15.09:1** | 3.0:1 | PASS | glyphe=[243, 241, 236] cellule=[29, 28, 26] |
| public | dark | en | .card-ico · glyphe (non-texte) | **15.09:1** | 3.0:1 | PASS | fg=[243, 241, 236] bg=[29, 28, 26] |
| public | dark | en | .card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[29, 28, 26] page=[29, 28, 26] |
| public | dark | en | .term-card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[29, 28, 26] page=[29, 28, 26] |
| public | dark | en/services | .btn-primary · texte | **19.56:1** | 4.5:1 | PASS | fg=[12, 12, 12] bg=[255, 255, 255] |
| public | dark | en/services | .btn-dark · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en/services | .btn-outline · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en/services | .card h3 · texte | **15.09:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[29, 28, 26] |
| public | dark | en/services | .card p · texte | **9.98:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[29, 28, 26] |
| public | dark | en/services | .card-more · texte | **5.01:1** | 4.5:1 | PASS | fg=[143, 139, 130] bg=[29, 28, 26] |
| public | dark | en/services | .badge · texte | — | 4.5:1 | n/a | absent de la page |
| public | dark | en/services | .btn-primary · flèche (non-texte) | **19.56:1** | 3.0:1 | PASS | glyphe=[255, 255, 255] cellule=[12, 12, 12] |
| public | dark | en/services | .btn-dark · flèche (non-texte) | **14.13:1** | 3.0:1 | PASS | glyphe=[238, 233, 229] cellule=[29, 28, 26] |
| public | dark | en/services | .btn-outline · flèche (non-texte) | **15.09:1** | 3.0:1 | PASS | glyphe=[243, 241, 236] cellule=[29, 28, 26] |
| public | dark | en/services | .card-ico · glyphe (non-texte) | **15.09:1** | 3.0:1 | PASS | fg=[243, 241, 236] bg=[29, 28, 26] |
| public | dark | en/services | .card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[29, 28, 26] page=[29, 28, 26] |
| public | dark | en/services | .term-card · surface (info, décorative) | — | — | n/a | absent |
| styleguide | dark | en/design-system | .btn-primary · texte | **16.45:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[243, 241, 236] |
| styleguide | dark | en/design-system | .btn-dark · texte | **16.45:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[243, 241, 236] |
| styleguide | dark | en/design-system | .btn-outline · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| styleguide | dark | en/design-system | .card h3 · texte | **15.09:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[29, 28, 26] |
| styleguide | dark | en/design-system | .card p · texte | **5.01:1** | 4.5:1 | PASS | fg=[143, 139, 130] bg=[29, 28, 26] |
| styleguide | dark | en/design-system | .card-more · texte | **9.98:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[29, 28, 26] |
| styleguide | dark | en/design-system | .badge · texte | **5.89:1** | 4.5:1 | PASS | fg=[70, 167, 88] bg=[16, 26, 16] |
| styleguide | dark | en/design-system | .card-ico · glyphe (non-texte) | **5.01:1** | 3.0:1 | PASS | fg=[143, 139, 130] bg=[29, 28, 26] |
| styleguide | dark | en/design-system | .card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[29, 28, 26] page=[29, 28, 26] |
| styleguide | dark | en/design-system | .term-card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[29, 28, 26] page=[29, 28, 26] |
| styleguide | light | en/design-system | .btn-primary · texte | **18.10:1** | 4.5:1 | PASS | fg=[253, 252, 249] bg=[20, 19, 17] |
| styleguide | light | en/design-system | .btn-dark · texte | **18.10:1** | 4.5:1 | PASS | fg=[253, 252, 249] bg=[20, 19, 17] |
| styleguide | light | en/design-system | .btn-outline · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| styleguide | light | en/design-system | .card h3 · texte | **18.10:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[253, 252, 249] |
| styleguide | light | en/design-system | .card p · texte | **5.56:1** | 4.5:1 | PASS | fg=[107, 102, 92] bg=[253, 252, 249] |
| styleguide | light | en/design-system | .card-more · texte | **11.06:1** | 4.5:1 | PASS | fg=[61, 58, 51] bg=[253, 252, 249] |
| styleguide | light | en/design-system | .badge · texte | **5.49:1** | 4.5:1 | PASS | fg=[39, 107, 58] bg=[230, 239, 230] |
| styleguide | light | en/design-system | .card-ico · glyphe (non-texte) | **5.56:1** | 3.0:1 | PASS | fg=[107, 102, 92] bg=[253, 252, 249] |
| styleguide | light | en/design-system | .card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[253, 252, 249] page=[253, 252, 249] |
| styleguide | light | en/design-system | .term-card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[253, 252, 249] page=[253, 252, 249] |
| public | light | home | COMBINAISON NON SUPPORTÉE — cause racine | — | — | DOC | body (coquille non migrée, primitives) = rgb(12, 12, 12) ; les composants migrés rendent leurs valeurs light SUR ce fond sombre → contrastes cassés. Valide après migration de la coquille (chantier 60). |

**37/37 combinaisons mesurées PASS. 0 échecs.** Les lignes INFO (surfaces décoratives) et DOC (combinaison non supportée, documentée) ne comptent pas.
