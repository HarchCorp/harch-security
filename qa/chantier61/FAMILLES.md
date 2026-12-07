# Chantier 61.2 — Familles fonctionnelles & décisions

Base : 309 occurrences, 148 couleurs distinctes (INVENTAIRE_HEX.md).
Règle fondateur : **pas de remplacement mécanique** — chaque famille
reçoit une décision motivée : `TOKEN` (vers un sémantique existant),
`ALIAS` (nouveau token dédié reprenant la valeur), ou `CONSERVÉ`
(volontairement brut, justifié).

## F1 — Masques de fondu (24 occ., #000000 + transparent)

Dégradés `mask-image` des rails, grilles, veils : le noir y est une
**valeur technique de masque** (alpha), pas une couleur d'interface —
insensible aux thèmes.
**Décision : CONSERVÉ.** Remplacer par un token serait trompeur (rien
à thématiser). Documenté ici.

## F2 — Verdicts & états métier du scanneur PQC (28 occ.)

`.scan-verdict--ok/--qv/--err`, `.scan-badge--*`, `.scan-host-qp--*`,
`.scan-report-out--*`, `.scan-badnote`, `.eco-st--ok`, `.sol-pill--olv`
— couleurs **sémantiques métier** : vert = OK, orange = vulnérable au
quantique, rouge = erreur, olive = OL Visions. Mesuré : lisibles dans
les deux thèmes par construction (fonds alpha 6-10 %).
**Décision : ALIAS — tokens dédiés `--scan-*`** (mêmes valeurs dark ;
en light, remap vers les sémantiques 58 : `--success/--warning/--danger`
+ leurs `-bg`). La **signification** métier est préservée, seule la
plomberie change.

## F3 — Translucidité sombre de la coquille (~120 occ.)

`rgba(12,12,12,α)` / `rgba(16,15,13,α)` / `#131211` / `#0e0d0b`… :
pill nav, header solide, mega, drawer, cartes translucides, text-shadows.
C'est la famille la plus grosse — ce sont des **surfaces-overlay à
alpha variable**, pas des couleurs nouvelles.
**Décision : ALIAS — 4 tokens `--veil-{1..4}`** (α .85/.72/.55/.40 sur
la base ink) + remplacement des hex proches par la base `var(--ink)`.
En light, la base ink devient papier : les voiles deviennent clairs
automatiquement. Les α individuels restent écrits en clair (ils sont
des choix de profondeur par composant).

## F4 — Hairlines ivoire translucides (~55 occ.)

`rgba(238,233,229,α)` α ∈ {.03…40} : bordures sur sombre, dégradés du
header, séparateurs.
**Décision : ALIAS — base `--ivory` (= --txt-d)** : chaque usage devient
`rgba(var(--ivory-rgb),α)`… non supporté partout proprement — à la
place : tokens `--line-glow-{1..4}` pour les 4 α dominants
(.07/.09/.14/.16), les α rares restent littéraux sur `var(--ink-1)` en
notation rgb() moderne (`rgb(243 241 236 / .13)`), thémable via
`--ink-1-rgb`.

## F5 — Couleurs de marque des boutons (12 occ.)

`#fcff55cc`, `#fdff77`, `#c8ff4d` (acid hover/glow), `#2a2620`
(accent-hi), `#171512`/`#e8e5de` (cellules boutons).
**Décision : TOKEN — `--acid-hi`, `--accent-hi`, `--cell-dark`,
`--cell-light`** (déjà en partie faits au 59) ; l'acid reste une
**couleur de marque** indépendante des thèmes (CONSERVÉ pour la teinte
elle-même, token pour le nom).

## F6 — Écosystème Aurora & scène (~12 occ.)

`rgba(113,134,93,α)` olive, `rgba(216,184,120,α)` safran, `rgba(122,
129,133,α)` : champ aurora, glows data-scene. Valeurs **esthétiques
propres à la visualisation**.
**Décision : CONSERVÉ** (visualisation identitaire), sauf si un
équivalent token existe déjà (`--acc-rgb` pour les glows). En light,
l'aurora est atténuée globalement (60 : `opacity:.5`).

## F7 — Papier/ivoire pleins (~15 occ.)

`#eee9e5`, `#f3f1ec`, `#c9c6bf`, `#dbd6c9`, `#a2957f`, `#d8b878`… hors
blocs tokens : restes v23 (flèches SVG encodées, hover states, vision).
**Décision : TOKEN — remplacer par `var(--paper)`, `var(--ink-1)`,
`var(--txt-d-2)`, `var(--sand)`, `var(--taupe-deep)`, `var(--warning)`**
selon la valeur exacte (17 couleurs ont déjà leur token de même
valeur). Les SVG en data-URI (flèches blanches/noires) : **CONSERVÉ**
(le stroke est figé dans l'URL ; le 59 a vérifié leurs cellules).

## F8 — Divers ponctuels (~10 occ.)

`#5a554c` (kicker widget blog), `#e9e1c2` (caps hero), `#211f1b`,
`#1a1917`, `#3c3830` (surfaces uniques v23), `#fee2e2`/`#991b1b`/
`#dcfce7`/`#166534` (états host scanneur → F2), `#e5484d` (dot rouge
footer), `rgba(221,20,19,.6)` (erreur formulaire).
**Décision : F2 pour les états ; TOKEN pour les surfaces uniques
(→ `--surface-2/3` si valeur proche) ; CONSERVÉ pour `#e5484d` (rouge
signal social, remplacé par `--danger`) ; l'erreur formulaire →
`--danger`.**

## Récapitulatif

| Famille | Occ. | Décision |
|---|---|---|
| F1 masques | 24 | CONSERVÉ (technique) |
| F2 verdicts scanneur | 28 | ALIAS tokens `--scan-*` |
| F3 voiles sombres | ~120 | ALIAS base `--ink` + `--veil-*` |
| F4 hairlines ivoire | ~55 | ALIAS `--line-glow-*` / rgb moderne |
| F5 marque boutons | 12 | TOKEN + acid CONSERVÉ |
| F6 aurora/scène | ~12 | CONSERVÉ (visualisation) |
| F7 papier/ivoire pleins | ~15 | TOKEN (vers existants) |
| F8 divers | ~10 | MIXTE selon la ligne |

Migration dans cet ordre : F7+F8 (remplacements sûrs) → F2 (tokens
métier + light) → F3/F4 (voiles, la plus délicate) → F5. Chaque
famille est validée par diff pixel dark + garde anti-hybride avant de
passer à la suivante.
