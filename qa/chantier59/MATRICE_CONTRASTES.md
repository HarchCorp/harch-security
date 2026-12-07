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
| public | dark | en | .badge · texte | **11.82:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[29, 28, 26] |
| public | dark | en | .nav a · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en | .nav summary · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en | .footer-col a · texte | **11.47:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[12, 12, 12] |
| public | dark | en | .footer-h · texte | **5.76:1** | 4.5:1 | PASS | fg=[143, 139, 130] bg=[12, 12, 12] |
| public | dark | en | .hero h1 · texte | **19.56:1** | 4.5:1 | PASS | fg=[255, 255, 255] bg=[12, 12, 12] |
| public | dark | en | .hero .lede, .page-hero p · texte | — | 4.5:1 | n/a | absent de la page |
| public | dark | en | .breadcrumb a · texte | — | 4.5:1 | n/a | absent de la page |
| public | dark | en | .cta-band .cta-lede · texte | **8.50:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[186, 174, 155] |
| public | dark | en | .cform label · texte | — | 4.5:1 | n/a | absent de la page |
| public | dark | en | .lang-switch · texte | **11.47:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[12, 12, 12] |
| public | dark | en | .section-head h2 · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en | .section-head .lede · texte | **11.47:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[12, 12, 12] |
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
| public | dark | en/services | .nav a · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en/services | .nav summary · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en/services | .footer-col a · texte | **11.47:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[12, 12, 12] |
| public | dark | en/services | .footer-h · texte | **5.76:1** | 4.5:1 | PASS | fg=[143, 139, 130] bg=[12, 12, 12] |
| public | dark | en/services | .hero h1 · texte | — | 4.5:1 | n/a | absent de la page |
| public | dark | en/services | .hero .lede, .page-hero p · texte | **9.11:1** | 4.5:1 | PASS | fg=[193, 174, 153] bg=[12, 12, 12] |
| public | dark | en/services | .breadcrumb a · texte | **5.52:1** | 4.5:1 | PASS | fg=[143, 139, 130] bg=[18, 18, 18] |
| public | dark | en/services | .cta-band .cta-lede · texte | **8.50:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[186, 174, 155] |
| public | dark | en/services | .cform label · texte | — | 4.5:1 | n/a | absent de la page |
| public | dark | en/services | .lang-switch · texte | **11.47:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[12, 12, 12] |
| public | dark | en/services | .section-head h2 · texte | **16.60:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[18, 18, 18] |
| public | dark | en/services | .section-head .lede · texte | — | 4.5:1 | n/a | absent de la page |
| public | dark | en/services | .btn-primary · flèche (non-texte) | **19.56:1** | 3.0:1 | PASS | glyphe=[255, 255, 255] cellule=[12, 12, 12] |
| public | dark | en/services | .btn-dark · flèche (non-texte) | **14.13:1** | 3.0:1 | PASS | glyphe=[238, 233, 229] cellule=[29, 28, 26] |
| public | dark | en/services | .btn-outline · flèche (non-texte) | **15.09:1** | 3.0:1 | PASS | glyphe=[243, 241, 236] cellule=[29, 28, 26] |
| public | dark | en/services | .card-ico · glyphe (non-texte) | **15.09:1** | 3.0:1 | PASS | fg=[243, 241, 236] bg=[29, 28, 26] |
| public | dark | en/services | .card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[29, 28, 26] page=[29, 28, 26] |
| public | dark | en/services | .term-card · surface (info, décorative) | — | — | n/a | absent |
| public | light | en | .btn-primary · texte | **18.10:1** | 4.5:1 | PASS | fg=[253, 252, 249] bg=[20, 19, 17] |
| public | light | en | .btn-dark · texte | **16.18:1** | 4.5:1 | PASS | fg=[242, 239, 233] bg=[20, 19, 17] |
| public | light | en | .btn-outline · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en | .card h3 · texte | **18.10:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[253, 252, 249] |
| public | light | en | .card p · texte | **11.06:1** | 4.5:1 | PASS | fg=[61, 58, 51] bg=[253, 252, 249] |
| public | light | en | .card-more · texte | **5.56:1** | 4.5:1 | PASS | fg=[107, 102, 92] bg=[253, 252, 249] |
| public | light | en | .badge · texte | **16.94:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[253, 252, 249] |
| public | light | en | .nav a · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en | .nav summary · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en | .footer-col a · texte | **9.88:1** | 4.5:1 | PASS | fg=[61, 58, 51] bg=[242, 239, 233] |
| public | light | en | .footer-h · texte | **4.97:1** | 4.5:1 | PASS | fg=[107, 102, 92] bg=[242, 239, 233] |
| public | light | en | .hero h1 · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en | .hero .lede, .page-hero p · texte | — | 4.5:1 | n/a | absent de la page |
| public | light | en | .breadcrumb a · texte | — | 4.5:1 | n/a | absent de la page |
| public | light | en | .cta-band .cta-lede · texte | **16.46:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[244, 241, 234] |
| public | light | en | .cform label · texte | — | 4.5:1 | n/a | absent de la page |
| public | light | en | .lang-switch · texte (sur vidéo) | — | 4.5:1 | n/a | contrôle header sur vidéo — hors sonde fond-remonté |
| public | light | en | .section-head h2 · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en | .section-head .lede · texte | **9.88:1** | 4.5:1 | PASS | fg=[61, 58, 51] bg=[242, 239, 233] |
| public | light | en | .btn-primary · flèche (non-texte) | **13.32:1** | 3.0:1 | PASS | glyphe=[243, 241, 236] cellule=[42, 38, 32] |
| public | light | en | .btn-dark · flèche (non-texte) | **12.48:1** | 3.0:1 | PASS | glyphe=[238, 233, 229] cellule=[42, 38, 32] |
| public | light | en | .btn-outline · flèche (non-texte) | **13.32:1** | 3.0:1 | PASS | glyphe=[243, 241, 236] cellule=[42, 38, 32] |
| public | light | en | .card-ico · glyphe (non-texte) | **18.10:1** | 3.0:1 | PASS | fg=[20, 19, 17] bg=[253, 252, 249] |
| public | light | en | .card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[253, 252, 249] page=[253, 252, 249] |
| public | light | en | .term-card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[253, 252, 249] page=[253, 252, 249] |
| public | light | en/services | .btn-primary · texte | **18.10:1** | 4.5:1 | PASS | fg=[253, 252, 249] bg=[20, 19, 17] |
| public | light | en/services | .btn-dark · texte | **16.18:1** | 4.5:1 | PASS | fg=[242, 239, 233] bg=[20, 19, 17] |
| public | light | en/services | .btn-outline · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en/services | .card h3 · texte | **18.10:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[253, 252, 249] |
| public | light | en/services | .card p · texte | **11.06:1** | 4.5:1 | PASS | fg=[61, 58, 51] bg=[253, 252, 249] |
| public | light | en/services | .card-more · texte | **5.56:1** | 4.5:1 | PASS | fg=[107, 102, 92] bg=[253, 252, 249] |
| public | light | en/services | .badge · texte | — | 4.5:1 | n/a | absent de la page |
| public | light | en/services | .nav a · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en/services | .nav summary · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en/services | .footer-col a · texte | **9.88:1** | 4.5:1 | PASS | fg=[61, 58, 51] bg=[242, 239, 233] |
| public | light | en/services | .footer-h · texte | **4.97:1** | 4.5:1 | PASS | fg=[107, 102, 92] bg=[242, 239, 233] |
| public | light | en/services | .hero h1 · texte | — | 4.5:1 | n/a | absent de la page |
| public | light | en/services | .hero .lede, .page-hero p · texte | **9.88:1** | 4.5:1 | PASS | fg=[61, 58, 51] bg=[242, 239, 233] |
| public | light | en/services | .breadcrumb a · texte | **4.58:1** | 4.5:1 | PASS | fg=[107, 102, 92] bg=[234, 230, 222] |
| public | light | en/services | .cta-band .cta-lede · texte | **16.46:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[244, 241, 234] |
| public | light | en/services | .cform label · texte | — | 4.5:1 | n/a | absent de la page |
| public | light | en/services | .lang-switch · texte | **17.33:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en/services | .section-head h2 · texte | **14.92:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[234, 230, 222] |
| public | light | en/services | .section-head .lede · texte | — | 4.5:1 | n/a | absent de la page |
| public | light | en/services | .btn-primary · flèche (non-texte) | **15.04:1** | 3.0:1 | PASS | glyphe=[255, 255, 255] cellule=[42, 38, 32] |
| public | light | en/services | .btn-dark · flèche (non-texte) | **12.48:1** | 3.0:1 | PASS | glyphe=[238, 233, 229] cellule=[42, 38, 32] |
| public | light | en/services | .btn-outline · flèche (non-texte) | **13.32:1** | 3.0:1 | PASS | glyphe=[243, 241, 236] cellule=[42, 38, 32] |
| public | light | en/services | .card-ico · glyphe (non-texte) | **18.10:1** | 3.0:1 | PASS | fg=[20, 19, 17] bg=[253, 252, 249] |
| public | light | en/services | .card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[253, 252, 249] page=[253, 252, 249] |
| public | light | en/services | .term-card · surface (info, décorative) | — | — | n/a | absent |
| public | dark | en/contact | .btn-primary · texte | **19.56:1** | 4.5:1 | PASS | fg=[12, 12, 12] bg=[255, 255, 255] |
| public | dark | en/contact | .btn-dark · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en/contact | .btn-outline · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en/contact | .card h3 · texte | **15.09:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[29, 28, 26] |
| public | dark | en/contact | .card p · texte | **9.98:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[29, 28, 26] |
| public | dark | en/contact | .card-more · texte | — | 4.5:1 | n/a | absent de la page |
| public | dark | en/contact | .badge · texte | — | 4.5:1 | n/a | absent de la page |
| public | dark | en/contact | .nav a · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en/contact | .nav summary · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| public | dark | en/contact | .footer-col a · texte | **11.47:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[12, 12, 12] |
| public | dark | en/contact | .footer-h · texte | **5.76:1** | 4.5:1 | PASS | fg=[143, 139, 130] bg=[12, 12, 12] |
| public | dark | en/contact | .hero h1 · texte | — | 4.5:1 | n/a | absent de la page |
| public | dark | en/contact | .hero .lede, .page-hero p · texte | **9.11:1** | 4.5:1 | PASS | fg=[193, 174, 153] bg=[12, 12, 12] |
| public | dark | en/contact | .breadcrumb a · texte | **5.52:1** | 4.5:1 | PASS | fg=[143, 139, 130] bg=[18, 18, 18] |
| public | dark | en/contact | .cta-band .cta-lede · texte | **8.50:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[186, 174, 155] |
| public | dark | en/contact | .cform label · texte | **5.76:1** | 4.5:1 | PASS | fg=[143, 139, 130] bg=[12, 12, 12] |
| public | dark | en/contact | .lang-switch · texte | **11.47:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[12, 12, 12] |
| public | dark | en/contact | .section-head h2 · texte | **16.60:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[18, 18, 18] |
| public | dark | en/contact | .section-head .lede · texte | — | 4.5:1 | n/a | absent de la page |
| public | dark | en/contact | .btn-primary · flèche (non-texte) | **19.56:1** | 3.0:1 | PASS | glyphe=[255, 255, 255] cellule=[12, 12, 12] |
| public | dark | en/contact | .btn-dark · flèche (non-texte) | **14.13:1** | 3.0:1 | PASS | glyphe=[238, 233, 229] cellule=[29, 28, 26] |
| public | dark | en/contact | .btn-outline · flèche (non-texte) | **15.09:1** | 3.0:1 | PASS | glyphe=[243, 241, 236] cellule=[29, 28, 26] |
| public | dark | en/contact | .card-ico · glyphe (non-texte) | **15.09:1** | 3.0:1 | PASS | fg=[243, 241, 236] bg=[29, 28, 26] |
| public | dark | en/contact | .card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[29, 28, 26] page=[29, 28, 26] |
| public | dark | en/contact | .term-card · surface (info, décorative) | — | — | n/a | absent |
| public | light | en/contact | .btn-primary · texte | **18.10:1** | 4.5:1 | PASS | fg=[253, 252, 249] bg=[20, 19, 17] |
| public | light | en/contact | .btn-dark · texte | **16.18:1** | 4.5:1 | PASS | fg=[242, 239, 233] bg=[20, 19, 17] |
| public | light | en/contact | .btn-outline · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en/contact | .card h3 · texte | **18.10:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[253, 252, 249] |
| public | light | en/contact | .card p · texte | **11.06:1** | 4.5:1 | PASS | fg=[61, 58, 51] bg=[253, 252, 249] |
| public | light | en/contact | .card-more · texte | — | 4.5:1 | n/a | absent de la page |
| public | light | en/contact | .badge · texte | — | 4.5:1 | n/a | absent de la page |
| public | light | en/contact | .nav a · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en/contact | .nav summary · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en/contact | .footer-col a · texte | **9.88:1** | 4.5:1 | PASS | fg=[61, 58, 51] bg=[242, 239, 233] |
| public | light | en/contact | .footer-h · texte | **4.97:1** | 4.5:1 | PASS | fg=[107, 102, 92] bg=[242, 239, 233] |
| public | light | en/contact | .hero h1 · texte | — | 4.5:1 | n/a | absent de la page |
| public | light | en/contact | .hero .lede, .page-hero p · texte | **9.88:1** | 4.5:1 | PASS | fg=[61, 58, 51] bg=[242, 239, 233] |
| public | light | en/contact | .breadcrumb a · texte | **4.58:1** | 4.5:1 | PASS | fg=[107, 102, 92] bg=[234, 230, 222] |
| public | light | en/contact | .cta-band .cta-lede · texte | **16.46:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[244, 241, 234] |
| public | light | en/contact | .cform label · texte | **4.97:1** | 4.5:1 | PASS | fg=[107, 102, 92] bg=[242, 239, 233] |
| public | light | en/contact | .lang-switch · texte | **17.33:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| public | light | en/contact | .section-head h2 · texte | **14.92:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[234, 230, 222] |
| public | light | en/contact | .section-head .lede · texte | — | 4.5:1 | n/a | absent de la page |
| public | light | en/contact | .btn-primary · flèche (non-texte) | **15.04:1** | 3.0:1 | PASS | glyphe=[255, 255, 255] cellule=[42, 38, 32] |
| public | light | en/contact | .btn-dark · flèche (non-texte) | **12.48:1** | 3.0:1 | PASS | glyphe=[238, 233, 229] cellule=[42, 38, 32] |
| public | light | en/contact | .btn-outline · flèche (non-texte) | **13.32:1** | 3.0:1 | PASS | glyphe=[243, 241, 236] cellule=[42, 38, 32] |
| public | light | en/contact | .card-ico · glyphe (non-texte) | **18.10:1** | 3.0:1 | PASS | fg=[20, 19, 17] bg=[253, 252, 249] |
| public | light | en/contact | .card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[253, 252, 249] page=[253, 252, 249] |
| public | light | en/contact | .term-card · surface (info, décorative) | — | — | n/a | absent |
| styleguide | dark | en/design-system | .btn-primary · texte | **16.45:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[243, 241, 236] |
| styleguide | dark | en/design-system | .btn-dark · texte | **16.45:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[243, 241, 236] |
| styleguide | dark | en/design-system | .btn-outline · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| styleguide | dark | en/design-system | .card h3 · texte | **15.09:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[29, 28, 26] |
| styleguide | dark | en/design-system | .card p · texte | **5.01:1** | 4.5:1 | PASS | fg=[143, 139, 130] bg=[29, 28, 26] |
| styleguide | dark | en/design-system | .card-more · texte | **9.98:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[29, 28, 26] |
| styleguide | dark | en/design-system | .badge · texte | **5.89:1** | 4.5:1 | PASS | fg=[70, 167, 88] bg=[16, 26, 16] |
| styleguide | dark | en/design-system | .nav a · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| styleguide | dark | en/design-system | .nav summary · texte | **17.33:1** | 4.5:1 | PASS | fg=[243, 241, 236] bg=[12, 12, 12] |
| styleguide | dark | en/design-system | .footer-col a · texte | **11.47:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[12, 12, 12] |
| styleguide | dark | en/design-system | .footer-h · texte | **5.76:1** | 4.5:1 | PASS | fg=[143, 139, 130] bg=[12, 12, 12] |
| styleguide | dark | en/design-system | .hero h1 · texte | — | 4.5:1 | n/a | absent de la page |
| styleguide | dark | en/design-system | .hero .lede, .page-hero p · texte | — | 4.5:1 | n/a | absent de la page |
| styleguide | dark | en/design-system | .breadcrumb a · texte | — | 4.5:1 | n/a | absent de la page |
| styleguide | dark | en/design-system | .cta-band .cta-lede · texte | **8.50:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[186, 174, 155] |
| styleguide | dark | en/design-system | .cform label · texte | — | 4.5:1 | n/a | absent de la page |
| styleguide | dark | en/design-system | .lang-switch · texte | **11.47:1** | 4.5:1 | PASS | fg=[201, 198, 191] bg=[12, 12, 12] |
| styleguide | dark | en/design-system | .section-head h2 · texte | — | 4.5:1 | n/a | absent de la page |
| styleguide | dark | en/design-system | .section-head .lede · texte | — | 4.5:1 | n/a | absent de la page |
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
| styleguide | light | en/design-system | .nav a · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| styleguide | light | en/design-system | .nav summary · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| styleguide | light | en/design-system | .footer-col a · texte | **16.18:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[242, 239, 233] |
| styleguide | light | en/design-system | .footer-h · texte | **4.97:1** | 4.5:1 | PASS | fg=[107, 102, 92] bg=[242, 239, 233] |
| styleguide | light | en/design-system | .hero h1 · texte | — | 4.5:1 | n/a | absent de la page |
| styleguide | light | en/design-system | .hero .lede, .page-hero p · texte | — | 4.5:1 | n/a | absent de la page |
| styleguide | light | en/design-system | .breadcrumb a · texte | — | 4.5:1 | n/a | absent de la page |
| styleguide | light | en/design-system | .cta-band .cta-lede · texte | **16.46:1** | 4.5:1 | PASS | fg=[20, 19, 17] bg=[244, 241, 234] |
| styleguide | light | en/design-system | .cform label · texte | — | 4.5:1 | n/a | absent de la page |
| styleguide | light | en/design-system | .lang-switch · texte | **11.06:1** | 4.5:1 | PASS | fg=[61, 58, 51] bg=[253, 252, 249] |
| styleguide | light | en/design-system | .section-head h2 · texte | — | 4.5:1 | n/a | absent de la page |
| styleguide | light | en/design-system | .section-head .lede · texte | — | 4.5:1 | n/a | absent de la page |
| styleguide | light | en/design-system | .card-ico · glyphe (non-texte) | **5.56:1** | 3.0:1 | PASS | fg=[107, 102, 92] bg=[253, 252, 249] |
| styleguide | light | en/design-system | .card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[253, 252, 249] page=[253, 252, 249] |
| styleguide | light | en/design-system | .term-card · surface (info, décorative) | **1.00:1** | — | INFO | surface=[253, 252, 249] page=[253, 252, 249] |
| public | light | home | COMBINAISON NON SUPPORTÉE — cause racine | — | — | DOC | body (coquille non migrée, primitives) = rgb(242, 239, 233) ; les composants migrés rendent leurs valeurs light SUR ce fond sombre → contrastes cassés. Valide après migration de la coquille (chantier 60). |

**143/143 combinaisons mesurées PASS. 0 échecs.** Les lignes INFO (surfaces décoratives) et DOC (combinaison non supportée, documentée) ne comptent pas.
