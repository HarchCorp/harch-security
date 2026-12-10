# Chantier 105 — « it needs to be perfect 100 % » — boucle VLM mesurée sur le site LIVE

Date : 2026-12-11 · Direction : screenshot + analyse VLM du site en production
(harchsecurity.tech), corriger les défauts réels, réfuter les allégations
fausses par la mesure. Le site reste sur le système chantier 100/104 :
papier + acide, captures 1-9 du fondateur = référent.

## Protocole

1. Captures du site LIVE (1600×900) : haut complet, milieu, bas, footer —
   `qa/chantier105/captures/live-*.png`.
2. VLM (z-ai vision) : revue stricte « cible Palantir » sur les 3 zones →
   ~50 allégations.
3. Chaque allégation tranchée par mesure DOM (agent-browser eval,
   getBoundingClientRect) sur le live, puis sur le build local après fix.

## Allégations réfutées par la mesure (12)

| Allégation VLM | Mesure (live 1600px) |
|---|---|
| « H1 rogné à gauche » | h1 left=124 == logo left=124, clipped=false |
| « caption terminal chevauchée » | gap terminal→blog = 16px |
| « marquee écrasé » | gap inter-items ticker = 22px |
| « stat cards baselines décalées » | 6 chiffres top=1606, x = 143→1268 pas exact de 225 |
| « labels stats en minuscules » | text-transform:uppercase appliqué (rendu) |
| « slides signal désalignés » | 3 slides absTop=1970, kicker 19/21 identique |
| « colonnes footer désalignées » | 6 titres : 14944/14944/14944 puis 15565/15565/15565 |
| « items orphelins au-dessus de SERVICES » | grille 2 rangées × 3 colonnes — items de la rangée 1 (col. Platform) lus comme orphelins |
| « tracking GET STARTED ≠ SEARCH » | ls=0.78px @13px identiques |
| « coins arrondis partout » | seuls sig-tag (capture 2, étiquettes), replay 999px, slides 4px — tous intentionnels |
| « bouton noir vide à côté de LEARN MORE » | `.btn::after` = tuile flèche 2.75rem du MÊME bouton (pattern sitewide) |
| « spacing liens légaux incohérent » | gaps mesurés 22px/22px uniformes |

Décisions assumées (pas des défauts) : accent acide = CTA de marque
(chantier 100) · footage chaud = vidéos réelles du dépôt (capture 1) ·
vision statement centrée + emphase pâle (capture 3) · étiquettes pilules
du carrousel (capture 2).

## Défauts réels confirmés et corrigés (3)

| # | Défaut (mesure avant) | Cause racine | Mesure après |
|---|---|---|---|
| 1 | Split mission : carte 46px sous la photo (3098 vs 3144) | `.c93-more-in{align-items:center}` | `stretch` + `justify-content:center` dans la carte → top_diff=0, h_diff=0 (480/480, colonnes affleurantes comme la capture 7) |
| 2 | Signature sha256 : left=0 (hors grille, marge = 124) + 4px sous la ligne | `.footer-sig` hors container, 0 padding | `max-width:var(--container);margin-inline:auto;padding:0 var(--gutter) 1.5rem` → left=124 alignée sur credits, 29px de sol |
| 3 | Ligne credits collée aux liens légaux (gap 0px) | `.footer-credits` sans margin | `margin-top:.9rem` → gap 14px |

## Boucle VLM après fix

- Mission split : « both start at the same top line, both end at the same
  bottom line, two flush columns » — conforme capture 7 (VLM confirme).
- Footer : « left edge matches the FOOTAGE & STILLS line, small but
  visible gap before the page edge » — VLM confirme.

## Batteries

- `test_build.sh` : build 336 pages · parité EN/FR 167 · sitemap 332/0
  doublon · 13/13 URLs (serve_dev.py, cleanUrls) — OK.
- `e2e_next_102.py` (réponses réelles de l'API de production rejouées) :
  **10/10**.
- Mobile 390 : sw==cw home ; mission 350/350 dans le viewport ; sig
  left=20 dans le viewport ; pas d'overflow.
- FR : mission 0/0, sig alignée 0 diff, 29px de sol — vérifié.
- Captures : `qa/chantier105/captures/` (live ×4, fix-mission-split,
  fix-mission-button-zone, fix-footer-sig, fix-footer-sig2, mobile ×2).
