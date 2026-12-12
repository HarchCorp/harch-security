# Chantier 113-3a — Audit global des images dupliquées / réutilisées

**Date :** audit exécuté sur `dist/` tel que déployé (lecture seule — aucun fichier de `dist/` modifié).
**Script :** `/home/z/my-project/scripts/duplicate_audit_113.py` · **Données :** `qa/chantier113/duplicate-audit.json`.

## 1. Méthode

- **Périmètre :** 356 pages HTML scannées (`dist/en/` 178 + `dist/fr/` 178), toutes références images capturées : `<img src/srcset>`, `<source srcset>` (dans `<picture>`), `<video poster>`, `url()` inline. Résultat : 0 image en CSS `background-image`, 0 image externe, 0 référence non résolue.
- **Fingerprint :** `assets/cache/<nom>-<hash10>.<ext>` remappé systématiquement vers le fichier canonique de `assets/img|video` (copies byte-identiques du chantier 65).
- **Familles logiques :** les variantes responsive `-640/-960/-1152` et les dérivés `-card/-thumb` d'une même base = UNE image logique (ex. `hero-datacenter.jpg` + `-640` + `-960` = 1 asset).
- **Pages logiques :** FR mappé vers son équivalent EN (`fr/x → en/x`) : la même photo sur EN+FR d'une même page n'est **pas** une réutilisation.
- **Perceptual hashing (Pillow) :** dHash 64 bits (gris 9×8) + aHash 64 bits (gris 8×8) par fichier, + sha256[:16]. Quasi-doublons = familles de noms **différents** à distance de Hamming dHash ≤ 8 (≤ 4 = quasi identiques).
- **Exclusions attendues :** `og-default.png` (meta `og:image` sur les 178 pages logiques — meta seule, pas un usage visuel) ; `media-credits.html` liste les fichiers **en texte** (tableau de crédits, 0 `<img>`) : ces mentions ne comptent pas comme usage visuel.

## 2. Chiffres clés

| Indicateur | Valeur |
|---|---|
| Pages HTML scannées | **356** (178 EN + 178 FR) |
| Fichiers images hashés | **102** (92 dans `assets/img/` + 10 dans `assets/video/`) |
| Références visuelles totales | **496** |
| Pages logiques EN avec au moins une image | 73 / 178 |
| **Assets logiques** | **40** |
| — utilisés sur exactement 1 page | **21** |
| — utilisés sur >1 page | **16** |
| — utilisés sur 0 page (orphans) | **3** (familles `lib-*`) |
| Groupes quasi-doublons (noms différents) | **2** |
| Fichiers orphan dans `assets/img/` | **9 fichiers** (3 familles × 3 tailles, ~1,68 Mo / 17,5 Mo) |

## 3. Réutilisation cross-page — TOUS les cas (16 assets)

### 3a. Couvertures d'articles blog — 8 cas, motif attendu « hub + article »

Chaque couverture est utilisée sur exactement 2 pages logiques : le hub `en/blog.html` (carte de listing) + sa propre page article. **Aucune couverture n'est réutilisée sur un autre article.**

| Image | Pages logiques | Alt (EN) |
|---|---|---|
| `blog-law-proof` | blog, blog/law-05-20-vital-operator-proof | Dim library aisle with rows of bound records |
| `blog-morocco-data` | blog, blog/morocco-09-08-personal-data-security | Modern building and palm-lined street in Morocco |
| `blog-nist-8547` | blog, blog/nist-ir-8547-what-changes | Macro photograph of quantum computer chip wiring |
| `blog-outsourcing` | blog, blog/morocco-outsourcing-article-12-controls | Professional working at a laptop with documents |
| `blog-passi-verify` | blog, blog/passi-how-to-verify-a-security-provider | Technicians inspecting equipment together |
| `blog-ransomware` | blog, blog/ransomware-defense-fundamentals | Tape library racks for data backup |
| `blog-rsa-hides` | blog, blog/cryptographic-inventory-where-rsa-hides | Macro of a motherboard and electronic components |
| `blog-zero-trust` | blog, blog/zero-trust-five-phases | Symmetric data center corridor |

### 3b. Images de catégorie `cat-*` — 8 cas, système « couverture de terme du glossaire »

Les 8 images `cat-*` servent de **cover du `page-hero` des pages de termes du glossaire** (46 des 50 pages `resources/glossary/*` ont une cover ; l'image est choisie par catégorie du terme). Réutilisation systématique et assumée, mais à arbitrer dans la politique média :

| Image | Nb pages | Pages (`resources/glossary/…`) | Alt (EN) |
|---|---|---|---|
| `cat-threat` | 8 | apt, bec, botnet, credential-stuffing, phishing, ransomware, supply-chain-attack, zero-day | Dark server racks with status LEDs |
| `cat-architecture` | 8 | attack-surface, mitre-attck, owasp-top-10, sase, sql-injection, sse, waf, zero-trust | Brutalist concrete towers against the sky, monochrome |
| `cat-identity` | 8 | iam, itdr, mfa, pam, sso, swg, vpn, ztna | Biometric identity verification terminal |
| `cat-operations` | 7 | mdr, mssp, siem, soar, soc, threat-intelligence, xdr | Operations center with monitor wall and control desks |
| `cat-cryptography` | 6 | cbom, cryptographic-agility, harvest-now-decrypt-later, ml-kem, nist-ir-8547, post-quantum-cryptography | Quantum computer cryostat in a laboratory |
| `cat-cloud` | 5 | casb, ciem, cnapp, cspm, cwpp | Server aisle in a data center, silhouette lighting |
| `cat-network` | 5 | ddos, fwaas, ids-ips, ngfw, sd-wan | Network patch panel with cables in a rack |
| `cat-endpoint` | 2 | edr, epp | Laptop on a modern office desk |

(`cat-data` : 1 seule page — glossary/dlp.)

## 4. Groupes de quasi-doublons (fichiers différents, même rendu)

### Groupe 1 — 🔴 `cat-cloud` ≡ `hero-datacenter` ≈ `lib-aisle-b` (d≤4, critique)

| Fichier | dHash | sha256[:16] | Dimensions | Usage |
|---|---|---|---|---|
| `cat-cloud.jpg` | `0e0f0f0f0f171717` | `da7398309d4e43dd` | 1920×1104 | 5 pages glossaire cloud |
| `hero-datacenter.jpg` | `0e0f0f0f0f171717` | `c3b9612ea9cd385a` | 1920×1104 | hero `crypto-intelligence` |
| `lib-aisle-b.jpg` | `0b0f0f0f0f171717` | `f446f947f9cb56f6` | 1920×1104 | **aucun** (orphan crédité) |

- **`cat-cloud` ↔ `hero-datacenter` : distance dHash 0**, même format 1920×1104, diff pixel moyenne 3,5/255 → **la même photo réencodée sous deux noms différents**. Elle apparaît donc réellement sur **6 pages logiques** : `crypto-intelligence` + 5 termes glossaire cloud (casb, ciem, cnapp, cspm, cwpp) — pages sans rapport entre elles.
- `lib-aisle-b` (d=2, diff 13/255) : photo très proche mais distincte — de toute façon **jamais utilisée**.
- **Anomalie de crédits :** `cat-cloud.jpg` est créditée dans media-credits (Prototyperspective, CC0) mais la ligne de `hero-datacenter.jpg` est vide « — — — ». Une même photo existe donc une fois créditée, une fois sans crédit : incohérence du registre média (chantier 112).

### Groupe 2 — `still-fiber-01` ≈ `still-fiber-02` ≈ `still-fiber-03` (d = 1– 6, attendu)

Stills consécutifs de la même séquence vidéo fibre optique, tous les trois sur `en/index.html` uniquement (bande « signature »). Série volontaire — pas une réutilisation problématique. (Les autres stills — `still-quantum-01` sur le hub blog, `still-systemtwo-02` sur l'accueil — n'ont aucun doublon.)

## 5. Couvertures d'articles — vérification exhaustive (8/8)

1:1 strict article → couverture, aucun doublon, aucune couverture empruntée à un autre article :

| Article | Couverture |
|---|---|
| blog/law-05-20-vital-operator-proof | `blog-law-proof` |
| blog/morocco-09-08-personal-data-security | `blog-morocco-data` |
| blog/morocco-outsourcing-article-12-controls | `blog-outsourcing` |
| blog/nist-ir-8547-what-changes | `blog-nist-8547` |
| blog/passi-how-to-verify-a-security-provider | `blog-passi-verify` |
| blog/ransomware-defense-fundamentals | `blog-ransomware` |
| blog/cryptographic-inventory-where-rsa-hides | `blog-rsa-hides` |
| blog/zero-trust-five-phases | `blog-zero-trust` |

## 6. Images utilisées sur des pages sans rapport

Un seul cas, mais majeur : **la photo « allée sombre de datacenter »** —
- en hero de `crypto-intelligence` (sous le nom `hero-datacenter.jpg`),
- en cover des 5 termes glossaire cloud (sous le nom `cat-cloud.jpg`),
soit **6 pages logiques sans lien entre elles** pour une même photographie. Aucun autre cas (industries 1 photo/page, produits/pages sans image, blog 1 couverture/article).

## 7. Orphans — `assets/img/` non référencés visuellement

9 fichiers (~1,68 Mo), 3 familles complètes (base + `-640` + `-960`), présentes **uniquement en texte** dans le tableau de crédits `media-credits.html` :

| Famille orphan | Fichiers | Remarque |
|---|---|---|
| `lib-aisle-b` | .jpg / -640 / -960 | quasi-doublon de la photo utilisée cat-cloud/hero-datacenter |
| `lib-aisle-c` | .jpg / -640 / -960 | dHash `1216cf6c2d4d4d9d`, aucun proche utilisé |
| `lib-rackbay` | .jpg / -640 / -960 | dHash `d3528e8e86968e4d`, aucun proche utilisé |

Tout le reste est utilisé : les 10 images de `assets/video/` (poster + stills + mp4) sont toutes référencées (accueil, hub blog) ; `band-join`, `careers-hero`, `company-about`, `platform-hero`, `hero-datacenter`, `cat-data` : 1 page chacun ; 9 `ind-*` : 1 page industrie chacune (le hub `industries.html` n'affiche pas de vignettes).

## 8. Matière première pour la politique d'allocation média

1. **Déduplication canonique obligatoire** : une photo = un identifiant unique au registre média. Cas concret : `cat-cloud.jpg` / `hero-datacenter.jpg` = même photo (2 noms, 2 encodages, 6 pages). Décision à prendre : soit cover glossaire dédiée à la catégorie cloud, soit hero dédié à crypto-intelligence — pas les deux avec le même visuel.
2. **Suppression ou allocation des 3 familles `lib-*`** (9 fichiers ~1,68 Mo, jamais affichées) — et corriger la ligne de crédit vide si `hero-datacenter.jpg` est conservé (source CC0 : voir ligne `cat-cloud`).
3. **Statuer sur le système de couvertures glossaire** : 8 images `cat-*` couvrent 46 pages de termes (jusqu'à 8 pages par image). C'est le principal poste de « réutilisation » du site — assumé (couverture par catégorie), mais si la politique exige 1 visuel unique par page, c'est ici que porte l'effort.
4. Motifs sains à conserver : hub blog + article (8), industries 1 photo/page, article 1 couverture, aucune réutilisation inter-articles, aucune image externe, aucune référence morte.
