# -*- coding: utf-8 -*-
"""Harch Security — product data (1/2): Network Security, SASE & Zero Trust, Endpoint & XDR."""

# Group definitions: slug -> (en name, fr name)
GROUPS = {
    "network-security": ("Network Security", "Sécurité réseau"),
    "sase-zero-trust": ("SASE & Zero Trust", "SASE et Zero Trust"),
    "endpoint-xdr": ("Endpoint & XDR", "Terminaux et XDR"),
    "security-operations": ("Security Operations", "Opérations de sécurité"),
    "cloud-security": ("Cloud Security", "Sécurité du cloud"),
    "identity-security": ("Identity Security", "Sécurité des identités"),
    "ai-security": ("AI Security", "Sécurité de l'IA"),
}

PRODUCTS = []

def P(slug, group, en, fr):
    PRODUCTS.append({"slug": slug, "group": group, "en": en, "fr": fr})

# ---------------------------------------------------------------- NETWORK (5)
P("ngfw", "network-security",
  en=dict(title="Next-Generation Firewall (NGFW)",
    claim="Inspect, control and segment traffic at Layer 7 — beyond ports and protocols.",
    intro="A next-generation firewall combines traditional firewall filtering with deep packet inspection, application awareness and integrated threat prevention. It identifies which applications and users generate traffic, and applies policy to the content of the session rather than the port alone.",
    caps=[
      ("Application awareness", "Classifies traffic by application and user identity, so policy follows the workload instead of the port."),
      ("Integrated threat prevention", "Blocks malware, exploits, command-and-control traffic and risky URLs in a single pass at the network edge."),
      ("Network segmentation", "Enforces granular trust zones between users, applications, data centers and OT networks."),
      ("Centralized policy", "Manages thousands of enforcement points from one console with shared policy and shared visibility."),
    ],
    uses=[
      "Perimeter and data-center inspection with user- and application-level policy.",
      "Segmenting critical environments from general-purpose networks.",
      "Blocking exploit delivery and command-and-control channels at the edge.",
    ],
    faq=[
      ("How is an NGFW different from a traditional firewall?",
       "Traditional firewalls filter on IP addresses, ports and protocols. A next-generation firewall also inspects the application layer, identifies who is using which application, and enforces threat prevention inline."),
      ("Where does an NGFW fit in a Zero Trust architecture?",
       "It acts as a policy enforcement point for north-south and east-west traffic between trust zones, complementing identity-based access controls applied closer to the user and the workload."),
    ]),
  fr=dict(title="Pare-feu nouvelle génération (NGFW)",
    claim="Inspectez, contrôlez et segmentez le trafic en couche 7 — au-delà des ports et protocoles.",
    intro="Un pare-feu nouvelle génération combine le filtrage traditionnel avec l'inspection approfondie des paquets, la connaissance des applications et la prévention intégrée des menaces. Il identifie quelles applications et quels utilisateurs génèrent le trafic, et applique la politique au contenu de la session plutôt qu'au simple port.",
    caps=[
      ("Connaissance des applications", "Classe le trafic par application et par identité d'utilisateur : la politique suit la charge de travail, pas le port."),
      ("Prévention intégrée des menaces", "Bloque programmes malveillants, exploits, trafic de commandement et URL à risque en une seule passe au périmètre réseau."),
      ("Segmentation réseau", "Applique des zones de confiance granulaires entre utilisateurs, applications, centres de données et réseaux OT."),
      ("Politique centralisée", "Gère des milliers de points d'application depuis une console unique, avec une politique et une visibilité partagées."),
    ],
    uses=[
      "Inspection du périmètre et des centres de données avec des politiques par utilisateur et par application.",
      "Isolation des environnements critiques par rapport aux réseaux généralistes.",
      "Blocage de la livraison d'exploits et des canaux de commandement en périphérie.",
    ],
    faq=[
      ("En quoi un NGFW diffère-t-il d'un pare-feu traditionnel ?",
       "Un pare-feu classique filtre par adresses IP, ports et protocoles. Un pare-feu nouvelle génération inspecte aussi la couche application, identifie qui utilise quelle application et applique la prévention des menaces en ligne."),
      ("Quelle est la place d'un NGFW dans une architecture Zero Trust ?",
       "Il constitue un point d'application de la politique pour le trafic nord-sud et est-ouest entre zones de confiance, en complément des contrôles d'accès par identité appliqués au plus près de l'utilisateur et de la charge de travail."),
    ]))

P("waf", "network-security",
  en=dict(title="Web Application Firewall (WAF)",
    claim="Protect web applications from OWASP-class attacks, bots and API abuse.",
    intro="A web application firewall sits in front of web applications and inspects HTTP traffic. It filters attacks such as SQL injection, cross-site scripting and file inclusion, while absorbing automated abuse from bots and scrapers before it reaches your origin.",
    caps=[
      ("OWASP protection", "Signatures and behavioral rules that stop injection, XSS, SSRF and deserialization attacks against public applications."),
      ("Bot management", "Distinguishes legitimate automation from credential stuffing, scraping and Layer 7 denial of service."),
      ("Virtual patching", "Applies a protective rule in front of a vulnerable application while code fixes are pending."),
      ("Rate limiting and bot mitigation", "Throttles abusive clients and slows down brute-force and stuffing campaigns."),
    ],
    uses=[
      "Hardening public-facing web applications and admin consoles.",
      "Protecting legacy applications that cannot be patched quickly.",
      "Defending checkout, login and API endpoints from automated abuse.",
    ],
    faq=[
      ("Is a WAF still needed behind a CDN?",
       "Yes. A CDN accelerates delivery but does not by itself block application-layer attacks. A WAF inspects the semantics of each request and is the control that stops injection and abuse."),
      ("What is virtual patching?",
       "Pushing a blocking rule at the WAF to cover a known vulnerability immediately, buying time for a permanent fix in the application code."),
    ]),
  fr=dict(title="Pare-feu applicatif (WAF)",
    claim="Protégez les applications web des attaques de classe OWASP, des robots et des abus d'API.",
    intro="Un pare-feu applicatif se place devant les applications web et inspecte le trafic HTTP. Il filtre les attaques par injection SQL, cross-site scripting ou inclusion de fichiers, et absorbe les abus automatisés des robots avant qu'ils n'atteignent votre origine.",
    caps=[
      ("Protection OWASP", "Signatures et règles comportementales qui bloquent les injections, XSS, SSRF et attaques de désérialisation contre les applications publiques."),
      ("Gestion des robots", "Distingue l'automatisation légitime du credential stuffing, du scraping et des dénis de service applicatifs."),
      ("Patch virtuel", "Applique immédiatement une règle de protection devant une application vulnérable en attendant le correctif."),
      ("Limitation de débit", "Freine les clients abusifs et ralentit les campagnes de force brute et de stuffing."),
    ],
    uses=[
      "Durcir les applications web exposées et consoles d'administration.",
      "Protéger des applications anciennes qu'on ne peut pas corriger rapidement.",
      "Défendre les points de connexion, pages de connexion et API contre les abus automatisés.",
    ],
    faq=[
      ("Un WAF est-il nécessaire derrière un CDN ?",
       "Oui. Un CDN accélère la livraison mais ne bloque pas les attaques applicatives. Un WAF inspecte la sémantique de chaque requête : c'est le contrôle qui arrête injection et abus."),
      ("Qu'est-ce que le patch virtuel ?",
       "Déployer une règle de blocage au niveau du pare-feu applicatif pour couvrir une vulnérabilité connue, en laissant le temps d'apporter un correctif définitif au code."),
    ]))

P("ddos-protection", "network-security",
  en=dict(title="DDoS Protection",
    claim="Absorb volumetric and application-layer floods before they take services offline.",
    intro="Distributed denial-of-service protection detects and diverts attack traffic across a distributed network before it saturates your internet links. It operates against volumetric floods, protocol abuse and slow, low-rate application attacks.",
    caps=[
      ("Always-on detection", "Continuous traffic baselining so anomalies are flagged within seconds of onset."),
      ("Volumetric absorption", "Scrubbing capacity measured in terabits absorbs UDP floods and amplification attacks upstream."),
      ("Protocol and application defense", "Mitigates SYN floods, slowloris and Layer 7 request floods without breaking legitimate users."),
      ("Adaptive rules", "Mitigation policies that tighten automatically when attack patterns change."),
    ],
    uses=[
      "Keeping public services online during sustained attack campaigns.",
      "Protecting gaming, media and e-commerce endpoints with traffic spikes.",
      "Shielding DNS and API infrastructure from state exhaustion.",
    ],
    faq=[
      ("How large must absorption capacity be?",
       "It must exceed the largest attacks seen in the wild — modern campaigns exceed hundreds of gigabits per second, and multi-terabit capacity is now the safe baseline."),
      ("What is a Layer 7 DDoS attack?",
       "A flood of legitimate-looking requests — searches, logins, form submits — designed to exhaust application resources rather than the network link."),
    ]),
  fr=dict(title="Protection contre les attaques DDoS",
    claim="Absorbez les saturations volumétriques et applicatives avant qu'elles ne mettent les services à terre.",
    intro="La protection contre les dénis de service distribués détecte et détourne le trafic d'attaque à travers un réseau distribué, avant qu'il ne sature vos liens internet. Elle agit contre les inondations volumétriques, les abus de protocole et les attaques lentes à faible débit.",
    caps=[
      ("Détection permanente", "Analyse continue du trafic de référence, pour signaler toute anomalie en quelques secondes."),
      ("Absorption volumétrique", "Une capacité de nettoyage en térabits absorbe en amont les inondations UDP et les attaques par amplification."),
      ("Défense protocole et application", "Mitige les SYN floods, slowloris et inondations applicatives sans bloquer les utilisateurs légitimes."),
      ("Règles adaptatives", "Des politiques de mitigation qui se resserrent automatiquement quand les motifs d'attaque changent."),
    ],
    uses=[
      "Maintenir les services publics en ligne pendant des campagnes d'attaque soutenues.",
      "Protéger des points d'accès à fort trafic : jeux, médias, e-commerce.",
      "Préserver les infrastructures DNS et API de l'épuisement d'état.",
    ],
    faq=[
      ("Quelle capacité d'absorption faut-il ?",
       "Elle doit dépasser les plus grosses attaques observées : les campagnes actuelles dépassent centaines de gigabits par seconde, et une capacité multi-térabits est désormais le socle raisonnable."),
      ("Qu'est-ce qu'une attaque DDoS applicative ?",
       "Un déluge de requêtes d'apparence légitime — recherches, connexions, formulaires — conçu pour épuiser les ressources applicatives plutôt que le lien réseau."),
    ]))

P("dns-protection", "network-security",
  en=dict(title="Protective DNS",
    claim="Turn DNS resolution into a first line of defense against phishing and malware.",
    intro="Protective DNS filters every query leaving your network. It blocks resolution to domains known to distribute malware, host phishing pages or exfiltrate data, and reports which endpoints attempted to reach them.",
    caps=[
      ("Threat-based filtering", "Categories and threat intelligence decide whether a domain resolves — before a connection is ever attempted."),
      ("Client visibility", "Logs the user, device and process behind each blocked lookup, shortening investigations from days to minutes."),
      ("DNSSEC validation", "Rejects forged responses and protects the integrity of resolution."),
      ("Rapid deployment", "Protects the whole estate — including IoT and OT devices with no installed agent — through resolver policy."),
    ],
    uses=[
      "Cutting phishing success rates by blocking lookups to credential-harvesting domains.",
      "Detecting compromised endpoints through their DNS beaconing behavior.",
      "Covering agentless devices — printers, cameras, sensors — with one policy.",
    ],
    faq=[
      ("Why filter DNS instead of just blocking at the firewall?",
       "DNS is the first step of almost every connection. Blocking at resolution prevents the harmful connection from being established at all, and covers devices where no endpoint agent can run."),
      ("Does Protective DNS affect privacy?",
       "It should be configured with minimal logging: policy decisions on threat categories, with query logs retained only where investigation requires them."),
    ]),
  fr=dict(title="DNS protectif",
    claim="Faites de la résolution DNS une première ligne de défense contre le phishing et les programmes malveillants.",
    intro="Le DNS protectif filtre chaque requête sortant de votre réseau. Il empêche la résolution vers les domaines connus pour distribuer des programmes malveillants, héberger des pages de phishing ou exfiltrer des données — et signale quels terminaux ont tenté de les joindre.",
    caps=[
      ("Filtrage fondé sur les menaces", "Les catégories et le renseignement sur les menaces décident si un domaine se résout — avant même toute tentative de connexion."),
      ("Visibilité par client", "Journalise l'utilisateur, l'appareil et le processus derrière chaque requête bloquée : les enquêtes passent de jours à minutes."),
      ("Validation DNSSEC", "Rejette les réponses falsifiées et protège l'intégrité de la résolution."),
      ("Déploiement rapide", "Protège tout le parc — y compris appareils IoT et OT sans agent — par la seule politique du résolveur."),
    ],
    uses=[
      "Réduire le taux de réussite du phishing en bloquant les domaines de récolte d'identifiants.",
      "Détecter les terminaux compromis via leur comportement de beaconing DNS.",
      "Couvrir par une seule politique les appareils sans agent : imprimantes, caméras, capteurs.",
    ],
    faq=[
      ("Pourquoi filtrer le DNS plutôt que bloquer au pare-feu ?",
       "Le DNS est la première étape de presque chaque connexion. Le blocage à la résolution empêche la connexion nuisible de s'établir, et couvre les appareils où aucun agent ne peut s'exécuter."),
      ("Le DNS protectif affecte-t-il la vie privée ?",
       "Il doit être configuré avec une journalisation minimale : des décisions de politique par catégories de menaces, et des journaux conservés uniquement quand l'enquête l'exige."),
    ]))

P("api-security", "network-security",
  en=dict(title="API Security",
    claim="Discover, validate and protect the APIs your business actually runs on.",
    intro="API security discovers exposed endpoints — including shadow and deprecated ones — validates their schema and behavior, and blocks exploitation: broken authorization, injection, excessive data exposure and credential abuse.",
    caps=[
      ("API discovery", "Builds a live inventory of external, internal and third-party endpoints, including undocumented and zombie APIs."),
      ("Schema validation", "Verifies requests and responses against the published contract, rejecting malformed and manipulated traffic."),
      ("Authorization testing", "Detects broken object-level and function-level authorization — the most common critical API flaws."),
      ("Traffic baseline", "Learns normal per-endpoint behavior so data exfiltration and scraping stand out immediately."),
    ],
    uses=[
      "Inventorying APIs before an attacker does after a forgotten endpoint leaks data.",
      "Protecting partner and mobile-facing gateways from credential abuse.",
      "Meeting schema and authorization requirements in API compliance reviews.",
    ],
    faq=[
      ("Why is API security different from WAF?",
       "A WAF reasons about generic web traffic; API security reasons about contracts — endpoints, methods, parameters, object-level authorization — which is where API-specific attacks live."),
      ("What is a shadow API?",
       "An endpoint exposed in production without documentation or ownership — invisible to the security team, and a favorite target of attackers."),
    ]),
  fr=dict(title="Sécurité des API",
    claim="Découvrez, validez et protégez les API sur lesquelles votre activité repose réellement.",
    intro="La sécurité des API découvre les points d'accès exposés — y compris shadow et obsolètes —, valide leur schéma et leur comportement, et bloque leur exploitation : autorisations défaillantes, injections, exposition excessive de données et abus d'identifiants.",
    caps=[
      ("Découverte des API", "Constitue un inventaire en temps réel des endpoints externes, internes et tiers, y compris les API non documentées et zombies."),
      ("Validation de schéma", "Vérifie requêtes et réponses par rapport au contrat publié, et rejette le trafic malformé ou manipulé."),
      ("Tests d'autorisation", "Détecte les autorisations défaillantes au niveau objet et fonction — les failles critiques les plus fréquentes."),
      ("Comportement de référence", "Apprend le comportement normal de chaque endpoint pour que exfiltration et scraping sautent aux yeux."),
    ],
    uses=[
      "Inventorier les API avant qu'un attaquant ne trouve un endpoint oublié qui fuit des données.",
      "Protéger les passerelles partenaires et mobiles des abus d'identifiants.",
      "Satisfaire les exigences de schéma et d'autorisation des revues de conformité API.",
    ],
    faq=[
      ("Pourquoi la sécurité des API diffère-t-elle du WAF ?",
       "Un WAF raisonne sur du trafic web générique ; la sécurité des API raisonne sur les contrats — endpoints, méthodes, paramètres, autorisations par objet — là où vivent les attaques propres aux API."),
      ("Qu'est-ce qu'une shadow API ?",
       "Un endpoint exposé en production sans documentation ni responsable — invisible pour l'équipe sécurité, et cible privilégiée des attaquants."),
    ]))

# ---------------------------------------------------------------- SASE & ZT (6)
P("sase", "sase-zero-trust",
  en=dict(title="Secure Access Service Edge (SASE)",
    claim="Deliver network and security services together, from the cloud, to every user and site.",
    intro="SASE converges networking (SD-WAN) with cloud-delivered security — ZTNA, SWG, CASB, firewall as a service and DLP — into a single service edge. Policy follows the user, not the corporate network perimeter.",
    caps=[
      ("Converged service edge", "One global plane delivers both connectivity and security to users, branches and clouds."),
      ("Identity-based policy", "Access decisions use identity, device posture and context at each session."),
      ("Unified client and cloud posture", "The same policy model applies to managed laptops, mobile and BYOD."),
      ("Branch simplification", "Security stack collapses into the edge: no more chained on-premises appliances per site."),
    ],
    uses=[
      "Replacing VPN concentrators with identity-based access for a distributed workforce.",
      "Securing branches without shipping appliances to each location.",
      "Enforcing one DLP and web policy for on-network and remote users alike.",
    ],
    faq=[
      ("What is the difference between SASE and SSE?",
       "SSE is the security half of SASE (ZTNA, SWG, CASB, DLP) without the SD-WAN networking side. Many organizations adopt SSE first, then converge."),
      ("Does SASE replace the next-generation firewall?",
       "It moves much of that enforcement into the service edge for user-oriented traffic. Data center and OT inspection still run on NGFWs."),
    ]),
  fr=dict(title="SASE (Secure Access Service Edge)",
    claim="Délivrez réseau et sécurité ensemble, depuis le cloud, vers chaque utilisateur et chaque site.",
    intro="Le SASE fait converger le réseau (SD-WAN) et la sécurité délivrée depuis le cloud — ZTNA, SWG, CASB, pare-feu en tant que service et DLP — en un seul bord de service. La politique suit l'utilisateur, et non plus le périmètre du réseau d'entreprise.",
    caps=[
      ("Bord de service convergé", "Un plan mondial unique délivre connectivité et sécurité aux utilisateurs, agences et clouds."),
      ("Politique par identité", "Les décisions d'accès s'appuient sur l'identité, la posture de l'appareil et le contexte, à chaque session."),
      ("Client et posture cloud unifiés", "Le même modèle de politique s'applique aux portables gérés, mobiles et BYOD."),
      ("Simplification des agences", "La pile de sécurité se replie dans le bord de service : fini les appliances enchaînées sur chaque site."),
    ],
    uses=[
      "Remplacer les concentrateurs VPN par un accès fondé sur l'identité pour une main-d'œuvre distribuée.",
      "Sécuriser les agences sans expédier d'appliance sur chaque site.",
      "Appliquer une même politique DLP et web aux utilisateurs sur site comme à distance.",
    ],
    faq=[
      ("Quelle différence entre SASE et SSE ?",
       "Le SSE est la moitié sécurité du SASE (ZTNA, SWG, CASB, DLP) sans la partie réseau SD-WAN. Beaucoup d'organisations adoptent d'abord le SSE, puis convergent."),
      ("Le SASE remplace-t-il le pare-feu nouvelle génération ?",
       "Il déplace une grande partie de cette application vers le bord de service pour le trafic utilisateur. L'inspection des centres de données et de l'OT reste sur les NGFW."),
    ]))

P("ztna", "sase-zero-trust",
  en=dict(title="Zero Trust Network Access (ZTNA)",
    claim="Grant each user exactly the application they are entitled to — nothing more.",
    intro="ZTNA replaces network-level VPN access with per-session, per-application connections. Users never join the flat corporate network: a broker verifies identity and device posture, then opens a tunnel to the specific application and nothing else.",
    caps=[
      ("Least-privilege access", "Users reach authorized applications only — no lateral movement across a flat network."),
      ("Continuous verification", "Device posture and session context are re-evaluated throughout the connection, not only at login."),
      ("Invisible infrastructure", "Applications are not exposed to the public internet, shrinking the attack surface of published services."),
      ("Universal client", "Same access model for managed devices and BYOD, inside or outside the office."),
    ],
    uses=[
      "Eliminating broad VPN network access for contractors and third parties.",
      "Segmenting privileged internal applications from standard users.",
      "Replacing legacy remote access ahead of appliance end-of-life.",
    ],
    faq=[
      ("How is ZTNA different from a VPN?",
       "A VPN grants network-wide access after authentication. ZTNA grants per-application access, verified continuously — a compromised account cannot scan the internal network."),
      ("Is ZTNA the same as Zero Trust?",
       "It is the network access component of a broader Zero Trust architecture, which also covers identity, device, workload and data controls."),
    ]),
  fr=dict(title="Accès réseau Zero Trust (ZTNA)",
    claim="Donnez à chaque utilisateur exactement l'application à laquelle il a droit — rien de plus.",
    intro="Le ZTNA remplace l'accès VPN au niveau réseau par des connexions par session et par application. Les utilisateurs ne rejoignent jamais le réseau plat de l'entreprise : un courtier vérifie identité et posture de l'appareil, puis ouvre un tunnel vers l'application visée, et rien d'autre.",
    caps=[
      ("Accès au moindre privilège", "Les utilisateurs n'atteignent que les applications autorisées — aucun mouvement latéral sur un réseau plat."),
      ("Vérification continue", "La posture de l'appareil et le contexte de session sont réévalués pendant toute la connexion, pas seulement à l'ouverture."),
      ("Infrastructure invisible", "Les applications ne sont pas exposées à l'internet public, réduisant la surface d'attaque des services publiés."),
      ("Client universel", "Même modèle d'accès pour appareils gérés et BYOD, au bureau comme à distance."),
    ],
    uses=[
      "Supprimer l'accès réseau VPN étendu pour les sous-traitants et tiers.",
      "Segmenter les applications internes privilégiées par rapport aux utilisateurs standards.",
      "Remplacer l'accès distant historique avant la fin de vie des appliances.",
    ],
    faq=[
      ("En quoi le ZTNA diffère-t-il du VPN ?",
       "Le VPN accorde un accès à tout le réseau après authentification. Le ZTNA accorde l'accès par application, vérifié en continu — un compte compromis ne peut pas balayer le réseau interne."),
      ("Le ZTNA, c'est le Zero Trust ?",
       "C'est la composante d'accès réseau d'une architecture Zero Trust plus large, qui couvre aussi identité, appareils, charges de travail et données."),
    ]))

P("sd-wan", "sase-zero-trust",
  en=dict(title="SD-WAN",
    claim="Route branch traffic intelligently across links — with security built in.",
    intro="Software-defined wide area networking steers application traffic across MPLS, broadband and LTE links based on quality and policy. Combined with SASE, the same edge applies security to everything the branch sends.",
    caps=[
      ("Application-aware routing", "Voice goes on the lowest-latency path, bulk transfers on the cheapest — per policy, in real time."),
      ("Link resilience", "Session-preserving failover when a circuit degrades, without users noticing."),
      ("Zero-touch deployment", "Branches activate with a profile rather than an engineer on site."),
      ("Integrated security", "When delivered with SASE, inspection and policy ride the same edge — no hairpinning to a data center."),
    ],
    uses=[
      "Reducing dependency on expensive MPLS circuits at growing branch counts.",
      "Delivering reliable SaaS quality for branch offices over commodity internet.",
      "Standardizing retail and manufacturing site connectivity.",
    ],
    faq=[
      ("Does SD-WAN make traffic secure by itself?",
       "No. It optimizes transport. Encryption can be added, but true protection — inspection, filtering, DLP — requires the security services that SASE layers on the same edge."),
      ("How does SD-WAN relate to SASE?",
       "SASE = SD-WAN (networking) + SSE (security services) delivered as one cloud service. SD-WAN is the connectivity half."),
    ]),
  fr=dict(title="SD-WAN",
    claim="Acheminez intelligemment le trafic des agences sur vos liens — avec la sécurité intégrée.",
    intro="Le réseau étendu défini par logiciel oriente le trafic applicatif entre liens MPLS, haut débit et LTE selon la qualité et la politique. Combiné au SASE, le même bord applique la sécurité à tout ce que l'agence émet.",
    caps=[
      ("Routage par application", "La voix passe par le chemin à plus faible latence, les gros transferts par le moins cher — selon la politique, en temps réel."),
      ("Résilience des liens", "Bascule préservant les sessions quand un circuit se dégrade, sans que les utilisateurs ne le remarquent."),
      ("Déploiement zéro-contact", "Les agences s'activent avec un profil plutôt qu'avec un ingénieur sur place."),
      ("Sécurité intégrée", "Délivré avec le SASE, l'inspection et la politique empruntent le même bord — plus de détours par un centre de données."),
    ],
    uses=[
      "Réduire la dépendance aux circuits MPLS coûteux quand les agences se multiplient.",
      "Garantir la qualité du SaaS pour les agences via internet standard.",
      "Harmoniser la connectivité des sites retail et industriels.",
    ],
    faq=[
      ("Le SD-WAN sécurise-t-il le trafic par lui-même ?",
       "Non. Il optimise le transport. On peut y ajouter du chiffrement, mais la vraie protection — inspection, filtrage, DLP — vient des services de sécurité que le SASE superpose au même bord."),
      ("Quel lien entre SD-WAN et SASE ?",
       "SASE = SD-WAN (réseau) + SSE (services de sécurité) délivrés comme un seul service cloud. Le SD-WAN est la moitié connectivité."),
    ]))

P("casb", "sase-zero-trust",
  en=dict(title="Cloud Access Security Broker (CASB)",
    claim="See and control every SaaS application your people actually use.",
    intro="A CASB sits between users and cloud services to discover shadow IT, enforce access policy and protect data. It reconciles sanctioned applications, unsanctioned ones, and the risk each introduces.",
    caps=[
      ("Shadow IT discovery", "Identifies every cloud service in use with risk scoring — typically far more than anyone expects."),
      ("Access policy", "Applies adaptive controls by user, device and geography, from warn-mode to hard block."),
      ("Data protection", "DLP and encryption policies applied inside sanctioned SaaS, for data at rest and in motion."),
      ("Session and API modes", "Inline proxies real-time sessions; API mode audits and remediates content in the tenant itself."),
    ],
    uses=[
      "Inventorying SaaS spend and risk before renewals and audits.",
      "Blocking unsanctioned file-sharing of sensitive documents.",
      "Enforcing tenant-level DLP for collaborative suites.",
    ],
    faq=[
      ("Why keep a CASB in the SASE era?",
       "Because SaaS adoption keeps growing. CASB functions — discovery, DLP, session control — are now typically delivered inside the SSE/SASE platform rather than as a standalone product."),
      ("Inline or API mode — which one?",
       "API mode covers data at rest in the tenant; inline mode controls live sessions. Mature programs run both."),
    ]),
  fr=dict(title="Courtier de sécurité d'accès au cloud (CASB)",
    claim="Voyez et contrôlez chaque application SaaS que vos équipes utilisent réellement.",
    intro="Le CASB s'intercale entre utilisateurs et services cloud pour découvrir le shadow IT, appliquer la politique d'accès et protéger les données. Il réconcilie applications autorisées et non autorisées, et le risque que chacune introduit.",
    caps=[
      ("Découverte du shadow IT", "Identifie chaque service cloud utilisé avec un score de risque — bien plus que prévu, en général."),
      ("Politique d'accès", "Applique des contrôles adaptatifs par utilisateur, appareil et géographie, du mode avertissement au blocage strict."),
      ("Protection des données", "Politiques DLP et de chiffrement appliquées dans le SaaS autorisé, pour les données au repos et en transit."),
      ("Modes session et API", "Le mode inline proxifie les sessions en temps réel ; le mode API audite et corrige le contenu dans le tenant lui-même."),
    ],
    uses=[
      "Inventorier coût et risque du SaaS avant les renouvellements et audits.",
      "Empêcher le partage non autorisé de documents sensibles.",
      "Appliquer un DLP au niveau du tenant pour les suites collaboratives.",
    ],
    faq=[
      ("Pourquoi un CASB à l'ère du SASE ?",
       "Parce que l'adoption du SaaS continue de croître. Les fonctions CASB — découverte, DLP, contrôle de session — se délivrent aujourd'hui au sein de la plateforme SSE/SASE plutôt qu'en produit autonome."),
      ("Mode inline ou API — lequel choisir ?",
       "Le mode API couvre les données au repos dans le tenant ; le mode inline contrôle les sessions en direct. Les programmes matures combinent les deux."),
    ]))

P("email-security", "sase-zero-trust",
  en=dict(title="Email Security",
    claim="Stop phishing, business email compromise and weaponized attachments at the gate.",
    intro="Email remains the primary initial access vector. Modern email security combines sandboxing, URL detonation, sender authentication and impersonation analysis to stop credential phishing, malware delivery and fraud.",
    caps=[
      ("Phishing and BEC defense", "Behavioral and display-name analysis catches lookalike domains and executive impersonation that signatures miss."),
      ("Attachment detonation", "Suspicious files run in isolated sandboxes before they ever reach an inbox."),
      ("URL rewriting", "Links are inspected and detonated at click time — not at delivery time, when attackers swap targets later."),
      ("Sender authentication", "SPF, DKIM and DMARC enforcement rejects domain spoofing at the protocol level."),
    ],
    uses=[
      "Cutting credential phishing success against finance and HR departments.",
      "Defending against vendor and executive impersonation fraud.",
      "Removing malware delivery chains before they reach endpoints.",
    ],
    faq=[
      ("What is business email compromise (BEC)?",
       "Fraud using impersonation — a fake executive or supplier — to redirect payments or obtain sensitive data, usually without any malware or link."),
      ("Why is click-time URL analysis important?",
       "Attackers deliver a benign link that turns malicious days later. Inspection at click time — not delivery time — is what catches the swap."),
    ]),
  fr=dict(title="Sécurité de la messagerie",
    claim="Arrêtez phishing, compromission de messagerie d'entreprise et pièces jointes piégées à la porte.",
    intro="L'email demeure le principal vecteur d'accès initial. La sécurité de la messagerie moderne combine sandboxing, détonation d'URL, authentification de l'expéditeur et analyse d'usurpation pour bloquer le phishing d'identifiants, la livraison de programmes malveillants et la fraude.",
    caps=[
      ("Défense phishing et BEC", "L'analyse comportementale et des noms affichés attrape domaines similaires et usurpations de dirigeants que les signatures ignorent."),
      ("Détonation des pièces jointes", "Les fichiers suspects s'exécutent en sandbox isolée avant d'atteindre une boîte de réception."),
      ("Réécriture d'URL", "Les liens sont inspectés et détonés au moment du clic — pas à la livraison, quand les attaquants changent la cible."),
      ("Authentification de l'expéditeur", "L'application de SPF, DKIM et DMARC rejette l'usurpation de domaine au niveau protocole."),
    ],
    uses=[
      "Réduire le succès du phishing d'identifiants contre la finance et les RH.",
      "Se défendre de la fraude par usurpation de fournisseur ou de dirigeant.",
      "Couper les chaînes de livraison de programmes malveillants avant les terminaux.",
    ],
    faq=[
      ("Qu'est-ce que la compromission de messagerie d'entreprise (BEC) ?",
       "Une fraude par usurpation d'identité — faux dirigeant ou faux fournisseur — pour détourner des paiements ou obtenir des données sensibles, le plus souvent sans malware ni lien."),
      ("Pourquoi analyser les URL au moment du clic ?",
       "Les attaquants livrent un lien sain qui devient malveillant plus tard. L'inspection au clic — pas à la livraison — est ce qui attrape ce basculement."),
    ]))

P("dlp", "sase-zero-trust",
  en=dict(title="Data Loss Prevention (DLP)",
    claim="Know where sensitive data lives — and stop it from leaving.",
    intro="DLP identifies and classifies sensitive data — personal, financial, health, intellectual property — then controls its movement across email, web, cloud shares and endpoints through policy-driven detection.",
    caps=[
      ("Content classification", "Fingerprints, regex rules and machine learning find data wherever it is copied or renamed."),
      ("Channel coverage", "The same policy blocks exfiltration via email, web upload, SaaS sharing, USB and clipboard."),
      ("Precision controls", "Quarantine, encrypt or warn — proportionate response instead of blanket blocking."),
      ("Data discovery", "Maps where sensitive data is stored on premises, in cloud repositories and in SaaS tenants."),
    ],
    uses=[
      "Meeting privacy obligations by knowing where personal data actually resides.",
      "Blocking bulk exfiltration attempts during insider incidents.",
      "Preventing accidental oversharing in collaborative platforms.",
    ],
    faq=[
      ("DLP, DDR, DSPM — what is the difference?",
       "DLP controls data in motion through channels; DSPM maps posture of data at rest in the cloud; DDR detects and responds to data events after the fact. Mature programs combine all three."),
      ("Why do DLP programs stall?",
       "Most often from over-broad rules that block legitimate work. Start with the crown-jewel data types, in warn mode, and widen gradually."),
    ]),
  fr=dict(title="Prévention des fuites de données (DLP)",
    claim="Sachez où vivent vos données sensibles — et empêchez-les de partir.",
    intro="Le DLP identifie et classe les données sensibles — personnelles, financières, santé, propriété intellectuelle — puis contrôle leur circulation par email, web, espaces cloud et terminaux, via une détection pilotée par politique.",
    caps=[
      ("Classification du contenu", "Empreintes, règles regex et apprentissage automatique retrouvent les données où qu'elles soient copiées ou renommées."),
      ("Couverture des canaux", "La même politique bloque l'exfiltration par email, dépôt web, partage SaaS, USB et presse-papiers."),
      ("Contrôles proportionnés", "Quarantaine, chiffrement ou avertissement — une réponse graduée plutôt qu'un blocage aveugle."),
      ("Découverte des données", "Cartographie des données sensibles stockées sur site, dans les dépôts cloud et dans les tenants SaaS."),
    ],
    uses=[
      "Satisfaire les obligations de confidentialité en sachant où résident réellement les données personnelles.",
      "Bloquer les tentatives d'exfiltration massive pendant des incidents internes.",
      "Prévenir le partage accidentel sur les plateformes collaboratives.",
    ],
    faq=[
      ("DLP, DDR, DSPM — quelles différences ?",
       "Le DLP contrôle les données en mouvement dans les canaux ; le DSPM cartographie la posture des données au repos dans le cloud ; le DDR détecte et répond aux événements de données après coup. Les programmes matures combinent les trois."),
      ("Pourquoi les programmes DLP échouent-ils ?",
       "Le plus souvent par des règles trop larges qui bloquent le travail légitime. Commencez par les données critiques, en mode avertissement, puis élargissez progressivement."),
    ]))

# ------------------------------------------------------------ ENDPOINT & XDR (3)
P("epp", "endpoint-xdr",
  en=dict(title="Endpoint Protection Platform (EPP)",
    claim="Prevent known and unknown malware on every endpoint, lightly.",
    intro="An endpoint protection platform is the preventive layer on laptops, servers and mobile: signature, behavioral and machine-learning detection combined with exploit prevention, ransomware behavior blocking and device control.",
    caps=[
      ("Multi-engine prevention", "Static and behavioral engines stop known families; ML models generalize to unseen samples."),
      ("Exploit mitigation", "Blocks the techniques used by exploit kits and Living-off-the-Land binaries before execution."),
      ("Ransomware behavior blocking", "Detects mass-encryption behavior and rolls back affected files."),
      ("Device and application control", "Restricts USB storage and unsigned executables on high-risk endpoints."),
    ],
    uses=[
      "Baseline malware prevention across the estate with minimal performance drag.",
      "Blocking commodity ransomware on servers and workstations.",
      "Controlling removable media in regulated environments.",
    ],
    faq=[
      ("EPP versus EDR — do I need both?",
       "Prevention (EPP) and detection/response (EDR) are complementary. Most modern products deliver both in one agent; buying either alone leaves a visible gap."),
      ("What replaced classic antivirus?",
       "AV matched files to signatures. Modern EPP adds behavior, ML and exploit-level prevention on the same agent, without the blind spots of pure signature matching."),
    ]),
  fr=dict(title="Plateforme de protection des terminaux (EPP)",
    claim="Prévenez les menaces connues et inconnues sur chaque terminal, en légèreté.",
    intro="La plateforme de protection des terminaux est la couche préventive des portables, serveurs et mobiles : détection par signatures, comportement et apprentissage automatique, combinée à la prévention d'exploits, au blocage du comportement ransomware et au contrôle des périphériques.",
    caps=[
      ("Prévention multi-moteurs", "Les moteurs statiques et comportementaux arrêtent les familles connues ; les modèles ML généralisent aux échantillons inédits."),
      ("Atténuation des exploits", "Bloque les techniques des kits d'exploitation et des binaires Living-off-the-Land avant exécution."),
      ("Blocage du comportement ransomware", "Détecte le chiffrement massif et restaure les fichiers affectés."),
      ("Contrôle des périphériques", "Restreint stockage USB et exécutables non signés sur les terminaux sensibles."),
    ],
    uses=[
      "Prévention de base sur tout le parc avec un impact performance minimal.",
      "Blocage du ransomware de commodité sur serveurs et postes de travail.",
      "Contrôle des médias amovibles en environnement régulé.",
    ],
    faq=[
      ("EPP ou EDR — faut-il les deux ?",
       "La prévention (EPP) et la détection-réponse (EDR) sont complémentaires. La plupart des produits modernes livrent les deux dans un seul agent ; choisir l'un sans l'autre laisse un trou visible."),
      ("Qu'est-ce qui a remplacé l'antivirus classique ?",
       "L'AV comparait des fichiers à des signatures. L'EPP moderne ajoute comportement, ML et prévention au niveau de l'exploit, sans les angles morts du seul matching de signatures."),
    ]))

P("edr", "endpoint-xdr",
  en=dict(title="Endpoint Detection & Response (EDR)",
    claim="See every process lineage on every endpoint — and stop attacks in progress.",
    intro="EDR records a full activity graph on each endpoint — process trees, registry writes, network connections, file changes — so defenders can detect stealthy behavior, investigate scope and respond remotely.",
    caps=[
      ("Full telemetry", "Process ancestry and system events captured with enough depth to reconstruct an entire intrusion."),
      ("Behavioral detection", "Attacks using legitimate tools — PowerShell, WMI, signed binaries — surface as behavior chains, not signatures."),
      ("Remote response", "Isolate a host, kill processes and remove persistence without walking to the desk."),
      ("Threat hunting base", "Query the whole estate for the behaviors of one campaign in seconds."),
    ],
    uses=[
      "Detecting hands-on-keyboard intrusion beyond initial malware delivery.",
      "Scoping an incident across all endpoints before declaring containment.",
      "Hunting proactively for techniques seen in recent campaigns.",
    ],
    faq=[
      ("Why can't EDR just block everything automatically?",
       "Because adversaries use legitimate administration tools. Blocking all of them breaks operations. The value is precise detection with a human or automation making the right call."),
      ("What separates EDR from XDR?",
       "XDR extends the same detection model beyond endpoints — to identity, email, network and cloud — and correlates them in one incident view."),
    ]),
  fr=dict(title="Détection et réponse sur les terminaux (EDR)",
    claim="Voyez chaque lignée de processus sur chaque terminal — et arrêtez les attaques en cours.",
    intro="L'EDR enregistre un graphe d'activité complet sur chaque terminal — arbres de processus, écritures registre, connexions réseau, modifications de fichiers — pour détecter les comportements furtifs, mesurer l'étendue d'une intrusion et répondre à distance.",
    caps=[
      ("Télémétrie complète", "Ascendance des processus et événements système capturés assez finement pour reconstruire toute une intrusion."),
      ("Détection comportementale", "Les attaques utilisant des outils légitimes — PowerShell, WMI, binaires signés — apparaissent comme chaînes de comportement, pas comme signatures."),
      ("Réponse à distance", "Isole un hôte, tue des processus et supprime la persistance sans se déplacer au bureau."),
      ("Base de threat hunting", "Interroge tout le parc sur les comportements d'une campagne en quelques secondes."),
    ],
    uses=[
      "Détecter l'intrusion mains-au-clavier au-delà de la livraison initiale du malware.",
      "Délimiter un incident sur tous les terminaux avant d'annoncer l'endiguement.",
      "Chasser proactivement les techniques observées dans des campagnes récentes.",
    ],
    faq=[
      ("Pourquoi l'EDR ne bloque-t-il pas tout automatiquement ?",
       "Parce que les adversaires utilisent des outils d'administration légitimes. Les bloquer tous casserait l'exploitation. La valeur est une détection précise avec un humain — ou une automatisation — qui prend la bonne décision."),
      ("Qu'est-ce qui distingue EDR et XDR ?",
       "Le XDR étend le même modèle de détection au-delà des terminaux — identités, email, réseau et cloud — et les corrèle en une seule vue d'incident."),
    ]))

P("xdr", "endpoint-xdr",
  en=dict(title="Extended Detection & Response (XDR)",
    claim="Correlate endpoint, identity, email and cloud signals into single incidents.",
    intro="XDR extends detection and response across security layers. Instead of separate alerts per tool, it stitches telemetry from endpoints, identity infrastructure, email and cloud workloads into one correlated storyline per incident.",
    caps=[
      ("Cross-layer correlation", "One intrusion produces one incident — not 40 disconnected alerts across four consoles."),
      ("Identity context", "Lateral movement shows up as account behavior: impossible travel, unusual privilege use."),
      ("Automated investigation", "Pre-built logic assembles the timeline and scope of an attack while humans focus on response."),
      ("Unified response", "Containment actions — isolate host, disable account, revoke session — launch from the same console."),
    ],
    uses=[
      "Shortening triage in SOC teams drowning in parallel alert streams.",
      "Tracking identity-based attacks that never touch a traditional perimeter.",
      "Giving small teams the correlation reach of a large SOC.",
    ],
    faq=[
      ("Is XDR a product or an architecture?",
       "Both uses exist in the market. As a capability, it is cross-layer detection and response with correlated incidents — whether delivered by one vendor or integrated tooling."),
      ("What does XDR need to work?",
       "Broad, high-quality telemetry across endpoint, identity, email and cloud. Where coverage stops, correlation stops."),
    ]),
  fr=dict(title="Détection et réponse étendue (XDR)",
    claim="Corrélez signaux terminaux, identités, email et cloud en incidents uniques.",
    intro="Le XDR étend la détection et la réponse à toutes les couches de sécurité. Au lieu d'alertes séparées par outil, il assemble la télémétrie des terminaux, des identités, de l'email et des charges cloud en un seul scénario corrélé par incident.",
    caps=[
      ("Corrélation multi-couches", "Une intrusion produit un incident — pas 40 alertes déconnectées sur quatre consoles."),
      ("Contexte d'identité", "Le mouvement latéral apparaît comme comportement de compte : voyage impossible, usage inhabituel de privilèges."),
      ("Investigation automatisée", "Une logique prédéfinie assemble chronologie et portée de l'attaque pendant que les humains se concentrent sur la réponse."),
      ("Réponse unifiée", "Les actions d'endiguement — isoler l'hôte, désactiver le compte, révoquer la session — partent de la même console."),
    ],
    uses=[
      "Raccourcir le triage dans les SOC submergés de flux d'alertes parallèles.",
      "Suivre les attaques par identité qui ne touchent aucun périmètre classique.",
      "Donner aux petites équipes la portée de corrélation d'un grand SOC.",
    ],
    faq=[
      ("Le XDR est-il un produit ou une architecture ?",
       "Les deux usages existent sur le marché. En tant que capacité, c'est une détection-réponse multi-couches avec incidents corrélés — qu'elle vienne d'un éditeur unique ou d'outils intégrés."),
      ("De quoi le XDR a-t-il besoin pour fonctionner ?",
       "Une télémétrie large et de qualité sur terminal, identité, email et cloud. Là où la couverture s'arrête, la corrélation s'arrête."),
    ]))
