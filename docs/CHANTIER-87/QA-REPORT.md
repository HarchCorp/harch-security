# QA-REPORT — chantier 87 : la validation, exécutée (2026-12-09)

> Protocole inchangé depuis 85 : les faits DOM arbitrrent, le VLM ne voit
> fiable que le viewport, les allégations sont vérifiées avant correction,
> aucune condition de test n'est manipulée. Batteries reproductibles ;
> commandes exactes dans /proof.

## 1. Batterie de build (rejouable)

```
python3 site/src/harch/build_v4.py   → 334 pages, 0,3 s
bash scripts/test_build.sh          → parité EN/FR 167/167 fichiers
                                      sitemap 332 URLs, 0 doublon
                                      13/13 URLs servies
                                      design-system + pages critiques OK
```
332 URLs = 330 précédentes + /proof × 2 locales.

## 2. Batterie E2E navigateur (exécution réelle)

| Suite | Résultat | Notes |
|---|---|---|
| `scripts/e2e_chantier30.py` | **109/109** | aucune régression 30→86 |
| `qa/chantier85/e2e_interactions_85.py` | **96/96** | contrat M1 étendu à la pagination 87 (28 matchs/20 visibles/page 2 = 8 ; 87 matchs/5 pages) ; M2/M3/M4 intacts |

## 3. Faits DOM (qa/chantier87/dom_facts_apres.json)

27 pages × 2 viewports (desktop 1920 / mobile 375) :
- **overflow horizontal : 0 px partout** (54 chargements) ;
- **console : 0 erreur** ;
- couche v26 vivante : home 110 éléments v26, get-started 44, /proof 26
  (EN+FR), scan 17, algorithms 6, products 7, platform/method/timeline.

## 4. Captures + VLM (qa/chantier87/audit/ + vlm/)

17 captures d'états (terminal joué, chaîne, salle, figures, proof,
wizard répondu, verdict ouvert, table triée, timeline, mobile, FR).
VLM : 10 analyses structurées, **deux boucles de correction**.

### Boucle 1 — défauts réels corrigés à la racine (5)

1. **TableExplorer : le tri triait le tableau JS sans réordonner le DOM**
   (première ligne inchangée après clic) → `tbody.appendChild` par ligne
   triée ; vérifié asc 32→7 856 / desc 7 856→32.
2. **Compteur de la distribution rogné** (débordement texte mesuré
   27 px > viewBox 660) → W 760 + bar_max W−330 ; re-mesuré : 0 px.
3. **Libellés timeline tronqués aux mots** (« Quantum-vulner… ») →
   libellés sur 2 lignes, coupe aux espaces (puis trait d'union) ;
   re-vérifiés mot-entier.
4. **Flèches de la chaîne invisibles** → markers 9 + stroke 2.
5. **Indicateur de tri absent de l'en-tête** (la classe .v26-sort n'était
   pas dans le HTML) → span ajouté + état aria-sort stylé.

### Allégations VLM réfutées par les faits DOM (2)

- « La section chaîne est entièrement absente » — artificat de cadre :
  la capture visait #chain ; la section existe (5 étapes à y=2 643,
  vérifiées). La capture suivante la montre.
- « Le formulaire du scan est absent du hero » — DOM : présent, top
  515 px, visible (la position mesurée 84 inchangée). Le VLM a mal lu
  le cadre.

### Mineurs acceptés (documentés, non bloquants)

Bande sous le hero home (~200 px de respiration voulue) ; titre de
section /proof partiellement sous l'en-tête collant dans la capture
(artefact scrollIntoView) ; points du wizard discrets (améliorés :
1 rem + halo actif) ; alignement des colonnes du terminal (espacement
monospace, esthétique).

## 5. Échantillon de vérifications d'interaction (exécution réelle)

- Terminal home : joue 7 lignes enregistrées → état `done` ; bouton
  replay redémarre (re-testé au clic).
- Wizard get-started : 4 réponses → « assessment · 5 scan · 4 » chips
  cliquables ; recompte = matrice publiée.
- M1 : filtre quantum-exposed → compteur « 28 / 87 · quantum-exposed ·
  1/2 », 20 visibles, page 2 → 8 ; reset → « 87 / 87 », 5 pages.
- Table algorithms : tri bytes asc/desc vérifié par lecture du DOM.
- /proof : sha256 affichés = PINS du manifeste (mêmes valeurs que le
  build vérifie).

## 6. Ce que cette batterie ne prouve pas

Lighthouse avant/après n'a pas été rejoué ce chantier (la comparaison
équitable exige les conditions mesurées de 66 — en file) ; les familles
non touchées (solutions, industries, services, blog) gardent leur
validation 84/85, non re-validées visuellement ici ; la validation
production est conduite séparément au mur 5 (RAPPORT-87 §terrain).
