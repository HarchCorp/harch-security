# CHANTIER 123 — RAPPORT QA

**Mandat (réassessment post-122, direction fondatrice) : « Find the next
biggest opportunity, and keep building. »** Diagnostic : le Compte Recensement
a désormais la mémoire complète (chantier 122) — mais le SCANNER, le haut du
tunnel et la page la plus haute autorité du site, oubliait chaque visiteur
anonyme. Qui revenait la semaine suivante retombait sur une page vierge :
aucune raison de revenir, aucun pont vers le compte.

## 1. Ce qui est livré : le scanner se souvient aussi

- **« RECENT SCANS — IN THIS BROWSER »** sur /pqc-scan (EN/FR) : les
  derniers scans de CE navigateur (localStorage `harch.scans.v1`, ≤12 hôtes,
  dédupliqués par hôte), sous les résultats — badge de verdict, date de
  mesure, compte à rebours recalculé au rendu, actions « Scan again » /
  « Add to Census estate », et le lien du rapport citable UNIQUEMENT tant
  que le jeton vit (6 h — pas de lien mort offert, l'honnêteté 121).
- **La ligne d'alerte** : « N expiring within 30 days » (accord au
  singulier EN+FR — le même défaut que le bandeau du 122, attrapé par le
  VLM avant livraison) — le chiffre qui donne une RAISON DE REVENIR.
- **La note d'honnêteté** : conservés dans ce navigateur uniquement, rien
  côté serveur ; le compte Recensement garde la mémoire complète
  (journal, ronde, tendance). Le pont gratuit → produit est écrit sur
  l'écran.
- **Fix i18n trouvé au passage** : les badges du tableau des constats
  (findings) étaient codés en dur en anglais depuis le CHANTIER 38 — la page
  FR les affichait en anglais. Localisés (« vulnérable au quantique »,
  « pas de pression de migration », « sans verdict »), gate E2E ajoutée.
- **Robustesse** : échappement d'attribut sûr (localStorage arbitraire),
  `scroll-margin-top` sur le panneau (scrolls programmatiques), audit_dist
  étendu proprement (les href construits par le JS ne sont plus des faux
  « liens cassés » — documenté dans l'outil).

## 2. Vérification (commandes → résultats)

- Build : 462 pages, scan JS `node --check` OK EN+FR ; test_build.sh OK
  (29/29 URLs) ; audit_dist 0 problème.
- **E2E navigateur qa123_scanner.py → 17/17, 0 erreur console** : panneau
  caché à l'arrivée vierge ; scan → panneau + rangée (badge EN, compte à
  rebours, lien citable vivant) ; re-scan même hôte → dédupliqué ; second
  hôte → 2 rangées ; ligne d'alerte 30 j ; « Scan again » re-scanner sans
  retaper (repassage en mode hôte unique) ; lien « Add to Census estate » →
  /account/estate?hosts= ; jeton expiré semé → AUCUN lien offert ;
  « Clear » → panneau caché ; FR complet (libellés, badges rangées ET
  tableau des constats, note d'honnêteté).
- **VLM → 5/5 PASS** (3 itérations de boucle capture→audit→fix) :
  fold EN, référence NON RECOLLÉE des rangées (transcription chiffre par
  chiffre : 74 / 200 / 20 / 143 — conforme au dump DOM), pleine page EN,
  fold FR, mobile.
- **Réfuté par mesure** : « vpn.example.com affiche 28 days au lieu de
  20 » — le DOM au moment de la capture dit 20 (dom-at-capture.json), la
  référence non recollée transcrit 2-0, et la capture pleine page (bandes
  recollues) seule lisait 28 : artefact de raccord de capture (connu depuis
  le chantier 50). Le panneau n'est JAMAIS faussement affiché en
  production — il rend la valeur stockée.
- **Défaut réel corrigé pendant la boucle** : « 1 expirent sous 30 jours »
  → forme singulière (« 1 expire sous 30 jours »), EN+FR ; + EN
  « host expiring within 30 days » (la forme EN manquante laissait la
  ligne nue — attrapé par le gate E2E).

## 3. Fixtures — disclosure

Les captures et l'E2E sèment des scans récents réalistes (hôtes exemple,
comptes 74/200/20/143 j, dates à J-2…) : ils vivent uniquement dans les
navigateurs de test. Sur harchsecurity.tech, le panneau ne rend QUE ce que
le visiteur a réellement scanné dans SON navigateur — aucune donnée serveur,
aucun tracking, aucun cookie.

## 4. Vérification live (post-push f5b9451) — FAITE

- Marqueurs du 123 présents sur /en/pqc-scan et /fr/pqc-scan (déployé en 4 min).
- **qa123_live.py → 5/5 checks, 0 erreur console sur production** : scan
  RÉEL de harchsecurity.tech via l'API de production → le panneau
  s'écrit avec la mesure du jour (74 days · QUANTUM-VULNERABLE · le
  rapport citable offert, jeton frais) ; la MÊME mémoire se lit en
  français sur la même origine (« Vos scans récents », badge
  « VULNÉRABLE AU QUANTIQUE », note d'honnêteté) — la mémoire du scanner
  est locale à l'origine, pas à la langue.
- Aucune interception : la mesure vérifiée est celle que tout visiteur
  obtient en production.
