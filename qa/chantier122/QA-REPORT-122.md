# CHANTIER 122 — RAPPORT QA

**Mandat fondateur** : « BUILD THE MEMORY OF THE CRYPTOGRAPHIC ESTATE. Make
the history genuinely useful, make changes understandable, give customers a
compelling reason to return regularly. Be ambitious, but remain completely
honest about what is operational, what depends on unavailable infrastructure,
and what is only planned. »

Date : 2026-12-21/22 · Repo : HarchCorp/harch-security · Déployé par push `main`.
Commit : voir `git log` — 100 % signé Vitalcheffe <amineharchelkorane5@gmail.com>.

## 1. Ce que le Recensement est devenu : un produit qui se souvient

Le Compte Recensement passe d'un inventaire statique à **la mémoire du parc
cryptographique** — un produit qu'on revisite, pas qu'on oublie :

- **Coffre v2** (`harch.census.v1`, migration v1→v2 sans perte à la lecture) :
  `last_visit`, `journal[]` (≤150), `score_history[]` (≤120 jours), et par
  hôte `history[]` (≤30 mesures) + `tag` (mode MSP).
- **Moteur de diff** : chaque mesure traverse le pipeline
  historique → diff → journal → score → rendu. Le diff écrit des événements
  humains et localisés : renouvellement (+N jours), expiration avancée
  (-N jours), certificat EXPIRÉ, hybride PQ perdu/gagné, changement TLS,
  changement d'émetteur, constats QV montée/descente, scan qui échoue,
  redevient joignable, hôte ajouté/retiré.
- **La ronde** : à l'ouverture de la page, les mesures de plus de 7 jours
  sont re-scannées automatiquement (≤8 par visite, séquentielles, statut
  visible). **À la fin de la ronde, le bandeau « depuis votre dernière
  visite » se recalcule sans rechargement** — le fil rouge du chantier,
  prouvé par l'E2E (le bandeau passe de « Nothing changed » à « 1 host
  changed » SANS reload).
- **Le bandeau du matin** : ce qui a changé depuis la dernière visite
  (hôtes modifiés / expirent sous 30 jours / expirés / hybrides PQ perdus —
  uniquement les cellules qui ont un fait vrai à dire).
- **La tendance deux courbes** : un point par jour, SVG inline sans
  dépendance — pression QV (ambre) ET couverture PQ (vert), légende
  localisée, rétrocompatible avec les coffres antérieurs (segment absent,
  pas de fausse ligne).
- **Les tiroirs d'historique** : par hôte, les 6 dernières mesures horodatées
  avec l'écart de jours, l'étiquette, et le lien vers le rapport citable
  (jeton HMAC du chantier 121).
- **Le rapport de parc HTML autonome** (l'artefact de gouvernance) : document
  standalone imprimable — chiffres, tendance, journal, tableau des mesures,
  ligne « comment lire le verdict » et méthodologie — pour la hiérarchie ou
  l'auditeur.
- **Le mur-facturation** : au 6e hôte, demande d'activation de bloc
  (topic `block` via /api/lead) — dernier kilomètre du revenu sans formulaire
  de paiement, le fondateur facture par e-mail.
- **i18n complet** : verdicts, journal, bandeau, ronde, tendance, mur —
  EN et FR (le coffre reste neutre en langue, un opérateur peut basculer
  sans rien perdre).

## 2. Honnêteté d'infrastructure (demandée explicitement)

| État | Quoi |
| --- | --- |
| **Opérationnel** | La ronde locale (re-scans à l'ouverture de la page), le journal, l'historique, la tendance, le bandeau, les étiquettes, tous les exports (.ics dans VOTRE calendrier — fonctionne même si tous nos serveurs tombent), le rapport de parc, le mur. |
| **Phase 2, documentée** | La planification serveur (re-scans planifiés sans ouvrir la page) et les alertes e-mail — nécessitent stockage serveur + SMTP (infra non disponible aujourd'hui). Dite sur l'écran (note sous la ronde), au moment de la création du compte (consentement explicite), et dans la FAQ. |
| **Jamais prétendu** | Le coffre est local au navigateur (export/import pour voyager) — « privacy-first est une fonctionnalité, pas une excuse ». Aucune donnée de parc ne quitte le navigateur. |

## 3. Défauts réels trouvés et corrigés pendant la QA (le travail honnête)

1. **Panneau de reprise cassé (chantier 118, les deux langues)** : `cont_d`
   manquait au payload du JS de /account — « Cannot read properties of
   undefined » ; l'opérateur revenant ne voyait jamais son e-mail dans le
   panneau. Trouvé par l'E2E (console FR), corrigé, testé (panneau visible
   avec l'e-mail, EN+FR).
2. **Verdict mensonger en cas d'échec de scan** : un hôte injoignable
   s'affichait « no migration pressure » (le badge tombait sur `ok` par
   défaut). Corrigé : un échec = « not measured » ; le journal note l'échec,
   l'historique le garde.
3. **3 liens morts en FR sur /pqc-scan (chantier 120, en production)** :
   la page FR liait vers des slugs français de comparaison alors que les
   pages sont publiées aux slugs EN (sitemap + fichiers d'accord). Corrigé
   — libellés français conservés, cibles réelles.
4. **Sommaire flottant (nav.toc) qui recouvrait les boutons Re-scan/Remove**
   des premières lignes du tableau (allégation VLM CONFIRMÉE au DOM :
   intersection 54×28 px) — le sommaire est un outil de lecture ; les écrans
   d'application noindex l'excluent désormais.
5. **Chemin interne du dépôt fui sur écran public** : la note de
   confidentialité affichait « docs/CHANTIER-118/A2Z-MAP.md » — remplacée par
   le chemin publié (/get-started), EN+FR.
6. **Verdicts non localisés** : les badges du tableau étaient codés en dur
   en anglais — corrigés (S.dv_qv/dv_ok/dv_na), gate E2E FR ajoutée.

**Réfuté par mesure (protocole maison)** : « contraste illisible de la
section privacy » (VLM) — mesuré au DOM : corps 15,12:1, note 4,59:1 —
WCAG AA atteint (scripts/measure_contrast_122.py). Enregistrée, pas masquée.

## 4. Comprendre les mesures (le cas mixte dit en une ligne)

harchsecurity.tech négocie l'hybride PQ (X25519MLKEM768) ET porte un
certificat RSA vulnérable au quantique — le cas d'école du produit depuis le
chantier 38. L'audit VLM du digest le lisait comme une « incohérence ».
Corrigé par UNE ligne explicative (« le verdict compte la couche certificat ;
l'échange de clés est mesuré indépendamment ») : sur l'écran du parc (sous
le score) ET dans le rapport de parc (sous le tableau).

## 5. Vérification (commandes → résultats)

- `python3 site/src/harch/build_v4.py` → exit 0, **462 pages HTML**, JS du
  parc `node --check` OK EN+FR (scripts workbench `_122`).
- `bash scripts/test_build.sh` → exit 0 : parité EN/FR 230 fichiers, sitemap
  454 URLs / 0 doublon, 29/29 URLs servies, **OK**.
- `python3 scripts/audit_dist.py dist` → **462 fichiers, Aucun problème**
  (l'audit marque-parasite ignore désormais le code des <script> — le
  contenu rendu reste couvert ; changement documenté dans le script).
- `python3 scripts/qa122_estate.py` (serve_with_api + Chromium, VRAIS
  modules API) → **46/46 checks, 0 erreur console** : redirection sans
  coffre, signup → estate, bandeau première visite, scan intercepté →
  tableau/journal/score, renouvellement (+56 j) → journal + tiroir (2
  mesures, delta), **scan RÉEL de harchsecurity.tech (74 j, X25519MLKEM768)
  sans interception**, verdict propre, étiquette → filtre → retour,
  tendance 2 courbes + légende, bandeau « 1 host changed », 3 exports
  téléchargés et inspectés (digest/CSV/ICS), mur au 6e hôte + demande de
  bloc (topic=block dans le payload), **ronde : hôte périmé semé → re-scan
  auto → journal « expiration avancée » → bandeau mis à jour SANS
  rechargement**, parcours FR complet (verdicts, journal, bandeau, note,
  légende, mur).
- `python3 scripts/test_api_lead.py` → **24/24** (+ topic=block, topic=signup).
- `python3 scripts/test_api_scan.py` → **43/43**.
- `python3 scripts/test_api_report.py` → **82/82**.
- `python3 scripts/capture_122.py` → 8 captures (1440 + 390), coffre peuplé
  de **5 mesures TLS réelles** (harchsecurity.tech, github.com, google.com,
  www.cloudflare.com, wikipedia.org), fixtures antérieures documentées pour
  2 hôtes (renouvellement + hybride PQ gagné écrits par la ronde contre les
  mesures réelles du jour), **0 erreur console**.
- `python3 scripts/vlm_122.py` → **8/8 PASS, 0 bloquant, 0 a_corriger**
  (3 itérations de boucle capture→audit→fix : fold, pleine page, tiroir,
  mur, digest, FR, reprise, mobile).

## 6. Fixtures — disclosure

Les captures et l'E2E utilisent des états antérieurs semés (2 hôtes : mesure
à J-60/j-12) pour que le moteur de diff écrive des événements contre les
mesures réelles d'aujourd'hui, et 4 points de tendance historiques. **Aucune
donnée semée n'existe sur le site en production** — le coffre est local au
navigateur de l'opérateur ; ces fixtures vivent uniquement dans les
navigateurs de test. Les valeurs des captures (jours, verdicts, X25519MLKEM768)
sont des mesures réelles effectuées en direct.

## 7. Vérification live (post-push 711164f + e50436d) — FAITE

- **qa122_live.py → 20/20 checks, 0 erreur console sur production** : signup
  live → 5 SCANS RÉELS de production (harchsecurity.tech, github.com,
  google.com, www.cloudflare.com, wikipedia.org) → note de phase 2 +
  ligne deux couches présentes → états antérieurs semés → LA RONDE
  re-scanne en live (« 2 hosts re-measured ») → journal écrit par les scans
  de production (« certificate renewed » ×2, « PQ hybrid gained ») → bandeau
  « Since your last visit / 2 hosts changed » → exports digest + CSV
  téléchargés et inspectés (titre, journal, ligne deux couches) → mur au 6e
  hôte + demande de bloc → parcours FR complet (verdicts, journal, note).
  Le canal /api/lead est intercepté dans ce test pour ne pas polluer les
  leads réels (la validation serveur de topic block/signup est couverte par
  test_api_lead.py 24/24).
- **Les 3 liens comparaison FR vivants** : /fr/compare/ssl-labs-alternatives,
  pqc-readiness-checkers, tls-ssl-checkers → 200 ×3, et /fr/pqc-scan pointe
  désormais aux URLs servies (plus aucun slug FR mort).
- **Captures LIVE (capture_122_live.py)** : 3 scans réels + journal écrit par
  la ronde contre les mesures du jour, 0 erreur console, dump DOM au moment
  de la capture (dom-at-capture.json).
- **VLM live → 4/4 PASS** (fold, pleine page EN, pleine page FR, mobile) —
  2 itérations de boucle. Deux allégations réfutées par mesure au passage :
  (1) « bandeau 38 d vs tableau 35 days » — le dump DOM prouve strip 38 ==
  tableau « 38 days · Jan 27 » == coffre 38 == min(74, 38, 54), lecture
  VLM erronée du chiffre ; l'invariant bandeau↔tableau est désormais un
  gate E2E permanent (47/47) ; (2) « coquille QUANTIQUÉ dans le badge FR » —
  le texte DOM est asserté mot à mot par l'E2E, rendu en majuscules par la
  feuille de style.
- **Un défaut réel trouvé par le VLM live et corrigé (r3, e50436d)** :
  « 1 hôtes ont changé » → formes singulières EN+FR pour les 4 cellules du
  bandeau (« 1 host changed », « 1 hôte a changé ») — déployé et re-vérifié
  (VLM live 4/4 après le fix).
