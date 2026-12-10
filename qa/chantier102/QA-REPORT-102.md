# Chantier 102 — the scan verdict finally has a next step (revenue bridge)

Date : 2026-12-10 · Build : 336 pages · suite des chantiers 100/101.

## 0. Contexte — l'audit du tunnel

Après le restart (100) et le passage des limites (101), l'audit du tunnel
de revenu a été fait EN DIRECT sur la production :

- `/api/scan` : **vivant** (verdict réel harchsecurity.tech :
  quantum-vulnerable, 2 constats — ECDSA-SHA384 + id-ecPublicKey) ;
- `/api/report` PDF : **vivant** (POST token → 200, PDF 6 411 octets
  valide, testé de bout en bout) ;
- `/api/lead` : **vivant** (POST → ref HAR-245BB23F72, mode « logged »
  car BLOB_STORE_ID n'est pas configuré — dit honnêtement dans la
  réponse) ;
- email de rapport automatique : **inactif** (REPORT_EMAIL_API_KEY non
  configuré — la note serveur le dit : « we will reply to the email you
  gave »).

**Le manque trouvé** : le panneau de résultat du scan (verdict + tableau
+ rapport/PDF) n'avait **aucune action suivante**. Le visiteur apprend
« votre certificat est vulnérable au quantique », peut télécharger un
PDF… puis rien. Le CTA vers l'offre payante existait sur la page mais
pas **dans le moment de la conviction** — juste après le verdict.

## 1. Le correctif : le bloc « prochaine étape » dans le résultat

`renderNext()` (build_site.py, page-scoped JS) : après le verdict QV —
hôte unique ET mode parc — une bande `offer-strip` (filet gauche acide,
idiome du système papier) avec kicker mono, titre, description, et **CTA
acide** vers l'évaluation :

- lien : `/en/pqc-assessment?from=scan&hosts=<host>&qv=<n>` (parc :
  hosts en CSV jusqu'à 5, `hosts_total` ajouté) — l'hôte scanné est
  **porté vers l'offre** ;
- clean verdict (aucun constat) : pas de bloc — pas d'upsell gratuit
  sur une bonne nouvelle ;
- EN : « This endpoint is one surface. The estate is the risk. » /
  FR : « Ce point de terminaison n'est qu'une surface. Le risque,
  c'est le parc. » — la même grammaire que le CTA bas de page, pas un
  nouveau discours.

CSS `.scan-next` (paper system) : filet gauche acide, texte gauche,
CTA droite, wrap mobile (testé : sw==cw à 390px avec le bloc rendu).

## 2. Bonus bug racine trouvé par le test : pattern v-mode

Le test navigateur a attrapé une **erreur console préexistante** :
`pattern="[A-Za-z0-9.-]+[A-Za-z0-9]"` est invalide en mode regex `v`
de Chromium (tiret non échappé dans la classe) — la validation HTML
de l'input scan tombait en erreur silencieuse depuis l'origine.
Correctif : `[A-Za-z0-9.\-]` (vérifié OK en modes `v` ET `u`).

## 3. Test — 10/10, contre l'API réelle de production

`scripts/e2e_next_102.py` : les réponses du VRAI scanner (captures
live `/api/scan`) sont rejouées sur la page locale (la batterie locale
est statique, sans API) — le rendu testé est celui du tunnel réel.

- ✓ bloc présent après verdict QV (hôte unique)
- ✓ href porte host + qv (`/en/pqc-assessment?from=scan&hosts=harchsecurity.tech&qv=2`)
- ✓ libellés EN corrects · ✓ FR correct + href `/fr/pqc-assessment`
- ✓ clic → atterrit sur l'évaluation AVEC les paramètres
- ✓ mode parc : 3 hôtes → hosts CSV + hosts_total dans le href
- ✓ mobile 390 : sw==cw AVANT et APRÈS le résultat (le bloc ne fait
  pas déborder) · ✓ 0 erreur console (pattern corrigé)

**Preuve pixel** : captures centrées sur le panneau
(`en-single-next-focused.png`, `fr-single-next-focused.png`) — 1 956
pixels acide échantillonnés dans le bouton CTA rendu (EN), 1 902 (FR).

## 4. Batteries

`test_build.sh` : **OK** — build 336, parité 167/167, sitemap 332
URLs 0 doublon, 13/13 URLs.

## 5. Limites honnêtes

- L'arrivée sur `/pqc-assessment?from=scan&hosts=…` n'utilise PAS
  encore les paramètres (la page offre ne les lit pas) — le pont est
  posé côté scan, la page offre peut les afficher au prochain chantier.
- Les conversions restent dépendantes de `BLOB_STORE_ID` /
  `REPORT_EMAIL_API_KEY` (variables fondateur, non configurées à ce
  jour) — les soumissions sont en mode « logged », dit honnêtement.
