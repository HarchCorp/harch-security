# Brief de transition — Chantier 69

**Objet : appliquer la direction 68 au shell réel du site (header, navigation, footer, mobile), sans encore restructurer le contenu des pages.**

## Contexte

Le chantier 68 a défini et prouvé la direction artistique (spécification `qa/chantier68/DIRECTION-68.md`, quatre maquettes, notation VLM 6,8/10 vs 6,4 pour le site actuel, critères d'acceptation mesurables). Le chantier 69 est la première vague d'implémentation : le shell, commun à toutes les pages, pour que chaque vague suivante hérite automatiquement de la structure.

## Périmètre du 69

1. **Header** : 5 entrées dans l'ordre `Post-Quantum · Products · Solutions · Services · Resources` — ceci résout le bloquant **B2** (pages /services orphelines). Sélecteur de langue visible (encadré hairline, cf. maquettes), pas seulement un lien texte gris.
2. **Mega-menu Post-Quantum** : première carte = outil gratuit (Free TLS scan, CTA acid), puis 3 colonnes hiérarchisées ≤ 4 liens chacune, lien « tout voir » en pied.
3. **Mega-menus Products / Solutions** : une seule profondeur, max 6 + 1 liens, en-tête descriptive d'une ligne.
4. **Burger mobile** : panneau plein écran, listes à un seul niveau, **barre d'action basse fixe** (Scan gratuit | Contact, ou Free scan | Contact selon la langue) — implémentée en CSS sticky/fixed, cachée au-delà de 800 px.
5. **Footer** : 4 colonnes régulières + bande signature (kicker hash du site).
6. **Échelle typographique** (`§1.1` de la spec) appliquée aux styles du shell uniquement (nav, liens, boutons header, footer) — le bloquant **B1** sera résolu page par page dans les vagues suivantes, mais le shell ne doit introduire aucune taille hors table.
7. **Contrôle B4 dès le 69** : toute image modifiée ou ajoutée dans le shell porte un alt descriptif non vide (l'audit imgNoAlt tourne à chaque vague).

## Hors périmètre du 69 (interdit)

- Restructuration du contenu des pages (hero, sections, templates) : vagues 70+.
- Thème clair (le site reste sombre par défaut ; la déclinaison claire des maquettes est une référence pour plus tard).
- Signature C au-delà du kicker hash du footer (la trame hero et les dividers viendront avec les templates).

## Critères d'acceptation du 69 (bloquants pour la vague)

| Critère | Seuil | Vérification |
|---|---|---|
| B2 résolu : Services dans la nav | 25/25 EN + 25/25 FR en 1 clic | `scripts/verifie_nav_68.py` (à écrire : graphe liens header vs pages) |
| 1 CTA acid par écran (shell) | ≤ 1 bouton acid visible au fold, toutes pages | audit computed styles |
| Tailles du shell dans la table §1.1 | 100 % | `scripts/verifie_direction_68.py` (à écrire) |
| Barre d'action mobile présente | visible 390 px, 0 lien footer couvert, 0 scroll horizontal | Playwright mobile 390 |
| Parité EN/FR du shell | mêmes entrées, mêmes libellés traduits | capture comparative |
| Aucune régression production | build identique hors shell, diff limité aux fichiers du shell | git diff + build |

## Livrables du 68 à consulter avant de commencer

- `qa/chantier68/DIRECTION-68.md` — spécification contraignante (§4 navigation, §5 mobile, §1 typographie).
- `qa/chantier68/maquettes/home.html` — header/nav/footer/barre mobile à répliquer.
- `qa/chantier68/maquettes/composants.html` — boutons, badges, états de champs, spécimen.
- `qa/chantier67/anomalies.json` → `chantier_68.bloquants_critere_acceptation` — les 4 bloquants, leurs seuils, leurs scripts.
- Captures de référence : `qa/chantier68/captures/` (desktop 1440, mobile 390, dark + home light).

## Ordre de travail suggéré

1. Écrire `scripts/verifie_nav_68.py` et `scripts/verifie_direction_68.py` (dérivés de `dom_audit_67.py`) **avant** de toucher au code : les critères doivent être mesurables dès la première PR.
2. Capturer l'état avant (header/nav actuels) pour le diff visuel.
3. Implémenter le shell desktop, puis le shell mobile, puis les mega-menus.
4. Rejouer les audits B1/B2/B4 + captures + une passe VLM sur 3 pages représentatives.
5. Mettre à jour `anomalies.json` (statut B2 → « vérifié », preuve = sortie du script) et `STATE.md`.
