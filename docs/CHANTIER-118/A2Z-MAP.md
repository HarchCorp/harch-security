# CHANTIER 118 — LA CARTE A→Z DU PARCOURS CLIENT

> Mandat fondateur : « concentre-toi sur un seul produit, rends les arguments
> réels — pas des arguments bêtes, des arguments qu'on doit créer. Pourquoi mes
> taux et prix sont affichés ? C'est à toi de décider. On doit se concentrer
> sur un type de compte. Comment tout se gère de A à Z — la connexion, la
> première connexion, la création de compte, le marketing, tout. Il faut
> créer une map, cartographier la zone, puis dessiner le chemin par lequel on
> les fait passer — c'est nous qui les guidons, sur le meilleur chemin pour
> nous, pour notre entreprise. »

Ce document EST cette carte. Rien ne s'implémente qui n'est pas tracé ici.
Les quatre rapports de recherche (subagents, 2026-12-21) vivent dans
`/home/z/my-project/harch-seo/` (GEO/LLM, SEO programmatique, mots-clés,
comptes/pricing) — leurs conclusions sont intégrées ci-dessous, pas recopiées.

---

## 1. LE DIAGNOSTIC — la zone cartographiée (avant de travailler)

### 1.1 Ce qui existe aujourd'hui (mesuré)

| Actif | État | Constat |
|---|---|---|
| Site 336 pages EN/FR, build déterministe | **vivant** | déployé sur Vercel via push `main` |
| Scanner TLS post-quantique gratuit (`/pqc-scan`) | **vivant** | 1 poignée réelle, no signup, JSON réel, CSV parc (chantier 41) |
| API `scan.py` / `lead.py` / `report.py` | **vivant** | scan = `scan_host()` réutilisable ; lead = stockage Blob/log + relais GitHub optionnel |
| Évaluations PQC à tarifs publiés (`/pqc-assessment`) | **vivant** | Baseline 1 900 € / Estate 4 900 € / Regulated 12 500 € HT |
| Page `/pricing` | **déficient** | les prix existent MAIS vivent sous le repli du hero plein écran → l'acheteur voit « PUBLISHED FIXED FEES » et AUCUN chiffre au premier viewport (audit VLM 2026-12-21) |
| Compte utilisateur | **inexistant** | aucune création de compte, aucune première connexion, aucun tableau de parc |
| Fil d'Ariane `/pqc-scan` | **déficient** | « Home / Pricing » sur une page gratuite — confusion constatée par VLM |
| SEO technique | **partiel** | hreflang + sitemap corrects ; pas de llms.txt, pas de JSON-LD `SoftwareApplication`, robots.txt sans politique de crawlers IA |
| Surface programmatique | **inexistant** | aucun rapport public indexable, aucun profil d'hôte, aucun index mesuré |

### 1.2 Les canaux d'entrée (le terrain)

1. **Google EN** — SERP TLS/PQC dominées par des outils vieillissants (SSL Labs),
   des listicles et du lead-gen enterprise (DigiCert). Gagnable par un outil
   gratuit frais + angle PQC (rapport 03, §1).
2. **Google FR** — l'asymétrie : « scanner tls gratuit », « vérifier certificat
   ssl », « outil post-quantique » → top 10 majoritairement anglophone, pages
   personnelles, aucun outil FR natif. **C'est la porte la plus faible du
   marché : #1 possible en semaines, pas en mois** (rapport 03, §5).
3. **Les LLMs (ChatGPT/Gemini/Claude/Perplexity)** — une recommandation naît
   de 3 couches : corpus d'entraînement, index RAG, fetch à la demande. Il
   faut exister dans les trois (rapport 01). Perplexity cite Reddit dans
   ~68 % des réponses ; Google ne lit PAS llms.txt (le publier quand même :
   coût ~0, gain marginal).
4. **La boucle des rapports publics** — chaque scan partagé = une page
   publique « scanné gratuitement avec Harch » → re-entry SEO + backlinks
   (le modèle krillion.io demandé par le fondateur, rapports 01 §3, 02 §3).
5. **Les annuaires gratuits** (AlternativeTo, SaaSHub, Uneed, Peerlist,
   European Alternatives, Korben FR) — chaque fiche = citation tierce que
   les LLMs et Google pondèrent (rapport 01, §2).

### 1.3 La douleur validée (le carburant — corpus Reddit, 62 fils)

- Les certificats qui expirent = pannes visibles + blâme personnel :
  « outage de 4 heures, 12 000 $ de perte » ; « c'est TOI qui es au
  courant à 2 h du matin ».
- L'inventaire est le vrai problème : « 600 certificats dans un Excel » ;
  « personne ne sait qui possède quel certificat ».
- Le marché CLM est bimodal : **« 100 000 $/an ou un tableur »** —
  Keyfactor/Venafi excluent les petites équipes ; le tableur casse.
- « We will pay » — paiement exprimé pour une fix à 500 $ : la volonté de
  payer existe sous le seuil enterprise.

### 1.4 La position concurrentielle (la carte des forces)

| Concurrent | Prix | PQC | Signup | FR | Faiblesse exploitable |
|---|---|---|---|---|---|
| SSL Labs | gratuit | non | non | non | design figé ~2010, résultats bloqués à l'indexation (robots.txt, rapport 02 §1) |
| ImmuniWeb | freemium | partiel | oui | non | lead-gen, marketing d'angoisse |
| UptimeRobot & co | gratuit/cheap | non | oui | non | expiration = feature annexe, pas le métier |
| Keyfactor/Venafi | ~100 k$/an | oui | oui | non | écarte les petites équipes |
| Red Kite | introuvable | non | oui | non | le créneau « TLS posture indépendant » est ouvert (rapport 04) |

**Le vide que nous occupons** : outil gratuit sans inscription + PQC (donnée
que personne n'affiche) + bilingue natif + prix publiés. Personne ne cumule
ces quatre attributs.

### 1.5 Les déficits constatés à corriger (audits VLM live 2026-12-21)

1. Prix invisibles au premier viewport de `/pricing` (le hero plein écran
   les cache — pas absents : cachés).
2. Aucun compte : le visiteur ne peut pas « garder » son scan → pas de
   chemin vers le revenu récurrent.
3. Fil d'Ariane `/pqc-scan` → « Pricing » : incohérent avec « FREE SCAN ».
4. Bascule langue ambiguë (VLM lit « FR » comme un état actif alors que le
   contenu est EN — c'est le sélecteur, pas un statut).
5. CTA hero absent de la home (le GET STARTED vit dans le header seul).

---

## 2. LA DÉCISION — ce que je décide (autorité donnée par le fondateur)

### 2.1 UN type de compte : le **Compte Recensement** (Census account)

Un seul type. Pas de matrice Free/Pro/Enterprise. Un opérateur, un parc,
un compteur d'hôtes.

| Champ | Valeur |
|---|---|
| Identité | email + consentement (création 60 s, aucune carte). AUCUN mot de passe : un coffre local n'est pas un coffre-fort de banque — pas de théâtre de sécurité (dit tel quel sur la page) |
| Contenu | le parc : liste d'hôtes scannés + mesures (expiration, verdict PQC, TLS, émetteur) |
| Capacités | re-scan à la demande, export CSV (existant), export calendrier `.ics` (D-30/14/7/1), rapports partageables, suggestions de sous-domaines (crt.sh) |
| Mur unique | **le 6e hôte surveillé**. Aucun gating de fonctionnalités : tout est inclus, seul le compteur compte. |
| Stockage | **coffre local chiffré par le navigateur** (localStorage) + export/import de fichier de parc signé. Le parc ne quitte JAMAIS la machine de l'opérateur sans son geste explicite. La création de compte produit aussi un enregistrement serveur minimal (email, horodatage) via `api/lead.py` existant → le fondateur sait qui ouvre un compte. Phase 2 documentée (§5.4) : sync serveur quand Blob est configuré — le chemin ne change pas. |

**Pourquoi ce compte est le bon** : le client du corpus Reddit est un
opérateur seul (admin sys, ingé MSP) qui veut arrêter de gérer un tableur.
Un compte = un parc = un compteur. C'est aussi le compte qui nous rapporte
le plus : le compteur croît avec la découverte de sous-domaines (effet
recensement), pas avec nos efforts commerciaux.

### 2.2 Les prix publiés — décision finale (les nombres vont au premier écran)

| Produit | Prix publié | Justification (sources rapports 01/04) |
|---|---|---|
| Scanner TLS | **0 € — sans compte, sans limite** | c'est le moteur SEO : chaque scan est une porte d'entrée. SSL Labs gratuit = la référence de catégorie |
| Compte Recensement | **0 € pour 5 hôtes surveillés, pour toujours ; puis 9 €/mois par bloc de 25 hôtes** (86 €/an par bloc, 2 mois offerts). EUR, hors TVE. | HetrixCheap/ UptimeRobot prouvent que le gratuit quantité-limité convertit ; 9 €/bloc < le seuil « je peux payer sans demander un budget » ; un MSP moyen (15 clients × 5 hôtes) = 3 blocs = 27 €/mois |
| Évaluation Baseline | **1 900 € HT — conservé** (déjà publié, cohérent avec Estate 4 900 € / Regulated 12 500 €) | sous les boutiques PQC (6 500–27 500 $), au-dessus du gap assessment bas de gamme ; crédit remboursable sous 60 j (terme existant) |

**Pourquoi publier les prix** (décision assumée, pas déléguée) : notre
acheteur déteste le cycle commercial ; un prix publié est un engagement
vérifiable — c'est LE différenciateur de confiance dans une catégorie où
personne ne le fait. Le site l'affirme déjà (« priced on the work, not on
fear ») : le premier viewport de `/pricing` va maintenant le PROUVER.

### 2.3 Le mur de conversion — pourquoi le 6e hôte est honnête

Le parc réel de notre acheteur dépasse presque toujours 5 hôtes (c'est le
constat « 600 certs dans Excel »). Le mur n'est pas une privation artificielle :
c'est le moment où la valeur (la surveillance continue du parc) dépasse la
quantité offerte. Le message du mur : « 5 hôtes gratuits, le 6e ouvre un bloc
de 25 à 9 €/mois — vos hôtes existent déjà, ils ont besoin d'être surveillés ».
Aucune fonctionnalité retirée, aucune alerte coupée : le compteur seul parle.

---

## 3. LE CHEMIN — le parcours que NOUS dessinons (et pourquoi il est le meilleur pour nous)

Le principe : chaque étape donne une valeur réelle au visiteur ET construit
notre actif. Aucune étape ne ment. C'est nous qui guidons.

| # | Étape (le visiteur) | Ce qu'il reçoit (réel, pas marketing) | Ce que NOUS gagnons | Mécanisme |
|---|---|---|---|---|
| 0 | Recherche Google FR/EN, question à un LLM, lien partagé, annuaire | la réponse à sa question | une session | SEO programmatique + GEO + boucle §4 |
| 1 | **Scan gratuit** (`/pqc-scan`, sans compte) | un verdict réel, mesuré à l'instant, CSV si parc | sa confiance + un contenu partageable | le scanner existant, form dans le hero |
| 2 | **La falaise naturelle** : « un hôte scanné. Votre parc en a plus. » | le constat | l'intention de compte | CTA « Sauver ce parc » dans le résultat du scan |
| 3 | **Création de compte** (60 s, email + consentement, aucune carte) | son parc sauvegardé, son coffre exportable | un email vérifié + un lead serveur (fondateur notifié) | `/account` + coffre local + `api/lead.py` |
| 4 | **Première connexion → activation** : coller des hôtes, suggestions crt.sh, scan du parc | le tableau : compte à rebours d'expiration, verdict PQC par hôte | le moment d'activation (le parc existe chez lui) | `/account/estate`, scan via `/api/scan` |
| 5 | **L'habitude** : export `.ics` dans SON calendrier | alertes D-30/14/7/1 sans dépendre d'un serveur de mail | nous vivons dans son calendrier (rétention gratuite) | export local, zéro infra |
| 6 | **Le mur** : le 6e hôte | le choix clair : un bloc de 25 à 9 €/mois | le revenu récurrent | le compteur d'hôtes |
| 7 | **L'escalade honnête** : « 37 de vos 41 hôtes exposés après 2030 » | la preuve par NOS mesures | l'évaluation Baseline 1 900 € | le score PQC du parc → CTA rapport écrit |
| 8 | **La boucle** : il partage un rapport public | il impressionne sa hiérarchie/son client MSP | chaque page publique = nouvelle porte SEO + backlink | rapports partageables + badge |
| 9 | **La fidélité** : prix jamais changés sans préavis, re-scans visibles | la prévisibilité | le NRR calme, pas de churn d'angoisse | la politique de prix publiée |

**Le chemin en une phrase** : la question devient un scan, le scan devient
un parc, le parc devient un compte, le compte devient un bloc, le bloc
devient un rapport — et chaque rapport ramène d'autres questions.

---

## 4. LA MACHINE SEO/GEO — devenir n°1 et recommandé (subagents, rapports 01–03)

### 4.1 Le socle technique (implémenté ce chantier)

- `llms.txt` à la racine (français + anglais, sections + prix + faits
  copiables : FIPS 203/204/205 du 2024-08-13 ; RSA/ECC dépréciés après 2030,
  interdits après 2035 — NIST IR 8547).
- `robots.txt` : **TOUT AUTORISER** explicitement (GPTBot, OAI-SearchBot,
  ChatGPT-User, PerplexityBot, ClaudeBot, Claude-User, Google-Extended,
  Applebot-Extended, Amazonbot, CCBot…) — le scanner est la machine
  marketing : être dans les corpus ET dans les RAG.
- JSON-LD `SoftwareApplication` (`offers.price: 0`) sur la page scanner +
  `Organization`/`sameAs` + `FAQPage` existant.
- Titres/metas ré-écrits sur les requêtes prioritaires (rapport 03) :
  EN « Free TLS scanner — post-quantum check », FR « Scanner TLS gratuit ».
- hreflang + sitemap : le mécanisme existe, il est appliqué à toutes les
  nouvelles familles.

### 4.2 La surface programmatique (l'actif à long terme)

1. **L'Index PQC Harch** (`/pqc-index`) — **mesuré, pas écrit** : 42 sites
   parmi les plus visités (FR/EU/global) scannés par NOTRE scanner
   (2026-12-21 : 40/42 mesurés, 29 négocient déjà l'hybride X25519MLKEM768).
   Donnée unique = aimant à citations (les LLMs et journalistes citent les
   chiffres, pas les arguments). Méthodologie + date + politique de retrait
   sur la page. Re-mesure trimestrielle.
2. **Les profils d'hôtes** (`/en/tls/<hostname>/`, `/fr/tls/<hostname>/`) —
   40 sites × 2 langues = 80 pages statiques générées au build depuis le
   JSON mesuré (le build ne scanne pas : déterministe). Anti-thin-content :
   données mesurées uniques + date + liens glossaire + CTA scanner (rapport 02).
3. **Les pages comparaisons** (suivant le rapport 02) : ssl-labs-alternatives,
   pqc-readiness-checkers, tls-ssl-checkers — phase suivante.
4. **Le glossaire** (300+ pages) : injecteur d'équité vers les money pages ;
   trous critiques à combler (`tls-1-3`, `hybrid-key-exchange`).

### 4.3 Les citations tierces (gratuit, cette semaine)

AlternativeTo (« alternative to SSL Labs »), SaaSHub, Uneed, Peerlist,
European Alternatives, Korben (FR), Show HN, r/netsec (avec les règles du
subreddit), l'index PQC à partager aux newsletters crypto.

### 4.4 Les KPI (mesurables)

- Panel hebdo : 20 requêtes EN/FR × 5 assistants — % de réponses citant
  harchsecurity.tech (objectif ≥ 30 % à M+3).
- GSC + Bing WMT : positions sur les 15 requêtes prioritaires (rapport 03).
- Logs Vercel : user-agents IA (fréquence de crawl = signal RAG).
- Indexation du segment profils : ≥ 80 % à J90 (rapport 02 §jalons).

---

## 5. LE CYCLE DE VIE DU COMPTE A→Z — comment tout se gère

### 5.1 Création de compte (le flux exact)

1. `/account` — formulaire email + consentement + honeypot anti-spam,
   bouton unique « Créer mon compte Recensement ». Pas de mot de passe
   (un coffre de navigateur n'est pas une authentification — l'honnêteté
   l'exige).
2. Au submit : coffre local créé (localStorage, clé de coffre dérivée),
   session ouverte (30 jours), enregistrement minimal envoyé à
   `api/lead.py` (topic `signup` — stockage serveur existant : le
   fondateur voit l'email + l'horodatage, RIEN d'autre).
3. Redirection `/account/estate?welcome=1` — première connexion.

### 5.2 Première connexion → activation (le moment qui compte)

1. Bannière de bienvenue → « Ajoutez vos hôtes » : champ unique +
   coller-une-liste, bouton « Suggestions » (crt.sh — sous-domaines publics
   du domaine scanné).
2. Chaque hôte scanné via `/api/scan` (le même scanner de production) →
   le tableau se remplit : hôte, expiration (compte à rebours), verdict
   PQC, TLS, émetteur.
3. **L'indicateur d'activation** : premier hôte surveillé SAUVÉ au parc.
   Tout le reste (calendrier, bloc, rapport) dérive de ce moment.
4. Export `.ics` proposé immédiatement : ses alertes vivent dans SON
   calendrier dès la première minute.

### 5.3 La gestion quotidienne

- Le tableau du parc : re-scan par hôte ou global, suppression, export
  CSV (réutilise le chantier 41) et `.ics`, fichier de parc exportable
  (JSON signé par le coffre) / importable sur une autre machine.
- Le compteur : « 4/5 hôtes gratuits » visible en permanence ; au 6e :
  le mur (§2.3) avec le lien `/pricing#census`.
- Le score PQC du parc : « X de vos N hôtes exposés après 2030 » → CTA
  évaluation (étape 7 du chemin).

### 5.4 Le passage serveur (phase 2 — documenté, pas caché)

Quand le fondateur configure `BLOB_STORE_ID` (Vercel dashboard) :
- `api/account.py` (signup/login) + `api/estate.py` (sync du parc) ;
- le coffre local devient le cache, le Blob devient la vérité ;
- alertes email (quand un MX existe) en plus du `.ics`.
- **Ce qui ne change pas** : les URL, les écrans, le prix, le mur. Le
  chemin tracé en §3 reste valable — c'est pour ça qu'on le trace d'abord.

### 5.5 Le marketing du compte = le chemin lui-même

Zéro publicité. Le tunnel EST le marketing : scan gratuit (SEO) → parc
sauvé (compte) → calendrier (rétention) → compteur (bloc) → mesures
(évaluation) → rapports publics (boucle). Chaque euro de notre croissance
vient d'un actif que nous construisons (pages mesurées), pas d'un achat
d'attention.

---

## 6. IMPLÉMENTATION DE CE CHANTIER (fichiers, ordre)

| # | Fichier | Travail |
|---|---|---|
| 1 | `content/site_data_offers.py` | données Compte Recensement (EN/FR) : les 9 €/bloc, le mur, le .ics |
| 2 | `build_v4.py::render_pricing` | bande de prix au premier viewport + section Compte Recensement + ancres |
| 3 | `build_v4.py::render_pqc_scan` | fil d'Ariane corrigé, CTA « Sauver ce parc » dans le résultat, metas SEO |
| 4 | `build_site.py::_scan_client_js` | le CTA de l'étape 2 du chemin dans le rendu de résultat |
| 5 | `build_account.py` (NOUVEAU) | `/account` + `/account/estate` : coffre local, tableau, .ics, compteur, mur, score PQC — JS inline sans dépendance |
| 6 | `build_pqc_index.py` (NOUVEAU) | `/pqc-index` + 80 profils `/tls/<host>/` depuis `data/pqc-index/measurements.json` |
| 7 | `build_v4.py` | enregistrer les nouvelles pages (sitemap + hreflang), `llms.txt`, robots IA, JSON-LD SoftwareApplication |
| 8 | `get-started` (site_data_sections) | la page devient LE CHEMIN (les étapes 0→9 visibles) |
| 9 | tests + batteries + captures VLM | `test_build.sh`, plein défilement, 0 erreur console, VLM PASS |

Honnêteté de bout en bout : aucune donnée inventée (l'index porte sa date et
ses 2 échecs), aucune promesse qu'un écran ne tient pas (les prix au premier
viewport), aucune feature vendue qui n'existe pas (le compte est local tant
que la phase 2 n'est pas activée — et la page le dit).
