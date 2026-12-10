# Chantier 60 — Rapport : migration de la coquille publique & activation du thème clair

**Date** : 2026-12-06 (session 13) — **Statut** : coquille migrée, thème
clair activé sur toutes les pages publiques (toggle persistant), zéro
état hybride (garde automatisée), commit signé.

## 1. L'ordre du fondateur, suivi exactement

- **Fond général et surfaces** ✓ — remap des primitives sous
  `[data-theme="light"]` : `--ink→surface-0`, `--band→surface-2`,
  `--txt-d*→ink-1/2/3`, `--hairline→line-1`, `--accent→encre`…
- **Navigation desktop et mobile** ✓ — pill translucide claire, drawer
  papier (rgba 242,239,233,.98) — testé 375px.
- **Menu déroulant et drawer** ✓ — mega-menu papier (surface-overlay),
  interactions 14/14 deux thèmes.
- **Boutons et cellules fléchées** ✓ — déjà migrés (59), cellule light
  #2a2620 ; boutons hero v23 corrigés (blanc→encre/papier en light).
- **Hero, vidéos, animations** ✓ — la vidéo reste (identité) sous un
  veil papier redessiné ; H1 encre ; aurora atténué (.5) ; grid de
  précision encre.
- **Footer et liens** ✓ — suit le remap ; matrice 143/143.
- **Formulaires, erreurs, états** ✓ — champs papier/encre, labels,
  consent, cform-ok sémantique.
- **Lisibilité de chaque section dans les deux thèmes** ✓ — matrice de
  contraste 143/143, garde anti-hybride 300/300.

## 2. L'exigence nouvelle : jamais d'état hybride

`scripts/test_theme_hybrid_60.py` (nouveau mur qualité) : échantillonne
les fonds **calculés** (remontés à l'ancêtre opaque) de tous les
conteneurs significatifs de 10 templates × 2 thèmes. Règles : R1 aucun
grand conteneur clair en dark (sauf bandes ivoires volontaires
`.section--light`/`.vision-sec`) ; R2 page claire + conteneurs clairs
en light (liste blanche identitaire : vidéo, boutons encre, code,
toast) ; R3 pas de texte clair sur fond clair. **300 échantillons,
0 hybride.** Ce test bloque tout futur chantier.

## 3. Le toggle public

- Script **inline pré-paint** dans `<head>` : pose `data-theme=light`
  avant le premier rendu si `localStorage['harch-theme']==='light'` —
  **zéro flash**. Défaut dark par identité, jamais de switch système.
- Bouton `theme-toggle` dans le header (EN+FR, aria-pressed, libellés
  i18n), flux validé : clic→light→reload→persiste→clic→dark.
- Clé unifiée avec le style guide (`harch-theme`).
- Mobile 375px : visible et fonctionnel.

## 4. Défauts trouvés par les murs — dont une régression PROD du 58

| Mur | Défaut | Correction |
|---|---|---|
| Matrice (60.8) | **Régression prod du chantier 58** : le bloc sémantique `:root` redéfinissait `--ink-2` (primitive `#121212` → sémantique texte `#c9c6bf`) → sections alternées, breadcrumb, loop-art, pqc-cmd rendaient **gris clair en prod dark** depuis le 58 (invisible aux diffs 58/59 qui comparaient deux états porteurs du bug) | 8 usages fond → `--surface-1` ; le bloc 60 ne redéfinit plus les sémantiques (commentaire d'avertissement dans le CSS) |
| Matrice | Bloc 60 écrasant les sémantiques 58 par ordre de cascade | Restriction du bloc aux primitives d'alias |
| Matrice | Boutons hero v23 blancs (texte encre→papier sur blanc en light) | Encre/papier + cellule #2a2620 |
| Matrice | H1 home forcé `var(--white)` par v23 en light | Encre sur veil papier |
| Garde | `.cta-band` restait taupe sombre en light (v23 battait la règle 60) | Règles light étendues à `.v23` |
| Matrice | Lang-switch pages internes : fond translucide sombre v23 + texte encre en light | Papier translucide en light |
| VLM (60.9b) | Brand encre sur vidéo home light (illisible) | Ivoire rescopé `.home-hero` |
| VLM | Contrôles header (toggle, lang-switch, hamburger) sombres sur vidéo home | Ivoire rescopés `.home-hero` ; encre sur pages internes papier (le header s'adapte au fond chevauché) |
| VLM | Carte actu widget-blog : textes remappés encre sur panneau sombre | Textes ivoires en light |

Faux positifs documentés : le VLM a nié le H1 home (présent, 3 123 px
d'encre mesurés) et qualifié la carte « Channels » de vide (6 cartes,
texte présent — erreur d'indice de ma part corrigée) ; le toast
« Copied » visible en capture pleine page est un artefact
(`position:fixed` + full-page screenshot), pas un défaut du site.

## 5. Preuves

- **Garde anti-hybride** : 300 conteneurs, 10 templates, 2 thèmes,
  0 hybride → `qa/chantier60/GARDE_HYBRIDE.md`.
- **Matrice de contraste** : 143/143 (8 contextes × 21 sondes, coquille
  incluse) → `qa/chantier59/MATRICE_CONTRASTES.md` (étendue au 60).
- **Interactions** : 14/14 (header solide, mega, drawer 375px,
  formulaire, submit) → `qa/chantier60/INTERACTIONS.md`.
- **Diff pixel dark** (HEAD vs 60) : les seuls changements sont la
  **réparation de la régression 58** (bandes alt/breadcrumb redevenues
  sombres — voulu, validé computed styles) et le bouton toggle ajouté.
- **VLM** : services PASS, method PASS, home corrigée (brand,
  contrôles), contact = faux positifs documentés.
- **test_build 13/13, e2e 29/29.**
- **Captures** : `qa/chantier60/capture-light/` (10 templates light +
  mobiles) et `capture-avant`/`capture-apres` (diff dark documenté).

## 6. Ce qui change pour l'utilisateur

- **Dark** : la régression 58 est réparée (sections alternées, breadcrumb
  et panneaux de code retrouvent leur fond sombre) ; le bouton de thème
  apparaît dans le header.
- **Light** : activable partout via le toggle (persistant, sans flash) —
  papier chaud, encre, vidéo et boutons primaires préservés par
  identité, tous les contrastes AA.

## 7. Chantier 61 — la suite logique

Absorber les hex bruts restants (97 occurrences hors tokens, par
familles : verdicts crypto, vision widgets, pill translucide), puis
normaliser les 89 media queries vers les 3 breakpoints du design
system. Toujours le trio de preuves + la garde anti-hybride.
