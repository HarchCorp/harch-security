# AUDIT-87 — WALL 1 : l'état réel du site public, audité fonction par fonction

> Chantier 87 — Total Website Reconstruction. Audit exécuté le 2026-12-09
> sur `harch-security` @ `c465e78` (clôture 86), build vérifié vert avant
> audit (334 pages / parité 166/166 / sitemap 330 URLs 0 doublon / 13/13
> URLs servies / production harchsecurity.tech 200 EN+FR). Sources : lecture
> du générateur réel (14 072 lignes Python), captures AVANT (48 captures
> desktop+mobile, `qa/chantier87/avant/`), faits DOM mesurés (`dom_facts_avant.json`),
> VLM structuré (`qa/chantier87/vlm/`). Le VLM sur captures pleine-page a
> produit des allégations « sections vides » réfutées par les faits DOM
> (43 cards réelles sur /solutions) — protocole 85 confirmé : les faits DOM
> arbitrrent, le VLM ne voit fiable que le viewport.

## 1. Architecture réelle (ce qui existe)

**Générateur déterministe** — `site/src/harch/` : `build_site.py` (2 814 l.,
base 270 pages) + `build_v4.py` (1 308 l., +60 chemins : pricing, support,
compliance, blog, crypto-intelligence) + `build_modules.py` (978 l., M1–M4
interactifs sur données réelles épinglées) + `build_pqc.py` (250 l.) +
`template.py` (1 682 l. — head/nav/mega/footer/heroes/sections/cards) +
14 modules de données (`site_data_*.py`, ~5 000 l.). Sortie : `dist/`,
330 URLs sitemap × EN/FR, 334 fichiers HTML.

**Assets** — `main.css` (4 351 l., v21→v25 stratifiées : primitives →
sémantiques 58 → scènes v22 → tokens v25), `main.js` (1 765 l., ~20
systèmes interactifs), 7 vidéos ambient ffmpeg (18–45 Ko), 28 stills webp,
icônes SVG inline (dictionnaire ICONS), favicons/PWA.

**APIs serveur Vercel** — `api/scan.py` (scan TLS réel, 43/43), `api/lead.py`
(contact, 22/22), `api/report.py` (52/52). Le scan est la seule exécution
réelle côté client ; M5 = formulaire → `api/scan`.

**Modules M1–M4** (85) — sur `dist/en/platform/` : CBOM Explorer (87 actifs
lab, chips exposition, recherche, provenance par donnée), Path Walker
(173 chemins, preuve d'arête/rail), Governed Approval Flow (replay 6 étapes
du cas fondateur algo:ec-null, dérive+ré-approbation), Migration Sequencer
(37 packages, fiches, filtre readiness). Données : 5 artefacts épinglés
sha256 (dérive d'octet = build refusé). Vérifié en production (18/18 faits
live). **C'est l'actif le plus précieux du site : le seul endroit du web où
un visiteur peut manipuler des artefacts cryptographiques gouvernés réels.**

## 2. Ce qui fonctionne (à préserver)

1. **Honnêteté structurelle** — étiquettes implemented/in-development/
   long-term sur chaque revendication ; laboratoire jamais présenté comme
   client ; scan live vs démo lab distingués. C'est une position
   différenciante face aux concurrents qui vendent du slideware.
2. **Le générateur déterministe** — parité EN/FR garantie par construction,
   zéro lien mort, rebuild 0,3 s. Aucun CMS à pirater, cache CDN parfait.
3. **Les modules M1–M4** (ci-dessus) + M5 scan réel gratuit.
4. **Bilinguisme réel** — 330 pages EN/FR 1:1, pas des traductions de
   surface (texte FR 15–29 % plus long, recalibré).
5. **La discipline QA** — 30+ chantiers de QA accumulés, batteries
   reproductibles, protocole captures→VLM→DOM→correction éprouvé.
6. **Performance** — 330 pages statiques, vidéos 18–45 Ko, Lighthouse
   desktop 99–100, mobile 86 (LCP 3,4 s hero).

## 3. Ce qui est faible (l'inventaire des défauts, par gravité)

### BLOQUANT pour l'ambition 87

1. **Uniformité compositionnelle** — `section()` + `cards()` +
   `hero()` : la même grammaire visuelle (eyebrow mono ■ → H2 → paragraphe →
   grille de cards) sert la home, les hubs produits/solutions/services/
   industries, les pages company. Les captures AVANT le montrent : les
   hubs se ressemblent entre eux plus qu'ils ne se distinguent. La page
   produit ≈ la page service ≈ la page secteur (hero + 3–4 sections cards).
   « Consistency confused with repetition » — le défaut que le mandat
   désigne explicitement.
2. **Densité interactive hors modules quasi nulle** — hors /platform et
   /pqc-scan, les pages proposent : menu méga, accordéon FAQ, onglets
   xp-rail, hover cards. Une page hub substantielle offre 3–6 interactions
   réelles, pas 15. Le site est un document à lire, pas un produit à
   manipuler — sauf sur 2 URLs.
3. **Hero terminal statique** — le `hero_terminal` (art ASCII du scan)
   est l'élément signature de la home… et ne fait rien : aucune frappe, aucun
   état, aucune réponse au curseur. Le scan M5 vit sur une autre page.
4. **Médias génériques** — les stills (dunes, sable, CNC) sont beaux mais
   non-spécifiques : ils évoquent le désert, pas la cryptographie. Aucun
   visuel du site n'est « cryptographique ». 87 actifs, 173 chemins, dérive
   d'empreinte — le vrai matériau visuel existe et n'est pas utilisé.
5. **Aucune visualisation de données** — les nombres du laboratoire
   (87/18/173/69/37/15) vivent en tables mono ; nulle part un graphe, une
   barre, une distribution. Pour une entreprise qui vend de l'intelligence
   cryptographique, l'absence de data-visualization est un déficit de
   crédibilité.

### MAJEUR

6. **Motion minimal** — reveal on-scroll + hover states + magnetic CTAs +
   hero tilt. Pas de système de motion documenté unifié (timings/easings
   dispersés), pas de transitions section-à-section, pas d'entrée
   cinématique de page.
7. **M5 scan** — l'expérience d'outil la plus convertissante est la page
   la plus courte (3 638 px) : formulaire + un mur de résultats. Feedback
   d'exécution, états intermédiaires, pédagogie du résultat = insuffisants
   face à un live scanner réel.
8. **Pqc hub (12 sous-pages)** — les pages /pqc/algorithms, /pqc/roadmap,
   /pqc/timeline sont des pages de lecture à 1 colonne, sans explorable.
9. **Blog** — 9 articles EN/FR à texte statique dense, aucune lecture
   progressive, aucun sommaire interactif.
10. **Conversion** — les CTA mènent à /contact (formulaire serveur) ou
    /get-started. Pas de qualification amont, pas de choix de créneau,
    le formulaire est unique et long.

### MINEUR

11. Focus states ok mais hiérarchie de focus tabs non conçue par page ;
12. le sélecteur de langue vit dans la nav (ok) mais pas dans le footer mobile ;
13. glossaire sans recherche instantanée (50 termes, navigation alphabétique).

## 4. Faits DOM mesurés (base de comparaison AVANT/APRÈS)

Extraits de `dom_facts_avant.json` (desktop 1920 / mobile 375, 22 pages ×
2 viewports) : home h=11 615 d / 15 078 m, cards 63, 14 sections ;
platform h=20 617 d, 37 cards, 54 sections, texte 42 389 chars ; pqc-scan
h=3 638 d, 0 cards, 5 sections ; solutions h=5 227 d, 45 cards ;
overflow mobile mesuré : 0 px sur toutes les pages mesurées (les captures
pleine-page >375 px de large sont des artefacts Playwright sur les 404,
pas des débordements réels — contresens réfuté par `scrollWidth`).

## 5. Le pari 87 en une phrase

Le site possède **la substance** (données réelles épinglées, honnêteté,
bilingue, moteurs) mais **l'exprime comme un document** ; il doit
l'exprimer **comme un instrument** : chaque page substantielle du parcours
prospect devient une surface manipulable reliée aux mêmes faits réels.
