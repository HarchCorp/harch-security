# Synthèse VLM — 24 captures Palantir analysées

Chaque section est le JSON brut retourné par l'analyse visuelle de la capture.

## about

```json
{
 "famille": "page institutionnelle / About (manifeste de mission)",
 "composition": "asymétrique à deux voies en tête : titre géant aligné à gauche (~60% largeur) et phrase de mission en colonne droite (~30%), puis grande image héro pleine largeur débordant sous le pli ; densité faible, beaucoup d'espace blanc",
 "sections": [
  {
   "titre": "Bandeau d'annonce",
   "role": "notification / actualité",
   "contenu": "bandeau noir pleine largeur : 'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné et bouton de fermeture (×)"
  },
  {
   "titre": "Navigation",
   "role": "en-tête",
   "contenu": "logo Palantir à gauche ; à droite bouton 'Get Started' encadré, icône recherche et icône menu hamburger dans des cadres séparés"
  },
  {
   "titre": "Why We're Here",
   "role": "titre héro + énoncé de mission",
   "contenu": "titre display très grand ; à droite en plus petit : 'We believe in augmenting human intelligence, not replacing it.'"
  },
  {
   "titre": "Image héro",
   "role": "ancrage visuel / ambiance",
   "contenu": "photographie atmosphérique vue au-dessus des nuages avec ciel dégradé sombre et léger rendu de réseau de lignes/points (motif graphique) superposé"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#0a0a0a (estimé, bandeau)",
   "#ffffff (estimé, fond)",
   "#1a1a1a (estimé, texte)",
   "#3a4a5c (estimé, ciel image)",
   "#8a8a72 (estimé, voile beige image)"
  ],
  "fond": "blanc pur",
  "accent": "aucune couleur d'accent — noir sur blanc uniquement",
  "remarque": "palette quasi monochrome ; la couleur vient exclusivement de la photographie"
 },
 "typographie": {
  "style": "sans-serif grotesque moderne, titres avec terminaisons légèrement arrondies/customisées",
  "hierarchie": "contraste extrême : titre héro ~120px contre ~28px pour la mission, corps minimal",
  "remarque": "la hiérarchie repose sur la taille et le blanc, pas sur le gras ni la couleur"
 },
 "media": {
  "types": "photographie cinématographique pleine largeur, superposition de motif géométrique (réseau de nœuds)",
  "traitement": "image immersive, cadrage panoramique, voile coloré désaturé, débordement sous le pli"
 },
 "interactif": {
  "elements": "bandeau deffermable, lien souligné, bouton 'Get Started', icônes recherche et menu, bouton fermeture ×",
  "etats": "états non observables sur capture statique ; soulignement du lien comme seul indicateur visible"
 },
 "distinctifs": [
  "titre display monumental 'Why We're Here' comme signature typographique",
  "absence totale de couleur d'accent : noir/blun + photo",
  "énoncé de mission en colonne droite opposée au titre (tension asymétrique)",
  "photographie évocatrice plutôt que captures produit ou photos d'équipe",
  "motif discret de réseau/nœuds superposé à la photo",
  "navigation minimaliste avec boutons à simple contour"
 ],
 "adaptation_harch": "Transposable à un site cybersécurité post-quantique : hero typographique monumental avec un énoncé de positionnement d'un seul tenant (ex. 'La cryptographie d'aujourd'hui ne survivra pas à demain') en colonne opposée ; palette monochrome noir/blanc sans accent, la couleur venant d'un visuel d'ambiance (visualisation de chiffrement, particules quantiques) plutôt que de clips produit ; grande image immersive pleine largeur sous le titre ; bandeau d'annonce défermable pour publication technique/rapport ; boutons à simple contour sans remplissage ; densité faible et blanc généreux pour signaler la crédibilité et la sobriété scientifique ; motif géométrique discret (réseaux, treillis) comme langage visuel reconnaissable"
}
```

## aip

```json
{
 "error": "Expecting property name enclosed in double quotes: line 19 column 5 (char 1353)"
}
```

## apollo

```json
{
 "famille": "page produit / landing page SaaS B2B (plateforme Palantir Apollo)",
 "composition": "Layout asymétrique à deux blocs principaux : colonne textuelle gauche (titre, sous-titre, CTA) face à un grand visuel à droite (~40/60). Grande densité d'espace blanc, sections en bandes horizontales larges, grille éditoriale avec deux colonnes de texte introductif plus bas, puis une rangée d'icônes centrée en bas. Forte respiration verticale.",
 "sections": [
  {
   "titre": "Bandeau annonce",
   "role": "Notification éditoriale / communiqué",
   "contenu": "Fond noir plein écran, 'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné, croix de fermeture à droite"
  },
  {
   "titre": "En-tête / navigation",
   "role": "Navigation principale et branding",
   "contenu": "Logo Palantir + fil d'ariane '/ Apollo' à gauche ; bouton 'Get Started' (contour), icône recherche et icône menu burger à droite ; rangée de liens secondaires : Product, Explore Solutions, Content Hub, Developer Docs"
  },
  {
   "titre": "Hero",
   "role": "Présentation du produit et conversion",
   "contenu": "Titre 'Apollo' très grand, sous-titre 'Deploy Software Beyond Limits.', bouton noir plein 'Request a demo →' ; à droite visuel 3D abstrait iridescent sur fond lilas"
  },
  {
   "titre": "Introduction éditoriale",
   "role": "Contexte et proposition de valeur",
   "contenu": "Deux colonnes de paragraphes : problématique (complexité du déploiement logiciel) et réponse (R&D Apollo, plateforme flexible et extensible)"
  },
  {
   "titre": "Rangée de capacités (amorcée)",
   "role": "Piliers fonctionnels / features",
   "contenu": "Quatre icônes fines alignées horizontalement : écran/monitoring, déploiement, liste de tâches, sécurité/shield — titres non visibles (coupés au bas de la capture)"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#0a0a0a (estimation)",
   "#ffffff (estimation)",
   "#1a1a1a (estimation)",
   "#d9d4ec (estimation, fond visuel lilas)",
   "#6b6b6b (estimation, texte secondaire)",
   "#e8e4f5 (estimation, dégradés iridescents)"
  ],
  "fond": "Blanc pur dominant ; bandeau supérieur noir ; visuel hero sur fond lilas pâle",
  "accent": "Noir (bouton plein 'Request a demo') — accent chromatique apporté uniquement par le visuel 3D iridescent",
  "remarque": "Palette quasi monochrome noir/blur/grey : la couleur émotionnelle vient exclusivement de l'illustration 3D, créant un contraste luxe/minimalisme très Palantir"
 },
 "typographie": {
  "style": "Sans-serif grotesque moderne, denses, style Neue Haas/Helvetica-like",
  "hierarchie": "Très marquée : titre hero (~72-90px, léger) > sous-titre (~40px) > corps de texte (~18-20px) > navigation (~14px). Peu de graisses différentes, la taille fait la hiérarchie",
  "remarque": "Phrases courtes avec point final en exergue ('Limits.'), ton éditorial assumé, faible usage de bold"
 },
 "media": {
  "types": "Visuel 3D abstrait (rendu iridescent translucide), icônes vectorielles fines en contour (monoline)",
  "traitement": "Le visual hero occupe un bloc rectangulaire net sans radius apparent, fond lilas unifié ; icônes dans des cadres carrés très discrets, style technique et épuré"
 },
 "interactif": {
  "elements": "Bouton 'Get Started' (contour), bouton plein 'Request a demo' avec flèche →, lien souligné dans le bandeau, icônes recherche et burger, liens de navigation",
  "etats": "Non observables sur capture statique ; les boutons présentent deux traitements distincts (plein vs contour) suggérant une hiérarchie d'action primaire/secondaire"
 },
 "distinctifs": [
  "Bandeau annonce noir plein écran avec lien souligné et croix de fermeture",
  "Fil d'ariane produit dans l'en-tête ('Palantir / Apollo') au lieu d'un menu classique",
  "Hero asymétrique : texte à gauche, visuel 3D iridescent à droite",
  "Quasi-absence de couleur UI : monochrome + visuel holographique comme seul apport chromatique",
  "Typographie géante à graisse légère, phrasé éditorial avec ponctuation expressive",
  "Icônes monoline dans des micro-cadres carrés, esthétique 'blueprint' technique",
  "Très grande densité d'espace blanc, aucune carte ni bordure décorative"
 ],
 "adaptation_harch": "Transposable à un site cybersécurité post-quantique : garder la structure hero asymétrique (promesse courte à gauche, visuel scientifique/abstrait à droite), palette monochrome avec UN seul apport chromatique (ici remplacer l'iridescent par des rendus de courbes elliptiques, réseaux quantiques ou visualisations de chiffrement), bandeau noir d'annonce en tête (alertes CVE, publications), fil d'ariane produit dans l'en-tête pour l'architecture Harch/PQLS, hiérarchie typographique par taille avec phrases-manifestes courtes, icônes monoline en cadres carrés pour les piliers techniques (signature post-quantique, KEM, conformité, migration), bouton primaire noir plein 'Request a demo' — crédibilité et sobriété radicale plutôt que gradients et dashboards colorés."
}
```

## blog

```json
{
 "famille": "Hub / index de blog éditorial (page d'entrée de contenu)",
 "composition": "Grille asymétrique très aérée sur une seule vue. Bandeau noir pleine largeur en haut, puis header minimal (logo à gauche, CTA + recherche + menu burger à droite). Titre géant aligné à gauche occupant toute la largeur. Grande zone vide à gauche (respiration), paragraphe de description centré-droit, liste de catégories à droite sur ~1/3. Énorme densité de blanc : le contenu réel n'occupe que le tiers droit de la page.",
 "sections": [
  {
   "titre": "Bandeau d'annonce",
   "role": "Notification prioritaire / presse",
   "contenu": "Bandeau noir pleine largeur : 'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné, bouton fermeture (×) à droite."
  },
  {
   "titre": "Header",
   "role": "Navigation globale",
   "contenu": "Logo Palantir + wordmark à gauche ; à droite bouton outline 'Get Started', icône loupe (recherche), icône menu burger dans un cadre fin."
  },
  {
   "titre": "Titre de page",
   "role": "Hero typographique",
   "contenu": "'Palantir Blog' en très grande taille, sans image ni illustration, seul le texte porte le hero."
  },
  {
   "titre": "Introduction éditoriale",
   "role": "Positionnement / mission",
   "contenu": "Paragraphe en gris moyen décrivant la mission de l'entreprise, placé au centre-droit, largement détaché du titre."
  },
  {
   "titre": "Index de catégories",
   "role": "Navigation par thématiques du blog",
   "contenu": "Liste verticale de 5 entrées (Engineering & Technology, Company, Life at Palantir, Privacy & Civil Liberties, Palantir Global) séparées par de fines lignes horizontales, chaque entrée avec flèche → à droite."
  },
  {
   "titre": "CTA secondaire",
   "role": "Accès à l'archive complète",
   "contenu": "Bouton bordé 'Explore All Blog Posts' avec flèche, aligné à droite, en bas de section."
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#1a1a1a (estimé)",
   "#ffffff (estimé)",
   "#f5f5f5 (estimé)",
   "#666666 (estimé)",
   "#333333 (estimé)"
  ],
  "fond": "Blanc / blanc cassé très clair (#ffffff–#fafafa, estimé)",
  "accent": "Aucun accent chromatique ; le noir du bandeau supérieur joue le rôle d'accent structurel",
  "remarque": "Palette strictement monochrome noir/blanc/gris — zéro couleur de marque chromatique. La sobriété est le statement de design."
 },
 "typographie": {
  "style": "Sans-serif géométrique/humaniste moderne, graisses régulières, chiffres et lettres aux formes légèrement calligraphiques (style Palantir, type Neue Haas/Grotesk-like)",
  "hierarchie": "Contraste extrême d'échelle : titre hero (~100px+) > titres de catégories (~24px) > corps de texte (~18px) > bandeau (~14px). Pas de graisses display ; la hiérarchie repose sur la taille et l'espace.",
  "remarque": "Le texte d'intro en gris moyen désature hiérarchiquement ; les catégories en noir redeviennent le point focal de la section."
 },
 "media": {
  "types": "Aucun média visible : pas d'image, d'illustration, de vignette d'article ni de thumbnail.",
  "traitement": "Le design compense l'absence d'image par la typographie, les filets fins et l'espace négatif — le hub est un sommaire, pas une galerie."
 },
 "interactif": {
  "elements": "Boutons outline (Get Started, Explore All Blog Posts), liste de catégories cliquables avec flèches →, liens soulignés dans le bandeau, icônes recherche et burger, fermeture de bandeau (×).",
  "etats": "Non observables dans la capture ; indice : soulignement du lien dans le bandeau suggère un état lien standard. Les flèches → suggèrent des états hover (translation probable)."
 },
 "distinctifs": [
  "Monochromie totale, aucune couleur d'accent",
  "Titre hero purement typographique, sans visuel",
  "Liste de catégories avec filets horizontaux fins et flèches, style 'index éditorial' plutôt que cartes",
  "Asymétrie : ~2/3 gauche volontairement vides, contenu rejeté à droite",
  "Bandeau noir d'annonce en haut de page (pattern presse/IR)",
  "Boutons rectangulaires à bord fin 1px, sans rayon, sans fill",
  "Densité de blanc extrême comme signature de marque premium"
 ],
 "adaptation_harch": "Transposable directement à un hub éditorial B2B cybersécurité post-quantique : hero 100% typographique ('Harch Blog'), index de catégories à filets fins (Recherche, Cryptographie post-quantique, Conformité, Menaces, Produit) avec flèches →, bandeau noir d'annonce pour alertes/communiqués (ex: vulnérabilité Q-day, publication whitepaper). Garder la monochromie + un seul accent froid éventuel (bleu/acier) réservé aux états interactifs. L'asymétrie avec blanc généreux et l'absence de vignettes conviennent à une image premium/expertise ; toutefois pour Harch, envisager un bloc de 'dernière publication' en une (le hub Palantir suppose un flux sur une autre page) et ajouter des métadonnées techniques (date, tags) aux entrées pour crédibiliser l'expertise. Boutons outline 1px sans rayon = cohérence avec une identité technique/souveraine."
}
```

## careers

```json
{
 "famille": "page carrières / recrutement (landing careers)",
 "composition": "Agencement vertical, une seule colonne, très aéré. Barre d'annonce noire pleine largeur en haut, puis header avec logo + fil d'Ariane à gauche et CTA 'Get Started' + icônes recherche/menu à droite. Sous-header avec navigation secondaire en ligne (4 liens). Corps dominé par un titre héro typographique géant occupant presque tout l'espace, débordant sur les bords gauche et droit (texte tronqué 'PROBLEMS'), suggérant un bandeau défilant horizontal. Densité très faible, espace blanc généreux, asymétrie par débordement plutôt que par grille.",
 "sections": [
  {
   "titre": "Barre d'annonce",
   "role": "bannière promotionnelle / éditoriale",
   "contenu": "Fond noir, lien souligné 'Read CEO Alex Karp's Letter to Shareholders', croix de fermeture à droite"
  },
  {
   "titre": "Header principal",
   "role": "identité et navigation globale",
   "contenu": "Logo Palantir + fil d'Ariane '/ Careers' à gauche ; bouton 'Get Started' bordé, icône recherche et icône menu hamburger à droite"
  },
  {
   "titre": "Navigation secondaire",
   "role": "ancres internes de la page carrières",
   "contenu": "Liens texte : Open Positions, Getting Hired, Students and Early Talent, Life at Palantir"
  },
  {
   "titre": "Héro typographique",
   "role": "accroche de marque / statement de recrutement",
   "contenu": "Phrase monumentale en capitales 'NEED THE WORLD'S SMARTEST PEOPLE.' avec dégradé de gris vers la fin de ligne et flèche →, suivie d'un mot 'PROBLEMS' en gris très clair débordant hors écran (effet de scroll horizontal ou de teasing)"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#000000 (estimé, barre d'annonce et titre)",
   "#FFFFFF (estimé, fond principal)",
   "#111111 (estimé, header/icônes)",
   "#6B6B6B (estimé, texte secondaire / flèche)",
   "#E8E8E8 (estimé, mot 'PROBLEMS' en très clair)"
  ],
  "fond": "blanc pur (#FFFFFF estimé), bandeau noir en tête",
  "accent": "aucune couleur d'accent chromatique : le contraste noir/blanc et le gris jouent le rôle d'accent",
  "remarque": "Monochrome strict, la hiérarchie est créée par les niveaux de gris et la taille, pas par la couleur"
 },
 "typographie": {
  "style": "sans-serif grotesque neutre, proche Helvetica/Neue Haas, graisse bold pour le titre, regular pour la navigation",
  "hierarchie": "extrême : titre héro géant (~150-200px) en capitales vs liens de nav compacts (~15px) ; le saut d'échelle est le principal dispositif hiérarchique",
  "remarque": "La typo EST le design : pas d'illustration, la phrase en capitales avec dégradé d'opacité et flèche sert de visuel"
 },
 "media": {
  "types": "aucune image, aucune photo, aucun pictogramme décoratif ; uniquement du texte, une flèche (→) et des icônes UI (loupe, hamburger)",
  "traitement": "la ligne de titre est traitée comme une œuvre graphique : troncature volontaire, dégradé d'opacité (noir → gris clair), débordement hors cadre"
 },
 "interactif": {
  "elements": "lien souligné dans la barre d'annonce, fil d'Ariane cliquable, 4 liens de nav secondaire, bouton 'Get Started' bordé, icônes recherche et menu, croix de fermeture",
  "etats": "soulignement pour le lien actif/éditorial ; bouton CTA en style outline (fond blanc, bordure fine noire) ; pas d'états visibles de survol capturés"
 },
 "distinctifs": [
  "Titre-monument : la typographie à très grande échelle remplace tout visuel",
  "Débordement/troncature volontaire du texte hors du viewport (mot 'PROBLEMS' coupé)",
  "Dégradé d'opacité sur la fin du titre + flèche indiquant un mouvement horizontal",
  "Monochromatisme total, zéro couleur d'accent",
  "Énorme respiration blanche, densité minimale",
  "Barre d'annonce noire pleine largeur avec lien éditorial",
  "CTA outline minimaliste plutôt que bouton plein"
 ],
 "adaptation_harch": "Transposable : assumé un design typographique monochrome noir/blanc avec un héro de type statement ('We secure the post-quantum era.') en capitales géantes, débordant légèrement du cadre avec dégradé d'opacité pour suggérer la profondeur ; une barre d'annonce noire pour contenu éditorial (livre blanc, note de recherche) ; navigation secondaire par ancres textuelles sobres (Technology, Threats, Platform, Careers) ; CTA en outline fin plutôt que bouton coloré ; aucune image décorative — la rigueur typographique et le blanc communiquent l'expertise technique, cohérent avec un positionnement cybersécurité post-quantique haut de gamme. Conserver l'absence de couleur d'accent ou introduire un unique accent froid discret pour différencier."
}
```

## contact

```json
{
 "famille": "page de contact / conversion (formulaire ou point d'entrée contact)",
 "composition": "Ultra-minimaliste, une seule colonne, alignement à gauche, densité très faible. Bandeau noir pleine largeur en haut, header fin, titre h1 monumental, puis grand espace vide (le formulaire est probablement sous le fold ou en chargement). Beaucoup de whitespace dominant.",
 "sections": [
  {
   "titre": "Bandeau d'annonce",
   "role": "Notification / promotion persistante",
   "contenu": "'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné, bouton de fermeture (×) à droite"
  },
  {
   "titre": "Header",
   "role": "Navigation et CTA",
   "contenu": "Logo Palantir à gauche, à droite un bouton 'Get Started' encadré, une icône loupe (recherche) et une icône menu hamburger (deux lignes)"
  },
  {
   "titre": "Hero contact",
   "role": "Titre de page",
   "contenu": "'Contact Us' en typographie géante, aligné à gauche, sans sous-titre ni texte d'accompagnement visible"
  },
  {
   "titre": "Zone formulaire (hors frame visible)",
   "role": "Conversion",
   "contenu": "Non visible dans la capture — le corps de la page sous le titre est vide dans ce rendu"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#111111 (estimé)",
   "#FFFFFF (estimé)",
   "#1A1A1A (estimé)",
   "#333333 (estimé)"
  ],
  "fond": "Blanc pur (#FFFFFF estimé)",
  "accent": "Noir — l'accent est typographique et structurel, pas chromatique",
  "remarque": "Palette strictement monochrome noir/blanc ; aucun accent de couleur. Le contraste vient du bandeau noir vs fond blanc."
 },
 "typographie": {
  "style": "Sans-serif géométrique/grotesque moderne, graisse régulière à medium",
  "hierarchie": "Contraste extrême : titre h1 d'environ 100-120px très dominant, le reste du texte en petites tailles (bandeau ~14px, boutons ~16px)",
  "remarque": "La hiérarchie repose sur l'échelle plutôt que sur la couleur ou la graisse"
 },
 "media": {
  "types": "Aucune image visible ; uniquement icônes vectorielles (loupe, hamburger, croix, logo)",
  "traitement": "Icônes monochromes fines, cohérentes avec l'esthétique épurée"
 },
 "interactif": {
  "elements": "Bandeau avec lien souligné et bouton de fermeture, bouton 'Get Started' bordé (ghost/outline), icône recherche, menu hamburger",
  "etats": "États non observables sur capture statique ; le lien du bandeau est souligné (état lien visitable), bouton CTA avec bordure fine suggérant un état hover inversé probable"
 },
 "distinctifs": [
  "Titre h1 monumental (>100px) comme élément graphique principal",
  "Palette monochrome stricte sans aucune couleur d'accent",
  "Bandeau d'annonce noir pleine largeur détachable",
  "Boutons outline (bordure fine, fond transparent)",
  "Densité extrêmement faible : le contenu se réduit à un titre, le whitespace porte la sophistication",
  "Hamburger réduit à deux lignes (style minimal)"
 ],
 "adaptation_harch": "Transposable directement : adopter un h1 géant noir sur blanc pour 'Contactez-nous', palette monochrome avec un seul accent discret (ex. cyan/violet post-quantique) réservé aux CTA, boutons outline à bordure fine, bandeau d'annonce noir pleine largeur pour actualités (rapports, certifications, CVE), navigation minimaliste avec recherche et menu compact. Le whitespace généreux et la typographie monumentale transmettent la confiance technique et l'élite attendues d'un site cybersécurité B2B ; le formulaire de conversion doit rester sous le titre dans une colonne unique à gauche, sans visuels décoratifs."
}
```

## docs-architecture

```json
{
 "famille": "page de documentation technique (hub/overview d'un centre d'architecture)",
 "composition": "grille à trois colonnes asymétrique : sidebar de navigation gauche (~300px), colonne de contenu centrale large (dossier, fil d'Ariane, titre, paragraphes, illustration), table des matières étroite à droite (~250px). Barre supérieure globale avec logo, recherche centrale proéminente et navigation secondaire par onglets. Densité faible à moyenne, beaucoup de blanc, lecture confortable.",
 "sections": [
  {
   "titre": "Barre supérieure",
   "role": "identité + recherche globale + navigation principale",
   "contenu": "logo Palantir / Documentation (dropdown), champ de recherche avec raccourcis clavier (⌘+K), lien API Reference (externe), sélecteur de langue (EN), toggle thème sombre"
  },
  {
   "titre": "Onglets de section",
   "role": "navigation entre grandes rubriques de la doc",
   "contenu": "Capabilities, Getting started, Architecture center (actif, souligné et coloré), Platform updates"
  },
  {
   "titre": "Sidebar gauche",
   "role": "navigation locale de la rubrique Architecture center",
   "contenu": "entêtre 'ARCHITECTURE CENTER' avec icône de réduction, liste de pages : Overview (actif avec flèche), AIP Foundry and Apollo, The Ontology system, etc."
  },
  {
   "titre": "Fil d'Ariane + actions",
   "role": "contextualisation et actions utilitaires",
   "contenu": "Architecture center / Overview à gauche, bouton 'Copy Markdown' à droite pour copier la page"
  },
  {
   "titre": "Contenu principal",
   "role": "corps éditorial de la page",
   "contenu": "grand titre H1 'Overview', paragraphes introductifs denses mais lisibles, illustration schématique pleine largeur (diagramme concentrique FDE feedback)"
  },
  {
   "titre": "Table des matières droite",
   "role": "sommaire de la page courante",
   "contenu": "label 'CONTENTS', entrées hiérarchisées par indentation, entrée active en vert avec flèche"
  },
  {
   "titre": "Bouton feedback",
   "role": "collecte de retours utilisateur",
   "contenu": "bouton flottant vert foncé 'Send feedback' en bas à droite"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#ffffff (estimation, fond principal)",
   "#f5f7f5 (estimation, fond sidebar)",
   "#1a3c2e (estimation, vert foncé accent - onglet actif, boutons)",
   "#2e5e4a (estimation, vert moyen - liens actifs TOC)",
   "#3d3d3d (estimation, texte corps gris foncé)",
   "#8a9a90 (estimation, texte secondaire gris-vert)",
   "#e8ede9 (estimation, fond item actif sidebar)"
  ],
  "fond": "blanc pur pour le contenu, gris très clair légèrement verdâtre pour la sidebar",
  "accent": "vert foncé profond (forêt) utilisé avec parcimonie : onglet actif, TOC active, boutons",
  "remarque": "palette monochrome quasi bicolore (neutres + un seul vert de marque), très sobre, cohérente avec un positionnement premium/sérieux"
 },
 "typographie": {
  "style": "sans-serif grotesque moderne (type Founders Grotesk / Neue Haas), graisses variées, titres en graisse normale plutôt que bold",
  "hierarchie": "H1 très grand (~40px) à graisse légère/moyenne, corps ~16px interligne généreux, labels en majuscules espacées (ARCHITECTURE CENTER, CONTENTS), forte hiérarchie par taille et couleur",
  "remarque": "usage distinctif des small-caps espacées pour les labels de zone ; le titre sans gras donne un ton éditorial élégant"
 },
 "media": {
  "types": "une illustration diagrammatique pleine largeur (schéma concentrique avec icônes et flèches)",
  "traitement": "style ligne/monochrome cohérent avec la palette, encadrée d'une bordure fine gris clair, intégrée au flux du texte"
 },
 "interactif": {
  "elements": "champ recherche avec raccourci ⌘K, dropdowns (Capabilities, Platform updates, Documentation), onglets, sidebar réductible (icône ←|), bouton Copy Markdown, TOC avec liens d'ancrage, bouton Send feedback, toggle thème sombre",
  "etats": "états actifs marqués : onglet souligné+coloré, item sidebar sur fond gris clair avec flèche, entrée TOC en vert avec flèche → ; hover non observable"
 },
 "distinctifs": [
  "bouton 'Copy Markdown' — copie de la page au format LLM/markdown, signature moderne",
  "TOC à droite avec indentation reflétant la hiérarchie des titres et flèche sur l'entrée active",
  "labels en capitales espacées délimitant les zones (ARCHITECTURE CENTER, CONTENTS)",
  "accent vert forêt unique et restreint sur fond neutre",
  "recherche centrale en haut avec raccourci clavier visible (⌘+K)",
  "sélecteur de langue compact (badge EN) et toggle dark mode dans le header",
  "bouton feedback flottant persistant en bas à droite",
  "illustration diagrammatique monochrome intégrée éditorialement"
 ],
 "adaptation_harch": "Transposable : structure 3 colonnes (nav locale / contenu / TOC) pour la documentation Harch ; palette neutre + un seul accent de marque (peut devenir un vert/bleu cyber quantique) ; labels en capitales espacées pour délimiter sidebar et TOC ; recherche ⌘K centrale ; fil d'Ariane + bouton 'Copy Markdown'/'Copy as LLM context' (fortement pertinent pour une audience dev/B2B 2024+) ; TOC hiérarchisée avec état actif fléché ; bouton feedback flottant ; toggle dark mode et badge de langue dans le header ; diagrammes d'architecture monochromes encadrés pour schématiser la menace post-quantique et l'architecture Harch ; titres grands sans graisse excessive pour un ton éditorial premium crédible face à des CTO/DSI."
}
```

## docs

```json
{
 "famille": "Page d'accueil de documentation développeur (portail docs, landing de hub documentaire)",
 "composition": "Layout pleine largeur, en-tête en deux niveaux (barre principale + barre de navigation secondaire). Contenu en flux vertical : titre de section, toggle binaire aligné à droite, grille de deux grandes cartes héro côte à côte (50/50), puis section 'Product spotlight' en grille asymétrique de 3-4 cartes avec captures d'écran et texte décalé (texte à droite de l'image pour la première carte, texte sous l'image pour les autres). Densité moyenne, espacement généreux, marges blanches importantes.",
 "sections": [
  {
   "titre": "En-tête principal",
   "role": "Identité + recherche globale + actions",
   "contenu": "Logo Palantir + breadcrumb '/ Documentation' avec chevron déroulant, champ de recherche central large avec placeholder 'Search documentation' et raccourcis clavier (flèche + K), lien 'API Reference ↗', switcher de langue 'EN' et toggle de thème (icône croissant dans un bouton encadré)."
  },
  {
   "titre": "Barre de navigation secondaire",
   "role": "Navigation par grandes entrées documentaires",
   "contenu": "Liens de niveau 1 : 'Capabilities' (chevron), 'Getting started', 'Architecture center', 'Platform updates' (chevron)."
  },
  {
   "titre": "Explore Foundry & AIP",
   "role": "Titre de section + mode d'audience",
   "contenu": "Grand titre H1 côté gauche ; toggle segmenté 'CAPABILITIES' / 'DEVELOPERS' à droite (onglet actif : fond noir, texte blanc ; inactif : fond clair)."
  },
  {
   "titre": "Cartes héro (2)",
   "role": "Mise en avant thématique / CTA visuels",
   "contenu": "Carte gauche : fond bleu clair, titre 'Discover what's new in the platform', lien 'LEARN MORE ↗', illustration isométrique géométrique (cube escalier, cercle). Carte droite : fond bleu marine foncé, titre 'Build AI agents & automations with AIP', lien 'LEARN MORE ↗', illustration isométrique de plateformes/diamonds reliés par pointillés."
  },
  {
   "titre": "Product spotlight",
   "role": "Vitrine de fonctionnalités produit",
   "contenu": "Grille de cartes avec captures d'écran réelles du produit : 'Use AIP to write code, analyze data...' (capture d'un workspace avec carte du monde), 'No-code model training and deployment with Model Studio' (texte seul à droite), 'Record workflows and automatically generate documentation with Flow Capture', 'Use Pipeline Builder external pipelines... Databricks'. Chaque carte a un lien '↳ Learn more' souligné."
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#FFFFFF (estimé, fond)",
   "#0F1B2D (estimé, bleu marine foncé)",
   "#D8EAFB (estimé, bleu clair carte)",
   "#1A73C4 (estimé, bleu accent)",
   "#111111 (estimé, texte/noir toggle)",
   "#5F6B76 (estimé, gris texte secondaire)",
   "#E5E8EB (estimé, bordures)"
  ],
  "fond": "Blanc / blanc cassé très clair (estimé #FFFFFF–#FAFAFA)",
  "accent": "Bleu (double registre : bleu clair ciel et bleu marine profond pour contraste clair/fonction des cartes héro)",
  "remarque": "Palette duale cohérente avec le toggle de thème : les cartes héro fonctionnent comme démonstration des deux modes (clair = bleu ciel, foncé = bleu nuit). Aucune couleur criarde ; le contraste vient des blocs de grande surface."
 },
 "typographie": {
  "style": "Sans-serif humaniste moderne (estimation : type Palantir/Grotesk), graisse medium pour les titres, interlettrage légèrement positif sur les liens en majuscules ('LEARN MORE')",
  "hierarchie": "H1 très grand (~40-48px), titres de cartes héro ~36px, titres de section ~28px, corps de carte ~16-18px, labels/CTA en petites capitales (~13px), breadcrumb en gris",
  "remarque": "Hiérarchie par la taille plutôt que par la couleur ; le CTA en capitales soulignées avec flèche ↗ crée un motif répétable distinctif."
 },
 "media": {
  "types": "Illustrations vectorielles isométriques géométriques (cartes héro) et captures d'écran produit authentiques (cartes spotlight)",
  "traitement": "Illustrations à plat, style filaire/remplissage bicolore, intégrées au fond de la carte (sans bordure) ; captures d'écran avec cadre fin gris clair, coins quasi droits, présentées brutes pour la crédibilité technique."
 },
 "interactif": {
  "elements": "Champ de recherche avec raccourci clavier ⌘K affiché inline, dropdowns (Capabilities, Platform updates, Documentation switcher), toggle segmenté CAPABILITIES/DEVELOPERS, switcher de langue EN, bouton de thème (icône lune), liens externes avec flèche ↗, liens 'Learn more' avec flèche ↳",
  "etats": "Toggle actif = fond noir/texte blanc vs inactif fond clair/texte gris ; liens soulignés (état hover probable) ; champ recherche avec bordure visible et focus renforcé probable"
 },
 "distinctifs": [
  "Raccourci clavier (⌘ + K) affiché directement dans le champ de recherche",
  "Toggle d'audience CAPABILITIES/DEVELOPERS en haut à droite du contenu, style monochrome brut",
  "Cartes héro duales clair/foncé servant d'aperçu implicite des deux thèmes",
  "Motif CTA récurrent : 'LEARN MORE ↗' en capitales soulignées / '↳ Learn more' en minuscules",
  "Illustrations isométriques filaires bleues, langage géométrique cohérent",
  "Double barre d'en-tête : marque/recherche/actions + navigation par sections",
  "Captures produit réelles non maquillées dans le spotlight"
 ],
 "adaptation_harch": "Transposable à un site technique B2B cybersécurité post-quantique : (1) en-tête à deux niveaux avec recherche ⌘K proéminente pour la doc cryptographique/SDK ; (2) toggle d'audience style 'CAPABILITIES/DEVELOPERS' adaptable en 'PROTOCOLS/SDKs' ou 'ARCHITECTS/ENGINEERS' ; (3) cartes héro duales clair/foncé pour opposer par ex. menaces quantiques (foncé) vs solutions Harch (clair) — le registre bleu marine évoque la confiance et la souveraineté technique ; (4) motif CTA sobres en capitales soulignées plutôt que boutons colorés, cohérent avec une posture sérieuse ; (5) 'product spotlight' avec captures réelles de consoles/dashboards pour prouver la maturité technique ; (6) illustrations isométriques filaires pouvant représenter schémas de réseau, nœuds de chiffrement, topologies KEM/PQC ; (7) switcher langue EN + thème clair/foncé en standard dev-first ; (8) densité aérée et typographie taille-dominante pour la lisibilité de contenus complexes."
}
```

## explained

```json
{
 "famille": "page pédagogique / hub éditorial de série d'explication (content hub)",
 "composition": "Grille large à deux zones asymétriques : titre monumental à gauche (~60% largeur) et paragraphe descriptif en colonne droite (~30%), aligné en haut. Beaucoup d'espace blanc (air généreux, densité faible). Filet horizontal fin séparant le hero de la liste d'articles. Navigation secondaire horizontale sous le header principal.",
 "sections": [
  {
   "titre": "Bandeau annonce",
   "role": "notification/CTA institutionnel",
   "contenu": "Barre noire pleine largeur en haut : lien 'Read CEO Alex Karp's Letter to Shareholders' avec bouton de fermeture ×"
  },
  {
   "titre": "Header + breadcrumb",
   "role": "identité et localisation",
   "contenu": "Logo Palantir + fil d'Ariane '/ Privacy & Civil Liberties (PCL) Engineering' à gauche ; bouton 'Get Started' (bordure fine), icône recherche et icône menu à droite"
  },
  {
   "titre": "Navigation secondaire",
   "role": "navigation thématique de la section",
   "contenu": "Liens textuels : Principles, Technologies, AI Ethics, PCL Thought Leadership"
  },
  {
   "titre": "Hero éditorial",
   "role": "titre de la série + proposition de valeur",
   "contenu": "Titre géant 'Palantir Explained' sur deux lignes à gauche ; à droite un paragraphe d'accroche 'A series that explains who we are, what we do, and the principles that guide our work.'"
  },
  {
   "titre": "Liste d'articles",
   "role": "index de la série",
   "contenu": "Séparé par un filet horizontal ; titre d'article en très grande taille 'Palantir Is Not a Data Company (Palantir Explained, #1)' — le numéro d'épisode est intégré au titre"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#111111 (estimé, texte et bandeau)",
   "#FFFFFF (estimé, fond)",
   "#999999 (estimé, breadcrumb et liens secondaires)",
   "#E5E5E5 (estimé, filets)"
  ],
  "fond": "blanc pur, monochrome",
  "accent": "aucune couleur d'accent — contraste noir/blun uniquement",
  "remarque": "Palette strictement monochrome, proche du Swiss/international typographic style ; la hiérarchie vient de la taille et du poids, pas de la couleur"
 },
 "typographie": {
  "style": "Sans-serif grotesque moderne (style Founders Grotesk / Neue Haas), titres en poids regular/medium, interlettrage serré",
  "hierarchie": "Extrême : titre hero ~100px, titres d'articles ~60px, corps et nav ~16px — échelle de tailles très contrastée, peu ou pas de gras",
  "remarque": "Le titre d'article est aussi grand qu'un titre de section : approche éditoriale/print où le contenu est le design"
 },
 "media": {
  "types": "Aucune image visible : page uniquement typographique",
  "traitement": "Absence volontaire de visuels — la typographie monumentale remplace l'imagerie"
 },
 "interactif": {
  "elements": "Liens texte, bouton 'Get Started' encadré, icônes recherche et menu, lien souligné dans le bandeau, bouton fermeture ×",
  "etats": "Non observables sur capture statique ; liens secondaires en gris suggérant un état repos/discret"
 },
 "distinctifs": [
  "Titre héro monumental sans aucune image",
  "Composition asymétrique gauche/droite (titre vs accroche)",
  "Monochromie stricte noir/blanc",
  "Filets horizontaux fins comme seuls séparateurs",
  "Navigation à deux niveaux (breadcrumb + nav thématique)",
  "Numérotation éditoriale des articles intégrée aux titres",
  "Bandeau annonce noir pleine largeur en haut"
 ],
 "adaptation_harch": "Transposable directement : hero typographique monumental ('Post-Quantum Explained') opposé à un paragraphe d'accroche en colonne droite ; monochromie rehaussée d'un seul accent technique ; filets fins séparant une série numérotée d'articles pédagogiques (ex. 'Qu'est-ce que la cryptographie post-quantique, #1') ; nav secondaire par thèmes (Algorithmes, Menaces, Conformité, Migration) ; densité faible et air généreux pour signifier l'expertise ; bandeau supérieur pour annonce (standard, publication, alerte). Convient à un lectorat technique B2B : sobriété = crédibilité, pas de marketing visuel."
}
```

## foundry

```json
{
 "famille": "Page produit / plateforme (hero de page produit SaaS B2B)",
 "composition": "Grille large, très aérée, densité minimale. Header en deux niveaux : bandeau d'annonce noir pleine largeur au-dessus, puis barre de navigation (logo à gauche, CTA + recherche + menu à droite) et une seconde ligne de navigation primaire. Zone hero asymétrique : titre géant aligné à gauche occupant ~60% de largeur, sous-titre/description en colonne à droite (~30%), alignés sur une même baseline haute. Grand espace vide sous le hero, probablement réservé à un visuel produit.",
 "sections": [
  {
   "titre": "Bandeau d'annonce",
   "role": "Notification promotionnelle / éditoriale",
   "contenu": "'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné, bouton de fermeture (×) à droite"
  },
  {
   "titre": "En-tête / navigation",
   "role": "Identité + navigation principale + conversion",
   "contenu": "Logo Palantir à gauche ; CTA 'Get Started' (bouton encadré), icône recherche et icône menu hamburger à droite ; sous-ligne de nav : Palantir Foundry, About the Ontology, Industries (dropdown), Capabilities (dropdown), Learn Foundry (dropdown), Start Building Now"
  },
  {
   "titre": "Hero",
   "role": "Positionnement du produit",
   "contenu": "Titre display 'Palantir Foundry' très grand corps ; à droite, proposition de valeur : 'The Ontology-powered operating system for the sovereign enterprise'"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#111111 (estimé)",
   "#1a1a1a (estimé)",
   "#ffffff (estimé)",
   "#f5f5f3 (estimé)",
   "#333333 (estimé)"
  ],
  "fond": "Blanc cassé clair (#ffffff / #f5f5f3 estimés)",
  "accent": "Aucune couleur d'accent visible — monochrome noir/blanc ; le noir du bandeau d'annonce sert de contraste",
  "remarque": "Palette quasi exclusivement achromatique, signature minimaliste de Palantir ; l'accentuation passe par le poids, la taille et les encadrés, pas par la couleur"
 },
 "typographie": {
  "style": "Sans-serif grotesque moderne, style similaire à Founders Grotesk / Neue Haas (estimé)",
  "hierarchie": "Extrême : titre hero à très grande échelle (~110-130px estimé, graisse régulière), sous-titre ~32-36px, nav ~18px, corps discret. Peu de niveaux mais fort contraste d'échelle",
  "remarque": "Le mot 'Foundry' du logo utilise un 'r' stylisé (ligature/traits coupés), détail typographique distinctif"
 },
 "media": {
  "types": "Aucun média visible dans la capture : pas d'image, pas d'illustration, pas de capture produit — uniquement du texte et des icônes (logo, loupe, hamburger, chevrons)",
  "traitement": "Approche typocentrique : le vide et la typo portent la valeur perçue ; icônes linéaires fines, monochromes"
 },
 "interactif": {
  "elements": "Bandeau avec bouton fermer, lien souligné, CTA 'Get Started', icônes recherche et menu, dropdowns de navigation avec chevrons ('Industries', 'Capabilities', 'Learn Foundry')",
  "etats": "Lien souligné actif dans le bandeau ; onglet 'Palantir Foundry' souligné indiquant la page courante ; états hover non observables sur capture statique"
 },
 "distinctifs": [
  "Typographie display extra-large comme élément visuel principal, remplaçant toute image",
  "Palette strictement noir/blanc sans couleur d'accent",
  "Hero asymétrique titre géant / proposition de valeur en colonne droite",
  "Navigation sur deux niveaux distincts (actions en haut, rubriques en dessous)",
  "Bandeau d'annonce noir pleine largeur avec fermeture",
  "Bouton CTA à bordure fine (outline) plutôt que rempli",
  "Basilic d'espace blanc très généreux sous le hero",
  "Logo avec 'r' typographiquement modifié (trait distinctif de marque)"
 ],
 "adaptation_harch": "Transposable à un site cybersécurité post-quantique : hero typocentrique avec nom du produit/solution en très grand corps + proposition de valeur en colonne droite (ex. 'Chiffrement résistant aux ordinateurs quantiques pour l'entreprise souveraine') ; palette monochrome (noir profond sur blanc cassé) pour évoquer la rigueur technique et la confiance ; CTA outline discret ; navigation à deux niveaux avec dropdowns secteurs/capacités ; bandeau d'annonce noir pour publications d'experts ou alertes (menaces quantiques) ; espace blanc généreux pour exprimer la maîtrise et la sobriété — éviter l'accumulation de visuels au profit d'un ou deux schémas techniques précis"
}
```

## home-m

```json
{
 "famille": "page d'accueil immersive plein écran (hero vidéo dominante)",
 "composition": "mono-colonne, densité minimale, ~90% de l'écran occupé par un hero vidéo en plein viewport ; navigation réduite à une barre d'icônes flottante ; très grande asymétrie de contenu (presque vide en bas, focus total sur l'image)",
 "sections": [
  {
   "titre": "Bandeau d'annonce",
   "role": "notification éditoriale/prescriptive",
   "contenu": "'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné + bouton de fermeture (×)"
  },
  {
   "titre": "Barre de marque",
   "role": "identification + navigation",
   "contenu": "logo Palantir (icône + wordmark) aligné à gauche, fond contrasté plus clair que le hero"
  },
  {
   "titre": "Hero vidéo",
   "role": "accroche émotionnelle immersive",
   "contenu": "vidéo plein écran sombre (paysage abstrait ambré), texte du film quasi illisible à cette résolution, flèche de scroll descendante centrée en bas et bouton pause à droite"
  },
  {
   "titre": "Barre d'actions flottante",
   "role": "navigation mobile + conversion",
   "contenu": "menu hamburger et recherche regroupés en bas à gauche (double icônes jointives), CTA 'Get Started' en bouton rectangle blanc en bas à droite"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#0a0a0a (estimé)",
   "#1a1c1e (estimé)",
   "#c8783a (estimé)",
   "#d9a05a (estimé)",
   "#ffffff (estimé)",
   "#8a8a8a (estimé)"
  ],
  "fond": "noir/near-black dominant, ambiance cinéma",
  "accent": "ambre/orange diffus issu de la vidéo (organique, non appliqué à l'UI)",
  "remarque": "palette quasi monochrome avec accent uniquement par la lumière du média ; CTA blanc = seul point d'interface haute luminance"
 },
 "typographie": {
  "style": "sans-serif grotesque neutre (type Inter/Helvetica)",
  "hierarchie": "très aplatie sur ce viewport : seul le lien du bandeau est lisible en taille lisible ; hero en texte minuscule",
  "remarque": "le souligné sous 'Letter to Shareholders' est le seul indicateur de lien"
 },
 "media": {
  "types": "vidéo de fond plein écran, ambiance abstraite (nature/lumière)",
  "traitement": " très sombre, grading cinématographique chaud, vignettage, texte incrusté à faible contraste"
 },
 "interactif": {
  "elements": "lien souligné, × de fermeture, flèche de défilement circulaire, bouton pause circulaire, hamburger, recherche, CTA 'Get Started'",
  "etats": "aucun état hover pertinent en mobile ; contrôles du hero en cercles bordés blancs semi-transparents"
 },
 "distinctifs": [
  "UI quasi invisible : le design s'efface derrière le média vidéo",
  "Barre d'icônes hamburger+recherche fusionnée en un seul bloc bipartite",
  "CTA commercial isolé en bas à droite, détaché de la navigation",
  "Bandeau CEO/letter en haut : signal d'authority rather than marketing",
  "Contrôles vidéo ronds à contour fin, esthétique minimaliste"
 ],
 "adaptation_harch": "Reprendre le pattern 'immersion d'abord' : hero vidéo/sombre plein écran évoquant la profondeur technique (réseau, chiffrement), UI réduite à un logo + un CTA blanc unique ('Get Started' → 'Demander une démo'), flèche de scroll indicatrice, palette noir + accent unique porté par le média (idéal pour un thème post-quantique : fond noir, lueur cyan/violette). Le bandeau éditorial en tête (type 'Lettre des fondateurs' ou note de recherche) transmet la crédibilité experte, pertinent pour la légitimité scientifique d'un site cybersécurité B2B. Garder une barre de navigation minimaliste en bas ou hamburger pour préserver la densité visuelle très faible."
}
```

## home

```json
{
 "famille": "page d'accueil institutionnelle (landing corporate B2B) avec hero cinématique plein écran",
 "composition": "structure verticale en pleine largeur, très faible densité : bandeau d'annonce fin en haut, header flottant en glassmorphism (logo à gauche, CTA + icônes à droite), hero vidéo occupant ~100% du viewport sans texte éditorial visible, contenu d'information repoussé sous le pli (Featured News annoncé hors capture). Asymétrie fonctionnelle : identité à gauche, actions à droite, message légal centré en bas.",
 "sections": [
  {
   "titre": "Bandeau d'annonce",
   "role": "notification / publication prioritaire",
   "contenu": "Texte 'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné, bouton de fermeture (×) à droite, fond sombre légèrement distinct du header"
  },
  {
   "titre": "Header / barre de navigation",
   "role": "identité de marque et points d'entrée principaux",
   "contenu": "Logo Palantir (icône + wordmark) à gauche ; à droite : bouton plein 'Get Started', icône loupe (Show Search), icône hamburger (Show Navigation). Barre translucide arrondie flottant au-dessus du hero"
  },
  {
   "titre": "Hero vidéo",
   "role": "immersion émotionnelle et déclaration de ton (atmosphère plutôt que message produit)",
   "contenu": "Vidéo de fond plein écran, floue/abstraite dans des tons bruns ambrés ; aucun titre ni sous-titre visible dans le viewport ; mention légale DoW centrée en bas en surimpression ; flèche de scroll descendante et bouton pause en bas"
  },
  {
   "titre": "Featured News (carrousel à onglets)",
   "role": "preuve sociale et actualité corporate",
   "contenu": "Hors zone visible du viewport (sous le pli) ; amorcé par l'indicateur de descente en bas du hero"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#1a1410 (estimation) brun très sombre bas d'écran",
   "#4a3520 (estimation) brun ambré milieu",
   "#7a5c35 (estimation) ambre clair haut de vidéo",
   "#211d24 (estimation) bandeau d'annonce gris-noir",
   "#f2efe9 (estimation) blanc cassé du bouton Get Started",
   "#3a352e (estimation) header translucide"
  ],
  "fond": "vidéo plein écran en dégradé brun chaud (haut ambre vers bas quasi noir)",
  "accent": "blanc cassé du CTA 'Get Started' ; pas d'accent chromatique saturé",
  "remarque": "palette monochromatique chaude inhabituelle pour la tech (ni bleu ni noir froid) : l'identité colorée vient entièrement du média vidéo, pas de l'UI. Toutes valeurs = estimations visuelles."
 },
 "typographie": {
  "style": "sans-serif moderne humaniste, graisse regular/medium, interlettrage normal",
  "hierarchie": "hiérarchie minimale visible : texte de bandeau petit, label de CTA medium, mention légale en bas grande mais très faible contraste ; le logo est le seul élément de marque typographique",
  "remarque": "choix radical : quasi aucune typographie éditoriale au-dessus du pli ; la hiérarchie attendue est repoussée en sections 2+. Le texte légal en gros et peu contrasté agit comme élément graphique."
 },
 "media": {
  "types": "vidéo de fond plein écran (flou cinématique), pas d'images statiques ni illustrations visibles",
  "traitement": "vidéo diffusée, faible profondeur de champ, étalonnage brun/or homogène ; textes surimpressionnés avec assombrissement local pour lisibilité"
 },
 "interactif": {
  "elements": "lien texte souligné (bandeau), bouton CTA plein, icônes search et navigation, bouton pause vidéo, flèche scroll-to-content, bouton fermeture ×",
  "etats": "états non observables sur capture statique ; CTA à fort contraste suggérant hover visible ; mention légale à contraste réduit (état passif volontaire)"
 },
 "distinctifs": [
  "Hero 100% média sans aucun texte de positionnement : confiance totale dans l'atmosphère",
  "Header en pilule translucide flottante (glassmorphism) plutôt que barre pleine largeur",
  "Navigation primaire masquée derrière icônes hamburger + loupe : minimalisme extrême",
  "Palette chaude ambre/brun déroutante dans le secteur (anti-convention tech bleue)",
  "Bandeau d'annonce lié au CEO : communication personnelle en position la plus haute",
  "Mention légale gouvernementale intégrée esthétiquement dans le hero",
  "Icônes search et nav dans des conteneurs séparés au lieu d'une barre unifiée"
 ],
 "adaptation_harch": "Transposable : (1) hero vidéo plein écran atmosphérique (visualisation de chiffrement post-quantique, particules, réseau) sans jargon au-dessus du pli ; (2) header flottant translucide avec CTA unique 'Request a Demo' + recherche + menu masqué pour préserver l'immersion ; (3) bandeau d'annonce haute prioritaire (rapport NIST, publication de recherche) ; (4) palette monochromatique signature (ex. bleu acide sur anthracite au lieu d'ambre) portée par le média et non par l'UI ; (5) Featured News en carrousel à onglets sous le pli pour publications/vulnérabilités ; (6) flèche de scroll comme seul indicateur de continuation ; (7) mention conformité/réglementation intégrée sobrement en surimpression. À éviter : contraste aussi faible sur textes légaux (accessibilité), absence totale de proposition de valeur au-dessus du pli si l'audience cible est moins pré-disposée que celle de Palantir."
}
```

## impact-airbus

```json
{
 "famille": "page étude de cas client / showcase partenariat",
 "composition": "Grille asymétrique à deux colonnes en hero : titre géant à gauche (~60%), paragraphe descriptif à droite (~30%) aligné en haut ; grande zone média plein-largeur ensuite avec marges latérales ; densité aérée, beaucoup de blanc résiduel",
 "sections": [
  {
   "titre": "Bandeau annonce",
   "role": "Notification prioritaire persistante",
   "contenu": "« Read CEO Alex Karp's Letter to Shareholders » avec lien souligné et croix de fermeture, fond noir texte blanc"
  },
  {
   "titre": "Header / navigation",
   "role": "Identité et actions globales",
   "contenu": "Logo Palantir à gauche, bouton « Get Started » contouré, icônes recherche et menu burger à droite, minimaliste"
  },
  {
   "titre": "Hero étude de cas",
   "role": "Titre du cas + promesse",
   "contenu": "Titre massif « Airbus + Palantir » ; colonne droite : sous-titre descriptif « Connecting in-flight, engineering, and operations data for the aviation industry »"
  },
  {
   "titre": "Média hero vidéo",
   "role": "Immersion visuelle du partenariat",
   "contenu": "Lecteur vidéo grande largeur : avion Airbus en vol, logos Palantir + Airbus centrés, timecode 00:00, play/pause, légendes contextuelles en surimpression (« Innovation with Jobs: A Skywise™ Story », « Transforming the Factory Floor with Data », « Synergy/Cost Reduction/Efficiency »)"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#0B0B0B (est.)",
   "#FFFFFF (est.)",
   "#1A1A1A (est.)",
   "#3A3A3A (est.)",
   "#5C6B7A (est.)"
  ],
  "fond": "blanc pur (#FFFFFF est.)",
  "accent": "noir profond utilisé comme accent (bandeau, média) ; aucune couleur chromatique dans l'UI",
  "remarque": "Palette quasi monochrome noir/blanc, la couleur vient uniquement du contenu média (avion, logos Airbus)"
 },
 "typographie": {
  "style": "Sans-serif géométrique/neo-grotesque moderne, corps régulier",
  "hierarchie": "Contraste extrême : titre hero ~120-140px vs sous-titre ~28px vs micro-labels ~12px ; peu de niveaux mais des écarts de taille très marqués",
  "remarque": "Titre en graisse regular/light sur très grande taille, effet éditorial plutôt que marketing"
 },
 "media": {
  "types": "vidéo hero cinématique avec overlays texte et logos",
  "traitement": "Média réel (photo/vidéo d'avion) non stylisé, cadré plein cadre, logos blancs en superposition, sous-titres/thèmes affichés en début de vidéo"
 },
 "interactif": {
  "elements": "Lien texte souligné (bandeau), bouton « Get Started » contouré, icônes recherche et menu, contrôles vidéo (play/pause, curseur, timecode)",
  "etats": "États observables limités : soulignement du lien, bouton à bordure fine sans remplissage, fermeture X du bandeau"
 },
 "distinctifs": [
  "Titre hero de taille monumentale occupant la largeur",
  "Écriture du partenariat sous forme d'équation « Airbus + Palantir »",
  "Asymétrie calculée : masse textuelle gauche vs colonne étroite droite",
  "Monochromie stricte, la couleur déléguée aux médias",
  "Vidéo comme preuve plutôt que screenshots produit",
  "Micro-labels thématiques en surimpression sur la vidéo"
 ],
 "adaptation_harch": "Transposable à HARCH : hero monumental « HARCH + [Client] » avec promesse courte en colonne droite ; palette noir/blanc stricte renforçant la gravité cybersécurité (accent possible : couleur quantique unique) ; vidéo ou schéma animé de flux de données post-quantique en preuve plutôt que diagrammes statiques ; micro-labels de thématiques (zero-trust, migration PQC, conformité) en overlay ; densité faible et typographie éditoriale pour crédibilité B2B haut de gamme"
}
```

## impact-hub

```json
{
 "famille": "Index / hub d'études de cas clients (landing de section 'Enterprise Transformation')",
 "composition": "Grille asymétrique deux colonnes : très grand titre éditorial occupant ~60% gauche, colonne droite étroite avec texte d'introduction. Densité très faible, blanc dominant, bandeau d'annonce noir plein en haut, header minimaliste.",
 "sections": [
  {
   "titre": "Bandeau d'annonce",
   "role": "Notification promotionnelle / editorial",
   "contenu": "'Read CEO Alex Karp's Letter to Shareholders' (lien souligné) + bouton de fermeture ×"
  },
  {
   "titre": "Header",
   "role": "Navigation et actions primaires",
   "contenu": "Logo Palantir à gauche ; à droite bouton 'Get Started' encadré, icône recherche, icône menu hamburger"
  },
  {
   "titre": "Héro titre",
   "role": "Déclaration de positionnement",
   "contenu": "'Enterprise Transformation — from Insight to Impact' en très grands caractères multi-lignes"
  },
  {
   "titre": "Colonne intro + CTA secondaire",
   "role": "Accroche et redirection vers les cas clients",
   "contenu": "Paragraphe 'Powering critical decision-making across industries to deliver tangible value.' puis lien/texte 'See our deployments in action.'"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#FFFFFF (estimé)",
   "#111111 (estimé)",
   "#1A1A1A (estimé, bandeau)"
  ],
  "fond": "Blanc uniforme (estimé)",
  "accent": "Aucun accent chromatique — monochrome noir/blanc (estimé)",
  "remarque": "Palette strictement achromatique ; le contraste remplace la couleur comme device visuel"
 },
 "typographie": {
  "style": "Sans-serif grotesque moderne, graisse régulière/medium, terminaisons légèrement humanistes",
  "hierarchie": "Extrême : titre héro ~100-120px vs corps ~28-32px ; pas de graisse lourde, la hiérarchie repose sur la taille et l'espace",
  "remarque": "Titre avec tiret cadratin inséré, interlignage serré mais lisible"
 },
 "media": {
  "types": "Aucun média visible au-dessus du pli (pas d'image, vidéo, illustration)",
  "traitement": "La typographie est le média ; les visuels de cas clients sont probablement sous le pli"
 },
 "interactif": {
  "elements": "Bouton 'Get Started' bordé, icônes recherche et menu, lien souligné dans bandeau, fermeture ×",
  "etats": "États non observables sur capture statique ; styles sobres à prévoir (hover discret)"
 },
 "distinctifs": [
  "Typographie monumentale comme élément graphique principal",
  "Absence totale de couleur et d'ornement",
  "Asymétrie éditoriale titre gauche / intro droite",
  "Bandeau noir en尖叫 full-width pour contenu éditorial",
  "Boutons et bordures fins, 1px, rectangulaires sans radius visible",
  "Beaucoup d'espace vide en bas de zone visible"
 ],
 "adaptation_harch": "Transposable à Harch : hero typographique géant monochrome ('Post-Quantum — from Threat to Resilience') asymétrique avec colonne d'accroche à droite ; palette noir/blanc renforçant la crédibilité technique ; remplacer les études sectorielles Palantir par index de cas clients (secteurs critiques : défense, finance, telecom) ; bandeau noir pour annonce (nouveau standard, publication NIST) ; design épuré 1px sans radius, beaucoup de blanc, lien 'See our deployments in action' comme CTA sobre vers les cas clients. Noter : 'sniper' typo à corriger — bandeau noir full-width."
}
```

## letter

```json
{
 "famille": "page éditoriale hub / lettre aux actionnaires (long-format entry point)",
 "composition": "grille asymétrique à deux zones : titre géant à gauche occupant ~50% de largeur, date alignée à droite en haut ; après un séparateur horizontal fin, nouvelle ligne à deux colonnes inégales (introduction à gauche ~45%, liste de liens linguistiques à droite ~50%) ; forte densité de blanc, mise en page minimale, quasi monolithique",
 "sections": [
  {
   "titre": "Bandeau d'annonce supérieur",
   "role": "notification / renvoi éditorial",
   "contenu": "barre noire plein largeur : 'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné, bouton de fermeture × à droite"
  },
  {
   "titre": "En-tête de site",
   "role": "navigation et identité",
   "contenu": "logo Palantir à gauche ; à droite bouton outline 'Get Started', icône recherche et icône menu dans des cadres carrés"
  },
  {
   "titre": "Bloc titre",
   "role": "hero éditorial",
   "contenu": "titre monumental sur deux lignes 'Letter to Shareholders' à gauche, date 'November 2, 2026' en grande taille alignée à droite sur la même zone"
  },
  {
   "titre": "Séparateur + introduction",
   "role": "transition et contexte",
   "contenu": "fine ligne horizontale sur toute la largeur, puis texte 'Read the letter from Chief Executive Officer Alex Karp:' en taille de sous-titre à gauche"
  },
  {
   "titre": "Sélecteur de langue",
   "role": "accès aux versions de la lettre",
   "contenu": "liste verticale de lignes pleine largeur : English, Français, Deutsch, chacune avec flèche → à droite, séparées par des filets horizontaux (motif liste-type table)"
  },
  {
   "titre": "Pied de page",
   "role": "navigation globale et mentions",
   "contenu": "colonnes : copyright '© 2026 Palantir Technologies Inc. / All rights reserved.' à gauche, puis colonnes OFFERINGS (American Tech Fellowship...), IMPACT STUDIES (Airbus, Axel Springer...), CAPABILITIES (AI + ML, AIP for Developers...), DOCUMENTS (Developer Community, Platform Documentation...) avec en-têtes en petites capitales grises"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#0F0F0F (estimation, texte et bandeau)",
   "#FFFFFF (estimation, fond principal)",
   "#999999 (estimation, en-têtes de colonnes footer)",
   "#333333 (estimation, filets et bordures)"
  ],
  "fond": "blanc pur #FFFFFF (estimation) sur toute la page ; bandeau d'annonce noir #0F0F0F (estimation)",
  "accent": "aucune couleur d'accent — monochrome noir/blanc, liens et flèches en noir",
  "remarque": "palette strictement bichromale ; le contraste vient de la typographie et des filets, pas de la couleur"
 },
 "typographie": {
  "style": "sans-serif géométrique/humaniste moderne (style Palantir, proche Grotesk), graisse régulaire, crisp",
  "hierarchie": "échelle extrême : titre hero ~90-100px en graisse normale (pas bold), date ~36px, sous-titre ~32px, liens de langue ~20px, footer en petites capitales espacées pour les catégories",
  "remarque": "le titre monumental en graisse medium plutôt que bold crée l'identité ; hiérarchie reposant sur la taille et l'espace, non sur la graisse"
 },
 "media": {
  "types": "aucune image ni vidéo visible ; uniquement du texte, des icônes vectorielles (recherche, menu, flèches, logo)",
  "traitement": "icônes en trait fin monochrome s'intégrant à la grille typographique"
 },
 "interactif": {
  "elements": "bandeau avec lien souligné et fermeture ×, bouton 'Get Started' outline, icônes recherche et menu cadrées, lignes de langue cliquables avec flèche directionnelle, liens de footer",
  "etats": "états non observables sur capture statique ; soulignement du lien dans le bandeau suggère un état hover/link"
 },
 "distinctifs": [
  "titre hero monumental occupant la moitié de la largeur, aligné à gauche avec la date en contrepoint à droite",
  "motif de liste linguistique type table : texte à gauche, flèche → à droite, filets horizontaux",
  "monochrome strict noir/blanc sans aucun accent coloré",
  "espacement vertical généreux entre le hero et la section de sélection de langue",
  "filet horizontal fin comme unique séparateur structurel",
  "footer multi-colonnes avec en-têtes en petites capitales grises",
  "double point d'entrée vers la lettre (bandeau noir + page dédiée)"
 ],
 "adaptation_harch": "Transposable tel quel comme hub éditorial (rapports techniques, livres blancs, briefings) : hero typographique monochrome avec date en regard, liste de ressources type table (titre + flèche + filets) pour les versions/formats (PDF, FR/EN), bandeau d'annonce noir en haut pour les alertes ou nouveautés, filets fins comme seul séparateur, et footer multi-colonnes avec catégories en petites capitales — cohérent avec un positionnement sobre et souverain en cybersécurité post-quantique, sans images décoratives."
}
```

## nav-open-m

```json
{
 "famille": "Navigation mobile ouverte (menu plein écran / overlay)",
 "composition": "Colonne unique verticale pleine largeur, densité faible et aérée ; logo en haut à gauche, liste de liens hiérarchisée par indentation (sous-liens avec flèches ↳), séparateurs horizontaux fins délimitant des zones (Navigation / Latest News), barre d'actions flottante en bas",
 "sections": [
  {
   "titre": "En-tête",
   "role": "Identification de marque",
   "contenu": "Logo Palantir (icône + wordmark) en haut à gauche sur fond sombre"
  },
  {
   "titre": "Label NAVIGATION",
   "role": "Séparation sémantique / eyebrow label",
   "contenu": "Micro-label en capitales espacées au-dessus de la liste de liens"
  },
  {
   "titre": "Liens principaux et sous-liens",
   "role": "Arborescence du site",
   "contenu": "Sovereign AI ; sous-liens indentés avec glyphe ↳ : AIP, Foundry, Gotham, Ontology, Apollo ; puis Offerrings (Offerrings), Impact Studies, Documentation ; liens secondaires plus atténués : Careers, Newsroom, Palantir Explained (ce dernier très faible, possiblement en cours d'apparition)"
  },
  {
   "titre": "Latest News",
   "role": "Bloc d'actualités en pied de menu",
   "contenu": "Label LATEST NEWS + lien NEWSROOM ↗ souligné, aperçu d'article 'THE TIMES, JUNE 9, 2026' partiellement visible"
  },
  {
   "titre": "Barre d'actions flottante",
   "role": "Actions globales persistantes",
   "contenu": "Deux boutons carrés en bas à gauche (icône X / fermeture, icône loupe / recherche) et bouton 'Get Started' en bas à droite"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#1a1d1f (estimé) fond sombre",
   "#0f1112 (estimé) fond profond",
   "#ffffff (estimé) texte principal",
   "#8a8f94 (estimé) texte secondaire atténué",
   "#3a3d40 (estimé) séparateurs / texte très faible"
  ],
  "fond": "Gris anthracite très sombre, quasi noir, uniforme (#1a1d1f estimé)",
  "accent": "Blanc pur pour les liens actifs ; pas de couleur d'accent chromatique visible",
  "remarque": "Palette strictement monochrome ; la hiérarchie repose uniquement sur l'opacité/luminance du texte et non sur la couleur"
 },
 "typographie": {
  "style": "Sans-serif géométrique/humaniste moderne, graisse régulière, interlettrage légèrement large sur les labels",
  "hierarchie": "3 niveaux visibles : micro-labels en capitales petites et espacées, liens principaux en grande taille (~20-24px estimé), sous-liens indentés de même taille mais avec glyphe ↳, liens secondaires en opacité réduite",
  "remarque": "La taille des liens de navigation est inhabituellement grande pour un menu mobile, évoquant un style éditorial ; la dégressivité d'opacité (blanc → gris → gris très faible) suggère des états ou une animation d'entrée"
 },
 "media": {
  "types": "Logo vectoriel, glyphes typographiques (↳, ↗), icônes de boutons (croix, loupe), amorce d'image/photo en bas coupée par le viewport",
  "traitement": "Aucune image décorative dans le menu lui-même ; médias réservés au bloc d'actualités sous le pli"
 },
 "interactif": {
  "elements": "Bouton de fermeture (X), bouton recherche, bouton CTA 'Get Started', lien externe NEWSROOM ↗, liste de liens cliquables",
  "etats": "Gradation d'opacité des liens (actif/atténué/en cours de révélation), soulignement du lien externe, boutons à bordure fine sur fond sombre"
 },
 "distinctifs": [
  "Sous-liens marqués par un glyphe ↳ au lieu d'un retrait seul ou d'un chevron",
  "Hiérarchie exprimée par la luminance (opacité) plutôt que par la couleur ou la graisse",
  "Micro-labels en capitales espacées (NAVIGATION, LATEST NEWS) comme rythme visuel",
  "Barre d'actions flottante en bas : fermeture + recherche à gauche, CTA à droite, surmontant le contenu",
  "Bloc d'actualités intégrée directement dans le menu avec citation de source presse",
  "Menu occupant tout l'écran, esthétique éditorial/sombre très sobre, sans ombres ni rayons de boutons marqués"
 ],
 "adaptation_harch": "Transposable directement : menu mobile plein écran sur fond anthracite monochrome avec arborescence (solutions/plateformes en liens principaux, modules en sous-liens ↳), micro-labels en capitales pour rythmer (PRODUITS, RESSOURCES), hiérarchie par opacité plutôt que couleur (cohérent avec une identité sobriété/confiance), bloc 'dernières publications/recherches' en pied de menu avec lien externe ↗, barre flottante persistante associant recherche et CTA unique ('Demander une démo'). Convient à un site cybersécurité post-quantique : sobriété, densité faible, lisibilité forte, aucune couleur d'accent distrayante."
}
```

## nav-open

```json
{
 "famille": "menu de navigation globale mega-menu (overlay plein écran)",
 "composition": "3 colonnes asymétriques (~1/3 - 1/3 - 1/3) sous une barre supérieure (logo à gauche, CTA 'Get Started' + icônes recherche et fermeture à droite). Colonne 1 : navigation principale en très grande taille. Colonne 2 : actualités en 2 sous-colonnes de cartes + bloc 'Latest Impact'. Colonne 3 : description offerings + quick links en liste verticale. Densité élevée mais respire grâce à l'espacement généreux et aux filets horizontaux fins séparant les zones.",
 "sections": [
  {
   "titre": "Barre supérieure",
   "role": "Identité + actions globales",
   "contenu": "Logo Palantir à gauche ; à droite bouton 'Get Started' (contour), icône recherche et icône croix de fermeture dans des boîtes carrées encadrées."
  },
  {
   "titre": "Navigation",
   "role": "Navigation principale",
   "contenu": "Items géants : Sovereign AI (avec sous-items indentés par chevrons ↳ : AIP, Foundry, Gotham, Ontology, Apollo), puis Offerings, Impact Studies, Documentation (couleur atténuée = état possiblement secondaire/désactivé), Newsroom, Palantir Explained (hors cadre visible)."
  },
  {
   "titre": "Latest News",
   "role": "Contenu en vedette éditorial",
   "contenu": "Deux cartes : source + date en sur-titre (THE TIMES, JUNE 9 2026 / CNBC, JULY 1, 2026), vignette 16:9, titre 2 lignes, résumé, lien souligné avec chevron ↳ ('Read Here', 'Watch Here'). Lien 'NEWSROOM ↳' en tête aligné à droite."
  },
  {
   "titre": "Latest Impact",
   "role": "Preuve sociale / études de cas",
   "contenu": "Sur-titre 'IMPACT STUDY // TAMPA GENERAL HOSPITAL' en monospace/caps, grande image d'hôpital, lien 'VIEW ALL IMPACT STUDIES ↳'."
  },
  {
   "titre": "Offerings",
   "role": "Pitch des plateformes",
   "contenu": "Paragraphe descriptif ('Our platforms are used throughout the public, private, and non-profit sectors...') + lien '↳ Learn more about AIP', header 'OFFERINGS / VIEW ALL OFFERINGS ↳'."
  },
  {
   "titre": "Quick Links",
   "role": "Accès secondaires",
   "contenu": "Liste verticale compacte : About Palantir, Blog, Investor Relations, Letters from the CEO, Privacy & Civil Liberties, Information Security, Cloud Partners, Palantir Learning, Customer Success Services, Palantir Apparel Store, Contact."
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#1a1f24 (estimation, fond sombre)",
   "#f5f5f2 (estimation, texte principal)",
   "#8a9199 (estimation, texte atténué / sur-titres)",
   "#2e353c (estimation, filets/bordures)",
   "#ffffff (estimation, fond des vignettes)"
  ],
  "fond": "gris-charbon très sombre légèrement bleuté (#1a1f24 estimation), quasi uniforme",
  "accent": "aucune couleur vive ; le blanc pur du texte et les filets servent d'accent ; accent fonctionnel via chevrons ↳",
  "remarque": "Palette monochrome quasi austère ; contraste élevé ; aucune couleur de marque criarde — cohérent avec un positionnement sérieux/institutionnel."
 },
 "typographie": {
  "style": "Sans-serif grotesque moderne de type Founders Grotesk/Neue Haas, italique sur certains sur-titres ('IMPACT STUDY //'), pseudo-monospace en caps espacées pour les labels (NAVIGATION, LATEST NEWS, QUICK LINKS)",
  "hierarchie": "Très forte : items de nav en ~40-48px clairs, titres de cartes ~20px, corps ~16px, labels ~11px en majuscules avec letter-spacing large. 4 niveaux lisibles.",
  "remarque": "Le chevron '↳' comme glyphe récurrent devant liens et sous-items crée un langage typographique signature."
 },
 "media": {
  "types": "Photographie éditoriale (bloc opératoire, plateau hôpital), vignette TV (CNBC), aucun pictogramme décoratif",
  "traitement": "Images en couleur, ratio 16:9 régulier, alignées sur la grille, sans arrondi visible ni overlay — traitement documentaire/journalistique plutôt que marketing."
 },
 "interactif": {
  "elements": "Boutons outline ('Get Started'), icônes dans boîtes encadrées (recherche, fermeture), liens soulignés avec chevron ↳, liens 'VIEW ALL' en caps soulignés, items de nav géants cliquables",
  "etats": "Hiérarchie suggérée par l'opacité : 'Documentation' plus grisé que 'Offerings'/'Impact Studies' (état inactif ou hover différé) ; liens principaux soulignés en permanence."
 },
 "distinctifs": [
  "Chevron '↳' comme motif signature des liens et sous-items",
  "Filets horizontaux fins structurant chaque colonne en 'header + contenu'",
  "Navigation principale en taille typographique géante, traitée comme titre éditorial",
  "Labels de section en petites caps espacées avec double slash '//' (esthétique technique/terminal)",
  "Mega-menu plein écran traité comme page éditoriale (news + études de cas intégrées à la nav)",
  "Absence totale de couleur d'accent — tout en niveaux de gris/blanc",
  "Dates et sources des médias affichées en sur-titre type citation journalistique"
 ],
 "adaptation_harch": "Transposable à un site cybersécurité post-quantique B2B : (1) mega-menu 3 colonnes mêlant nav principale géante + preuves (études de cas, actualités réglementaires NIST/post-quantique) + quick links ; (2) palette monochrome sombre austère avec une seule couleur d'accent réservée aux liens '↳' ; (3) labels techniques en caps espacées avec '//' (ex : 'PROTOCOL // ML-KEM') pour renforcer la crédibilité crypto/ingénierie ; (4) chevron '↳' comme langage de liens homogène ; (5) filets fins structurant les zones au lieu de cartes à fond ; (6) section 'Latest Impact' remplacée par preuves de conformité/certifications en vignettes documentaires ; (7) CTA unique sobre 'Get Started' outline en haut à droite, recherche toujours accessible."
}
```

## newsroom

```json
{
 "famille": "Page newsroom / hub média (communiqués de presse et mentions média)",
 "composition": "Structure verticale classique : bandeau d'annonce plein largeur en haut, header avec breadcrumb ('Palantir / Newsroom'), barre de navigation par catégories horizontale, hero éditorial asymétrique (titre géant à gauche ~60%, texte descriptif à droite ~35%), séparateur horizontal fin, puis grille à 2 colonnes égales de cartes de catégories (image + titre dessous). Densité faible, beaucoup d'espace blanc, alignements sur grille large avec marges généreuses.",
 "sections": [
  {
   "titre": "Bandeau d'annonce",
   "role": "Mise en avant prioritaire / notification",
   "contenu": "Barre sombre plein largeur : 'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné, bouton de fermeture (×) à droite"
  },
  {
   "titre": "Header / breadcrumb",
   "role": "Navigation principale et localisation",
   "contenu": "Logo Palantir à gauche, breadcrumb 'Palantir / Newsroom', bouton outline 'Get Started' à droite, icônes recherche et menu hamburger dans des carrés bordés"
  },
  {
   "titre": "Navigation par catégories",
   "role": "Filtre thématique du contenu",
   "contenu": "Liens horizontaux : Media Coverage, Press Releases, Blog, Letters from the CEO, Thought Leadership, Investor Relations News"
  },
  {
   "titre": "Hero éditorial",
   "role": "Titre de page et proposition de valeur",
   "contenu": "Mot 'Newsroom' en très grande taille à gauche ; à droite un paragraphe descriptif en grande taille : 'The latest news, press releases, blogs, and demos from Palantir'"
  },
  {
   "titre": "Grille de catégories",
   "role": "Accès aux flux de contenu",
   "contenu": "Deux grandes cartes côte à côte : 'Media Coverage' (visuel noir avec logo monogramme centré) et 'Press Releases' (photo d'une utilisatrice devant un dashboard logiciel sur laptop), titres de section en grande taille sous les images"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#FFFFFF (fond, estimé)",
   "#1A1A1A / #222222 (texte, bandeau sombre, estimé)",
   "#555555 / #6E6E6E (liens secondaires, gris moyen, estimé)",
   "#000000 (visuel Media Coverage, estimé)",
   "#2D5FA8 (accent dans la capture d'écran du dashboard, estimé)"
  ],
  "fond": "Blanc pur dominant (#FFFFFF estimé) avec bandeau supérieur noir (#1A1A1A estimé)",
  "accent": "Aucune couleur d'accent de marque visible : palette quasi monochrome noir/blanc/gris ; l'accent vient des images",
  "remarque": "Design radical de sobriété : la couleur est déléguée aux médias (photos, captures produit), l'UI reste strictement monochrome"
 },
 "typographie": {
  "style": "Sans-serif grotesque géométrique moderne, style Neo-grotesque (type Founders Grotesk / Neue Haas), graisse régulière à medium",
  "hierarchie": "Contraste extrême d'échelle : titre hero 'Newsroom' très dominant (~100px+), descriptions de hero grandes (~32px), titres de cartes médias (~36px), navigation et UI petites (~16px) ; graisses peu différenciées, la hiérarchie passe par la taille",
  "remarque": "Minuscule 'r' stylisé dans le logo 'Palantir' comme détail de identité typographique ; pas de graisse bold criarde"
 },
 "media": {
  "types": "Photographie éditoriale (personne au travail, contextualisée) et visuels abstraits de marque (logo monogramme sur fond noir plein)",
  "traitement": "Images pleine largeur de colonne, ratio paysage ~16:10, coins droits (aucun arrondi), pas d'ombre ni bordure ; le visuel de marque est utilisé comme placeholder systémique pour une catégorie"
 },
 "interactif": {
  "elements": "Liens de navigation texte, bouton 'Get Started' outline, icônes de recherche et menu dans des encadrés carrés, bouton de fermeture du bandeau, cartes de catégories cliquables (probable)",
  "etats": "États non observables sur capture statique ; liens soulignés pour le lien texte dans le bandeau ; boutons à bordure fine 1px sans remplissage"
 },
 "distinctifs": [
  "Monochromatisme radical (noir/blanc/gris) : identité forte par l'absence de couleur",
  "Titre hero en taille monumentale, composition éditoriale asymétrique (titre gauche / descriptif droit)",
  "Grille 2 colonnes très aérée, sans cardsMaterial : pas de bordures ni ombres, seulement image + titre",
  "Icônes fonctionnelles enfermées dans des carrés bordés 1px (langage 'blueprint' technique)",
  "Bandeau d'annonce plein largeur sombre en haut avec lien souligné",
  "Breadcrumb comme élément de navigation visible dans le header",
  "Visuel abstrait monogramme utilisé comme couverture de catégorie (cohérence de système)"
 ],
 "adaptation_harch": "Transposable pour un newsroom cybersécurité post-quantique : (1) palette monochrome (noir/blanc/gris + un seul accent bleu/fiolet réservé aux éléments techniques), renforçant la crédibilité B2B ; (2) hero asymétrique avec titre monumental ('Newsroom' ou 'Actualités') et descriptif à droite ; (3) barre de catégories texte (Communiqués, Mentions média, Recherche, Blog technique) plutôt que menus déroulants ; (4) grille 2 colonnes image+titre sans bordures ni ombres, coins droits ; (5) visuels de marque abstraits (motif cryptographique/schéma quantique sur fond noir) comme couvertures de catégories sans visuels disponibles ; (6) bandeau d'annonce sombre pour alertes critiques (ex: communiqué majeur, vulnérabilité) ; (7) icônes recherche/menu en encadrés 1px pour le langage 'blueprint' technique ; (8) forte densité d'espace blanc pour l'aération malgré un contenu dense."
}
```

## offerings-defense

```json
{
 "famille": "page d'offre / landing produit sectorielle (Defense) — section hero",
 "composition": "pleine largeur, une seule colonne, très faible densité ; bandeau annonce en haut, header navigable, puis hero centré verticalement (logo lockup) avec titre monumental aligné à gauche en bas de viewport",
 "sections": [
  {
   "titre": "Bandeau annonce",
   "role": "notice éditoriale / thought leadership",
   "contenu": "'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné, bouton de fermeture × à droite"
  },
  {
   "titre": "Header / navigation",
   "role": "navigation principale + conversion",
   "contenu": "logo Palantir à gauche ; à droite bouton 'Get Started' + icônes recherche et menu burger ; menu horizontal : Palantir Gotham, Defense Solutions ⌄, Discover by Service ⌄, Start Building ⌄, Join Now"
  },
  {
   "titre": "Hero brand lockup",
   "role": "identification de l'offre co-brandée",
   "contenu": "symbole Palantir | wordmark 'Palantir ⤿Defens' centré sur fond sombre"
  },
  {
   "titre": "Titre hero",
   "role": "accroche / promesse",
   "contenu": "'The Software Advantage' en très grande taille, aligné à gauche, coupé en bas de l'écran (effet de continuité)"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#1a1d1f (est.)",
   "#ffffff (est.)",
   "#e8e8e8 (est.)",
   "#000000 (est.)"
  ],
  "fond": "gris anthracite très sombre quasi uniforme (#1a1d1f est.)",
  "accent": "aucun accent chromatique — monochrome noir/blanc",
  "remarque": "palette strictement achromatique ; le contraste vient du blanc sur noir, pas de la couleur"
 },
 "typographie": {
  "style": "sans-serif géométrique/humaniste moderne, graisse régulière",
  "hierarchie": "extrême : titre hero ~120-160px vs nav ~16px ; peu de niveaux mais fort écart d'échelle",
  "remarque": "titre en graisse light/regular malgré sa taille, caractère éditorial plutôt que marketing"
 },
 "media": {
  "types": "logo vectoriel, pictogrammes d'icônes (loupe, burger, chevrons)",
  "traitement": "tout en blanc monochrome, aucun visuel photographique visible dans ce viewport"
 },
 "interactif": {
  "elements": "liens texte, 3 menus déroulants (chevrons), bouton outline 'Get Started', icônes recherche/menu, bouton fermeture du bandeau",
  "etats": "bouton 'Get Started' en style outline (bordure fine, fond transparent) suggérant hover inversé ; lien souligné dans le bandeau"
 },
 "distinctifs": [
  "monochromatisme radical noir/blanc",
  "typographie monumentale coupée par le bas du viewport (continuité suggérée)",
  "hero minimaliste sans image ni CTA multiples",
  "co-branding 'Palantir | Defens' avec séparateur vertical et symbole flèche",
  "espace négatif dominant, densité très faible",
  "bandeau annonce détachable avec ×"
 ],
 "adaptation_harch": "Transposable : fond anthracite monochrome pour asseoir la crédibilité technique post-quantique ; hero typographique géant (ex. 'L'avantage post-quantique') coupé par le viewport ; lockup logo | produit (Harch | PQ-Suite) ; menus déroulants par solution/service ; bouton outline unique 'Demander une démo' ; bandeau éditorial (rapport/thèse technique) avec fermeture ; sobriété achromatique avec un seul accent à réserver aux données/CTA critiques."
}
```

## offerings-hub

```json
{
 "famille": "page index / hub d'offres produits (offres par industrie et cas d'usage)",
 "composition": "Structure asymétrique à deux zones : en-tête éditorial avec très grand titre 'Offerings' à gauche et paragraphe d'introduction en colonne alignée à droite (~tiers droit). En dessous, liste verticale d'offres en lignes pleine largeur séparées par de fines règles horizontales. Chaque ligne suit une grille 3 colonnes : titre de l'offre à gauche (~40%), description courte au centre (~30%), lien 'Learn More' + flèche à droite (~25%). Densité faible, beaucoup d'espace négatif, rythme éditorial plutôt que grille de cartes.",
 "sections": [
  {
   "titre": "Bandeau d'annonce",
   "role": "notification éditoriale temporaire",
   "contenu": "'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné et bouton de fermeture (×) à droite"
  },
  {
   "titre": "Navigation principale",
   "role": "identité et actions globales",
   "contenu": "Logo Palantir à gauche ; à droite bouton 'Get Started' encadré, icône recherche et icône menu (hamburger)"
  },
  {
   "titre": "En-tête de page",
   "role": "titre + proposition de valeur",
   "contenu": "Très grand titre 'Offerings' à gauche ; paragraphe descriptif (plateformes pour secteurs public, privé et non-profit) en grande taille aligné en haut à droite"
  },
  {
   "titre": "Liste des offres (industrie)",
   "role": "index navigable des offres par secteur / cas d'usage",
   "contenu": "Lignes répétées : '↳ Anti-Money Laundering' + description ('Transaction monitoring and threat intelligence to combat financial crime.') + 'Learn More →' ; ligne suivante visible ('Operationalize your customer data for an insights-driven bank of the future.') — pattern industrie defense, financial services, energy… attendu sous forme de lignes similaires"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#1A1C1E (estimation, fond principal très sombre)",
   "#FFFFFF (estimation, texte principal)",
   "#B0B4B8 (estimation, texte secondaire / liens Learn More)",
   "#F2F2F2 (estimation, règles horizontales)"
  ],
  "fond": "noir charbon légèrement désaturé (#1A1C1E estimé)",
  "accent": "pas de couleur d'accent chromatique ; contraste blanc/noir seul, accent fonctionnel via soulignés et flèches",
  "remarque": "monochrome strict, sobriété extrême, aucune couleur de marque visible"
 },
 "typographie": {
  "style": "sans-serif grotesque moderne (proche Founders Grotesk / Neue Haas), terminaisons légèrement arrondies",
  "hierarchie": "contrastée par la taille : titre h1 très display (~90px), intro en grande taille (~32px), titres d'offres moyens (~32px), descriptions et liens en petit (~16-18px) ; graisse régulière, peu de variations de weight",
  "remarque": "le préfixe '↳' (flèche coudée) devant les titres d'offres crée un système typographique distinctif de liste"
 },
 "media": {
  "types": "aucune image visible ; uniquement texte, icônes (loupe, hamburger, ×, flèches →) et règles horizontales",
  "traitement": "iconographie minimale en trait fin monochrome, alignée aux lignes de texte"
 },
 "interactif": {
  "elements": "liens 'Learn More' avec flèche, lien souligné dans le bandeau, bouton 'Get Started' outline, icônes recherche/menu, fermeture du bandeau",
  "etats": "états non observables sur capture statique ; les liens grisés et soulignés suggèrent hover avec soulignement ou déplacement de flèche probable"
 },
 "distinctifs": [
  "pattern de liste éditoriale en lignes pleine largeur avec règles fines, au lieu de cartes",
  "préfixe '↳' systématique devant chaque offre",
  "titre display géant à gauche + texte d'intro déporté en haut à droite (asymétrie maîtrisée)",
  "monochrome total, zéro couleur d'accent",
  "lien 'Learn More' systématiquement accompagné d'une flèche → alignée à droite de la ligne",
  "grille de ligne cohérente : titre / description / action sur trois colonnes fixes"
 ],
 "adaptation_harch": "Transposable directement : index des offres Harch (post-quantique par industrie : defense, finance, énergie, télécoms) en lignes pleine largeur à règles fines plutôt qu'en cartes, avec grille fixe titre / description d'une phrase / 'En savoir plus →'. Adopter le fond sombre monochrome avec un seul accent discret pour signaler la cryptographie quantique, la typographie grotesque à hiérarchie par la taille, le préfixe distinctif en tête de chaque offre (variante du '↳', ex. glyph de clé ou qubit), et l'asymétrie du header (titre display géant + pitch déporté à droite). Ce pattern dense en blanc, sobre et éditorial convient à un positionnement technique B2B haut de gamme en cybersécurité."
}
```

## platforms-hub

```json
{
 "famille": "hub / index de plateformes (page catalogue produit)",
 "composition": "grille asymétrique à deux colonnes : titre géant à gauche (~40%), texte descriptif à droite (~30%, aligné à droite du bloc) ; ensuite liste verticale de sections produit séparées par des filets horizontaux fins pleine largeur, chaque entrée = visuel à gauche (~40%) et texte + lien à droite ; densité faible, whitespace généreux, alignements sur marges larges",
 "sections": [
  {
   "titre": "Bandeau annonce (top bar)",
   "role": "annonce éditoriale / actualité",
   "contenu": "barre noire pleine largeur : 'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné, bouton fermeture (×) à droite"
  },
  {
   "titre": "Header",
   "role": "navigation et accès",
   "contenu": "logo Palantir à gauche ; à droite bouton outline 'Get Started', icône recherche et icône menu dans des boutons carrés bordés"
  },
  {
   "titre": "Hero éditorial",
   "role": "introduction de la page",
   "contenu": "mot 'Platforms' en très grande taille côté gauche, descriptif de mission en 5 lignes à droite, sans CTA"
  },
  {
   "titre": "Entrée plateforme AIP",
   "role": "carte produit de la liste",
   "contenu": "visuel sombre (carte électronique 3D) avec logo 'AIP' superposé à gauche ; à droite : titre 'Activate and Control AI on Your Private Network', paragraphe court, lien 'Explore AIP →' avec souligné full-width"
  },
  {
   "titre": "Séparateurs de sections",
   "role": "rythme visuel",
   "contenu": "filets horizontaux fins délimitant chaque entrée de plateforme (AIP, Foundry, Gotham, Ontology, Apollo attendues en suite)"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#FFFFFF (estimation, fond principal)",
   "#111111 (estimation, texte et barre annonce)",
   "#555555 (estimation, texte secondaire)",
   "#2A2A2A (estimation, visuels sombres)",
   "#B0B0B0 (estimation, bloc gris en bas de page)"
  ],
  "fond": "blanc pur, contrasté par la barre noire supérieure et les visuels sombres des produits",
  "accent": "aucune couleur d'accent chromatique visible : monochrome noir/blanc/gris, le 'accent' est typographique et via filets noirs",
  "remarque": "esthétique strictement achromatique et éditoriale ; les visuels produits foncés servent d'ancres de contraste"
 },
 "typographie": {
  "style": "sans-serif grotesque moderne (type Neue Haas / Helvetica Now), graisses regular et medium, peu de graisse heavy",
  "hierarchie": "échelle extrême : titre hero ~100px+ pour 'Platforms', titres de section ~36-40px, corps ~16px gris, liens avec souligné pleine largeur",
  "remarque": "le contraste de taille est le principal outil hiérarchique ; interlignage aéré sur le hero"
 },
 "media": {
  "types": "rendus 3D monochromes (carte électronique), logos produit en blanc superposés sur les visuels",
  "traitement": "images sombres, textures industrielles/techniques, teintées gris-noir pour rester cohérentes avec la palette monochrome ; ratio paysage ~2:1"
 },
 "interactif": {
  "elements": "liens 'Explore X' avec flèche → et souligné, bouton 'Get Started' outline, boutons icônes (recherche, menu), lien bandeau souligné, bouton fermeture ×",
  "etats": "non observables dans la capture ; soulignés permanents suggérant un état hover ou une convention de lien éditorial"
 },
 "distinctifs": [
  "titre hero monolithique quasi typographique-only, aucun visuel dans le hero",
  "liste verticale de plateformes rythmée par des filets fins, style éditorial/journal",
  "monochromie totale (noir/blanc/gris), zéro accent coloré",
  "alignement asymétrique hero : titre massif à gauche vs texte narration à droite",
  "liens avec souligné pleine largeur sous le label + flèche, signature Palantir",
  "visuels produits traités en monochrome sombre pour unifier des univers différents",
  "bandeau annonce noir détachable avec ×"
 ],
 "adaptation_harch": "transposable directement : hub des solutions HARCH en liste éditoriale à filets fins plutôt qu'en grille de cartes ; hero typographique massif ('Post-Quantum Security' par ex.) avec narration à droite ; palette monochrome + une seule couleur d'accent froide (cyan/violet quantique) utilisée avec parcimonie sur les liens et filets ; visuels techniques (puces quantiques, topologies réseau) rendus en monochrome sombre avec logo produit superposé ; liens 'Explore →' avec souligné pleine largeur ; bandeau noir d'annonce (rapport, CVE, certification) ; ton descriptif sobre axé contrôle et souveraineté, adapté à l'achat B2B cybersécurité"
}
```

## privacy-security

```json
{
 "famille": "Page trust / politique de confidentialité (legal & confidence)",
 "composition": "Colonne unique pleine largeur, très aérée, densité minimale. Hero typographique massif aligné à gauche, puis grande zone blanche intentionnelle, puis liste accordéon séparée par des filets horizontaux fins sur toute la largeur.",
 "sections": [
  {
   "titre": "Bandeau d'annonce",
   "role": "Communication corporate / aggiornamento",
   "contenu": "Barre noir pleine largeur en haut : 'Read CEO Alex Karp's Letter to Shareholders' (lien souligné) + croix de fermeture à droite."
  },
  {
   "titre": "Navigation",
   "role": "Header minimal",
   "contenu": "Logo Palantir à gauche ; à droite bouton 'Get Started' (contour), icône recherche et icône menu (burger) dans des cases bordées séparées."
  },
  {
   "titre": "Hero titre",
   "role": "Identification du document",
   "contenu": "Titre géant sur deux lignes 'Palantir's Privacy Statement' en très grosse taille, aligné à gauche."
  },
  {
   "titre": "Métadonnée de version",
   "role": "Fraîcheur / confiance",
   "contenu": "Mention italique 'Last updated July 2026' décalée (indentation) au centre de l'espace blanc, isolée volontairement."
  },
  {
   "titre": "Accordéons de contenu légal",
   "role": "Divulgation progressive du texte de la politique",
   "contenu": "Questions comme titres : 'Who is Palantir?', 'Why should you read this Statement and what does it cover?', chaque ligne bordée en haut/bas avec icône '+' à droite pour déplier."
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#0d0d0d (est.)",
   "#ffffff (est.)",
   "#1a1a1a (est.)",
   "#666666 (est.)"
  ],
  "fond": "Blanc pur #ffffff (est.)",
  "accent": "Aucun accent chromatique ; le noir fait office d'accent unique",
  "remarque": "Palette strictement monochrome noir/blanc — le contraste extrême porté par le bandeau noir et le titre géant remplace toute couleur."
 },
 "typographie": {
  "style": "Sans-serif grotesque moderniste (est. Inter/Neue Haas), graisse médium, interlettrage légèrement serré",
  "hierarchie": "Écart extrême : titre hero ~90px vs titres d'accordéon ~32px vs méta italique ~14px ; peu de niveaux mais des sauts d'échelle très marqués",
  "remarque": "L'italique est réservé à la métadonnée de date — usage sémantique et non décoratif."
 },
 "media": {
  "types": "Aucun média visuel : zéro image, illustration ou icône décorative",
  "traitement": "La typographie EST le média ; seuls des pictogrammes fonctionnels (recherche, burger, +, croix) apparaissent, en trait fin monochrome."
 },
 "interactif": {
  "elements": "Accordéons avec icône '+', boutons header (Get Started, recherche, menu), lien souligné dans le bandeau, fermeture du bandeau",
  "etats": "États repos uniquement visibles ; '+' suggère expansion ; le lien souligné signale l'état cliquable sans hover visible."
 },
 "distinctifs": [
  "Titre hero monumental quasi éditorial (échelle magazine)",
  "Grand vide blanc volontaire entre titre et contenu comme respiration de prestige",
  "Accordéons pleine largeur à filets fins 1px au lieu de cartes/boîtes",
  "Monochromatisme total, zéro couleur d'accent",
  "Bandeau d'annonce noir contrasté en position 0",
  "Date 'last updated' isolée comme élément de design à part entière",
  "Style 'legal as brand' : le document officiel traité comme page marketing"
 ],
 "adaptation_harch": "Reproduire la confiance par le vide et la typographie : hero titre géant monochrome 'Privacy & Security' ou 'Post-Quantum Trust', date de dernière mise à jour des audits/certifications isolée comme signature, sections dépliables pleine largeur à filets fins (politique, conformité, cryptographie, divulgation de vulnérabilités) plutôt que cartes. Bandeau noir d'annonce pour whitepaper ou avis de sécurité. Éviter tout accent coloré : chez Harch, le monochrome + une seule couleur d'accent discrète (ex. quantum teal) sur les éléments interactifs suffirait à instaurer l'autorité technique et la crédibilité réglementaire attendues en B2B cybersécurité."
}
```

## sovereign

```json
{
 "famille": "Page campagne marketing (landing thématique / entrée de menu top-level)",
 "composition": "Plein écran vertical : bandeau annonce noir en haut, barre de navigation flottante translucide superposée, hero dominé par une grande illustration 3D isométrique centrée occupant ~70% de la hauteur, puis section titre sur fond sombre en bas. Densité faible, asymétrie centrée autour de l'objet 3D, typographie très large en pied de hero.",
 "sections": [
  {
   "titre": "Bandeau annonce",
   "role": "Notification / CTA éditorial",
   "contenu": "« Read CEO Alex Karp's Letter to Shareholders » avec lien souligné et bouton de fermeture (×)"
  },
  {
   "titre": "Barre de navigation",
   "role": "Navigation principale",
   "contenu": "Logo Palantir à gauche, bouton « Get Started » encadré, icônes recherche et menu hamburger à droite ; fond semi-transparent sur l'illustration"
  },
  {
   "titre": "Hero visuel",
   "role": "Accroche narrative par l'image",
   "contenu": "Tour/dalle isométrique 3D à étages avec halo violet, texte en perspective sur les faces « PROTECT YOUR » / « SOVEREIGNTY », réseau de lignes de circuit et nœuds lumineux diffusés sur fond noir"
  },
  {
   "titre": "Bloc titre",
   "role": "Titre de campagne et sous-titre",
   "contenu": "« Sovereign AI » en très grand corps blanc, sous-titre « Own The Intelligence Your... » en gris clair, coupé au fold (suggère un défilement)"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#0A0A0C (estimé)",
   "#141416 (estimé)",
   "#8B7FD4 (estimé)",
   "#6B5FC0 (estimé)",
   "#E8E8EA (estimé)",
   "#9A9AA0 (estimé)",
   "#3A2F6B (estimé)"
  ],
  "fond": "Noir quasi pur avec léger vignettage",
  "accent": "Violet/lavender lumineux (halo, arêtes 3D, texte en perspective)",
  "remarque": "Palette bicolor stricte noir + violet, le blanc réservé au texte ; le violet joue à la fois rôle d'accent lumineux et de teinte de marque"
 },
 "typographie": {
  "style": "Sans-serif géométrique/neutre moderne",
  "hierarchie": "Titre h1 extra-larges (~120px+) avec sous-titre gris nettement plus petit ; micro-texte capitalisé en perspective sur le visuel 3D",
  "remarque": "Contraste d'échelle extrême : le titre occupe presque toute la largeur, très peu de niveaux intermédiaires visibles"
 },
 "media": {
  "types": "Illustration 3D isométrique rendue (scène hero), lignes vectorielles de circuit en arrière-plan",
  "traitement": "Rendu sombre cinématographique, éclairage émissif violet, texte intégré en projection 3D sur les faces de l'objet, effet de glow et de profondeur de champ"
 },
 "interactif": {
  "elements": "Lien texte souligné, bouton de fermeture, bouton « Get Started » outline, icônes recherche et hamburger",
  "etats": "Non observables dans la capture (états hover/focus non visibles)"
 },
 "distinctifs": [
  "Texte du slogan intégré en 3D dans l'illustration plutôt qu'en HTML",
  "Navigation flottante translucide par-dessus le visuel",
  "Bandeau annonce démissible en tête",
  "Immersif full-bleed : aucun contenu cartésian classique au fold",
  "Motif de « circuit board » comme texture d'arrière-plan cohérente avec le thème",
  "Glow violet central servant de point focal unique"
 ],
 "adaptation_harch": "Transposable : hero immersif sombre avec scène 3D/cryptographique centrale où le slogan est gravé dans l'objet 3D ; palette noir + accent unique (remplacer le violet par un accent post-quantique type cyan/électrique) ; titre h1 extra-large en pied de hero ; grille de circuit/brain de clés en texture de fond ; barre de nav flottante translucide ; bandeau annonce pour communiqués (rapports de recherche, certifications). La faible densité et le focal unique conviennent à un positionnement technique premium B2B cybersécurité."
}
```

## usecase-aip

```json
{
 "famille": "page use-case / solution produit B2B (landing de cas d'usage)",
 "composition": "mise en page asymétrique sur une grande colonne de gauche (~50%) pour le texte, capture produit grande à droite ; énorme titre pleine largeur en haut, densité faible à moyenne, beaucoup d'espace blanc, bandeau noir en tête pleine largeur",
 "sections": [
  {
   "titre": "Bandeau annonce",
   "role": "annonce corporate / callout",
   "contenu": "'Read CEO Alex Karp's Letter to Shareholders' avec lien souligné et croix de fermeture"
  },
  {
   "titre": "Header",
   "role": "navigation et conversion",
   "contenu": "logo Palantir à gauche, à droite bouton 'Get Started' encadré, icône recherche et menu hamburger dans des boîtes carrées séparées"
  },
  {
   "titre": "Héros typographique",
   "role": "titre de la page",
   "contenu": "titre géant 'AIP for Asset Maintenance Scheduling' sur deux lignes, sans image, poids normal"
  },
  {
   "titre": "Introduction",
   "role": "résumé de valeur",
   "contenu": "grand paragraphe de synthèse en corps important (lead) expliquant le bénéfice métier"
  },
  {
   "titre": "Description + capture produit",
   "role": "démonstration du cas d'usage",
   "contenu": "colonne texte : paragraphe détaillé (client Jacobs, planificateurs, ordres de travail) puis liste 'Key Features' avec puces flèche (↳) et termes en gras ; colonne droite : capture d'interface de scheduling avec planning Gantt"
  }
 ],
 "couleurs": {
  "palette_observable": [
   "#111111 (estimé)",
   "#FFFFFF (estimé)",
   "#2563EB (estimé, bleu UI produit)",
   "#F59E0B (estimé, orange UI produit)",
   "#16A34A (estimé, vert statut)"
  ],
  "fond": "blanc pur dominante, bandeau noir en tête",
  "accent": "quasi aucun accent dans le chrome de la page ; la couleur vient exclusivement de la capture produit (bleus, orange, vert)",
  "remarque": "palette volontairement monochrome côté marketing, la colorisation est déléguée aux captures d'application"
 },
 "typographie": {
  "style": "sans-serif neo-grotesque (type Inter/Helvetica), graisse regular voire light pour le titre géant",
  "hierarchie": "contrastée : titre énorme (~90px) > lead (~28px) > corps (~15px) ; hiérarchie interne par gras (termes clés) et puces ↳",
  "remarque": "le titre n'est pas en bold : le contraste vient de la taille, pas de la graisse — signature typique du style éditorial minimal"
 },
 "media": {
  "types": "capture d'écran produit haute résolution (interface de scheduling Gantt), aucun visuel stock ou illustration",
  "traitement": "capture posée à plat sans ombre marquée ni cadre décoratif, fidèle à l'UI réelle (barres bleues/orange, timeline)"
 },
 "interactif": {
  "elements": "lien textuel souligné, bouton 'Get Started', icônes recherche et menu, croix de fermeture du bandeau",
  "etats": "états non observables sur capture statique ; le bouton principal est un outline (non rempli)"
 },
 "distinctifs": [
  "titre géant en graisse regular occupant toute la largeur",
  "design quasi monochrome où seule la capture produit porte la couleur",
  "puces '↳' comme marqueur de liste de fonctionnalités",
  "boutons CTA en outline plutôt que remplis",
  "boute à deux colonnes asymétriques texte/capture",
  "bandeau noir d'annonce corporate en tête"
 ],
 "adaptation_harch": "transposable : titre H1 très grand en graisse light pleine largeur, palette noir/blanc avec couleur réservée aux captures de l'interface Harch (dashboards post-quantique), captures produit réelles sans traitement décoratif, lead descriptif en gros corps, liste de fonctionnalités avec marqueurs ↳ et termes en gras, CTA outline sobre, bandeau noir d'annonce (rapport, threat intel) en tête — évoque rigueur, sérieux et confiance technique adaptés à la cybersécurité"
}
```

