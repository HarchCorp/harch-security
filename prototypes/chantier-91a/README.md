# Chantier 91A — les trois prototypes

Trois directions, une décision. Chaque prototype est **navigable, EN/FR, autoporteur** (zéro CDN — fontes auto-hébergées) et construit **sur le contenu réel du dépôt** : les 5 artefacts de laboratoire épinglés (sha256 revérifiés à chaque build) et les modules de données du site (solutions, industries, services, 12 chapitres PQC, glossaire, articles).

## Ouvrir

```bash
cd prototypes/chantier-91a/dist
python3 -m http.server 8765      # puis http://localhost:8765
# ou simplement ouvrir dist/index.html dans un navigateur
```

| Prototype | Direction | Périmètre |
|---|---|---|
| `a/` | **LEDGER** — le journal technique (ivoire, encre, oxyde) | Corporate : une, plateforme, solutions, industries, services |
| `b/` | **INSTRUMENT** — la salle d'instruments (nuit, crème, laiton) | Produit : M1 CBOM Explorer → M5 Live TLS Scanner, sur données réelles |
| `c/` | **ATHENAEUM** — la salle de lecture (vert bouteille, parchemin, dorure) | Connaissance : /learn, docs 3 volets, recherche, glossaire, figures |

## Vérifier

```bash
cd prototypes/chantier-91a
python3 build_91a.py all     # régénère (pins sha256 revérifiées — un écart refuse)
python3 contrast_91a.py      # 12/12 attendu
bash campaign_91a.sh          # 55 captures (serve sur 8765 + production « avant »)
python3 vlm_91a.py all        # boucle d'évaluation qui défie
python3 boards_91a.py         # contact sheet + planches avant/après
```

## Lire

- `docs/CHANTIER-91A/91A-A-DIRECTION-SPECIFICATIONS.md` — les trois systèmes
- `docs/CHANTIER-91A/91A-B-IMPLEMENTATION.md` — l'implémentation
- `docs/CHANTIER-91A/91A-C-VISUAL-COMPARISON-REPORT.md` — l'évaluation visuelle (3 rondes)
- `docs/CHANTIER-91A/91A-D-DECISION-GATE.md` — **la porte de décision**
- `docs/CHANTIER-91A/CHANTIER-91A-FINAL-REPORT.md` — le rapport final

**Aucun déploiement production. La reconstruction des 330+ pages n'est pas engagée — la direction doit être explicitement acceptée d'abord.**
