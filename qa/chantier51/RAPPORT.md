# Chantier 51 — le CTA primaire revient au hero de l'accueil (2026-12-05)

Décision design-owner exécutée sous mandat d'autonomie. Constat d'origine :
l'audit VLM du site vivant (`qa/vlm_audit_2026-12-05.md`, chantier 45) —
« Hero sans CTA primaire — confirmé critique » — ouvert depuis les chantiers
33/34 ; la cause était une règle v23 (SCR-004) qui masquait le CTA en CSS
desktop (`display:none` ≥1050px).

## Ce qui a changé

1. **CSS** (`main.css`) : à ≥1050px, `.hero-cta` n'est plus masqué ;
   `hero-proof`/`hero-links` restent masqués (minimalisme de la référence
   préservé pour les éléments non interactifs). Centrage `justify-content:center`
   pour la composition centrée v23.
2. **Entonnoir** (`build_site.py`) : les CTA du hero portent désormais le
   chemin d'argent vivant — primaire `/pqc-scan` (« Scan one endpoint free » /
   « Scanner un point de terminaison », famille d'étiquettes de l'offre),
   secondaire `/pqc-assessment` (« PQC assessment — published fees » /
   « Évaluation PQC — tarifs publiés »). Les anciennes cibles (démo du
   programme en développement + produits) restent servies par le CTA acide de
   la navbar et les sections de page.

## Mesures (protocole de clonage §2 — l'outil, jamais l'œil)

`scripts/measure_hero_cta.py` (calibre avant/après, 1440×900 + 390×844, EN+FR,
évidence JSON + PNG dans ce dossier) :

| Appareil | Avant | Après |
| --- | --- | --- |
| Desktop 1440 EN | CTA `display:none`, boutons 0×0 | **VISIBLE**, 2 boutons 81px, une ligne chacun |
| Desktop 1440 FR | CTA `display:none` | **VISIBLE**, 2 boutons 81px |
| Mobile 390 EN | visible (65px empilés) | visible (65px), nouvelles cibles |
| Mobile 390 FR | visible | visible, nouvelles cibles |

- **Famille respectée** : les boutons mesurent 80,8px de haut — identiques au
  pixel aux heroes internes (`/pqc-assessment`, `/pqc-scan`, `/pricing`
  mesurés 80,8px). L'unification du système CTA (backlog VLM n°9) est obtenue
  par construction.
- **Géométrie vérifiée au DOM** (après passe VLM) : overflow horizontal 0px
  aux deux tailles, décalage du centre de la rangée +0px, un seul bouton par
  ligne, écart sous-titre→CTA 32px, gap 12,8px.

## Passe VLM + recoupement DOM (méthode chantier 45/50)

Deux audits VLM (EN/FR desktop, `vlm-*-desktop.json`) : boutons lisibles,
une ligne, aucune collision (titre/sous-titre/widget blog/navbar), composition
centrée confirmée. Deux affirmations VLM **réfutées au DOM** comme artefacts
de capture : « bouton secondaire coupé au bord droit » (overflow mesuré 0px ;
rangée 316→1124 à 1440) et « rangée décentrée » (décalage du centre +0px,
mesuré). Observation réelle conservée au backlog : le filet (`hairline`)
du bouton outline reste discret sur les zones claires de la vidéo — traitement
outline constant sur tout le site, pas de correction ad hoc (protocole).

## Garde e2e permanente

`e2e_chantier30.py` — nouvelle section « hero-cta » exécutée sur LES DEUX
appareils (desktop + mobile) et les deux locales : CTA visible (display,
opacity ≥ 0,99, dans l'écran), exactement 2 boutons, primaire → `/pqc-scan`,
secondaire → `/pqc-assessment`, étiquettes exactes, hauteurs dans la famille
mesurée (70–90px desktop, 55–90px mobile). La classe du bug (display:none
desktop) ne peut plus repasser une garde.

## Vérifications complètes (avant commit)

- `test_build.sh` : 302 pages, parité EN/FR 150/150, sitemap 300 URLs/0
  doublon, 11/11 URLs — OK.
- `e2e_chantier30.py` : **106/106** (était 104 ; +2 = la nouvelle garde ×
  2 appareils).
- `audit_dist.py` : aucun problème (302 fichiers).
- Capture + VLM : ci-dessus.
