# Brief de transition — Chantier 70

**Objet : B3 (formulaire contact) + premiers templates de pages (commercial).**

## Contexte

Le 69 a livré le socle : échelle typographique v24 appliquée sur les 50 pages (mur B1 PASS),
Services réintégré au header (mur B2 PASS), barre d'action mobile, signature hash du bundle,
et les trois murs automatisés (`verifie_direction_68.py`, `verifie_nav_68.py`,
`verifie_bloquants_68.py`). B3 et B4 restent ouverts, planifiés.

## 1. B3 — bouton d'envoi du formulaire contact (premier geste du chantier)

Le mur `--b3` montre 4/5 sous-critères déjà passants (nom accessible, cible 44px,
focus clavier, libellé d'envoi non vide). Manque : le **verbe d'envoi** dans le
libellé visible. Correction exacte :

- `site/src/harch/build_site.py` (~ligne 2177) : le bouton de l'étape 2 devient
  `Send the message` / `Envoyer le message` (l'étape 1 garde « Continue » — c'est
  une navigation d'étape, pas un envoi) ;
- ajouter `aria-label` explicite sur `[data-cform-submit]` : « Send the contact
  message » / « Envoyer le message de contact » ;
- vérifier : `python3 scripts/verifie_bloquants_68.py --b3` → PASS EN + FR.

## 2. Template COMMERCIAL — la home et les pages solutions/services

Appliquer `DIRECTION-68.md §2.1` au contenu (le 69 n'a touché que le shell et
la typo) : hero 7/5 avec preuve interactive réelle, bande de 3 chiffres datés,
sections une-promesse-une-preuve, UNE action primaire par écran. Les maquettes
`qa/chantier68/maquettes/home.html` restent la référence de composition.

Retours VLM du 69 à traiter comme matériel (pas comme juge) :
- le paragraphe d'intro de la section 01 (8 lignes) peut être découpé ;
- la timeline à 10 entrées peut être resserrée (regrouper 2027/2029 dans une
  entrée « roadmaps publiés ») ;
- le doublon « Careers / Join us » du bandeau final peut être réduit à un CTA.

## 3. Critères d'acceptation du 70

| Critère | Seuil | Mur |
|---|---|---|
| B3 résolu | 5/5 sous-critères EN + FR | `verifie_bloquants_68.py --b3` |
| 1 CTA primaire par écran (home refondue) | ≤ 1 bouton acid visible au fold | `verifie_direction_68.py` (extension CTA) |
| Échelle v24 tenue | 50/50 pages | `verifie_direction_68.py` |
| Nav tenue | 50/50 pages | `verifie_nav_68.py` |
| Aucune régression | e2e 109/109, contrastes 143/143, hybride 0 | suites existantes |

## 4. Hors périmètre du 70

- B4 (alt informatifs) : 72+, le registre `qa/chantier69/images.json` attend les
  premières images informatives ;
- templates technique/produit/documentaire : 71+ ;
- thème clair public : inchangé (le toggle existe, dark par défaut).
