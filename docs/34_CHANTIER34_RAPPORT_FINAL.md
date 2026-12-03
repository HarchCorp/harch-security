# Chantier 34 — Rapport final

**Date :** 4 décembre 2026 · **Dépôt :** `HarchCorp/harch-security`
**Mandat :** corriger les défauts confirmés trouvés en audit live du
4 décembre, puis exécuter l'item de backlog « arbre Next.js mort » laissé
par le Chantier 33.

Deux livrables, deux commits signés :

1. **Corrections de contenu** (2 défauts réels, constatés en production).
2. **Suppression de l'arbre mort** (audit de références complet, puis
   retrait de 242 fichiers, −34 846 lignes).

---

## 1 — Corrections de contenu (défauts vivants)

Audit du site en production le 4 décembre 2026, complémentaire du triage
du Chantier 33 (qui avait audité 12 pages clés). Trois constats ont été
enregistrés, deux confirmés réels, un trié faux positif.

### Confirmé et corrigé — « five domains » sur la page About

`/en/about` énonçait « architecture and product capability across the
**five** domains » et `/fr/about` « sur les **cinq** domaines » —
contredit par l'architecture même du site : **7 domaines** (réseau, SASE
& Zero Trust, terminaux & XDR, opérations de sécurité, cloud, identités,
IA), énoncés partout ailleurs, y compris l'accueil (« 7 security
domains ») et le titre « Seven domains that reinforce each other ».

Le triage du Chantier 33 avait bien jugé « five domains » faux positif —
mais sur une **autre** occurrence (la page method, où seul « five
phases/stages » existe). Celle de la page about était réelle et vivante.

**Correction :** « across the seven domains » / « sur les sept
domaines » (`site_data_misc.py`, lignes 69 et 82).

### Confirmé et corrigé — espacement français du deux-points en anglais

`/en/method` rendait « **You receive :** » (×5) — l'espacement fin avant
deux-points est la typographie **française** (correcte sur `/fr/method`),
mais le gabarit `build_site.py` le codait en dur, indépendamment de la
langue.

**Correction :** le deux-points devient une chaîne par locale
(`dl_c` : `":"` en EN, `" :"` en FR). La page française est inchangée
byte pour byte ; la page anglaise rend « You receive: ».

### Trié faux positif — le « ### » du widget « Find your starting point »

L'extracteur de texte de l'audit rendait `###` sous la zone
« Recommendation » de l'accueil. Vérifié dans le générateur : c'est un
`<h3 class="diag-out-t"></h3>` **vide** dans un conteneur `hidden`,
rempli par JavaScript à l'interaction — invisible pour les lecteurs
d'écran tant que caché, conforme aux pratiques du widget. Artefact
d'extraction, pas un défaut.

### Faux positif d'URL — `/en/cryptographic-intelligence` 404

L'URL correcte de la page branche est `/en/crypto-intelligence`
(générée par `render_crypto_division`, vérifiée **200** en production
dans les deux locales). L'audit initial avait deviné l'URL au lieu de
suivre le sitemap.

## 2 — Suppression de l'arbre Next.js mort

### L'arbre

Le dépôt portait trois cycles de vie : le site vitrine (générateur
statique `site/src/harch/build_v4.py` → `dist/`, déployé par Vercel),
l'application opérateur « Harch Platform » (`src/`, 218 fichiers,
`prisma/`, configurations Next.js 16) et la branche cryptographique
(extraite au Chantier 32 vers quatre dépôts dédiés). L'application
opérateur n'était plus déployée ni testée : le build Vercel n'exécute
que Python (`vercel.json`), et aucun workflow GitHub n'existe.

### L'audit (préalable exigé par le backlog)

Audit exhaustif des références, hors de l'arbre lui-même :
`tests/`, `scripts/`, `qa/`, `research/`, `docs/`, `site/`, README,
`vercel.json`, `.gitignore`, `.vercelignore`, dotfiles. Conclusions
décisives :

- **Playwright ne dépend pas de `package.json`** : les suites E2E sont
  en Python pip (`playwright` de PyPI, `/home/z/.venv`), invoquées par
  `python3 scripts/e2e_*.py` sur le serveur statique `serve_dev.py`.
  Aucun `npx playwright`, aucun spec TS.
- **La seule dépendance npm vivante** : les générateurs de rapports docx
  (`scripts/docx_lib.js`, `gen_docx_*.js`, `generate_qa_report.mjs`,
  `generate-delivery-report.mjs`) exigent `docx` et `image-size`.
- **`tests/` entier était lié à l'arbre mort** : les 2 spec vitest
  importent `@/lib/…`, `@/server/…` (alias `src/` uniquement défini
  dans `vitest.config.ts`) ; les 3 scripts bash référencent `.zscripts/`
  qui n'existe pas dans ce dépôt (no-ops cassés).
- **`scripts/ci_sim.sh`** simule un workflow qui n'existe plus et appelle
  `site/src/harch/build.py`, fichier qui n'existe plus.
- **`scripts/push_harch.sh`** date de l'ère v1 (garde négative contre un
  état de dépôt révolu).

### La suppression (242 fichiers, −34 846 lignes)

| Catégorie | Chemins |
|---|---|
| Arbre mort | `src/`, `prisma/`, `public/` (logo copié uniquement par le `next build` mort) |
| Configurations | `next.config.ts`, `eslint.config.mjs`, `tailwind.config.ts`, `postcss.config.mjs`, `tsconfig.json`, `components.json`, `vitest.config.ts`, `bun.lock` |
| Tests liés à l'arbre | `tests/unit/domain.test.ts`, `tests/integration/workflow.test.ts`, `scripts/run-tests.sh` |
| No-ops cassés | `tests/database-runtime-build.sh`, `tests/python-runtime-build.sh`, `tests/python-runtime-container.sh` |
| Scripts périmés | `scripts/ci_sim.sh`, `scripts/push_harch.sh` |
| Patchers ponctuels (déjà appliqués, non rejouables) | `scripts/fix_visual_defects.py`, `fix_visual_defects2.py`, `patch_knowledge_wave2.py`, `patch_nav_wave2.py` |
| Variable d'environnement plateforme | `.env.example` (`DATABASE_URL`, GLM — aucun secret, exemples seulement) |

**Décision `package.json`** (l'unique couplage réel) : conservé **minimal**
— `docx` ^9.16.1 et `image-size` ^2.2.0 uniquement — pour garder les
générateurs de rapports docx exécutables. `bun.lock` supprimé (périmé ;
`bun install` le régénère). Aucun script npm : le site et l'E2E sont
100 % Python.

### Les corrections de références (même commit)

- **README.md** — réécrit : titre sans « Platform Foundation », section
  « Quick start (platform) » et « Tests » remplacées par les commandes
  réelles (`test_build.sh`, `serve_dev.py`, `e2e_chantier30.py`),
  inventaire inexact corrigé (les instantanés `harch-test/`, `site_v4/`,
  `site_v10/` cités n'existaient pas), entrées doc historiques marquées.
- **docs/09_BACKLOG.md** — item « dead Next.js tree » coché **Fait —
  Chantier 34**.
- **Bannières historiques** ajoutées à : `docs/02_ARCHITECTURE.md`,
  `docs/03_SECURITY_DESIGN.md`, `docs/04_MODEL_GATEWAY.md` (historiques
  complets), `docs/08_DESIGN_SYSTEM.md` et `docs/domain-readiness.md`
  (historiques partiels — la partie site vitrine reste valable).
- **ADRs et rapports de livraison** (`docs/adr/`, `docs/research/`,
  `docs/10_DELIVERY_REPORT.md`, rapports de chantiers) laissés intacts :
  traces datées, par nature.

## Preuves d'exécution

| Vérification | Outil | Résultat |
|---|---|---|
| Build complet | `scripts/test_build.sh` | 296 pages, parité EN/FR 147/147, 11/11 URLs servies — **avant et après suppression** |
| Régression E2E | `scripts/e2e_chantier30.py` | **51/51** (dont crawl des 63 liens internes de la page branche, 0 overflow mobile 32 pages × 2 locales) — avant et après |
| Sortie corrigée | `dist/` régénéré | « across the seven domains », « les sept domaines », « You receive: » ×5 EN, « Vous recevez : » ×5 FR |
| Références résiduelles | recherche exhaustive | aucune référence vivante vers les chemins supprimés (docs historiques bannés uniquement) |
| Signature des commits | `%G?` | **G** — VitalCheffe, clé 0A74F05B6333D2E2, vérifiée par GitHub |

## Intégrité éditoriale

- Aucun fait inventé : les deux défauts corrigés ont été constatés en
  production avant correction (curl du 4 décembre, sorties citées) ; le
  triage faux positif (« ### », URL crypto) est documenté comme tel.
- L'historique git conserve l'intégralité de l'arbre supprimé — rien
  n'est perdu, tout reste recouvrable (`git revert` du commit de
  suppression ou checkout de l'arbre à l'ancien SHA).
- Les rapports historiques ne sont pas réécrits ; les bannières
  ajoutent le contexte, elles n'altèrent pas le texte d'origine.

## Limites et suites

- **Sous-domaines** (inchangé) : le DNS est en place ; il reste à créer
  les 3 projets Vercel et assigner les domaines (~10 min, procédure dans
  `harch-crypto-docs/operations/deployment.md`) — action fondateur.
- **Design différé** (inchangé) : rythme d'espacement, équilibre footer,
  placement CTA hero, densité texte mobile page crypto — backlog.
- **Surveillance Vercel** : la première compilation après la suppression
  doit montrer `build_v4.py` (détection « Other ») — à vérifier sur le
  déploiement auto de ce push.
- **`Caddyfile`** : devient vestigial (proxy localhost:3000 du `next
  dev` mort) — conservé, sans action, trace d'infra sandbox.
