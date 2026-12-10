# 06 — Brand Identity Direction (Harch Security)

> Research / design specification. NOT implementation. No application source
> code is modified by this document.
> Sources grounded: `docs/00_FOUNDER_CONTEXT.md`, `docs/02_ARCHITECTURE.md`,
> `docs/08_DESIGN_SYSTEM.md`, `docs/adr/ADR-006-security-accent.md`,
> `docs/07_TEST_REPORT.md`, `docs/10_DELIVERY_REPORT.md`,
> `src/components/site/brand.tsx`, `src/components/site/footer.tsx`,
> `public/logo.svg` (currently a scaffold placeholder tile — see §5.0).
> Author: brand identity research agent (TASK 1-e). UTF-8, bilingual EN + FR.

---

## 1. BRAND STRATEGY

### 1.1 Positioning statement

**EN (2–3 sentences):**

> Harch Security is an AI-native cybersecurity company built by HarchCorp:
> machine work executes inside our own platform — governed by a mission state
> machine, budgeted at the model gateway, and evidenced with hash-verified
> records — and no finding reaches a final report until a human validates it.
> We are development-stage and we say so, with one three-tier vocabulary —
> implemented / in development / long-term objective — that keeps ambition and
> evidence in the same sentence. One identity, many entry points: any market,
> any client size, any geography — never restricted to one country, sector or
> client category.

**FR (2–3 phrases) :**

> Harch Security est une entreprise de cybersécurité native IA, construite par
> HarchCorp : le travail machine s'exécute dans notre propre plateforme —
> encadré par une machine à états, budgété au niveau de la passerelle de
> modèles et documenté par des preuves vérifiées par empreinte — et aucun
> constat n'entre dans un rapport final sans validation humaine. Nous sommes
> en phase de développement et nous le disons, avec un vocabulaire à trois
> niveaux — implémenté / en développement / objectif à long terme — qui garde
> l'ambition et la preuve dans une même phrase. Une seule identité, de
> nombreux points d'entrée : tout marché, toute taille de client, toute
> géographie — jamais limité à un pays, un secteur ou une catégorie de
> clients.

### 1.2 Brand pillars (six)

| # | Pillar | One-line explanation |
|---|---|---|
| 1 | **Evidence before assertion** | Every claim we make traces to a record — findings carry hashed evidence, missions end with an audit trail; words are cheap, records are not. |
| 2 | **Governed machine work** | AI agents execute inside a state machine with enforced permissions, policies and budgets — governed by code, never by prompts. |
| 3 | **Human validation as a feature** | Model outputs are drafts until an independent human validates them; separation of duties is structural, not cultural. |
| 4 | **Engineered transparency** | Three honesty tiers — Implemented / In development / Long-term objective — applied everywhere, because ambition without labeling is noise. |
| 5 | **One identity, many entry points** | A broad, adaptable security organization: never restricted to Morocco, to large enterprises, to banks, or to any single market or client category. |
| 6 | **Owned infrastructure** | The platform and the model gateway are Harch-owned; provider independence is controlled, and failover never happens without explicit authorization. |

### 1.3 Value propositions per audience

**Business leaders.** You buy security outcomes, not access to agents. Every
mission records its costs as it runs, so value is visible per engagement, not
argued after the fact. The roadmap you are shown is labeled by honesty tier —
what exists, what is being built, what is a long-term objective.

**CISOs.** A pipeline you can defend to a board: findings proposed with
hash-verified evidence, self-validation refused structurally, finalization
refused while findings remain unvalidated, and an append-only audit trail
behind every status change. Tenant isolation is enforced and tested, not
promised.

**Developers.** A TypeScript modular monolith with a documented decision
record (6 ADRs), a tested mission state machine that rejects illegal
transitions, and a model gateway abstracting providers behind policy,
budgets and a deterministic mock provider — GLM disabled behind a double
gate until contractual clearance.

**IT directors.** Operational safety by design: when a provider is
unavailable, missions pause and are recorded — there is no silent failover.
Permissions are enforced by infrastructure, sessions use scrypt with
HttpOnly cookies, and the data layer is PostgreSQL-ready. Agent permissions
never live in prompts.

**Partners.** One identity with many entry points — adaptable across
geographies, sectors and client sizes, backed by HarchCorp, with
Harch-owned infrastructure and controlled model-provider independence.
Development-stage today; a labeled, verifiable path toward commercial
services.

### 1.4 Brand personality sliders (0 = left pole, 100 = right pole)

| Slider (left ↔ right) | Position | Why |
|---|---|---|
| Precise 0 ↔ Expressive 100 | **15** | The brand's core asset is exactness; expressiveness is allowed only in typographic scale and section rhythm, never in decoration or color. |
| Reserved 0 ↔ Bold 100 | **65** | Confident claims ("tested", "refused structurally") delivered in a calm register — boldness comes from specificity, not volume. |
| Rational 0 ↔ Emotional 100 | **10** | Security buyers are burned by fear-marketing; the only permitted emotion is quiet pride in engineering. |
| Classic 0 ↔ Modern 100 | **75** | Modern instrumentation (mono data, crosshair grid), but no trend-driven visuals — the system must age like an instrument, not a fashion. |
| Serious 0 ↔ Playful 100 | **5** | No jokes in a discipline where a wrong word can read as a false claim. Wit is limited to typographic precision. |
| Machine 0 ↔ Human 100 | **40** | Slight lean to the human pole: the differentiator is the human validation gate — machines draft, humans decide. |
| Humble 0 ↔ Assertive 100 | **60** | Assertive voice ("we build, we test, we measure"), humble facts (development-stage, synthetic data only). The tone claims little; the records claim much. |

### 1.5 Competitive differentiation narrative

**The market's two failure modes.** Security buyers meet two noisy camps:
consultancies that bolt AI tools onto human-hours (AI as slide-ware, evidence
as PDFs), and product vendors whose AI is a black box ("trust the model").
Both sell claims; neither sells records. Fear-marketing, hacker clichés and
inflated capability sheets are the shared grammar of the category.

**Our stance: the machine works inside an owned instrument.** Harch Security
is neither camp. The AI workforce is the operational workforce — but it runs
inside Harch-owned software where every step is governed: a mission state
machine that rejects illegal transitions; evidence records with hash
verification; budgets and policies at the model gateway; permissions enforced
by infrastructure, never by prompts. The output is not an opinion, it is a
recorded, verifiable artifact.

**Evidence discipline as the differentiator.** Machine work is governed,
evidenced, and humanly validated. A finding is a draft until an independent
human validates it; a report is not final while a finding remains
unvalidated; a mission cannot complete without a final report. This is a
quality architecture competitors would have to rebuild to imitate.

**Honesty as a brand asset, not a disclaimer.** In a market saturated with
exaggeration, radical honesty is the most aggressive positioning available.
Three tiers — Implemented / In development / Long-term objective — applied
everywhere, turn "development-stage" from a weakness into the proof that we
label our claims the same way we label our findings. We never claim
customers, certifications, incidents handled or operational history — and
that restraint is precisely what makes our implemented claims credible.

**Adaptability as reach.** One identity, many entry points: the organization
is deliberately not scoped to Morocco, to large enterprises, to banks, or to
any single market or client category. The constraint we accept is honesty,
not market fit.

---

## 2. TONE OF VOICE

### 2.1 English rules

1. **Sentence length.** Body target **12–18 words**, hard ceiling 25.
   Headlines 3–7 words. If a sentence needs a second comma pair, split it.
2. **Active voice, named actor.** "We build, we test, we measure, we record,
   we validate, we refuse." The actor is almost always "we" or "the platform".
   Passive only when the object is the point ("Evidence is hashed at
   creation").
3. **No fear-mongering.** Threats are engineering problems with controls,
   never emergencies. Forbidden frames: "you are already compromised",
   "attackers lurk", "act now".
4. **No jargon without explanation.** Every technical term is defined at
   first use in the same sentence or a following parenthesis
   ("state machine — a fixed set of legal status transitions").
5. **Numbers over adjectives.** "22 automated tests, 22 passed" beats
   "rigorous". "5 tasks executed, 7 findings proposed" beats "comprehensive".
   If no number exists, no adjective may stand in for it.
6. **Banned adjective list** (vagueness = dishonesty): world-class,
   cutting-edge, state-of-the-art, best-in-class, next-generation,
   military-grade, revolutionary, holistic, seamless, robust, scalable
   (unquantified), "AI-powered" as a modifier of things that merely use an
   API.
7. **Tense discipline.** Present tense only for what exists; future tense
   only with a tier label ("planned"); never the conditional for ambitions
   ("we will" is allowed only in long-term-objective framing, never as an
   implied capability).
8. **Every capability sentence must pass the tier test.** Which tier is it?
   If unclear, it is not publishable.

### 2.2 French rules

1. **Vouvoiement — décision ferme.** L'ensemble de la communication use le
   **vouvoiement**. Justification : l'audience réelle (dirigeants, RSSI, DSI,
   partenaires) attend une relation de confiance professionnelle ; le « tu »
   des marques tech grand public (dev-first, consumer) ne correspond ni au
   registre ni à la discipline de Harch Security. Le vouvoiement raccourcit
   la distance hiérarchique sans perdre la précision. Le tutoiement est
   interdit partout — y compris en newsletter et sur les réseaux — sauf
   décision explicite du fondateur pour un futur canal développeur.
2. **Écrire en français, pas traduire.** Rédiger en français d'abord ;
   l'anglais est la référence de fond, jamais la source syntaxique. Interdits
   typiques de calque : « en termes de », « au niveau de » (hors sens
   technique), ordre des mots copié de l'anglais, « solution » pour « outil ».
3. **Typographie française obligatoire.** Espaces insécables avant `: ; ! ?`
   et à l'intérieur des « guillemets français » ; espace insécable entre
   chiffre et unité (22 tests, 1200×630) ; virgule décimale ; majuscules
   accentuées (É, À) toujours ; dates en toutes lettres (28 novembre 2026).
4. **Longueur.** Le français court ~20 % plus long : cible 15–22 mots par
   phrase, plafond 28. Couper l'adjectif superflu avant de couper le verbe.
5. **Terminologie contrôlée.** Le tableau 2.4 fait autorité ; aucun terme
   anglais sans équivalent français approuvé ne peut apparaître en texte
   courant (exceptions tolérées : noms propres, `GLM`, codes de statut).
6. **Mêmes interdits qu'en anglais** : peur, adjectifs vagues (« de classe
   mondiale », « à la pointe », « révolutionnaire », « sans équivalent »,
   « expertise de X années » — nous n'avons pas d'années d'expérience
   commerciales à revendiquer).

### 2.3 Before / after — example pairs (weak → strong brand voice)

**Pair 1 — vague adjective → number.**
- EN ✗ "Our platform is extremely robust and highly secure."
- EN ✓ "The platform is a modular monolith. Today it passes 22 automated tests on synthetic data."
- FR ✗ « Notre plateforme est extrêmement robuste et très sécurisée. »
- FR ✓ « La plateforme est un monolithe modulaire. Aujourd'hui, elle passe 22 tests automatisés sur des données synthétiques. »

**Pair 2 — AI hype → governed machine work.**
- EN ✗ "Our revolutionary AI agents will transform your security."
- EN ✓ "AI agents draft the work. Every step runs inside a state machine that rejects illegal transitions."
- FR ✗ « Nos agents IA révolutionnaires vont transformer votre sécurité. »
- FR ✓ « Les agents IA préparent le travail. Chaque étape s'exécute dans une machine à états qui rejette les transitions illégales. »

**Pair 3 — fear → discipline.**
- EN ✗ "Attackers are already inside your network. Every second counts."
- EN ✓ "A finding is a draft until an independent human validates it. Nothing reaches your report by accident."
- FR ✗ « Les attaquants sont déjà dans votre réseau. Chaque seconde compte. »
- FR ✓ « Un constat reste un projet tant qu'un humain indépendant ne l'a pas validé. Rien n'entre dans votre rapport par accident. »

**Pair 4 — invented experience → honest capability.**
- EN ✗ "With extensive experience in penetration testing, we deliver excellence."
- EN ✓ "Mission orchestration is implemented and tested end to end: planning, execution, validation, reporting. Development-stage — no commercial services yet."
- FR ✗ « Forts d'une vaste expérience en tests d'intrusion, nous délivrons l'excellence. »
- FR ✓ « L'orchestration de mission est implémentée et testée de bout en bout : planification, exécution, validation, rapport. Phase de développement — aucun service commercial pour l'instant. »

**Pair 5 — black box → evidence.**
- EN ✗ "Trust our advanced threat detection algorithms."
- EN ✓ "Evidence is hashed at creation, so every finding can be checked later against its record."
- FR ✗ « Faites confiance à nos algorithmes avancés de détection. »
- FR ✓ « Chaque preuve est empreintée dès sa création, pour pouvoir être vérifiée plus tard contre son registre. »

**Pair 6 — silent failure → engineered safety.**
- EN ✗ "Our infrastructure is fully redundant and fails seamlessly."
- EN ✓ "If a model provider is unavailable, the mission pauses and the pause is recorded. There is no silent failover."
- FR ✗ « Notre infrastructure est totalement redondante et bascule sans interruption. »
- FR ✓ « Si un fournisseur de modèles est indisponible, la mission se met en pause et la pause est consignée. Il n'y a aucun basculement silencieux. »

**Pair 7 — unlimited ambition → tiered ambition.**
- EN ✗ "We protect companies of all sizes against every threat, worldwide."
- EN ✓ "One identity, many entry points: we scope ourselves by honesty, not by market. Today that means a development-stage platform; tomorrow, commercial services."
- FR ✗ « Nous protégeons toutes les entreprises contre toutes les menaces, partout dans le monde. »
- FR ✓ « Une seule identité, de nombreux points d'entrée : nous nous limitons par la transparence, pas par le marché. Aujourd'hui, une plateforme en développement ; demain, des services commerciaux. »

**Pair 8 — passive marketing → active engineering verbs.**
- EN ✗ "Superior security outcomes are delivered by our solution."
- EN ✓ "We build the platform, we test the transitions, we record the evidence, we refuse the shortcuts."
- FR ✗ « Des résultats supérieurs sont obtenus grâce à notre solution. »
- FR ✓ « Nous construisons la plateforme, nous testons les transitions, nous consignons les preuves, nous refusons les raccourcis. »

### 2.4 Terminology table (EN → FR, chosen and justified)

| EN (authoritative) | FR (chosen) | Justification |
|---|---|---|
| penetration testing | test d'intrusion | Terme établi de la profession francophone ; « test de pénétration » est un calque à éviter. |
| evidence | preuve | Direct, juridiquement lisible ; « évidence » est un anglicisme sémantiquement faux (évidence ≠ preuve). |
| evidence record | fiche de preuve | « Fiche » rend l'idée d'artefact enregistré ; plus concret que « registre de preuve » au niveau unitaire. |
| mission | mission | Identique dans les deux langues ; l'emploi opérationnel (mission de sécurité) est naturel en français. |
| mission orchestration | orchestration de mission | Ordre des mots standard du domaine. |
| AI workforce | effectif IA | Choisi plutôt que « main-d'œuvre IA » : plus court, moderne, sans connotation industrielle ; « effectif » est le terme organisationnel correct. |
| AI-native | natif / native IA | Accord avec le nom (entreprise native IA, plateforme native IA) ; ne jamais antéposer (« IA-natif ») sauf en titre. |
| mission state machine | machine à états de mission | Terme informatique français standard. |
| state machine (generic) | machine à états | Standard. |
| hash verification | vérification par empreinte | « Hash » → « empreinte » (le résultat) ; « hachage » désigne l'opération. |
| content hash | empreinte de contenu | Cohérent avec la ligne précédente. |
| human validation gate | porte de validation humaine | « Gate » → « porte » : rend le caractère de point de passage obligé. |
| separation of duties | séparation des tâches | Terme consacré (ISO 27001 en français). |
| Model Gateway | passerelle de modèles | « Gateway » → « passerelle », standard cloud français. |
| provider registry | registre de fournisseurs | Standard. |
| policy evaluation | évaluation des politiques | « Politique » est admis en sécurité informatique française (politique de sécurité). |
| token budget | budget de jetons | « Token » → « jeton » (usage officiel francophone) ; préciser « jeton (token) » à la première occurrence. |
| mock inference provider | fournisseur d'inférence simulé | « Simulé » est plus honnête que « factice » ; « inférence » est le terme ML français. |
| GLM connector | connecteur GLM | Nom propre conservé. |
| RBAC | contrôle d'accès fondé sur les rôles | Sigle RBAC toléré après la première occurrence complète. |
| tenant isolation | cloisonnement des clients | « Isolation des locataires » est un calque SaaS hasardeux ; « cloisonnement » est le terme de sécurité francophone. |
| audit trail | piste d'audit | Terme établi en audit francophone. |
| append-only (audit log) | journal d'audit en ajout seul | Traduit l'inviolabilité du registre ; l'anglicisme est toléré entre parenthèses à la première occurrence. |
| finding | constat | Terme standard des rapports de test d'intrusion français ; « découverte » est trop vague. |
| report finalization | finalisation du rapport | Direct. |
| engagement | mandat | « Engagement » français signifie engagement (confusion) ; « mandat » est le terme du conseil. |
| authorization record | registre d'autorisation | Direct. |
| no-failover guarantee | garantie de non-basculement | « Failover » → « basculement », standard. |
| usage accounting | suivi d'usage | Plus naturel que « comptabilité d'usage ». |
| development-stage | en phase de développement | Forme retenue pour les mentions d'état. |
| Implemented / In development / Long-term objective | Implémenté / En développement / Objectif à long terme | Les trois niveaux gardent des libellés parallèles et vérifiables (chips : IMPLÉMENTÉ / EN DÉVELOPPEMENT / OBJECTIF À LONG TERME). |
| synthetic data | données synthétiques | Standard ; essentiel à l'architecture de transparence. |
| honesty architecture | architecture de transparence | « Honnêteté » est trop moral en français commercial ; « transparence » porte l'idée d'étiquetage vérifiable. |
| evidence discipline | discipline de la preuve | Littéral et fort. |
| CISO | RSSI | Équivalent français officiel du poste. |
| IT director | directeur informatique (DSI) | Équivalent fonctionnel français. |
| business leaders | dirigeants | Standard. |
| security posture | posture de sécurité | Standard. |

---

## 3. MESSAGING HIERARCHY

### 3.1 Master narrative — the one story (EN)

> Somewhere in security, machine work became a black box, and human work
> became a PDF. Harch Security exists to end both. We are an AI-native
> cybersecurity company built by HarchCorp: the machine is the workforce, but
> it works inside an instrument we own. Every mission runs through a state
> machine that rejects illegal transitions. Every finding is proposed with
> evidence, hashed at creation, so it can be checked later. Every model call
> passes a gateway that enforces policy and budget. And nothing is final
> until a human — independent of the work — says so. We are development-stage
> and we label it: implemented, in development, long-term objective. No
> customers, no certifications, no war stories. What we have is records. One
> identity, many entry points — we scope ourselves by honesty, not by
> geography, sector or client size.

*(~130 words — this paragraph is the canonical "one story"; every page, deck
and document is a compression or a facet of it, never a deviation from it.)*

**Master narrative — la même histoire (FR) :**

> Quelque part dans la cybersécurité, le travail machine est devenu une boîte
> noire, et le travail humain un PDF. Harch Security existe pour finir avec
> les deux. Nous sommes une entreprise de cybersécurité native IA, construite
> par HarchCorp : la machine est l'effectif, mais elle travaille dans un
> instrument qui nous appartient. Chaque mission traverse une machine à états
> qui rejette les transitions illégales. Chaque constat est proposé avec une
> preuve, empreintée dès sa création, pour pouvoir être vérifiée plus tard.
> Chaque appel de modèle passe par une passerelle qui impose la politique et
> le budget. Et rien n'est final tant qu'un humain — indépendant du travail —
> ne l'a pas décidé. Nous sommes en phase de développement et nous
> l'étiquetons : implémenté, en développement, objectif à long terme. Pas de
> clients, pas de certifications, pas d'exploits racontés. Ce que nous avons,
> ce sont des registres. Une seule identité, de nombreux points d'entrée —
> nous nous limitons par la transparence, pas par la géographie, le secteur
> ou la taille des clients.

### 3.2 Elevator pitch (100 words each)

**EN:**

> Harch Security is an AI-native cybersecurity company built by HarchCorp.
> The platform, not a consulting team, does the operational work: AI agents
> execute security missions inside software we own, and every step is
> governed — a mission state machine that rejects illegal transitions,
> evidence records with hash verification, budgets enforced at the model
> gateway, and human validation gates before any report is finalized. We are
> development-stage: the foundation is implemented, 22 automated tests pass,
> and no commercial service is offered yet. Ambition first, evidence always —
> every claim we make, we can show.

**FR :**

> Harch Security est une entreprise de cybersécurité native IA, construite
> par HarchCorp. Chez nous, la plateforme, et non une équipe de conseils,
> fait le travail opérationnel : des agents IA exécutent des missions de
> sécurité dans un logiciel qui nous appartient, et chaque étape est
> encadrée — une machine à états qui rejette les transitions illégales, des
> preuves vérifiées par empreinte, des budgets imposés à la passerelle de
> modèles et des portes de validation humaine avant toute finalisation de
> rapport. Nous sommes en phase de développement : la fondation est
> implémentée, 22 tests automatisés passent, aucun service commercial n'est
> encore proposé. L'ambition d'abord, la preuve toujours — chaque affirmation
> que nous faisons, nous pouvons la montrer.

### 3.3 Messaging per audience (headline + 3 support points, EN + FR)

#### Business leaders / Dirigeants

- **EN — headline:** "Security outcomes you can audit, priced per mission."
  1. You buy outcomes, not agent access — the AI workforce is the operational
     workforce inside Harch-owned software (founder-confirmed model).
  2. Every mission records its costs as it runs; token and effort accounting
     is implemented and visible per mission.
  3. The roadmap is labeled in three tiers — implemented, in development,
     long-term objective — so ambition never impersonates capability.
- **FR — accroche :** « Des résultats de sécurité auditables, au prix de la mission. »
  1. Vous achetez des résultats, pas un accès à des agents — l'effectif IA
     est l'effectif opérationnel, dans un logiciel appartenant à Harch
     (modèle confirmé par le fondateur).
  2. Chaque mission consigne ses coûts en cours d'exécution ; le suivi
     d'usage, en jetons comme en effort, est implémenté et visible par
     mission.
  3. La feuille de route est étiquetée en trois niveaux — implémenté, en
     développement, objectif à long terme — pour que l'ambition ne se
     déguise jamais en capacité.

#### CISOs / RSSI

- **EN — headline:** "Findings that carry their own proof."
  1. Evidence records with hash verification, so every finding can be
     re-checked later against its record.
  2. Separation of duties enforced in code — self-validation refused
     structurally; finalization refused while findings remain unvalidated.
  3. RBAC with five operator roles, tenant isolation tested (cross-tenant
     reads fail closed), and an append-only audit trail behind every status
     change.
- **FR — accroche :** « Des constats qui portent leur propre preuve. »
  1. Des fiches de preuve vérifiées par empreinte : chaque constat peut être
     revérifié plus tard contre son registre.
  2. Séparation des tâches imposée par le code — l'auto-validation est
     refusée structurellement ; la finalisation est refusée tant qu'un constat
     n'est pas validé.
  3. Contrôle d'accès par rôles (cinq rôles opérateurs), cloisonnement des
     clients testé (les lectures inter-clients échouent), piste d'audit en
     ajout seul derrière chaque changement d'état.

#### Developers / Développeurs

- **EN — headline:** "A security platform you can read like code."
  1. TypeScript modular monolith, Prisma, Next.js 16 — the mission state
     machine's legal and illegal transitions are unit-tested, not
     documented-only.
  2. The model gateway abstracts providers behind registry, policy
     evaluation and budgets; a deterministic mock provider runs today, GLM
     stays disabled behind a double gate until contractual clearance.
  3. 6 ADRs and 10 engineering documents describe what was decided, why, and
     what was deliberately not built.
- **FR — accroche :** « Une plateforme de sécurité qui se lit comme du code. »
  1. Monolithe modulaire en TypeScript, Prisma, Next.js 16 — les transitions
     légales et illégales de la machine à états sont testées, pas seulement
     documentées.
  2. La passerelle de modèles abstrait les fournisseurs derrière registre,
     évaluation des politiques et budgets ; un fournisseur d'inférence
     simulé opère aujourd'hui, le connecteur GLM reste désactivé derrière
     une double barrière en attente de validation contractuelle.
  3. Six ADR et dix documents d'ingénierie décrivent ce qui a été décidé,
     pourquoi, et ce qui n'a volontairement pas été construit.

#### IT directors / Directeurs informatiques (DSI)

- **EN — headline:** "Operations that pause safely — never fail silently."
  1. If the requested provider is unavailable, the mission pauses and the
     pause is recorded; there is no uncontrolled failover (tested).
  2. Agent permissions are enforced by infrastructure, never by prompts;
     sessions use scrypt with HttpOnly cookies.
  3. SQLite in development, PostgreSQL-ready for production posture — a
     deliberate, documented scaling path rather than a scaling claim.
- **FR — accroche :** « Des opérations qui se mettent en pause — jamais en
  panne silencieuse. »
  1. Si le fournisseur demandé est indisponible, la mission se met en pause
     et la pause est consignée ; aucun basculement non contrôlé (testé).
  2. Les permissions des agents sont imposées par l'infrastructure, jamais
     par des invites ; les sessions utilisent scrypt avec cookies
     HttpOnly.
  3. SQLite en développement, prêt pour PostgreSQL en production — un chemin
     de montée en charge documenté, pas une promesse de montée en charge.

#### Partners / Partenaires

- **EN — headline:** "One identity, many entry points."
  1. A broad, adaptable security organization — never restricted to one
     country, one market, one sector or one client category.
  2. Harch-owned platform and model gateway: controlled provider
     independence, failover only under explicit policy authorization.
  3. First business of HarchCorp, development-stage, with a labeled,
     verifiable route toward commercial services — no inflated capability
     sheets.
- **FR — accroche :** « Une seule identité, de nombreux points d'entrée. »
  1. Une organisation de sécurité large et adaptable — jamais limitée à un
     pays, un marché, un secteur ou une catégorie de clients.
  2. Plateforme et passerelle de modèles appartenant à Harch : indépendance
     contrôlée vis-à-vis des fournisseurs, basculement uniquement sur
     autorisation explicite.
  3. Première entreprise de HarchCorp, en phase de développement, avec une
     route étiquetée et vérifiable vers les services commerciaux — sans
     plaquette de capacités gonflée.

### 3.4 Messaging per honesty tier (how to phrase without undermining ambition)

**Tier 1 — "Implemented" / « Implémenté ».**
Use the present tense + a verifiable object: "mission orchestration is
implemented and tested", "evidence records with hash verification",
"tenant isolation tested", "22 automated tests, 22 passed (2026-11-28)".
Never inflate into product marketing ("proven in production" is forbidden —
nothing is in production). Ambition signal: pair each implemented fact with
what it makes possible next. Example: "The state machine is implemented and
tested. That is the skeleton every future service grows on."
« La machine à états est implémentée et testée. C'est le squelette sur
lequel chaque service futur grandira. »

**Tier 2 — "In development" / « En développement ».**
Name the milestone, not a date (dates are open founder decisions — never
invent them): "Customer-facing platform access is in development —
authentication roles already anticipate it." Use progressive aspect; keep
the subject concrete (a named capability), never the company as a vague
"we're working hard".
« L'accès client à la plateforme est en développement — les rôles
d'authentification l'anticipent déjà. »

**Tier 3 — "Long-term objective" / « Objectif à long terme ».**
Frame as direction with a mechanism, not as a promise: "International
expansion is a long-term objective; the platform is built tenant-isolated
from day one so geography never becomes a rework." Long-term items never
carry dates, percentages or market sizes.
« L'expansion internationale est un objectif à long terme ; la plateforme
est cloisonnée dès le premier jour, pour que la géographie ne devienne
jamais une refonte. »

**Global rule.** Every page that mentions a tier-2 or tier-3 capability must
also carry at least one tier-1 fact. Ambition is only allowed in the
presence of evidence — this is the honesty architecture in sentence form.
**Règle globale (FR).** Toute page mentionnant une capacité de niveau 2 ou 3
doit aussi porter au moins un fait de niveau 1. L'ambition n'est admise
qu'en présence de preuve — c'est l'architecture de transparence, sous forme
de phrase.

---

## 4. TAGLINES

### 4.1 Eight EN candidates, with rationale

| # | Tagline | Rationale |
|---|---|---|
| 1 | **"Evidence over claims."** | The honesty asset compressed to four syllables; positions the entire category's weakness (claims) against our record discipline. Mirrors the FR pair perfectly. |
| 2 | **"Security, engineered."** | Category claim + method claim in three words; separates us from consultancies and black-box vendors at once; reads like a discipline, not a service. |
| 3 | **"Precision as a discipline."** | Ties the visual signature (crosshair grid) to the verbal signature — precision is practiced, not aspired to. |
| 4 | **"Machine speed. Human judgment."** | The two-sided differentiator (AI-native platform + human validation gates) in six words; survives translation. |
| 5 | **"Every finding, evidenced."** | Product-grade tagline; a rule the platform literally enforces (hash-verified evidence records). |
| 6 | **"Measured, not promised."** | Cost/usage accounting made brand-level; anti-marketing tone that buyers burned by hype will trust. |
| 7 | **"Governed by default."** | The platform's deepest truth (state machine, gateway policies, budgets, RBAC) in three words; appeals to CISOs. |
| 8 | **"Every step, on the record."** | The audit-trail promise; works as a campaign line for the methodology story. |

### 4.2 Eight FR candidates, avec justification

| # | Slogan | Justification |
|---|---|---|
| 1 | **« Des preuves, pas des promesses. »** | Allitération en p/p, rythme binaire, miroir exact du slogan anglais n°1 ; « promesses » vise précisément le défaut du marché. |
| 2 | **« L'ingénierie de la sécurité. »** | Traduction naturelle (non calquée) de « Security, engineered » : la sécurité comme discipline d'ingénierie ; sobre, mémorable. |
| 3 | **« La précision comme discipline. »** | Accroche la signature visuelle (grille réticulée) au registre verbal ; « comme discipline » évite l'adjectif creux « précis ». |
| 4 | **« Vitesse machine. Jugement humain. »** | Parallélisme exact, traduisible mot à mot ; porte la validation humaine, notre différenciateur structurel. |
| 5 | **« Chaque constat, prouvé. »** | Utilise le terme de métier « constat » (rapport d'intrusion) ; affirme une règle que la plateforme impose réellement. |
| 6 | **« Mesuré plutôt que promis. »** | « Plutôt que » est plus élégant que « pas » ici ; porte la comptabilité d'usage au niveau de marque. |
| 7 | **« Gouverné par défaut. »** | Trois mots, vérité la plus profonde de la plateforme (machine à états, politiques, budgets) ; parle aux RSSI. |
| 8 | **« Chaque étape, consignée. »** | La promesse de la piste d'audit ; « consigné » est le verbe exact du registre. |

### 4.3 Recommendation

- **Primary EN: "Evidence over claims."** — It weaponizes honesty, the one
  asset competitors cannot fake, and it commits us publicly to the discipline
  our records already prove. It names the market's disease before naming our
  cure.
- **Primaire FR : « Des preuves, pas des promesses. »** — Miroir exact du
  slogan primaire anglais, idiomatique, rythmé, et il fait de la franchise
  un actif de marque plutôt qu'une contrainte.
- **Campaign alternates:** engineering/product launches → "Security,
  engineered." / « L'ingénierie de la sécurité. »; precision/visual
  campaigns → "Precision as a discipline." / « La précision comme
  discipline. »; validation-gate campaigns → "Machine speed. Human
  judgment." / « Vitesse machine. Jugement humain. »
- **Lockup rule.** Tagline sits under the wordmark in Inter regular
  (not bold), sentence case, one line, never inside the mark's clear space.
  One tagline per surface; never stack two.

---

## 5. LOGO DIRECTION (concepts, NOT final artwork)

### 5.0 Current state (fact)

`public/logo.svg` is a scaffold placeholder (30×30 rounded tile carrying a
breathing "Z" monogram inherited from the starter template). It is **not**
the Harch Security mark and must be replaced by one of the concepts below.
The parent-tile convention to preserve from existing components: a dark
rounded-square tile with a white monogram (`footer.tsx` "H" tile:
`rounded-sm`, `bg-white`, mono bold letter, emerald accent).

**Shared master grid for all concepts.** One grid unit **u**; canvas
**28u × 28u** (so 1u = 1px at the 28px favicon size — direct parity).
Tile radius 4u (≈14%, continuous with the existing placeholder tile's
proportion). All corners square except the tile's own radius. Stroke
alignment: all geometry snaps to half-unit increments; nothing freehand.

### 5.1 Concept A — "Crosshair H" (la cible sur le H)

- **Construction.** Tile 28u×28u. H monogram: cap height 16u, width 12u,
  centered with 6u side margins / 6u top-bottom margins. Stems 3u thick
  (weight ratio 1:5.33 to cap height). Crossbar 3u tall, its vertical center
  at 8.25u from the baseline (0.25u optical lift above true center — classic
  crossbar overshoot so it does not read low).
- **Crosshair detail.** The crossbar extends 2u beyond each stem; at each
  end it terminates in a square cut, and a 0.75u vertical tick crosses it at
  the extension's midpoint — the crosshair registration marks. The marks
  read as the fine grid crosses of the site signature, fused into the H.
- **Terminal cuts.** 90° square everywhere. No rounded terminals, ever.
- **Optical corrections.** Crossbar +0.25u lift; horizontal strokes given
  0.25u overshoot at tile edges (corner radius compensation) so the H never
  looks smaller than it is.
- **Monochrome behavior.** Two states only: dark tile (neutral-950
  `#0a0a0a`) with white H, or inverted (white tile, neutral-950 H). On
  uncontrollable backgrounds: outline variant (0.75u stroke tile) with solid
  H. Never gradients, never two colors inside the mark.
- **Minimum sizes.** Digital 16px (below 24px, drop the 0.75u ticks —
  fallback solid-crossbar variant); print 6mm. Favicon variant defined at
  28px grid (§5.4).
- **Clear space.** **4u** on all sides (¼ of the mark width) — nothing
  enters, not even the wordmark.
- **Rationale.** The subsidiary's signature visual is the crosshair grid
  (ADR-006). This concept makes the brand initial itself the instrument:
  the H under observation. It states "we aim precisely" without any weapon
  imagery — the crosshair is an instrument of measurement, not of violence.

### 5.2 Concept B — "The Reticle" (le réticule)

- **Construction.** Open mark (no tile), 28u canvas. Four arms forming a
  plus: each arm 2u thick, 8u long, starting 5u from center — open core
  10u×10u. Optional 1u center dot (the "evidence point").
- **Optical corrections.** Horizontal arms 2.25u thick, vertical arms 2u
  (horizontal strokes must overweight to appear equal — the standard
  compensation of plus/cross glyphs).
- **Terminal cuts.** Square, with a 0.5u chamfer only at the outer tips of
  the arms at sizes ≥24px (chamfer reads as precision machining; drops
  below 24px).
- **Monochrome behavior.** Single color always: sky-500 `#0ea5e9` on dark
  surfaces, neutral-950 on light surfaces, white on emerald-free dark
  photography. No outlines, no fills+strokes mixes.
- **Minimum sizes.** Digital 20px (center dot drops below 24px); print
  5mm — the most size-robust of the three concepts.
- **Clear space.** **3u** all sides.
- **Rationale.** The purest abstraction of the crosshair-grid identity: a
  targeting instrument with an **empty center** — the space where evidence
  is placed. Zero letterform means zero language dependence (matters for the
  EN/FR bilingual mandate and future markets). It is the concept that
  survives smallest sizes and circular crops best.

### 5.3 Concept C — "Evidence Tile" (la tuile de preuve)

- **Construction.** Tile 28u×28u, radius 4u. Inside, an H of cap height
  14u, width 10u, stems 2.5u, crossbar 2.5u — but the crossbar's right half
  is a **dashed rule** (2u dashes, 1.5u gaps), and the right stem terminates
  in a solid 3u square block: the hash block. A fine registration cross
  (5u arms × 0.75u stroke) sits 2u outside the H's top-left corner,
  quarter-point of the tile.
- **Optical corrections.** Dashed rule thickens to solid below 24px
  (small-size fallback built into the spec, not improvised later); crossbar
  center at 0.5 cap height + 0.25u lift.
- **Monochrome behavior.** Same two-state rule as Concept A (dark tile /
  inverted). The dashed rule and block inherit the H's single color.
- **Minimum sizes.** Digital 24px full-detail; 16px simplified (solid
  crossbar, no cross); print 6mm.
- **Clear space.** **4u**.
- **Rationale.** The most literal of the three: the mark itself is a
  **logged record** — an H whose crossbar is partly data (dashes) and whose
  terminal is a hash block. Ideal for the platform's report covers (§6.4)
  where the cover's job is exactly "this document is a registered
  artifact". Weakest at tiny sizes; strongest in printed evidence contexts.

### 5.4 Wordmark spec

- **Decision: uppercase.** "HARCH SECURITY" all caps — continuity with the
  implemented badge/footer conventions and the instrument-register tone;
  lowercase would soften the precision stance.
- **Font & weight:** Inter SemiBold (600) — bold (700) is reserved for page
  H1s; the wordmark must not compete with headlines.
- **Letter-spacing:** +0.12em on both words (uppercase Inter needs the air;
  matches `tracking-wider` family of the site's badge system).
- **Word space:** 0.35em between HARCH and SECURITY (wider than a normal
  space, narrower than the mark's clear space — the two words must read as
  one name with one caesura).
- **Two-tone rule:** on light surfaces, "HARCH" neutral-950 and "SECURITY"
  sky-500 (the accent-as-label rule); on dark surfaces, white + sky-400.
  **Monochrome variant:** single color when reproduction is one-color —
  the two-tone is a privilege of full-color surfaces, never a requirement.
- **Scale ratio:** in horizontal lockup, wordmark cap height = 0.4 × mark
  height; gap between mark and wordmark = 3u.
- **Never:** letter-spaced lowercase, italic, condensed, or the wordmark
  inside the tile.

### 5.5 Favicon / app-icon spec (28px grid)

- Canvas 28×28 (1u = 1px). Tile neutral-950 `#0a0a0a`, radius 4px.
- **Concept A favicon:** H at cap height 16px, stems 3px, crossbar 3px,
  solid (no ticks at this size), white fill.
- **Concept B favicon:** reticle arms 2px thick, 8px long, gap 5px from
  center, sky-500 fill on the dark tile — the only concept where the accent
  color may build the icon, because the mark is stroke-only.
- **Concept C favicon:** simplified H + hash block, no cross, no dashes.
- **iOS/Android app icon variant:** tile radius becomes the OS mask; keep
  all geometry inside a 70% safe circle so circular crops (X, iOS squares
  → round in some contexts) never clip a stem.
- **16px render rule:** whatever concept wins, its documented small-size
  fallback variant is generated from the same source, never hand-fudged.

### 5.6 OG social card layout spec (1200×630)

- **Grid:** 30px module → 40×21 modules exactly. Background neutral-950.
- **Crosshair field:** the site signature parameters scaled up — crosshair
  lattice at 160px horizontal × 100px vertical pitch, arms 14px, stroke 1px,
  sky-500 at 20% opacity, clipped to the right two-thirds of the card
  (parameter-identical to the hero `CrosshairGrid` component so the card is
  unmistakably the same brand).
- **Composition (left-anchored):**
  - Mark: 96px, at x=96, y=132.
  - Wordmark "HARCH SECURITY": Inter 600, 40px, tracking +0.12em, baseline
    aligned to the mark's optical center, starting x=224.
  - Badge pill (site badge convention: full-round, 1px neutral-700 border,
    sky-400 dot, uppercase mono 11px, tracking-wider): reads
    "DEVELOPMENT-STAGE" — always present while true.
  - Tagline: Inter Bold 48px, white, y≈340: **"Evidence over claims."**
  - Emerald element (the one CTA-color touch allowed): a 240×56 emerald-500
    rounded pill at y=430 reading "See what is implemented" (uppercase,
    12px, tracking-wider) — the card carries the site's CTA DNA.
  - Bottom-left, Space Mono 12px, neutral-500: `HARCH SECURITY · R1 ·
    DEVELOPMENT PREVIEW` — the mono truth line every social surface inherits.
- **FR variant:** tagline « Des preuves, pas des promesses. » ; badge
  « EN PHASE DE DÉVELOPPEMENT » ; CTA « Voir ce qui est implémenté ».
  Same geometry — only strings change (the layout is locale-independent by
  design).

### 5.7 Relation to the parent HarchCorp identity

- The mark is always worn with the **badge "HARCH SECURITY"** (badge
  convention §9.2) — the subsidiary never signs as bare "Security".
- The parent "H" tile convention (white rounded-sm tile, mono bold H) may
  appear only in footer/parent-link contexts, never co-lockup at equal size
  (see §9).
- Shared DNA with HarchCorp siblings: neutral monochrome, emerald-500 CTA,
  Inter + Space Mono, badge-with-accent-dot language. Distinct DNA owned by
  Security: sky-500 accent + crosshair grid (ADR-006) — no sibling may use
  them.

---

## 6. BRAND APPLICATIONS

### 6.1 Hero badge patterns (web)

- Two badge flavors exist and stay as the only flavors: **SiteBadge**
  (light: white, neutral-200 border, sky-500 dot) and **DarkBadge** (dark:
  neutral-900, neutral-800 border, sky-400 dot). Text: 12px, medium,
  uppercase, `tracking-wider`, ≤3 words.
- Usage grammar: one badge per viewport hero, always factual ("Development
  stage", "Foundation R1") — badges are status instruments, never slogans.
- **Status chips** (mono 10px, uppercase, bordered pill) carry the honesty
  tiers: `IMPLÉMENTÉ` emerald-tinted border, `EN DÉVELOPPEMENT` neutral,
  `EXTERNE` sky — chips always pair a tier with a named capability.
- Rules: badges never use emerald (emerald is CTA-only); never stack two
  badges; never animate badges (the placeholder logo's "breathe" animation
  is a scaffold artifact to remove, not a brand motion).

### 6.2 Stationery direction

**Business card (85×55mm, EU standard — Morocco/EU context).**
- Front: 2.5mm module grid. Mark 10mm at (8mm, 8mm); wordmark 4.5mm cap
  under it; name + role Inter Regular 9pt at y=32mm; contact lines Space
  Mono 7.5pt neutral-600; bottom-right mono truth line 6.5pt:
  "development-stage · no commercial services yet" (mandatory while true).
- Back: neutral-950; crosshair grid sky-500 @20% centered; tagline Inter
  14pt white centered; "a HarchCorp company" 7pt neutral-500 bottom-center.
- No spot colors beyond the palette; card stock neutral (uncoated white or
  ink-black); never gloss lamination (instrument, not trophy).

**Letterhead (A4, 210×297mm).**
- Margins: 25mm sides, 30mm top, 20mm bottom. Mark 12mm top-left + wordmark
  6mm cap beside it; 0.5pt neutral-200 rule under the header at y=30mm.
- One registration cross (top-right corner, 6mm, 0.5pt stroke) — the only
  ornament.
- Footer 6pt neutral-500: "Harch Security — a HarchCorp company ·
  development-stage · no commercial services offered yet" + Space Mono page
  number. All documents that can leave the building carry the tier line.

### 6.3 Presentation template direction (16:9, 1920×1080)

- 30px module grid (64×36 modules), neutral-950 or white alternating per
  section rhythm (site DNA).
- Title slide: mark top-left (96px), H1 Inter Bold 64px tracking-tight,
  badge pill with stage status, crosshair field in one corner only.
- Content slides: section label sky-500 uppercase 12px tracking-[0.2em];
  body 20px Inter; data always Space Mono; status chips for any capability
  mention (tier discipline applies to slides verbatim).
- Every deck's closing slide carries the mono truth line
  ("development-stage · synthetic data only · 22/22 tests") — decks end on
  evidence, not on "Thank you".
- Emerald appears only on next-step/CTA slides as the button, nowhere else.

### 6.4 Document cover system (platform-generated reports)

The platform finalizes reports (Report FINAL when mission COMPLETED) — its
covers are a primary brand surface, machine-generated:

- A4 portrait, neutral-950 cover. Crosshair field top-right quadrant.
- Mark 14mm top-left; badge "HARCH SECURITY" pill under it.
- Title Inter Bold 28pt white; mission ID + dates + operator identity in
  Space Mono 10pt neutral-400.
- **Verification block** (the signature element): bottom-left, Space Mono
  9pt, boxed 0.5pt neutral-700 border — report identifier, finalization
  timestamp, evidence count, and the phrase "findings validated:
  human review recorded". This is the report cover's differentiator: the
  cover itself behaves like a record.
- Classification chip (sky border) top-right under the crosshair.
- "Report FINAL" label appears only on finalized reports — the tier system
  is enforced by the platform, not by the designer (an honest cover cannot
  exist for an unvalidated report by construction).

### 6.5 Email signature direction

- Plain-text-preferred, 4 lines max:
  `FirstName LastName — Role, Harch Security (a HarchCorp company)`;
  site URL; Space Mono-flavored mono line while true:
  "development-stage — no commercial services offered yet"; no banner
  images, no tagline images (email clients mangle them and honesty doesn't
  need decoration).
- HTML variant (optional): 28px favicon tile + name lines; the tile is the
  only image; total signature height ≤ 90px.

### 6.6 Social avatar system

- Master 400×400: tile mark centered at 240px on neutral-950, radius 32.
- Per-network: GitHub rounded-square (keep 70% safe area), X/Twitter circle
  crop (Concept B "Reticle" survives best; Concept A requires the safe-area
  check), LinkedIn square.
- Avatar = mark only, never wordmark (unreadable), never the badge, never
  photography. One avatar across all networks (one identity, many entry
  points — visually enforced).

---

## 7. BRAND DO / DON'T

### DO

- Monochrome neutral surfaces (neutral-950 / white / neutral-50 /
  neutral-900) as the entire chromatic world.
- Crosshair grid as the unique Security signature (hero, covers, cards) —
  parameter-consistent (14px arms, 1px stroke, 12–20% sky opacity).
- Sky-500 accents only where the design system allows: section labels,
  stats, icons, hovers, thin accent bars.
- Emerald-500 as the only CTA color, present on every page.
- Space Mono for every number, ID, hash, status, date — data is mono, prose
  is Inter.
- Three-tier labeling (Implemented / In development / Long-term objective)
  on every capability mention, EN and FR.
- Tesla-style interactive section on the site (stage buttons switching a
  large screen) — the interaction mandate is brand law.
- Generous spacing, alternating light/dark sections, `py-20 md:py-32`
  rhythm, mathematically aligned grids.
- Bilingual parity: FR written natively with French typography (§2.2), EN as
  the technical reference language.
- Say "we build, we test, we measure, we record, we validate, we refuse".

### DON'T

- **Hacker clichés — absolutely none:** code rain (Matrix), padlocks, hooded
  figures, dark alleys with terminals, skull/warning motifs, red alert
  styling, world maps with attack arcs/lines, binary rain, glowing padlock
  UIs.
- **Stock cybersecurity photos** (people in hoodies, server-room
  long-exposures, binary glasses) — the brand's imagery is its own
  instrumentation (grids, marks, records), never stock.
- **Fear-based messaging:** "you're already breached", countdowns, urgency
  mechanics, threat dramatization.
- **Fake social proof:** invented customers, testimonials, case studies,
  logos walls, "trusted by" anything, team photos of people who are not
  employees, years-of-experience claims.
- Emerald anywhere except CTAs (never icons, never borders, never headlines).
- Sky-500 as CTA or as body text; red anywhere; gradients; glow effects;
  serif fonts; custom hex values outside the token palette.
- `transition-all`; animating badges; the placeholder logo's breathing
  animation; rounded corners on the mark's terminals.
- Unlabeled ambition: any future-tense capability without a tier label.
- Translated French (calques from EN, wrong typography, « evidence »,
  « test de pénétration »).
- Scoping the company to Morocco / large enterprises / banks / any single
  market in any copy — the identity is deliberately unscoped.
- Claiming certifications, PASSI qualification, partnerships, operational
  statistics, incidents handled, completed engagements, employees or
  credentials (see §8).

---

## 8. HONEST CLAIMS FACT SHEET (two-column register)

**Rule: a claim is either on the left column verbatim (or a trivially
equivalent paraphrase), or it is forbidden. Nothing in between.**
**Règle : une affirmation est soit dans la colonne de gauche au mot près (ou
paraphrase trivialement équivalente), soit interdite. Rien entre les deux.**

### EN register

| ALLOWED (exact wording) | FORBIDDEN (never, in any form) |
|---|---|
| "mission orchestration implemented and tested" | "we have customers" / "trusted by clients" / customer or partner logos |
| "evidence records with hash verification" | "testimonials" / "case studies" / "success stories" |
| "22 automated tests, 22 passed (2026-11-28)" | "security incidents handled" / "missions delivered to clients" |
| "development-stage; no commercial services offered yet" | "completed engagements" / "operational history" / "in production" |
| "built by HarchCorp; first business of the holding" | "certifications" / "PASSI qualification" (open decision) / "ISO-certified" / "audited" (in the assurance sense) |
| "AI-native security platform R1 — foundation release" | "partnerships" / "technology partners" / "backed by [vendor]" |
| "Model Gateway with provider registry, policy evaluation, budgets, usage accounting" | "operational statistics" / "uptime" / "SLA" / response-time claims |
| "mock inference provider enabled; GLM connector disabled awaiting contractual clearance" | "powered by GLM" / "running GLM in production" (connector is disabled) |
| "RBAC with 5 operator roles; separation of duties; self-validation refused structurally" | "our team of experts" / headcount / "senior consultants with X years" (employees don't exist) |
| "tenant isolation tested — cross-tenant reads fail closed" | "protecting organizations worldwide" (implies operations) |
| "no silent failover — missions pause and the pause is recorded (tested)" | "battle-tested" / "proven in the field" |
| "append-only audit trail; every status change recorded" | "award-winning" / "recognized as" / rankings |
| "10 engineering documents + 6 ADRs published" | "revenue" / "funding" / "growth figures" of any kind |
| "browser-verified vertical slice end to end on synthetic data" | "zero-day discoveries" / "vulnerabilities found in client systems" |
| "GLM-first strategy, subject to contractual validation" | "official reseller" / "authorized partner of" any vendor |
| "One identity, many entry points: any market, any client size, any geography" (positioning, not an operational claim) | pricing, launch dates, incorporation details, hosting/data-residency commitments (all open founder decisions) |

### FR miroir (extraits à employer au mot près)

| AUTORISÉ (formulation exacte) | INTERDIT (jamais, sous aucune forme) |
|---|---|
| « l'orchestration de mission est implémentée et testée » | « nous avons des clients » / « ils nous font confiance » |
| « fiches de preuve vérifiées par empreinte » | « témoignages » / « études de cas » / « réussites » |
| « 22 tests automatisés, 22 réussis (28 novembre 2026) » | « incidents traités » / « missions livrées à des clients » |
| « en phase de développement — aucun service commercial proposé » | « en production » / « historique opérationnel » |
| « construit par HarchCorp — première entreprise du holding » | « certifié » / « qualification PASSI » / « ISO » |
| « fournisseur d'inférence simulé actif ; connecteur GLM désactivé en attente de validation contractuelle » | « propulsé par GLM » / « GLM en production » |
| « cloisonnement des clients testé — les lectures inter-clients échouent » | « protégeons des organisations dans le monde entier » |
| « aucune fuite silencieuse — les missions se mettent en pause et la pause est consignée (testé) » | « éprouvé sur le terrain » / « battle-tested » |
| « piste d'audit en ajout seul » | « primé » / « reconnu comme » / classements |
| « Une seule identité, de nombreux points d'entrée » (positionnement, pas une affirmation opérationnelle) | tarifs, dates de lancement, structure juridique (décisions ouvertes du fondateur) |

---

## 9. BRAND ARCHITECTURE (Harch Security ↔ HarchCorp)

**Model: endorsed-brand ("branded house").** HarchCorp is the holding and
reputation owner; Harch Security is its first business. The subsidiary has
its own full identity (mark, accent, signature) and is explicitly endorsed by
the parent — never anonymous, never absorbed.

**9.1 "Back to Harch Corp" link convention (implemented in `footer.tsx`,
keep as law).**
- Exact label: "← Back to Harch Corp" (`BackToHarchCorp` component),
  neutral-500 text, hover neutral-900, opens the parent organization.
- Placement: footer nav, last position, on every page of every subsidiary —
  the convention is the architecture made visible: one click back to the
  house. Sibling subsidiaries must reuse the identical label so the family
  reads as one system.
- French sites use the English label as-is (proper navigation convention,
  the parent's name is a proper noun) — or « ← Retour à Harch Corp » only if
  the parent later mandates FR navigation.

**9.2 "HARCH SECURITY" badge convention.**
- The badge (SiteBadge/DarkBadge pill, accent dot, uppercase tracking-wider)
  always reads the full name "HARCH SECURITY" (FR surfaces keep the same
  badge text — the brand name is not translated).
- The badge identifies the site/surface; the wordmark+mark is the signature.
  Never swap: badge in header, mark in footer/lockups.
- Tier badges ("DEVELOPMENT-STAGE" / « EN PHASE DE DÉVELOPPEMENT ») sit next
  to the name badge while true — the badge system carries the honesty
  architecture.

**9.3 Shared DNA rules (inherited from the Harch brand system v2 — apply to
all subsidiaries, deviation forbidden).**
- Neutral monochrome surfaces; emerald-500 is the CTA color on every page of
  every subsidiary (the unifying green thread).
- Inter for prose, Space Mono for data; no serif, no custom hex.
- Alternating light/dark sections, generous spacing, cards `rounded-2xl
  border p-8`, badges full-round with accent dot.
- Tesla-style interactive section mandate on every subsidiary site.
- Uppercase badges/tracking conventions as specified in §5.4–§6.1.

**9.4 Subsidiary-owned DNA (Harch Security only, per ADR-006).**
- **Sky-500** accent (labels, stats, icons, hovers, thin accent bars — never
  CTA, never borders of body text). Siblings own other accents (Water
  cyan-500, Technology blue-500, Intelligence violet-500) — no sharing, no
  borrowing.
- **Crosshair grid** signature — unique to Security; other subsidiaries use
  scanlines/circuit traces. The crosshair may never migrate to the parent's
  own surfaces; the parent stays signature-neutral.
- Security's terminology table (§2.4) and honesty-tier vocabulary may be
  adopted by siblings only if they adopt the discipline with it.

**9.5 Parent–child size etiquette.**
- The subsidiary mark is never smaller than the parent mark when both
  appear; the parent appears only in footer/parent-link contexts (tile +
  "a HarchCorp company" line), never as a co-equal lockup.
- Legal line everywhere: "Harch Security — a HarchCorp company." (footer
  convention, already implemented — preserve verbatim, EN on EN sites, FR
  mirror on FR sites: « Harch Security — une entreprise de HarchCorp. »).

**9.6 Founder-rooted, internationally open.**
- Company narrative may state: built by HarchCorp; founder Amine Harch el
  korlane; Morocco-rooted with international ambition. It must never state
  (or imply) that the business is restricted to Morocco, to large
  enterprises, to banks, or to any single market or client category —
  "one identity, many entry points" is an architectural rule, not just a
  slogan.

---

## Annex — file inventory (what this document is)

- Path: `docs/research/06-brand-identity.md` — research/design specification.
- No source code, tokens, components or pages were modified. Sections 5–6
  are direction specs for future artwork tasks; §8 wording register is
  normative for copywriters; all factual claims trace to
  `docs/00,02,07,08,10` and ADR-006.
- The document is bilingual by rule: EN is the reference language; FR
  sections are native French, not translations, per §2.2.

---

## 10 — Chantier 55 addendum: the post-quantum identity layer (2026-12-06)

### 10.1 The decision — PQC-first

The site's center of gravity is now post-quantum cryptography. This is an
identity decision, not a content decision: the homepage, the navigation and
the meta identity all lead with the cryptographic transition; the seven-domain
security program remains, explicitly positioned as the secondary layer
("Post-quantum is the subject; it is not the whole of security"). The
homepage hero states the position in three words: POST-QUANTUM SECURITY,
ENGINEERED — the engineering register of §1.4 (sliders toward "engineered /
measured"), the honesty rules of §3.4 applied unchanged (every claim still
sourced, no invented clients, no fabricated track record).

### 10.2 The mark — « Lattice-H » (implemented, replaces « Signal »)

The v22 « Signal » mark (sonar arcs + orbit + node) was abstract and
interchangeable. The v55 « Lattice-H » mark is ownable and on-subject:

- **The letter H** — for Harch — drawn as two verticals and a crossbar,
  rounded caps, stroke 2.7 units on a 32-unit viewBox. Legible at 16 px
  (favicon), strong at 2.3 rem (navbar), watermark-scale on the vision
  section.
- **The lattice** — the 3×3 grid of points the H is drawn over: the actual
  geometry family (lattices, module lattices) that ML-KEM (FIPS 203) and
  ML-DSA (FIPS 204) compute over. The mark is not a decorated shield or a
  padlock; it is the mathematics, drawn.
- **The accent node** — the ninth lattice point, the center of the
  crossbar, as a rotated square (the harmattan ■ at 45°). Monochrome
  currentColor everywhere else; the node alone takes the scene tint
  (`--sig-node`) and the breathing animation, exactly as before.
- **Motion** — the eight lattice points shimmer in a slow stagger
  (7.5 s cycle, 0.9 s offsets), the node breathes (4.6 s). No orbit, no
  sonar gimmick; reduced-motion respected.

Wordmark unchanged: Harch Security, Figtree 600, `Harch` + lighter `Security`.

### 10.3 Assets regenerated

- `favicon.svg` — ink tile (#0c0c0c, rx 5), ivory lattice H, acid node
  (#fcff55 — the CTA accent, §1 of the v23 rules: acid is reserved for the
  action layer, and favicon is the brand's action surface).
- `og-default.png` — 1200×630 regenerated (`scripts/gen_og_default.py`):
  ink ground, Lattice-H at 9.2 px/unit left, HARCH SECURITY wordmark,
  acid mono tagline « POST-QUANTUM CRYPTOGRAPHY, ENGINEERED END TO END »,
  FIPS 203 · 204 · 205 — NIST IR 8547 — free TLS scan line, lattice
  texture in the right margin.
- In-page `logo_svg()` (template.py) — same geometry, currentColor +
  scene-tinted node; used by navbar, vision watermark and join band.

### 10.4 Identity consequences (EN/FR parity maintained)

- Navbar: « Post-Quantum / Post-quantique » is the first item (two-column
  mega: Learn/Act), ahead of Products; Services moved into the Resources
  mega (footer unchanged).
- Home title/meta: « Post-quantum cryptography, engineered | Harch
  Security » / « Cryptographie post-quantique, conçue avec rigueur | ... ».
- The tagline registers of §2.4 gain the PQC-first variants: engineered /
  conçue avec rigueur; sourced / sourcée; the published record / le
  registre publié.

## 11 — Chantier 56 addendum: the mark goes « Lattice-Dots H » (2026-12-06)

### 11.1 The decision — the H written in light, not in strokes

Founder direction (session 13): try a Tailscale-style dot-grid mark —
nine dots, the letter H carried only by which dots are lit. The v56
« Lattice-Dots H » replaces the v55 stroke-H on the same 3×3 lattice:

- **Nine dots** on the 32-unit viewBox (positions 7/16/25, the same
  lattice geometry). No strokes, no diamond, no accent node.
- **Seven dots form the H** — both stems (3 + 3) and the crossbar's
  center dot — radius 2.8, full currentColor. The letter is written
  only by light and position: nothing else distinguishes those dots.
- **Two dots stay faint** — top-center and bottom-center (the two
  positions the letter does not use), radius 1.7, opacity .3. They keep
  the lattice readable without competing with the H.
- **Monochrome everywhere** — every dot is currentColor; the mark works
  unchanged on ink (ivory dots) and on paper (ink dots). The v55
  scene-tinted center node (`--sig-node`) is retired: the direction is
  a calm, minimalist, monochrome H; scene tints continue to live only
  in hover glows and aurora backgrounds (`--acc-rgb`).
- **Motion — one calm wave**: the seven H dots breathe in sequence
  (7 s cycle, .35 s offsets — left stem top→bottom, crossbar center,
  right stem bottom→top; opacity .82→1, scale 1→1.07). The two faint
  dots shimmer barely (11 s, opacity .3→.18). Reduced-motion respected
  (global animation kill already in place). The wave is slow enough to
  read as breathing, not blinking — verified frame-by-frame (VLM).

### 11.2 Assets regenerated

- `favicon.svg` — ink tile (#0c0c0c, rx 5), seven ivory dots + two
  faint dots; no accent color at all.
- `og-default.png` — 1200×630 regenerated (`scripts/gen_og_default.py`):
  same composition (ink ground, mark left, HARCH SECURITY wordmark, mono
  tagline « POST-QUANTUM CRYPTOGRAPHY, ENGINEERED END TO END », FIPS
  203 · 204 · 205 — NIST IR 8547 — free TLS scan, lattice texture
  right); the acid tagline of v55 becomes ivory (the action-accent no
  longer lives in the brand surface), the mark is the nine-dot H.
- In-page `logo_svg()` (template.py) — same geometry, currentColor;
  used by navbar, vision watermark, join band, footer.

### 11.3 Validation (2026-12-06)

Build 328 pages / sitemap 326 / 0 duplicate; `test_build.sh` 11/11
URLs; e2e 29/29 (a pre-existing honeypot regression was found and
fixed during this chantier — the fake-success path was leaking the
real mailto address into the DOM since the chantier-51 template
change; the committed e2e expectation « m == '#' » is green again).
VLM QA five passes, all PASS: mark zoom (H reads, monochrome — the
gold center dot found in pass 1 was the retired scene tint, fixed),
light background (ink dots, high contrast), favicon tile, in-context
nav 1440/390 + footer (sizing, alignment, no layout damage), and the
three-frame wave check (calm, H legible throughout, no flicker).

## 12 — Chantier 57 addendum: the complete logo system (2026-12-06)

### 12.1 The variants (all generated from one geometry)

Every asset is generated by `scripts/gen_brand_icons.py` from the single
approved geometry (viewBox 32, positions 7/16/25, H dots r 2.8, faint
dots r 1.7 / opacity .3). No hand-drawn variants, no drift.

| Asset | Purpose | Background | Dots |
|---|---|---|---|
| `favicon.svg` (root) | browser tab, modern | ink tile #0c0c0c, rx 5 | ivory |
| `favicon-32.png` / `favicon-16.png` (root) | PNG fallbacks | ink tile | ivory |
| `apple-touch-icon.png` (= 180 px, root) | iOS home screen | ink tile, full bleed | ivory |
| `assets/apple-touch-icon-180-white.png` | light-context use | paper tile #f6f4ef | ink #1a1815 |
| `assets/icon-192.png` / `icon-512.png` | PWA icons, maskable | ink tile, safe zone 80 % | ivory |
| `assets/mark-dark.svg` | symbol alone, dark surfaces | none | ivory |
| `assets/mark-light.svg` | symbol alone, light surfaces | none | ink |
| `assets/mark-mono.svg` | symbol alone, inherits color | none | currentColor |
| `assets/lockup-dark.svg` / `lockup-light.svg` | horizontal lockup (docs, decks) | none | ivory / ink |

The lockups embed the Figtree wordmark as vector paths (weight 600
« Harch » + weight 400 « Security » at .82 opacity, cap height 12.4/32 of
the symbol, gap 11 u) — they render identically everywhere, no font
dependency.

### 12.2 Small-size rule

Below 24 px the two faint dots disappear into anti-aliasing noise and
the full grid muddies the H. The 16 px favicon therefore shows the seven
H dots only, enlarged ×1.18 — the letter stays readable in a browser tab.
The 32 px and larger sizes keep the complete nine-dot grid.

### 12.3 Usage rules

- **Clear space**: half a dot-cell (4.5 u) on every side of the symbol;
  one full cell (9 u) between the symbol and any other element.
- **Minimum sizes**: symbol 16 px (use the small variant below 24 px);
  lockup 96 px wide. Below 96 px, use the symbol alone.
- **Color**: monochrome only — ivory on ink, ink on paper, or
  currentColor. No scene tints, no gradients, no shadows on the mark.
- **Do not**: rotate, outline, re-space the dots, recolor individual
  dots, place on photography without a solid backing tile.

### 12.4 Wiring

`_head()` now declares the full icon set in order: SVG favicon → PNG 32
→ PNG 16 → apple-touch-icon 180. `build_site.py` copies the root PNGs
(favicon-16/32, apple-touch-icon.png) and the assets set (PWA icons,
marks, lockups, white tile). `test_build.sh` fails if any of the 12
brand URLs (11 generated files + favicon.svg) is missing from `dist/`
or the apple-touch link is absent from the built head. Production
parity for all 12 URLs is reproducible from `qa/chantier57/VERIFICATION.md`
(md5 + one-line curl commands).
