# Chantier 57 — Vérification de production (preuves indépendantes)

**Horodatage** : 2026-12-06 17:50:02 UTC — **Résultat : 12/12 URL en
byte-parité avec le commit local `e74d64a`.**

Ces preuves sont reproductibles par n'importe qui, sans accès au
sandbox : les commandes ci-dessous s'exécutent depuis n'importe quelle
machine avec `curl` et `md5sum` (ou `openssl md5`).

## 1. Le commit GitHub

```bash
curl -s https://api.github.com/repos/HarchCorp/harch-security/commits/e74d64a \
  | python3 -c "import json,sys; r=json.load(sys.stdin); v=r['commit']['verification']; print(r['sha'][:7], 'verified:', v['verified'], '|', v['reason'])"
# attendu : e74d64a verified: True | verified
```

Le push `1c84cff..e74d64a  main -> main` est visible dans l'historique
public : `https://github.com/HarchCorp/harch-security/commits/main`.

## 2. Les 12 fichiers déployés (md5)

| URL (base `https://harchsecurity.tech`) | Octets | MD5 |
|---|---|---|
| `/favicon.svg` | 798 | `01d52a466fb03d89778b189dea27662f` |
| `/favicon-16.png` | 178 | `6d36dc4367b660b02ece6395db931975` |
| `/favicon-32.png` | 248 | `7ac65d6adf50650e47e40adfd654b96c` |
| `/apple-touch-icon.png` | 1262 | `fe24f60de9729663d0d2540c84d44fb9` |
| `/assets/icon-192.png` | 1226 | `a4426e3ae3fcf8e749ac7b5a428ef1fb` |
| `/assets/icon-512.png` | 3651 | `8e00df611b94b94ff7241dd01df9d356` |
| `/assets/mark-dark.svg` | 431 | `e79c0e5aa7d4ec58e0bdf9ec01f30774` |
| `/assets/mark-light.svg` | 431 | `fe62e930b9f3533728cf0985849f13a3` |
| `/assets/mark-mono.svg` | 401 | `fd2bb4dc8e8a3db983ddee44cf759521` |
| `/assets/lockup-dark.svg` | 4701 | `ec10a878f5364659e30a8b112a3cc92d` |
| `/assets/lockup-light.svg` | 4701 | `c2f57bfc874fd85d8d88892f4847d8b3` |
| `/assets/apple-touch-icon-180-white.png` | 1265 | `06b522698c060b95a50d4e53f1b05101` |

Vérification en une ligne (exemple sur `apple-touch-icon.png`) :

```bash
curl -s https://harchsecurity.tech/apple-touch-icon.png | md5sum
# attendu : fe24f60de9729663d0d2540c84d44fb9
```

## 3. Le head câblé en production

```bash
curl -s https://harchsecurity.tech/en/ | grep -o '<link rel="\(icon\|apple-touch-icon\)"[^>]*>'
```

Attendu (4 lignes, dans cet ordre) :

```html
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
```

## 4. Réconciliation de l'inventaire (correction)

Le rapport initial annonçait « 13 assets » — c'était une **erreur de
comptage** : le chiffre additionnait `favicon.svg` (préexistant,
régénéré au chantier 56) avec les fichiers du chantier 57. L'inventaire
exact du chantier 57 :

- **11 fichiers générés** par `scripts/gen_brand_icons.py` :
  favicon-16.png, favicon-32.png, apple-touch-icon-180.png,
  apple-touch-icon-180-white.png, icon-192.png, icon-512.png,
  mark-dark.svg, mark-light.svg, mark-mono.svg, lockup-dark.svg,
  lockup-light.svg.
- **11 fichiers déployés** (apple-touch-icon-180.png est copié au
  déploiement sous le nom `apple-touch-icon.png`, conforme à la
  convention iOS) + `favicon.svg` préexistant = **12 URL de marque
  vérifiées en production**.
- Les 13 gardes de `test_build.sh` couvrent ces 12 URL (favicon.svg +
  11) et échouent si l'une manque dans `dist/` — c'est la source de la
  confusion ; les deux gardes manquantes (mark-mono.svg, tuile claire)
  sont ajoutées au chantier suivant.
