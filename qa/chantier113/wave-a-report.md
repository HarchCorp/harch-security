# Chantier 113 — Wave A : la home, exceptionnelle (rapport d'implémentation)

> **Verdict VLM final : PASS — gel de la Wave A.** Revue indépendante du
> directeur artistique (VLM) sur captures réelles, 3 viewports.

## Ce qui a changé

| Zone | Avant | Après | Preuve |
|---|---|---|---|
| Carrousel « The signal » | **3 stills fibre quasi identiques** (dHash d=1–6, même clip vidéo) — perçu par le VLM comme « un bug de carrousel » | **3 visuels distincts et pertinents** : slide plein cadre = découpe wide dédiée (1920×768) de la couverture NIST (puce D-Wave) ; carte RSA = sa propre couverture ; carte « register » = archive B&W 1961 (salle machine, opérateur au teletype) | VLM PASS ; dHash des 3 visuels mutuellement distincts |
| Milieu de page | ~9 sections cartes/grilles consécutives (corridor beige, défaut VLM n°1 du before) | **2 interludes photographiques pleine page** : cryostat IBM System One en installation (après la 04 « contexte entreprise », avant les figures du labo) + câblage en baie (avant le CTA final) — respiration sombre entre zones claires | VLM : « casse cette séquence au bon endroit » ; « montée en tension correcte » |
| Sous-titre hero | 1.125rem — « saut d'échelle trop brutal » (VLM before) | 1.3125rem + max-width 40rem (desktop), 1.0625rem (mobile) | VLM mobile hero PASS |
| Monotonie pleine page | « 1–2 photos pour la page entière », « pas de variation d'échelle » | rythme reconnu : sombre → clair → signal → corridor clair → **sombre** → clair → **sombre** → CTA sombre — « une structure de page reconnaissable, pas un champ uniforme » | VLM final : PASS |

## Média acquis (Wave A — recherche menée en ordre de priorité, home d'abord)

| Fichier | Titre d'origine | Auteur | Licence | Placement | Pourquoi |
|---|---|---|---|---|---|
| `interlude-quantum.jpg` (+-960/-640) | [IBM Q System One (Fraunhofer) installation.jpg](https://commons.wikimedia.org/wiki/File:IBM_Q_System_One_(Fraunhofer)_installation.jpg) | IBM Research | **CC BY 2.0** | Interlude 1 (milieu de home) | Photographie documentaire réelle de l'installation d'un cryostat — le sujet est la menace qui rend la migration nécessaire ; distinct du hero (System Two) |
| `interlude-cabling.jpg` (+-960/-640) | [Server cable management - IMG 3545.jpg](https://commons.wikimedia.org/wiki/File:Server_cable_management_-_IMG_3545.jpg) | Jemimus | **CC BY 2.0** | Interlude 2 (avant CTA final) | La migration finit en travail physique — texture de baies/câbles, recrop VLM-guidé (poteau central exclu) |
| `signal-register.jpg` + `-card.webp` | [Dept of Agriculture Computer Room.jpg](https://commons.wikimedia.org/wiki/File:Dept_of_Agriculture_Computer_Room.jpg) (1961) | Warren K. Leffler (U.S. News & World Report) | **Public domain** | Carte « register » du carrousel | Esthétique d'archive B&W alignée à l'identité éditoriale — évoque registre et traçabilité |
| `blog-nist-8547-wide.jpg` (+-960) | [D-Wave Two 512 qubit Vesuvius chip.jpg](https://commons.wikimedia.org/wiki/File:D-Wave_Two_512_qubit_Vesuvius_chip.jpg) (découpe wide dédiée) | D-Wave Systems | **CC BY 2.0** | Slide plein cadre du carrousel (lien direct vers l'article) | Couverture de l'article en large — bande B (18–65 %) choisie par comparaison VLM A/B/C |

Pipeline : recherche API Commons (licences vérifiées via extmetadata) → 3
rounds → 13 candidats téléchargés → QC visuel VLM (notes 2–8/10) → 4
gagnants retenus (7–8/10) → crops VLM-guidés → re-QC → intégration.
Rejets documentés : Gold Cryostat (rendu CGI 6/10), NERSC technician
(2/10, snapshot), CERN Server 03 (7/10 mais lumière plate/claire),
CERN datacenter (4/10, panneaux touristiques), Dennis Jarvis Computer
Room (6/10, barrières encombrantes), USDA Preston TONED (8/10 mais
branding tiers « Clearfield »).

## Politique d'allocation — conformité

- **Zéro duplication arbitraire introduite.** Les 4 nouveaux fichiers sont
  chacun sur exactement 1 page (la home).
- Les cartes du carrousel affichent la couverture de l'article vers lequel
  elles pointent (NIST wide, RSA) — connexion éditoriale délibérée, clause
  « clear editorial reason » ; ce ne sont pas des réutilisations croisées.
- Les stills fibre (défaut n°1 de l'audit) **ne référencent plus aucune
  page** (`grep still-fiber dist/*/index.html` → 0). Ils subsistent comme
  fallback profond du hub blog (BLOG_IMG_CAT) — usage 0 page réelle.
- Intégrité post-vague : `test_build.sh` OK (358 pages · parité 178/178 ·
  sitemap 354 URLs 0 doublon · 13/13 URLs servies) ; **0 erreur console**
  aux 3 viewports EN + FR.

## Contrôles qualité VLM (résumé des 5 revues)

1. **Before** (thumb + hero + fiber) — défauts identifiés : monotonie,
   triple fibre « bug de carrousel », saut d'échelle hero.
2. **After zones** — carrousel PASS ; interludes FAIL (contraste) → correctifs
   CSS (scrim renforcé .88→.34, text-shadow, crédit .8, filtre photo .85).
3. **After round 2** — les deux interludes PASS.
4. **Mobile** — hero PASS, carrousel PASS, interludes PASS (positions
   vérifiées au Playwright : y=14196 / y=18630 à 390px).
5. **Final** — PASS pleine page, avant/après comparé côte à côte.

## Faiblesses restantes (reportées, non bloquantes)

- Tronçon « Laboratoire → api_ecdsa_p2 » : le plus creux visuellement —
  candidat Wave B.
- Les grilles des sections normatives (01–04) gardent une texture voisine —
  différenciation à considérer en Wave B/C.
- `lib-*` (9 fichiers, ~1,68 Mo) : orphelins revendiqués comme réserves —
  à arbitrer en fin de chantier.

## Gel de la vague

Commit signé Vitalcheffe : `feat(site — chantier 113 Wave A)` — la home est
gelée ; la Wave B (pages de navigation primaire) démarre sur cette base.
Récupérable : branche `chantier113-baseline` + tag du même nom
(empreinte dist pré-vague : `36f0353f2f3c5999`).
