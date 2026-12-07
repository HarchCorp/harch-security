## A) CATALOGUE D'ANOMALIES

**Hiérarchie & Typographie**
- **BLOQUANT** : Incohérence de taille H1 (89,28 px sur 22 pages vs 103,68/48,96/74,88 px ailleurs) – preuve : métriques DOM – pages : toutes pages
- **MAJEUR** : Hiérarchie H1→H3 avec 4 sauts incohérents – preuve : métriques DOM – pages : toutes pages
- **MAJEUR** : H1 plus léger (600) que H2 (700) – preuve : métriques DOM – pages : 48 pages H1, 46 pages H2
- **MAJEUR** : 4 tailles différentes pour H3 (18,4/16/17/20 px) – preuve : métriques DOM – pages : toutes pages
- **MINEUR** : Profondeur max H3 ×40, H4 ×4 – preuve : métriques DOM – pages : toutes pages

**Navigation & Structure**
- **BLOQUANT** : Page /en/services (et /fr/services) orpheline (aucun lien de nav ne pointe vers elle) – preuve : analyse VLM – pages : en-services-dark, fr-services-dark
- **MAJEUR** : Mega-menu PQC avec 16 liens de profondeur – preuve : analyse VLM – pages : en-products-dark, fr-products-dark
- **MAJEUR** : Double email "amine@harchcorp.com" identique pour General et Security incident – preuve : analyse VLM – pages : en-contact-mobile-dark
- **MINEUR** : Footer très déséquilibré (colonnes NAVIGATE très longues vs LOCATIONS quasi vides) – preuve : analyse VLM – pages : en-services-dark, fr-services-dark

**Contrôles & CTA**
- **BLOQUANT** : 3 libellés FR différents pour "Contact us" (Nous contacter 44, Contactez-nous 25, autre) – preuve : métriques DOM – pages : toutes pages FR
- **MAJEUR** : Bouton submit de formulaire introuvable par texte (icône ?) – preuve : analyse VLM – pages : en-contact-dark, fr-contact-dark
- **MAJEUR** : 4 CTA "Contact us" concurrents sans hiérarchie – preuve : analyse VLM – pages : en-contact-dark, fr-contact-dark
- **MAJEUR** : Badge "Copied" flottant sans contexte visible – preuve : analyse VLM – pages : toutes pages contact
- **MINEUR** : Champ sans label dans formulaire – preuve : analyse VLM – pages : en-contact-dark

**Accessibilité & Contraste**
- **BLOQUANT** : 22/22 images sans alt – preuve : métriques DOM – pages : toutes pages
- **MAJEUR** : Labels de formulaire micro-majuscules mono trop petits et à faible contraste – preuve : analyse VLM – pages : toutes pages contact
- **MAJEUR** : Corps p = 12 px sur 27 pages (trop petit) – preuve : métriques DOM – pages : 27 pages
- **MINEUR** : Texte d'aide en gris trop faible – preuve : analyse VLM – pages : en-pqc-scan-dark, fr-pqc-scan-dark

**Thème & Identité**
- **BLOQUANT** : Incohérence thème (promis sombre par défaut mais pages claires) – preuve : analyse VLM – pages : en-contact-light, en-index-mobile-light, etc.
- **MAJEUR** : Dégradés flous génériques dans le hero – preuve : analyse VLM – pages : en-index-dark, fr-index-dark
- **MINEUR** : Zone vide sous hero (grandes zones sans contenu utile) – preuve : analyse VLM – pages : en-index-dark, en-pqc-scan-dark

**B) DIAGNOSTIC DE DIRECTION**

Le site Harch Security présente un design "propre mais moyen" (note 5,9/10) car il manque de clarté dans la hiérarchie visuelle et d'intention artistique forte. Les points forts existants (identité sombre, sérieux technique, accent jaune) sont écrasés par une exécution inégale : tailles de titres incohérentes, contrastes insuffisants, et surtout une tendance au "AI-generic design" (gradients génériques, cartes arrondies uniformes, animations sans substance) qui dilue la proposition de valeur unique d'une société de cryptographie post-quantique. Le site souffre d'une surcharge de CTA concurrents et d'une densité inégale, créant une expérience utilisateur frustrante où la confiance et l'expertise technique attendues ne se traduisent pas visuellement. Le principal risque est de devenir un site "cyber" parmi d'autres, perdant son différenciant post-quantique dans une esthétique standardisée.

**C) HYPOTHÈSES DE DIRECTION ARTISTIQUE**

**Axe 1 : Rigueur Mathématique**
- **Intention** : Traduire visuellement la précision et la complexité des algorithmes post-quantiques
- **Traduction visuelle** : Grilles géométriques strictes, lignes directrices visibles, espacements calculés selon le nombre d'or, typographie avec empatseries précises
- **Ce qu'il évite** : Courbes organiques, aléas visuels, compositions asymétriques non justifiées

**Axe 2 : Hiérarchie Sémantique**
- **Intention** : Créer une lecture naturelle où la structure de l'information reflète l'importance cryptographique
- **Traduction visuelle** : Sauts de taille typographiques significatifs (H1: 96px, H2: 48px, H3: 24px), poids de graisse marqué (H1: 700, H2: 600), espacements proportionnels
- **Ce qu'il évite** : Uniformité des tailles, textes de même poids hiérarchique, micro-interactions superflues

**Axe 3 : Texture Cryptographique**
- **Intention** : Suggéter visuellement les concepts de chiffrement et de sécurité par des motifs subtils
- **Traduction visuelle** : Arrière-plans avec motifs de QR codes stylisés, dégradés basés sur des séries de nombres premiers, textures de papier recyclé pour les sections "white paper"
- **Ce qu'il évite** : Gradients plats, fonds unis sans relief, motifs génériques (triangles, cercles)

**D) PLAN 69-70+**

**Vague 69 : Refonte du Shell (Priorité Critique)**
- **Pages concernées** : Header, footer, navigation principale
- **Actions** : Unifier la typographie (H1: 96px ×700, H2: 48px ×600), hiérarchiser les CTA (1 primaire jaune, secondaires outline), corriger le toggle de thème (dark par défaut)
- **Critères de validation** : WCAG AA respecté, temps d'identification du CTA primaire < 3s, réduction des CTA concurrents de 80%

**Vague 70 : Pages Clés (Pages d'accueil & Contact)**
- **Pages concernées** : /en/index, /fr/index, /en/contact, /fr/contact
- **Actions** : Redéfinir l'hero (supprimer dégradés flous, ajouter valeur immédiate), corriger formulaire (labels contrastés, submit visible), résoudre orphelin /services
- **Critères de validation** : Taux de conversion contact +15%, temps de complétion formulaire < 90s, 0 page orpheline détectée

**Vague 71 : Contenu Technique (Pages Produits & Solutions)**
- **Pages concernées** : /en/products, /fr/products, /en/solutions, /fr/solutions
- **Actions** : Implémenter grille mathématique, différencier hiérarchiquement les cartes, ajouter textures cryptographiques subtilement
- **Critères de validation** : Taux d'engagement pages +20%, temps de lecture moyen +30%, 0 carte illisible (contraste ≥ 4.5:1)

**Vague 72+ : Optimisation & Finalisation**
- **Pages concernées** : Pricing, Method, Services, Blog
- **Actions** : Appliquer direction artistique uniforme, corriger tous contrastes, optimiser parcours mobile
- **Critères de validation** : Score Lighthouse > 90, note VLM > 8/10, 0 anomalie critique détectée