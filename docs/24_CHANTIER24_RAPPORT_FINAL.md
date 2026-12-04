# Chantier 24 — Commercial & Trust Infrastructure : rapport final

**Date :** 2026-12-02 · **Commit :** `69b17b7` · **Mandat :** audit initial, architecture, implémentation, tests, corrections et rapport — sans s'arrêter à un document de recommandations.

## Résultat attendu, vérifié

> Un visiteur professionnel arrive sur harchsecurity.tech, comprend exactement ce que Harch peut faire, trouve les preuves nécessaires, peut demander une intervention et reçoit une réponse dans un processus maîtrisé.

| Étape du visiteur | Ce qui existe maintenant | Où |
|---|---|---|
| Comprendre ce que Harch fait | Bandeaux de statut honnête (chantier précédent) + périmètres inclus/exclus/prérequis par prestation | 9 pages services |
| Trouver les preuves | Page /method : 5 phases, 12 livrables concrets, 4 règles d'autorisation, 4 blocs confidentialité (NDA mutuel, destruction à clôture) | `/method` EN/FR |
| Demander une intervention | Formulaire 2 étapes : qualification (taille, échéance), routing d'intention `?topic=`, anti-spam passif, référence de suivi | `/contact` EN/FR |
| Être orienté selon son intention | CTA adaptés : « Become a partner » (partenaires), « Page the response team — INCIDENT » (IR), chips de sujet directes sur /contact | pages partenaires + IR + contact |
| Recevoir une réponse maîtrisée | Bande « After your message » : réponse sous 1 jour ouvré par un humain, échange de cadrage 30 min, priorité INCIDENT | `/contact` |

## Les cinq axes, ce qui a été fait

### 01 — Conversion réelle
- **Formulaire fonctionnel et durci** : honeypot (`#cf-city`, hors écran, `tabindex=-1`) + time-trap 2,5 s — les robots reçoivent un faux succès sans mailto ni référence, sans indice ; testé en simulation robot complète (2 étapes).
- **Qualification des demandes** : taille d'équipe à sécuriser (5 paliers) et échéance (incident < 48 h → exploration) — intégrées au corps du mailto préparé.
- **Routing d'intention** : `?topic=partner|incident|audit|demo|other` présélectionne le sujet. CTA spécifiques : pages partenaires → « Become a partner » / « Discuss the program » ; page incident-response → « Page the response team — INCIDENT » ; 4 chips de sujet sur /contact.
- **Confirmation et erreurs** : panneau succès avec référence de suivi locale `HS-YYYYMMDD-XXX-XXXX` (aucune donnée stockée — le formulaire prépare un e-mail depuis la messagerie du visiteur), bouton copie d'adresse.
- **Parcours distincts** : entreprise (demo/audit), partenaire (topic dédié), technique/incident (topic incident + priorité dans la file).
- **Consentement** : lien direct vers la politique de confidentialité depuis la case RGPD.

### 02 — Crédibilité institutionnelle
- **Nouvelle page `/method`** (EN/FR, liée depuis footer + mega + toutes les pages services — 135 pages la référencent) :
  - 5 phases d'engagement (cadrage → séquençage → réalisation → preuve → boucle d'amélioration), chacune avec son livrable ;
  - 12 livrables concrets répartis en 4 familles (évaluations, tests d'intrusion, services gérés, réponse aux incidents) — format et granularité précisés ;
  - 4 règles d'autorisation : lecture seule par défaut, fenêtres de changement avec ingénieur nommé, règle à deux pour les actions destructrices, break-glass documenté sous l'heure ;
  - 4 blocs confidentialité : accès nominatif révoqué à clôture, destruction des données de travail confirmée par écrit, NDA mutuel par défaut (et « aujourd'hui nous ne publions aucune référence »), le site ne stocke rien.
- **Périmètres par prestation** : chaque page service affiche inclus / exclu / prérequis (ex. IR : « imagerie forensique au-delà de l'endiguement : exclu », « un décideur joignable : prérequis »). Une prestation qui dit ce qu'elle n'est pas est plus créditable qu'une promesse.
- Aucun client, certification, référence ou capacité inventés.

### 03 — Architecture de contenu
- Maillage bidirectionnel produits↔services déjà en place (audit initial) ; ajouté : /method relié depuis les 135 pages + les 9 pages services (« How this engagement runs »).
- **2 articles Maroc EN/FR** (faits vérifiés par recherche web : DGSSI rattachée à l'administration de la Défense nationale ; loi 05-20 art. 12 externalisation ; loi 09-08/CNDP déclaration, transferts, liste des pays approuvés) :
  - « Law 09-08 in practice: what personal-data security means for your systems » (conformité) ;
  - « Outsourcing sensitive IT under Law 05-20: the controls article 12 actually requires » (architecture).
- Blog : 6 articles, recherche et filtres fonctionnels, sitemap à jour (96 URLs blog).

### 04 — Qualité technique et E2E
- **`scripts/e2e_chantier24.py` : 29/29** — desktop 1280×800 et mobile 375×667 :
  - 20 pages × 2 locales (40) : h1, 0 erreur console, 0 requête 4xx/5xx, overflow horizontal 0 px ;
  - clavier : skip-link → `#main` (fix `tabindex="-1"`), mega-menu accessible au clavier (fix : Enter sur le lien du summary ouvre le menu au lieu de naviguer ; Escape ferme), formulaire complet au clavier seul ;
  - Core Web Vitals (10 pages clés) : **LCP 100-270 ms, CLS ≤ 0,006** (local, build statique) ;
  - formulaire : routing, honeypot, time-trap, qualification, référence ; CTA routés ; JSON-LD ; périmètres 9/9 ; /method 5 phases/12 livrables.
- **`scripts/test_build.sh` : OK** — build from scratch (276 pages), parité EN/FR 137/137 fichiers, toutes les pages au sitemap, assets critiques présents, 11/11 URLs servies.
- **`scripts/e2e_critical_paths.py` : 37/37** (suite précédente, mise à jour pour le time-trap).
- Bugs corrigés au passage : scène `real-terra` inexistante (404 posters sur /method, /pricing, /contact), `page()` paramètre `ld` mort (câblé), option « Topic » écrasée par le label.

### 05 — SEO et acquisition
- **og:image 1200×630** générée (carte de marque : sept domaines, bilinguisme) + `twitter:card` — sur les 276 pages, servie en 200.
- **JSON-LD** : `Service` + `FAQPage` sur les 9 pages services, `FAQPage` sur les 31 pages produits — 0 script invalide (validation JSON systématique).
- Audit SEO complet re-passé : 276 pages, 0 lien cassé, 0 meta description hors bornes, parité EN/FR parfaite (les 5 « titres dupliqués » restants sont des paires inter-locales légitimes — Blog/Contact/Solutions/Services/SD-WAN — avec hreflang correct).
- Stratégie Maroc : les 2 articles + ancrage géographique (`areaServed: MA, FR, Global` dans le JSON-LD Service).

## Preuves d'exécution

| Artéfact | Emplacement | Résultat |
|---|---|---|
| Suite E2E chantier 24 | `scripts/e2e_chantier24.py` → `qa/e2e_chantier24.json` | 29/29 |
| Suite E2E parcours critiques | `scripts/e2e_critical_paths.py` → `qa/e2e_report.json` | 37/37 |
| Audit UX/SEO | `scripts/audit_ux_seo.py` → `qa/audit_ux_seo.json` | 276 pages, 0 faute réelle |
| Test de build | `scripts/test_build.sh` | OK (276 pages, parité 137/137) |
| Serveur de dev fidèle Vercel | `scripts/serve_dev.py` | cleanUrls, fichier > répertoire |

## Limites et suites possibles
- Les CWV sont mesurés en local (build statique, réseau boucle) — à confirmer en production (CDN Vercel), où ils devraient rester dans le vert (site 100 % statique).
- L'anti-spam est passif (honeypot + time-trap). Si le volume spam augmente après exposition publique, ajouter une vérification serveur (par ex. fonction Vercel) — mais chaque traitement serveur contredit la promesse « rien n'est envoyé depuis cette page » ; à trancher en connaissance de cause.
- Les 5 paires de titres inter-locales identiques pourraient être différenciées (ex. suffixe langue) — retour SEO attendu faible, hreflang lève déjà l'ambiguïté.
- La fidélité visuelle Harmattan reste en maintenance (VLM 86,2 % au dernier passage) — aucune régression introduite par ce chantier (overflow 0 partout, composants stylistiquement cohérents).
