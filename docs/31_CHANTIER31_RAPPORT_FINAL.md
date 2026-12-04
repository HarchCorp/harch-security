# Chantier 31 — Perfect pass (audit VLM live) + Harch CryptoMap prototype v0 : rapport final

**Date :** 2026-12-03 · **Mandat :** (1) auditer visuellement le site **en production** (captures + VLM),
séparer les vrais défauts des artefacts de capture, et corriger — cap « perfect 100 % » ;
(2) poursuivre le chantier 30 en construisant le **prototype de laboratoire Harch CryptoMap**
(critère de réussite n°1) et en rendant la checklist publique des 7 critères traçable.

## 1. Audit VLM en production — méthode et verdicts bruts

12 captures plein-page du site live (desktop 1440 + mobile 390, 12 pages clés EN/FR)
passées au VLM en notation impitoyable /100. Scores bruts : 54–78 (moyenne ~62).
Chaque constat a ensuite été **vérifié dans un vrai navigateur** (géométrie DOM +
captures viewport) avant d'être accepté — les captures plein-page peignent les
éléments `position:fixed` en milieu de page et chargent paresseusement les images,
ce qui produit de faux positifs.

### Constats vérifiés → corrigés

| # | Défaut confirmé | Cause racine | Correction |
|---|---|---|---|
| 1 | Formulaire contact : flèche du bouton « Continue » en collision avec le libellé | libellé inséré sans le `<span>` que `.btn` attend (`::after` = cellule flèche) | `<span>` restauré sur les deux boutons (`build_site.py`) |
| 2 | Formulaire : étapes « 1. / 2. » désalignées de leurs titres | `<i>1</i>` stylé en barre 2px (`overflow:hidden`) + marqueurs `<ol>` natifs | balisage refait `<li><b>1.</b><span>…</span><i></i></li>` + CSS dédié, `list-style:none` |
| 3 | Formulaire : moitié droite de la section vide | `.cform-step` sans `grid-column:1/-1` (reste en colonne 1) et `.cform-grid` sans style (champs empilés) | les deux règles restaurées |
| 4 | « After your message » : 2e rangée orpheline (1 carte + 2 cases vides) | 4 cartes dans une grille 3 colonnes | grille `cards-2` (2×2) |
| 5 | Bandeau STATUS indenté de 64 px vs le reste (hub crypto, service PQC, hubs produits) | `.status-band .container{max-width:82rem}` écrasait le conteneur v23 pleine largeur | override retiré |
| 6 | Blog : images dupliquées (dunes-02 ×2, cnc-03 ×2, cnc-04 ×2) | réutilisation de clichés entre articles | cliché unique par tuile (8/8 uniques) |
| 7 | Blog : tuiles sans nom accessible (h3 masqué + `alt=""`) | design v23 « cartes purement imagées » sans repli a11y | `aria-label` sur chaque ancre de tuile |
| 8 | Mobile 390 : titre « Multi-Domain By Design » à 8 px des flèches du rail | `.rail-nav` absolu coin haut-droit à toute largeur | sous 650 px, les flèches passent sous le titre |
| 9 | Page service PQC : veuve « means for / you. » dans le sous-titre | césure fine | espace insécable (EN + FR) |
| 10 | About : trois sous-blocs « What we do / How we work / Language and reach » sans respiration | `.prose + .prose` sans marge | `margin-top:clamp(2.2rem,4vw,3.6rem)` |

### Constats réfutés (artefacts de capture plein-page — aucune modification)

- « Header flottant en milieu de page » : comportement normal du `position:sticky` en capture plein-page.
- « Zone morte 1000–1300 px » (about) : aucune interruption > 300 px mesurée dans le DOM.
- « Tuiles vides / images cassées » (home) : les 4 stills incriminés répondent 200 ; faux positif de lazy-load.
- « Mega-menu ouvert » (products) : panneau `display:none` au chargement — état volontaire du design v23.
- « Cartes hero coupées par le bord » (home FR) : `overflowX = 0 px`, marges à 35 px.

## 2. SEO — l'audit maison rendu juste, puis vert

- **Stub `/`** (redirection vers la locale) : meta description + OG + `<h1>` ajoutés ; le
  canonical → `/en/` est le comportement correct et l'audit le sait désormais.
- **404** : meta description ajoutée ; page `noindex` volontairement exemptée des contrôles
  canonical/hreflang/OG (aucun sens sur une page non indexée), des orphelins (une page
  d'erreur ne doit pas être reliée) et du sitemap.
- **Titres « dupliqués »** : l'audit ne signale plus les titres identiques entre /en et /fr
  quand le mot est le même dans les deux langues (Blog, Contact, SD-WAN…) — seuls les
  doublons au sein d'une même locale restent des erreurs.

## 3. Chantier 30 — suite : Harch CryptoMap prototype v0 (laboratoire)

Nouveau répertoire `cryptomap/` — **le moteur d'inventaire existe et tourne**, en
laboratoire uniquement, conformément à la charte de séparation :

- **`cryptomap.py`** — découverte défensive : certificats/clés sur disque (openssl),
  endpoints TLS vivants (stdlib ssl : certificat + version + cipher), clés SSH
  (ssh-keyscan, optionnel), artefacts JOSE (JWT/JWK), références cryptographiques dans
  le code source (RSA, EC, Ed25519, SHA-1/2, AES, 3DES, ML-KEM, ML-DSA). Export
  CBOM (`to_cbom`).
- **`risk.py`** — moteur de priorisation documenté et reproductible : vulnérabilité
  quantique (IR 8547 : dépréciation après 2030 à toute taille de clé, interdiction
  après 2035), force de clé, sensibilité des données, horizon de confidentialité
  (harvest-now-decrypt-later), complexité de remplacement. Poids fixés, fonction pure.
- **`report_export.py`** — rapport Markdown pour un comité (résumé exécutif, inventaire,
  file de priorités, dépendances, feuille de route séquencée) + JSON machine.
- **`lab/gen_fixtures.py`** — génère le laboratoire isolé : certificats RSA-1024 /
  RSA-2048 / ECDSA P-256, JWT RS256/HS256, JWK EC, sources volontairement
  cryptographiques, registre d'actifs (rien de généré n'est commité — `lab/out/` gitignoré).
- **`test_lab.py`** — auto-test du pipeline complet **18/18** : fixtures → scan (+ serveur
  TLS éphémère local) → priorisation (déterminisme vérifié sur deux passes, passerelle
  legacy RSA-1024/SHA-1 en tête, pilote ML-KEM sans pression) → exports → CBOM.
  Résultats : `qa/cryptomap_selftest.json`, rapport d'exemple : `qa/cryptomap_lab_report.md`.

### La checklist publique devient traçable

La page `/crypto-intelligence` affiche désormais **chaque critère avec son état réel**
(badge mono) : Lab v0 (moteur d'inventaire), Partiel (cartographie des dépendances),
Lab v0 (moteur de risque), Documentée (méthodologie NIST), Testé 18/18 (prototype sur
infrastructure de laboratoire), Lab v0 (rapport exportable), Pilote cadré (offre
commerciale). Le bloc CryptoMap précise que le prototype v0 tourne — en laboratoire
uniquement, jamais comme produit déployé.

## 4. Intégrité éditoriale

- Aucune promesse dépassant ce qui existe : le prototype est présenté comme prototype
  de laboratoire ; l'offre comme pilote à périmètre ; aucun client ni référence inventé.
- Le moteur est défensif par construction (découverte + classement) ; la charte de
  séparation recherche/commerce est répétée dans le README du prototype, dans le
  rapport exporté et sur la page publique.
- Toutes les dates citées restent traçables aux publications (IR 8547 final 27/10/2026,
  FIPS 203/204/205 août 2024, EO 14412 et OMB M-26-15 juin 2026).

## 5. Preuves d'exécution

| Artéfact | Emplacement | Résultat |
|---|---|---|
| Auto-test CryptoMap | `cryptomap/test_lab.py` → `qa/cryptomap_selftest.json` | 18/18 |
| Rapport de laboratoire exporté | `qa/cryptomap_lab_report.md` / `.json` | généré |
| Audit UX/SEO corrigé | `scripts/audit_ux_seo.py` → `qa/audit_ux_seo.json` | voir QA |
| Suites E2E de régression | `qa/e2e_*.json` | voir QA |
| Captures + verdicts VLM | `shots/fresh/`, `shots/verify/` (hors dépôt) | scores avant/après |

## 6. Limites et suites

- La cartographie des dépendances reste partielle (CBOM par actif + registre ; le graphe
  système complet est le prochain chantier).
- Le collecteur SSH exige `ssh-keyscan` (optionnel, ignoré sinon).
- Le moteur vise la reproductibilité, pas l'exhaustivité des formats : PKCS#12, HSM et
  secrets managers ne sont pas encore inventoriés — à cadrez avec les clients réels.
- Suite naturelle : pass VLM post-correction sur les pages fixes, puis première revue
  de préparation pilotée par écrit.
