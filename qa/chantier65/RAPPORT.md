# Chantier 65 — Rapport : code mort & cache de livraison

**Date** : 2026-12-07 (session 14) — **Statut** : livré.
Conforme au périmètre fixé : 65.1 et 65.2 traités **séparément**,
aucune optimisation visuelle, quatre murs + références visuelles
conservées.

## 65.1 — domain_rail() : prouvée morte, puis supprimée

### Audit (axes imposés, tous vérifiés)

| Axe | Preuve |
|---|---|
| Appel direct | `grep` dépôt entier : 0 appel (seule la définition) |
| Appel dynamique/indirect | aucun `getattr`/`exec`/`eval` ; les 3 builds importent `template as T` mais n'utilisent que les symboles énumérés ; jamais `T.domain_rail` |
| Événements/hooks JS | `[data-rail]` a **deux** émetteurs : domain_rail (morte) et `loop_strip` (VIVANTE, services/incident-response) → **JS conservé**, il gère `nav=null` (`if (!nav) return`), clavier idem |
| Sélecteurs CSS | 122 blocs + 8 en `@media`/commentaires référencent exclusivement `.dcard*`/`.rail*` ; `.xp-rail*` (products) et `.loop-*` (incident-response) vivants, intacts |
| Dépendances indirectes | `GROUPS`, `PRODUCTS`, `still_picture`, `icon` utilisés ailleurs — conservés ; classes partagées (`card-more`, `eyebrow`, `section-head`, `lede`) : règles vivantes intacts |

### Suppression

- `template.py` : -75 lignes (fonction entière).
- `main.css` : 130 blocs morts (-11,2 Ko), commentaires de section
  orphelins nettoyés, accolades équilibrées (écart 0).
- Invariants post-suppression : 0 `dcard`, 0 `.rail-`, xp-rail 15,
  loop-strip 5, build 13/13, e2e 29/29, hybride 0/290,
  interactions 14/14, contraste 143/143.
- **Pixel-diff 8 pages : 7×0 px ; home 0 px hors hero** (frames
  vidéo).
- **Inventaire : 129→122 occurrences, 75→74 couleurs** — #0b0a09
  (unique au CSS mort) supprimée + 6×#000 mortes. Les 18 #000
  vivants intacts. **Nouvelle référence : 122/74**, justifiée.

## 65.2 — Cache : diagnostic mesuré, correctif conforme

### Inventaire des headers réels (prod, par famille)

| Famille | Cache-Control | ETag | CDN | Constat |
|---|---|---|---|---|
| HTML | max-age=0, must-revalidate | ✓ | HIT | correct (mutable) |
| CSS / JS | max-age=0, must-revalidate | ✓ | HIT | **revalidé à chaque visite** |
| WebP/JPEG/SVG | max-age=0, must-revalidate | ✓ | HIT | idem |
| MP4 | max-age=0, must-revalidate | ✓ | HIT | hero 902 Ko re-téléchargé |
| Polices | — (aucune @font-face, stacks système) | | | rien à faire |
| 302 racine | max-age=0 | | | redirect locale FR/EN |

**Cause racine** : vercel.json ne définissait **aucune** règle de
cache (seuls nosniff + Referrer-Policy) → défaut Vercel partout.
**Aucune URL fingerprintée** → votre vigilance s'appliquait : pas de
cache long possible sur ces fichiers mutables.

### Tests avant correctif

- 304/If-None-Match et If-Modified-Since : **fonctionnels** (0 octet).
- Deux visites navigateur (Chromium prod) : visite 1 = 1 036,5 Ko ;
  visite 2 = **6 revalidations** + hero vidéo re-téléchargé après
  expiration du cache mémoire.

### Correctif (jamais de cache long sur un mutable)

1. **Fingerprint** (`fingerprint_assets_65.py`, intégré au
   buildCommand Vercel) : 93 assets → `/assets/cache/<nom>-<sha1[:10]>.<ext>`.
   **Originaux conservés** — aucune URL existante ne casse (crawlers,
   liens externes, réseaux sociaux). 330 HTML réécrits + CSS
   (`url()`, `image-set`) + JS (`fetch` search-index). og:image et
   favicons racine restent mutables (revalidation 304 ≈ 300 octets).
2. **vercel.json** : `/assets/cache/(.*)` → `public, max-age=31536000,
   immutable` ; tout le reste inchangé (revalidation à chaque fois).
3. `serve_dev.py` émule ces deux headers pour les tests locaux.

### Preuves après correctif

- **Invalidation de bout en bout** : modification du CSS → hash
  `572e6cc364` → `a4d6d21c92` → le HTML référence la nouvelle URL ;
  l'ancienne reste servie (200) — aucun 404 pour qui que ce soit.
- **Re-mesure locale fidèle** (headers émulés) : visite 2 = **15/15
  ressources du cache navigateur, 0 Ko réseau** (avant : 6
  revalidations) ; navigation `/en/blog` : 8 ressources communes du
  cache, 268 Ko de nouveau contenu seulement.
- Le HTML reste must-revalidate → un déploiement est visible
  immédiatement ; les assets changent d'URL avec leur contenu
  (invalidation par construction).

## Incident de process (documenté)

Le test d'invalidation a utilisé `git checkout` sur main.css, ce qui
a **réintroduit silencieusement le code mort 65.1**. Détecté par
l'inventaire (129 ≠ 122 attendu), suppression ré-appliquée, **toutes
les suites rejouées à 100 % sur l'état final**. (Deux faux « 0/10 »
e2e venaient aussi d'un serveur local tué par mes propres
redémarrages — diagnostiqués comme tels, non comme des régressions.)
Leçon retenue : jamais de `git checkout` d'un fichier modifié sans
stash ; l'inventaire couleurs sert aussi de détecteur de régression.

## Quatre murs (état final)

Build 13/13 · e2e 29/29 · hybride 0/290 · interactions 14/14 ·
contraste 143/143 · pixel-diff 7×0 px + home 0 px hors hero vidéo ·
inventaire 122/74 (nouvelle référence documentée).

## Chantier 66 proposé

Baseline Lighthouse/CWV mobile (4G) comme référence perf, re-mesure
du hit-rate CDN après quelques jours de trafic réel.
