# CHANTIER 91 — QA-REPORT : la couche f91 « The Chain » (chrome global)

> Session 36 · 2026-12-09 · portée : **la couche chrome de la transformation — header minimal (A1), overlay « The Chain » (A2), footer-carte (A4), advisory détachable (A5), fontes auto-hébergées** — posée sur le site existant (branchée sur template.py, toutes les 336 pages, EN+FR, sans toucher aux pages du socle v23/f88).
>
> La reconstruction des compositions de pages (héros, familles) est la phase suivante du 91 — ce rapport couvre le chrome livré ici.

## 1. Ce qui a été livré (mesuré)

| Livrable | Preuve |
|---|---|
| **A5 — advisory détachable** | bandeau `ADVISORY` (NIST IR 8547 — contenu réel du centre PQC), fermable, mémorisé `localStorage` (clé `harch-adv-ir8547` versionnée par contenu), décalage du chrome `--adv-h` mesuré au pixel (46px desktop) |
| **A1 — header minimal** | marque + 4 contrôles (FR / thème / SEARCH / GET STARTED / MENU) — le menu à onglets au repos disparaît, le contenu commence au-dessus de la ligne de flottaison ; solide au défilement (`is-solid`) |
| **A2 — overlay « The Chain »** | plein écran 3 zones (nav 01–08 numérotée / preuve vivante 6 compteurs réels / quick links) + bandeau gouvernance ; ESC ferme, focus piégé, scroll-lock, retour focus au bouton Menu, sous-liens ↳ révélés au survol ET pour la section courante (référence PS-060) |
| **A4 — footer-carte** | 78 liens réels vérifiés (6 colonnes — post-quantique, plateforme & produits, solutions, secteurs, services, entreprise & savoir) ; intégrité vérifiée par le nouveau vérificateur de liens |
| **Fontes auto-hébergées** | Archivo 400/500 (courant — rôle Alliance No.1), Space Grotesk 400/500 (display — rôle No.2), IBM Plex Mono 400/500 (technique) ; 12 woff2 (latin + latin-ext), zéro requête tiers (les 3 requêtes fonts.googleapis supprimées), preload des 2 critiques |
| **Doctrine typographique 90** | display Space Grotesk ls −2 %, graisse 400–500, micro-caps mono +8→14 % ; hiérarchie par la taille |

## 2. Défauts trouvés et corrigés à la racine (boucles VLM + faits DOM)

| # | Défaut | Trouvé par | Correction racine |
|---|---|---|---|
| 1 | **P0 — header invisible** : le sélecteur `.f91 body.has-advisory .hdr` est invalide (body ne peut être descendant de lui-même) → le header restait à `top:0` SOUS l'advisory (z 110 > 100), ne dépassant que de ~18px (le mot « header manquant » du VLM était exact) | VLM f91-en-home-top v1 | `body.has-advisory .hdr` + `.progress` — offset réel mesuré : header entièrement visible sous le bandeau (VLM v2 : « YES — fully visible », 8.3/10) |
| 2 | Focus clavier ne rentrait pas dans l'overlay ouvert : `focus()` pendant la transition `visibility` 280 ms échoue silencieusement | test fonctionnel (activeElement resté sur le bouton Menu) | focus posé à 320 ms avec garde `is-open` ; re-vérifié : `activeElement = nav-ov-close`, retour au Menu après ESC |
| 3 | **Light — acide illisible sur papier** : label `ADVISORY` + lien `read the standards` en acide `#d8f34a` sur `--paper-2` ≈ 1.07:1 (échec) | VLM f91-en-pqc-light | variante olive foncée `#3d3a1a` (8.63:1, mesuré) pour tout l'acide-TEXTE en light, calculé par script et vérifié au `getComputedStyle` (rgb(61,58,26)) |
| 4 | Préexistant remonté : le ↘ acide du pager hero (`hero-anchor-a`) disparaissait sur le page-hero papier en light | VLM f91-en-pqc-light | remap light `#3d3a1a` (même passe) |
| 5 | **Préexistant — liens SVG sans préfixe de locale** : la carte de dépendances (`viz88.dep_map`, colonne gauche) rendait `href="/solutions/…"` sans `/en|/fr` → 404 en production (~9 pages produits) | nouveau vérificateur `scripts/check_f91_links.py` (3724→0 en 2 passes après résolution des URLs propres) | `build_site.py` : la colonne passe par `u()` comme la droite |
| 6 | **Préexistant — ancre morte `/en#pinned`** : la ligne « This page itself » de /proof passait `#pinned` par `u()` → pointait l'accueil au lieu de la page /proof elle-même | idem | `build_v4.py` : une ancre seule ne passe plus par `u()` |

## 3. Batteries (tout vert après corrections)

| Batterie | Verdict |
|---|---|
| Build complet (`build_v4.py`) | 336 pages HTML (167 EN / 167 FR), sitemap 332 URLs 0 doublon |
| **Vérificateur d'intégrité des liens (NOUVEAU — `check_f91_links.py`)** | 336 pages scannées, chaque href interne + chaque ancre : **0 lien mort** (3724 fausses alertes de la passe 1 = bugs du résolveur d'URLs propres, corrigés ; les 6 vrais défauts trouvés sont listés §2) |
| `test_build.sh` (from scratch) | build OK 336 / parité EN-FR 167 fichiers identiques / sitemap complet / assets critiques / 13/13 URLs servies |
| **Faits DOM f91 (NOUVEAU — 16 pages EN+FR)** | `scripts/dom_facts_91.sh` : **16/16 PASS** — 0 erreur console, overflow horizontal 0px, `.hdr` + `#navov` + advisory présents, les 3 familles de fontes chargées (`document.fonts.check`), 78 liens footer-carte |
| Interactions overlay (fonctionnel) | open par click : `is-open`+`aria-hidden:false`+scroll-lock+`aria-expanded` ; ESC : fermeture + déblocage scroll + retour focus au Menu ; capture du focus dans l'overlay (Tab piégé) |
| VLM — chrome final | home : chrome 9/10, typo 9/10, advisory 9.5/10, global **8.5/10** (« the chrome and typography are at benchmark level ») ; overlay : « No major defects — layout clean and aligned » ; mobile : header lisible à 390px, overlay propre, cibles ~48px |
| Captures | 19 captures (desktop 1440×1000, mobile 390×844, états : overlay ouvert/hover, advisory, light theme, EN+FR) + 15 analyses VLM consolidées dans `qa/chantier91/vlm/` |

## 4. Frontières honnêtes

1. **La composition du héros n'est PAS reconstruite dans cette passe** — le VLM final liste précisément ce qui reste (alignements mixtes du bloc héros, pair de CTA incohérente, carte terminal). C'est la phase suivante du 91 (reconstruction des familles de pages), pas un défaut du chrome.
2. **Les onglets morts du v23 (.header, .nav, .mega, .nav-wrap) restent dans main.css** — inertes (plus de DOM correspondant), nettoyage documenté au prochain chantier de dette ; la couche f91 ne touche aucune règle existante.
3. **L'acide est recalibré** `#fcff55 → #d8f34a` (moins néon, plus signal — direction 90 « acide réservé ») : c'est une évolution assumée du chrome, pas un remplacement de marque.
4. Le bandeau advisory est persistant par défaut (réapparaît à chaque session tant qu'il n'est pas fermé — pas de date d'expiration) : voulu, le message réglementaire doit être vu.
5. Fallbacks `still-*-card.jpg` du blog absents (webp servie à tous les navigateurs modernes ; préexistant, hors périmètre).
6. La signature GPG du commit utilise une clé NEUVE (`360FE13C`) : le trousseau de session précédent (6EE58C35D4149897) a été perdu au recyclage du sandbox — le commit est signé, mais avec une clé différente des commits antérieurs.

## 5. Reproduire

```bash
python3 site/src/harch/build_v4.py                 # build complet (336 pages)
bash scripts/test_build.sh                          # batterie intégrité (from scratch)
python3 /home/z/my-project/scripts/check_f91_links.py   # 0 lien interne mort (toutes pages, ancres incluses)
bash scripts/dom_facts_91.sh                        # 16 pages : console/overflow/chrome/fontes
bash scripts/capture_91.sh                         # 19 captures (états interactifs inclus)
```

Preuves : `qa/chantier91/` (captures baseline 6 + f91 19 + dom_facts.json + 15 VLM consolidées) · scripts : `capture_91.sh`, `dom_facts_91.sh` (repo) + `apply_f91_css.py`, `f91_css.py`, `check_f91_links.py` (sandbox, source de la couche CSS injectée par marqueur idempotent `==[f91]==` dans main.css).
