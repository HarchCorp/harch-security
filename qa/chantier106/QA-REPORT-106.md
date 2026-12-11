# Chantier 106 — reprise post-reset + « it needs to be perfect 100 % » — boucle VLM mesurée

Date : 2026-12-11 · Mandat fondateur : « work on github … go continue working on the
project … screenshot and vlm analyse the website it needs to be perfect 100 % …
start working on the website continue what already exist go go go » · commits signés
Vitalcheffe, push via PAT.

## Opération de reprise (l'implémentation revit)

- Restauré depuis le checkpoint `archive/pre-reset-2026-12-11` (`ec3f07ec`) :
  `site/` (99 fichiers, sans `__pycache__` ni les 14 modules contenu — restés
  canoniques dans `content/` après le reset), `scripts/` (153 fichiers, l'outillage
  capture/VLM/mesure/e2e/serve), les 36 docs chantier supprimés.
- `build_v4.py` : sys.path pointe vers `content/` — zéro duplication des sources
  de contenu (vérifié : les 14 blobs sont identiques entre `ec3f07ec:site/src/harch/`
  et `HEAD:content/`).
- `qa/` (1 380 fichiers de preuves historiques) et `prototypes/` (162) restent
  dans l'archive uniquement — les nouvelles preuves vivent dans `qa/chantier106/`.
- Baseline vérifiée AVANT toute correction : build local byte-identique au LIVE
  (`dist/en/index.html` sha256 `ffbbfcd1…` == HTML servi sur harchsecurity.tech ;
  idem FR `017e3eb0…`).

## Protocole

1. Captures locales 1600×900 + mobile 390×844 (15 zones : home haut/milieu/bas,
   pleine page, products/solutions/services/pqc-scan/contact, FR, thème sombre ×2,
   mobile ×3) — `qa/chantier106/captures/`.
2. VLM (z-ai vision) : grille stricte « référent Palantir » sur les 15 zones →
   `qa/chantier106/vlm/vlm_synthese.json`.
3. Chaque allégation tranchée par mesure DOM/getBoundingClientRect/pixels (protocole
   105) — `qa/chantier106/measure.json`.

## Allégations réfutées par la mesure (12)

| Allégation VLM | Mesure |
|---|---|
| « aucune vidéo / poster statique » | vidéos en lecture mesurées (t=2.1 s, readyState=4, w=1280) — limite de la capture PNG figée |
| « lien advisory illisible (1.8:1) » | contraste mesuré 16.12:1 papier / 16.31:1 sombre |
| « carte Orchestration tronquée / débordement » | sw==cw sur 7 pages (1600/1600) ; chain grid sw==cw |
| « 6e cellule stats (2) déborde » | pas de débordement horizontal |
| « NIST lien tronqué mobile » | right=319 < 390, sw==cw |
| « ticker chevauche la barre sticky » | `body{padding-bottom:3.25rem}` — barre fixe compensée |
| « badge EN chevauche le logo » (FR mobile) | écart mesuré 10 px |
| « POST-QUANTIQUE au bord droit » | h1 right=370/390 (marge 20 px) |
| « double hamburger » | UN bouton Menu + son glyphe menu-g |
| « barre noire coupée au bord gauche » (solutions) | aucun élément ne correspond au gabarit |
| « "rebuild v4" = debug exposé » | étiquette de provenance volontaire (`palantir93.py::_build_tag`, carte PREUVE — même idiome que la signature sha256 du footer) |
| « fragment noir cassé sous le logo » | header sticky + bande v26 (éléments sains) |

Recommandation contenu (pas un défaut visuel, décision fondateur) : l'email
personnel du footer/contact (amine@harchcorp.com) — identité opérationnelle
assumée du fondateur ; des adresses génériques typées (contact@/incident@)
restent une piste de crédibilité institutionnelle.

## Défauts réels confirmés et corrigés (7)

| # | Défaut (mesure avant) | Cause racine | Mesure après |
|---|---|---|---|
| 1 | Vidéos hero **404 sur le LIVE** : `curl harchsecurity.tech/assets/video/ambient-real-sandstorm.mp4` → 404 (idem dunes) — home + products EN/FR, la footage v23 ne jouait jamais | `ambient_video()` préfixait `ambient-` systématiquement — les fichiers réels sont `real-*.mp4` (sorties fetch_footage JOBS) | src `/assets/cache/real-sandstorm-99d3c29226.mp4` servi 200 (924 ko) ; lecture mesurée t=2.13 s ready=4 |
| 2 | Contraste hero-sub **2.92:1** (pire cas p95 sur footage claire) | opacité .82 + scrim mi-course .3 | **6.23:1** (scrim .45/.74 + couleur opaque ; sous-titre « nettement lisible » VLM) |
| 3 | Textarea « parc » **visible sous l'onglet SINGLE HOST** (VLM + mesure : `hidden` présent mais `display:grid`) — fuite `.scan-results` et `.to-top` de la même classe | `display:XXX` écrase le `display:none` UA de `[hidden]` | garde `[hidden]{display:none!important}` ; 0 fuite mesurée ; toggle multi→grid / single→none |
| 4 | Bouton **to-top mort** (invisible en permanence) | JS togglait `hidden` mais le CSS n'affiche que via `.is-on`, jamais togglé | mesuré visible après 640 px (is-on, opacity 1), caché en haut |
| 5 | **Thème sombre : h1 + CTA outline noirs sur la footage** (var(--paper) inversé → #151412) — allégation VLM confirmée par mesure | couleurs de la hero cinématique mappées sur les variables de thème qui s'inversent | crème figée `#f6f4ef` ; mesuré rgb(246,244,239) sur h1/btn/scroll/pause |
| 6 | Vidéos page-heroes **mortes mais téléchargées** (display:none CSS + autoplay → ~3.5 Mo par page interne sans jamais s'afficher) | émission résiduelle dans `hero()`/`hero_tool()` | émission retirée ; seules home EN/FR gardent `<video>` ; visuel inchangé (la vidéo n'était jamais affichée) |
| 7 | Bouton **thème VIDE en sombre** (allégation VLM répétée 3×) — mesure : soleil ET lune `display:none` | sélecteur `:not([data-theme=dark])` sans préfixe `html` matchait `body` → lune cachée dans les deux thèmes | lune `display:block` en sombre mesuré ; soleil en papier |

## Boucle VLM après correctifs

- Home EN (papier) : sous-titre « nettement lisible, opaque et contrasté sur toute
  la largeur » — scrim « judicieux, ni banding ni effet de voile ».
- pqc-scan : textarea « n'apparaît PAS tant que l'onglet ESTATE n'est pas choisi »,
  onglets clairs, **défauts restants : aucun**.
- to-top : visible — aucun défaut restant.
- Mobile EN : sub lisible, rien rogné, **aucun défaut restant**.
- Thème sombre (après figage crème) : h1 lisible ✓, CTA secondaire lisible ✓.
- Restent refusées par mesure (post-fix) : « lien advisory jaune pâle sur blanc »
  (16.31:1 mesuré) et la taille du chrome décoratif scroll-cue/pause (design
  capture 1 : cercles hairline).

## Batteries (tout vert sur l'état final)

- `test_build.sh` : **build 336 pages · parité EN/FR 167 · sitemap 332/0 doublon ·
  13/13 URLs** — OK.
- `audit_dist.py` : 336 fichiers HTML, aucun problème détecté.
- `e2e_next_102.py` (réponses API production rejouées) : **10/10**, 0 erreur console.
- API : lead 22/22 + report 52/52 + scan 43/43 = **117/117**.
- Mobile 390 : sw==cw (390/390), pas d'overflow.
- Toggle : soleil en papier / lune en sombre (mesuré display:block).
- 0 fuite `[hidden]` mesurée sur pqc-scan.

## Preuves

- Captures : `qa/chantier106/captures/` (23 PNG : 15 initiales + 8 fix/fix2).
- VLM : `qa/chantier106/vlm/` (synthèse + 8 verdicts ciblés post-fix).
- Mesures : `qa/chantier106/measure.json`, `mobile_facts.json`.
