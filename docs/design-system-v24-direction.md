# Design system v24 « Direction » — la typographie et les templates imposés par le chantier 68

> Décembre 2026. **Mise à jour chantier 69 : §2 et §3 sont IMPLÉMENTÉS sur le site**
> (murs `verifie_direction_68.py` et `verifie_nav_68.py` PASS 50/50) ; §4 composants
> et §5 templates restent la cible des vagues 70+. v23 reste le référent des
> éléments non encore migrés.
> Source de vérité : `qa/chantier68/DIRECTION-68.md` (spécification contraignante, arbitrage
> propriétaire A+B fondations / C signature encadrée), les 4 maquettes `qa/chantier68/maquettes/`
> et leurs captures. v23 reste le système **en production** jusqu'à ce que chaque vague soit
> livrée et vérifiée ; v24 décrit la **cible**.

## 1. Ce que le 68 décide (et ce qu'il ne touche pas)

| Décision | Détail |
|---|---|
| **Conservé de v23/production** | Palette désert (ink `#0c0c0c`, paper, sand, taupe, olive `#71865d`, acid `#fcff55`), Figtree + IBM Plex Mono, rayons 4/8 px, conteneur 82 rem, thème clair existant (`[data-theme="light"]`) |
| **Nouveau (cible)** | Échelle typographique unique 9 rôles, échelle d'espacement 8 px fermée, 4 templates typés, discipline CTA (1 acid/écran), navigation 5 entrées avec Services, mobile recomposé + barre d'action basse, signature C à données réelles vérifiables |
| **Interdit** | Hexagones, motifs cryptographiques abstraits, dégradés décoratifs, grilles de cartes uniformes, animations d'ornement, acid sur fond clair, corps < 15 px |

## 2. Échelle typographique v24 (remplace la fragmentation mesurée en 67)

| Rôle | Taille/interligne | Graisse | Police | Usage |
|---|---|---|---|---|
| Display | 64/68 | 700 | Figtree | H1 home, 1 par site |
| H1 | 44/50 | 700 | Figtree | 1 par page |
| H2 | 30/36 | 600 | Figtree | Ouverture de section |
| H3 | 20/28 | 600 | Figtree | Sous-section |
| H4 | 16/22 | 600 | Figtree | Intitulé de composant |
| Corps | 16/26 | 400 | Figtree | Jamais < 15 px |
| Corps S | 14/20 | 400 | Figtree | Aides, max 2 lignes |
| Méta mono | 12/16 | 500 | IBM Plex Mono | MAJUSCULES + tracking .08em |
| Data mono | 14/20 | 400 | IBM Plex Mono | Valeurs, tables, code |

Graisses autorisées : 400, 500, 600, 700 (800 réservé au Display). Mobile : H1 44→36,
H2 30→24, corps **inchangé 16**. Correspondance v23 : `title-page` 64 px devient Display,
les titres fluides v23 restent valables jusqu'à leur vague de migration.

## 3. Espacement et grille v24

- Échelle fermée : **4, 8, 16, 24, 40, 64, 96, 120 px** (remplace 72/72, 0/0 ×31, 374/100).
- Section standard : padding 96/96 desktop, 64/64 mobile.
- Grille 12 colonnes, gouttière 24/16, lecture plafonnée à **68ch**.
- Alignement : titres, corps et tables d'une colonne partagent la même origine X.

## 4. Composants v24 (planche `composants.html`)

- **Actions** : primaire acid (unique par écran ; en thème clair → ink/paper), secondaire
  outline taupe, tertiaire lien souligné. Deux acid visibles = bug.
- **Champs** : label 14/600 + aide 14 + champ mono 14 + états ok (olive) / erreur (error)
  en mono 13 — corrige M5/M6 du 67.
- **Table data** : en-têtes mono 12 MAJ, valeurs 14, zébrage sand 4 %, hairline,
  défilement horizontal dans conteneur (jamais d'écrasement, jamais de débordement page).
- **Badges** : olive = conforme, error = non conforme, taupe = info, neutre = n/a.
- **Encadré « ce que ça change »** : band-2, filet gauche olive 3 px (template technique).

## 5. Templates v24

| Template | Structure signature |
|---|---|
| Commercial | Hero 7/5 (message + preuve interactive réelle), bande 3 chiffres datés, sections 1 promesse/1 preuve, bande CTA finale |
| Technique | En-tête documentaire (kicker, méta mono datées, empreinte), sommaire sticky, colonne 68ch, tables + blocs code, encadré olive |
| Produit | 3 bénéfices mesurables mono, tableau specs normé, schéma SVG ingénierie, déploiement 4 étapes — **grille de cartes proscrite** |
| Documentaire | Date obligatoire en méta, lecture 68ch centrée, zéro CTA avant la fin |

## 6. Signature C v24 (données, pas décorations)

Kicker hash + divider hash + trame hero **uniquement**, transportant le SHA-256 réel du
contenu normalisé (vérifiable : `python3 scripts/injecte_hash_68.py verify` → 4/4 conformes).
Plafonds : ≤ 5 % surface, opacité ≤ 8 % (trame), interdite sur mobile. Zéro hexagone.

## 7. Règles de transition — état après le chantier 69

1. **Fait (69)** : les murs `verifie_direction_68.py` (B1, PASS 50/50) et
   `verifie_nav_68.py` (B2, PASS 50/50) existent, ont été baselinés avant le code,
   et bloquent toute vague en régression.
2. **Fait (69)** : l'échelle §2 est appliquée (un <h3> = taille H3 partout, y compris
   style-guide) ; les kickers .eyebrow sont passés en méta mono 12px (rôle §2) ;
   la nav §4 est en place (5 entrées, mega PQC 13 liens, scan en tête) ; la barre
   d'action mobile et la signature hash du bundle sont livrées.
3. Chaque vague suivante migre une famille complète (70 : template commercial + B3 ;
   71 : technique/produit ; 72+ : documentaire + B4) avec le triptyque de preuves
   établi (murs, e2e 109, contrastes 143, hybride 0).
4. Tout écart v24 (taille hors table, 2 acid visibles, hexagone, corps < 15 px) est un
   bug bloquant la vague, détecté par audit computed styles.
