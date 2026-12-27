# Chantier 172 — les deux portes, pas le mur

## Le signalement

« La nav bar est cassée, tout est ouvert dès que tu l'ouvres. »

## Le diagnostic (mesuré, pas deviné)

Sonde live sur harchsecurity.tech (1440×900) : au simple survol de
Platform, UN panel unique de **1080×842px** s'ouvrait — 89% du viewport.
Six colonnes écrasées à ~170px, les notes cassées sur 3–5 lignes
(« Spots AI agents attacking your app » en 5 lignes empilées, « One-time »
coupé au milieu du mot), le bas du panel tronqué au bord de l'écran,
la carte sample report perdue dans le mur. Sur mobile, le drawer était
une liste plate de 29 liens (2306px de scroll) — tout ouvert d'un coup.

La cause : les chantiers précédents avaient fusionné TOUT (Attack, More,
By need, By company, Industries, la carte contexte) dans UN seul panel
servi par les deux triggers.

## La référence, mesurée au pixel (trident.security, live)

- Platform : **900×337** — deux colonnes 436px (Attack 4, More 4),
  footer « Platform overview ». Pas de carte contexte.
- Solutions : **900×365** — By need (4) + By company (3, Industries
  « Fintech · Banking · Healthcare » en liens texte sous la colonne) +
  carte « Sample report » 256px en troisième colonne, footer
  « All solutions » + « For MSPs and resellers: Partner program ».
- Ancrage : chaque panneau **centré sous son trigger** (mesuré :
  centre panneau = centre trigger, au pixel, pour les deux).
- Mobile : sheet à **accordéons groupés** fermés par défaut, Research
  lien direct, Sign in, deux CTA.

## La reconstruction

`components/nav.tsx` (réécrit) + `components/fx/nav-art.tsx` (tuile
pilotée par `size`) :

1. **Deux panneaux distincts** — `PlatformPanel` (Attack, More, footer
   overview) et `SolutionsPanel` (By need, By company + Industries,
   carte Sample report, footer index + partenaire). Plus de mur.
2. **Centrage sous le trigger, clampé** — `place()` mesure le trigger
   et le conteneur à l'ouverture (intent 80ms) et à chaque resize ;
   `left = clamp(cx − 450, 0, largeurConteneur − 900)`.
3. **NavArt 36px** dans les rangées du menu — le pitch qui garantit
   les notes sur une ligne ; 40px dans le sheet mobile.
4. **Le drawer mobile** devient le sheet du référence : accordéons
   Platform / Solutions fermés par défaut, exclusifs l'un à l'autre
   (grid-rows 0fr→1fr, 300ms), Research en lien direct, Sign in,
   Book a demo + Read the letter.

## Les preuves

Sonde live (agent-browser) sur le serveur de production local puis sur
harchsecurity.tech après déploiement :

| Mesure | Avant | Référence | Après (prod) |
| --- | --- | --- | --- |
| Platform, taille | 1080×842 | 900×337 | **900×318** |
| Solutions, taille | 1080×842 | 900×365 | **900×370** |
| Centrage (Platform) | left-5 fixe | centre = trigger | **561 = 561** |
| Centrage (Solutions) | left-5 fixe | centre = trigger | **683 = 683** |
| Clamp 1024px | débordait | — | **0 / 25px, zéro débord** |
| Mobile à l'ouverture | 29 liens plats | accordéons fermés | **fermés, exclusifs** |
| Notes | 3–5 lignes | 1 ligne | **1 ligne partout** |

Relecture VLM : panels 9/10 (« compact premium, notes sur une ligne,
baselines alignées, rien coupé ») ; sheet mobile 9/10 (« collapsed,
clean, well-spaced ») ; capture production 9/10. Tone night vérifié
(bascule à scrollY 2600), mouseleave ferme (150ms), six routes sondées
200, zéro erreur console.

## Piège rencontré en route

Le premier test local semblait montrer une page sans React ni CSS —
un `next start` de la session précédente occupait encore le port 3111
et servait un build périmé (HTML référençant une CSS chunk disparue du
disque → 500 → page sans style). Tuer le vieux processus et redémarrer
sur le build frais a tout remis en ordre. Leçon notée : vérifier le pid
du serveur avant de diagnostiquer un « hydration cassé ».

## Commit

`ecb4342` — signé GPG Vitalcheffe <amineharchelkorane5@gmail.com>,
poussé sur main, déployé et vérifié sur harchsecurity.tech.
