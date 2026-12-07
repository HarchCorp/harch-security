# Chantier 66 — Rapport : baseline performance & observation du cache

**Date** : 2026-12-07 (session 15) — **Statut** : livré.
Périmètre respecté : 66.1 et 66.2 séparés ; **aucune modification du
site ni des règles de cache pendant la mesure** (chantier de mesure
pure — pixel-diff 8 pages = 0 px, inventaire 122/74 inchangé).

## 66.1 — Baseline performance en trois couloirs étiquetés

### Couloir LABO — Lighthouse 12.8.2 (throttling simulé, déterministe)

Preset mobile = Moto G Power + slow 4G (150 ms RTT, 1,6 Mbps) ;
preset desktop. Pages : home, pqc-scan, products, services/mdr, blog.
JSON complets : `qa/chantier66/lighthouse/` (12 runs).

**Mobile (slow 4G simulé)**

| Page | Score | LCP | FCP | CLS | TBT | SI | Req | Poids |
|---|---|---|---|---|---|---|---|---|
| /en/ | **86** | **3 375 ms** | 2 571 | 0,016 | 37 | 2 910 | 18 | 1 167 Ko |
| /en/pqc-scan | 98 | 1 886 | 1 886 | 0,010 | 4 | 1 960 | 14 | 174 Ko |
| /en/products | 96 | 2 227 | 2 227 | 0,037 | 83 | 2 244 | 15 | **7 350 Ko** |
| /en/services/mdr | 94 | 1 983 | 1 983 | **0,116** | 19 | 2 013 | 15 | 167 Ko |
| /en/blog | 98 | 1 887 | 1 887 | 0,000 | 5 | 1 950 | 21 | 383 Ko |

Variance home mobile (3 runs) : LCP 3 367 / 3 375 / 3 392 ms —
scores 86/86/86. **Baseline reproductible à ±25 ms près.**

**Desktop** : 99-100 partout (LCP 249-535 ms, TBT 0, CLS ≤ 0,020).

L'élément LCP de la home mobile est le **titre hero
« POST-QUANTUM »** (texte — cohérent avec le chantier 64 : pas de
fetchpriority à ajouter, le chemin est CSS/JS).

**Constats labo (données d'arbitrage pour plus tard, aucune action
maintenant)** :
1. home mobile LCP 3,4 s → « needs improvement » (seuil bon = 2,5 s) ;
   le poids driver est la vidéo hero (902 Ko) + poster ;
2. /products : **7 350 Ko transférés** (vidéos produits chargées
   sans intersection-observation sur cette page) ;
3. /services/mdr : **CLS 0,116** > seuil 0,1 — l'élément LCP est
   `.page-hero-bg > .ambient` (le fond ambient glisse après injection).

### Couloir TERRAIN — CrUX : indisponible aujourd'hui (constat honnête)

PSI : HTTP 429 (quota IP sans clé) ×3 tentatives espacées ; l'API
CrUX exige une clé. Le site, récent, est de toute façon probablement
sous le seuil d'échantillon CrUX (28 jours de données). **L'INP réel
n'est donc pas mesurable aujourd'hui** ; à re-tester avec une clé
API ou quand le trafic atteindra le seuil. Documenté dans
`terrain-constat.txt`.

### Couloir SYNTHÉTIQUE — Chromium réel, réseau réel du sandbox (N=5/page, contextes neufs)

Mobile émulé 412×823 DPR2 touch. Médianes (variance dans
`synthetique.json`) :

| Page | TTFB | FCP | LCP (élément) | CLS | INP proxy | Req | Ko |
|---|---|---|---|---|---|---|---|
| /en/ | 25 | 205 | 552 (SPAN.hl) | 0,000 | 48 | 9 | 1 106 |
| /en/pqc-scan | 25 | 168 | 172 (VIDEO) | 0,000 | 16 | 9 | 137 |
| /en/products | 26 | 218 | 248 (VIDEO) | 0,000 | 100 | 6 | 7 284 |
| /en/services/mdr | 25 | 168 | 252 (VIDEO) | **0,082** | 40 | 6 | 109 |
| /en/blog | 24 | 168 | 168 (VIDEO) | 0,000 | 32 | 15 | 336 |

Lecture croisée : TTFB ~25 ms (CDN proche, cohérent HIT) ; le CLS
mdr **se confirme** en synthétique (0,082 vs 0,116 labo) — signal
réel, pas un artefact de throttling. Le proxy INP (event duration
max au clic menu) : 16-100 ms → « good » INP (<200 ms) sur ces
interactions, à confirmer en terrain.

## 66.2 — Observation du cache en production (lecture seule)

`observe_cache_66.py` : collecte quotidienne planifiée
(cron 09:00 Casablanca, job 565426) — **aucune règle de cache
modifiée pendant l'observation**, conformément à la consigne.

**Snapshot day-0 (2026-12-07, 2 mesures)** :

| Indicateur | Valeur |
|---|---|
| CDN HIT sur fingerprintés (CSS/JS/MP4) | 4/4 (HIT partout, Age élevé) |
| Revalidation 304 (If-None-Match, 5 familles) | 5/5 → 304, 0 octet |
| 404 sur URLs originales pré-65 (7 testées) | **0** — toutes 200 |
| 1re visite (contexte neuf) | 1 106 Ko réseau, 0/9 du cache |
| Visite répétée | **0 Ko réseau, 14/14 du cache** |
| Déploiement courant | `main-fc13729439.css` (hash du 65) |

Le protocole enregistre aussi `Age`, `Cache-Control`, ETag et volume
par famille, la bascule de hash CSS (détection de redéploiement) et
la différence 1re/répétée. Les snapshots s'accumulent dans
`qa/chantier66/cache-observe/` — l'agrégation sur plusieurs jours
donnera le hit-rate CDN réel et la distribution 200/304.

**Limite assumée** (rappel de votre nuance) : la mesure « visite
répétée 14/14 » est attachée à **ce scénario de test** (rechargement
immédiat, même navigateur). Elle ne dit rien du hit-rate CDN global
(trafic, régions, expirations, comportements réels) — c'est
exactement ce que l'observation multi-jours viendra établir.

## Quatre murs (chantier de mesure — rien ne devait bouger)

Build 13/13 · e2e 29/29 (un 0/10 diagnostiqué : serveur local tué
par mes redémarrages, pas une régression — rejeu 29/29) ·
pixel-diff 8 pages **0 px** (vs 65) · inventaire **122/74 inchangé** ·
hybride 0/290 · interactions 14/14 · contraste 143/143.

## Arbitrages futurs (données, pas impressions)

1. **products 7 350 Ko** : vidéos sans lazy — candidat n°1 si on
   reprend l'optimisation (defer comme la home du 63) ;
2. **CLS mdr 0,116/0,082** : l'ambient hero est réinjecté et glisse —
   réservoir à réserves de hauteur ;
3. **home LCP 3,4 s mobile 4G** : c'est le poids vidéo/poster, déjà
   connu du 63/64 — la décision d'un poster plus léger ou d'un
   LCP textuel accéléré se prendra sur les données terrain quand
   CrUX sera disponible.

**Chantier 67 proposé** : soit traiter les 3 constats ci-dessus
(lazy products, réservation CLS mdr), soit attendre J+7
d'observation cache et arbitrer sur les données complètes — je
recommande la seconde option, avec les constats 1-2 comme backlog
priorisé.
