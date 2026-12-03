# -*- coding: utf-8 -*-
"""Harch Security — Chantier 30 : Harch Cryptographic Intelligence.

Données de la branche de spécialisation « Cryptographic Intelligence &
Post-Quantum Readiness » — page hub de la division.

Aucun fait inventé : chaque date citée provient d'une publication publique
vérifiable — FIPS 203/204/205 (NIST, août 2024), sélection HQC (NIST, mars
2025), Executive Order 14412 (22 juin 2026), OMB M-26-15 (24 juin 2026),
NIST IR 8547 final (27 octobre 2026). La branche est présentée avec son
statut réel : en ingénierie, prototype de laboratoire pour Harch CryptoMap,
engagements en pilotes à périmètre défini.
"""

CRYPTO = {
 "en": dict(
   eyebrow="Specialized branch",
   title="Cryptographic Intelligence",
   claim=("Know where cryptography sits in your infrastructure, what depends "
          "on it, and how to replace it — before the deadlines replace it for you."),
   status_k="Status",
   status_t="In development — specialized branch",
   status_d=("This branch is in engineering: the methodology is built on NIST's "
             "published transition guidance, the first inventory engine (Harch CryptoMap) "
             "is a laboratory prototype, and engagements run as scoped pilots. "
             "Nothing on this page describes an operating commercial service."),
   why_k="Why this branch, why now",
   why_t="The transition has dates now",
   why_p1=("On October 27, 2026, NIST published the final version of NIST IR 8547, "
           "“Transition to Post-Quantum Cryptography Standards”. It sets a firm schedule: "
           "every quantum-vulnerable public-key algorithm — RSA, ECDSA, EdDSA and (EC)DH, "
           "at any key size — is deprecated after 2030 and disallowed under NIST standards "
           "after 2035. United States federal high-value assets and high-impact systems face "
           "earlier obligations: post-quantum key establishment by December 31, 2030 and "
           "digital signatures by December 31, 2031, under Executive Order 14412 and OMB "
           "memorandum M-26-15."),
   why_p2=("NIST and OMB both name the same starting point, and it is not mathematics: "
           "it is discovery. Most organizations do not know where their cryptography is. "
           "Certificates are the visible part; embedded keys, vendor appliances, "
           "code-signing pipelines, SSO tokens and encrypted archives are not. This branch "
           "exists to turn that unknown into an inventory, a risk ranking and a migration plan."),
   axes_k="The branch",
   axes_t="Six working areas, one discipline",
   axes_s=("Research, discovery, risk and migration — a branch of specialization, "
           "not a feature page."),
   axes=[
     ("Cryptographic Asset Discovery",
      "Build a defensible inventory of algorithms, key sizes, certificates, protocols and "
      "cryptographic dependencies across an authorized infrastructure — the map everything "
      "else depends on."),
     ("Cryptographic Risk Engine",
      "Rank exposures by what actually matters: the algorithm and key size in use, the "
      "sensitivity of the data protected, how long that data must stay confidential, and "
      "the technical dependencies that make replacement hard."),
     ("Post-Quantum Readiness",
      "Assess an organization's preparation against the published transition — NIST IR 8547, "
      "the FIPS 203/204/205 standards and the 2030–2035 schedule — with priorities, not panic."),
     ("Cryptographic Agility",
      "Design architectures where cryptographic mechanisms can be replaced without rebuilding "
      "the systems around them: abstraction layers, certificate lifecycles, negotiated "
      "protocols, hybrid modes."),
     ("Research Laboratory",
      "Study the mathematical foundations — RSA and factorization, the Riemann landscape, "
      "Shor's algorithm, lattice-based candidates — in an isolated experimental environment. "
      "Research output is published as research, never marketed as attack capability."),
     ("Enterprise Reporting",
      "Produce what a security leader can act on and archive: inventory, exposure, priorities, "
      "dependencies, recommendations and a tracked migration roadmap."),
   ],
   map_k="Internal product",
   map_t="Harch CryptoMap",
   map_s="Concept — in development, laboratory prototype.",
   map_intro=("One instrument to answer the questions every board will ask between now and 2035. "
              "A laboratory prototype (v0) already runs — in a dedicated repository, tested by "
              "continuous integration at every change: it inventories certificates, TLS endpoints, "
              "tokens and code references, ranks the risks, and exports a board-ready report — "
              "in the branch's laboratory only, never as a deployed product."),
   map_qs=[
     "Where is cryptography used in our infrastructure?",
     "Which systems depend on RSA or ECC today?",
     "Which components are affected by the post-quantum transition?",
     "Which risks must be treated first — and why?",
     "How do we plan, execute and track the migration?",
   ],
   map_scope_t="What the inventory covers",
   map_scope=[
     "Algorithms and key sizes, including deprecated and non-compliant ones.",
     "TLS certificates, internal PKI and code-signing chains.",
     "Protocols and protocol versions — TLS, SSH, IPsec, VPN.",
     "Cryptographic dependencies in applications, appliances and vendor products.",
     "Data whose confidentiality must outlive 2030 — the harvest-now-decrypt-later horizon.",
   ],
   eco_k="The ecosystem",
   eco_t="Where the engineering lives",
   eco_s=("The branch is built as a dedicated ecosystem — repositories with explicit "
          "boundaries, so the corporate site never ships product internals and research "
          "never mixes with commerce. Every component states its real status."),
   eco_note=("The engine and the application are laboratory prototypes, published for "
             "review — not deployed products. The application and documentation subdomains "
             "are being deployed; the repositories are the source of truth today."),
   eco_items=[
     ("https://github.com/HarchCorp/harch-crypto-engine", "harch-crypto-engine",
      "The discovery and risk engine (Python, v0.2.0): defensive inventory, deterministic "
      "prioritization, board-ready reports. CI-tested on every push.",
      "v0.2.0 · CI green", "ok"),
     ("https://github.com/HarchCorp/harch-cryptomap", "harch-cryptomap",
      "The product application (app.harchsecurity.tech): the dashboard over the laboratory "
      "dataset — exposure KPIs, the justified migration queue, live context tuning, exports.",
      "v0.2.0 · CI green · deployment pending", "pending"),
     ("https://github.com/HarchCorp/harch-crypto-lab", "harch-crypto-lab",
      "The mathematical research laboratory: number theory, quantum algorithm theory, "
      "the standards landscape — structurally separated from the product.",
      "research · non-operational", "ok"),
     ("https://github.com/HarchCorp/harch-crypto-docs", "harch-crypto-docs",
      "The ecosystem's governance: architecture, decision records, the documented risk "
      "methodology, deployment runbooks.",
      "docs.harchsecurity.tech · deployment pending", "pending"),
   ],
   tl_k="Reference dates",
   tl_t="The transition, as published",
   tl_s="Every date below comes from a public document — nothing is projected.",
   timeline=[
     ("Aug 2024 — first standards finalized",
      "NIST publishes FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA): "
      "the first three post-quantum standards."),
     ("Mar 2025 — alternative KEM selected",
      "HQC is selected as an alternative key-encapsulation mechanism, based on different "
      "mathematics from ML-KEM."),
     ("Jun 2026 — federal program launched",
      "Executive Order 14412 (June 22) and OMB memorandum M-26-15 (June 24) set the US "
      "federal migration program and its phases."),
     ("Oct 27, 2026 — NIST IR 8547 final",
      "The final transition report deprecates every quantum-vulnerable public-key algorithm "
      "after 2030 — at any key size — and disallows them after 2035."),
     ("Dec 31, 2030 — federal key establishment",
      "US federal high-value assets and high-impact systems must use post-quantum key "
      "establishment. NIST recommends ML-KEM-768 as the default parameter set; hybrid "
      "modes remain permitted."),
     ("Dec 31, 2031 — federal signatures",
      "The same systems must adopt post-quantum digital signatures — the harder migration, "
      "because it crosses PKI, certificate authorities and every system that verifies."),
     ("After 2035 — disallowed",
      "Quantum-vulnerable public-key cryptography becomes disallowed under NIST standards "
      "and guidelines."),
   ],
   sep_k="Integrity",
   sep_t="Research and commerce, separated by charter",
   sep_p=("The laboratory studies hard mathematical questions. The commercial practice "
          "sells discovery, risk assessment and migration engineering. These are different "
          "activities, and the branch keeps them apart on purpose."),
   sep_rules=[
     "Theoretical research results are never presented as operational attack capabilities.",
     "No claim of having broken, weakened or endangered any deployed cryptosystem is made "
     "or implied — none has been.",
     "Laboratory experiments run in isolated environments, on data we generated, against "
     "systems we built.",
     "Commercial engagements describe what we deliver on the client's own infrastructure, "
     "under written authorization.",
   ],
   crit_k="Success criteria",
   crit_t="What done means",
   crit_s="Seven verifiable criteria — each tracked with its current state.",
   criteria=[
     ("Lab v0 · CI", "A functioning inventory engine — Harch CryptoMap operating on laboratory "
      "infrastructure, in its dedicated repository, tested at every change."),
     ("Done · v0.2.0", "A dependency map: which systems rely on which cryptographic mechanisms — "
      "shipped as the system-level dependency graph in engine v0.2.0: five evidence-derived "
      "edge types, deprecation-impact chains, tested; the graph exports as JSON."),
     ("Lab v0", "A documented, reproducible risk-prioritization engine."),
     ("Documented", "A methodology aligned with the applicable NIST publications — IR 8547 and FIPS 203/204/205."),
     ("Tested 18/18", "A prototype tested on laboratory infrastructure, not on claims."),
     ("Lab v0", "An exportable report a security leader can hand to their board."),
     ("Scoped pilot", "A commercial offer that is real, bounded and honestly described."),
   ],
   engage_k="Start here",
   engage_t="Engage the branch",
   engage_s="Two doors — a scoped readiness review, or a conversation about the program — "
            "and the method behind both.",
   faq=[
     ("Is this about breaking RSA?",
      "No. We do not attempt to break RSA, ECC or any deployed cryptosystem, and this branch "
      "will never claim to. Our subject is defensive: knowing where cryptography is used, "
      "ranking the risk of that dependence, and engineering the transition away from "
      "vulnerable mechanisms. The research laboratory studies the mathematics openly, "
      "as research."),
     ("We are not a US federal agency — do the dates apply to us?",
      "Not directly, but they reach you through your supply chain: vendors selling to the US "
      "government must meet the same FIPS on the same clock, and most national authorities "
      "align on NIST standards. NIST itself positions IR 8547 as a blueprint for "
      "critical-infrastructure operators and other organizations."),
     ("What can we buy today?",
      "Honestly: this branch is in engineering. The Post-Quantum Readiness Review is offered "
      "as a scoped pilot engagement, and Harch CryptoMap is a laboratory prototype in "
      "development. What exists today is the methodology, the team and the discipline — "
      "described exactly as they are."),
     ("Why act before a cryptographically relevant quantum computer exists?",
      "Three reasons: captured traffic can be decrypted later, so long-lived data is already "
      "at risk; the migration itself takes years across PKI, appliances and supply chains; "
      "and the 2030 deprecation date is fixed regardless of when such a machine arrives."),
     ("What is cryptographic agility?",
      "The ability to replace a cryptographic mechanism without rebuilding the system around "
      "it — through abstraction layers, automated certificate lifecycles, protocol "
      "negotiation and hybrid modes such as ML-KEM combined with ECDH, which NIST "
      "explicitly permits during the transition."),
     ("Which frameworks do you follow?",
      "The methodology is aligned with the applicable NIST publications — FIPS 203, 204, 205 "
      "and IR 8547 — and tracks the OMB M-26-15 phase model. Where a client must satisfy "
      "another authority, the inventory and roadmap are structured to map onto those "
      "frameworks too."),
   ],
   related_t="Related references",
   meta_desc=("Cryptographic intelligence and post-quantum readiness: inventory, risk, "
              "agility and migration — aligned with NIST IR 8547 and the 2030–2035 transition."),
 ),
 "fr": dict(
   eyebrow="Branche de spécialisation",
   title="Intelligence cryptographique",
   claim=("Savoir où se trouve la cryptographie dans votre infrastructure, ce qui en "
          "dépend, et comment la remplacer — avant que les échéances ne la remplacent "
          "pour vous."),
   status_k="Statut",
   status_t="En développement — branche de spécialisation",
   status_d=("Cette branche est en phase d'ingénierie : la méthodologie s'appuie sur les "
             "publications de transition du NIST, le premier moteur d'inventaire (Harch "
             "CryptoMap) est un prototype de laboratoire, et les engagements se font en "
             "pilotes à périmètre défini. Rien sur cette page ne décrit un service "
             "commercial en exploitation."),
   why_k="Pourquoi cette branche, pourquoi maintenant",
   why_t="La transition a des dates désormais",
   why_p1=("Le 27 octobre 2026, le NIST a publié la version finale du rapport NIST IR 8547, "
           "« Transition to Post-Quantum Cryptography Standards ». Le calendrier est ferme : "
           "tous les algorithmes à clé publique vulnérables aux ordinateurs quantiques — RSA, "
           "ECDSA, EdDSA et (EC)DH, quelle que soit la taille de clé — sont dépréciés après "
           "2030 et interdits au titre des normes NIST après 2035. Les actifs fédéraux "
           "américains à haute valeur et les systèmes à fort impact ont des échéances plus "
           "rapprochées : établissement de clé post-quantique au 31 décembre 2030 et "
           "signatures numériques au 31 décembre 2031, sous l'Executive Order 14412 et le "
           "mémorandum OMB M-26-15."),
   why_p2=("Le NIST et l'OMB désignent le même point de départ — et ce n'est pas les "
           "mathématiques : c'est la découverte. La plupart des organisations ne savent pas "
           "où se trouve leur cryptographie. Les certificats en sont la partie visible ; les "
           "clés embarquées, les appliances fournisseurs, les chaînes de signature de code, "
           "les jetons SSO et les archives chiffrées ne le sont pas. Cette branche existe "
           "pour transformer cet inconnu en inventaire, en classement de risques et en plan "
           "de migration."),
   axes_k="La branche",
   axes_t="Six chantiers, une discipline",
   axes_s=("Recherche, découverte, risque et migration — une branche de spécialisation, "
           "pas une page de fonctionnalité."),
   axes=[
     ("Découverte des actifs cryptographiques",
      "Construire un inventaire défendable des algorithmes, tailles de clé, certificats, "
      "protocoles et dépendances cryptographiques d'une infrastructure autorisée — la carte "
      "dont tout le reste dépend."),
     ("Moteur de risque cryptographique",
      "Classer les expositions par ce qui compte vraiment : l'algorithme et la taille de clé "
      "en place, la sensibilité des données protégées, la durée de confidentialité requise, "
      "et les dépendances techniques qui compliquent le remplacement."),
     ("Préparation post-quantique",
      "Évaluer la préparation d'une organisation au regard de la transition publiée — NIST "
      "IR 8547, les normes FIPS 203/204/205 et le calendrier 2030–2035 — avec des priorités, "
      "pas de panique."),
     ("Agilité cryptographique",
      "Concevoir des architectures où les mécanismes cryptographiques se remplacent sans "
      "reconstruire les systèmes autour : couches d'abstraction, cycles de vie des "
      "certificats, négociation de protocoles, modes hybrides."),
     ("Laboratoire de recherche",
      "Étudier les fondements mathématiques — RSA et factorisation, le paysage de Riemann, "
      "l'algorithme de Shor, les candidats à base de réseaux — dans un environnement "
      "expérimental isolé. Les résultats sont publiés comme recherche, jamais commercialisés "
      "comme capacité d'attaque."),
     ("Rapports d'entreprise",
      "Produire ce qu'un responsable sécurité peut actionner et archiver : inventaire, "
      "exposition, priorités, dépendances, recommandations et feuille de route de migration "
      "suivie."),
   ],
   map_k="Produit interne",
   map_t="Harch CryptoMap",
   map_s="Concept — en développement, prototype de laboratoire.",
   map_intro=("Un instrument pour répondre aux questions que chaque comité se posera d'ici 2035. "
              "Un prototype de laboratoire (v0) tourne déjà — dans un dépôt dédié, testé par "
              "intégration continue à chaque changement : il inventorie certificats, endpoints TLS, "
              "jetons et références de code, classe les risques et exporte un rapport pour la "
              "direction — en laboratoire uniquement, jamais comme produit déployé."),
   map_qs=[
     "Où la cryptographie est-elle utilisée dans notre infrastructure ?",
     "Quels systèmes dépendent aujourd'hui de RSA ou de l'ECC ?",
     "Quels composants sont concernés par la transition post-quantique ?",
     "Quels risques traiter en premier — et pourquoi ?",
     "Comment planifier, exécuter et suivre la migration ?",
   ],
   map_scope_t="Ce que couvre l'inventaire",
   map_scope=[
     "Algorithmes et tailles de clé, y compris dépréciés et non conformes.",
     "Certificats TLS, PKI interne et chaînes de signature de code.",
     "Protocoles et versions de protocoles — TLS, SSH, IPsec, VPN.",
     "Dépendances cryptographiques des applications, appliances et produits fournisseurs.",
     "Données dont la confidentialité doit dépasser 2030 — l'horizon du « collecter "
     "aujourd'hui, déchiffrer demain ».",
   ],
   eco_k="L'écosystème",
   eco_t="Là où vit l'ingénierie",
   eco_s=("La branche est construite comme un écosystème dédié — des dépôts à frontières "
          "explicites, pour que le site corporate ne livre jamais d'internals produit et "
          "que la recherche ne se mélange jamais avec le commerce. Chaque composant "
          "affiche son statut réel."),
   eco_note=("Le moteur et l'application sont des prototypes de laboratoire, publiés pour "
             "revue — pas des produits déployés. Les sous-domaines de l'application et de "
             "la documentation sont en cours de déploiement ; les dépôts font foi "
             "aujourd'hui."),
   eco_items=[
     ("https://github.com/HarchCorp/harch-crypto-engine", "harch-crypto-engine",
      "Le moteur de découverte et de risque (Python, v0.2.0) : inventaire défensif, "
      "priorisation déterministe, rapports pour la direction. Testé par CI à chaque changement.",
      "v0.2.0 · CI verte", "ok"),
     ("https://github.com/HarchCorp/harch-cryptomap", "harch-cryptomap",
      "L'application produit (app.harchsecurity.tech) : le tableau de bord sur le jeu de "
      "données de laboratoire — indicateurs d'exposition, file de migration justifiée, "
      "réglage de contexte en direct, exports.",
      "v0.2.0 · CI verte · déploiement en cours", "pending"),
     ("https://github.com/HarchCorp/harch-crypto-lab", "harch-crypto-lab",
      "Le laboratoire de recherche mathématique : théorie des nombres, algorithmes "
      "quantiques, paysage des normes — séparé structurellement du produit.",
      "recherche · non opérationnel", "ok"),
     ("https://github.com/HarchCorp/harch-crypto-docs", "harch-crypto-docs",
      "La gouvernance de l'écosystème : architecture, records de décision, méthodologie "
      "de risque documentée, runbooks de déploiement.",
      "docs.harchsecurity.tech · déploiement en cours", "pending"),
   ],
   tl_k="Dates de référence",
   tl_t="La transition, telle que publiée",
   tl_s="Chaque date ci-dessous provient d'un document public — rien n'est projeté.",
   timeline=[
     ("Août 2024 — premières normes finalisées",
      "Le NIST publie FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) et FIPS 205 (SLH-DSA) : "
      "les trois premières normes post-quantiques."),
     ("Mars 2025 — KEM alternatif sélectionné",
      "HQC est retenu comme mécanisme alternatif d'encapsulation de clé, sur des "
      "mathématiques différentes de ML-KEM."),
     ("Juin 2026 — programme fédéral lancé",
      "L'Executive Order 14412 (22 juin) et le mémorandum OMB M-26-15 (24 juin) fixent le "
      "programme de migration fédéral américain et ses phases."),
     ("27 octobre 2026 — NIST IR 8547 final",
      "Le rapport final de transition déprécie tous les algorithmes à clé publique "
      "vulnérables après 2030 — quelle que soit la taille de clé — et les interdit après "
      "2035."),
     ("31 décembre 2030 — établissement de clé fédéral",
      "Les actifs fédéraux américains à haute valeur et les systèmes à fort impact doivent "
      "utiliser l'établissement de clé post-quantique. Le NIST recommande ML-KEM-768 comme "
      "jeu de paramètres par défaut ; les modes hybrides restent permis."),
     ("31 décembre 2031 — signatures fédérales",
      "Les mêmes systèmes doivent adopter les signatures numériques post-quantiques — la "
      "migration la plus difficile, car elle traverse la PKI, les autorités de certification "
      "et chaque système qui vérifie."),
     ("Après 2035 — interdiction",
      "La cryptographie à clé publique vulnérable aux ordinateurs quantiques devient "
      "interdite au titre des normes et lignes directrices NIST."),
   ],
   sep_k="Intégrité",
   sep_t="Recherche et commerce, séparés par charte",
   sep_p=("Le laboratoire étudie des questions mathématiques difficiles. La pratique "
          "commerciale vend de la découverte, de l'évaluation de risque et de l'ingénierie "
          "de migration. Ce sont des activités distinctes, et la branche les maintient "
          "séparées volontairement."),
   sep_rules=[
     "Les résultats de recherche théorique ne sont jamais présentés comme des capacités "
     "d'attaque opérationnelles.",
     "Aucune affirmation d'avoir cassé, affaibli ou mis en danger un cryptosystème déployé "
     "n'est faite ou suggérée — aucune ne l'a été.",
     "Les expériences de laboratoire tournent en environnements isolés, sur des données que "
     "nous avons générées, contre des systèmes que nous avons construits.",
     "Les engagements commerciaux décrivent ce que nous livrons sur l'infrastructure du "
     "client, sous autorisation écrite.",
   ],
   crit_k="Critères de réussite",
   crit_t="Ce que « terminé » veut dire",
   crit_s="Sept critères vérifiables — chacun suivi dans son état courant.",
   criteria=[
     ("Lab v0 · CI", "Un moteur d'inventaire fonctionnel — Harch CryptoMap opérant sur une "
      "infrastructure de laboratoire, dans son dépôt dédié, testé à chaque changement."),
     ("Fait · v0.2.0", "Une cartographie des dépendances : quels systèmes reposent sur quels mécanismes "
      "cryptographiques — livrée comme graphe de dépendances système dans le moteur v0.2.0 : "
      "cinq types d'arêtes à preuve, chaînes d'impact de dépréciation, testé ; le graphe "
      "s'exporte en JSON."),
     ("Lab v0", "Un moteur de priorisation des risques documenté et reproductible."),
     ("Documentée", "Une méthodologie alignée sur les publications NIST applicables — IR 8547 et FIPS "
      "203/204/205."),
     ("Testé 18/18", "Un prototype testé sur une infrastructure de laboratoire, pas sur des affirmations."),
     ("Lab v0", "Un rapport exportable qu'un responsable sécurité peut présenter à sa direction."),
     ("Pilote cadré", "Une offre commerciale réelle, délimitée et honnêtement décrite."),
   ],
   engage_k="Commencer ici",
   engage_t="Engager la branche",
   engage_s="Deux portes — une revue de préparation à périmètre défini, ou une conversation "
            "sur le programme — et la méthode derrière les deux.",
   faq=[
     ("S'agit-il de casser RSA ?",
      "Non. Nous ne tentons pas de casser RSA, l'ECC ou un cryptosystème déployé, et cette "
      "branche ne le prétendra jamais. Notre sujet est défensif : savoir où la cryptographie "
      "est utilisée, classer le risque de cette dépendance et ingénier la transition vers "
      "d'autres mécanismes. Le laboratoire de recherche étudie les mathématiques ouvertement, "
      "comme recherche."),
     ("Nous ne sommes pas une agence fédérale américaine — les dates nous concernent-elles ?",
      "Pas directement, mais elles vous atteignent par la chaîne d'approvisionnement : les "
      "fournisseurs qui vendent au gouvernement américain doivent satisfaire les mêmes FIPS "
      "sur le même calendrier, et la plupart des autorités nationales s'alignent sur les "
      "normes NIST. Le NIST présente lui-même IR 8547 comme une feuille de route pour les "
      "opérateurs d'infrastructures critiques et les autres organisations."),
     ("Que pouvons-nous acheter aujourd'hui ?",
      "Honnêtement : cette branche est en ingénierie. La revue de préparation post-quantique "
      "est proposée comme engagement pilote à périmètre défini, et Harch CryptoMap est un "
      "prototype de laboratoire en développement. Ce qui existe aujourd'hui, c'est la "
      "méthodologie, l'équipe et la discipline — décrites exactement telles qu'elles sont."),
     ("Pourquoi agir avant qu'un ordinateur quantique pertinent n'existe ?",
      "Trois raisons : le trafic capturé aujourd'hui peut être déchiffré plus tard, donc les "
      "données à longue durée de vie sont déjà exposées ; la migration elle-même prend des "
      "années à travers PKI, appliances et chaînes d'approvisionnement ; et la date de "
      "dépréciation 2030 est fixe, quel que soit le moment où une telle machine arrive."),
     ("Qu'est-ce que l'agilité cryptographique ?",
      "La capacité de remplacer un mécanisme cryptographique sans reconstruire le système "
      "autour — par des couches d'abstraction, des cycles de vie de certificats automatisés, "
      "la négociation de protocoles et des modes hybrides comme ML-KEM combiné à ECDH, que "
      "le NIST autorise explicitement pendant la transition."),
     ("Quels référentiels suivez-vous ?",
      "La méthodologie est alignée sur les publications NIST applicables — FIPS 203, 204, "
      "205 et IR 8547 — et suit le modèle de phases de l'OMB M-26-15. Quand un client doit "
      "satisfaire une autre autorité, l'inventaire et la feuille de route sont structurés "
      "pour s'y cartographier aussi."),
   ],
   related_t="Références associées",
   meta_desc=("Intelligence cryptographique et préparation post-quantique : inventaire, "
              "risque, agilité et migration — alignés sur NIST IR 8547 et la transition "
              "2030–2035."),
 ),
}
