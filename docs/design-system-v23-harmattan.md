# Design system v23 « Harmattan » — replication du référent harmattan.ai

> Décembre 2026. Source de vérité : les 9 captures fondateur (SCR-001…009,
> 1920×1040) + le CSS public de harmattan.ai (`research/harmattan-entry.css`,
> `research/harmattan-home.html`, pages capabilities/autonomy/blog téléchargées
> dans /tmp). Application du protocole `docs/replication-protocol-v1.md`.
> Contenu Harch Security adapté à ce système — jamais copié mot à mot (§15).

## 0. Inventaire des captures (Phase A)

| ID | Fichier | Page | Vue | Éléments clés |
|---|---|---|---|---|
| SCR-001 | 4c0fef44 | Home (bas) | Join-the-mission vidéo + Get in touch | vidéo atelier, badge ■ JOIN THE MISSION, boutons blancs Careers/Join us, section beige #c9bba4 |
| SCR-002 | ae4edcf9 | Home (bas) | Get in touch + footer complet | footer noir 6 colonnes ■ NAVIGATE / JOIN US / LOCATIONS / LEGALS / PRESS / CERT, ligne mono « HARMATTAN AI 2026 ALL RIGHTS RESERVED » |
| SCR-003 | e9f8d46d | Capabilities | Hero + mega-menu ouvert | onglet actif blanc sur noir, panneau capacité VSHORAD + systèmes (Gobi/Kalahari), hero canyon désert, titre géant bas-gauche, ancre bas-droite ISR/Strike/Readiness, section 01 avec numéro gris |
| SCR-004 | 655ff626 | Home | Hero plein écran | BUILDING / autonomous / forces — Figtree 5rem uppercase lh .7, curseur clignotant, flèche ↘ dans le titre, sous-titre mono « coordinated saturation at the edge », widget blog bas-droite, navbar flottante translucide |
| SCR-005 | 1c5ce7ef | Capabilities | Carrousel Multi-Domain | 4 cartes image+texte, flèches ‹ ›, fond noir |
| SCR-006 | b45d8d02 | Home | Vision + hero partiel | manifeste centré sur beige clair #E9E7E2, logo en filigrane, widget blog haut-droit |
| SCR-007 | 75c6af23 | Autonomy | Hero + diagramme | eyebrow carré beige + AUTONOMY mono, titre 2 lignes centré, bouton beige split, dalles isométriques filaires, badges MISSION ORCHESTRATION / PLATFORM AUTONOMY |
| SCR-008 | 3476da1f | Capabilities (détail) | Menu latéral capacités | colonne gauche ~25 % liste capacités (élément actif souligné), 75 % vidéo drone plein cadre |
| SCR-009 | addddd3e | Blog | Grille articles | ■ BLOG jaune citron, titre sentence-case, bouton Read more split, 3 cartes image plein format + tags COMPANY/PRODUCT |

## 1. Mesures extraites du CSS réel de harmattan.ai (jauge absolue — pas d'estimation)

### 1.1 Typographie (fontes confirmées : Figtree + IBM Plex Mono)

| Token | Valeur mesurée | Usage |
|---|---|---|
| `title-hero` | **5rem** (80px), line-height **.7**, uppercase, letter-spacing 0, Figtree | BUILDING AUTONOMOUS FORCES (mobile 2.5rem) |
| `title-page` | **4rem** (64px) | titres de pages internes (Mission Capabilities) |
| `title-page-s` | 3rem | variantes |
| `title-system` | 5rem/3.5rem, lh .7, uppercase | blocs système (Gobi…) — 7.5rem en preview mono |
| `heading-1` | 2.5rem, lh 1 | h2 de section |
| `heading-2` | 2rem, lh 1.1 | |
| `heading-3` | 1.5rem | |
| `heading-4` | 1.25rem, w500, lh 1.2, ls 0 | titres de cartes |
| `label` | .875rem (mono 500, uppercase, ls .04em, lh .9–1.2) | ■ LABELS de section |
| `label-small` | .75rem mono | tags, badges |
| `button-large` | 1rem Figtree | boutons |
| `button-medium` | .9375rem, w500, ls .00625rem | navbar |
| corps | 1rem / .875rem | paragraphes |

Poids observés : 500 (96×) et 700 (50×) dominants, 400 courant, 200/300 pour le mono display.

### 1.2 Couleurs (comptées dans le CSS réel)

| Couleur | Occurrences | Rôle |
|---|---|---|
| `#0c0c0c` | 42 | fond principal (encre) |
| `#fff` | 26 | texte principal |
| `#fcff55` | 13 + déclinaisons alpha | accent acide (CTA Join us, carrés ■ actifs) |
| `#1d1c1a` | 7 | surface secondaire (grey) |
| `#eee9e5` | 6 | clear beige (boutons) |
| `#baae9b` | 2+alpha | dark beige (sections claires, boutons Learn more) |
| `#dbd6c9` | 2 | desert sand |
| `#a6adff` | déclinaisons | accent blue (badge orchestration) — **interdit chez nous (violet)** |
| `#dd1413` | 1 | error |
| Systèmes produits | `#71865d` sonora, `#7a8185` gobi, `#655c54` gibson, `#c1ae99` barkhan, `#8a827b` sahara, `#eff0d9` karakum | couleurs par système (nos « scènes ») |

Règle v23 : l'accent acide `#fcff55` **existe uniquement comme** CTA navbar + carrés ■ actifs + tags blog — jamais sur les liens courant, jamais en fond de section. Le violet `#a6adff` est remplacé par notre beige `#baae9b` (badge PLATFORM AUTONOMY sur la page Autonomy). Les scènes ambiantes v22 (sahara, earth, sky…) restent pour les vidéos.

### 1.3 Grille & layout

| Token | Valeur | Note |
|---|---|---|
| `--container-width` | **97rem** (1552px) | conteneur max desktop |
| colonnes | 12 desktop / 8 mobile, gouttière .75rem, marge 1.5rem | mesuré `:root` |
| navbar | flottante, translucide `rgba(12,12,12,.4)` + blur 40px, radius .25rem, inset .5rem | top-bar-background |
| navbar height | 4.5rem mesuré (translateY -4.5rem au scroll) | |
| logo hauteur | 1.25rem | |
| boutons | segments : label-container h 2.75rem (large) / 2rem (medium) / 1.5rem (small), padding 0 1rem, radius .25rem ; icône carré 2.75/2/1.5rem collé à droite | split button signature |
| breakpoints | 500px / 1050px | mesuré media queries |
| transitions | .3s cubic-bezier(.37,0,.63,1) boutons ; .5s cubic-bezier(.65,0,.35,1) nav | |

### 1.4 Composants signatures (à répliquer)

1. **Split button** : `[label-container][icon-container]` — deux pavés collés, l'icône ↘ dans un carré séparé, fond plein (accent/beige/blanc/noir), hover = 80% alpha.
2. **Label ■** : carré plein 8–10px + texte IBM Plex Mono uppercase ls .04em, précède chaque titre de section.
3. **Widget blog flottant** : carte bas-droite (vignette + label + texte + ✕), haut-droit en version compacte.
4. **Mega-menu à onglets** : item actif = pilule blanche texte noir ; panneau = liste capacités + colonne description + noms de systèmes.
5. **Titre hero 3 lignes** : UPPERCASE 5rem lh .7 + caret clignotant + flèche ↘ inline.
6. **Carrousel cartes** : image 16:10 + bloc texte sombre #1d1c1a + ↘ bas-droite, flèches ‹ ›.
7. **Menu latéral capacités** : liste gauche (item actif = surlignage beige translucide), média plein cadre à droite.
8. **Section numérotée** : « 01 » géant gris + label ■ + titre 2 colonnes 50/50.
9. **Manifeste vision** : fond clair #E9E7E2 (nous : #eee9e5), texte centré ~2.5rem, logo en filigrane.
10. **Footer noir** : 6 colonnes ■ (NAVIGATE/JOIN US/LOCATIONS/LEGALS/PRESS/CERT) + barre mono copyright.

### 1.5 Écart assumé (documenté)

- Harmattan est défense/autonomie ; Harch Security est cybersécurité — le vocabulaire, les noms de produits (nos 7 domaines), les faits et les parcours restent ceux de Harch (§15 du master prompt : interdiction de fabriquer des partenariats/capacités).
- Le violet harmattan (`#a6adff`) est remplacé par `#baae9b` (règle P5 : violet banni).
- Vidéos : les nôtres (boucles ambiantes 960×540 par scène) reprennent le placement full-bleed des héros ; pas de téléchargement des médias harmattan (licences Prismic privées).

## 2. Plan d'implémentation (dans template.py / main.css / build_site.py)

1. `main.css` : tokens v23 (typo scale ci-dessus, split buttons, labels ■, navbar flottante translucide, footer 6 colonnes, accent acide réservé CTA/états actifs).
2. `template.py` : `_header()` (navbar flottante, onglet actif pilule blanche, CTA acide split), `_footer()` (6 colonnes ■ + barre mono), boutons split partout (`btn` devient `[span label][span icon ↘]`), `hero_home()` (titre 3 lignes uppercase 5rem lh .7 + caret + ↘ inline + sous-titre mono + widget blog), `hero()` (titre 4rem bas-gauche + ancre bas-droite), `vision_section()`, section numérotée 01, carrousel cartes.
3. `build_site.py` : home (vision, join-the-mission vidéo, get-in-touch beige), pages capacités (mega-menu + rail latéral + carrousel), blog grid.
4. Accent usage strict : `.btn-acid` (CTA navbar + Join us), `.sq-acid` (carrés ■ actifs/tags blog), `.btn-beige` (Learn more), jamais ailleurs.

## 3. Addendum d'implémentation — passes 9-15 (2026-12-02)

- **Vraie photographie (SCR-005/009)** : 12 clichés extraits des 3 clips du
  registre (`still-dunes-01..04`, `still-sand-01..04`, `still-cnc-01..04`,
  1152×720 q5, extraction `scripts/extract_stills_v23.sh`) — rail produits,
  cartes blog, vignettes widgets. Crédit footage mono en pied de page.
- **Navbar** : `.v23 .nav` = pilule translucide (rgba(12,12,12,.4), blur
  40 px, radius .25rem) ; `.header-in` transparent ; carets masqués au repos ;
  CTA acide compact sans carré (`.header .btn-acid::after{display:none}`) ;
  hide-on-scroll translateY(-4.5rem) pendant le défilement descendant avec
  retour à l'arrêt (420 ms) — main.js ; le module « hover mega » historique est
  supprimé (fermait le mega ouvert au repos).
- **Mega produits ouvert au repos** : `<details open>` sur /products (is-current
  + open) ; structure liste+panneau (`.mega-split`), ancres de domaines ↘
  horizontales en base de hero (`.hero-anchors`), fil d'Ariane retiré sur les
  hubs products/solutions/blog.
- **Blog (SCR-009)** : grille 2 grandes tuiles + tuile sombre (glossaire),
  images portrait 350/430, tags à carré acide haut-gauche, date mono sous
  l'image (sous la ligne de flottage), filtres sous la grille, pas de navbar
  sur le hub (body.pg-blog).
- **Autonomy (SCR-007)** : deux dalles 3D empilées à faces pleines, badges
  callout beige #baae9b + acide #fcff55 reliés par lignes directrices internes,
  hero `page-hero--center` compact (padding-top 13.5rem), damier 5.5rem en
  overlay `::after`.
- **Footer (SCR-002)** : une rangée de 6 colonnes ■ (Navigate/Join us/Locations/
  Legals/Press/Cert), marque compacte à gauche, barre mono + crédits médias
  (CC BY 3.0 — Phoenix DustStorm).
- **Flèches split ↘** : tous les carrés d'icône utilisent le glyphe ↘
  (`M7 7l10 10M17 9v8H9`) ; Contact us = pastille à gauche (row-reverse) sans
  séparateur contrasté sur la bande beige.
- **Mobile** : mega statique dans le drawer (min-width:0), footer empilé,
  rail-sec sans flex plein-viewport < 1050 px — 0 px de débordement
  375/768/1440/1920.
