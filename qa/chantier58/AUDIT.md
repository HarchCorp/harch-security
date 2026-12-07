# Chantier 58.1 — Audit du CSS existant (main.css)

**Fichier** : `site/src/harch/assets/css/main.css` — 201.0 Kio, 3215 lignes, analysé le 2026-12-06.

## 1. Tokens existants (custom properties)

### `:root` (37)

| Variable | Valeur (1ʳᵉ définition, l.) |
|---|---|
| `--acc-rgb` | 233,228,219 (l.19) |
| `--accent` | #f3f1ec (l.18) |
| `--accent-hi` | #ffffff (l.18) |
| `--accent-ink` | #141311 (l.18) |
| `--acid` | #fcff55 (l.12) |
| `--band` | #1d1c1a (l.7) |
| `--band-2` | #26231e (l.7) |
| `--barkhan` | #c1ae99 (l.9) |
| `--container` | 82rem (l.25) |
| `--error` | #dd1413 (l.10) |
| `--gibson` | #655c54 (l.10) |
| `--gobi` | #7a8185 (l.10) |
| `--gutter` | .9375rem (l.25) |
| `--hairline` | #2b2925 (l.15) |
| `--hairline-l` | #d8d1c4 (l.15) |
| `--header-h` | 3.9rem (l.26) |
| `--ink` | #0c0c0c (l.7) |
| `--ink-2` | #121212 (l.7) |
| `--karakum` | #eff0d9 (l.9) |
| `--margin` | 1.875rem (l.25) |
| `--mono` | 'IBM Plex Mono',ui-monospace,monospace (l.21) |
| `--olive` | #71865d (l.9) |
| `--paper` | #eee9e5 (l.8) |
| `--paper-2` | #e4ded4 (l.8) |
| `--r-md` | 8px (l.23) |
| `--r-sm` | 4px (l.23) |
| `--sahara` | #8a827b (l.9) |
| `--sand` | #dbd6c9 (l.8) |
| `--sans` | 'Figtree',system-ui,sans-serif (l.21) |
| `--taupe` | #baae9b (l.8) |
| `--taupe-deep` | #a2957f (l.8) |
| `--txt-d` | #f3f1ec (l.13) |
| `--txt-d-2` | #c9c6bf (l.13) |
| `--txt-d-3` | #8f8b82 (l.13) |
| `--txt-l` | #141311 (l.14) |
| `--txt-l-2` | #46423c (l.14) |
| `--white` | #fff (l.16) |

**Total** : 37 variables définies, 45 utilisées, 9 utilisées-non-définées (`--a`, `--bg`, `--i`, `--mag-x`, `--mag-y`, `--mx`, `--my`, `--rx`, `--ry`), 1 définies-non-utilisées (`--gobi`).

## 2. Valeurs de couleur brutes (dette de tokens)

**101 hex** et **190 rgb()/rgba()** hors définitions de variables — chaque occurrence est une valeur que le système de tokens sémantiques devra absorber.

| Valeur | Occurrences (hors :root) |
|---|---|
| `#0c0c0c` | 24 |
| `#000` | 22 |
| `#eee9e5` | 5 |
| `#0e0d0b` | 3 |
| `#171512` | 3 |
| `#9a3412` | 3 |
| `#166534` | 3 |
| `#dbd6c9` | 2 |
| `#5a554c` | 2 |
| `#1d1c1a` | 2 |
| `#a2957f` | 2 |
| `#e8e5de` | 1 |
| `#131211` | 1 |
| `#211f1b` | 1 |
| `#1a1917` | 1 |
| `#c8bfae` | 1 |
| `#8ba472` | 1 |
| `#3c3830` | 1 |
| `#e4ded4` | 1 |
| `#97b4ce` | 1 |
| `#c1ae99` | 1 |
| `#a9bb96` | 1 |
| `#0d0d0b` | 1 |
| `#e5484d` | 1 |
| `#d8b878` | 1 |
| `#46a758` | 1 |
| `#141311` | 1 |
| `#fcff55cc` | 1 |
| `#baae9bcc` | 1 |
| `#fffc` | 1 |
| `#dbd6c9cc` | 1 |
| `#e9e1c2` | 1 |
| `#fdff77` | 1 |
| `#0b0a09` | 1 |
| `#c8ff4d` | 1 |
| `#c2410c` | 1 |
| `#15803d` | 1 |
| `#b91c1c` | 1 |
| `#fee2e2` | 1 |
| `#991b1b` | 1 |
| `#dcfce7` | 1 |

rgb/rgba (les 15 premières) :

| Valeur | Occ. |
|---|---|
| `rgba(var(--acc-rgb)` | 30 |
| `rgba(238,233,229,.09)` | 6 |
| `rgba(12,12,12,0)` | 6 |
| `rgba(238,233,229,.07)` | 5 |
| `rgba(12,12,12,.55)` | 5 |
| `rgba(238,233,229,.08)` | 5 |
| `rgba(0,0,0,.45)` | 5 |
| `rgba(12,12,12,.66)` | 5 |
| `rgba(238,233,229,.22)` | 4 |
| `rgba(12,12,12,.85)` | 4 |
| `rgba(12,12,12,.5)` | 4 |
| `rgba(12,12,12,.72)` | 4 |
| `rgba(238,233,229,.16)` | 3 |
| `rgba(238,233,229,.1)` | 3 |
| `rgba(12,12,12,.06)` | 3 |

## 3. Tailles de police

**413 déclarations**, 94 valeurs distinctes.

| Valeur | Occ. |
|---|---|
| `.6875rem` | 51 |
| `.9375rem` | 42 |
| `.875rem` | 41 |
| `.8125rem` | 36 |
| `.75rem` | 33 |
| `.625rem` | 27 |
| `1.0625rem` | 19 |
| `1rem` | 15 |
| `.8rem` | 8 |
| `.95rem` | 8 |
| `.72rem` | 7 |
| `1.25rem` | 7 |
| `.9rem` | 7 |
| `1.15rem` | 6 |
| `1.35rem` | 5 |
| `1.5rem` | 3 |
| `1.2rem` | 3 |
| `.7rem` | 3 |
| `.92rem` | 3 |
| `0` | 3 |
| `1.05rem` | 3 |
| `.78rem` | 3 |
| `.85rem` | 3 |
| `1.125rem` | 2 |
| `.7em` | 2 |
| `1.1rem` | 2 |
| `1.8rem` | 2 |
| `clamp(1.9rem,3.4vw,3.25rem)` | 2 |
| `1.02rem` | 2 |
| `16px` | 1 |
| `15px` | 1 |
| `clamp(2.2rem,3.4vw,3.1rem)` | 1 |
| `clamp(1.8rem,2.6vw,2.5rem)` | 1 |
| `clamp(1.5rem,2.1vw,1.9rem)` | 1 |
| `clamp(1.3rem,1.8vw,1.75rem)` | 1 |
| `clamp(.975rem,1.1vw,1.0625rem)` | 1 |
| `clamp(1rem,1.25vw,1.25rem)` | 1 |
| `clamp(1.05rem,1.5vw,1.4rem)` | 1 |
| `clamp(1.4rem,2.2vw,2rem)` | 1 |
| `clamp(2.2rem,4vw,3.6rem)` | 1 |
| `clamp(1.9rem,3.3vw,3.05rem)` | 1 |
| `clamp(1.02rem,1.25vw,1.2rem)` | 1 |
| `1.375rem` | 1 |
| `clamp(1.1rem,1.5vw,1.4rem)` | 1 |
| `1.75rem` | 1 |
| `clamp(1.8rem,2.6vw,2.6rem)` | 1 |
| `clamp(1.7rem,2.6vw,2.5rem)` | 1 |
| `clamp(1.8rem,3vw,2.6rem)` | 1 |
| `clamp(1.05rem,1.4vw,1.35rem)` | 1 |
| `clamp(4rem,10vw,8rem)` | 1 |
| `clamp(1rem,1.35vw,1.3rem)` | 1 |
| `clamp(1.9rem,3.4vw,3.2rem)` | 1 |
| `clamp(1.6rem,3vw,2.6rem)` | 1 |
| `clamp(1.5rem,2.6vw,2.1rem)` | 1 |
| `1.6rem` | 1 |
| `.94rem` | 1 |
| `.66rem` | 1 |
| `1.7rem` | 1 |
| `.82rem` | 1 |
| `1.06rem` | 1 |
| `.86rem` | 1 |
| `.6rem` | 1 |
| `clamp(2.6rem,5vw,5rem)` | 1 |
| `5rem` | 1 |
| `clamp(2rem,3.6vw,4rem)` | 1 |
| `4rem` | 1 |
| `clamp(1.6rem,2.4vw,2.5rem)` | 1 |
| `clamp(1rem,1.4vw,1.3rem)` | 1 |
| `clamp(1.15rem,1.9vw,1.75rem)` | 1 |
| `clamp(1.5rem,2.9vw,2.75rem)` | 1 |
| `clamp(1.35rem,2.6vw,2.4rem)` | 1 |
| `clamp(2.4rem,6.2vw,6.5rem)` | 1 |
| `clamp(1.6rem,2.6vw,2.5rem)` | 1 |
| `clamp(1.5rem,2.6vw,2.4rem)` | 1 |
| `.95em` | 1 |
| `.5625rem` | 1 |
| `clamp(1.8rem,2.4vw,2.4rem)` | 1 |
| `.9em` | 1 |
| `clamp(3.4rem,6vw,5.2rem)` | 1 |
| `clamp(1.9rem,3.2vw,2.9rem)` | 1 |
| `clamp(2.2rem,5.4vw,5.4rem)` | 1 |
| `clamp(2rem,3.4vw,3rem)` | 1 |
| `clamp(1.75rem,2.2vw,2.1rem)` | 1 |
| `clamp(2.6rem,6.4vw,6.2rem)` | 1 |
| `clamp(1.05rem,1.5vw,1.3rem)` | 1 |
| `clamp(4.6rem,7.2vw,7rem)` | 1 |
| `2.5rem` | 1 |
| `clamp(2rem,3.6vw,3.1rem)` | 1 |
| `clamp(2.8rem,6.8vw,6.6rem)` | 1 |
| `clamp(3rem,7.4vw,7.2rem)` | 1 |
| `clamp(2.4rem,5.2vw,5rem)` | 1 |
| `1.1em` | 1 |
| `2.1rem` | 1 |
| `clamp(1.4rem,2.4vw,2rem)` | 1 |

Dont **47 déclarations clamp()** (fluides) et 366 fixes — voir §9.
## 4. Rayons, ombres, z-index

**Rayons** (153 déclarations, 18 distincts) : `var(--r-md)`×43, `var(--r-sm)`×38, `.25rem`×15, `2px`×11, `999px`×10, `0`×10, `99px`×6, `50%`×6, `0 var(--r-sm) var(--r-sm) 0`×3, `1px`×2, `2rem`×2, `calc(var(--r-md)*1.4)`×1, `3px`×1, `inherit`×1, `.55rem`×1, `.5rem`×1, `.45rem`×1, `.4rem`×1

**Ombres/filtres** (44 déclarations, 41 distinctes) — les 10 premières :

- `none` ×4
- `inset 0 0 0 1px var(--hairline)` ×1
- `inset 0 0 0 1px var(--hairline-l)` ×1
- `0 2.2rem 4rem rgba(0,0,0,.5)` ×1
- `0 2px 40px rgba(12,12,12,.45)` ×1
- `0 -10px 26px rgba(0,0,0,.45)` ×1
- `inset 0 0 0 1px rgba(var(--acc-rgb),.16)` ×1
- `inset 0 0 0 1px #c8bfae` ×1
- `inset 0 0 0 1px rgba(20,19,17,.14)` ×1
- `0 2rem 5rem rgba(0,0,0,.6)` ×1

**z-index** (27) : `0`×5, `1`×7, `2`×4, `3`×1, `90`×1, `100`×1, `120`×1, `130`×2, `140`×1, `150`×1, `160`×1, `200`×1, `1200`×1

## 5. Espacements

**1342 valeurs** de margin/padding/gap, 148 distinctes — les 25 premières :

| Valeur | Occ. |
|---|---|
| `0` | 330 |
| `1rem` | 68 |
| `auto` | 49 |
| `.6rem` | 45 |
| `.7rem` | 43 |
| `.55rem` | 39 |
| `1.4rem` | 39 |
| `.9rem` | 38 |
| `.8rem` | 38 |
| `.5rem` | 38 |
| `1.1rem` | 34 |
| `.4rem` | 34 |
| `1.6rem` | 32 |
| `.2rem` | 26 |
| `1.2rem` | 25 |
| `.3rem` | 24 |
| `1.3rem` | 20 |
| `.75rem` | 20 |
| `.5em` | 17 |
| `2rem` | 16 |
| `1.15rem` | 16 |
| `.45rem` | 15 |
| `var(--gutter)` | 14 |
| `1.5rem` | 14 |
| `.95rem` | 13 |

## 6. Points de rupture

**89 media queries** :

- `@media (max-width:1049.98px)` ×22
- `@media (max-width:899.98px)` ×17
- `@media (min-width:1050px)` ×16
- `@media (max-width:649.98px)` ×9
- `@media (prefers-reduced-motion:reduce)` ×6
- `@media (max-width:640px)` ×3
- `@media (min-width:1050px) and (max-width:1269.98px)` ×2
- `@media (hover:hover) and (pointer:fine)` ×2
- `@media (max-width:559.98px)` ×2
- `@media (pointer:fine)` ×2
- `@media (min-width:1500px)` ×1
- `@media (max-width:499.98px)` ×1
- `@media (max-width:1250px)` ×1
- `@media (min-width:900px) and (max-width:1049.98px)` ×1
- `@media (min-width:900px)` ×1
- `@media (pointer:coarse)` ×1
- `@media (max-width:500px)` ×1
- `@media (max-width:639.98px)` ×1

## 7. Mouvement

**93 transitions**, 33 animations, durées rencontrées : `.2s`×30, `.18s`×25, `.15s`×21, `.16s`×18, `.3s`×15, `.25s`×11, `.7s`×8, `.5s`×5, `.14s`×4, `.28s`×4, `.35s`×3, `.6s`×3

## 8. Thèmes

- `[data-theme]` : 0 blocs (Counter())
- `prefers-color-scheme` : 0 usages (Counter())

## 9. Conclusions pour 58.2 (architecture de tokens)

1. **Thème unique** : aucun `[data-theme]`, aucun `prefers-color-scheme` — le site est dark-only par conception. Le thème clair demandé par le brief (§3, §7) est une **couche nouvelle** : tokens sémantiques à deux valeurs (dark par défaut = rendu actuel inchangé), jamais une inversion aveugle.
2. **Dette de couleurs** : 101 hex + 190 rgb()/rgba() vivent en dur dans les règles (291 occurrences, dont 24× `#0c0c0c` et 22× `#000`) — à absorber progressivement par des tokens sémantiques, sans changer le rendu au passage.
3. **Variables existantes** : les 37 custom properties de `:root` forment déjà une couche primitive+lexique (encre/papier/sable/acid + txt-d/l). Les 9 « utilisées-non-définies » sont des paramètres inline avec fallback (`var(--a,…)`, `var(--i,0)`) ou posées par le JS (`--mag-x` main.js l.1044) — sauf **`--bg` : 7 usages, 0 définition** (héritage implicite de `--ink`), à combler dans 58.2. `--gobi` est définie et jamais utilisée.
4. **Échelle de police** : 413 déclarations, 94 valeurs distinctes, dont seulement 47 clamp(). Six tailles UI couvrent 56 % des usages (11/15/14/13/12/10 px équivalents) — la scale 58.4 les capture en 6 steps sémantiques ; le reste est éditorial à fluidifier au cas par cas.
5. **Espacements** : 1342 valeurs, 148 distinctes, top = 0/1rem/auto/.6rem/.7rem — échelle 58.5 en base 4 px avec les grands pas (gutter 15 px, margin 30 px) préservés en tokens de layout.
6. **Rayons** : 18 distincts mais 53 % via `--r-sm`/`--r-md` — ajouter `--r-lg` et `--r-full` pour absorber `.25rem`, `999px` et `2rem`.
7. **Motion** : 93 transitions, 12 durées distinctes (.14→.7 s) → tokens fast (.15 s) / normal (.25 s) / slow (.5 s) + la vague 7 s de la marque ; 6 blocs `prefers-reduced-motion` existent déjà, à généraliser.
8. **Points de rupture** : 89 media queries mais seulement 4 largeurs réelles (650 / 900 / 1050 / 1270, plus 1500 et des restes 500/560/640) → normaliser en 3 tokens de breakpoints (650/900/1050) + large-1500 lors de la généralisation.
