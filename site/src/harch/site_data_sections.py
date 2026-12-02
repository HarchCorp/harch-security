# -*- coding: utf-8 -*-
"""Harch Security — v4 sections: pricing, support, compliance, blog.

Consumed by build_site.py renderers. No invented facts, prices,
customers or certifications anywhere in this module.
"""


# ---------------------------------------------------------------------------
# Pricing (scope-driven engagement models — no published figures)
# ---------------------------------------------------------------------------
PRICING = {
 "en": dict(
   title="Plans & pricing",
   claim="Outcome-scoped engagements, priced on the work — not on fear.",
   intro="Harch Security does not publish a one-size price list, because effective security scope is not one-size. What we publish is how engagements are shaped, what drives cost, and how buying works — so every proposal you receive is auditable, line by line.",
   models=[
     ("Project — fixed scope", "Assessments, penetration tests, incident readiness programs: defined scope, deliverables and dates, agreed in writing before work starts."),
     ("Managed service — recurring", "MDR, monitoring, vulnerability and exposure management: an operating capability under a periodic service, with agreed response actions and reviews."),
     ("Retainer — on-call", "Pre-agreed access to incident response and advisory capacity when needed, without re-contracting in the middle of a crisis."),
   ],
   drivers_title="What shapes the investment",
   drivers=[
     "Environments and assets in scope — sites, clouds, endpoints, identities.",
     "Coverage window — business hours or continuous 24/7 monitoring and response.",
     "Response expectations — triage speed and the response actions we are authorized to execute.",
     "Compliance obligations — the frameworks your operations must evidence.",
     "Regions and languages — where your estate operates and what your teams speak.",
   ],
   steps_title="How buying works",
   steps=[
     "Scoping conversation — environment, priorities, constraints; nothing quoted blind.",
     "Written scope and proposal — deliverables, cadence, drivers behind each line.",
     "Pilot or assessment — a first engagement small enough to evaluate us honestly.",
     "Operating cadence — reviews, reporting and adjustment as the program runs.",
   ],
   faq=[
     ("Do you publish a price list?", "No. Scope varies too much for honest list pricing. Proposals detail the drivers behind every line so cost is auditable."),
     ("Are managed services long commitments?", "They run as periodic services with agreed notice. We would rather be retained by results than by lock-in."),
     ("Can we start small?", "Yes — a scoped assessment or pilot is the usual first engagement, on both sides."),
   ]),
 "fr": dict(
   title="Offres et tarification",
   claim="Des engagements définis par les résultats, tarifiés sur le travail réel — pas sur la peur.",
   intro="Harch Security ne publie pas de grille de prix unique, parce qu'un périmètre de sécurité efficace n'est jamais unique. Ce que nous publions, c'est la forme des engagements, ce qui détermine le coût et comment l'achat se déroule — pour que chaque proposition reçue soit auditable, ligne par ligne.",
   models=[
     ("Projet — périmètre fixe", "Évaluations, tests d'intrusion, programmes de préparation aux incidents : périmètre, livrables et dates définis et convenus par écrit avant de commencer."),
     ("Service géré — récurrent", "MDR, surveillance, gestion des vulnérabilités et de l'exposition : une capacité opérée sous service périodique, avec actions de réponse convenues et revues."),
     ("Retainer — disponible", "Un accès pré-convenu à la réponse aux incidents et au conseil quand il le faut, sans recontracter en pleine crise."),
   ],
   drivers_title="Ce qui façonne l'investissement",
   drivers=[
     "Environnements et actifs dans le périmètre — sites, clouds, terminaux, identités.",
     "Fenêtre de couverture — heures ouvrées ou surveillance et réponse continues 24h/24.",
     "Attentes de réponse — vitesse de tri et actions de réponse que nous sommes autorisés à exécuter.",
     "Obligations de conformité — les référentiels que vos opérations doivent prouver.",
     "Régions et langues — où opère votre parc et ce que parlent vos équipes.",
   ],
   steps_title="Comment l'achat se déroule",
   steps=[
     "Conversation de cadrage — environnement, priorités, contraintes ; rien n'est chiffré à l'aveugle.",
     "Périmètre et proposition écrits — livrables, cadence, et les drivers derrière chaque ligne.",
     "Pilote ou évaluation — un premier engagement assez petit pour nous évaluer honnêtement.",
     "Cadence opératoire — revues, reporting et ajustement au fil du programme.",
   ],
   faq=[
     ("Publiez-vous une grille de prix ?", "Non. Le périmètre varie trop pour une tarification honnête en liste. Les propositions détaillent les drivers derrière chaque ligne, pour un coût auditable."),
     ("Les services gérés sont-ils des engagements longs ?", "Ils tournent en services périodiques avec préavis convenu. Nous préférons être retenus par les résultats plutôt que par l'enfermement."),
     ("Peut-on commencer petit ?", "Oui — une évaluation cadrée ou un pilote est le premier engagement habituel, des deux côtés."),
   ]),
}

# ---------------------------------------------------------------------------
# Support page
# ---------------------------------------------------------------------------
SUPPORT = {
 "en": dict(
   title="Support",
   claim="How customers reach us, and how an issue moves — from first signal to closed incident.",
   intro="Support is part of the engagement, not an afterthought to it. Every program names its channels, its escalation path and its review cadence from the start — and active incidents are always triaged first.",
   cards=[
     ("Incident line — 24/7", "Active incidents are triaged first, at any hour, through incident response — the channel that exists precisely for that moment."),
     ("Email and contact", "Non-urgent questions and requests go through the contact channels, triaged during business hours."),
     ("Escalation path", "Every engagement names who answers and how severity is raised when a situation outruns the initial plan."),
     ("Service reviews", "Managed services include scheduled reviews: what was seen, what was done, what changes next."),
   ],
   list_title="Escalation expectations",
   items=[
     "Named contacts per engagement — never an anonymous queue.",
     "Severity classified at intake, with the response it warrants.",
     "Agreed response actions per plan — containment is pre-authorized, not improvised.",
     "Post-incident review closing every significant event.",
   ],
   faq=[
     ("Is support included?", "Every engagement carries the support it needs to succeed. Incident channels are open from the first day of a managed service."),
     ("Do you run a support portal?", "Not yet. Channels are direct while the platform's customer-facing phase is in development — and that is stated plainly rather than papered over."),
     ("How do I report an active incident?", "Use the incident line. It exists precisely for that moment, at any hour."),
   ]),
 "fr": dict(
   title="Assistance",
   claim="Comment nos clients nous joignent, et comment une affaire avance — du premier signal à l'incident clos.",
   intro="L'assistance fait partie de l'engagement, pas un appendice. Chaque programme nomme ses canaux, son chemin d'escalade et sa cadence de revue dès le départ — et les incidents actifs sont toujours triés en premier.",
   cards=[
     ("Ligne incident — 24h/24", "Les incidents actifs sont triés en premier, à toute heure, via la réponse aux incidents — le canal qui existe précisément pour ce moment."),
     ("Email et contact", "Les questions non urgentes passent par les canaux de contact, triées pendant les heures ouvrées."),
     ("Chemin d'escalade", "Chaque engagement nomme qui répond et comment la sévérité est relevée quand une situation dépasse le plan initial."),
     ("Revues de service", "Les services gérés incluent des revues programmées : ce qui a été vu, ce qui a été fait, ce qui change ensuite."),
   ],
   list_title="Attentes d'escalade",
   items=[
     "Des contacts nommés par engagement — jamais une file anonyme.",
     "Une sévérité classée à la prise en main, avec la réponse qu'elle mérite.",
     "Des actions de réponse convenues par plan — l'endiguement est pré-autorisé, pas improvisé.",
     "Une revue post-incident clôt chaque événement significatif.",
   ],
   faq=[
     ("L'assistance est-elle incluse ?", "Chaque engagement porte l'assistance dont il a besoin pour réussir. Les canaux incident sont ouverts dès le premier jour d'un service géré."),
     ("Exploitez-vous un portail d'assistance ?", "Pas encore. Les canaux sont directs pendant que la phase tournée vers les clients de la plateforme est en développement — et c'est dit tel quel plutôt que maquillé."),
     ("Comment signaler un incident en cours ?", "Utilisez la ligne incident. Elle existe précisément pour ce moment, à toute heure."),
   ]),
}

# ---------------------------------------------------------------------------
# Compliance page
# ---------------------------------------------------------------------------
COMPLIANCE = {
 "en": dict(
   title="Compliance & regulations",
   claim="Frameworks as security requirements — mapped, evidenced, auditable.",
   intro="Security programs increasingly answer to named frameworks — by contract, by sector or by law. We treat each framework as a set of security requirements: map the controls you already have, close the gaps that matter, and produce the evidence during normal operations instead of assembling it the week before an audit.",
   frameworks=[
     ("GDPR", "The European Union's data protection regulation: lawfulness of processing, security of processing, and breach notification on real deadlines — driving data classification, access governance and incident readiness."),
     ("NIS2", "The EU cybersecurity directive expanding obligations to more sectors: risk management measures, incident reporting windows, and management accountability for the program itself."),
     ("ISO/IEC 27001", "The certifiable information security management standard: risk-driven control selection, continual improvement — the backbone most security programs are mapped onto."),
     ("PCI DSS", "The payment card industry standard for cardholder data: segmentation, access control, monitoring and tested response around the payment path."),
     ("Loi 09-08 — Morocco", "Morocco's personal data protection law: declaration and authorization regimes, controller obligations and security measures, under CNDP oversight."),
   ],
   help_title="How we help",
   help=[
     "Map existing controls to each framework in scope — before buying anything new.",
     "Gap analysis per control, prioritized by risk rather than by audit order.",
     "Evidence produced during operations — logs, access reviews, incident records — not reconstructed for auditors.",
     "Remediation program with owners and dates.",
     "Audit preparation: what is due, to whom, and where the proof lives.",
   ],
   faq=[
     ("Are you certified?", "No certification is claimed that does not exist. Compliance support means mapping, evidence and remediation — validated claims only."),
     ("Which frameworks do you cover?", "Those listed here, plus sector requirements raised during scoping — stated explicitly in each proposal."),
     ("Do you handle reporting deadlines?", "Engagements include the calendar: what is due, to whom, when, and what evidence exists to file."),
   ]),
 "fr": dict(
   title="Conformité et réglementations",
   claim="Les référentiels comme exigences de sécurité — cartographiés, prouvés, auditables.",
   intro="Les programmes de sécurité répondent de plus en plus à des référentiels nommés — par contrat, par secteur ou par la loi. Nous traitons chaque référentiel comme un ensemble d'exigences de sécurité : cartographier les contrôles déjà en place, fermer les écarts qui comptent, et produire les preuves pendant les opérations normales plutôt que de les assembler la semaine avant l'audit.",
   frameworks=[
     ("RGPD", "Le règlement européen sur la protection des données : licéité du traitement, sécurité du traitement et notification des violations sur des échéances réelles — entraînant classification des données, gouvernance des accès et préparation aux incidents."),
     ("NIS2", "La directive européenne sur la cybersécurité étendant les obligations à davantage de secteurs : mesures de gestion des risques, fenêtres de signalement des incidents et responsabilité des dirigeants sur le programme lui-même."),
     ("ISO/IEC 27001", "La norme certifiable de management de la sécurité de l'information : sélection des contrôles pilotée par le risque, amélioration continue — la colonne vertébrale sur laquelle la plupart des programmes sont cartographiés."),
     ("PCI DSS", "Le standard de l'industrie des cartes de paiement pour les données de porteurs : segmentation, contrôle d'accès, supervision et réponse testée autour du chemin de paiement."),
     ("Loi 09-08 — Maroc", "La loi marocaine de protection des données personnelles : régimes de déclaration et d'autorisation, obligations du responsable et mesures de sécurité, sous le contrôle de la CNDP."),
   ],
   help_title="Comment nous aidons",
   help=[
     "Cartographier les contrôles existants sur chaque référentiel du périmètre — avant tout nouvel achat.",
     "Analyse d'écarts par contrôle, priorisée par le risque plutôt que par l'ordre de l'audit.",
     "Des preuves produites pendant les opérations — journaux, revues d'accès, relevés d'incidents — pas reconstruites pour les auditeurs.",
     "Un programme de remédiation avec responsables et échéances.",
     "Préparation d'audit : ce qui est dû, à qui, et où vit la preuve.",
   ],
   faq=[
     ("Êtes-vous certifiés ?", "Aucune certification n'est revendiquée si elle n'existe pas. L'accompagnement conformité, c'est cartographie, preuves et remédiation — des affirmations validées uniquement."),
     ("Quels référentiels couvrez-vous ?", "Ceux listés ici, plus les exigences sectorielles soulevées lors du cadrage — explicitées dans chaque proposition."),
     ("Gérez-vous les échéances de reporting ?", "Les engagements incluent le calendrier : ce qui est dû, à qui, quand, et quelles preuves existent pour déposer."),
   ]),
}

# ---------------------------------------------------------------------------
# Blog (educational articles — real content, no fabricated news)
# ---------------------------------------------------------------------------
BLOG_HUB = {
 "en": dict(title="Blog", claim="Field notes on security that holds — architecture, operations and honest engineering."),
 "fr": dict(title="Blog", claim="Notes de terrain sur une sécurité qui tient — architecture, opérations et ingénierie honnête."),
}

POSTS = [
 dict(slug="zero-trust-five-phases", date="2026-11-29",
   en=dict(title="Zero Trust: five phases that actually matter",
     claim="A practical sequence for programs that must show progress, not slogans.",
     intro="Zero Trust fails as a slogan and works as a sequence. The phases below are ordered so that each one produces visible value on its own — and so that the program survives contact with production.",
     sections=[
       ("Start with what matters", "Inventory the assets, data flows and identities that would end the business if compromised. Zero Trust applied everywhere at once is a project nobody finishes; applied to crown jewels first, it is a program that compounds."),
       ("Make identity the perimeter", "Consolidate authentication on a single identity plane — IAM, MFA, single sign-on — so that policy can follow the user instead of the network. This is the highest-leverage phase: every later control resolves to it."),
       ("Cut standing privilege", "Privileged accounts and over-broad cloud entitlements are the shortest path from any compromise to total control. PAM and entitlement right-sizing (CIEM) remove the keys attackers inherit."),
       ("Instrument before you enforce", "Baseline EDR/XDR visibility and centralized logging before tightening access. Otherwise you cannot tell the impact of your own controls — or investigate the incidents they provoke."),
       ("Enforce per application, then iterate", "Replace broad VPN reach with per-application ZTNA for the systems that matter, segment what remains, and review against real incident data. Zero Trust that never meets production telemetry is decoration."),
     ],
     close="Five phases, in order, each shippable. That is the difference between a Zero Trust program and a Zero Trust poster."),
   fr=dict(title="Zero Trust : cinq phases qui comptent vraiment",
     claim="Une séquence pratique pour des programmes qui doivent montrer des progrès, pas des slogans.",
     intro="Le Zero Trust échoue comme slogan et fonctionne comme séquence. Les phases ci-dessous sont ordonnées pour produire chacune une valeur visible seule — et pour que le programme survive au contact de la production.",
     sections=[
       ("Commencer par ce qui compte", "Recenser les actifs, flux de données et identités dont la compromission mettrait fin à l'activité. Le Zero Trust appliqué partout d'un coup est un projet que personne n'achève ; appliqué d'abord aux joyaux de la couronne, c'est un programme qui capitalise."),
       ("Faire de l'identité le périmètre", "Consolider l'authentification sur un plan d'identité unique — IAM, MFA, authentification unique — pour que la politique suive l'utilisateur plutôt que le réseau. C'est la phase au levier le plus fort : tout contrôle ultérieur s'y résout."),
       ("Supprimer le privilège permanent", "Les comptes privilégiés et les droits cloud trop larges sont le chemin le plus court de n'importe quel compromis vers le contrôle total. Le PAM et le calibrage des droits (CIEM) retirent les clés que les attaquants héritent."),
       ("Instrumenter avant d'imposer", "Établir la visibilité EDR/XDR et la journalisation centralisée avant de restreindre les accès. Sinon impossible de mesurer l'impact de ses propres contrôles — ni d'enquêter sur les incidents qu'ils provoquent."),
       ("Imposer par application, puis itérer", "Remplacer l'étendue VPN large par du ZTNA par application sur les systèmes qui comptent, segmenter le reste, et réviser sur données d'incidents réelles. Un Zero Trust qui ne rencontre jamais la télémétrie de production est de la décoration."),
     ],
     close="Cinq phases, dans l'ordre, chacune livrable. C'est la différence entre un programme Zero Trust et une affiche Zero Trust.")),
 dict(slug="ransomware-defense-fundamentals", date="2026-11-29",
   en=dict(title="Ransomware defense: prepare, detect, respond",
     claim="The chain is long; break it anywhere and the economics collapse.",
     intro="Ransomware is an economy, and defense is about breaking its chain of dependencies — access, movement, encryption, extortion — at more than one point. Three disciplines carry most of the weight.",
     sections=[
       ("Prepare", "Tested backups (restored, not just written), network segmentation, a patching cadence for internet-facing systems, and privileged access under control. Preparation is measured in rehearsals, not documents."),
       ("Detect", "EDR on every endpoint, identity anomaly monitoring, and — most neglected of all — watching the backup infrastructure itself, because that is what the attacker must neutralize first."),
       ("Respond", "A plan with named decision-makers, containment before eradication, and a recovery sequence that restores in business priority order. Response quality is decided in the minutes before leadership arrives."),
     ],
     close="Prepare where it hurts, detect where it moves, respond where it counts — and the extortion economics stop working."),
   fr=dict(title="Défense contre le ransomware : préparer, détecter, répondre",
     claim="La chaîne est longue ; rompez-la n'importe où et son économie s'effondre.",
     intro="Le ransomware est une économie, et la défense consiste à rompre sa chaîne de dépendances — accès, mouvement, chiffrement, extorsion — en plus d'un point. Trois disciplines portent l'essentiel du poids.",
     sections=[
       ("Préparer", "Des sauvegardes testées (restaurées, pas seulement écrites), la segmentation réseau, une cadence de correctifs pour les systèmes exposés à Internet, et des accès privilégiés sous contrôle. La préparation se mesure en répétitions, pas en documents."),
       ("Détecter", "L'EDR sur chaque terminal, la surveillance des anomalies d'identité, et — le plus négligé — la surveillance de l'infrastructure de sauvegarde elle-même, car c'est elle que l'attaquant doit neutraliser en premier."),
       ("Répondre", "Un plan avec des décideurs nommés, l'endiguement avant l'éradication, et une séquence de restauration par ordre de priorité métier. La qualité de réponse se joue dans les minutes qui précèdent l'arrivée de la direction."),
     ],
     close="Préparer là où ça fait mal, détecter là où ça bouge, répondre là où ça compte — et l'économie de l'extorsion cesse de fonctionner.")),

 dict(slug="law-05-20-vital-operator-proof", date="2026-12-01",
   en=dict(title="Law 05-20: what a vital-infrastructure operator must prove",
     claim="The Moroccan framework turns security from intention into evidence — here is what an operator must actually be able to show.",
     intro="Law 05-20 is not a brochure: it attaches binding security, audit and incident-reporting duties to vital-infrastructure operators, with fines that double on repeat offences. The question a CISO should ask is not whether the organization cares about security — it is what it can prove, on paper, on request. This note lists the proof obligations that matter, in the order an inspector or a client will ask for them.",
     sections=[
       ("Know what you are", "The framework presumes an operator knows its vital systems, their interconnections and their data flows. In practice this means a living inventory with named owners — not a slide from a strategy deck. If the inventory is stale, every downstream proof inherits the staleness."),
       ("Prove the controls exist", "Security obligations resolve to demonstrable controls: access governed and reviewed, privileged accounts managed, critical systems hardened and patched on a defined cadence, backups tested rather than assumed. Each control needs an owner, a record and a date — the audit trail is the deliverable."),
       ("Prove you can detect", "Logging has to actually be collected, kept, and watched. This is where most operators fail the proof test: the logs exist, but nobody was looking. Continuous monitoring — internal or contracted — with alert triage that a human performs is the control an examiner probes first."),
       ("Prove you can report", "The framework binds incident notification to deadlines. That obligation cannot be met improvising: it requires a named decision chain, pre-drafted notification templates, and a rehearsed bridge. The written incident review after the fact is part of the same proof chain — regulators read the paper trail, not the adrenaline."),
       ("Prove continuity", "Continuity and recovery plans with tested restore paths close the loop. A recovery plan that has never been exercised is an assumption, not a control. Rehearse it, date it, file it."),
     ],
     close="The law does not ask whether you are secure; it asks what you can evidence. Build the evidence as you build the controls — that is the entire discipline, and it is exactly what a managed 24/7 program produces as a by-product of operating."),
   fr=dict(title="Loi 05-20 : ce qu'un opérateur d'infrastructure vitale doit pouvoir prouver",
     claim="Le cadre marocain fait passer la sécurité de l'intention à la preuve — voici ce qu'un opérateur doit réellement pouvoir montrer.",
     intro="La loi 05-20 n'est pas une plaquette : elle attache des obligations contraignantes de sécurité, d'audit et de notification d'incident aux opérateurs d'infrastructures vitales, avec des amendes doublées en cas de récidive. La question que doit se poser un RSSI n'est pas de savoir si l'organisation se soucie de la sécurité — c'est ce qu'elle peut prouver, sur papier, à la demande. Cette note liste les obligations de preuve qui comptent, dans l'ordre où un inspecteur ou un client les demandera.",
     sections=[
       ("Savoir ce que l'on est", "Le cadre suppose que l'opérateur connaît ses systèmes vitaux, leurs interconnexions et leurs flux de données. En pratique : un inventaire vivant avec des propriétaires nommés — pas une diapositive d'une présentation stratégique. Si l'inventaire est périmé, toute preuve en aval hérite de ce retard."),
       ("Prouver que les contrôles existent", "Les obligations de sécurité se résolvent en contrôles démontrables : accès gouvernés et revus, comptes privilégiés gérés, systèmes critiques durcis et corrigés à un rythme défini, sauvegardes testées plutôt que supposées. Chaque contrôle doit avoir un propriétaire, un enregistrement et une date — la piste d'audit est le livrable."),
       ("Prouver que l'on sait détecter", "Les journaux doivent être réellement collectés, conservés et surveillés. C'est là que la plupart des opérateurs échouent à l'épreuve de la preuve : les journaux existent, mais personne ne les regardait. La surveillance continue — interne ou sous contrat — avec un triage d'alertes effectué par des humains, c'est le contrôle qu'un examinateur sonde en premier."),
       ("Prouver que l'on sait notifier", "Le cadre lie la notification d'incident à des délais. Cette obligation ne se satisfait pas dans l'improvisation : elle exige une chaîne de décision nommée, des modèles de notification pré-rédigés et une cellule de crise répétée. La revue écrite après incident fait partie de la même chaîne de preuve — le régulateur lit la paperasse, pas l'adrénaline."),
       ("Prouver la continuité", "Les plans de continuité et de reprise avec des chemins de restauration testés ferment la boucle. Un plan de reprise jamais exercé est une supposition, pas un contrôle. Répétez-le, datez-le, archivez-le."),
     ],
     close="La loi ne demande pas si vous êtes sécurisé ; elle demande ce que vous pouvez prouver. Construisez la preuve en construisant les contrôles — c'est toute la discipline, et c'est exactement ce qu'un programme géré 24h/24 produit comme sous-produit de son fonctionnement.")),

 dict(slug="passi-how-to-verify-a-security-provider", date="2026-12-01",
   en=dict(title="PASSI: how to verify a security provider in Morocco",
     claim="The qualification exists, the public list does not — here is the checklist that protects you either way.",
     intro="Under Law 05-20, buyers increasingly verify that their audit and security providers hold the DGSSI PASSI qualification before engaging. There is a catch: no public, always-current list of qualified providers is easy to find. That is exactly why the verification has to run in the other direction — you ask the provider, and you know what a real answer looks like. This note is that checklist.",
     sections=[
       ("Ask for the qualification scope, not the badge", "A provider can be qualified for one audit domain and sell you another service. The correct question is: qualified for which domains, valid until when, under which reference? A serious provider answers with the reference and the scope, not with the word 'certified'."),
       ("Ask for proof of operations", "An audit qualification says nothing about a 24/7 SOC. If you are buying detection and response, ask: who watches, from where, in which languages, at what times, and what do they escalate? Ask for the escalation path in writing — names or roles, not a hotline."),
       ("Ask for numbers you can hold them to", "Response engagements are sold with adjectives — 'rapid', 'dedicated', 'senior'. Ask for the three numbers that matter: how fast a human answers, how fast triage starts, how fast you get the written report. If the numbers are not published, they are not commitments."),
       ("Ask what leaving costs", "Lock-in hides in the engagement letter. Ask what happens to your logs, your evidence and your configurations if you leave. A provider confident in its service can describe the exit in one paragraph — documentation, handover, exportable evidence."),
       ("Ask for references you can actually call", "Sector-adjacent references, not logo walls. Two questions settle it: would you re-engage them for an incident at 03:00, and did the written report match what was said in the room?"),
     ],
     close="Qualification opens the door; verification decides who walks through it. Ask the five questions in this note to any provider — including us. The answers are the product."),
   fr=dict(title="PASSI : comment vérifier un prestataire de sécurité au Maroc",
     claim="La qualification existe, la liste publique n'est pas facile à trouver — voici la liste de contrôle qui vous protège dans tous les cas.",
     intro="Dans le cadre de la loi 05-20, les acheteurs vérifient de plus en plus que leurs prestataires d'audit et de sécurité détiennent la qualification PASSI de la DGSSI avant de s'engager. Un détail : aucune liste publique, constamment à jour, des prestataires qualifiés n'est facile à trouver. C'est précisément pour cela que la vérification doit fonctionner dans l'autre sens — vous interrogez le prestataire, et vous savez à quoi ressemble une vraie réponse. Cette note est cette liste de contrôle.",
     sections=[
       ("Exigez le périmètre de la qualification, pas le badge", "Un prestataire peut être qualifié pour un domaine d'audit et vous vendre un autre service. La bonne question : qualifié pour quels domaines, valable jusqu'à quand, sous quelle référence ? Un prestataire sérieux répond avec la référence et le périmètre, pas avec le mot « certifié »."),
       ("Exigez la preuve opérationnelle", "Une qualification d'audit ne dit rien d'un SOC 24h/24. Si vous achetez de la détection et de la réponse, demandez : qui surveille, depuis où, dans quelles langues, à quels horaires, et qu'est-ce qui est escaladé ? Exigez le chemin d'escalade par écrit — des noms ou des rôles, pas un numéro vert."),
       ("Exigez des chiffres opposables", "Les engagements de réponse se vendent avec des adjectifs — « rapide », « dédié », « senior ». Demandez les trois chiffres qui comptent : en combien de temps un humain répond, en combien de temps le triage démarre, en combien de temps vous recevez le rapport écrit. Si les chiffres ne sont pas publiés, ce ne sont pas des engagements."),
       ("Exigez le coût du départ", "L'enfermement se cache dans la lettre d'engagement. Demandez ce qu'il advient de vos journaux, de vos preuves et de vos configurations si vous partez. Un prestataire confiant dans son service décrit la sortie en un paragraphe — documentation, passation, preuves exportables."),
       ("Exigez des références que vous pouvez appeler", "Des références proches de votre secteur, pas des murs de logos. Deux questions suffisent : le réengageriez-vous pour un incident à 03h00, et le rapport écrit a-t-il correspondu à ce qui s'est dit en réunion ?"),
     ],
     close="La qualification ouvre la porte ; la vérification décide qui la franchit. Posez les cinq questions de cette note à n'importe quel prestataire — y compris à nous. Les réponses sont le produit.")),
 dict(slug="morocco-09-08-personal-data-security",
   date="2026-12-02",
   en=dict(title="Law 09-08 in practice: what personal-data security means for your systems",
     claim="Morocco's data protection law is not a paperwork exercise — it sets security obligations your systems must actually meet.",
     intro="Law 09-08 on the protection of personal data, overseen by the CNDP (Commission Nationale de contrôle de la protection des Données à Caractère Personnel), is often reduced to its declaration requirement. But the law and the commission's practice impose concrete security expectations on the systems that process personal data — and incident response does not stop at the border of a filing cabinet.",
     sections=[
      ["Declared is not secured", "Most processing of personal data must be declared to, or authorized by, the CNDP before it starts. The declaration describes purposes, recipients, retention and safeguards — but declaring a processing operation does not make its infrastructure secure. The security obligations exist independently: proportionate technical and organizational measures, protection against unauthorized access, and the ability to answer the commission on how data is actually protected."],
      ["The security measures the law expects", "The implementing provisions and CNDP expectations converge on the fundamentals: access control proportionate to data sensitivity, encryption and pseudonymization where they reduce risk, logging of access and processing, retention limits that are actually enforced, and staff awareness. None of this is exotic — but each must be evidenced, not asserted, if the commission asks."],
      ["Cross-border transfers have rules", "Personal data may only leave Morocco under specific conditions: to a country on the CNDP's approved list, with adequate safeguards, or with authorization. Cloud architecture and SaaS choices are therefore data-protection decisions. A security program that ignores where data physically lands is a program that will discover the issue during an incident."],
      ["Incidents concern more than your SI", "A personal-data breach is simultaneously a security incident and a regulatory event. The response must preserve evidence, contain the breach, and produce the facts the controller needs for accountability — including toward the CNDP where applicable. This is why incident response plans should include data-protection escalation paths, not only technical ones."],
      ["What we check first", "In a 09-08 readiness review, the first questions are boring and decisive: where does personal data actually live, who can access it, what proves retention is enforced, and what happens the day a laptop with client data is stolen. Answering those four with evidence covers most of what the law expects — and most of what attackers exploit."],
     ],
     close="Law 09-08 compliance is a security program with a legal deadline. Treat it as one and the evidence serves both masters."),
   fr=dict(title="Loi 09-08 en pratique : ce que la protection des données impose à vos systèmes",
     claim="La loi marocaine sur la protection des données n'est pas un exercice de paperasse — elle fixe des obligations de sécurité que vos systèmes doivent réellement remplir.",
     intro="La loi 09-08 relative à la protection des données à caractère personnel, supervisée par la CNDP (Commission Nationale de contrôle de la protection des Données à Caractère Personnel), se résume souvent à son obligation de déclaration. Mais la loi et la pratique de la commission imposent des attentes de sécurité concrètes sur les systèmes qui traitent des données personnelles — et la réponse aux incidents ne s'arrête pas aux frontières d'un registre.",
     sections=[
      ["Déclaré n'est pas sécurisé", "La plupart des traitements de données personnelles doivent être déclarés à la CNDP, ou autorisés par elle, avant de commencer. La déclaration décrit finalités, destinataires, conservation et garanties — mais déclarer un traitement ne sécurise pas son infrastructure. Les obligations de sécurité existent indépendamment : mesures techniques et organisationnelles proportionnées, protection contre les accès non autorisés, capacité de répondre à la commission sur la protection réelle des données."],
      ["Les mesures de sécurité attendues", "Les dispositions d'application et les attentes de la CNDP convergent vers les fondamentaux : contrôle d'accès proportionné à la sensibilité, chiffrement et pseudonymisation quand ils réduisent le risque, journalisation des accès et des traitements, durées de conservation réellement appliquées, sensibilisation des équipes. Rien d'exotique — mais chaque point doit être prouvé, pas affirmé, si la commission demande."],
      ["Les transferts hors Maroc ont des règles", "Les données personnelles ne peuvent quitter le Maroc que dans des cas précis : vers un pays figurant sur la liste établie par la CNDP, avec garanties adéquates, ou sur autorisation. Les choix d'architecture cloud et de SaaS sont donc des décisions de protection des données. Un programme de sécurité qui ignore où les données atterrissent physiquement est un programme qui découvrira la question pendant un incident."],
      ["Les incidents concernent plus que votre SI", "Une violation de données personnelles est à la fois un incident de sécurité et un événement réglementaire. La réponse doit préserver les preuves, endiguer la violation et produire les faits dont le responsable de traitement a besoin pour ses comptes — y compris vis-à-vis de la CNDP le cas échéant. C'est pourquoi les plans de réponse aux incidents doivent inclure des chemins d'escalade protection-des-données, pas seulement techniques."],
      ["Ce que nous vérifions en premier", "Dans une revue de préparation 09-08, les premières questions sont ennuyeuses et décisives : où vivent réellement les données personnelles, qui peut y accéder, qu'est-ce qui prouve que la conservation est appliquée, et que se passe-t-il le jour où un portable avec des données clients est volé. Répondre à ces quatre questions avec des preuves couvre l'essentiel de ce que la loi attend — et l'essentiel de ce que les attaquants exploitent."],
     ],
     close="La conformité 09-08 est un programme de sécurité avec une échéance juridique. Traitez-la comme tel et la preuve sert les deux maîtres."),
  ),
 dict(slug="morocco-outsourcing-article-12-controls",
   date="2026-12-02",
   en=dict(title="Outsourcing sensitive IT under Law 05-20: the controls article 12 actually requires",
     claim="Morocco's cybersecurity law makes the outsourcing contract a security document — here is what to verify before signing.",
     intro="Article 12 of Law 05-20 on cybersecurity requires that any outsourcing of a sensitive information system be governed by a contract under Moroccan law containing security commitments. For organizations entrusting infrastructure or services to third parties, the question is not whether to sign — it is what the contract must actually contain, and what controls prove it is honored.",
     sections=[
      ["The contract is a control", "The law's requirement turns the outsourcing contract into a security control in its own right. At minimum it must cover the protection commitments applied to the system, the obligations of the provider, and the conditions under which the arrangement can be audited. A contract that is silent on evidence, incident notification and reversibility is a contract that fails the spirit of the article, not just its letter."],
      ["Sensitive systems deserve the name", "What counts as sensitive is defined in relation to the organization's missions and the national reference frameworks promoted by the DGSSI, the national cybersecurity authority attached to the defense administration. Identifying sensitivity is not a one-time classification: it changes with the data processed and the services enabled, and it determines which controls the outsourcing must carry."],
      ["The four clauses that matter", "In practice, four families of clauses decide whether article 12 is met: security commitments mapped to the sensitivity of the system (not generic best-effort language); incident notification with deadlines and formats; audit and evidence rights, including the right to verify the provider's controls; and reversibility — the guaranteed ability to recover data and operations at contract end. Providers who resist any of the four are telling you something."],
      ["Verification is ongoing, not a signature", "A compliant contract is verified through its lifetime: evidence of the provider's controls on a fixed cadence, incident exercises that test the notification path, and reversibility tests before they are needed under pressure. The law sets the frame; operations make it real."],
      ["What we check before you sign", "For an outsourcing under article 12, our review starts from the sensitivity classification, maps the four clause families against the draft contract, and lists the controls the provider must evidence — so the signature happens with eyes open and the audit trail exists from day one."],
     ],
     close="Article 12 is an opportunity in disguise: it forces the security conversation into the contract, where it has teeth."),
   fr=dict(title="Externaliser un SI sensible au regard de la loi 05-20 : les contrôles que l'article 12 exige vraiment",
     claim="La loi marocaine sur la cybersécurité fait du contrat d'externalisation un document de sécurité — voici quoi vérifier avant de signer.",
     intro="L'article 12 de la loi 05-20 relative à la cybersécurité exige que toute externalisation d'un système d'information sensible soit encadrée par un contrat de droit marocain comportant des engagements de protection. Pour les organisations qui confient tout ou partie de leur SI à des tiers, la question n'est pas de signer ou non — c'est ce que le contrat doit réellement contenir, et quels contrôles prouvent qu'il est honoré.",
     sections=[
      ["Le contrat est un contrôle", "L'exigence de la loi fait du contrat d'externalisation un contrôle de sécurité à part entière. Il doit couvrir au minimum les engagements de protection appliqués au système, les obligations du prestataire et les conditions d'audit de l'arrangement. Un contrat muet sur les preuves, la notification d'incident et la réversibilité est un contrat qui manque l'esprit de l'article, pas seulement sa lettre."],
      ["« Sensible » se mérite", "La sensibilité se définit par rapport aux missions de l'organisation et aux référentiels nationaux promus par la DGSSI, autorité nationale de cybersécurité rattachée à l'administration de la Défense. Classifier n'est pas un exercice unique : cela évolue avec les données traitées et les services activés, et cela détermine les contrôles que l'externalisation doit porter."],
      ["Les quatre familles de clauses qui comptent", "En pratique, quatre familles de clauses décident de la conformité à l'article 12 : les engagements de sécurité cartographiés sur la sensibilité du système (pas du langage générique de meilleur effort) ; la notification d'incident avec délais et formats ; les droits d'audit et de preuve, y compris vérifier les contrôles du prestataire ; et la réversibilité — la capacité garantie de récupérer données et exploitation à l'échéance. Un prestataire qui résiste sur l'un des quatre vous dit quelque chose."],
      ["La vérification est continue, pas une signature", "Un contrat conforme se vérifie tout au long de sa vie : preuves des contrôles du prestataire à cadence fixe, exercices d'incident qui testent le chemin de notification, tests de réversibilité avant d'en avoir besoin sous pression. La loi fixe le cadre ; l'exploitation le rend réel."],
      ["Ce que nous vérifions avant signature", "Pour une externalisation relevant de l'article 12, notre revue part de la classification de sensibilité, confronte les quatre familles de clauses au projet de contrat, et liste les contrôles que le prestataire devra prouver — pour que la signature se fasse les yeux ouverts et que la piste d'audit existe dès le premier jour."],
     ],
     close="L'article 12 est une opportunité déguisée : il force la conversation sécurité dans le contrat, là où elle a des dents."),
  ),

 # ---- Chantier 30 : branche Cryptographic Intelligence & PQC Readiness ----
 dict(slug="nist-ir-8547-what-changes", date="2026-12-03",
   en=dict(title="NIST IR 8547 is final: what the 2030 and 2035 deadlines actually say",
     claim="The report that ended the debate about when — and it is stricter than the draft.",
     intro="On October 27, 2026, NIST published the final version of IR 8547, its report on transitioning to post-quantum cryptography standards. It replaces the November 2024 draft, and the difference matters: the final text is stricter.",
     sections=[
      ["What the report is", "IR 8547 maps each quantum-vulnerable algorithm family to its post-quantum replacement — ML-KEM (FIPS 203) for key establishment, ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) for signatures — and sets the schedule for retiring the old ones. It is the technical reference behind the US federal migration program: Executive Order 14412 and OMB memorandum M-26-15 both direct agencies to align their plans with it."],
      ["What changed from the draft", "The draft deprecated only 112-bit security parameter sets — such as RSA-2048 — after 2030, which left RSA-3072, P-256 and Ed25519 looking acceptable until 2035. The final report removes that distinction: every quantum-vulnerable public-key algorithm is deprecated after 2030 and disallowed after 2035, regardless of key size. Roadmaps that treated today's strong classical defaults as safe through 2035 need revisiting."],
      ["The dates that bind first", "US federal high-value assets and high-impact systems must use post-quantum key establishment by December 31, 2030, and post-quantum digital signatures by December 31, 2031. Federal agencies must support TLS 1.3 by January 2, 2030, and SHA-1 is disallowed in FIPS-validated modules after 2030. A proposed FAR rule would extend the 2030 requirement to covered contractors — which is how these dates reach commercial supply chains."],
      ["What it means outside the United States", "IR 8547 is written for federal systems, but NIST positions it as a blueprint for critical-infrastructure operators and other organizations, and vendors are unlikely to maintain separate federal and commercial cryptographic baselines for long. Most national authorities align with NIST standards; organizations outside the US will feel the transition through the products and services they buy."],
      ["Where to start", "Not with mathematics — with discovery. OMB's phase model begins with an inventory of where cryptography is used, and CISA is directed to publish minimum elements for a cryptographic bill of materials (CBOM). NIST recommends ML-KEM-768 as the default parameter set and explicitly permits hybrid key establishment during the transition. The organizations that will meet 2030 comfortably are the ones building the inventory now."],
     ],
     close="The question is no longer whether the transition happens, only whether your inventory exists when the deadlines arrive."),
   fr=dict(title="NIST IR 8547 est final : ce que disent vraiment les échéances 2030 et 2035",
     claim="Le rapport qui a clos le débat sur le quand — et il est plus strict que le brouillon.",
     intro="Le 27 octobre 2026, le NIST a publié la version finale de l'IR 8547, son rapport sur la transition vers les normes de cryptographie post-quantique. Il remplace le brouillon de novembre 2024, et la différence compte : le texte final est plus strict.",
     sections=[
      ["Ce qu'est le rapport", "L'IR 8547 associe chaque famille d'algorithmes vulnérables à son remplaçant post-quantique — ML-KEM (FIPS 203) pour l'établissement de clé, ML-DSA (FIPS 204) et SLH-DSA (FIPS 205) pour les signatures — et fixe le calendrier de retraite des anciens. C'est la référence technique du programme de migration fédéral américain : l'Executive Order 14412 et le mémorandum OMB M-26-15 demandent tous deux aux agences d'aligner leurs plans sur lui."],
      ["Ce qui a changé par rapport au brouillon", "Le brouillon ne dépréciait après 2030 que les jeux de paramètres à sécurité de 112 bits — comme RSA-2048 — ce qui laissait croire RSA-3072, P-256 et Ed25519 acceptables jusqu'en 2035. Le rapport final supprime cette distinction : tout algorithme à clé publique vulnérable est déprécié après 2030 et interdit après 2035, quelle que soit la taille de clé. Les feuilles de route qui traitaient les défauts classiques « forts » d'aujourd'hui comme sûrs jusqu'en 2035 sont à revoir."],
      ["Les dates qui engagent en premier", "Les actifs fédéraux américains à haute valeur et les systèmes à fort impact doivent utiliser l'établissement de clé post-quantique au 31 décembre 2030, et les signatures numériques post-quantiques au 31 décembre 2031. Les agences fédérales doivent prendre en charge TLS 1.3 au 2 janvier 2030, et SHA-1 est interdit dans les modules validés FIPS après 2030. Une règle FAR proposée étendrait l'exigence 2030 aux sous-traitants couverts — c'est ainsi que ces dates atteignent les chaînes d'approvisionnement commerciales."],
      ["Ce que cela signifie hors des États-Unis", "L'IR 8547 est écrit pour les systèmes fédéraux, mais le NIST le présente comme une feuille de route pour les opérateurs d'infrastructures critiques et les autres organisations, et les fournisseurs ne maintiendront pas longtemps deux bases cryptographiques distinctes, fédérale et commerciale. La plupart des autorités nationales s'alignent sur les normes NIST ; les organisations hors des États-Unis ressentiront la transition à travers les produits et services qu'elles achètent."],
      ["Par où commencer", "Pas par les mathématiques — par la découverte. Le modèle de phases de l'OMB commence par un inventaire des usages de la cryptographie, et la CISA doit publier les éléments minimaux d'une nomenclature cryptographique (CBOM). Le NIST recommande ML-KEM-768 comme jeu de paramètres par défaut et autorise explicitement l'établissement de clé hybride pendant la transition. Les organisations qui traverseront 2030 sans crise sont celles qui construisent l'inventaire maintenant."],
     ],
     close="La question n'est plus de savoir si la transition aura lieu, mais si votre inventaire existera quand les échéances arriveront.")),
 dict(slug="cryptographic-inventory-where-rsa-hides", date="2026-12-03",
   en=dict(title="Cryptographic inventory: where RSA actually hides in a modern enterprise",
     claim="Certificates are the visible fraction. The migration plan has to find the rest.",
     intro="Every post-quantum roadmap starts with the same instruction: inventory your cryptography. Most organizations discover that the certificate list they maintain is the small, visible part of a much larger surface.",
     sections=[
      ["The visible part", "Public TLS certificates are the easy ten percent: certificate transparency logs and external scans will find them. Internal PKI, API gateways and load balancers take slightly more work, but they remain documented infrastructure with owners."],
      ["The parts nobody lists", "Then it goes dark: embedded keys in vendor appliances and IoT firmware, code-signing certificates in CI pipelines, SSH host keys accumulated over a decade, SSO tokens and session cookies, database and backup encryption, message-level crypto in middleware, keys inside HSMs under split custody — and encrypted archives whose confidentiality must outlive every system that created them."],
      ["Why this blocks the migration", "NIST IR 8547 deprecates every quantum-vulnerable public-key algorithm after 2030, regardless of key size. You cannot sequence what you cannot see: an appliance with an embedded RSA key that only the vendor can replace is a dependency on someone else's roadmap — and it needs to be in your inventory years before it needs to be in your migration."],
      ["How discovery actually works", "A defensible inventory combines several sources: certificate and endpoint scanning, protocol negotiation logs, configuration and code scanning, vendor declarations — a cryptographic bill of materials, CBOM — and interviews with system owners to classify data by how long it must stay confidential. That lifetime, not the algorithm alone, is what sets priority."],
      ["From inventory to plan", "Once mapped, each dependence is ranked on three axes: what it protects, how long that must remain confidential, and how hard the replacement is. That ranking — not the deadline — determines the order of migration, and it is exactly what our cryptographic intelligence branch builds."],
     ],
     close="The transition will be won by the organizations that know what they run. Start the inventory before the roadmap; the roadmap writes itself from there."),
   fr=dict(title="Inventaire cryptographique : où se cache vraiment RSA dans l'entreprise moderne",
     claim="Les certificats sont la fraction visible. Le plan de migration doit trouver le reste.",
     intro="Toute feuille de route post-quantique commence par la même consigne : inventorier votre cryptographie. La plupart des organisations découvrent que la liste de certificats qu'elles tiennent n'est que la partie visible — et minime — d'une surface bien plus vaste.",
     sections=[
      ["La partie visible", "Les certificats TLS publics sont les dix pourcents faciles : les journaux de transparence des certificats et les scans externes les trouvent. La PKI interne, les passerelles API et les répartiteurs de charge demandent un peu plus de travail, mais restent de l'infrastructure documentée, avec des propriétaires."],
      ["Ce que personne ne liste", "Puis ça devient sombre : les clés embarquées dans les appliances fournisseurs et les micrologiciels IoT, les certificats de signature de code dans les chaînes CI, les clés hôtes SSH accumulées sur une décennie, les jetons SSO et cookies de session, le chiffrement des bases et des sauvegardes, la cryptographie au niveau message dans le middleware, les clés dans des HSM sous garde partagée — et les archives chiffrées dont la confidentialité doit survivre à tous les systèmes qui les ont créées."],
      ["Pourquoi cela bloque la migration", "NIST IR 8547 déprécie tous les algorithmes à clé publique vulnérables après 2030, quelle que soit la taille de clé. On ne peut pas séquencer ce qu'on ne voit pas : une appliance avec une clé RSA embarquée que seul le fournisseur peut remplacer est une dépendance à la feuille de route de quelqu'un d'autre — et elle doit figurer dans votre inventaire des années avant de figurer dans votre migration."],
      ["Comment la découverte fonctionne vraiment", "Un inventaire défendable combine plusieurs sources : scans de certificats et de points de terminaison, journaux de négociation de protocoles, analyse de configurations et de code, déclarations des fournisseurs — une nomenclature cryptographique, CBOM — et les entretiens avec les propriétaires de systèmes pour classer les données selon leur durée de confidentialité requise. Cette durée de vie, et pas l'algorithme seul, fixe la priorité."],
      ["De l'inventaire au plan", "Une fois cartographiée, chaque dépendance est notée sur trois axes : ce qu'elle protège, combien de temps cela doit rester confidentiel, et la difficulté du remplacement. Ce classement — et non l'échéance — détermine l'ordre de migration, et c'est exactement ce que construit notre branche d'intelligence cryptographique."],
     ],
     close="La transition sera gagnée par les organisations qui savent ce qu'elles exploitent. Commencez l'inventaire avant la feuille de route ; la feuille de route s'écrit toute seule ensuite.")),
]

# Related content per post: (path-suffix, en title, fr title, en desc, fr desc)
POST_RELATED = {
 "morocco-09-08-personal-data-security": [
   ("/blog/morocco-outsourcing-article-12-controls", "Outsourcing under Law 05-20, article 12", "Externalisation et loi 05-20, article 12", "The controls the outsourcing contract must carry.", "Les contrôles que le contrat d'externalisation doit porter."),
   ("/compliance", "Compliance: frameworks and controls", "Conformité : cadres et contrôles", "Frameworks mapped to the controls that satisfy them.", "Les cadres mappés aux contrôles qui les satisfont."),
   ("/services/incident-response", "Incident response: published targets", "Réponse aux incidents : objectifs publiés", "Numbers you can hold us to — engagement, triage, written reporting.", "Des engagements chiffrés — engagement, triage, rapport écrit."),
 ],
 "morocco-outsourcing-article-12-controls": [
   ("/blog/morocco-09-08-personal-data-security", "Law 09-08: personal-data security in practice", "Loi 09-08 : la sécurité des données personnelles en pratique", "What data protection actually requires from your systems.", "Ce que la protection des données exige réellement de vos systèmes."),
   ("/blog/law-05-20-vital-operator-proof", "Law 05-20: what a vital operator must prove", "Loi 05-20 : ce qu'un opérateur d'infrastructure vitale doit prouver", "The proof obligations, in examiner order.", "Les obligations de preuve, dans l'ordre de l'examinateur."),
   ("/solutions/zero-trust-transformation", "Zero Trust transformation", "Transformation Zero Trust", "Explicit access decisions, architecture first.", "Des décisions d'accès explicites, l'architecture d'abord."),
 ],
 "law-05-20-vital-operator-proof": [
   ("/compliance", "Compliance: frameworks and controls", "Conformité : cadres et contrôles", "Frameworks mapped to the controls that satisfy them.", "Les cadres mappés aux contrôles qui les satisfont."),
   ("/services/incident-response", "Incident response: published targets", "Réponse aux incidents : objectifs publiés", "Numbers you can hold us to — engagement, triage, written reporting.", "Des engagements chiffrés — engagement, triage, rapport écrit."),
   ("/resources/glossary", "The cybersecurity glossary", "Le glossaire de la cybersécurité", "44 reference terms, clearly defined.", "44 termes de référence, définis clairement."),
 ],
 "passi-how-to-verify-a-security-provider": [
   ("/blog/law-05-20-vital-operator-proof", "Law 05-20: what a vital-infrastructure operator must prove", "Loi 05-20 : ce qu'un opérateur d'infrastructure vitale doit pouvoir prouver", "The proof obligations, in examiner order.", "Les obligations de preuve, dans l'ordre de l'examinateur."),
   ("/compliance", "Compliance: frameworks and controls", "Conformité : cadres et contrôles", "Frameworks mapped to the controls that satisfy them.", "Les cadres mappés aux contrôles qui les satisfont."),
   ("/pricing", "Engagement models", "Modèles d'engagement", "Three shapes, five cost drivers, zero blind quotes.", "Trois formes, cinq facteurs de coût, aucun devis aveugle."),
 ],
 "zero-trust-five-phases": [
   ("/blog/law-05-20-vital-operator-proof", "Law 05-20: what a vital-infrastructure operator must prove", "Loi 05-20 : ce qu'un opérateur d'infrastructure vitale doit pouvoir prouver", "The proof obligations, in the order an examiner asks for them.", "Les obligations de preuve, dans l'ordre où un examinateur les demande."),
   ("/solutions/zero-trust-transformation", "Zero Trust Transformation", "Transformation Zero Trust",
    "The program behind the phases.", "Le programme derrière les phases."),
   ("/resources/glossary/ztna", "ZTNA — Zero Trust Network Access", "ZTNA — accès réseau Zero Trust",
    "The access model that replaces VPN reach.", "Le modèle d'accès qui remplace l'étendue VPN."),
   ("/blog/ransomware-defense-fundamentals", "Ransomware defense: prepare, detect, respond", "Défense contre le ransomware : préparer, détecter, répondre",
    "The other chain worth breaking.", "L'autre chaîne à rompre."),
 ],
 "ransomware-defense-fundamentals": [
   ("/blog/law-05-20-vital-operator-proof", "Law 05-20: what a vital-infrastructure operator must prove", "Loi 05-20 : ce qu'un opérateur d'infrastructure vitale doit pouvoir prouver", "The proof obligations, in the order an examiner asks for them.", "Les obligations de preuve, dans l'ordre où un examinateur les demande."),
   ("/solutions/ransomware-defense", "Ransomware Defense", "Défense contre le ransomware",
    "The full defense program.", "Le programme de défense complet."),
   ("/resources/glossary/edr", "EDR — Endpoint Detection & Response", "EDR — détection et réponse sur les terminaux",
    "Where intrusions become visible.", "Là où les intrusions deviennent visibles."),
   ("/blog/zero-trust-five-phases", "Zero Trust: five phases that actually matter", "Zero Trust : cinq phases qui comptent vraiment",
    "The sequence that shrinks the blast radius.", "La séquence qui réduit le périmètre d'impact."),
 ],
 # ---- Chantier 30 : branche Cryptographic Intelligence & PQC Readiness ----
 "nist-ir-8547-what-changes": [
   ("/crypto-intelligence", "Cryptographic Intelligence: the branch", "Intelligence cryptographique : la branche",
    "Discovery, risk and migration — the specialized branch behind this note.", "Découverte, risque et migration — la branche de spécialisation derrière cette note."),
   ("/services/pqc-readiness", "Post-Quantum Readiness Review", "Revue de préparation post-quantique",
    "The scoped engagement that turns the schedule into your plan.", "L'engagement à périmètre défini qui transforme le calendrier en votre plan."),
   ("/resources/glossary/nist-ir-8547", "NIST IR 8547: the definition", "NIST IR 8547 : la définition",
    "The transition report, defined in plain terms.", "Le rapport de transition, défini simplement."),
 ],
 "cryptographic-inventory-where-rsa-hides": [
   ("/crypto-intelligence", "Cryptographic Intelligence: the branch", "Intelligence cryptographique : la branche",
    "Inventory, risk ranking and migration engineering.", "Inventaire, classement des risques et ingénierie de migration."),
   ("/blog/nist-ir-8547-what-changes", "NIST IR 8547 is final", "NIST IR 8547 est final",
    "What the 2030 and 2035 deadlines actually say.", "Ce que disent vraiment les échéances 2030 et 2035."),
   ("/resources/glossary/cbom", "CBOM: the definition", "CBOM : la définition",
    "The cryptographic bill of materials, defined.", "La nomenclature cryptographique, définie."),
 ],
}
