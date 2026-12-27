# Chantier 169 — la couche schema que les pages méritaient

L'audit SEO de la semaine : les fondations étaient solides (sitemap complet,
robots nommant les crawlers des moteurs de réponse, Organization + WebSite à
la racine, Article sur chaque essai, llms.txt) — mais trois objets manquaient
à l'appel : les FAQ des articles n'existaient pour aucune machine, les pages
imbriquées n'avaient pas de fil d'Ariane, et la plateforme n'était pas un
produit lisible.

## Ce qui a été fait

- **`lib/seo.ts`** — le module des données structurées, une seule source de
  vérité : `inlineToPlain` (le markdown inline — **gras**, `code`, liens —
  est dépouillé, jamais collé), `faqJsonLd`, `breadcrumbJsonLd`,
  `softwareAppJsonLd`.
- **FAQPage sur les articles** — writing et guides rendent leurs Q/R en
  `<details>` visibles depuis des mois ; elles sont maintenant
  machine-lisibles, seulement quand l'article en porte (le chantier 126
  avait câblé le FaqBlock des pages marketing ; les lecteurs d'articles,
  eux, étaient restés muets).
- **BreadcrumbList sur les neuf pages imbriquées** — Platform > Black-box /
  White-box / Code review / Cloud / Agents, Solutions > Startups / Security
  teams / Engineering teams / Enterprise.
- **SoftwareApplication sur /platform** — la plateforme comme produit
  machine-lisible (catégorie SecurityApplication, la liste des six
  capacités, sans offres : pas de prix public, le schema reste valide).

## Le piège attrapé en vol

La première passe émettait un FAQPage en doublon sur /platform et
/how-it-works — le FaqBlock de ces pages produit déjà le sien (chantier
126). Une page, un FAQPage : les doublons ont été retirés avant le commit,
et la vérification compte maintenant les @type par page (un doublon = un
échec).

## Les vérifications

- `tsc --noEmit` net, `next build` net (62 pages).
- Neuf routes sondées : chaque @type attendu présent, zéro doublon,
  zéro résidu de markdown dans les réponses (les 3 questions de
  dependency-confusion lues texte plain).
- /writing/the-offensive-turn porte `faq: []` → aucun FAQPage émis —
  la condition tient.
