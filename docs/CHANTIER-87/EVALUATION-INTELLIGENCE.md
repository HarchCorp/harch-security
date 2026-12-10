# EVALUATION-INTELLIGENCE — WALL 1 : intelligence d'évaluation (2026-12-09)

> Mandat : maximiser les chances de gagner toute évaluation/sélection/
> opportunité commerciale pertinente. Protocole : uniquement des
> informations publiques et professionnelles pertinentes ; aucune donnée
> privée, aucun profil personnel, aucune intrusion. Fait vs hypothèse
> explicitement séparés.

## 1. Le contexte d'évaluation est-il identifiable ?

**Fait** : aucun document d'écosystème (MASTER_ECOSYSTEM_STATE.md,
ECOSYSTEM_ROADMAP.md, docs/00_FOUNDER_CONTEXT.md — recherches
« concours/competition/award/jury/prix/hackathon/pitch ») ne référence une
compétition, un jury ou un process d'évaluation nommé. Aucun panel de
juges identifiable n'existe à ce jour.

**Décision (protocole du mandat)** : puisque le panel n'est pas
identifiable, la recherche porte sur **les critères officiels publics des
cadres d'évaluation plausibles** pour un site de cybersécurité/PQC —
ce sont les dimensions qu'un évaluateur professionnel utilisera,
et ce sont exactement les dimensions qu'un acheteur d'entreprise
applique implicitement.

## 2. Cadres d'évaluation officiels documentés (sources publiques)

### 2.1 Black Hat Startup Spotlight 2026 (blackhat.com/us-26/spotlight)

**Faits** (page officielle consultée) : éligibilité < 5 ans, < 50 employés ;
soumission = vidéo 5 min ; critères officiels : avantages concurrentiels,
résolution de défis réels, unicité vs alternatives, entreprise & équipe ;
finalistes : pitch live 5 min + 5 min Q&A, évaluations moyennées sur les
juges éligibles (conflits d'intérêt retirés).

**Lecture pour Harch** : les quatre critères sont exactement la structure
d'une home page gagnante — (1) avantages concurrentiels = la proposition
en 5 s, (2) défis réels = le scan M5 et les modules sur données réelles,
(3) unicité = personne d'autre ne montre la gouvernance réelle, (4)
équipe/entreprise = une page company avec une histoire crédible
(Dakhla→Monde, fondateur nommé, chaîne de chantiers vérifiables).

### 2.2 Cybersecurity Awards — World Tech Awards 2026 (worldtechawards.io)

**Faits** (page officielle consultée) : six critères pondérés, panel
indépendant de praticiens/analystes/ex-CISO :
1. **Technical Efficacy** — capacité démontrable à détecter/prévenir/
   répondre, avec preuves et benchmarks ;
2. **Innovation & Differentiation** — originalité, avancement réel ;
3. **Customer Impact** — réduction de risque mesurable, références
   crédibles ;
4. **Scalability & Reliability** — performance, maturité opérationnelle ;
5. **Threat Relevance** — alignement sur le paysage de menaces ;
6. **Ethics & Responsibility** — divulgation responsable, transparence,
   privacy by design.

**Lecture pour Harch — mapping honnête (atouts / angles morts)** :
- Technical Efficacy : **atout majeur** — batteries reproductibles,
  artefacts sha256-pinnés, scan TLS réel en production. Le site doit
  RENDRE cette preuve visible (pages méthode/QA accessibles au prospect).
- Innovation & Differentiation : **atout** — CBOM public exploratoire,
  gouvernance rejouée, chaîne complète ; à condition que la home le
  montre en 5 s (aujourd'hui : caché 3 clics profond).
- Customer Impact : **angle mort assumé** — zéro client (honnêteté
  structurelle). Contre-mesure légitime : présenter le laboratoire comme
  preuve de capacité reproductible + parcours d'engagement concret
  (baseline tier) — jamais inventer de références.
- Scalability & Reliability : **atout technique** (330 pages statiques,
  cache CDN) ; la 86 consigne la frontière d'hébergement de la
  plateforme — le site public n'a pas cette limite.
- Threat Relevance : **atout d'actualité** — NIST FIPS 203/204/205
  publiés, CNSA 2.0, la fenêtre « harvest now, decrypt later ». Le
  contenu PQC existe déjà ; il doit être assemblé en une timeline
  interactive défendable.
- Ethics & Responsibility : **atout différenciant** — étiquettes
  implemented/in-development/long-term, security.txt, provenance de
  chaque donnée affichée. Rendre ces étiquettes VISIBLES comme signature
  de marque (badge de transparence), pas comme note de bas de page.

### 2.3 Critères d'achat de la catégorie (guides publics 2026)

**Faits** (guides acheteurs publics : cybersectools, guptadeepak,
qcecuring, exequantum, duokey — consultés) : les comparatifs de la
catégorie évaluent systématiquement inventory coverage, CBOM output,
algorithme coverage, risk scoring, reporting, roadmap. **Lecture** : le
site doit répondre à ces dimensions DANS ses propres surfaces (les
modules M1/M4 sont la réponse vivante) — c'est le critère 2.2 §1
(« parler la langue des RFP »).

## 3. Recommandations stratégiques dérivées (légitimes, aucune manipulation)

1. **La preuve au premier écran** : un évaluateur passe < 30 s par site ;
   l'élément manipulable (scan/terminal interactif) doit être au-dessus
   de la ligne de flottaison.
2. **Un « proof dossier » publiable** : une page /proof qui agrège les
   faits vérifiables (batteries, artefacts épinglés, commits signés,
   production vérifiée) — le site est le seul canal où un évaluateur
   peut auto-vérifier sans appel commercial. Rien d'équivalent chez les
   concurrents directs.
3. **L'équipe et l'histoire** : critère officiel des deux cadres ;
   la page company doit porter une narration fondatrice crédible avec
   noms réels et trajectoire vérifiable — sans inventer ce qui n'existe
   pas (aucune fausse bio, aucun faux diplôme).
4. **Accessibilité & performance comme critères d'évaluation implicites**
   (évaluateurs techniques + auditabilité : Lighthouse AA/AAA contrastes,
   WCAG 2.2 AA, 0 overflow mobile). Déjà mesurés par les batteries —
   les maintenir est l'exigence.

## 4. Ce qui ne sera PAS fait (éthique du mandat)

Aucune recherche privée sur des personnes ; aucun profil de juge ;
aucune allégation de client/récompense/certification inexistante ;
aucune manipulation — uniquement l'alignement du projet sur des critères
publics documentés, avec des preuves réelles.

## 5. Confiance

Sources officielles (pages consultées 2026-12-09) : blackhat.com/us-26/
spotlight.html ; worldtechawards.io/awards/cybersecurity-awards.html ;
pages.nist.gov/nccoe-migration-post-quantum-cryptography (CBOM) ;
guides acheteurs publics listés §2.3. Confiance : élevée sur les
critères cités (verbatim des pages officielles) ; les « lectures » sont
des hypothèses d'application, marquées comme telles.
