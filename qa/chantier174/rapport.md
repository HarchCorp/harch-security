# Chantier 174 — le SEO, ses deux leviers autonomes

## Le choix

Après le 173, l'évaluation de la feuille de route : la FR est écartée (des
routes /fr/* violeraient la parité d'URL du 171, « not more not less ») ;
les clics dashboard Vercel restent founder-gated ; Search Console attend le
token du fondateur. Restent deux leviers entièrement autonomes : l'indexation
et le contenu.

## A — IndexNow (Bing · Yandex · Seznam)

Le protocole : une clé générée par nous, servie à la racine
(`public/95543c8a874cf055bd6cf48fae10aeb5.txt` — vérifiée servie en
production avant la soumission), puis la liste des URLs postée à l'API
partagée. Le script (`scripts/indexnow_submit.py`) relit le sitemap vivant,
exclut `/defend` (noindex, jamais soumise), vérifie la clé servie AVANT de
poster, et enregistre la preuve.

**Résultat : 42 URLs soumises, réponse 202 Accepted.**

## B — l'article que le desk mérite

« The severity, argued » (`/blog/the-severity-argued`, 11 min de lecture) —
la cible de recherche longue traîne (« cvss vector explained », « how is a
cvss score calculated », « challenge a severity rating »), et la pièce que
seul ce site peut écrire : la formule de la spec FIRST ouverte, chaque
exemple calculé par le moteur réel du site, et le callout final qui envoie
le lecteur **argumenter lui-même** à `/demo#desk-argue`.

**La discipline arithmétique** (le piège de l'article eût été le nombre
faux) : chaque nombre cité vérifié par script avant l'écriture
(`scripts/verify_cvss_article.ts`), vecteur par vecteur, jambe par jambe —
F-001 : ISS 0.657 · impact 4.22 · exploitability 3.89 · somme 8.10 →
roundup 8.2 ✓ ; les contestations : F-001 PR→L 7.1, PR+I 6.5 ; F-003
AC→L **9.1** (la contestation monte) ; F-002 I→N 7.5 ; F-005 les deux
jambes 5.3 ; les deux colonnes de poids PR 0.85/0.62/0.27 et
0.85/0.68/0.50 ; la courbe 7.52 du scope changé ; le roundup vers
l'analyste. Première passe de vérification fausse — mes vecteurs de test
n'étaient pas les vecteurs filed ; corrigé en re-dérivant chaque flip depuis
le champ `cvssVector` du canon : les notes de cas du 151 étaient justes.

**QA** : tsc 0 · build 53/53 (une page de plus — l'article) · article 200,
les 14 nombres vérifiés présents dans le rendu · 2 liens vers
`/demo#desk-argue` · 4 liens source FIRST · index blog, sitemap et feed
mis à jour automatiquement (WRITING câblé) · mobile 390 : 0px de spill ·
0 erreur console · VLM PASS (tableau propre, bloc de code lisible, le
« texte coupé » du bas = le fold du viewport, pas une coupe).

## Ce qui reste founder-gated (consigné pour le fondateur)

- Google Search Console : la vérification demande un token généré depuis le
  compte Google du domaine — 10 minutes de dashboard fondateur, ensuite le
  sitemap s'y soumet.
- Les clics Vercel listés au roadmap (cryptomap, sentinel Root Directory,
  sous-domaines).
