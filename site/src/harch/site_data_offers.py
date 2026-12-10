# -*- coding: utf-8 -*-
"""Harch Security — Chantier 35 : offre commerciale d'évaluation PQC.

Fixed-fee productized assessments, EN/FR. Figures are published fixed fees
(euros, VAT excluded) for scoped engagements — deliberately entry-priced
for a young operator building a verifiable track record; each fee states
what it includes and what it does not. No invented customers, track record
or certifications (honesty policy, ecosystem-wide).
"""

# ---------------------------------------------------------------------------
# Offre d'évaluation PQC — trois niveaux à tarif publié
# ---------------------------------------------------------------------------
PQC_ASSESS = {
 "en": dict(
   eyebrow="Fixed-fee assessment",
   title="Post-Quantum Exposure Assessment",
   claim="A fixed-fee, fixed-scope cryptographic review — the two things every migration plan starts with, delivered in three weeks.",
   intro="NIST IR 8547 deprecates every quantum-vulnerable public-key algorithm after 2030, and disallows them after 2035 — at any key size. Most organizations do not know where RSA, ECC and pre-shared TLS certificates actually sit in their estate. This assessment answers that question on a defined scope, with a written report you can hand to your leadership, your auditor or your regulator. The fee is published below: no scoping call required to know what it costs.",
   status_t="Scoped engagements — delivered today",
   status_d=("These are engagements we deliver now, on a scope and schedule defined in writing. "
             "The automated discovery platform behind the methodology (Harch CryptoMap) is a laboratory "
             "prototype in development; assessments are performed by our engineers, by hand, on the "
             "authorized scope. No client track record is claimed until engagements exist."),
   currency="€",
   vat_note="All fees are fixed and published, VAT excluded. Each tier states exactly what it includes — and what it does not. Nothing is billed that is not in the scope signed before work starts.",
   tiers=[
     ("Baseline", "€1,900", "One internet-facing perimeter",
      "The cryptographic exposure of one externally reachable perimeter: TLS endpoints, certificate chains, protocol versions and key sizes — scored against the NIST IR 8547 schedule.",
      ("3 business days on site or remote",
       ["External scan window of one perimeter (authorized in writing)",
        "TLS endpoints, cipher suites, key sizes and certificate chains inventoried",
        "Scored against NIST IR 8547 deprecation and disallowance dates",
        "Written findings report with a remediation sequence"])),
     ("Estate", "€4,900", "One infrastructure scope",
      "The cryptographic inventory of one defined infrastructure scope: services, certificates, algorithm usage and dependency edges — ranked by data sensitivity and confidentiality lifetime.",
      ("2–3 weeks, remote",
       ["Scoping workshop: crown-jewel data flows and confidentiality horizons",
        "Cryptographic inventory on the authorized scope (algorithms, key sizes, certificates, protocol versions)",
        "Risk ranking by data sensitivity, confidentiality lifetime and replacement complexity",
        "Migration priorities aligned with NIST IR 8547 and FIPS 203/204/205",
        "Written report: inventory, exposure, priorities and a sequenced roadmap"])),
     ("Regulated", "€12,500", "One regulated estate",
      "For estates with compliance obligations: adds governance evidence and dependency graph analysis, mapped to the frameworks your operations must evidence (DORA, CNSA 2.0 timelines, NIST CSF).",
      ("4–6 weeks, remote and on-site",
       ["Everything in the Estate tier",
        "Cryptographic dependency graph: what breaks when a root of trust migrates",
        "Control mapping to the frameworks your operations must evidence",
        "Executive briefing for leadership and audit-ready documentation",
        "90 days of follow-up questions on the report, included"])),
   ],
   cred_note="Why the fees are lower than the big consultancies: these are published fixed fees for a young operator building a verifiable track record — every tier above is the same methodology, documented on this site, that our engineers run. What we will not do is quote low and discover scope later: the scope of each tier is the scope that is signed.",
   engage_t="How a fixed fee works here",
   engage=[
     "You pick the tier that matches your scope — or write to us and we tell you which one it is.",
     "We send the written scope for that tier: inclusions, exclusions, schedule, and the authorization to sign.",
     "The fee is the published fee. No scoping fee, no discovery phase billed separately.",
     "If the work reveals the scope is genuinely larger, we say so before invoicing anything further — never after.",
   ],
   benchmarks_t="How these fees compare",
   benchmarks=[
     "Big-firm quantum readiness assessments run $500K–$1M over ~6 months (published comparisons) — built for large enterprises, not mid-market estates.",
     "Fixed-fee PQC assessments from specialist boutiques publish $6,500–$27,500 tiers; commodity gap assessments start under $2,000.",
     "Our tiers sit at the entry of that honest range: same methodology, delivered by our engineers, with the scope in writing before any invoice.",
   ],
   faq=[
     ("Why do you publish prices when most firms do not?", "Because a first engagement should be decidable without a sales cycle. The scope of each tier is defined enough that an honest fixed fee is possible — and a published fee is a commitment we can be held to."),
     ("Is this the same as the Post-Quantum Readiness Review service?", "Yes — the Baseline and Estate tiers are the fixed-fee form of the Post-Quantum Readiness Review, with the scope pre-set instead of negotiated. The service page documents the full methodology; this page is the fastest way to buy it."),
     ("Can the fee be credited toward further work?", "Yes. If a tier leads to a migration or managed engagement within 60 days, the full assessment fee is credited to that engagement's first invoice — the assessment then costs you nothing on top."),
     ("Do you break or stress any cryptography?", "No. This service is defensive: inventory, exposure ranking and roadmap. We do not attempt to break, stress or weaken any cryptographic mechanism — that boundary is part of the written scope."),
     ("What do you need from us to start?", "A written authorization defining the systems and networks in scope, named system owners available for validation, and a view of the data whose confidentiality must outlive 2030."),
     ("What happens after the report?", "The report's roadmap is yours to execute with anyone — us, your teams or a third party. We are glad to continue (migration projects, managed readiness), and equally glad to hand over a report that stands on its own."),
   ],
 ),
 "fr": dict(
   eyebrow="Évaluation à tarif fixe",
   title="Évaluation d'exposition post-quantique",
   claim="Une revue cryptographique à tarif et périmètre fixes — les deux points de départ de tout plan de migration, livrés en trois semaines.",
   intro="Le rapport NIST IR 8547 déprécie tous les algorithmes à clé publique vulnérables après 2030, et les interdit après 2035 — quelle que soit la taille de clé. La plupart des organisations ne savent pas où se trouvent réellement RSA, l'ECC et les certificats TLS dans leur parc. Cette évaluation répond à cette question sur un périmètre défini, avec un rapport écrit à remettre à votre direction, votre auditeur ou votre régulateur. Le tarif est publié ci-dessous : pas besoin d'un appel de cadrage pour connaître le prix.",
   status_t="Engagements à périmètre — livrés aujourd'hui",
   status_d=("Ce sont des engagements que nous livrons dès maintenant, sur un périmètre et un calendrier "
             "définis par écrit. La plateforme de découverte automatisée derrière la méthodologie "
             "(Harch CryptoMap) est un prototype de laboratoire en développement ; les évaluations sont "
             "réalisées par nos ingénieurs, à la main, sur le périmètre autorisé. Aucun historique client "
             "n'est revendiqué avant que des engagements existent."),
   currency="€",
   vat_note="Tous les tarifs sont fixes et publiés, hors TVA. Chaque niveau indique précisément ce qu'il inclut — et ce qu'il n'inclut pas. Rien n'est facturé hors le périmètre signé avant le début du travail.",
   tiers=[
     ("Baseline", "1 900 €", "Un périmètre exposé à Internet",
      "L'exposition cryptographique d'un périmètre accessible depuis Internet : points de terminaison TLS, chaînes de certificats, versions de protocoles et tailles de clé — notés au regard du calendrier NIST IR 8547.",
      ("3 jours ouvrés, sur site ou à distance",
       ["Fenêtre de scan externe d'un périmètre (autorisée par écrit)",
        "Points de terminaison TLS, suites cryptographiques, tailles de clé et chaînes de certificats inventoriés",
        "Notation au regard des dates de dépréciation et d'interdiction NIST IR 8547",
        "Rapport écrit de constats avec une séquence de remédiation"])),
     ("Estate", "4 900 €", "Un périmètre d'infrastructure",
      "L'inventaire cryptographique d'un périmètre d'infrastructure défini : services, certificats, usages d'algorithmes et arêtes de dépendance — classés par sensibilité des données et durée de confidentialité.",
      ("2–3 semaines, à distance",
       ["Atelier de cadrage : flux de données critiques et horizons de confidentialité",
        "Inventaire cryptographique sur le périmètre autorisé (algorithmes, tailles de clé, certificats, versions de protocoles)",
        "Classement des risques par sensibilité des données, durée de confidentialité et complexité de remplacement",
        "Priorités de migration alignées sur NIST IR 8547 et FIPS 203/204/205",
        "Rapport écrit : inventaire, exposition, priorités et feuille de route séquencée"])),
     ("Regulated", "12 500 €", "Un parc régulé",
      "Pour les parcs sous obligations de conformité : ajoute les preuves de gouvernance et l'analyse du graphe de dépendances, alignées sur les référentiels que vos opérations doivent prouver (DORA, calendriers CNSA 2.0, NIST CSF).",
      ("4–6 semaines, à distance et sur site",
       ["Tout le niveau Estate",
        "Graphe de dépendances cryptographiques : ce qui casse quand une racine de confiance migre",
        "Mapping des contrôles vers les référentiels que vos opérations doivent prouver",
        "Briefing exécutif pour la direction et documentation prête pour l'audit",
        "90 jours de questions de suivi sur le rapport, inclus"])),
   ],
   cred_note="Pourquoi ces tarifs sont inférieurs à ceux des grands cabinets : ce sont des tarifs fixes publiés par un opérateur jeune qui construit un historique vérifiable — chaque niveau ci-dessus applique la même méthodologie, documentée sur ce site, que nos ingénieurs exécutent. Ce que nous ne ferons pas : chiffrer bas puis découvrir le périmètre ensuite. Le périmètre de chaque niveau est le périmètre signé.",
   engage_t="Comment se passe un tarif fixe ici",
   engage=[
     "Vous choisissez le niveau qui correspond à votre périmètre — ou vous nous écrivez et nous vous disons lequel c'est.",
     "Nous envoyons le périmètre écrit du niveau : inclusions, exclusions, calendrier et autorisation à signer.",
     "Le tarif est le tarif publié. Pas de frais de cadrage, pas de phase de découverte facturée à part.",
     "Si le travail révèle un périmètre réellement plus large, nous le disons avant de facturer quoi que ce soit de plus — jamais après.",
   ],
   benchmarks_t="Comment ces tarifs se comparent",
   benchmarks=[
     "Les évaluations de préparation quantique des grands cabinets courent à 500–1 000 k$ sur ~6 mois (comparaisons publiées) — pensées pour les grandes entreprises, pas pour les parcs intermédiaires.",
     "Les évaluations PQC à tarif fixe de boutiques spécialisées publient des niveaux à 6 500–27 500 $ ; les évaluations d'écart de base commencent sous 2 000 $.",
     "Nos niveaux se situent à l'entrée de cette plage honnête : même méthodologie, livrée par nos ingénieurs, avec le périmètre par écrit avant toute facture.",
   ],
   faq=[
     ("Pourquoi publiez-vous des tarifs quand la plupart des cabinets ne le font pas ?", "Parce qu'un premier engagement doit pouvoir se décider sans cycle commercial. Le périmètre de chaque niveau est suffisamment défini pour qu'un tarif fixe honnête soit possible — et un tarif publié est un engagement auquel on peut nous tenir."),
     ("Est-ce la même chose que la Revue de préparation post-quantique ?", "Oui — les niveaux Baseline et Estate sont la forme à tarif fixe de la Revue de préparation post-quantique, avec le périmètre pré-établi plutôt que négocié. La page du service documente la méthodologie complète ; cette page-ci est le chemin le plus rapide pour l'acheter."),
     ("Le tarif peut-il être crédité sur des travaux ultérieurs ?", "Oui. Si un niveau conduit à un engagement de migration ou géré sous 60 jours, le tarif d'évaluation complet est crédité sur la première facture de cet engagement — l'évaluation ne vous coûte alors rien de plus."),
     ("Cassez-vous ou éprouvez-vous la cryptographie ?", "Non. Ce service est défensif : inventaire, classement d'exposition et feuille de route. Nous ne tentons pas de casser, éprouver ou affaiblir un mécanisme cryptographique — cette frontière fait partie du périmètre écrit."),
     ("Que vous faut-il pour commencer ?", "Une autorisation écrite définissant les systèmes et réseaux concernés, des propriétaires de systèmes nommés disponibles pour la validation, et une vue des données dont la confidentialité doit dépasser 2030."),
     ("Que se passe-t-il après le rapport ?", "La feuille de route du rapport est à vous : exécutable avec n'importe qui — nous, vos équipes ou un tiers. Nous sommes heureux de continuer (projets de migration, préparation gérée) et tout autant de remettre un rapport qui se tient seul."),
   ],
 ),
}
