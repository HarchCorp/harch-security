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

# ---------------------------------------------------------------------------
# CHANTIER 118 — le Compte Recensement (Census account) : LE type de compte.
# Un opérateur, un parc, un compteur d'hôtes. Gratuit jusqu'à 5 hôtes
# surveillés, puis 9 €/mois par bloc de 25 hôtes (86 €/an : 2 mois offerts).
# Décision fondateur déléguée à l'ingénieur (« c'est à toi de décider ») —
# tarifs EUR hors TVE, publiés, identiques EN/FR. Le mur est le 6e hôte ;
# aucune fonctionnalité n'est gating — seul le compteur parle.
# ---------------------------------------------------------------------------
CENSUS = {
 "en": dict(
   eyebrow="The one account",
   name="Census account",
   claim=("Every host you scan, its expiry countdown and its post-quantum "
          "verdict — in one table, kept in this browser. The first 5 hosts "
          "are free, forever."),
   price_line="Free up to 5 monitored hosts — then €9/month per block of 25 hosts (€86/year per block, 2 months off). EUR, VAT excluded.",
   wall_t="Your 6th host opens a block",
   wall_d=("You have scanned your free 5. Your estate did not shrink while you "
           "were reading this. One block of 25 hosts costs €9/month — every "
           "feature, every host, no feature gating: the counter is the only wall."),
   wall_cta="See the published prices",
   includes_t="What the account includes — for every host, free or paid",
   includes=[
     ("Expiry countdown, per host", "Days remaining on the certificate chain your visitors actually see — the number the 2 a.m. outage is made of."),
     ("Post-quantum verdict, per host", "Certificate and transport layers classified against the NIST IR 8547 schedule — the same knowledge base as the free scanner."),
     ("Calendar alerts, no mailbox needed", "Export a .ics feed: D-30, D-14, D-7 and D-day land in YOUR calendar (Google, Outlook, Apple) — no server, no email to trust."),
     ("Estate suggestions", "Public certificate logs (crt.sh) suggest subdomains you may not know you own — the census effect, before the spreadsheet does."),
     ("CSV and estate-file export", "Your estate leaves your browser only when you export it — CSV for the audit, a signed estate file to move between machines."),
     ("Estate score", "How many of your hosts sit on public-key cryptography deprecated after 2030 — measured, not guessed."),
   ],
   privacy_t="Where your estate lives — said plainly",
   privacy_d=("The Census account is a local vault in your browser: hosts, scan "
              "results and exports never leave your device unless you explicitly "
              "send them. No password theater: a browser store is not a bank "
              "vault, so we do not pretend otherwise. Creating the account sends "
              "the server one minimal record — your e-mail and the date — used "
              "to reach you when phase 2 (server-side sync and e-mail alerts) "
              "ships. The prices, the URL and the wall do not change when it does."),
   # CHANTIER 122 (fix copy) : la note pointait vers un chemin interne du dépôt
   # (docs/CHANTIER-118/A2Z-MAP.md) — le chemin publié vit sur le site.
   privacy_note="The full lifecycle — free scan to written assessment — is published on /get-started, not hidden.",
   faq=[
     ("Why is there only one account type?", "Because the buyer of a census is one operator with one estate — not a matrix of seats and permissions. One account, one counter, one price: less to explain, less to invoice."),
     ("What happens at the 6th host?", "The counter shows the wall, with the published price. Nothing is cut, nothing is throttled — you decide when the estate is worth 9 €/month."),
     ("Is the local vault real storage?", "It is a real, exportable, importable store on your machine — deliberately local until server-side sync ships (phase 2, documented). We say what it is; privacy-first is a feature, not an apology."),
     ("Do the alerts depend on your servers?", "No. The .ics export puts the reminders in your own calendar — they fire even if every Harch server is down. That is the honest kind of alerting."),
     ("Can an MSP use one Census account for several clients?", "Yes — that is what blocks are for: 15 clients × 5 hosts = 75 hosts = 3 blocks = €27/month. One operator, one counter, every client's certificates."),
   ],
 ),
 "fr": dict(
   eyebrow="Le compte unique",
   name="Compte Recensement",
   claim=("Chaque hôte que vous scannez, son compte à rebours d'expiration et "
          "son verdict post-quantique — dans un seul tableau, gardé dans ce "
          "navigateur. Les 5 premiers hôtes sont gratuits, pour toujours."),
   price_line="Gratuit jusqu'à 5 hôtes surveillés — puis 9 €/mois par bloc de 25 hôtes (86 €/an par bloc, 2 mois offerts). EUR, hors TVE.",
   wall_t="Votre 6e hôte ouvre un bloc",
   wall_d=("Vous avez scanné vos 5 gratuits. Votre parc n'a pas rétréci pendant "
           "cette lecture. Un bloc de 25 hôtes coûte 9 €/mois — toutes les "
           "fonctionnalités, tous les hôtes, aucun gating : le compteur est le "
           "seul mur."),
   wall_cta="Voir les tarifs publiés",
   includes_t="Ce que le compte inclut — pour chaque hôte, gratuit ou payant",
   includes=[
     ("Compte à rebours d'expiration, par hôte", "Les jours restants sur la chaîne de certificats que vos visiteurs voient — le nombre dont sont faites les pannes de 2 h du matin."),
     ("Verdict post-quantique, par hôte", "Couches certificat et transport classées au calendrier NIST IR 8547 — la même base de connaissances que le scanner gratuit."),
     ("Alertes calendrier, sans boîte mail", "Exportez un flux .ics : J-30, J-14, J-7 et J-J atterrissent dans VOTRE calendrier (Google, Outlook, Apple) — sans serveur, sans email à qui faire confiance."),
     ("Suggestions de parc", "Les journaux publics de certificats (crt.sh) suggèrent des sous-domaines que vous ne savez peut-être pas posséder — l'effet recensement, avant le tableur."),
     ("Export CSV et fichier de parc", "Votre parc ne quitte votre navigateur que si vous l'exportez — CSV pour l'audit, un fichier de parc signé pour passer d'une machine à l'autre."),
     ("Score du parc", "Combien de vos hôtes reposent sur de la cryptographie à clé publique dépréciée après 2030 — mesuré, pas deviné."),
   ],
   privacy_t="Où vit votre parc — dit sans détour",
   privacy_d=("Le Compte Recensement est un coffre local dans votre navigateur : "
              "hôtes, résultats de scan et exports ne quittent jamais votre "
              "appareil sans votre geste explicite. Pas de théâtre du mot de "
              "passe : un stockage de navigateur n'est pas un coffre-fort de "
              "banque, alors nous ne faisons pas semblant. La création de compte "
              "envoie au serveur un enregistrement minimal — votre e-mail et la "
              "date — utilisé pour vous prévenir quand la phase 2 (synchronisation "
              "serveur et alertes email) arrive. Les prix, l'URL et le mur ne "
              "changent pas quand elle arrivera."),
   privacy_note="Le cycle complet — du scan gratuit à l'évaluation écrite — est publié sur /get-started, pas caché.",
   faq=[
     ("Pourquoi un seul type de compte ?", "Parce que l'acheteur d'un recensement est un opérateur avec un parc — pas une matrice de sièges et de permissions. Un compte, un compteur, un prix : moins à expliquer, moins à facturer."),
     ("Que se passe-t-il au 6e hôte ?", "Le compteur affiche le mur, avec le tarif publié. Rien n'est coupé, rien n'est ralenti — vous décidez quand le parc vaut 9 €/mois."),
     ("Le coffre local, c'est du vrai stockage ?", "C'est un stockage réel, exportable et importable, sur votre machine — délibérément local jusqu'à la synchronisation serveur (phase 2, documentée). Nous disons ce que c'est ; le privacy-first est une fonctionnalité, pas une excuse."),
     ("Les alertes dépendent-elles de vos serveurs ?", "Non. L'export .ics pose les rappels dans votre propre calendrier — ils sonnent même si tous les serveurs Harch sont éteints. C'est le genre honnête d'alerte."),
     ("Un MSP peut-il utiliser un compte Recensement pour plusieurs clients ?", "Oui — c'est à cela que servent les blocs : 15 clients × 5 hôtes = 75 hôtes = 3 blocs = 27 €/mois. Un opérateur, un compteur, les certificats de tous les clients."),
   ],
 ),
}

# ---------------------------------------------------------------------------
# CHANTIER 118 — LE CHEMIN : les dix étapes du parcours que nous dessinons
# (lisible sur /get-started#path ; la carte complète vit dans
# docs/CHANTIER-118/A2Z-MAP.md). Chaque étape : ce qu'il reçoit / ce que
# l'entreprise gagne — publié, pas caché.
# ---------------------------------------------------------------------------
THE_PATH = {
 "en": dict(
   title="The path, start to finish",
   sub="Ten steps — every one gives you something real, every one is drawn by us. This is the whole funnel, published.",
   steps=[
    ("A question", "A Google search, an AI assistant, a shared report", "The scanner answers — free, no signup", "/pqc-scan"),
    ("The free scan", "One hostname, one handshake per layer", "A measured verdict against the NIST IR 8547 schedule", "/pqc-scan"),
    ("The natural cliff", "One host scanned. Estates have more than one.", "Save the estate — account creation, 60 seconds", "/account"),
    ("First login", "Your empty estate, an add box, public-log suggestions", "The vault opens; your hosts go in", "/account/estate"),
    ("Activation", "The first host monitored — expiry countdown, PQC verdict", "Alerts land in YOUR calendar (.ics export)", "/account/estate"),
    ("The habit", "The morning check: hosts, countdowns, re-scans", "The estate score computes from real scans", "/account/estate"),
    ("The wall", "The 6th host — the only gate that exists", "A block of 25 hosts at €9/month, published", "/pricing#census"),
    ("The written proof", "The estate score says how many hosts expire after 2030", "The Baseline assessment, €1,900 fixed, 3 weeks", "/pqc-assessment"),
    ("The loop", "A shared report — your hierarchy, your clients", "Every public report is a new door into step 1", "/pqc-index"),
    ("The long run", "Prices never move without notice; re-scans are visible", "The quarterly PQC Index, measured in the open", "/pqc-index"),
   ],
 ),
 "fr": dict(
   title="Le chemin, du début à la fin",
   sub="Dix étapes — chacune vous donne quelque chose de réel, chacune est dessinée par nous. Voici le tunnel entier, publié.",
   steps=[
    ("Une question", "Une recherche Google, un assistant IA, un rapport partagé", "Le scanner répond — gratuit, sans inscription", "/pqc-scan"),
    ("Le scan gratuit", "Un nom d'hôte, une poignée par couche", "Un verdict mesuré au calendrier NIST IR 8547", "/pqc-scan"),
    ("La falaise naturelle", "Un hôte scanné. Les parcs en ont plus d'un.", "Sauver le parc — création de compte, 60 secondes", "/account"),
    ("Première connexion", "Votre parc vide, une zone d'ajout, des suggestions issues des journaux publics", "Le coffre s'ouvre ; vos hôtes entrent", "/account/estate"),
    ("Activation", "Le premier hôte surveillé — compte à rebours d'expiration, verdict PQC", "Les alertes atterrissent dans VOTRE calendrier (export .ics)", "/account/estate"),
    ("L'habitude", "La vérification du matin : hôtes, comptes à rebours, re-scans", "Le score du parc se calcule sur des scans réels", "/account/estate"),
    ("Le mur", "Le 6e hôte — la seule porte qui existe", "Un bloc de 25 hôtes à 9 €/mois, publié", "/pricing#census"),
    ("La preuve écrite", "Le score du parc dit combien d'hôtes expirent après 2030", "L'évaluation Baseline, 1 900 € fixe, 3 semaines", "/pqc-assessment"),
    ("La boucle", "Un rapport partagé — votre hiérarchie, vos clients", "Chaque rapport public est une nouvelle porte vers l'étape 1", "/pqc-index"),
    ("Le long terme", "Les prix ne bougent jamais sans préavis ; les re-scans sont visibles", "L'Index PQC trimestriel, mesuré au grand jour", "/pqc-index"),
   ],
 ),
}
