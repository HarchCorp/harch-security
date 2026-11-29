# -*- coding: utf-8 -*-
"""Harch Security — product data (2/2): Security Operations, Cloud Security, Identity Security, AI Security."""

PRODUCTS2 = []

def P(slug, group, en, fr):
    PRODUCTS2.append({"slug": slug, "group": group, "en": en, "fr": fr})

# ---------------------------------------------------------- SECURITY OPERATIONS (5)
P("siem", "security-operations",
  en=dict(title="SIEM — Security Information & Event Management",
    claim="Centralize every security log, alert on what matters, prove compliance.",
    intro="A SIEM collects and normalizes logs from across the estate — firewalls, servers, applications, identity providers — and correlates them into searchable events and alerts. It is the record of evidence for both investigation and compliance.",
    caps=[
      ("Log centralization", "One timeline across every source, normalized into a common schema."),
      ("Correlation rules", "Multi-source logic turns scattered events into meaningful incidents."),
      ("Long-term retention", "Searchable history for investigations and regulatory evidence."),
      ("Investigation tooling", "Query language and pivot workflows to reconstruct what happened, when and where."),
    ],
    uses=[
      "Meeting audit requirements that demand centralized, tamper-evident logging.",
      "Investigating incidents across siloed systems from one console.",
      "Feeding detection engineering with historical data on what attacks looked like.",
    ],
    faq=[
      ("What makes a modern SIEM different?",
       "Modern platforms ingest and search at cloud scale, embed detection-as-code workflows, and feed analytics directly — where legacy SIEMs mostly stored events and ran static rules."),
      ("SIEM versus XDR — do they compete?",
       "They serve overlapping but distinct missions: XDR is detection-first across layers; SIEM is broader data and compliance scope. Most mature programs run both, integrated."),
    ]),
  fr=dict(title="SIEM — gestion des informations et événements de sécurité",
    claim="Centralisez tous les journaux de sécurité, alertez sur ce qui compte, prouvez la conformité.",
    intro="Un SIEM collecte et normalise les journaux de tout le parc — pare-feux, serveurs, applications, fournisseurs d'identité — et les corrèle en événements et alertes interrogeables. C'est le registre de preuve pour l'enquête comme pour la conformité.",
    caps=[
      ("Centralisation des journaux", "Une seule chronologie sur toutes les sources, normalisée en schéma commun."),
      ("Règles de corrélation", "Une logique multi-sources transforme les événements dispersés en incidents parlants."),
      ("Rétention long terme", "Un historique interrogeable pour les enquêtes et les preuves réglementaires."),
      ("Outils d'investigation", "Langage de requête et pivots pour reconstruire ce qui s'est passé, quand et où."),
    ],
    uses=[
      "Satisfaire des audits exigeant une journalisation centralisée et infalsifiable.",
      "Enquêter à travers des systèmes cloisonnés depuis une seule console.",
      "Nourrir l'ingénierie de détection avec l'historique réel des attaques observées.",
    ],
    faq=[
      ("Qu'est-ce qui distingue un SIEM moderne ?",
       "Les plateformes modernes ingèrent et interrogent à l'échelle du cloud, intègrent des flux de détection-as-code et alimentent directement l'analytique — quand les SIEM historiques stockaient surtout des événements avec des règles statiques."),
      ("SIEM ou XDR — sont-ils concurrents ?",
       "Ils se recouvrent sans se remplacer : le XDR est détection-d'abord sur toutes les couches ; le SIEM a une portée données et conformité plus large. Les programmes matures les combinent, intégrés."),
    ]))

P("soar", "security-operations",
  en=dict(title="SOAR — Security Orchestration, Automation & Response",
    claim="Let analysts run playbooks, not repetitive clicking.",
    intro="SOAR connects your security tools through APIs and runs playbooks on them automatically: enrich alerts, isolate hosts, disable accounts, open tickets. The repetitive middle of incident handling becomes machine work.",
    caps=[
      ("Playbook automation", "Response steps execute consistently in seconds instead of being forgotten under alert load."),
      ("Tool integration", "Firewalls, EDR, identity, ticketing and messaging orchestrated from one place."),
      ("Case management", "Each incident carries its timeline, evidence and decisions for handover and review."),
      ("Metrics that improve operations", "Time-to-contain and playbook success rates measured per process, not guessed."),
    ],
    uses=[
      "Auto-triaging low-severity alerts so analysts see only what needs judgment.",
      "Standardizing containment actions across the whole toolchain.",
      "Documenting response quality for post-incident reviews and auditors.",
    ],
    faq=[
      ("Does automation replace analysts?",
       "No — it removes the mechanical work around judgment. Analysts decide; automation executes the playbook and records everything."),
      ("Where should a SOAR program start?",
       "With the highest-volume, lowest-judgment tasks: enrichment, deduplication, standard containment. Expand as trust in playbooks grows."),
    ]),
  fr=dict(title="SOAR — orchestration, automatisation et réponse de sécurité",
    claim="Laissez les analystes exécuter des playbooks, pas des clics répétitifs.",
    intro="Le SOAR connecte vos outils de sécurité par API et exécute automatiquement des playbooks : enrichissement des alertes, isolation des hôtes, désactivation de comptes, création de tickets. Le cœur répétitif du traitement d'incident devient travail de machine.",
    caps=[
      ("Automatisation par playbook", "Les étapes de réponse s'exécutent en secondes, uniformément, au lieu d'être oubliées sous la charge d'alertes."),
      ("Intégration d'outils", "Pare-feux, EDR, identité, ticketing et messagerie orchestrés depuis un seul point."),
      ("Gestion de cas", "Chaque incident porte sa chronologie, ses preuves et ses décisions pour la transmission et la relecture."),
      ("Indicateurs qui améliorent l'exploitation", "Délai d'endiguement et taux de succès des playbooks mesurés par processus, pas estimés."),
    ],
    uses=[
      "Trier automatiquement les alertes de faible gravité : les analystes ne voient que ce qui exige un jugement.",
      "Harmoniser les actions d'endiguement sur toute la chaîne d'outils.",
      "Documenter la qualité de la réponse pour les revues post-incident et les auditeurs.",
    ],
    faq=[
      ("L'automatisation remplace-t-elle les analystes ?",
       "Non — elle retire le travail mécanique autour du jugement. Les analystes décident ; l'automatisation exécute le playbook et enregistre tout."),
      ("Par où commencer un programme SOAR ?",
       "Par les tâches à plus fort volume et plus faible jugement : enrichissement, déduplication, endiguement standard. Élargir à mesure que la confiance dans les playbooks grandit."),
    ]))

P("threat-intelligence", "security-operations",
  en=dict(title="Threat Intelligence Platform (TIP)",
    claim="Turn external intelligence into detection, priorities and decisions.",
    intro="A threat intelligence platform ingests and deduplicates intelligence from feeds, vendor telemetry and research, then operationalizes it: enriching alerts, driving blocklists and mapping adversary behavior against your actual exposures.",
    caps=[
      ("Feed aggregation", "Commercial, open-source and internal sources normalized into one deduplicated view."),
      ("Enrichment at triage", "Indicators in alerts resolved to campaigns, actors and confidence in seconds."),
      ("Adversary tracking", "Techniques mapped to MITRE ATT&CK so you can test coverage instead of collecting trivia."),
      ("Priority by relevance", "Intel scored against your industry, geography and technology stack."),
    ],
    uses=[
      "Answering 'are we exposed to this campaign?' in minutes, not days.",
      "Feeding detection engineering with validated, deduplicated indicators.",
      "Briefing leadership on threat trends relevant to your specific sector.",
    ],
    faq=[
      ("What is the difference between data, information and intelligence?",
       "Data is a raw indicator; information adds context; intelligence adds analysis and relevance to your decisions. A TIP is what converts the first into the last."),
      ("How do I measure the value of a TIP?",
       "By operational outcomes: percent of detections enriched, time to assess campaign impact, blocked indicator hits — not by feed volume."),
    ]),
  fr=dict(title="Plateforme de renseignement sur les menaces (TIP)",
    claim="Transformez le renseignement externe en détection, priorités et décisions.",
    intro="Une plateforme de renseignement sur les menaces ingère et déduplique le renseignement issu de flux, télémétries fournisseurs et recherches, puis l'opérationnalise : enrichissement des alertes, alimentation des listes de blocage, confrontation des comportements d'adversaire à vos expositions réelles.",
    caps=[
      ("Agrégation des flux", "Sources commerciales, open source et internes normalisées en une vue dédupliquée."),
      ("Enrichissement au triage", "Les indicateurs des alertes résolus en campagnes, acteurs et niveaux de confiance en secondes."),
      ("Suivi d'adversaires", "Techniques cartographiées sur MITRE ATT&CK pour tester votre couverture plutôt que collectionner des anecdotes."),
      ("Priorité par pertinence", "Renseignement noté selon votre secteur, votre géographie et votre pile technologique."),
    ],
    uses=[
      "Répondre en minutes, pas en jours, à « sommes-nous exposés à cette campagne ? ».",
      "Nourrir l'ingénierie de détection avec des indicateurs validés et dédupliqués.",
      "Briefer la direction sur les tendances de menaces propres à votre secteur.",
    ],
    faq=[
      ("Quelle différence entre données, information et renseignement ?",
       "La donnée est un indicateur brut ; l'information ajoute le contexte ; le renseignement ajoute l'analyse et la pertinence pour vos décisions. La TIP convertit la première en dernier."),
      ("Comment mesurer la valeur d'une TIP ?",
       "Aux résultats opérationnels : part de détections enrichies, délai d'évaluation d'impact d'une campagne, détections sur indicateurs bloqués — pas au volume de flux."),
    ]))

P("vulnerability-management", "security-operations",
  en=dict(title="Vulnerability Management",
    claim="Fix what matters, in order, with evidence that it is fixed.",
    intro="Vulnerability management is the discipline of discovering weaknesses across the estate, scoring them in context — exploitability, exposure, asset criticality — driving remediation, and verifying closure.",
    caps=[
      ("Continuous discovery", "Scans, agents and cloud APIs keep the inventory current instead of quarterly-stale."),
      ("Risk-based prioritization", "Exploit availability, internet exposure and asset importance rank what gets fixed first."),
      ("Remediation workflows", "Findings routed to owners with SLAs, tracked to verified closure."),
      ("Validation", "Re-testing proves the fix, closing the loop with evidence."),
    ],
    uses=[
      "Escaping scan-report paralysis with an ordered, owned fix queue.",
      "Patching internet-facing systems within days of critical disclosure.",
      "Prioritizing effort when the backlog exceeds any team's capacity.",
    ],
    faq=[
      ("Why not just patch everything critical immediately?",
       "Because capacity is finite and most CVEs never see exploitation in the wild. Contextual ranking fixes the exposed, exploitable and critical first — at the same total effort."),
      ("How does VM relate to exposure management?",
       "Vulnerabilities are one class of exposure among misconfigurations, entitlements and attack-surface gaps. Exposure management aggregates them into one prioritized picture."),
    ]),
  fr=dict(title="Gestion des vulnérabilités",
    claim="Corrigez ce qui compte, dans l'ordre, avec la preuve que c'est corrigé.",
    intro="La gestion des vulnérabilités est la discipline qui découvre les faiblesses du parc, les note en contexte — exploitabilité, exposition, criticité des actifs —, pilote la remédiation et vérifie la clôture.",
    caps=[
      ("Découverte continue", "Scans, agents et API cloud maintiennent l'inventaire à jour, au lieu d'un cliché trimestriel périmé."),
      ("Priorisation par le risque", "Disponibilité d'exploit, exposition internet et importance des actifs ordonnent les correctifs."),
      ("Flux de remédiation", "Constats aiguillés vers des responsables avec des SLA, suivis jusqu'à clôture vérifiée."),
      ("Validation", "Les retests prouvent le correctif, bouclant le cycle avec preuves."),
    ],
    uses=[
      "Sortir de la paralysie du rapport de scan par une file de correctifs ordonnée et possédée.",
      "Corriger les systèmes exposés à internet en quelques jours après une divulgation critique.",
      "Prioriser l'effort quand le retard dépasse la capacité de toute équipe.",
    ],
    faq=[
      ("Pourquoi ne pas tout corriger immédiatement ?",
       "Parce que la capacité est finie et que la plupart des CVE ne sont jamais exploitées. Le classement contextuel corrige d'abord l'exposé, l'exploitable et le critique — à effort total égal."),
      ("Quel lien avec la gestion des expositions ?",
       "Les vulnérabilités sont une classe d'exposition parmi malfaçons, droits et angles d'attaque. La gestion des expositions les agrège en une seule image priorisée."),
    ]))

P("attack-surface-management", "security-operations",
  en=dict(title="Attack Surface Management (ASM)",
    claim="Discover what you exposed — including what nobody admitted owning.",
    intro="Attack surface management continuously maps your external footprint: domains, subdomains, certificates, services, shadow APIs, exposed credentials. It sees your organization the way an attacker sees it — from the outside.",
    caps=[
      ("External discovery", "Internet-wide scanning finds assets nobody documented, from forgotten subdomains to test systems."),
      ("Cloud and SaaS footprint", "Public buckets, exposed storage, misconfigured services and dangling DNS inventoried automatically."),
      ("Exposure scoring", "Every finding rated by exploitability and blast radius for a defensible fix order."),
      ("Continuous monitoring", "New exposures alert within hours of appearing — not at next quarter's audit."),
    ],
    uses=[
      "Finding the unknown-exposed assets attackers find first.",
      "Cleaning up post-acquisition and post-project sprawl.",
      "Continuous verification that decommissioned systems are actually gone.",
    ],
    faq=[
      ("How is ASM different from vulnerability scanning?",
       "Scanners assess known assets. ASM first discovers the asset universe from the outside — including the unknown ones — before assessing what they expose."),
      ("What is a shadow asset?",
       "Any internet-facing system outside official inventory — spun up for a project, a test or a demo, then forgotten. Attackers routinely find them within days."),
    ]),
  fr=dict(title="Gestion de la surface d'attaque (ASM)",
    claim="Découvrez ce que vous exposez — y compris ce que personne n'a reconnu posséder.",
    intro="La gestion de la surface d'attaque cartographie en continu votre empreinte externe : domaines, sous-domaines, certificats, services, shadow APIs, identifiants exposés. Elle voit votre organisation comme la voit un attaquant — de l'extérieur.",
    caps=[
      ("Découverte externe", "Le scan de tout l'internet trouve les actifs que personne n'a documentés, du sous-domaine oublié au système de test."),
      ("Empreinte cloud et SaaS", "Buckets publics, stockage exposé, services mal configurés et DNS pendants inventoriés automatiquement."),
      ("Scoring d'exposition", "Chaque constat noté par exploitabilité et rayon d'impact pour un ordre de correction défendable."),
      ("Surveillance continue", "Toute nouvelle exposition alerte en quelques heures — pas à l'audit du trimestre suivant."),
    ],
    uses=[
      "Trouver les actifs exposés inconnus que les attaquants trouvent en premier.",
      "Assainir le foisonnement après fusions-acquisitions et projets.",
      "Vérifier en continu que les systèmes décommissionnés ont réellement disparu.",
    ],
    faq=[
      ("En quoi l'ASM diffère-t-elle du scan de vulnérabilités ?",
       "Les scanners évaluent des actifs connus. L'ASM découvre d'abord l'univers des actifs depuis l'extérieur — y compris les inconnus — avant d'évaluer ce qu'ils exposent."),
      ("Qu'est-ce qu'un actif fantôme ?",
       "Tout système exposé sur internet hors inventaire officiel — monté pour un projet, un test ou une démo, puis oublié. Les attaquants les trouvent en quelques jours."),
    ]))

# ------------------------------------------------------------- CLOUD SECURITY (5)
P("cnapp", "cloud-security",
  en=dict(title="Cloud-Native Application Protection Platform (CNAPP)",
    claim="One platform for cloud posture, workloads, entitlements and runtime.",
    intro="A CNAPP converges the tools a cloud security program needs — posture management, workload protection, entitlement analysis, IaC scanning — into a single platform with one risk view across your cloud accounts.",
    caps=[
      ("Unified risk view", "Misconfigurations, vulnerabilities and toxic permission combinations correlated per resource, not per tool."),
      ("Code-to-runtime coverage", "Findings in infrastructure code followed through deployment into running workloads."),
      ("Prioritized remediation", "The exploitable, exposed, business-critical path surfaces first."),
      ("Multi-cloud reach", "AWS, Azure and GCP estates assessed under one policy model."),
    ],
    uses=[
      "Consolidating point tools that each see only one slice of cloud risk.",
      "Cutting the noise from thousands of unranked findings per account.",
      "Standardizing security guardrails for platform engineering teams.",
    ],
    faq=[
      ("Is CNAPP a product or a bundle?",
       "The market uses both. The intent is the same: correlated cloud risk in one platform — whether grown organically by one vendor or assembled from converging capabilities."),
      ("Do I still need CSPM and CWPP if I have a CNAPP?",
       "Those functions are inside it. The question is coverage depth per cloud and per runtime, not buying separate products for separate letters."),
    ]),
  fr=dict(title="Plateforme de protection des applications cloud-natives (CNAPP)",
    claim="Une plateforme pour posture cloud, charges de travail, droits et exécution.",
    intro="La CNAPP réunit dans une seule plateforme ce qu'exige un programme de sécurité du cloud — gestion de posture, protection des charges, analyse des droits, scan IaC — avec une seule vue du risque sur vos comptes cloud.",
    caps=[
      ("Vue unifiée du risque", "Malfaçons, vulnérabilités et combinaisons toxiques de permissions corrélées par ressource, pas par outil."),
      ("Couverture du code à l'exécution", "Les constats du code d'infrastructure suivis jusqu'aux charges en exécution."),
      ("Remédiation priorisée", "Le chemin exploitable, exposé et critique pour l'activité remonte en premier."),
      ("Portée multi-cloud", "Parcs AWS, Azure et GCP évalués sous un seul modèle de politique."),
    ],
    uses=[
      "Consolider des outils ponctuels qui ne voient chacun qu'une tranche du risque cloud.",
      "Réduire le bruit de milliers de constats non hiérarchisés par compte.",
      "Harmoniser les garde-fous de sécurité pour les équipes d'ingénierie plateforme.",
    ],
    faq=[
      ("La CNAPP est-elle un produit ou un bouquet ?",
       "Le marché emploie les deux sens. L'intention est la même : un risque cloud corrélé dans une plateforme — qu'il ait grandi organiquement chez un éditeur ou assemblé de capacités convergentes."),
      ("Faut-il encore CSPM et CWPP avec une CNAPP ?",
       "Ces fonctions y sont incluses. La bonne question est la profondeur de couverture par cloud et par environnement d'exécution, pas l'achat de produits séparés pour des sigles séparés."),
    ]))

P("cspm", "cloud-security",
  en=dict(title="Cloud Security Posture Management (CSPM)",
    claim="Find and fix cloud misconfigurations before they become breaches.",
    intro="CSPM continuously assesses cloud accounts against configuration baselines: public storage, open security groups, missing encryption, over-permissive policies. It is the control that catches the mistake behind most cloud incidents.",
    caps=[
      ("Continuous compliance", "Accounts evaluated against CIS, PCI DSS, GDPR-relevant rulesets in near real time."),
      ("Drift detection", "Change notified when it happens, attributed to who and what made it."),
      ("Auto-remediation", "Recurring, well-understood violations rolled back automatically with an audit trail."),
      ("Multi-account inventory", "Every account, region and service in one authoritative map."),
    ],
    uses=[
      "Preventing the leaked-storage-bucket incident class.",
      "Maintaining continuous compliance posture between audits.",
      "Giving platform teams guardrails instead of post-facto blame.",
    ],
    faq=[
      ("Why are misconfigurations such a dominant problem?",
       "Because cloud security is built from thousands of small settings made by many people at speed. One wrong toggle can expose data at internet scale."),
      ("CSPM versus CIEM?",
       "CSPM reasons about resource configuration; CIEM reasons about identity permissions. Both are needed — the worst findings come from their intersection: toxic permission paths."),
    ]),
  fr=dict(title="Gestion de la posture de sécurité du cloud (CSPM)",
    claim="Trouvez et corrigez les malfaçons du cloud avant qu'elles ne deviennent des incidents.",
    intro="Le CSPM évalue en continu les comptes cloud par rapport à des référentiels de configuration : stockage public, groupes de sécurité ouverts, chiffrement absent, politiques trop permissives. C'est le contrôle qui attrape l'erreur derrière la plupart des incidents cloud.",
    caps=[
      ("Conformité continue", "Comptes évalués aux référentiels CIS, PCI DSS, RGPD en quasi temps réel."),
      ("Détection de dérive", "Changement notifié au moment où il survient, attribué à qui et quoi l'a provoqué."),
      ("Auto-remédiation", "Les violations récurrentes et bien comprises sont annulées automatiquement, avec piste d'audit."),
      ("Inventaire multi-comptes", "Chaque compte, région et service dans une carte unique et fiable."),
    ],
    uses=[
      "Prévenir la classe d'incident du bucket de stockage divulgué.",
      "Maintenir la posture de conformité entre deux audits.",
      "Donner aux équipes plateforme des garde-fous plutôt qu'un blâme a posteriori.",
    ],
    faq=[
      ("Pourquoi les malfaçons dominent-elles autant ?",
       "Parce que la sécurité du cloud se construit de milliers de réglages posés par beaucoup de gens, vite. Un mauvais interrupteur peut exposer des données à l'échelle d'internet."),
      ("CSPM ou CIEM ?",
       "Le CSPM raisonne sur la configuration des ressources ; le CIEM sur les permissions d'identité. Il faut les deux — les pires constats viennent de leur intersection : les chemins de permissions toxiques."),
    ]))

P("cwpp", "cloud-security",
  en=dict(title="Cloud Workload Protection Platform (CWPP)",
    claim="Protect what actually runs: containers, serverless and VM workloads.",
    intro="A CWPP secures the workloads themselves — hosts, containers, serverless functions. It combines vulnerability and runtime insight with workload-aware controls, so protection matches how the workload actually behaves.",
    caps=[
      ("Workload inventory", "Every image, container, pod and function known with its dependencies and provenance."),
      ("Runtime protection", "Behavioral controls block unexpected execution and lateral movement inside hosts."),
      ("Image scanning", "Vulnerable or unsigned images stopped before deployment, at registry and admission."),
      ("Kubernetes-aware policy", "Controls expressed in the language of namespaces, labels and admission controllers."),
    ],
    uses=[
      "Preventing vulnerable images from reaching production clusters.",
      "Detecting container escapes and cryptomining behavior at runtime.",
      "Hardening Kubernetes clusters without slowing releases.",
    ],
    faq=[
      ("Why can't endpoint agents just cover cloud workloads?",
       "They can for VMs — but containers and serverless have their own lifecycles, densities and privilege models. Workload-native controls fit what actually runs there."),
      ("What is the relation to container security?",
       "Container and Kubernetes security is the largest part of modern CWPP scope, extended to serverless and VM estates under the same platform."),
    ]),
  fr=dict(title="Plateforme de protection des charges de travail cloud (CWPP)",
    claim="Protégez ce qui s'exécute réellement : conteneurs, serverless et machines virtuelles.",
    intro="La CWPP sécurise les charges de travail elles-mêmes — hôtes, conteneurs, fonctions serverless. Elle combine analyse de vulnérabilités et insight d'exécution avec des contrôles adaptés à la charge, pour que la protection épouse son comportement réel.",
    caps=[
      ("Inventaire des charges", "Chaque image, conteneur, pod et fonction connu avec ses dépendances et son origine."),
      ("Protection à l'exécution", "Des contrôles comportementaux bloquent l'exécution inattendue et le mouvement latéral dans les hôtes."),
      ("Scan d'images", "Images vulnérables ou non signées arrêtées avant déploiement, au registre comme à l'admission."),
      ("Politique consciente de Kubernetes", "Contrôles exprimés dans la langue des namespaces, labels et admission controllers."),
    ],
    uses=[
      "Empêcher des images vulnérables d'atteindre les clusters de production.",
      "Détecter à l'exécution les évasions de conteneurs et le minage de cryptomonnaies.",
      "Durcir des clusters Kubernetes sans freiner les livraisons.",
    ],
    faq=[
      ("Pourquoi de simples agents endpoint ne suffiraient-ils pas ?",
       "Ils conviennent aux VM — mais conteneurs et serverless ont leurs cycles de vie, densités et modèles de privilèges. Des contrôles natifs de charge correspondent à ce qui s'y exécute."),
      ("Quel lien avec la sécurité des conteneurs ?",
       "La sécurité conteneurs et Kubernetes est la plus grande part du périmètre CWPP moderne, étendue aux serverless et VM dans la même plateforme."),
    ]))

P("ciem", "cloud-security",
  en=dict(title="Cloud Infrastructure Entitlement Management (CIEM)",
    claim="Right-size identities and permissions in the cloud before they become attack paths.",
    intro="CIEM analyzes who can do what across cloud accounts — including what effective permissions combine to allow. Its core finding is the toxic combination: a path no single role shows, but chained rights create.",
    caps=[
      ("Effective permission analysis", "What an identity can actually do, through groups, inheritance and assumption chains."),
      ("Toxic combination detection", "Privilege escalation paths invisible at role level surfaced explicitly."),
      ("Least-privilege right-sizing", "Generated policies that keep work and remove standing excess."),
      ("Non-human identity coverage", "Service accounts, workload roles and machine identities handled as first-class cases."),
    ],
    uses=[
      "Eliminating standing privileges that turn any single compromise into estate-wide access.",
      "Cleaning up permission sprawl accumulated through quick fixes and acquisitions.",
      "Auditing least-privilege progress with measured, not asserted, evidence.",
    ],
    faq=[
      ("Why are cloud permissions so dangerous?",
       "Because they compound silently: each assignment is reasonable, yet chains of them create paths an attacker can walk from one foothold to the whole estate."),
      ("How is CIEM different from identity governance?",
       "Governance manages the lifecycle of access requests; CIEM computes and right-sizes effective technical power in cloud platforms. Mature programs do both."),
    ]),
  fr=dict(title="Gestion des droits d'infrastructure cloud (CIEM)",
    claim="Calibrez identités et permissions du cloud avant qu'elles ne deviennent des chemins d'attaque.",
    intro="Le CIEM analyse qui peut faire quoi dans les comptes cloud — y compris ce que les permissions effectives combinent. Son constat central : la combinaison toxique, un chemin qu'aucun rôle isolé ne révèle, mais que des droits enchaînés créent.",
    caps=[
      ("Analyse des permissions effectives", "Ce qu'une identité peut réellement faire, à travers groupes, héritage et chaînes d'assomption."),
      ("Détection de combinaisons toxiques", "Chemins d'élévation de privilèges invisibles au niveau du rôle, rendus explicites."),
      ("Calibrage au moindre privilège", "Politiques générées qui conservent le travail et retirent l'excès permanent."),
      ("Couverture des identités non humaines", "Comptes de service, rôles de charge et identités machine traités en cas de première classe."),
    ],
    uses=[
      "Éliminer les privilèges permanents qui transforment un simple compromis en accès à tout le parc.",
      "Assainir le foisonnement de permissions accumulé par correctifs rapides et acquisitions.",
      "Auditer la progression vers le moindre privilège avec des preuves mesurées, pas déclarées.",
    ],
    faq=[
      ("Pourquoi les permissions cloud sont-elles si dangereuses ?",
       "Parce qu'elles se composent en silence : chaque attribution est raisonnable, mais leurs chaînes créent des chemins qu'un attaquant peut parcourir d'un point d'appui jusqu'à tout le parc."),
      ("CIEM ou gouvernance des identités ?",
       "La gouvernance gère le cycle de vie des demandes d'accès ; le CIEM calcule et calibre le pouvoir technique effectif dans les plateformes cloud. Les programmes matures font les deux."),
    ]))

P("kubernetes-container-security", "cloud-security",
  en=dict(title="Kubernetes & Container Security",
    claim="Secure the pipeline and the platform — from registry to admission to runtime.",
    intro="Container security spans the whole lifecycle: image provenance and scanning in the registry, policy enforcement at admission, and runtime behavior monitoring in the cluster. Skipping one layer leaves the others exposed.",
    caps=[
      ("Supply chain integrity", "Signed images, SBOM tracking and provenance verification for what runs in production."),
      ("Admission policy", "Enforceable rules — privileged containers, host namespaces, image sources — applied at the gate."),
      ("Runtime detection", "Escapes, unexpected execution and lateral movement between pods detected live."),
      ("Cluster configuration hygiene", "CIS-benchmarked hardening of API server, kubelet and network policy defaults."),
    ],
    uses=[
      "Locking down clusters that grew beyond their original guardrails.",
      "Meeting supply-chain integrity requirements for regulated deployments.",
      "Detecting compromised workloads before they pivot across namespaces.",
    ],
    faq=[
      ("What are the biggest container risks?",
       "Running as root with host access, unsigned images of unknown provenance, and flat trust between namespaces. All three are policy-fixable at admission."),
      ("Is Kubernetes security only about configuration?",
       "No. Configuration hardening, supply chain and runtime behavior are three separate legs; removing one collapses the stool."),
    ]),
  fr=dict(title="Sécurité Kubernetes et des conteneurs",
    claim="Sécurisez le pipeline et la plateforme — du registre à l'admission, puis à l'exécution.",
    intro="La sécurité des conteneurs couvre tout le cycle : provenance et scan des images au registre, application de la politique à l'admission, surveillance comportementale à l'exécution dans le cluster. Sauter une couche expose les autres.",
    caps=[
      ("Intégrité de la chaîne d'approvisionnement", "Images signées, suivi SBOM et vérification de provenance pour ce qui s'exécute en production."),
      ("Politique d'admission", "Règles applicables — conteneurs privilégiés, namespaces hôte, sources d'images — appliquées à la porte."),
      ("Détection à l'exécution", "Évasions, exécution inattendue et mouvement latéral entre pods détectés en direct."),
      ("Hygiène de configuration du cluster", "Durcissement aux référentiels CIS de l'API server, du kubelet et des défauts de politique réseau."),
    ],
    uses=[
      "Verrouiller des clusters qui ont grandi au-delà de leurs garde-fous d'origine.",
      "Satisfaire les exigences d'intégrité de chaîne d'approvisionnement en déploiement régulé.",
      "Détecter les charges compromises avant qu'elles ne pivotent entre namespaces.",
    ],
    faq=[
      ("Quels sont les plus grands risques conteneurs ?",
       "Exécuter en root avec accès hôte, images non signées de provenance inconnue, et confiance plate entre namespaces. Les trois se corrigent par politique à l'admission."),
      ("La sécurité Kubernetes se réduit-elle à la configuration ?",
       "Non. Durcissement de configuration, chaîne d'approvisionnement et comportement à l'exécution forment trois pieds distincts ; en retirer un fait tomber l'établi."),
    ]))

# ------------------------------------------------------------ IDENTITY SECURITY (4)
P("iam", "identity-security",
  en=dict(title="Identity & Access Management (IAM)",
    claim="One authoritative control plane for who can access what.",
    intro="Identity and access management is the system of record for users, groups and entitlements, and the engine that authenticates and authorizes access to applications. In a Zero Trust architecture it is the primary policy plane.",
    caps=[
      ("Directory and federation", "One authoritative identity store federating to SaaS, cloud and on-premises apps."),
      ("Single sign-on", "One strong login replacing dozens of password forms — shrinking phishing's blast radius."),
      ("Lifecycle automation", "Access granted, changed and revoked automatically with HR events instead of ticket queues."),
      ("Standards-based protocols", "SAML, OIDC and SCIM as the interoperable backbone of modern access."),
    ],
    uses=[
      "Cutting password sprawl across dozens of SaaS applications.",
      "Guaranteeing departing employees lose access the same day.",
      "Establishing identity as the trust anchor for Zero Trust access.",
    ],
    faq=[
      ("Why is IAM the starting point of Zero Trust?",
       "Because every Zero Trust decision — grant, deny, step-up — resolves to identity, device and context. Weak identity plumbing makes every downstream control unreliable."),
      ("What is the difference between authentication and authorization?",
       "Authentication proves who you are; authorization decides what that identity may do. Confusing the two produces systems that are strong at the door and blind inside."),
    ]),
  fr=dict(title="Gestion des identités et des accès (IAM)",
    claim="Un plan de contrôle faisant autorité pour qui peut accéder à quoi.",
    intro="La gestion des identités et des accès est le registre des utilisateurs, groupes et habilitations, et le moteur qui authentifie et autorise l'accès aux applications. Dans une architecture Zero Trust, c'est le plan de politique principal.",
    caps=[
      ("Répertoire et fédération", "Un référentiel d'identité faisant autorité, fédéré vers SaaS, cloud et applications sur site."),
      ("Authentification unique", "Une connexion forte remplaçant des dizaines de formulaires — réduisant le rayon d'impact du phishing."),
      ("Automatisation du cycle de vie", "Accès accordé, modifié et révoqué automatiquement au fil des événements RH, au lieu de files de tickets."),
      ("Protocoles standards", "SAML, OIDC et SCIM en socle interopérable de l'accès moderne."),
    ],
    uses=[
      "Réduire la prolifération de mots de passe sur des dizaines d'applications SaaS.",
      "Garantir qu'un collaborateur partant perd l'accès le jour même.",
      "Établir l'identité comme ancre de confiance de l'accès Zero Trust.",
    ],
    faq=[
      ("Pourquoi l'IAM est-il le point de départ du Zero Trust ?",
       "Parce que chaque décision Zero Trust — accorder, refuser, renforcer — se résout en identité, appareil et contexte. Une plomberie d'identité faible rend chaque contrôle en aval peu fiable."),
      ("Quelle différence entre authentification et autorisation ?",
       "L'authentification prouve qui vous êtes ; l'autorisation décide ce que cette identité peut faire. Les confondre produit des systèmes forts à la porte et aveugles à l'intérieur."),
    ]))

P("pam", "identity-security",
  en=dict(title="Privileged Access Management (PAM)",
    claim="Control, vault and monitor the accounts that can change everything.",
    intro="PAM vaults and brokers the highest-power accounts — administrators, service accounts, database owners. It removes standing credentials, injects them just-in-time, and records every privileged session.",
    caps=[
      ("Credential vaulting", "Admin secrets removed from scripts, spreadsheets and memory — checked out only when used."),
      ("Just-in-time elevation", "Privilege granted for a task's window, then gone — no standing admin rights."),
      ("Session recording", "Every privileged action attributable and reviewable after the fact."),
      ("Service account control", "Non-human credentials discovered, rotated and scoped instead of immortal and overbroad."),
    ],
    uses=[
      "Removing the domain-admin logins that make one phish catastrophic.",
      "Meeting audit requirements for privileged activity evidence.",
      "Rotating service account credentials without breaking production.",
    ],
    faq=[
      ("Why is PAM so high-leverage?",
       "Because privileged accounts are universal keys. Controlling them shrinks the blast radius of every other failure in the program."),
      ("What is standing privilege?",
       "Access held permanently 'just in case'. It converts any momentary compromise into permanent power — the opposite of just-in-time."),
    ]),
  fr=dict(title="Gestion des accès à privilèges (PAM)",
    claim="Contrôlez, coffrez et surveillez les comptes qui peuvent tout changer.",
    intro="Le PAM met en coffre et relaie les comptes les plus puissants — administrateurs, comptes de service, propriétaires de bases. Il supprime les identifiants permanents, les injecte juste-à-temps et enregistre chaque session privilégiée.",
    caps=[
      ("Mise en coffre des identifiants", "Secrets d'admin retirés des scripts, tableurs et mémoires — extraits seulement à l'usage."),
      ("Élévation juste-à-temps", "Privilège accordé pour la fenêtre de la tâche, puis supprimé — plus d'admin permanent."),
      ("Enregistrement de session", "Chaque action privilégiée attribuable et réexaminable après coup."),
      ("Contrôle des comptes de service", "Identifiants non humains découverts, renouvelés et bornés, au lieu d'immortels et omnibus."),
    ],
    uses=[
      "Supprimer les connexions admin de domaine qui rendent un phishing catastrophique.",
      "Satisfaire les exigences d'audit sur les preuves d'activité privilégiée.",
      "Renouveler les identifiants de comptes de service sans casser la production.",
    ],
    faq=[
      ("Pourquoi le PAM a-t-il un effet si amplificateur ?",
       "Parce que les comptes privilégiés sont des clés universelles. Les contrôler réduit le rayon d'impact de toutes les autres défaillances du programme."),
      ("Qu'est-ce qu'un privilège permanent ?",
       "Un accès détenu « au cas où ». Il transforme tout compromis momentané en pouvoir permanent — l'inverse du juste-à-temps."),
    ]))

P("itdr", "identity-security",
  en=dict(title="Identity Threat Detection & Response (ITDR)",
    claim="Detect attacks that live entirely inside your identity infrastructure.",
    intro="ITDR applies detection and response to the identity layer itself: token theft, golden-ticket style attacks, dormant account revival, MFA fatigue and anomalous privilege use — the attacks that never touch a traditional network perimeter.",
    caps=[
      ("Identity telemetry", "Authentication and authorization events captured for analysis, not just for access decisions."),
      ("Attack-pattern detection", "Credential stuffing, token replay and privilege anomalies matched to known adversary behavior."),
      ("MFA abuse detection", "Fatigue prompts and bypass attempts identified as the attacks they are."),
      ("Response integration", "Disable account, revoke sessions and force re-authentication from the same incident view as endpoint response."),
    ],
    uses=[
      "Catching attacks that acquired credentials rather than malware.",
      "Reducing mean time to detect identity-based intrusions.",
      "Extending XDR correlation to the layer most abused in modern intrusions.",
    ],
    faq=[
      ("Why does identity need its own detection?",
       "Because identity infrastructure became the actual battleground: attackers log in rather than break in. Signature-era tools have no visibility into what a valid login attempt misuse looks like."),
      ("How does ITDR relate to XDR?",
       "It is the identity layer of an XDR program — correlated with endpoint, email and cloud signals into one incident timeline."),
    ]),
  fr=dict(title="Détection et réponse aux menaces sur les identités (ITDR)",
    claim="Détectez les attaques qui vivent entièrement dans votre infrastructure d'identité.",
    intro="L'ITDR applique la détection-réponse à la couche identité : vol de jetons, attaques type golden ticket, réveil de comptes dormants, fatigue MFA et usage anormal de privilèges — les attaques qui ne touchent aucun périmètre réseau classique.",
    caps=[
      ("Télémétrie d'identité", "Événements d'authentification et d'autorisation capturés pour l'analyse, pas seulement pour les décisions d'accès."),
      ("Détection de motifs d'attaque", "Credential stuffing, rejeu de jetons et anomalies de privilèges confrontés aux comportements d'adversaires connus."),
      ("Détection des abus MFA", "Sollicitations répétées et tentatives de contournement identifiées pour ce qu'elles sont : des attaques."),
      ("Intégration de la réponse", "Désactiver le compte, révoquer les sessions et forcer la réauthentification depuis la même vue d'incident que la réponse terminaux."),
    ],
    uses=[
      "Attraper les attaques qui ont acquis des identifiants plutôt qu'un malware.",
      "Réduire le délai moyen de détection des intrusions par identité.",
      "Étendre la corrélation XDR à la couche la plus abusée des intrusions modernes.",
    ],
    faq=[
      ("Pourquoi l'identité a-t-elle besoin de sa propre détection ?",
       "Parce que l'infrastructure d'identité est devenue le vrai champ de bataille : les attaquants se connectent plutôt qu'ils ne forcent l'entrée. Les outils de l'ère des signatures ne voient pas ce qu'est le mésusage d'une connexion valide."),
      ("Quel lien entre ITDR et XDR ?",
       "C'est la couche identité d'un programme XDR — corrélée aux signaux terminaux, email et cloud en une seule chronologie d'incident."),
    ]))

P("secrets-management", "identity-security",
  en=dict(title="Secrets Management",
    claim="Eliminate hardcoded credentials from your codebase and pipelines.",
    intro="Secrets management centralizes machine credentials — API keys, certificates, database passwords — in a vault with policy-based retrieval, rotation and audit. Its enemy is the hardcoded secret that outlives its project.",
    caps=[
      ("Centralized vault", "One store for machine credentials, with access policy per application and role."),
      ("Dynamic secrets", "Credentials generated per request with expiry — no shared long-lived password to leak."),
      ("Automatic rotation", "Certificates and keys renewed on schedule without human ceremony."),
      ("Leak detection", "Commits, images and logs scanned for secrets that escaped the vault."),
    ],
    uses=[
      "Removing API keys from source code before they leak in a public repo.",
      "Giving each microservice its own short-lived credentials.",
      "Meeting encryption-key management obligations with audited rotation.",
    ],
    faq=[
      ("What makes a secret a secret?",
       "Any credential a machine uses to authenticate. If it is in code, config or chat, it is not managed — it is exposed."),
      ("How do secrets and PAM differ?",
       "PAM governs human privileged access; secrets management governs machine credentials. Both remove standing power — for different actors."),
    ]),
  fr=dict(title="Gestion des secrets",
    claim="Éliminez les identifiants codés en dur de votre code et de vos pipelines.",
    intro="La gestion des secrets centralise les identifiants machine — clés d'API, certificats, mots de passe de bases — dans un coffre avec récupération, renouvellement et audit pilotés par politique. Son ennemi : le secret codé en dur qui survit à son projet.",
    caps=[
      ("Coffre centralisé", "Un magasin unique d'identifiants machine, avec politique d'accès par application et par rôle."),
      ("Secrets dynamiques", "Identifiants générés à la demande avec expiration — plus de mot de passe partagé de longue durée à divulguer."),
      ("Renouvellement automatique", "Certificats et clés renouvelés au calendrier, sans cérémonie humaine."),
      ("Détection de fuites", "Commits, images et journaux scannés pour les secrets qui ont échappé au coffre."),
    ],
    uses=[
      "Retirer les clés d'API du code source avant qu'elles ne fuient dans un dépôt public.",
      "Donner à chaque micro-service ses propres identifiants de courte durée.",
      "Satisfaire les obligations de gestion de clés de chiffrement avec un renouvellement audité.",
    ],
    faq=[
      ("Qu'est-ce qui fait d'un secret un secret ?",
       "Tout identifiant qu'une machine utilise pour s'authentifier. S'il est dans le code, la config ou une messagerie, il n'est pas géré — il est exposé."),
      ("Secrets et PAM : quelle différence ?",
       "Le PAM régit l'accès privilégié humain ; la gestion des secrets régit les identifiants machine. Les deux retirent le pouvoir permanent — pour des acteurs différents."),
    ]))

# ------------------------------------------------------------------ AI SECURITY (3)
P("ai-gateway", "ai-security",
  en=dict(title="AI Gateway",
    claim="Route, inspect and control every request between your teams and AI services.",
    intro="An AI gateway sits between users, applications and external AI models. It applies access policy, redacts sensitive content, enforces rate limits and logs every prompt and response — giving enterprise governance over AI adoption.",
    caps=[
      ("Access and quota control", "Who can use which model and provider, under what spend limits."),
      ("Data protection inline", "Prompt and response inspection with redaction of personal or classified content before it leaves."),
      ("Full auditability", "Prompts, responses and policy decisions logged for compliance review."),
      ("Provider resilience", "Routing and failover across model providers without applications hard-coding endpoints."),
    ],
    uses=[
      "Enabling enterprise AI use without leaking data to public services.",
      "Governing which departments use which models under which budgets.",
      "Producing the audit trail regulators and legal teams ask for.",
    ],
    faq=[
      ("Why does AI need its own gateway?",
       "Because prompts carry context — often sensitive — to third parties, and because AI usage needs the same governance (identity, policy, logging) as any other critical service."),
      ("Is an AI gateway only about blocking?",
       "No — it is primarily about enabling: safe, observable, policy-governed adoption. Blocking is one policy among many."),
    ]),
  fr=dict(title="Passerelle IA (AI Gateway)",
    claim="Acheminez, inspectez et contrôlez chaque requête entre vos équipes et les services d'IA.",
    intro="Une passerelle IA s'intercale entre utilisateurs, applications et modèles externes. Elle applique la politique d'accès, caviarde les contenus sensibles, impose des quotas et journalise chaque prompt et réponse — donnant une gouvernance d'entreprise à l'adoption de l'IA.",
    caps=[
      ("Contrôle d'accès et de quotas", "Qui peut utiliser quel modèle et quel fournisseur, sous quels plafonds de dépense."),
      ("Protection des données en ligne", "Inspection des prompts et réponses, avec caviardage des contenus personnels ou classifiés avant leur départ."),
      ("Auditabilité complète", "Prompts, réponses et décisions de politique journalisés pour la revue de conformité."),
      ("Résilience fournisseurs", "Routage et bascule entre fournisseurs de modèles sans que les applications codent les endpoints en dur."),
    ],
    uses=[
      "Permettre l'usage d'IA en entreprise sans divulguer de données aux services publics.",
      "Gouverner quels départements utilisent quels modèles sous quels budgets.",
      "Produire la piste d'audit que régulateurs et juristes demandent.",
    ],
    faq=[
      ("Pourquoi l'IA mérite-t-elle sa propre passerelle ?",
       "Parce que les prompts transportent du contexte — souvent sensible — vers des tiers, et parce que l'usage de l'IA exige la même gouvernance (identité, politique, journalisation) que tout service critique."),
      ("Une passerelle IA sert-elle seulement à bloquer ?",
       "Non — elle sert d'abord à permettre : une adoption sûre, observable et gouvernée. Le blocage n'est qu'une politique parmi d'autres."),
    ]))

P("ai-runtime-security", "ai-security",
  en=dict(title="AI Runtime Security",
    claim="Protect the models and agents you operate — while they are running.",
    intro="AI runtime security defends deployed models, inference endpoints and agentic systems against exploitation: prompt injection, model abuse, unsafe output execution and tool-chain manipulation.",
    caps=[
      ("Prompt injection defense", "Instruction smuggled inside content detected and neutralized before it steers the model."),
      ("Output safety", "Model responses screened before being executed as code, commands or tool calls."),
      ("Agent and tool controls", "What an AI agent may actually invoke, with confirmation gates on consequential actions."),
      ("Abuse monitoring", "Usage patterns that indicate extraction attempts or jailbreaks flagged in real time."),
    ],
    uses=[
      "Securing customer-facing assistants that process untrusted input.",
      "Containing autonomous agents that act on mailboxes, tickets or infrastructure.",
      "Protecting internal models exposed to broad employee use.",
    ],
    faq=[
      ("What is prompt injection?",
       "Adversarial instructions hidden in content the model processes — a web page, a document, an email — that make it ignore its real instructions. It is the signature attack of the AI era."),
      ("Why can't we just test models harder before release?",
       "Because inputs are unbounded and models keep changing. Runtime defenses, monitoring and tool constraints handle what pre-release testing can never fully cover."),
    ]),
  fr=dict(title="Sécurité IA à l'exécution (AI Runtime Security)",
    claim="Protégez les modèles et agents que vous exploitez — pendant qu'ils tournent.",
    intro="La sécurité IA à l'exécution défend les modèles déployés, endpoints d'inférence et systèmes agentiques contre l'exploitation : injection de prompt, abus de modèle, exécution de sorties non sûres et manipulation de la chaîne d'outils.",
    caps=[
      ("Défense contre l'injection de prompt", "Instructions dissimulées dans le contenu détectées et neutralisées avant qu'elles ne pilotent le modèle."),
      ("Sûreté des sorties", "Réponses du modèle filtrées avant d'être exécutées comme code, commandes ou appels d'outils."),
      ("Contrôles d'agents et d'outils", "Ce qu'un agent IA peut réellement invoquer, avec portes de confirmation sur les actions à conséquences."),
      ("Surveillance des abus", "Motifs d'usage signalant tentatives d'extraction ou jailbreaks, détectés en temps réel."),
    ],
    uses=[
      "Sécuriser des assistants clients qui traitent des entrées non fiables.",
      "Contenir des agents autonomes qui agissent sur boîtes mail, tickets ou infrastructure.",
      "Protéger des modèles internes exposés à un large usage interne.",
    ],
    faq=[
      ("Qu'est-ce que l'injection de prompt ?",
       "Des instructions adverses cachées dans le contenu traité par le modèle — page web, document, email — qui lui font ignorer ses vraies instructions. C'est l'attaque signature de l'ère IA."),
      ("Pourquoi ne pas simplement tester davantage les modèles avant mise en service ?",
       "Parce que les entrées sont sans limite et que les modèles changent sans cesse. Les défenses à l'exécution, la surveillance et les contraintes d'outils couvrent ce qu'aucun test préalable ne pourra jamais couvrir entièrement."),
    ]))

P("ai-spm", "ai-security",
  en=dict(title="AI Security Posture Management (AI-SPM)",
    claim="Map and right-size the AI systems your organization is actually running.",
    intro="AI-SPM discovers AI assets — models, datasets, pipelines, vector stores, agents — assesses their configuration and permissions, and prioritizes the exposure they create. It extends cloud posture discipline to the AI stack.",
    caps=[
      ("AI asset discovery", "Models, stores and pipelines inventoried — including the ones nobody registered."),
      ("Configuration assessment", "Exposed endpoints, permissive access and ungoverned data flows scored by risk."),
      ("Permission right-sizing", "Who and what may read, update or invoke each AI asset, tightened to least privilege."),
      ("Data lineage", "Which sensitive sources feed which models — visible before an auditor asks."),
    ],
    uses=[
      "Inventorying shadow AI before it becomes shadow risk.",
      "Governing model and dataset access for compliance reviews.",
      "Finding exposed inference endpoints and vector stores.",
    ],
    faq=[
      ("Why extend posture management to AI?",
       "Because AI systems are cloud systems with extra layers: models, data and tool permissions. Misconfiguration remains the dominant failure mode — now with AI-specific assets to misconfigure."),
      ("What does 'shadow AI' mean?",
       "AI services and prototypes adopted outside governance — unregistered endpoints, unaudited data sources — invisible to security until they leak or break."),
    ]),
  fr=dict(title="Gestion de la posture de sécurité de l'IA (AI-SPM)",
    claim="Cartographiez et calibrez les systèmes d'IA que votre organisation exploite réellement.",
    intro="L'AI-SPM découvre les actifs IA — modèles, jeux de données, pipelines, bases vectorielles, agents —, évalue leur configuration et leurs permissions, et priorise l'exposition qu'ils créent. Il étend la discipline de posture cloud à la pile IA.",
    caps=[
      ("Découverte des actifs IA", "Modèles, magasins et pipelines inventoriés — y compris ceux que personne n'a déclarés."),
      ("Évaluation de configuration", "Endpoints exposés, accès permissifs et flux de données non gouvernés notés par risque."),
      ("Calibrage des permissions", "Qui et quoi peut lire, mettre à jour ou invoquer chaque actif IA, ramené au moindre privilège."),
      ("Lignage des données", "Quelles sources sensibles nourrissent quels modèles — visible avant que l'auditeur ne demande."),
    ],
    uses=[
      "Inventorier l'IA fantôme avant qu'elle ne devienne un risque fantôme.",
      "Gouverner l'accès aux modèles et jeux de données pour les revues de conformité.",
      "Trouver endpoints d'inférence et bases vectorielles exposés.",
    ],
    faq=[
      ("Pourquoi étendre la gestion de posture à l'IA ?",
       "Parce que les systèmes d'IA sont des systèmes cloud avec des couches en plus : modèles, données et permissions d'outils. La malfaçon demeure le mode d'échec dominant — avec désormais des actifs IA à mal configurer."),
      ("Que signifie « shadow AI » ?",
       "Services et prototypes d'IA adoptés hors gouvernance — endpoints non déclarés, sources de données non auditées — invisibles pour la sécurité jusqu'à la fuite ou la casse."),
    ]))
