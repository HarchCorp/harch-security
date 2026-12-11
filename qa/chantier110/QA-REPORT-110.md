# QA-REPORT-110 — Chantier 110 : cohérence de langue EN↔FR, bout en bout

Date : 2026-12-12 · Mandat : « Go continue working on the website delete every old thing » (suite)
+ **dump par le fondateur du contenu servi de la home EN** — le dump expose, noir sur
blanc, du texte FRANÇAIS dans la section « The chain, end to end » d'une page par
ailleurs 100 % anglaise (« Scans, inventaires, adapters — la base factuelle », « 87
actifs · 2 relations »…). Le 109 a fermé l'hygiène du dépôt ; le 110 ouvre l'axe que
l'outil du 108 ne pouvait pas voir : la fuite de langue dans l'autre sens.

## 0. Protocole

107/108 réutilisé à la lettre : baseline mesurée AVANT tout changement → audit
outillé → adjudication MÉTRIQUE de chaque allégation → correctif à la racine →
rebuild + re-mesure → VLM sur captures → batterie → commit signé + push PAT →
vérification sur la production.

## 1. Baseline (mesurée avant tout changement)

- `dist/en/index.html` sha256 **ecf1ad29ac1bc337…** (83 364 octets) == HTML servi sur
  harchsecurity.tech (état vérifié du 109) ; build déterministe confirmée par rebuild
  de contrôle byte-identique.
- Vue du défaut sur le live lui-même (dump du fondateur) : section « The chain, end
  to end » — 5 descriptions et 4 compteurs en français au milieu d'une page EN.

## 2. L'audit bidirectionnel — l'outil que le 108 n'avait pas

`eval108_parity.py` ne regardait qu'UN sens : mots anglais dans les pages FR. La
home EN servait du français sans qu'aucun outil ne puisse le détecter. Nouvel outil
`scripts/audit_lang110.py` :

- **sens manquant ajouté** : mots FR dans pages EN — deux tiers, tier « accents »
  (é/è/à/ç/ù/œ — très haute précision) et tier « mots fonctionnels » ;
- sens 108 repris (mots EN dans pages FR) avec allowlist de noms propres ;
- texte visible + `<title>` + meta description + og:title/og:description ;
- script/style/code/pre/kbd exclus.

Sortie : `qa/chantier110/lang_audit.json` (les deux sens, contexte de chaque hit).

## 3. Adjudication — chaque allégation tranchée par la mesure

### CONFIRMÉS (3 racines, 5 correctifs)

| # | Défaut | Racine | Preuve de confirmation |
|---|--------|--------|----------------------|
| 1 | Home EN : la section chaîne (5 étapes + compteurs) en FR | `viz87._STEPS` portait la description FR comme 4e élément et `chain_diagram(full)` faisait `desc if loc=="en"` → le FR des deux côtés ; `build_site._chain_facts` était FR inconditionnellement (seul orchestration était loc-aware) | grep : « la base factuelle », « Le registre des actifs cryptographiques », « 87 actifs » présents dans `dist/en/index.html` ; le dump du fondateur les montre sur le live |
| 2 | Home FR : libellés du graphe d'exposition en EN (« Quantum-exposed », « Not assessable »…) alors que le reste de la section est FR | `viz87.exposure_distribution` : la table `L` porte les libellés FR depuis le 87 (« Exposé au quantique », « Non évaluable »…) mais le code lisait `label, _, cls = L.get(...)` — l'élément EN, quel que soit loc. FR écrit, jamais branché | grep : les 6 libellés EN dans `dist/fr/index.html` ; `Not assessable` compté 1× sur la home FR |
| 3 | FR : « 37 work packages · un ordre, jamais un calendrier » — terme EN dans le SVG readiness, incohérent avec la légende de LA MÊME figure (« Disponibilité des 37 packages de migration ») | `viz87.readiness_bars`, branche FR | cohérence interne de la figure ; le site dit « packages » partout ailleurs en FR |
| 4 | Mobile 390 : figures du labo illisibles — texte SVG à **2,72 px effectifs** (exposure, viewBox 760) et ~4 px (readiness, viewBox 520) | le graphe est un SVG à viewBox fixe rétréci par la colonne ; aucune sortie mobile n'existait pour lui (le 92 en avait fait une pour la chaîne : `.chain-m`) | mesure Playwright : scale 0,302, police CSS 9 px → 2,72 px ; VLM : « étiquettes illisibles » |
| 5 | Desktop : compteurs du graphe d'exposition à **6,48 px effectifs** | `.viz text{font-size:9px}` user-units × échelle 0,719 | mesure + VLM (« compteurs illisibles ») |

### Réfutés par la mesure / adjudiqués non-défauts

- **fr/platform, 233 mots anglais** = notes d'artefact épinglé servies verbatim
  (« No taint/data-flow analysis… » lu dans `assessment/cbom/migration__reference.json`,
  clés enregistrées `no-dataflow`, `derivation-name-based` en presentation de donnée,
  prose FR autour) — règle du 108 « écart assumé » : traduire la preuve enregistrée
  serait la fabriquer. **Non corrigé, assumé.**
- EN blog CNDP : « Commission Nationale de contrôle de la protection des Données à
  Caractère Personnel » = nom propre d'agence cité dans un article EN.
- design-system.html : « clé », « Sécurité post-quantique »… = guide de style interne
  FR miroir — EN et FR byte-identiques sur ces chaînes, page noindex hors sitemap.
- glossary EN 42 boutons / FR 40 = boutons-lettres dérivés des initiales des termes
  réels de chaque langue (EN couvre H et T, FR non) — donnée, pas divergence.
- « solutions / services / pages / clients » sur pages EN = homographes anglais.
- VLM « 36 · 32 % » → le HTML dit **28 · 32 %** (mislecture de petite police).
- VLM « tags de l'étape 4 tronqués à droite » (mobile) → **0 overflow mesuré**
  (`scrollWidth ≤ clientWidth` sur les 5 étapes et leurs tags) ; c'est le pli du
  viewport, pas un rognage ; la barre CTA mobile est le composant sticky du site
  (présent sur toutes les pages, passé au 108).
- « Legacy / déprécié », « Quantum-safe », « build » = terminologie FR assumée du
  site (anglicismes standards, table L du 87).

## 4. Correctifs — à la racine, jamais en rustine

1. `viz87._STEPS` : le 4e élément devient la description **EN** (« Scans,
   inventories, adapters — the factual base. »…) ; `_FR_DESC` continue de porter la
   FR — le branch `desc if loc == "en"` devient correct pour la première fois.
2. `build_site._chain_facts` : loc-aware, aligné sur le libellé canonique de la
   salle des instruments (`palantir107.iso_scene`) — « 87 assets · 2 relations »,
   « 18 impacts · 173 paths », « 69 constraints · 37 packages » côté EN, français
   inchangé côté FR.
3. `viz87.exposure_distribution` : `l_en, l_fr, cls = L.get(...)` ; `label = l_en if
   loc == "en" else l_fr` — les libellés FR du 87 sont branchés, la donnée ne change
   pas (compteurs, `data-viz-filter` = clé enregistrée inchangée, aria-label FR déjà
   correct).
4. `viz87.readiness_bars` : FR « 37 **packages** · un ordre… » (cohérent avec la
   légende de la même figure).
5. Lisibilité mobile des figures : **le procédé du récit chaîne (92)** — sous
   640 px, les SVG exposure/readiness sont masqués et la même information vit dans
   une liste `.viz-m` lisible (14,4 px), **avec barres proportionnelles reprenant
   les couleurs réelles des classes** (err/ok/ink-3/paper-3) : la nature graphique
   de la section survit au mobile. Portée `#figures` uniquement — aucun autre viz
   du site n'est touché. Le 3e graphe (dépendance, viewBox 112) reste visible : il
   grossit au mobile (×2,05) et reste lisible.
6. Desktop : `svg.viz--exposure text{font-size:12px}` → compteurs et libellés à
   8,63 px effectifs (étaient 6,48) — géométrie inchangée, **0 débordement mesuré**
   (getBBox : le libellé le plus long finit à ≤ 216 unités, la colonne est 0–218 ;
   compteurs ≤ 758/760).

## 5. Preuves d'acceptation (re-mesurées après correctifs)

- **Byte-scope** (rebuild de contrôle vs baseline propre) : 334 pages comparées —
  **332 changées uniquement par la signature d'intégrité footer** (sha256 embarqué,
  mécanisme 105 — le CSS a changé, la signature suit), **0 page avec autre
  contenu** ; `en/index.html` et `fr/index.html` seuls changements de contenu ;
  `dist/assets/css/main.css`. Les 334 autres pages : zéro contenu altéré.
- **VLM ×4 captures** (`qa/chantier110/captures/` + `vlm/`) :
  - `en-chain` (desktop) : « **100 % EN** », 5 étapes complètes, compteurs anglais lus ;
  - `en-chain-m` (390) : « 100 % EN », « rien de rogné latéralement » ;
  - `fr-figures` (desktop) : libellés FR, compteurs lus (28 · 32 %, 5 · 6 %, 4 · 5 %…),
    6 barres visibles ;
  - `fr-figures-m` (390) : « compteurs et libellés lisibles sans zoom », barres
    différenciables — l'anomalie « aucune barre visible » du premier passage est fermée.
- **Mesures DOM** (Playwright) :
  - exposure mobile : 2,72 px → liste 14,4 px, SVG masqué, barres [73, 14, 11, 90, 5,
    37] px ∝ [32, 6, 5, 39, 2, 16] % ;
  - exposure desktop : 6,48 → 8,63 px effectifs, 0 débordement (6 lignes) ;
  - chain mobile : 0 overflow (5 étapes + tags).
- **Batterie** : `bash scripts/test_build.sh` → **OK** (336 pages · parité 167/167 ·
  sitemap 332 URLs 0 doublon · 13/13 URLs servies).
- **Audit final** (`qa/chantier110/lang_audit.json`) : plus aucune fuite réelle dans
  aucun sens — résidus = homographes (services/solutions…), noms propres d'agences
  (CNDP, Office of the National Cyber Director), guide interne noindex, et les notes
  d'artefact verbatim de fr/platform (écart assumé du 108).

## 6. Comptes VLM (transparence de la boucle)

≈ 15 allégations VLM sur les 8 passages (2 passages × 4 captures) — **3 confirmées
par mesure** (lisibilité mobile, compteurs desktop, « aucune barre au mobile »),
**12 réfutées ou adjudiquées non-défauts** (détail § 3). Aucun correctif motivé par
une allégation non mesurée.

## 7. Emplois du VLM — citations

- dump fondateur : « The chain, end to end / 1 Discovery / Scans, inventaires,
  adapters — la base factuelle. / 2 CBOM / Le registre des actifs cryptographiques… »
  (contenu EN servi avec la section chaîne en FR) ;
- VLM `fr-figures` : « Graphe à barres : 6 classes présentes avec barres visibles et
  compteurs lisibles : Exposé au quantique — 28 · 32 %… » ;
- VLM `fr-figures-m` : « Les libellés et les compteurs sont lisibles sans zoom… les
  couleurs (rouge, gris, vert) sont différenciables. »

## 8. Déploiement (orchestrateur)

- Commit signé Vitalcheffe **2eb8b35** (18 fichiers, +2 761/−11) — clé de
  signature GPG renouvelée : l'ancienne (354692DC5424331C) a été perdue avec le
  recyclage du sandbox ; nouvelle clé ed25519 **3E86F6C8**, même identité
  Vitalcheffe <amineharchelkorane5@gmail.com>, bonne signature vérifiée
  (`git verify-commit HEAD` → « Good signature »). Clé publique exportée :
  `download/vitalcheffe-signing-key-2026-12-12.asc` (à enregistrer sur GitHub
  pour restaurer les badges « Verified »).
- Push PAT → main (1404cef..2eb8b35) — déploiement Vercel déclenché.

## 9. Preuves d'acceptation live (post-push 2eb8b35) — VERDICT LIVE : PASS

Fetch direct de la production (~75 s après le push) :

- **`/en/` HTTP 200** : section chaîne EN — « the factual base », « 87 assets ·
  2 relations », « 18 impacts · 173 paths », « 69 constraints · 37 packages »
  tous présents ; **0 fuite FR** (« la base factuelle », « 87 actifs · 2
  relations », « les faits évalués », « Approbations gouvernées » : 0 occurrence
  chacun — le défaut du dump fondateur est FERMÉ SUR LE LIVE).
- **`/fr/` HTTP 200** : « Exposé au quantique », « Non évaluable », « Legacy /
  déprécié », « packages · un ordre, jamais un calendrier » présents ; listes
  `.viz-m` (repli mobile) servies ; **0 fuite EN** (« Not assessable »,
  « Quantum-exposed », « Unclassified » : 0 occurrence chacun).
- **Empreintes du HTML servi** : sha256 `6d55cac8c80b736d` (/en/) ·
  `a1f11d84575066b4` (/fr/) — le diff contre le build local est **exclusivement
  les références d'assets fingerprintées** (buildCommand Vercel :
  `/assets/cache/main-422ce093ed.css`, `main-35bc44ef76.js`, og-image re-hachée)
  — 4 lignes de références, **zéro différence de contenu** (vérifié par diff
  ligne à ligne).
- **CSS servi** : `/assets/cache/main-422ce093ed.css` HTTP 200 (159 820 o),
  contient les règles 110 (`.viz-m-b` + `svg.viz--exposure text{font-size:12px}`
  — 6 marqueurs). **JS servi** : `/assets/cache/main-35bc44ef76.js` HTTP 200.
