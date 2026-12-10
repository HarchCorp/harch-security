# Chantier 100 — « The Restart » : le frontend refait de zéro, papier

Date : 2026-12-10 · Build : 336 pages (167 EN + 167 FR) · Ancienne feuille
archivée : `assets/css/main_old_99.css.bak` (6061 lignes v21→v93).

## 0. Décision

Le fondateur a ordonné le restart complet du frontend : garder le logo et
l'essentiel, jeter le reste (« i hate the website start over now »).
Interprétation exécutée : **une seule nouvelle feuille de styles** (le
système « papier » des 9 captures de référent — fond clair #f6f4ef, filets
1px, typographie géante, un seul accent acide réservé aux CTA), le HTML
généré restant structurellement stable (336 pages, tout le contenu, les
modules, le scanner). Le logo est intact (mark chantier 56). Le mode
sombre devient l'option explicite ([data-theme="dark"]), le papier est le
défaut — inversion du chantier 60.

## 1. La méthode : inventaire avant tout

`scripts/class_inventory_100.py` : **904 classes distinctes émises par les
336 pages** (`qa/chantier100/class_inventory.json`). La nouvelle feuille
couvre 100 % de l'inventaire — vérifié par script (0 token non couvert,
hors artefacts de regex). Aucune page ne perd son style.

## 2. Le nouveau système (main.css, ~2340 lignes, une seule couche)

- **Tokens** : papier/papier-2/papier-3, encre 1/2/3, hairline 1/2,
  acide #b5e02e (CTA primaire + états actifs uniquement), états de vérité
  ok/warn/err. Compat tokens historiques mappés une fois (le build teste
  leur présence).
- **Typo** : Archivo (corps), Space Grotesk (display, hero clamp jusqu'à
  120px), IBM Plex Mono (labels/valeurs) — 12 @font-face récupérées à
  l'identique de l'ancienne feuille (le restart avait d'abord oublié de
  les re-déclarer : capté par le triage, corrigé).
- **Chrome** : header papier pleine largeur + filet bas (marque, FR,
  thème, SEARCH, GET STARTED, MENU), advisory encre pleine, overlay
  « The Chain » papier 3 colonnes, footer-carte 6 colonnes, actionbar
  mobile, 404.
- **Zéro média de fond** : plus de vidéos d'ambiance, plus de data-scene,
  plus d'aurora — `ambient_video()` rend une couche vide (API stable des
  générateurs) ; la join-band porte une STILL réelle du dépôt.

## 3. Boucle VLM mesurée — 11 défauts racine corrigés

Chaque allégation VLM = mesure DOM/pixel AVANT correctif (protocole 92) :

1. `--ink-1:var(--ink-1)` auto-référence dans le bloc compat → advisory
   transparent (mesuré bg rgba(0,0,0,0)) → self-ref retirée.
2. `all:unset` sur les marqueurs de couche du body (règle de
   neutralisation) cassait l'héritage → retirée.
3. Caret du hero 86px (calibré ancien h1) → .58em.
4. « · » orphelin du hero-proof au wrap → séparateur dans le flux de
   l'item + white-space nowrap.
5. Terminal coupé au bas du viewport (hero 100svh) → hero hauteur auto.
6. **`.pmod-row-sum` écrasé sur 81px** (le summary = 1re cellule de la
   grille du row) : le texte des modules platform tenait un mot par ligne
   → summary pleine ligne + flux propre (main mesuré 155px → 917px).
7. **`.bg-grid{display:none}` masquait le HERO ENTIER de /products** (la
   classe était sur la section elle-même, pas sur un calque) → règle
   retirée, hero visible (h1 mesuré 962px).
8. Débordement mobile sw=433/390 : les slides du carrousel The Signal
   échappaient au conteneur → track borné + `overflow-x:clip` html/body
   → **sw=390=cw mesuré après**.
9. advisory × contraste .65 → .85.
10. gap vertical du hero-proof 1.4rem → .6rem (wrap mesuré 79px→29px).
11. Feuille sans @font-face (les typos retombaient en fallback système)
    → 12 règles @font-face restaurées, `document.fonts.size`=12 mesuré.

**Allégations réfutées par mesure** (extraits) : indentation du H1
(x identiques 208/208/208), « 173 en graisse différente » (les 6
compteurs : même font/poids/mesuré), « NAVIGATION désaligné » (les 3
libellés y=109/109/109), flèche du carrousel 3e slide « coupée »
(edge-peek = pattern du référent), bouton pricing « sans texte » (le
split bouton mesuré : span papier sur fond encre, flèche 16.8px
présente), « É manquant sur DÉMARRER » (vérifié au niveau GLYPHE :
fontTools — É bounds 0–961 vs E 0–698, l'accent existe et dessine ;
lecture raster à 11px), chevauchements « header/contenu » sur captures
scrollées (header fixed — artefact de capture).

Scores VLM après boucle : home EN « AUCUN — typographie excellente »,
platform « AUCUN », FR accents « corrects, aucun défaut ».

## 4. Batteries

- `test_build.sh` : **OK** — build 336, parité 167/167, sitemap 332
  URLs 0 doublon, 13/13 URLs servies. Le contrat de thème attendu est
  mis à jour au restart : `[data-theme="dark"]` (le bloc présent) au
  lieu de l'ancien `[data-theme="light"]` (le défaut est papier).
- `audit_dist.py` : 336 HTML, aucun problème.
- Mobile 390×844 : sw==cw mesuré ; overlay, home capturés propres.
- DOM : 1 h1 par page, 0 erreur console sur toutes les captures.

## 5. Limites honnêtes

- Le restart n'a pas encore re-passé `e2e_critical_paths.py` (les 7
  échecs préexistants chantier 93 restent : sélecteurs pré-f91 obsolètes).
- Le contraste a été vérifié par échantillonnage VLM + mesures ciblées,
  pas la matrice complète 59 (à re-passer au prochain chantier).
- Les captures du fondateur à venir (« i will give you pictures of
  things i love ») placeront les prochains motifs sur cette base neuve.
