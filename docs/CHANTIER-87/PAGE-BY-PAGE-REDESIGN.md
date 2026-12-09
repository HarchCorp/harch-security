# PAGE-BY-PAGE-REDESIGN — WALL 1 : le plan de reconstruction page par page

> Décision d'architecture : la reconstruction opère dans le générateur
> déterministe (la parité EN/FR 330 pages et le rebuild 0,3 s sont des
> actifs, pas des contraintes). Chaque famille reçoit sa propre
> composition, son propre système d'interaction, sa signature visuelle —
> la fin de la grammaire unique `section→cards`. Numérotation : les
> ~15 interactions significatives sont comptées par famille, là où
> l'usage de la page les rend significatives (le mandat : une ambition,
> pas un quota de boutons décoratifs).

## Principes transverses

1. **La chaîne comme récit** : discovery → CBOM → assessment → migration →
   orchestration est le squelette narratif de la home ET le fil rouge des
   pages produits. Chaque page de la famille PQC y raccroche.
2. **La preuve au premier écran** : chaque page substantielle expose un
   élément manipulable ou une preuve cliquable au-dessus de la ligne de
   flottaison.
3. **Signature de transparence** : les étiquettes implemented/
   in-development/long-term deviennent des badges de marque visibles,
   posés à côté des faits qu'ils qualifient.
4. **Données = visuels** : les artefacts épinglés (87 actifs, 173 chemins,
   37 packages, 6 versions de store) deviennent des visualisations SVG
   générées au build (barres, distributions, arbres, empreintes) — jamais
   des chiffres morts dans une table.

## 1. Home `/en/` — « l'instrument d'entrée »

**Composition** — hero éditorial asymétrique : gauche = titre + proposition
+ 2 CTA ; droite = **le terminal du scan devient VIVANT** (machine à
états : idle → typing du hostname → lookup → résultat réel stylisé →
CTA « run your own »). Sous le hero : bande de faits vérifiables
(badges transparency + lien /proof).
**Sections** — ① récit scrollé de la chaîne cryptographique (5 étapes,
progression de lecture, chaque étape = mini-diagramme animé SVG + 1 fait
réel épinglé) ; ② la salle des modules (M1–M5 en cartes explorable,
accès direct aux instruments réels) ; ③ différenciation concurrentielle
(tableau interactif « ce que le marché fait / ce que Harch montre ») ;
④ secteurs (chips filtrantes) ; ⑤ méthode (3 principes, pas 9 cards) ;
⑥ parcours d'engagement (baseline → assessment → transition) ; ⑦ FAQ
(usuelle) + ⑧ CTA final.
**Interactions (≈16)** : terminal vivant (2 états interactifs), récit
scrollé (5 étapes révélées), 5 modules accessibles/clicables, tableau
comparatif togglable, chips secteurs filtrantes, FAQ accordéon, CTA
hover-reveal, bande de faits cliquable vers /proof, hero parallax
discret, nav méga, recherche, switch EN/FR, theme switch.
**Média** : pas de désert générique — fond = trame cryptographique
subtile générée (motifs d'empreintes) + stills seulement là où le
récit le demande.

## 2. PQC hub `/en/pqc/` + 12 sous-pages — « la branche démontrée »

**Hub** : composition « carte du territoire » — la chaîne verticale
(rappel home) + 12 entrées organisées en 4 quadrants (Comprendre /
Démontrer / Planifier / Verticaliser) avec compteurs de contenu.
**Interactions** : filtres de quadrant, timeline interactive (standards
2016→2024→2030+, source NIST), exploreur d'algorithmes (les 4 + ceux
en course, leurs états), cartes cliquables vers les 12 sous-pages.
**Sous-pages types** :
- `/pqc/algorithms` — **explorateur d'algorithmes interactif** (table
  triable/filtrable : famille, statut NIST, sécurité, coût) ;
- `/pqc/timeline` — timeline scrollable des jalons standards avec
  sources ;
- `/pqc/roadmap` — étapes de migration en stepper interactif ;
- `/pqc/finserv|healthcare|cloud|energy|ai` — pages verticales avec
  badge de pertinence réglementaire (faits publics cités) ;
- `/pqc/faq|tutorial|standards|regulatory` — lecture progressive,
  sommaires interactifs.
**Chaque sous-page reçoit 8–12 interactions légitimes.**

## 3. `/en/platform/` — « la vitrine du laboratoire » (M1–M4)

Déjà l'actif n°1. **Reconstruction** : en-tête narratif « du réel, pas de
démo maquillée » + les 4 modules reçoivent : M1 = pagination virtuelle +
export du sous-ensemble filtré + distribution d'exposition visualisée ;
M2 = zoom graphe + recherche de chemin par nœud ; M3 = vitesse de replay
+ narration audio-visuelle des 6 étapes ; M4 = tri multi-critères +
comparaison de 2 packages. + M5 remonté en extrait sur la page.
La page garde sa profondeur DOM (54 sections mesurées — c'est sain).

## 4. `/en/pqc-scan/` — « l'outil réel »

Le formulaire reste dans le hero (84). **Ajouts** : feedback d'exécution
en 3 phases animées (résolution → poignée → analyse), pédagogie des
verdicts (chaque verdict cliquable → explication), historique de session
(localStorage), comparaison avant/après (2 scans de session), encart
« ce que le scan ne voit pas » → M1 (honnêteté = conversion de
confiance). **≈14 interactions**.

## 5. Produits `/en/products/` + 7 groupes + 31 pages

**Hub** : les 7 groupes deviennent une **carte interactive de la
couverture** (chaque groupe = segment d'un hexagone de capacités,
survol = les 5 capacités du groupe, clic = navigation). Comparateur
intégré (3 produits en vis-à-vis). **Pages produit** : fiche
composition « datasheet interactive » — ① bandeau identité (statut
implemented/in-dev, chaîne TSF concernée) ; ② capacités en liste
dépliablee avec démo visuelle quand elle existe (M1–M5 embarqués en
extrait) ; ③ spécifications en table comparée ; ④ dépendances
interopérabilité (mini-graphe) ; ⑤ CTA de parcours contextualisé.
8–12 interactions par page produit.

## 6. Solutions `/en/solutions/` + 8 — « besoins, pas produits »

Hub : **sélecteur de besoin** (questions fermées en cascade → 1–2
solutions recommandées — moteur local de correspondance, 100 %
déterministe). Pages solution : composition en 3 actes (situation →
mécanisme → mise en œuvre) + preuve embarquée du module concerné.

## 7. Industries `/en/industries/` + 9 — « la même menace, neuf terrains »

Hub : carte des 9 secteurs + sélecteur d'exigences (réglementaire /
volumétrie / criticité) qui réordonne les cartes. Pages secteur :
composition « la menace spécifique » (1 diagramme d'attaque
par secteur, interactif) + contrôles attendus + conformité citée.

## 8. Services `/en/services/` + 10

Pages service : le « service canvas » — périmètre (accordion), méthode
(étapes interactives), livrables (preuves cliquables), modalités
(3 tiers de tarif si réels — sinon « sur devis » assumé).

## 9. Méthode `/en/method/` — la page de crédibilité

La page la plus « evaluation-intelligence » : les 5 principes comme
récit, la batterie QA comme **tableau de bord interactif** (les 30+
chantiers navigables, les batteries rejouables décrites avec leur
commande exacte), le lien /proof.

## 10. `/en/proof/` — NOUVELLE PAGE « Proof dossier »

Créée pour l'intelligence d'évaluation : un dossier public qui agrège —
faits vérifiables en production, artefacts épinglés + leurs sha256,
commits signés, batteries et leurs commandes, frontières honnêtes (ce
que le site n'est pas). Composition « registre » (table mono,
lignes cliquables → preuve). EN/FR.

## 11. Company (about/careers/newsroom/contact), Resources
(blog 9 articles + glossary 50 termes + partners), pricing, support,
compliance, get-started, 404

- **about** : narration fondatrice + la timeline des chantiers
  (scrollable) + l'équipe (réel : fondateur + agents IA assumés comme
  méthode de travail — déjà positionnée « AI-native »).
- **contact** : formulaire à étapes (3 étapes qualif → envoi) avec
  validation temps réel, récap avant envoi, feedback succès/erreur.
- **get-started** : devient l'entonoir interactif : 4 questions →
  parcours recommandé (scan/assessment/contact) — 6 interactions.
- **glossary** : recherche instantanée + filtres alphabétiques +
  cross-links.
- **blog** : sommaire interactif par article, lecture progressive,
  related-posts déterministes.
- **pricing** : tiers réels uniquement (baseline/assessment/transition
  déjà offerts) — sinon honnêteté « sur devis ».
- **404** : scan rescue (déjà le pattern 84, gardé).

## 12. Parcours de conversion (transversal)

Hiérarchie unique : **A** scan (gratuit, immédiat) → **B** baseline
tier (contact topic=audit) → **C** contact général. Chaque CTA
produit/solution est qualifié par son contexte (topic pré-rempli,
champ de contexte caché). Le formulaire : validation live, 3 étapes,
confirmations réelles (api/lead, jamais de faux succès).

## 13. Ordre d'exécution (murs 2→3)

Fondations (W2) → home → proof → pqc hub + sous-pages → platform
modules → pqc-scan → products → solutions/industries/services →
method → conversion (contact/get-started) → long tail (company,
blog, glossary, partners, legal, 404) → parité FR intégrale en
continu (générateur : chaque nouveauté naît bilingue).
