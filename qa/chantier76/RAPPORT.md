# Chantier 76 — dettes design mesurées du 75 fermées à la racine + balayage VLM

**Mandat fondateur (message direct, 2026-12-08)** : « screenshot and vlm
analyse the website it needs to be perfect 100 % — start working on the
website, continue what already exist ». Suite directe du 75 : le balayage
avait laissé un backlog mesuré (RAPPORT 75 §7) et le « 100 % » exige de le
fermer. Exécution sur `main`, commits signés, workflow établi.

## 0. Périmètre — ce que ce chantier est et n'est pas

Le 75 a fermé les défauts *de contenu* (doublon « Today: ») et prouvé la
production. Le 76 ferme les **dettes design mesurées** du §7-75 dans le
cadre de la direction v24 approuvée — jamais un redesign ad hoc (règle
fondateur). Toute la matière première vient des mesures DOM + VLM ; tout
le contenu textuel est **inchangé** (fidelity mur C vérifiée après).

## 1. Trois bugs racine trouvés en corrigeant les dettes

1. **`--fs-micro-v24` et `--fs-small-v24` : tokens utilisés mais jamais
   définis** (main.css 3713/3720) — les badges de statut /platform et le
   texte « Today: » héritaient de 16 px au lieu de l'échelle micro. Cause
   racine des cartes denses mesurées au 75. Définis désormais sur les
   tokens fluides de l'échelle 58.4 (`--fs-2xs` / `--fs-sm`).
2. **`OID_SIG` : l'arc nu `1.2.840.10045.4.3` étiqueté « ecdsa-with-SHA1 »
   à tort** (api/scan.py) — l'arc nu id-ecdsa-with-sha2 n'apparaît jamais
   dans un certificat réel (les certificats portent 4.3.2/.3.3/.3.4) ;
   SHA1 est 1.2.840.10045.4.1. Étiquette fausse retirée — rien deviné.
3. **Le bouton « Under attack? » de /services portait le libellé du
   topbar** — doublon exact du titre de section, libellé sans action (VLM
   2 passes). Désormais « Contact us now » / « Nous contacter maintenant »,
   vers /contact — l'action que le texte promet.

## 2. Dettes §7-75 fermées, avec mesures avant/après

| Dette (75 §7) | Correction racine | Mesure après |
|---|---|---|
| FAQ 800 px dans une section de 1354 px (≈553 px vides) | grille 2 colonnes ≥1050 px, pleine largeur du contenu ; listes < 5 questions → colonne unique recentrée 56 rem | offre/scan : w=1353.6, 2×651.2 px ; pricing (3 questions) : x=272, w=896 centrée |
| Micro-caps mono 10-11 px (`.625rem` ×26, `.6875rem` ×53) | migration complète vers les tokens fluides `--fs-2xs` (10→11 px) / `--fs-xs` (11→12 px) de l'échelle 58.4 — 79 sélecteurs | méta 12 px desktop / 11.25 px mobile mesurés |
| 7e carte orpheline /platform + monotonie | les 7 modules deviennent des **rangées** (tête+badge | description+preuve) — direction-68 : « une liste de modules = un tableau à lignes » ; badge Live **rempli** (accent), dev vert olive renforcé (contraste mesuré 12.5:1 dark / 6.3:1 light), designed neutre | 7 rangées de 128 px, badge 11 px |
| Monotonie des grilles (home 03→09) | variations bornées avec les composants existants : 05 « What to do next » → rangées liées ; 06 « What you get » → liste à icônes (use-list) ; 08 « The difference » → rangées ; plus jamais de course > 2 grilles identiques consécutives | courses max 2 (03/04 puis 07) |
| Badge « In engineering » olive faible | couleurs renforcées + thème clair corrigé (avant : aucune déclaration light — vert pâle ≈1.5:1 sur papier) | 12.5:1 dark, 6.3:1 light |
| Catalogue services : 10 cartes en grille 3 → orpheline 10e | 10 services en **rangées liées** | 10 rangées ×73.8 px, EN+FR |
| Home zone FIPS : bords gauches mixtes (tête 100 / prose centrée / tableau 43) | prose des sections numérotées alignée à gauche (`.prose--flush`) — colonne de contenu unifiée à x=43, le numéro garde son décalage intentionnel | prose_x = fips_x = 43.19 ; head_text 99.64 (numéro en marge) |
| Trou de conversion /platform (~4 écrans sans CTA) | offre-strip intermédiaire vers le scan gratuit — composant existant, copy honnête (le scanner tourne sur la même KB que les modules : vérifiable) | 1 offer-strip après le lifecycle |

## 3. Protocole (établi 67/71/75, adapté)

Captures locales du build modifié (serveur intégré au script, 17 pages :
desktop EN+FR, mobile, thème clair), attente 2600 ms, `.reveal` forcé,
innerText compagnon anti-hallucination, erreurs console, **filet objectif**
(0 image cassée naturalWidth, 1 h1/page). Script : `scripts/capture_76.py`
(mesures DOM + filet) + `scripts/vlm_76.py` (grille design + mur C) +
`scripts/battery_76.sh` (murs).

## 4. Mur C (lecture à froid, barre fondateur) — 6/6 pages à 4/4

Q1/Q4 pleine page + Q2/Q3 **les deux bandes dans UNE requête** (protocole
exact 71/75, bandes 960 px) : en-home, en-offre, en-platform, fr-home,
fr-offre, fr-platform — 24/24. Contenu inchangé, fidélité prouvée.

## 5. Murs sur le build modifié

- `test_build.sh` : OK — 330 URLs / 0 doublon, parité EN/FR 166 fichiers,
  13/13 URLs servies.
- e2e chantier 30 : **109/109**. e2e chemins critiques : **37/37**
  (0 erreur console, 0 4xx/5xx, 0 overflow mobile sur 36 pages × 2 locales).
- KB sync : **10/10**. Anti-hybride : **292 échantillons, 0 hybride**.
- Contrastes : **135/135, 0 échec** (le delta 143→135 = sondes .card
  disparues avec les cartes devenues rangées ; les nouvelles rangées
  mesurées à part : p ≥ 5.0:1, badges 6.3→12.5:1).
- `audit_dist` : propre. `test_api_scan` : **43/43** (le mur OID teste
  désormais le chemin réel `_classify` — même correction de principe que le
  mur scan live du 75 : le verdict rendu, pas le jeton interne).
- Filet objectif 17 pages : 0 image cassée, 0 erreur JS, 1 h1 partout.

## 6. Réfutations au DOM (artefacts, pas des défauts)

- « CONÇU cédille perdue » : présente dans le DOM (2× CONÇU) — VLM à
  11 px mono.
- « bandeau flottant qui masque le contenu » (mobile) : éléments fixed du
  shell mobile (header/actionbar) aplatis dans la capture pleine page —
  artefact documenté au 75.
- « placeholder scan < 3:1 » : mesuré 5.76:1 ; scan-note/nojs 5.01:1 ;
  scan-label 4.51:1 — tous ≥ AA.
- « catalogue services à moitié » : les 10 services sont dans le DOM et
  rendus (10 rangées comptées).
- Hero 72svh « vide », footer hash/sha256, colonnes footer : états
  intentionnels documentés (75 §7, chantier 65).

## 7. Limites honnêtes (restent ouvertes, gouvernées)

- **Perception résiduelle de longueur/monotonie** : les VLM demandent
  encore « fusionner 05/08 », « réduire le hero », « tier recommandé » —
  arbitrages éditoriaux et design direction → protocole de clone, pas ce
  chantier (règle fondateur : pas de redesign ad hoc).
- Coque clair des pages publiques : migration d'étape documentée 59
  (cause racine connue, hors périmètre fondateur).
- Le « 100 % » visuel reste un horizon : murs objectifs verts, dette
  mesurée fermée, mais la barre humaine (3-5 lecteurs réels, brief-72 §1)
  reste à courir hors de l'agent.

## 8. Déploiement et vérification live (commit 8b841dd, push 22:2x UTC)

- Commit `8b841dd` poussé, badge GitHub **Verified (valid)** via l'API —
  clé de session 6EE58C35D4149897. Vercel a déployé en ~2,5 min.
- **Vérification structurelle live** (capture_live_76.py) : la production
  sert la version 76 — /platform : 7 rangées + 7 badges + 5 rangées
  services + 1 offer-strip ; /services : 10 rangées catalogue + bouton
  « Contact us now » ; /pricing : FAQ colonne unique 896 px centrée ;
  /pqc-assessment : FAQ 2×651 px ; 6 pages, **0 erreur JS, 0 image
  cassée**, 1 h1 partout. Captures : qa/chantier76/capture-live/.
- **Mur scan live** : **12/12** — scans réels harchsecurity.tech +
  github.com + google.com, chemin d'erreur, PDF %PDF-, mobile 375px
  zéro overflow. Preuve : qa/live_scan.json régénéré sur la production
  du 76.
- **Mur héros live** : **4/4** (EN/FR × desktop/mobile, CTA visibles,
  81 px desktop / 65 px mobile, zéro overflow). NOTE de protocole : la
  stratégie de chargement du mur passait de « networkidle » (jamais
  atteignable sur la home : les vidéos ambient en boucle émettent des
  requêtes de buffer en continu) à « load » + 2600 ms — le protocole
  établi de TOUTES les captures du repo. Les assertions sont inchangées.
- **Balayage VLM live** (6 pages de production) : notes 6,5 → 7,5
  (platform 7,5 ; services 7,5). Le défaut « bouton Under attack
  cassé » (icône chevauchant le libellé) était RÉEL et racine : les
  `.btn` sont split-cell (label obligatoirement dans `<span>`, cellule
  flèche `::after` absolue) — le bouton portait le libellé en texte
  brut depuis l'origine. Corrigé : `<span>Contact us now</span>`
  (commits de suivi, batterie repassée : build 13/13, e2e 37/37).
- Réfutées en live : « pop-up vidéo/newsletter en bas du hero » (rien
  dans le DOM — artefact de capture aplatie), « icône déborde » (w=230,
  h=43, aucun overflow une fois le span en place).

## 9. Suivi post-live (commits de fermeture)

- `scripts/test_live_hero.py` : stratégie de chargement alignée sur le
  protocole des captures (voir §8) — assertions identiques.
- Bouton incident : libellé encapsulé (`<span>`) — racine du « rendu
  cassé » vu par le VLM sur TOUTES les passes depuis le 67.
