# Chantier 56 — Rapport : le logo « Lattice-Dots H »

**Date** : 2026-12-06 (session 13) — **Statut** : terminé, validé, commit signé.

## 1. Demande du fondateur

Direction donnée en session 13 : une marque façon Tailscale — neuf ronds,
le « H » écrit par les ronds qui s'illuminent, palette minimaliste, ronds
blancs dont certains plus illuminés que d'autres, H discret, calme, qui
respire ; doit clairement marcher en sombre et en clair.

## 2. Ce qui a été fait

### 2.1 La marque (template.py `logo_svg()`)

- Grille 3×3 sur le viewBox 32 (positions 7/16/25) — la même géométrie
  réseau que le chantier 55, le langage change : **plus aucun trait**.
- **7 points portent le H** (les deux tiges 3+3, le centre de la barre) :
  rayon 2.8, currentColor plein. Le H est écrit uniquement par la
  lumière et la position.
- **2 points discrets** (haut-centre, bas-centre — les deux positions que
  la lettre n'utilise pas) : rayon 1.7, opacité .3.
- **Monochrome strict** : plus de nœud teinté par la scène — les
  variables `--sig-node` sont retirées du CSS (les teintes de scène
  restent dans les glows `--acc-rgb`, inchangés).

### 2.2 L'animation (main.css `.sig-*`)

- Une vague calme : les 7 points du H respirent en séquence (cycle 7 s,
  décalages .35 s — tige gauche haut→bas, centre, tige droite bas→haut ;
  opacité .82→1, échelle 1→1.07).
- Les 2 points pâles scintillent à peine (11 s, opacité .3→.18).
- `prefers-reduced-motion` respecté (kill global d'animations déjà en
  place, vérifié aux lignes 1162+ du CSS).

### 2.3 Les assets

- `favicon.svg` : carrelage encre, 7 points ivoire + 2 points pâles,
  aucun accent coloré.
- `og-default.png` régénéré (`scripts/gen_og_default.py`) : composition
  inchangée, la marque devient le H neuf points, le tagline acide du
  chantier 55 devient ivoire (l'acide ne vit plus dans la surface de
  marque), les points de rythme de la marge droite passent ivoire.
- Doc d'identité §11 (docs/research/06-brand-identity.md) : la décision,
  les assets, la validation.

## 3. Défaut trouvé et corrigé au passage (mur qualité)

**Régression honeypot préexistante** : depuis le changement de template
du chantier 51 (`data-mailto href="mailto:…"` au lieu de `#`), le faux
succès anti-spam (main.js, branche honeypot) affichait le panneau de
succès **avec l'adresse mailto réelle dans le DOM** — livrant l'adresse
au robot au lieu de la dissimuler. Le rapport e2e commis (29/29) datait
d'avant ce changement de template et n'avait jamais été rejoué. Corrigé :
la branche honeypot remet maintenant `href="#"` avant d'afficher le
panneau. La spéc e2e « honeypot → faux succès sans mailto » est verte à
nouveau — le rapport commis avait raison, le code avait regressé.

## 4. Validation

| Vérification | Résultat |
|---|---|
| Build from scratch | 328 pages HTML |
| Intégrité (test_build.sh) | parité EN/FR 163/163, sitemap 326 URLs 0 doublon, 11/11 URLs servies |
| E2E chantier 24 | **29/29** (honeypot corrigé) |
| VLM passe 1 — zoom marque x4 | H lu, 9 points — **défaut trouvé** : point central doré (teinte scène sahara) → corrigé (monochrome) |
| VLM passe 2 — zoom après fix | **PASS** — 7 points blancs uniformes, H clair, monochrome, zéro défaut |
| VLM passe 3 — fond clair + favicon | **PASS / PASS** — encre sur ivoire contrasté, carrelage propre |
| VLM passe 4 — nav 1440/390 + footer | **PASS ×3** — taille, centrage, aucun dégât de mise en page |
| VLM passe 5 — vague 3 instants | **PASS** — calme, H lisible dans chaque frame, aucun scintillement |
| VLM og-default.png | **Pass** (note : SECURITY atténué = traitement two-tone voulu du chantier 55) |

Captures : `qa/chantier56/capture/` (12 fichiers — nav, footer, zoom x4,
light, favicon, 3 frames de vague, home 1440/390).

## 5. Fichiers touchés

- `site/src/harch/template.py` — `logo_svg()` neuf points.
- `site/src/harch/assets/css/main.css` — bloc `.sig-*` (sigBreath/sigFaint),
  retrait `--sig-node` (variables + 7 scènes + commentaire).
- `site/src/harch/assets/js/main.js` — fix honeypot (chantier 56).
- `site/src/harch/assets/favicon.svg` — carrelage neuf points.
- `scripts/gen_og_default.py` + `site/src/harch/assets/og-default.png` —
  régénération.
- `scripts/capture_chantier56.py` — captures QA (nouveau).
- `qa/chantier56/RAPPORT.md` — ce rapport.
- `docs/research/06-brand-identity.md` — §11 addendum.
- `HARCH_SECURITY_STATE.md` — état mis à jour.
