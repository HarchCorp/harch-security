# -*- coding: utf-8 -*-
"""site_data_f88.py — chantier 88 (WALL 3) : données des familles reconstruites.

Tout le contenu ici est DÉRIVÉ des modules de données existants
(intro/caps/uses/priorities/process réels) — réorganisé en structures
instrumentables (actes, chaînes de menace, phases). Aucun fait nouveau
n'est introduit : la même substance s'exprime en compositions.

Structures :
- SOLUTION_ACTS  : {slug: {loc: [3 actes (label, sub, body_html)]}}
- INDUSTRY_CHAINS: {slug: {loc: [(key, label, sub, body_html)]}} — 5 étapes
- SERVICE_PHASES : {slug: {loc: [(key, label, sub)]}} — le process réel
  découpé en étapes navigables
"""


def _p(*paras):
    return "".join("<p>%s</p>" % p for p in paras)


# ---------------------------------------------------------------------------
# 1. SOLUTION_ACTS — le mécanisme de chaque solution en trois actes
#    (label, sub) + corps rédigé depuis intro/caps/uses réels
# ---------------------------------------------------------------------------
SOLUTION_ACTS = {
    "zero-trust-transformation": {
        "en": [
            ("The situation", "What the estate looks like today",
             _p("Network-flat trust still runs the organization: once inside — VPN, office LAN, a jumped host — every workload assumes the rest of the network is safe. Each access request is not verified; the perimeter is.",
                "The transformation problem is not one product. It touches identity, network, endpoints and data controls at the same time, which is why piecemeal deployments stall.")),
            ("The mechanism", "How the program works",
             _p("Identity becomes the control plane: every access request is authenticated, authorized and inspected continuously, wherever the user, workload or asset sits.",
                "Micro-segmentation shrinks what any single foothold can reach. Continuous verification removes the one-time login as a lasting license. A measurable rollout gates each phase on evidence, not on calendar.")),
            ("The deployment", "How it lands",
             _p("The program sequences the estate in waves: crown-jewel access paths first, then the long tail of applications and workloads.",
                "Each wave ships with its own verification: coverage measured, exceptions inventoried, next wave adjusted. The scoped engagement defines the waves in writing before work starts.")),
        ],
        "fr": [
            ("La situation", "L'état du parc aujourd'hui",
             _p("La confiance réseau plate gouverne encore l'organisation : une fois à l'intérieur — VPN, LAN du bureau, un hôte compromis — chaque charge suppose que le reste du réseau est sûr. Aucune requête d'accès n'est vérifiée ; le périmètre, lui, l'est.",
                "Le problème de transformation n'est pas un produit : il touche identité, réseau, terminaux et contrôles de données en même temps — c'est pourquoi les déploiements au coup par coup s'enlisent.")),
            ("Le mécanisme", "Comment le programme fonctionne",
             _p("L'identité devient le plan de contrôle : chaque requête d'accès est authentifiée, autorisée et inspectée en continu, où que soit l'utilisateur, la charge ou l'actif.",
                "La micro-segmentation réduit ce qu'un seul point d'appui peut atteindre. La vérification continue retire la connexion unique comme licence durable. Le déploiement mesurable conditionne chaque phase à la preuve, pas au calendrier.")),
            ("Le déploiement", "Comment ça se pose",
             _p("Le programme séquence le parc par vagues : les chemins d'accès aux actifs vitaux d'abord, puis la longue traîne d'applications et de charges.",
                "Chaque vague embarque sa propre vérification : couverture mesurée, exceptions inventoriées, vague suivante ajustée. L'engagement à périmètre définit les vagues par écrit avant le début du travail.")),
        ],
    },
    "sase-adoption": {
        "en": [
            ("The situation", "What the estate looks like today",
             _p("Security and network services live in stacked on-premises appliances: one stack per site, one refresh cycle per vendor, one policy model per box.",
                "Branches wait on hardware; users off-network fall out of the policy; the stack scales with procurement, not with the organization.")),
            ("The mechanism", "How the program works",
             _p("Convergence moves the edge to a single cloud-delivered service serving every user, branch and cloud — one policy engine, one client experience.",
                "Phased convergence keeps the estate running while the edge migrates. Performance engineering protects the user experience at each cutover. An exit-vendor strategy is designed before dependence forms, not after.")),
            ("The deployment", "How it lands",
             _p("Sites and user cohorts migrate in planned phases, each with measured latency and fallback defined before cutover.",
                "The program leaves behind one policy model that scales with the organization instead of its hardware refresh cycle — documented wave by wave in the written engagement.")),
        ],
        "fr": [
            ("La situation", "L'état du parc aujourd'hui",
             _p("Les services de sécurité et de réseau vivent dans des piles d'équipements sur site : une pile par site, un cycle de renouvellement par fournisseur, un modèle de politique par boîtier.",
                "Les agences attendent le matériel ; les utilisateurs hors réseau sortent de la politique ; la pile évolue avec les achats, pas avec l'organisation.")),
            ("Le mécanisme", "Comment le programme fonctionne",
             _p("La convergence déplace le bord vers un service cloud unique servant chaque utilisateur, agence et cloud — un moteur de politique, une expérience client.",
                "La convergence par phases maintient le parc en service pendant la migration du bord. L'ingénierie de performance protège l'expérience utilisateur à chaque bascule. Une stratégie de sortie fournisseur se conçoit avant la dépendance, pas après.")),
            ("Le déploiement", "Comment ça se pose",
             _p("Les sites et cohortes d'utilisateurs migrent par phases planifiées, chacune avec latence mesurée et repli défini avant la bascule.",
                "Le programme laisse derrière lui un modèle de politique unique qui évolue avec l'organisation et non son cycle de renouvellement matériel — documenté vague par vague dans l'engagement écrit.")),
        ],
    },
    "soc-modernization": {
        "en": [
            ("The situation", "What the estate looks like today",
             _p("The SOC absorbs alert volume: more rules, more feeds, more dashboards — and detection quality does not move. Time-to-detect and time-to-contain stay unmeasured.",
                "Coverage against adversary behavior is unknown, so the team cannot say which attack steps would be seen and which would not.")),
            ("The mechanism", "How the program works",
             _p("The modern SOC rebuilds around telemetry, automation and detection engineering. Coverage is mapped against adversary behavior, not alert counts.",
                "Automation-first response removes the manual triage floor. Hybrid staffing blends senior engineering with the client's analysts — capability transfers instead of depending on a vendor.")),
            ("The deployment", "How it lands",
             _p("The program installs coverage mapping first — the honest baseline of what is seen and unseen — then detection engineering and automation in successive waves.",
                "Each wave reports measured time-to-detect and time-to-contain movement; the engagement's written scope fixes the telemetry sources and response permissions up front.")),
        ],
        "fr": [
            ("La situation", "L'état du parc aujourd'hui",
             _p("Le SOC absorbe du volume d'alertes : plus de règles, plus de flux, plus de tableaux de bord — et la qualité de détection ne bouge pas. Les délais de détection et de confinement restent non mesurés.",
                "La couverture face aux comportements adverses est inconnue : l'équipe ne peut pas dire quelles étapes d'attaque seraient vues et lesquelles non.")),
            ("Le mécanisme", "Comment le programme fonctionne",
             _p("Le SOC moderne se reconstruit autour de la télémétrie, de l'automatisation et de l'ingénierie de détection. La couverture se cartographie face aux comportements adverses, pas aux compteurs d'alertes.",
                "La réponse automation-first retire l'étage de triage manuel. Le staffing hybride mêle ingénierie senior et analystes du client — la capacité se transfère au lieu de dépendre d'un fournisseur.")),
            ("Le déploiement", "Comment ça se pose",
             _p("Le programme pose d'abord la cartographie de couverture — la base honnête du vu et du non-vu — puis l'ingénierie de détection et l'automatisation par vagues successives.",
                "Chaque vague rapporte le mouvement mesuré des délais de détection et de confinement ; le périmètre écrit de l'engagement fixe d'avance les sources de télémétrie et les permissions de réponse.")),
        ],
    },
    "cloud-migration-security": {
        "en": [
            ("The situation", "What the estate looks like today",
             _p("Cloud migration changes the security model faster than controls adapt: identity becomes the perimeter, configuration becomes the attack surface, and the speed of change outruns manual review.",
                "Security that inspects after the fact arrives too late — the workload already shipped.")),
            ("The mechanism", "How the program works",
             _p("Guardrails bake into the landing zone: the platform refuses misconfiguration at deploy time instead of flagging it afterwards.",
                "Identity-first design anchors every workload access. Workload pipeline controls gate what reaches production. Shared-responsibility mapping writes down exactly which layer the client owns and which the provider owns — the ambiguity that incidents exploit.")),
            ("The deployment", "How it lands",
             _p("The program lands the guardrails with the first workloads, then extends them to each migrated environment in documented waves.",
                "Every wave ships with its responsibility map and its pipeline gates — auditable in the written scope from day one.")),
        ],
        "fr": [
            ("La situation", "L'état du parc aujourd'hui",
             _p("La migration cloud change le modèle de sécurité plus vite que les contrôles ne s'adaptent : l'identité devient le périmètre, la configuration devient la surface d'attaque, et la vitesse de changement dépasse la revue manuelle.",
                "Une sécurité qui inspecte a posteriori arrive trop tard — la charge est déjà livrée.")),
            ("Le mécanisme", "Comment le programme fonctionne",
             _p("Les garde-fous s'intègrent à la zone d'atterrissage : la plateforme refuse la mauvaise configuration au déploiement au lieu de la signaler après coup.",
                "La conception identité-d'abord ancre chaque accès aux charges. Les contrôles de pipeline gate ce qui atteint la production. La cartographie de responsabilité partagée écrit noir sur blanc quelle couche appartient au client et laquelle au fournisseur — l'ambiguïté que les incidents exploitent.")),
            ("Le déploiement", "Comment ça se pose",
             _p("Le programme pose les garde-fous avec les premières charges, puis les étend à chaque environnement migré par vagues documentées.",
                "Chaque vague embarque sa carte de responsabilités et ses portes de pipeline — auditables dans le périmètre écrit dès le premier jour.")),
        ],
    },
    "ransomware-defense": {
        "en": [
            ("The situation", "What the estate looks like today",
             _p("Ransomware is a chain, not an event: phishing or exposed access gets in, credential abuse and lateral movement spread, then encryption and extortion monetize the position.",
                "Defense that only guards the last link — backups — pays full price for every earlier link left open.")),
            ("The mechanism", "How the program works",
             _p("The program breaks the chain at several links. Access hardening closes the entries. Lateral movement barriers contain what does get in.",
                "Ransomware-aware detection recognizes the behavioral signature of staging and encryption, not just known binaries. Recovery integrity proves the restore path before it is needed.")),
            ("The deployment", "How it lands",
             _p("Access paths and recovery integrity land first — the two links with the worst failure modes — then detection and containment follow in measured waves.",
                "Each wave is exercised against the recorded incident patterns of the sector; the scoped engagement fixes the estate perimeter and the recovery guarantee in writing.")),
        ],
        "fr": [
            ("La situation", "L'état du parc aujourd'hui",
             _p("Le rançongiciel est une chaîne, pas un événement : le hameçonnage ou un accès exposé entre, l'abus d'identifiants et le mouvement latéral se propagent, puis le chiffrement et l'extorsion monétisent la position.",
                "Une défense qui ne garde que le dernier maillon — les sauvegardes — paie plein prix chaque maillon précédent laissé ouvert.")),
            ("Le mécanisme", "Comment le programme fonctionne",
             _p("Le programme casse la chaîne à plusieurs maillons. Le durcissement des accès ferme les entrées. Les barrières au mouvement latéral contiennent ce qui entre quand même.",
                "La détection consciente du rançongiciel reconnaît la signature comportementale du staging et du chiffrement, pas seulement les binaires connus. L'intégrité de récupération prouve le chemin de restauration avant qu'il ne soit nécessaire.")),
            ("Le déploiement", "Comment ça se pose",
             _p("Les chemins d'accès et l'intégrité de récupération atterrissent d'abord — les deux maillons aux modes de défaillance les plus graves — puis détection et confinement suivent par vagues mesurées.",
                "Chaque vague s'exerce contre les schémas d'incident enregistrés du secteur ; l'engagement à périmètre fixe par écrit le périmètre du parc et la garantie de récupération.")),
        ],
    },
    "hybrid-workforce-security": {
        "en": [
            ("The situation", "What the estate looks like today",
             _p("Hybrid work ended the assumption that security equals the office network: the same users, the same data, a different network every week.",
                "Controls that only hold on the corporate LAN silently stop applying where the work actually happens.")),
            ("The mechanism", "How the program works",
             _p("Location-independent access applies the same identity, device and data controls wherever the user sits — the home network is treated as hostile by default.",
                "Device trust enforcement gates access on the device's actual posture, not its presence. Data behavior controls watch how data moves, not just where it is stored.")),
            ("The deployment", "How it lands",
             _p("The program converges access paths first — one control point instead of per-network exemptions — then extends device-trust and data controls in waves.",
                "Unmanaged-network defaults land as policy in the written scope; each wave reports its coverage across the hybrid estate.")),
        ],
        "fr": [
            ("La situation", "L'état du parc aujourd'hui",
             _p("Le travail hybride a clos l'hypothèse que sécurité égale le réseau du bureau : mêmes utilisateurs, mêmes données, un réseau différent chaque semaine.",
                "Les contrôles qui ne tiennent que sur le LAN d'entreprise cessent silencieusement de s'appliquer là où le travail se fait réellement.")),
            ("Le mécanisme", "Comment le programme fonctionne",
             _p("L'accès indépendant de la localisation applique les mêmes contrôles d'identité, de terminal et de données où que soit l'utilisateur — le réseau domestique est traité comme hostile par défaut.",
                "L'application de la confiance terminal conditionne l'accès à la posture réelle du terminal, pas à sa présence. Les contrôles de comportement des données surveillent comment les données bougent, pas seulement où elles reposent.")),
            ("Le déploiement", "Comment ça se pose",
             _p("Le programme converge d'abord les chemins d'accès — un point de contrôle au lieu d'exemptions par réseau — puis étend les contrôles de terminal et de données par vagues.",
                "Les défauts réseau-non-géré atterrissent comme politique dans le périmètre écrit ; chaque vague rapporte sa couverture sur le parc hybride.")),
        ],
    },
    "ot-industrial-security": {
        "en": [
            ("The situation", "What the estate looks like today",
             _p("Operational technology runs factories, utilities and logistics on protocols and lifetimes foreign to IT security — some assets will never be patched in their service life.",
                "Applying IT security reflexes to OT harms safety and availability, which are the actual priorities of production.")),
            ("The mechanism", "How the program works",
             _p("Industrial segmentation separates what must not touch: production zones, engineering planes, enterprise IT.",
                "Asset visibility inventories what actually runs — the unpatchable and the invisible included. Risk-paced patching aligns change windows with real production risk. Incident playbooks for production rehearse response without stopping the line.")),
            ("The deployment", "How it lands",
             _p("Visibility and segmentation land first — the controls that shrink exposure without touching availability — then patching cadence and playbooks follow.",
                "The written scope fixes the production constraints and safety rules before any control is proposed.")),
        ],
        "fr": [
            ("La situation", "L'état du parc aujourd'hui",
             _p("La technologie opérationnelle fait tourner usines, services publics et logistique sur des protocoles et des durées de vie étrangers à la sécurité informatique — certains actifs ne seront jamais corrigés dans leur vie utile.",
                "Appliquer les réflexes de la sécurité informatique à l'OT nuit à la sécurité et à la disponibilité, qui sont les priorités réelles de la production.")),
            ("Le mécanisme", "Comment le programme fonctionne",
             _p("La segmentation industrielle sépare ce qui ne doit pas se toucher : zones de production, plans d'ingénierie, informatique d'entreprise.",
                "La visibilité des actifs inventorie ce qui tourne réellement — l'incorrigeable et l'invisible compris. Le patching au rythme du risque aligne les fenêtres de changement sur le risque réel de production. Les playbooks d'incident pour la production répètent la réponse sans arrêter la ligne.")),
            ("Le déploiement", "Comment ça se pose",
             _p("La visibilité et la segmentation atterrissent d'abord — les contrôles qui réduisent l'exposition sans toucher la disponibilité — puis cadence de patching et playbooks suivent.",
                "Le périmètre écrit fixe les contraintes de production et les règles de sécurité avant toute proposition de contrôle.")),
        ],
    },
    "secure-ai-adoption": {
        "en": [
            ("The situation", "What the estate looks like today",
             _p("Organizations are adopting AI faster than they are governing it: data flows to models without a rule for which data may, agents act with unbounded permissions, and deployed systems lack runtime defenses.",
                "The productivity gains are real — so is the untracked exposure.")),
            ("The mechanism", "How the program works",
             _p("An AI usage policy establishes what data may flow to which models — written, not implied. Gateway governance enforces it at the edge where the traffic actually passes.",
                "Agent containment constrains what automated actors may touch. Posture visibility keeps the inventory of usage, models and permissions current — the CBOM discipline applied to the AI estate.")),
            ("The deployment", "How it lands",
             _p("The gateway and policy land first — the boundary that stops new untracked exposure immediately — then agent constraints and posture instrumentation follow.",
                "The program's written scope fixes which AI systems are covered in the first wave and the evidence each wave must produce.")),
        ],
        "fr": [
            ("La situation", "L'état du parc aujourd'hui",
             _p("Les organisations adoptent l'IA plus vite qu'elles ne la gouvernent : les données affluent vers les modèles sans règle sur lesquelles peuvent partir, les agents agissent avec des permissions sans bornes, et les systèmes déployés manquent de défenses d'exécution.",
                "Les gains de productivité sont réels — l'exposition non suivie l'est aussi.")),
            ("Le mécanisme", "Comment le programme fonctionne",
             _p("Une politique d'usage de l'IA établit quelles données peuvent aller vers quels modèles — écrite, pas implicite. La gouvernance par passerelle l'applique au bord où le trafic passe réellement.",
                "Le confinement des agents borne ce que les acteurs automatiques peuvent toucher. La visibilité de posture maintient l'inventaire des usages, modèles et permissions à jour — la discipline CBOM appliquée au parc IA.")),
            ("Le déploiement", "Comment ça se pose",
             _p("La passerelle et la politique atterrissent d'abord — la frontière qui arrête immédiatement toute nouvelle exposition non suivie — puis les contraintes d'agents et l'instrumentation de posture suivent.",
                "Le périmètre écrit du programme fixe quels systèmes IA sont couverts par la première vague et quelle preuve chaque vague doit produire.")),
        ],
    },
}


# ---------------------------------------------------------------------------
# 2. INDUSTRY_CHAINS — la menace sectorielle en cinq étapes cliquables
#    (key, label, sub) + corps : les menaces PUBLIQUES du secteur, alignées
#    sur les intro/priorities réels du module — jamais de client nommé.
# ---------------------------------------------------------------------------
_CHAIN_KEYS = ["entry", "foothold", "lateral", "crypto", "impact"]

INDUSTRY_CHAINS = {
    "financial-services": {
        "en": [
            ("Entry", "Initial access", _p("Phishing and credential stuffing against retail banking portals; exposed remote access left on test infrastructure. Money is the target, and the entry points follow it.")),
            ("Foothold", "Establishing presence", _p("Valid credentials harvested or purchased; MFA fatigue where the second factor is a prompt rather than a phishing-resistant flow.")),
            ("Lateral", "Movement inside", _p("Movement from user workspace to payment-adjacent systems; third-party and vendor connections become corridors — the supply chain to the ledger.")),
            ("Crypto", "Cryptographic layer", _p("Legacy TLS on legacy channels; HSM and key-management practices audited but endpoints unassessed — the quantum deadline lands on the long-lived keys first.")),
            ("Impact", "Where it lands", _p("Fraud loops, regulatory breach reporting, supervisory findings — the impact is financial, legal and reputational at once.")),
        ],
        "fr": [
            ("Entrée", "Accès initial", _p("Hameçonnage et bourrage d'identifiants contre les portails bancaires de détail ; accès distant exposé oublié sur des infrastructures de test. L'argent est la cible, et les points d'entrée la suivent.")),
            ("Point d'appui", "Présence établie", _p("Identifiants valides récoltés ou achetés ; fatigue MFA là où le second facteur est une invite plutôt qu'un flux résistant au hameçonnage.")),
            ("Latéral", "Mouvement interne", _p("Mouvement du poste utilisateur vers les systèmes adjacents aux paiements ; les connexions tiers et fournisseurs deviennent des couloirs — la chaîne d'approvisionnement jusqu'au registre.")),
            ("Cryptographique", "Couche cryptographique", _p("TLS hérités sur des canaux hérités ; pratiques HSM et de gestion de clés auditées mais points de terminaison non évalués — l'échéance quantique frappe d'abord les clés longue durée de vie.")),
            ("Impact", "Où ça frappe", _p("Boucles de fraude, notifications de violation réglementaires, constats de supervision — l'impact est financier, juridique et réputationnel à la fois.")),
        ],
    },
    "healthcare": {
        "en": [
            ("Entry", "Initial access", _p("Phishing against clinical and administrative staff during high workload; exposed legacy systems with unpatchable medical devices on the same segments.")),
            ("Foothold", "Establishing presence", _p("Credential abuse on shared workstations; clinical single-sign-on designed for speed becomes persistence.")),
            ("Lateral", "Movement inside", _p("Flat clinical networks carry the movement — imaging, PACS and legacy systems reachable from ordinary endpoints.")),
            ("Crypto", "Cryptographic layer", _p("Long-lived device certificates and legacy protocol stacks on the medical estate; the unpatchable inventory is also the unassessed inventory.")),
            ("Impact", "Where it lands", _p("Ransomware against clinical continuity — diverted ambulances, paper fallback, patient safety exposure — plus regulated data breach.")),
        ],
        "fr": [
            ("Entrée", "Accès initial", _p("Hameçonnage contre les équipes cliniques et administratives en surcharge ; systèmes hérités exposés avec des dispositifs médicaux incorrigibles sur les mêmes segments.")),
            ("Point d'appui", "Présence établie", _p("Abus d'identifiants sur des postes partagés ; l'authentification unique clinique conçue pour la rapidité devient persistance.")),
            ("Latéral", "Mouvement interne", _p("Les réseaux cliniques plats portent le mouvement — imagerie, PACS et systèmes hérités joignables depuis des terminaux ordinaires.")),
            ("Cryptographique", "Couche cryptographique", _p("Certificats de dispositifs longue durée de vie et piles de protocoles héritées sur le parc médical ; l'inventaire incorrigible est aussi l'inventaire non évalué.")),
            ("Impact", "Où ça frappe", _p("Rançongiciel contre la continuité clinique — ambulances déroutées, repli papier, exposition de la sécurité des patients — plus violation de données réglementée.")),
        ],
    },
    "public-sector": {
        "en": [
            ("Entry", "Initial access", _p("Phishing against civil-service inboxes at scale; exposed remote-access endpoints on aging infrastructure; supplier credentials reused across agencies.")),
            ("Foothold", "Establishing presence", _p("Persistence in office-document chains and mail systems — the collaboration layer becomes the staging ground.")),
            ("Lateral", "Movement inside", _p("Movement across federated agency networks where trust was designed for cooperation, not containment.")),
            ("Crypto", "Cryptographic layer", _p("Decades-old protocol stacks on essential systems; classified-grade handling sits next to unassessed legacy cryptography.")),
            ("Impact", "Where it lands", _p("Essential-service interruption, published breach reporting obligations, state-actor exposure — the transparency duty and the attack surface grow together.")),
        ],
        "fr": [
            ("Entrée", "Accès initial", _p("Hameçonnage à grande échelle contre les boîtes de la fonction publique ; points d'accès distant exposés sur des infrastructures vieillissantes ; identifiants fournisseurs réutilisés entre agences.")),
            ("Point d'appui", "Présence établie", _p("Persistance dans les chaînes de documents bureautiques et de messagerie — la couche de collaboration devient la zone de staging.")),
            ("Latéral", "Mouvement interne", _p("Mouvement à travers des réseaux d'agences fédérées où la confiance fut conçue pour la coopération, non pour le confinement.")),
            ("Cryptographique", "Couche cryptographique", _p("Piles de protocoles vieilles de décennies sur des systèmes essentiels ; la manipulation de grade classifié côtoie la cryptographie héritée non évaluée.")),
            ("Impact", "Où ça frappe", _p("Interruption de service essentiel, obligations de notification publiées, exposition à des acteurs étatiques — le devoir de transparence et la surface d'attaque grandissent ensemble.")),
        ],
    },
    "retail-ecommerce": {
        "en": [
            ("Entry", "Initial access", _p("Credential stuffing against storefront accounts at scale; bot-driven entry during peaks; compromised supplier tooling on the e-commerce platform.")),
            ("Foothold", "Establishing presence", _p("Valid customer-session abuse; payment-adjacent plugin persistence on the storefront.")),
            ("Lateral", "Movement inside", _p("Movement from storefront to fulfillment and store systems; e-commerce platform privileges bridge corporate and retail networks.")),
            ("Crypto", "Cryptographic layer", _p("Payment path integrity depends on TLS and tokenization hygiene across a wide, seasonal, third-party-heavy estate.")),
            ("Impact", "Where it lands", _p("Bot-driven inventory and margin loss during peaks, payment-path compromise, customer-data stewardship failures — revenue impact measured in trading days.")),
        ],
        "fr": [
            ("Entrée", "Accès initial", _p("Bourrage d'identifiants contre les comptes clients à grande échelle ; entrée par bots pendant les pics ; outillage fournisseur compromis sur la plateforme d'e-commerce.")),
            ("Point d'appui", "Présence établie", _p("Abus de sessions clients valides ; persistance dans des greffons adjacents aux paiements sur la vitrine.")),
            ("Latéral", "Mouvement interne", _p("Mouvement de la vitrine vers les systèmes de préparation et de magasin ; les privilèges de la plateforme font pont entre réseaux d'entreprise et de détail.")),
            ("Cryptographique", "Couche cryptographique", _p("L'intégrité du chemin de paiement dépend de l'hygiène TLS et de tokenisation sur un parc large, saisonnier et riche en tiers.")),
            ("Impact", "Où ça frappe", _p("Perte d'inventaire et de marge par bots pendant les pics, compromission du chemin de paiement, défaillances de gouvern des données clients — l'impact se mesure en jours de commerce.")),
        ],
    },
    "manufacturing": {
        "en": [
            ("Entry", "Initial access", _p("Phishing on engineering and procurement inboxes; exposed remote maintenance paths into plant networks; supplier VPNs with stale credentials.")),
            ("Foothold", "Establishing presence", _p("Persistence on engineering workstations that bridge IT and production — the CAD seat is the gateway to the line.")),
            ("Lateral", "Movement inside", _p("Movement across the IT/OT boundary where segmentation is missing; production protocols trusted by design.")),
            ("Crypto", "Cryptographic layer", _p("Long-lifecycle assets mean compensating controls carry the exposure; protocol-aware monitoring must see what encryption hides.")),
            ("Impact", "Where it lands", _p("Production stoppage, safety-system risk, recovery measured in weeks — the impact line is the line itself.")),
        ],
        "fr": [
            ("Entrée", "Accès initial", _p("Hameçonnage sur les messageries d'ingénierie et d'achats ; chemins de maintenance distante exposés vers les réseaux d'usine ; VPN fournisseurs aux identifiants périmés.")),
            ("Point d'appui", "Présence établie", _p("Persistance sur des postes d'ingénierie qui font pont entre informatique et production — le poste CAO est la porte vers la ligne.")),
            ("Latéral", "Mouvement interne", _p("Mouvement à travers la frontière informatique/OT là où la segmentation manque ; protocoles de production approuvés par conception.")),
            ("Cryptographique", "Couche cryptographique", _p("Les actifs à longue durée de vie font porter l'exposition par des contrôles compensatoires ; la supervision sensible aux protocoles doit voir ce que le chiffrement cache.")),
            ("Impact", "Où ça frappe", _p("Arrêt de production, risque pour les systèmes de sécurité, récupération mesurée en semaines — la ligne d'impact, c'est la ligne elle-même.")),
        ],
    },
    "energy-utilities": {
        "en": [
            ("Entry", "Initial access", _p("Exposed remote-access paths on field and substation assets; supplier maintenance chains into grid systems; spear-phishing against operations staff.")),
            ("Foothold", "Establishing presence", _p("Persistence on protocol gateways and remote-terminal units — devices designed to stay for decades.")),
            ("Lateral", "Movement inside", _p("Movement across utility networks where segmentation follows organizational history rather than blast-radius analysis.")),
            ("Crypto", "Cryptographic layer", _p("Field assets with long lifecycles hold keys that outlive the migration deadlines; compensating controls are the honest answer to what cannot be replaced.")),
            ("Impact", "Where it lands", _p("Grid stability, resilience obligations, sovereign incident response — the impact is measured against regulated service continuity, not just data.")),
        ],
        "fr": [
            ("Entrée", "Accès initial", _p("Chemins d'accès distant exposés sur des actifs de terrain et de sous-station ; chaînes de maintenance fournisseur vers les systèmes de réseau ; hameçonnage ciblé contre les équipes d'exploitation.")),
            ("Point d'appui", "Présence établie", _p("Persistance sur des passerelles de protocoles et des unités distantes — des équipements conçus pour rester des décennies.")),
            ("Latéral", "Mouvement interne", _p("Mouvement à travers des réseaux d'utilité où la segmentation suit l'histoire organisationnelle plutôt que l'analyse du rayon d'impact.")),
            ("Cryptographique", "Couche cryptographique", _p("Les actifs de terrain à longue durée de vie portent des clés qui survivent aux échéances de migration ; les contrôles compensatoires sont la réponse honnête à ce qui ne se remplace pas.")),
            ("Impact", "Où ça frappe", _p("Stabilité du réseau, obligations de résilience, réponse aux incidents souveraine — l'impact se mesure contre la continuité de service réglementée, pas seulement contre les données.")),
        ],
    },
    "education": {
        "en": [
            ("Entry", "Initial access", _p("Credential waves against student and staff accounts at term openings; exposed research systems built for openness by default.")),
            ("Foothold", "Establishing presence", _p("Persistence in mail and collaboration suites — the shared academic toolchain.")),
            ("Lateral", "Movement inside", _p("Movement toward research data and grant-financed systems where access was designed for collaboration.")),
            ("Crypto", "Cryptographic layer", _p("Estate churn means device and service keys rotate constantly; inventory is the prerequisite nobody funded.")),
            ("Impact", "Where it lands", _p("Research-data loss, grant-compliance exposure, identity churn that defeats manual response — minimal staff meets maximal turnover.")),
        ],
        "fr": [
            ("Entrée", "Accès initial", _p("Vagues d'identifiants contre les comptes étudiants et personnels aux rentrées ; systèmes de recherche exposés, construits ouverts par défaut.")),
            ("Point d'appui", "Présence établie", _p("Persistance dans les messageries et suites collaboratives — la chaîne d'outils académique partagée.")),
            ("Latéral", "Mouvement interne", _p("Mouvement vers les données de recherche et les systèmes financés par subventions, où l'accès fut conçu pour la collaboration.")),
            ("Cryptographique", "Couche cryptographique", _p("Le renouvellement du parc fait tourner clés et services en permanence ; l'inventaire est le prérequis que personne n'a financé.")),
            ("Impact", "Où ça frappe", _p("Perte de données de recherche, exposition de conformité aux subventions, renouvellement d'identité qui défait la réponse manuelle — effectif minimal contre rotation maximale.")),
        ],
    },
    "transportation-logistics": {
        "en": [
            ("Entry", "Initial access", _p("Partner API credentials and dispatch-facing systems as entry; exposed tracking interfaces and EDI chains.")),
            ("Foothold", "Establishing presence", _p("Persistence in integration middleware — the connective tissue between carriers, warehouses and customers.")),
            ("Lateral", "Movement inside", _p("Movement across warehouse edges and dispatch networks; segmentation follows cargo flow, not blast radius.")),
            ("Crypto", "Cryptographic layer", _p("Partner-facing channels carry the exposure: API keys, EDI tunnels, cross-border data paths with mixed cryptography.")),
            ("Impact", "Where it lands", _p("Dispatch availability, cargo-data integrity, cross-border compliance — the impact moves with the goods.")),
        ],
        "fr": [
            ("Entrée", "Accès initial", _p("Identifiants d'API partenaires et systèmes face au dispatchement comme entrées ; interfaces de suivi exposées et chaînes EDI.")),
            ("Point d'appui", "Présence établie", _p("Persistance dans l'intergiciel d'intégration — le tissu conjonctif entre transporteurs, entrepôts et clients.")),
            ("Latéral", "Mouvement interne", _p("Mouvement à travers les bords d'entrepôt et les réseaux de dispatchement ; la segmentation suit le flux de cargaison, pas le rayon d'impact.")),
            ("Cryptographique", "Couche cryptographique", _p("Les canaux face aux partenaires portent l'exposition : clés d'API, tunnels EDI, chemins de données transfrontaliers à la cryptographie mixte.")),
            ("Impact", "Où ça frappe", _p("Disponibilité du dispatchement, intégrité des données de cargaison, conformité transfrontalière — l'impact se déplace avec les marchandises.")),
        ],
    },
    "small-medium-business": {
        "en": [
            ("Entry", "Initial access", _p("Fraud-aware email attacks and reused passwords against a small perimeter; the entry points are the same as for large estates, with a fraction of the staffing.")),
            ("Foothold", "Establishing presence", _p("Persistence in the one directory and the mail tenant that run the whole company.")),
            ("Lateral", "Movement inside", _p("Movement from the directory to every SaaS tenant — password reuse is the lateral movement.")),
            ("Crypto", "Cryptographic layer", _p("Vendor-trust shortcuts and unrotated service keys; the exposure hides in defaults nobody reviewed.")),
            ("Impact", "Where it lands", _p("Fraud loss, ransomware against the one backup, vendor-risk chain — the impact is existential at this size.")),
        ],
        "fr": [
            ("Entrée", "Accès initial", _p("Attaques de courriel conscientes de la fraude et mots de passe réutilisés contre un petit périmètre ; les points d'entrée sont ceux des grands parcs, avec une fraction de l'effectif.")),
            ("Point d'appui", "Présence établie", _p("Persistance dans l'unique annuaire et le locataire de messagerie qui font tourner toute l'entreprise.")),
            ("Latéral", "Mouvement interne", _p("Mouvement de l'annuaire vers chaque locataire SaaS — la réutilisation de mots de passe EST le mouvement latéral.")),
            ("Cryptographique", "Couche cryptographique", _p("Raccourcis de confiance fournisseur et clés de service jamais renouvelées ; l'exposition se cache dans des défauts que personne n'a revus.")),
            ("Impact", "Où ça frappe", _p("Perte par fraude, rançongiciel contre l'unique sauvegarde, chaîne de risque fournisseur — à cette taille, l'impact est existentiel.")),
        ],
    },
}

# ---------------------------------------------------------------------------
# 3. SERVICE_PHASES — le process réel de chaque service en étapes navigables
#    (découpe du champ « process » existant — même substance, forme pilotable)
# ---------------------------------------------------------------------------
SERVICE_PHASES = {
    "incident-response": {
        "en": [
            ("scope", "Scoping call & containment assessment", "Engagement starts with a scoping call and immediate containment assessment."),
            ("collect", "Evidence collection", "Evidence is collected and preserved with chain of custody."),
            ("remediate", "Host-by-host remediation", "Host-by-host remediation removes access and persistence."),
            ("review", "Written review", "The close-out review converts the incident into control improvements."),
        ],
        "fr": [
            ("scope", "Appel de cadrage et évaluation de confinement", "L'engagement débute par un appel de cadrage et une évaluation immédiate du confinement."),
            ("collect", "Collecte de preuves", "Les preuves sont collectées et préservées avec chaîne de garde."),
            ("remediate", "Remédiation hôte par hôte", "La remédiation hôte par hôte retire accès et persistance."),
            ("review", "Revue écrite", "La revue de clôture convertit l'incident en améliorations de contrôles."),
        ],
    },
    "mdr": {
        "en": [
            ("onboard", "Telemetry onboarding", "Onboarding inventories your telemetry sources and response permissions."),
            ("thresholds", "Escalation thresholds", "Escalation thresholds are defined with your team."),
            ("operate", "Steady-state operation", "Steady-state operation runs detection, investigation and response."),
            ("reviews", "Monthly reviews", "Monthly reviews track incident metrics and coverage."),
        ],
        "fr": [
            ("onboard", "Intégration télémétrique", "L'intégration inventorie vos sources de télémétrie et permissions de réponse."),
            ("thresholds", "Seuils d'escalade", "Les seuils d'escalade se définissent avec votre équipe."),
            ("operate", "Opération en régime établi", "Le régime établi conduit détection, investigation et réponse."),
            ("reviews", "Revues mensuelles", "Les revues mensuelles suivent métriques d'incidents et couverture."),
        ],
    },
    "penetration-testing": {
        "en": [
            ("scope", "Scoping & rules of engagement", "Scoping defines targets and the rules of engagement."),
            ("external", "External footprint", "Testing proceeds from the external footprint."),
            ("internal", "Agreed internal targets", "Testing reaches the agreed internal targets."),
            ("report", "Reporting & retest", "Reporting and a retest close the loop."),
        ],
        "fr": [
            ("scope", "Cadrage et règles d'engagement", "Le cadrage définit cibles et règles d'engagement."),
            ("external", "Empreinte externe", "Les tests procèdent de l'empreinte externe."),
            ("internal", "Cibles internes convenues", "Les tests atteignent les cibles internes convenues."),
            ("report", "Rapport et re-test", "Le rapport et un re-test referment la boucle."),
        ],
    },
    "red-team": {
        "en": [
            ("objectives", "Objectives & rules", "Objectives and rules are set with leadership."),
            ("opsec", "Operational security", "The operation runs over weeks under operational security."),
            ("execute", "The operation", "The operation executes against the agreed objectives."),
            ("debrief", "Joint debrief", "Findings and detection gaps are debriefed in a joint session."),
        ],
        "fr": [
            ("objectives", "Objectifs et règles", "Objectifs et règles se fixent avec la direction."),
            ("opsec", "Sécurité opérationnelle", "L'opération se déroule sur des semaines sous sécurité opérationnelle."),
            ("execute", "L'opération", "L'opération s'exécute contre les objectifs convenus."),
            ("debrief", "Débriefing conjoint", "Constats et lacunes de détection se débriefent en session conjointe."),
        ],
    },
    "tabletop-exercises": {
        "en": [
            ("prepare", "Preparation", "Preparation aligns the scenario and participants."),
            ("session", "Facilitated session", "The facilitated session runs two to four hours."),
            ("debrief", "Debrief", "The debrief converts observations into an owned improvement list."),
        ],
        "fr": [
            ("prepare", "Préparation", "La préparation aligne scénario et participants."),
            ("session", "Session facilitée", "La session facilitée se déroule sur deux à quatre heures."),
            ("debrief", "Débriefing", "Le débriefing convertit les observations en liste d'améliorations attribuées."),
        ],
    },
    "compromise-assessment": {
        "en": [
            ("collect", "Collection", "Assessment runs against telemetry and host-level collection across the agreed scope."),
            ("triage", "Triage with your team", "Findings are triaged with your team."),
            ("conclude", "Evidence-backed conclusion", "The conclusion is delivered with evidence and recommended response."),
        ],
        "fr": [
            ("collect", "Collecte", "L'évaluation s'exécute sur la télémétrie et la collecte au niveau des hôtes sur le périmètre convenu."),
            ("triage", "Tri avec votre équipe", "Les constats se trient avec votre équipe."),
            ("conclude", "Conclusion sur preuves", "La conclusion est livrée avec preuves et réponse recommandée."),
        ],
    },
    "soc-assessment": {
        "en": [
            ("interview", "Interviews & data review", "Assessment combines interviews, data review and observation over several weeks."),
            ("findings", "Findings", "Findings are compiled against the operations baseline."),
            ("roadmap", "Roadmap", "The roadmap is presented to security leadership and operations staff."),
        ],
        "fr": [
            ("interview", "Entretiens et revue de données", "L'évaluation combine entretiens, revue de données et observation sur plusieurs semaines."),
            ("findings", "Constats", "Les constats se compilent contre la base opérationnelle."),
            ("roadmap", "Feuille de route", "La feuille de route se présente à la direction sécurité et aux équipes opérationnelles."),
        ],
    },
    "virtual-ciso": {
        "en": [
            ("cadence", "Fixed monthly cadence", "Engagement runs at a fixed monthly cadence — strategy sessions and reporting cycles."),
            ("escalation", "On-demand escalation", "On-demand escalation covers incidents and decisions between cycles."),
            ("adjust", "Scope adjustment", "Scope adjusts as the program matures."),
        ],
        "fr": [
            ("cadence", "Cadence mensuelle fixe", "L'engagement tourne à cadence mensuelle fixe — sessions de stratégie et cycles de rapport."),
            ("escalation", "Escalade à la demande", "L'escalade à la demande couvre incidents et décisions entre cycles."),
            ("adjust", "Ajustement du périmètre", "Le périmètre s'ajuste à mesure que le programme mûrit."),
        ],
    },
    "security-awareness-training": {
        "en": [
            ("refresh", "Scenario refresh", "Programs run on a quarterly cycle: scenario refresh first."),
            ("waves", "Simulation waves", "Simulation waves run against the cohorts."),
            ("followup", "Targeted follow-up", "Targeted follow-up addresses weak areas."),
            ("trends", "Cohort trends", "Reporting tracks cohort trends."),
        ],
        "fr": [
            ("refresh", "Rafraîchissement des scénarios", "Les programmes tournent en cycle trimestriel : rafraîchissement des scénarios d'abord."),
            ("waves", "Vagues de simulation", "Les vagues de simulation s'exécutent contre les cohortes."),
            ("followup", "Suivi ciblé", "Le suivi ciblé traite les zones faibles."),
            ("trends", "Tendances de cohortes", "Le reporting suit les tendances de cohortes."),
        ],
    },
    "pqc-readiness": {
        "en": [
            ("workshop", "Scoping workshop", "The review opens with a scoping workshop."),
            ("inventory", "Inventory collection & validation", "Inventory is collected and validated with system owners."),
            ("ranking", "Exposure ranking", "Exposures are ranked against the NIST IR 8547 schedule."),
            ("report", "Written report & walkthrough", "A written report and walkthrough close with your security leadership."),
        ],
        "fr": [
            ("workshop", "Atelier de cadrage", "La revue s'ouvre par un atelier de cadrage."),
            ("inventory", "Collecte et validation d'inventaire", "L'inventaire se collecte et se valide avec les propriétaires de systèmes."),
            ("ranking", "Classement des expositions", "Les expositions se classent contre le calendrier NIST IR 8547."),
            ("report", "Rapport écrit et walkthrough", "Un rapport écrit et un walkthrough clôturent avec votre direction sécurité."),
        ],
    },
}


# ---------------------------------------------------------------------------
# 4. INDUSTRY_CTRL_MAP — quelle priorité documentée garde chaque étape.
#    Mappings éditoriaux : chaque étape de la chaîne cite UNE priorité
#    RÉELLE du secteur (titre exact du module de données). Les priorités
#    non mappées restent servies par la matrice des contrôles en dessous.
#    5 étapes : entry / foothold / lateral / crypto / impact.
# ---------------------------------------------------------------------------
INDUSTRY_CTRL_MAP = {
    # chaque étape de la chaîne cite, par INDEX (les priorités EN/FR sont
    # isomorphes — même liste, deux langues), la priorité documentée qui
    # la garde. Index dans le tableau priorities du secteur (0-5).
    "financial-services": {"entry": 0, "foothold": 4, "lateral": 2, "crypto": 3, "impact": 1},
    "healthcare": {"entry": 3, "foothold": 4, "lateral": 1, "crypto": 5, "impact": 0},
    "public-sector": {"entry": 2, "foothold": 0, "lateral": 5, "crypto": 4, "impact": 1},
    "retail-ecommerce": {"entry": 1, "foothold": 4, "lateral": 5, "crypto": 2, "impact": 0},
    "manufacturing": {"entry": 1, "foothold": 4, "lateral": 0, "crypto": 2, "impact": 3},
    "energy-utilities": {"entry": 1, "foothold": 0, "lateral": 4, "crypto": 3, "impact": 2},
    "education": {"entry": 0, "foothold": 1, "lateral": 5, "crypto": 2, "impact": 3},
    "transportation-logistics": {"entry": 1, "foothold": 3, "lateral": 5, "crypto": 4, "impact": 2},
    "small-medium-business": {"entry": 2, "foothold": 3, "lateral": 0, "crypto": 5, "impact": 4},
}
