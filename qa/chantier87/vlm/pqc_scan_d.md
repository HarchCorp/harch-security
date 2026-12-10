```json
{
  "score": 3,
  "verdict": "fail",
  "defauts": [
    {
      "id": "D1",
      "gravite": "bloquant",
      "quoi": "Aucun champ de saisie de hostname ni bouton de scan visible sur toute la page, alors que le hero annonce 'FREE SCAN — NO SIGNUP' et le titre 'Post-Quantum TLS Scan'. L'action première de l'outil est introuvable.",
      "ou": "Hero / haut de page"
    },
    {
      "id": "D2",
      "gravite": "majeur",
      "quoi": "Espace vide considérable (~600px) sous le texte du hero avant 'Learn more', aucune valeur ajoutée ni formulaire dans ce vide, ce qui aggrave l'absence d'input.",
      "ou": "Hero, entre le paragraphe et le lien 'Learn more'"
    },
    {
      "id": "D3",
      "gravite": "majeur",
      "quoi": "Bouton 'Get started' du header en contraste inversé (carte blanche flottante) qui détourne l'attention de la conversion primaire vers une action commerciale générique plutôt que le scan.",
      "ou": "Header, à droite"
    },
    {
      "id": "D4",
      "gravite": "majeur",
      "quoi": "Deux modules d'upsell ('assessment offer', 'How this scanner works') placés avant la FAQ, mais aucun module d'action de scan ; la conversion vers l'outil passe par des liens descriptifs, pas par l'outil lui-même.",
      "ou": "Section sous 'What this scan is — and is not'"
    },
    {
      "id": "D5",
      "gravite": "mineur",
      "quoi": "Long paragraphe technique dense (NIST IR 8547) non structuré en liste ou visuel, réduisant la lisibilité de la proposition de valeur.",
      "ou": "Sous le hero, colonne centrale"
    },
    {
      "id": "D6",
      "gravite": "mineur",
      "quoi": "Indicateur de langue 'FR' avec contenu 100% anglais — incohérence de localisation.",
      "ou": "Header"
    },
    {
      "id": "D7",
      "gravite": "mineur",
      "quoi": "Lien 'Learn more' minuscule et discret, seule affordance du hero, quasi invisible sur fond sombre.",
      "ou": "Bas du hero, à gauche"
    }
  ],
  "points_forts": [
    "Crédibilité technique forte : références précises (NIST IR 8547, dates finales 2030/2035), périmètre du scan explicité honnêtement ('is — and is not'), politique de non-rétention des résultats",
    "Cadrage éthique et légal explicite (pas de probing, pas de stress test) — différenciant pour une audience sécurité",
    "FAQ pertinente et symétrique couvrant les objections clés (sûreté du scan, stockage, interprétation 'quantum-vulnerable')",
    "Composition générale cohérente : numérotation des sections, rythme typographique maîtrisé, hiérarchie claire",
    "Section contact finale bien traitée (fond beige contrasté, message de discrétion adapté à l'audience sécurité)",
    "Footer très complet avec standards (NIST CSF 2.0, ISO 27001, ANSSI PSSI, GDPR) renforçant la crédibilité"
  ],
  "interactivite_visible": "Menu header avec dropdowns (Post-Quantum, Products, Solutions, Services, Resources), bouton 'Get started', toggle langue FR, lien 'Learn more', bouton 'See the assessment offer', bouton 'How this scanner works', 5 items FAQ avec icônes + (accordéons), bouton 'Contact us', liens du footer"
}
```