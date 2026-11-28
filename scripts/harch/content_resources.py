# -*- coding: utf-8 -*-
"""Content — Resources (hub, blog + 2 articles, learning + 4 explainers, docs), Partners, Pricing, Company, Support, Search, Legal, 404."""

RESOURCES_DIR = {
"en": {"title": "Resources — Harch Security", "desc": "Harch Security resources: blog, learning center, documentation and threat research — written by engineers.",
    "h1": "Resources",
    "lede": "Writing that earns its place: engineering decisions, plain-language explainers, documentation with the product."},
"fr": {"title": "Ressources — Harch Security", "desc": "Ressources Harch Security : blog, centre d’apprentissage, documentation et recherche sur les menaces — écrits par des ingénieurs.",
    "h1": "Ressources",
    "lede": "Des textes qui méritent leur place : décisions d’ingénierie, explicatifs en langage clair, documentation avec le produit."},
}

BLOG_DIR = {
"en": {"title": "Blog — Harch Security", "desc": "The Harch Security blog: security engineering decisions, honest vendor critique and platform build notes.",
    "h1": "Blog",
    "lede": "Engineering notes from building a security platform and practice — including the parts vendors rarely write down."},
"fr": {"title": "Blog — Harch Security", "desc": "Le blog Harch Security : décisions d’ingénierie de sécurité, critique honnête du marché et notes de construction de plateforme.",
    "h1": "Blog",
    "lede": "Notes d’ingénierie, en bâtissant une plateforme et un cabinet de sécurité — y compris ce que les éditeurs n’écrivent jamais."},
}

ARTICLES = {
"zero-trust-practical-foundations": {
 "en": {"title": "Zero Trust: the practical foundations — Harch Security Blog", "desc": "Before buying anything labeled Zero Trust, get these four foundations right: inventory, identity, application access, verification.",
    "h1": "Zero Trust: the practical foundations",
    "date": "2026-11-28", "reading": "8 min",
    "lede": "Zero Trust became a marketing label before most estates finished their inventories. The architecture is real; here is the order of operations that makes it so.",
    "body": [
      "The term arrived, the stickers followed. What got lost is that Zero Trust is an architecture with an order of operations — and skipping the order is why so many 'Zero Trust programs' are renamed VPNs with worse latency.",
      "Foundation one: the application and identity inventory. You cannot scope per-application access to applications nobody has listed. Every migration we review stalls exactly here, and the honest fix is unglamorous: build the inventory, merge the directories you were meaning to merge, and accept that the list will be wrong in interesting ways for a month.",
      "Foundation two: the identity spine. Every access decision routes through one identity provider with phishing-resistant MFA for the accounts that matter. This is the part with no product shortcut — a ZTNA broker in front of a weak identity foundation just relocates the weakness.",
      "Foundation three: application-level access. Migrate access application by application, user group by user group, with the VPN still serving the remainder. Programs that try to flip the estate in a weekend learn about legacy apps the hard way — the ones that only work through a flat network.",
      "Foundation four: verification. Trust no session for longer than its evaluation. Log what was accessed and by whom, and review the exceptions monthly, because exceptions accrete into the next flat network.",
      "The pattern across all four: Zero Trust is inventory work, identity work, sequencing work and review work. The products help. The architecture is the work.",
    ]},
 "fr": {"title": "Zero Trust : les fondations pratiques — Blog Harch Security", "desc": "Avant d’acheter quoi que ce soit étiqueté Zero Trust, poser ces quatre fondations : inventaire, identité, accès applicatif, vérification.",
    "h1": "Zero Trust : les fondations pratiques",
    "date": "2026-11-28", "reading": "8 min",
    "lede": "Le Zero Trust est devenu un argument marketing avant que la plupart des parcs finissent leurs inventaires. L’architecture est réelle ; voici l’ordre des opérations qui la rend telle.",
    "body": [
      "Le terme est arrivé, puis les autocollants. Ce qui s’est perdu : le Zero Trust est une architecture avec un ordre des opérations — et sauter cet ordre explique tant de « programmes Zero Trust » qui sont des VPN rebaptisés avec une latence pire.",
      "Fondation une : l’inventaire des applications et identités. On ne peut pas accorder l’accès par application à des applications que personne n’a listées. Toutes les migrations que nous révons s’enlisent exactement là, et le correctif honnête est ingrat : bâtir l’inventaire, fusionner les annuaires qu’on voulait fusionner, et accepter que la liste sera fausse de façons intéressantes pendant un mois.",
      "Fondation deux : la colonne d’identité. Chaque décision d’accès passe par un fournisseur d’identité unique, avec MFA résistant au hameçonnage pour les comptes qui comptent. C’est la partie sans raccourci produit — un courtier ZTNA devant un socle d’identité faible déplace seulement la faiblesse.",
      "Fondation trois : l’accès au niveau application. Migrez les accès application par application, groupe d’utilisateurs par groupe d’utilisateurs, le VPN servant le reste. Les programmes qui prétendent tout basculer en un week-end découvrent les applications patrimoniales à la dure — celles qui ne fonctionnent que sur un réseau plat.",
      "Fondation quatre : la vérification. Ne faire confiance à aucune session plus longtemps que son évaluation. Journaliser qui a accédé à quoi, et revoir les exceptions chaque mois — les exceptions s’accumulent en next réseau plat.",
      "Le motif transversal : le Zero Trust est un travail d’inventaire, d’identité, de séquençage et de revue. Les produits aident. L’architecture est le travail.",
    ]},
},
"security-architecture-review-101": {
 "en": {"title": "The security architecture review, honestly — Harch Security Blog", "desc": "What a good architecture review actually examines, what it cannot promise, and how to read one before buying anything.",
    "h1": "The security architecture review, honestly",
    "date": "2026-11-28", "reading": "7 min",
    "lede": "An architecture review is not a purchase justification. Here is what ours examines — and the findings that matter more than any tool.",
    "body": [
      "Most architecture reviews are quietly shaped by what the reviewer sells. The honest version starts by removing that variable: the review's output is a sequenced remediation plan against your constraints, with trade-offs stated — not a shopping list.",
      "A real review begins at identity, because identity is where standing privilege hides. Entitlement audits, orphaned accounts, the MFA reality versus the policy document — three hours there routinely surface more fixable risk than a month of appliance evaluation.",
      "It then walks the network as the adversary would: segmentation that exists on the diagram versus in the rulebase, the paths between user VLANs and the assets that matter, and the remote-access channels nobody re-evaluated since deployment.",
      "Cloud comes third: account posture, entitlement model, and the gap between IaC intention and deployed reality. The recurring finding is entitlements — lift-and-shift privilege that inherited cloud-scope power.",
      "The review ends where buyers least expect: the response workflow. Whether incidents close end-to-end with an owner decides more outcomes than any console on the market.",
      "What the review cannot promise: that you will be 'secure'. It promises something better — a defensible order of operations, and the vocabulary to challenge any vendor who tells you otherwise.",
    ]},
 "fr": {"title": "La revue d’architecture de sécurité, honnêtement — Blog Harch Security", "desc": "Ce qu’examine réellement une bonne revue d’architecture, ce qu’elle ne peut pas promettre, et comment la lire avant tout achat.",
    "h1": "La revue d’architecture de sécurité, honnêtement",
    "date": "2026-11-28", "reading": "7 min",
    "lede": "Une revue d’architecture n’est pas une justification d’achat. Voici ce que la nôtre examine — et les constatations qui comptent plus que tout outil.",
    "body": [
      "La plupart des revues d’architecture sont discrètement orientées par ce que le réviseur vend. La version honnête commence par neutraliser cette variable : le résultat est un plan de remédiation séquencé face à vos contraintes, avec arbitrages énoncés — pas une liste de courses.",
      "Une vraie revue commence par l’identité, car c’est là que se cache le privilège permanent. Audits de droits, comptes orphelins, MFA réel contre document de politique — trois heures là font émerger plus de risque corrigeable qu’un mois d’évaluation d’équipements.",
      "Elle parcourt ensuite le réseau comme l’adversaire le ferait : la segmentation qui existe sur le schéma contre celle de la base de règles, les chemins entre VLAN utilisateurs et les actifs qui comptent, et les canaux d’accès distant que personne n’a réévalués depuis le déploiement.",
      "Le cloud vient en troisième : posture des comptes, modèle de droits, et l’écart entre l’intention IaC et la réalité déployée. La constatation récurrente : les droits — le privilège lift-and-shift qui a hérité de la puissance du cloud.",
      "La revue s’achève là où les acheteurs s’y attendent le moins : le flux de réponse. Que les incidents se clôturent de bout en bout avec un responsable décide plus d’issues que n’importe quelle console du marché.",
      "Ce que la revue ne peut pas promettre : que vous serez « sécurisé ». Elle promet mieux — un ordre des opérations défendable, et le vocabulaire pour contredire tout éditeur qui affirme le contraire.",
    ]},
},
}

LEARNING_DIR = {
"en": {"title": "Learning Center — Harch Security", "desc": "The Harch Security learning center: plain-language explainers of the categories and terms the security market uses.",
    "h1": "Learning Center",
    "lede": "Cybersecurity 101, written plainly: what the terms mean, where the categories came from, and what to ask about each."},
"fr": {"title": "Centre d’apprentissage — Harch Security", "desc": "Le centre d’apprentissage Harch Security : explicatifs en langage clair des catégories et termes du marché de la sécurité.",
    "h1": "Centre d’apprentissage",
    "lede": "Cybersécurité 101, écrite simplement : ce que veulent dire les termes, d’où viennent les catégories, et quoi demander sur chacune."},
}

EXPLAINERS = {
"what-is-zero-trust": {
 "en": {"title": "What is Zero Trust? — Harch Security", "desc": "Zero Trust explained: no implicit trust from network location, per-session verification, and least privilege as architecture.",
    "h1": "What is Zero Trust?",
    "lede": "A security architecture in which nothing is trusted by default — every access is verified per session, per application.",
    "body": [
      "Zero Trust is an architectural model, not a product category. Its core principle: no implicit trust granted by network location. Being 'inside the network' grants nothing; every access — human or machine — is authenticated, authorized and encrypted per session.",
      "The classic network model trusts interiors: connect to the VPN, and the network treats you as legitimate. That trust is what intruders buy with one phished credential. Zero Trust removes the premise: there is no 'inside' to be trusted, only per-application sessions each re-evaluated.",
      "In practice the industry implements it through zero trust network access (ZTNA) brokers, identity providers with phishing-resistant MFA, device posture checks and continuous session evaluation. The pieces are products; the architecture is the design that deploys them with least privilege.",
      "What to ask any vendor using the label: does access remain network-wide, or per-application per-session? If the former, the product is a VPN with better marketing.",
    ]},
 "fr": {"title": "Qu’est-ce que le Zero Trust ? — Harch Security", "desc": "Le Zero Trust expliqué : aucune confiance implicite liée à la position réseau, vérification par session et moindre privilège comme architecture.",
    "h1": "Qu’est-ce que le Zero Trust ?",
    "lede": "Une architecture de sécurité où rien n’est fiable par défaut — chaque accès est vérifié par session, par application.",
    "body": [
      "Le Zero Trust est un modèle d’architecture, pas une catégorie de produits. Son principe central : aucune confiance implicite accordée par la position réseau. Être « à l’intérieur du réseau » n’accorde rien ; chaque accès — humain ou machine — est authentifié, autorisé et chiffré par session.",
      "Le modèle réseau classique fait confiance aux intérieurs : connecté au VPN, le réseau vous tient pour légitime. C’est cette confiance que les intrus achètent avec un identifiant hameçonné. Le Zero Trust supprime la prémisse : il n’y a plus d’« intérieur » à qui faire confiance, seulement des sessions par application, chacune réévaluée.",
      "En pratique, le marché l’implémente par des courtiers ZTNA, des fournisseurs d’identité avec MFA résistant au hameçonnage, des contrôles de posture des appareils et une évaluation continue des sessions. Les morceaux sont des produits ; l’architecture est la conception qui les déploie en moindre privilège.",
      "Que demander à tout éditeur qui utilise l’étiquette : l’accès reste-t-il au niveau réseau, ou par application et par session ? Si c’est le premier cas, le produit est un VPN avec un meilleur marketing.",
    ]},
},
"what-is-xdr": {
 "en": {"title": "What is XDR? — Harch Security", "desc": "XDR explained: extended detection and response correlates endpoint, identity and email telemetry into single incidents.",
    "h1": "What is XDR?",
    "lede": "Extended detection and response: one detection story across endpoint, identity and email instead of three consoles.",
    "body": [
      "XDR — extended detection and response — extends beyond the endpoint. Where EDR watches devices, XDR ingests and correlates telemetry across domains: endpoints, identity infrastructure, email, and sometimes cloud and network.",
      "The practical difference is the incident. In siloed tooling, one intrusion produces an endpoint alert, an identity alert and an email alert in three queues, triaged by three people. XDR correlates them into one incident with the full context attached — the account, the device, the mailbox, the timeline.",
      "The honest caveat: 'XDR' ranges from genuinely integrated correlation engines to relabeled SIEM bundles. The test is whether cross-domain correlations arrive pre-built from the vendor's own sensors, or whether your team still writes the join logic.",
      "What to ask: which domains are correlated natively, how detections are quality-controlled before they reach your queue, and what the triage workflow looks like when the alert lands.",
    ]},
 "fr": {"title": "Qu’est-ce que le XDR ? — Harch Security", "desc": "Le XDR expliqué : la détection et réponse étendues corrèlent la télémétrie des terminaux, identités et courriels en incidents uniques.",
    "h1": "Qu’est-ce que le XDR ?",
    "lede": "Détection et réponse étendues : une seule histoire de détection à travers terminaux, identités et courriel, plutôt que trois consoles.",
    "body": [
      "Le XDR — détection et réponse étendues — dépasse le terminal. Là où l’EDR surveille les appareils, le XDR ingère et corrèle la télémétrie inter-domaines : terminaux, infrastructure d’identité, courriel, parfois cloud et réseau.",
      "La différence pratique, c’est l’incident. En outillage en silos, une intrusion produit une alerte terminal, une alerte identité et une alerte courriel dans trois files, triées par trois personnes. Le XDR les corrèle en un incident unique avec tout le contexte attaché — le compte, l’appareil, la boîte, la chronologie.",
      "La réserve honnête : « XDR » va du moteur de corrélation réellement intégré au bundle SIEM rebaptisé. Le test : les corrélations inter-domaines arrivent-elles prédéfinies sur les propres capteurs de l’éditeur, ou votre équipe écrit-elle encore la logique de jointure ?",
      "Que demander : quels domaines sont corrélés nativement, comment les détections sont contrôlées en qualité avant d’atteindre votre file, et à quoi ressemble le flux de triage quand l’alerte atterrit.",
    ]},
},
"what-is-attack-surface-management": {
 "en": {"title": "What is Attack Surface Management? — Harch Security", "desc": "ASM explained: continuous discovery and management of every way an adversary can reach you — known and unknown.",
    "h1": "What is Attack Surface Management?",
    "lede": "You cannot defend what you never inventoried. ASM is the discipline of seeing your exposure the way an adversary does.",
    "body": [
      "Attack surface management (ASM) is the continuous discovery, inventory and assessment of every point where an adversary could reach you — internet-facing services, cloud assets, APIs, domains, credentials, third parties.",
      "It split from periodic scanning in two ways: the perspective (outside-in, as the adversary sees you, including the assets nobody registered) and the cadence (continuous — exposure changes hourly, quarterly audits age badly).",
      "The related umbrella term is exposure management: unifying vulnerability, posture, identity and attack-surface findings into one prioritized queue. The industry moved there because the raw findings stopped being the problem — the duplicate, unranked sprawl of them was.",
      "What to ask: does the product discover assets you did not declare (shadow cloud, forgotten subdomains), and does it rank findings by how adversaries actually chain them?",
    ]},
 "fr": {"title": "Qu’est-ce que la gestion de la surface d’attaque ? — Harch Security", "desc": "L’ASM expliquée : découverte et gestion continues de toutes les voies par lesquelles un adversaire peut vous atteindre — connues ou non.",
    "h1": "Qu’est-ce que la gestion de la surface d’attaque ?",
    "lede": "On ne défend pas ce qu’on n’a jamais inventorié. L’ASM est la discipline de voir votre exposition comme l’adversaire la voit.",
    "body": [
      "La gestion de la surface d’attaque (ASM) est la découverte, l’inventaire et l’évaluation continus de chaque point par lequel un adversaire peut vous atteindre — services exposés à Internet, actifs cloud, API, domaines, identifiants, tiers.",
      "Elle s’est séparée du scan périodique par deux traits : la perspective (de l’extérieur vers l’intérieur, comme l’adversaire vous voit, y compris les actifs que personne n’a enregistrés) et la cadence (continue — l’exposition change toutes les heures, les audits trimestriels vieillissent mal).",
      "Le terme parapluie voisin est la gestion de l’exposition : unifier vulnérabilités, posture, identités et constatations de surface d’attaque en une seule file priorisée. Le marché s’y est déplacé parce que les constatations brutes ont cessé d’être le problème — leur dispersion dupliquée et non hiérarchisée l’était.",
      "Que demander : le produit découvre-t-il les actifs non déclarés (cloud fantôme, sous-domaines oubliés) et hiérarchise-t-il les constatations selon la manière dont les adversaires les enchaînent réellement ?",
    ]},
},
"what-is-sase": {
 "en": {"title": "What is SASE? — Harch Security", "desc": "SASE explained: secure access service edge converges networking and security delivery into one cloud edge.",
    "h1": "What is SASE?",
    "lede": "Secure Access Service Edge: network and security functions delivered together from the cloud, per session, per identity.",
    "body": [
      "SASE — secure access service edge, pronounced 'sassy' — is an architecture in which network connectivity and security services are delivered together from cloud points of presence instead of hardware in your offices and data centers.",
      "Its components are familiar categories: ZTNA (replacing VPN access), a secure web gateway (replacing branch filtering appliances), CASB (for SaaS visibility), firewall-as-a-service, and SD-WAN for the underlying connectivity — unified with one policy and one identity plane.",
      "Why the industry converged there: users, applications and traffic left the office; backhauling everything through data-center appliances taxes both performance and security. Delivering the inspection where the users and clouds actually are was the engineering answer.",
      "What to ask: is the offering genuinely one policy and one identity plane across components, or a bundle of separately-managed services with a shared logo?",
    ]},
 "fr": {"title": "Qu’est-ce que le SASE ? — Harch Security", "desc": "Le SASE expliqué : le secure access service edge converge la livraison du réseau et de la sécurité en une périphérie cloud.",
    "h1": "Qu’est-ce que le SASE ?",
    "lede": "Secure access service edge : fonctions réseau et sécurité livrées ensemble depuis le cloud, par session, par identité.",
    "body": [
      "Le SASE — secure access service edge — est une architecture où connectivité réseau et services de sécurité sont livrés ensemble depuis des points de présence cloud, au lieu de matériel dans vos bureaux et centres de données.",
      "Ses composants sont des catégories connues : ZTNA (remplaçant l’accès VPN), passerelle web sécurisée (remplaçant les équipements de filtrage d’agence), CASB (visibilité SaaS), pare-feu en tant que service, et SD-WAN pour la connectivité sous-jacente — unifiés par une seule politique et un seul plan d’identité.",
      "Pourquoi le marché y a convergé : utilisateurs, applications et trafic ont quitté le bureau ; rapatrier tout au travers d’équipements de centre de données pénalise la performance comme la sécurité. Livrer l’inspection là où sont réellement utilisateurs et clouds était la réponse d’ingénierie.",
      "Que demander : l’offre est-elle réellement une seule politique et un seul plan d’identité entre composants, ou un ensemble de services gérés séparément sous un logo partagé ?",
    ]},
},
}

DOCS_DIR = {
"en": {"title": "Documentation — Harch Security", "desc": "Harch Security documentation hub. Product documentation ships with each capability as it reaches general availability.",
    "h1": "Documentation",
    "lede": "Docs that arrive with the product, not instead of it."},
"fr": {"title": "Documentation — Harch Security", "desc": "Le centre de documentation Harch Security. La documentation produit paraît avec chaque capacité à sa mise à disposition générale.",
    "h1": "Documentation",
    "lede": "Une documentation qui paraît avec le produit, pas à sa place."},
}

PARTNERS = {
"en": {"title": "Partners — Harch Security", "desc": "The Harch Security partner program: technology, channel and services partnerships. In early formation.",
    "h1": "Partners",
    "lede": "Security is team work. Our partner program is in early formation — built with, not announced at.",
    "intro": "The security industry runs on partner ecosystems: technology integrations, channel resellers and service partners extending platforms into environments. Harch's partner program follows the same model, honestly staged: we are currently forming the first technology and services partnerships around our platform roadmap, and the program opens formally as capabilities reach general availability.",
    "covers": ["Technology and integration partnerships", "Services and delivery partnerships", "Channel and reseller paths",
               "MSSP collaboration", "Research and intelligence exchange"],
    "approach": "If you build or deliver security work and see mutual ground, contact us — conversations now shape the program's actual shape.",
    "status": "road",
    "faq": [("Is the partner program open today?", "In formation, not formally open. The honest status: early conversations with technology and services partners are underway."),
     ("What would a partnership look like?", "Integration around the platform's APIs as they ship, delivery collaboration on services, or intelligence exchange. All three are being shaped now.")],
 },
 "fr": {"title": "Partenaires — Harch Security", "desc": "Le programme partenaires de Harch Security : partenariats technologiques, canal et services. En constitution.",
    "h1": "Partenaires",
    "lede": "La sécurité est un travail d’équipe. Notre programme partenaires se constitue — bâti avec, pas annoncé à.",
    "intro": "L’industrie de la sécurité vit d’écosystèmes de partenaires : intégrations technologiques, revendeurs et partenaires de services déployant les plateformes dans les environnements. Le programme partenaires de Harch suit le même modèle, franchement échelonné : nous formons actuellement les premiers partenariats technologiques et de services autour de notre feuille de route, et le programme s’ouvre formellement à mesure que les capacités atteignent la disponibilité générale.",
    "covers": ["Partenariats technologiques et d’intégration", "Partenariats de services et de livraison", "Canaux et revendeurs",
               "Collaboration MSSP", "Échange de recherche et de renseignement"],
    "approach": "Si vous bâtissez ou livrez du travail de sécurité et voyez un terrain commun, contactez-nous — les conversations d’aujourd’hui façonnent la forme réelle du programme.",
    "status": "road",
    "faq": [("Le programme partenaires est-il ouvert aujourd’hui ?", "En constitution, pas formellement ouvert. Statut honnête : les premières conversations avec des partenaires technologiques et de services sont en cours."),
     ("À quoi ressemblerait un partenariat ?", "Intégration autour des API de la plateforme à leur parution, collaboration de livraison sur les services, ou échange de renseignement. Les trois se dessinent maintenant.")],
 }}

PRICING = {
"en": {"title": "Pricing — Harch Security", "desc": "Harch Security engagement models: assessment, foundation program and enterprise partnership. Custom-quoted, no fabricated tiers.",
    "h1": "Pricing",
    "lede": "Enterprise security is custom-quoted. What we publish honestly is the shape of the work, not invented price points.",
    "intro": "We follow the standard enterprise model of the industry leaders in one respect — serious security work is scoped and quoted, not listed like SaaS tiers. What we can state publicly is the shape of our engagements, so conversations start informed.",
    "tiers": [
        ("Security Assessment", "A fixed-scope architecture and exposure review with a sequenced remediation roadmap. Duration and price fixed in the proposal before start.",
         ["Architecture and exposure review", "ATT&CK-mapped findings", "Sequenced remediation roadmap", "Findings briefing session"]),
        ("Foundation Program", "A quarterly engagement implementing the assessment's priorities: hardening, identity and detection groundwork, with checkpoints at each stage.",
         ["Assessment-driven priorities", "Quarterly cadence and checkpoints", "Standards and playbooks authorship", "Escalation access to engineers"]),
        ("Enterprise Partnership", "A sustained engagement combining advisory, architecture governance and platform readiness as capabilities reach general availability.",
         ["Retained advisory and design review", "Architecture governance", "Platform readiness and onboarding", "Custom roadmap alignment"]),
    ],
    "approach": "Every engagement is quoted for your actual environment — sizes above are the shapes of work, not price points we invented for this page.",
    "status": "avail",
    "faq": [("Why no public price list?", "Honest scoping: two 'similar' environments differ by an order of magnitude in entitlement sprawl and estate history. A public tier would be a fabricated number or a wrong one."),
     ("Is there a free trial of the platform?", "Platform capabilities are in development; trial programs open as they reach general availability. Services can start with a scoped assessment — the smallest honest engagement.")],
 },
 "fr": {"title": "Tarifs — Harch Security", "desc": "Les modèles d’engagement Harch Security : évaluation, programme fondation et partenariat d’entreprise. Sur devis, sans paliers inventés.",
    "h1": "Tarifs",
    "lede": "La sécurité d’entreprise se chiffre sur devis. Ce que nous publions honnêtement, c’est la forme du travail, pas des prix inventés.",
    "intro": "Sur un point nous suivons le modèle des leaders du marché — le travail de sécurité sérieux se cadre et se chiffre, il ne s’affiche pas en paliers SaaS. Ce que nous pouvons énoncer publiquement, c’est la forme de nos engagements, pour que la conversation démarre informée.",
    "tiers": [
        ("Évaluation de sécurité", "Revue d’architecture et d’exposition à périmètre fixe, avec feuille de route de remédiation séquencée. Durée et prix fixés dans la proposition avant tout début.",
         ["Revue d’architecture et d’exposition", "Constatations cartographiées ATT&CK", "Feuille de route de remédiation séquencée", "Session de restitution des constatations"]),
        ("Programme Fondation", "Engagement trimestriel mettant en œuvre les priorités de l’évaluation : durcissement, socles d’identité et de détection, avec points de contrôle à chaque étape.",
         ["Priorités issues de l’évaluation", "Cadence trimestrielle et points de contrôle", "Rédaction de standards et playbooks", "Accès en escalade aux ingénieurs"]),
        ("Partenariat d’entreprise", "Engagement durable combinant conseil, gouvernance d’architecture et préparation à la plateforme à mesure que les capacités atteignent la disponibilité générale.",
         ["Conseil récurrent et revue de conception", "Gouvernance d’architecture", "Préparation et embarquement plateforme", "Alignement de feuille de route sur mesure"]),
    ],
    "approach": "Chaque engagement est chiffré pour votre environnement réel — les formes ci-dessus décrivent le travail, pas des prix inventés pour cette page.",
    "status": "avail",
    "faq": [("Pourquoi pas de grille publique ?", "Par honnêteté de cadrage : deux environnements « semblables » diffèrent d’un ordre de grandeur en dispersion des droits et en histoire du parc. Un palier public serait un nombre inventé ou un nombre faux."),
     ("Y a-t-il un essai gratuit de la plateforme ?", "Les capacités de la plateforme sont en développement ; les programmes d’essai s’ouvrent à leur mise à disposition générale. Les services peuvent commencer par une évaluation cadrée — le plus petit engagement honnête.")],
 }}

COMPANY_DIR = {
"en": {"title": "Company — Harch Security", "desc": "About Harch Security: a security engineering company building a cloud-delivered security platform, one honest stage at a time.",
    "h1": "Company",
    "lede": "A security engineering company, building slowly on purpose."},
"fr": {"title": "Société — Harch Security", "desc": "À propos de Harch Security : une société d’ingénierie de la sécurité qui bâtit une plateforme livrée par le cloud, étape par étape.",
    "h1": "Société",
    "lede": "Une société d’ingénierie de la sécurité, qui construit lentement à dessein."},
}

COMPANY_PAGES = {
"about": {
 "en": {"title": "About — Harch Security", "desc": "About Harch Security: why we exist, how we work, and the principle that no claim is published before it is true.",
    "h1": "About Harch Security",
    "lede": "We started Harch because the industry's loudest websites and quietest engineering had the relationship backwards.",
    "body": [
      "Harch Security is a security engineering company. The practice delivers services today — assessment, architecture, response readiness — while the platform, a cloud-delivered security stack, is built family by family toward general availability.",
      "Two commitments hold everything together. The first: no claim is published before it is true. Product pages carry status labels that mean exactly what they say, which is rarer in this industry than it should be. The second: the engineering is the brand. Cinematic restraint in the website is not an aesthetic pose; it is what working security actually feels like — calm, deliberate, precise.",
      "The name and the ambition: 'Harch' carries the founder's own; the ambition is a complete security platform built to the market's proven categories, executed with intent. The full story is early chapters; we would rather show you the build than narrate it.",
    ]},
 "fr": {"title": "À propos — Harch Security", "desc": "À propos de Harch Security : pourquoi nous existons, comment nous travaillons, et le principe qu’aucune affirmation n’est publiée avant d’être vraie.",
    "h1": "À propos de Harch Security",
    "lede": "Nous avons fondé Harch parce que, dans cette industrie, les sites les plus bruyants et l’ingénierie la plus silencieuse avaient la relation inversée.",
    "body": [
      "Harch Security est une société d’ingénierie de la sécurité. Le cabinet livre des services dès aujourd’hui — évaluation, architecture, préparation à la réponse — pendant que la plateforme, une pile de sécurité livrée par le cloud, se construit famille par famille vers la disponibilité générale.",
      "Deux engagements tiennent l’ensemble. Le premier : aucune affirmation n’est publiée avant d’être vraie. Les pages produits portent des statuts qui veulent dire exactement ce qu’ils disent — plus rare dans cette industrie qu’il ne le faudrait. Le second : l’ingénierie est la marque. La retenue cinématographique du site n’est pas une pose esthétique ; c’est ce que la sécurité qui fonctionne ressemble réellement — sereine, délibérée, précise.",
      "Le nom et l’ambition : « Harch » porte celui de son fondateur ; l’ambition est une plateforme de sécurité complète, bâtie sur les catégories éprouvées du marché, exécutée avec intention. L’histoire n’en est qu’à ses premiers chapitres ; nous préférons vous montrer la construction que la raconter.",
    ]},
 },
 "careers": {
 "en": {"title": "Careers — Harch Security", "desc": "Careers at Harch Security: security engineering with honest claims, real build work and no security theater.",
    "h1": "Careers",
    "lede": "We hire the way we build: slowly, deliberately, for keeps.",
    "body": [
      "The work at Harch splits between client engagements — assessments, architecture, response readiness — and the platform build: a cloud-delivered security stack assembled family by family, with the discipline of a product team that ships when it is ready and not before.",
      "What we look for, in order: honest engineering over confident theater, written clarity (we publish what we actually know), and builders who prefer the unglamorous foundation to the demo-day feature. Security taste can be trained; integrity cannot.",
      "Open roles are posted here as they open — none are listed before they are real. If the work above is the work you want, write to us even without a posted role: careers@harchsecurity.tech.",
    ]},
 "fr": {"title": "Carrières — Harch Security", "desc": "Carrières chez Harch Security : l’ingénierie sécurité avec des affirmations honnêtes, du vrai travail de construction et pas de théâtre.",
    "h1": "Carrières",
    "lede": "Nous recrutons comme nous bâtissons : lentement, délibérément, pour durer.",
    "body": [
      "Le travail chez Harch se partage entre les missions clients — évaluations, architecture, préparation à la réponse — et la construction de la plateforme : une pile de sécurité livrée par le cloud, assemblée famille par famille, avec la discipline d’une équipe produit qui livre quand c’est prêt, et pas avant.",
      "Ce que nous cherchons, dans l’ordre : l’ingénierie honnête plutôt que le théâtre assuré, la clarté écrite (nous publions ce que nous savons réellement), et des bâtisseurs qui préfèrent la fondation ingrate à la fonction de démo. Le goût de la sécurité s’apprend ; l’intégrité, non.",
      "Les postes ouverts sont publiés ici à leur ouverture — aucun n’est listé avant d’être réel. Si le travail ci-dessus est celui que vous voulez, écrivez-nous même sans poste publié : careers@harchsecurity.tech.",
    ]},
 },
 "newsroom": {
 "en": {"title": "Newsroom — Harch Security", "desc": "Harch Security newsroom: company announcements, platform availability notes and published research. Quiet by default.",
    "h1": "Newsroom",
    "lede": "News when there is news — availability notes when capabilities genuinely ship.",
    "body": [
      "This is where company announcements, platform availability notes and published research will appear. The default here is quiet: no announcement precedes the thing announced. Availability notes publish when capabilities reach general availability, not when roadmaps make them sound imminent.",
      "In the meantime, the honest record of the build lives on the blog and the product pages' status labels.",
    ]},
 "fr": {"title": "Presse — Harch Security", "desc": "Le presse-papiers Harch Security : annonces de la société, notes de disponibilité de la plateforme et recherche publiée. Silencieux par défaut.",
    "h1": "Presse",
    "lede": "Des nouvelles quand il y en a — des notes de disponibilité quand les capacités paraissent vraiment.",
    "body": [
      "C’est ici que paraîtront les annonces de la société, les notes de disponibilité de la plateforme et la recherche publiée. Le défaut est le silence : aucune annonce ne précède la chose annoncée. Les notes de disponibilité paraissent quand les capacités atteignent la disponibilité générale, pas quand la feuille de route les fait paraître imminentes.",
      "En attendant, le journal honnête de la construction vit dans le blog et les statuts des pages produits.",
    ]},
 },
 "contact-sales": {
 "en": {"title": "Contact Sales — Harch Security", "desc": "Contact Harch Security: tell us your environment, priorities and timeline; we will answer with a scoped engagement or an honest no.",
    "h1": "Contact Sales",
    "lede": "Tell us your environment and priorities. We answer with a scoped proposal, or a plain statement that we are not the right fit yet.",
    "body": [
      "What to write, so the first answer is useful: your sector and estate shape (rough cloud, on-prem and SaaS mix), the initiative driving the timeline (audit, migration, incident, roadmap), and the constraints that will shape any engagement (compliance perimeter, procurement, team capacity).",
      "We answer with either a scoped engagement proposal — the assessment being the smallest honest starting point — or a plain statement that we are not the right fit yet, and what we would do in your place.",
      "Reach us at sales@harchsecurity.tech. French or English, either works.",
    ]},
 "fr": {"title": "Contact commercial — Harch Security", "desc": "Contacter Harch Security : décrivez votre environnement, vos priorités et votre calendrier ; nous répondons par une mission cadrée ou un non honnête.",
    "h1": "Contacter l’équipe commerciale",
    "lede": "Décrivez votre environnement et vos priorités. Nous répondons par une proposition cadrée, ou par l’énoncé simple que nous ne sommes pas encore le bon choix.",
    "body": [
      "Quoi écrire, pour que la première réponse serve : votre secteur et la forme du parc (dosage approximatif cloud, sur site et SaaS), l’initiative qui fixe le calendrier (audit, migration, incident, feuille de route), et les contraintes qui cadreront toute mission (périmètre de conformité, achat public, capacité de l’équipe).",
      "Nous répondons soit par une proposition de mission cadrée — l’évaluation étant le plus petit départ honnête — soit par l’énoncé simple que nous ne sommes pas encore le bon choix, et ce que nous ferions à votre place.",
      "Écrivez-nous : sales@harchsecurity.tech. En français ou en anglais, indifféremment.",
    ]},
 },
}

SUPPORT = {
"en": {"title": "Support — Harch Security", "desc": "Harch Security support: how engagement support works, escalation paths and the platform support portal timeline.",
    "h1": "Support",
    "lede": "Support as part of the engagement, not a tier ladder after it.",
    "intro": "During engagements, support runs through the agreed channel and escalation path — engineer to engineer, not ticket roulette. For the platform, a support portal and status page open alongside general availability of the first capabilities; both are announced here when real, and not before.",
    "covers": ["Named engineering contact for engagements", "Defined escalation path", "Response expectations per engagement",
               "Platform support portal (with GA)", "Status page (with GA)"],
    "approach": "The honest current state: engagement support today; portal and status page when the platform's first capabilities reach general availability.",
    "status": "dev",
    "faq": [("Is there a support portal today?", "Not yet. The portal and status page launch with the platform's first generally-available capabilities — announced here when real."),
     ("How do active clients get help?", "Through the engagement's agreed channel: a named engineering contact and a defined escalation path, set at engagement start.")],
 },
 "fr": {"title": "Assistance — Harch Security", "desc": "L’assistance Harch Security : le fonctionnement du support en mission, les chemins d’escalade et le calendrier du portail plateforme.",
    "h1": "Assistance",
    "lede": "L’assistance fait partie de la mission, pas une échelle de paliers après coup.",
    "intro": "Pendant les missions, l’assistance passe par le canal convenu et le chemin d’escalade — d’ingénieur à ingénieur, pas de roulette de tickets. Pour la plateforme, un portail d’assistance et une page d’état s’ouvriront avec la disponibilité générale des premières capacités ; ils seront annoncés ici quand ils seront réels, et pas avant.",
    "covers": ["Contact d’ingénierie nommé pour les missions", "Chemin d’escalade défini", "Attentes de réponse par mission",
               "Portail d’assistance plateforme (avec la GA)", "Page d’état (avec la GA)"],
    "approach": "L’état honnête actuel : l’assistance de mission dès aujourd’hui ; portail et page d’état quand les premières capacités de la plateforme atteindront la disponibilité générale.",
    "status": "dev",
    "faq": [("Y a-t-il un portail d’assistance aujourd’hui ?", "Pas encore. Portail et page d’état s’ouvriront avec les premières capacités en disponibilité générale — annoncés ici quand réels."),
     ("Comment les clients actuels obtiennent-ils de l’aide ?", "Par le canal convenu de la mission : un contact d’ingénierie nommé et un chemin d’escalade défini, fixés au début de la mission.")],
 }}

SEARCH = {
"en": {"title": "Search — Harch Security", "desc": "Search the Harch Security site: products, solutions, services, resources and learning center.",
    "h1": "Search",
    "lede": "Search products, solutions, services, resources and the learning center."},
"fr": {"title": "Recherche — Harch Security", "desc": "Recherchez sur le site Harch Security : produits, solutions, services, ressources et centre d’apprentissage.",
    "h1": "Recherche",
    "lede": "Recherchez produits, solutions, services, ressources et centre d’apprentissage."},
}

LEGAL = {
"en": {"title": "Legal — Harch Security", "desc": "Legal information for harchsecurity.tech: operator, hosting and contact.",
    "h1": "Legal",
    "lede": "The operator of this site, in plain terms.",
    "body": [
      "This site is operated by Harch Security. Contact for any legal matter: legal@harchsecurity.tech. Hosting and delivery run on cloud infrastructure; detailed provider disclosures accompany service contracts where required.",
      "A dedicated privacy notice and terms of use are published as full pages at service launch. In the interim: this site sets no tracking cookies and collects no analytics beyond anonymous, aggregated request counts at the infrastructure level.",
    ]},
 "fr": {"title": "Mentions légales — Harch Security", "desc": "Informations légales de harchsecurity.tech : éditeur, hébergement et contact.",
    "h1": "Mentions légales",
    "lede": "L’éditeur de ce site, en termes clairs.",
    "body": [
      "Ce site est édité par Harch Security. Contact pour toute question juridique : legal@harchsecurity.tech. L’hébergement et la diffusion reposent sur une infrastructure cloud ; les mentions détaillées du fournisseur accompagnent les contrats de service là où elles sont exigées.",
      "Une notice de confidentialité et des conditions d’utilisation dédiées seront publiées en pages complètes au lancement du service. Dans l’intervalle : ce site ne dépose aucun cookie de suivi et ne collecte aucune donnée d’audience au-delà de compteurs de requêtes anonymes et agrégés au niveau de l’infrastructure.",
    ]},
}

NOT_FOUND = {
"en": {"title": "Page not found — Harch Security", "desc": "The page you requested does not exist on harchsecurity.tech.",
    "h1": "Page not found",
    "lede": "The page you asked for does not exist — our fault, most likely our link. Here is the way back."},
"fr": {"title": "Page introuvable — Harch Security", "desc": "La page demandée n’existe pas sur harchsecurity.tech.",
    "h1": "Page introuvable",
    "lede": "La page demandée n’existe pas — notre faute, sans doute notre lien. Voici le chemin du retour."},
}
