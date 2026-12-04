# -*- coding: utf-8 -*-
"""Harch Security — partners, company, get-started and home content."""

PARTNERS = [
 dict(slug="mssp",
   en=dict(title="Managed Security Service Providers",
     claim="Deliver security outcomes for your clients on the Harch stack.",
     intro="MSSPs operate security programs for organizations that will never build a SOC themselves. The partner program gives service providers the content, delivery models and support structure to do that at scale on Harch capabilities.",
     points=[
       ("Delivery-ready content", "Service descriptions, onboarding templates and delivery models adapted to SMB and mid-market realities."),
       ("Multi-tenant operating model", "Operate client environments with clean separation and consistent quality."),
       ("Technical enablement", "Product depth for delivery teams, from deployment architecture to incident workflows."),
       ("Partner-first economics", "Program terms designed for recurring service revenue rather than one-time resale."),
     ]),
   fr=dict(title="Fournisseurs de services de sécurité gérés",
     claim="Délivrez des résultats de sécurité pour vos clients sur la pile Harch.",
     intro="Les MSSP opèrent des programmes de sécurité pour des organisations qui ne construiront jamais leur propre SOC. Le programme partenaires donne aux prestataires les contenus, modèles de delivery et structures d'appui pour le faire à l'échelle sur les capacités Harch.",
     points=[
       ("Contenus prêts à la delivery", "Descriptions de services, gabarits d'embarquement et modèles de delivery adaptés aux réalités PME et intermédiaires."),
       ("Modèle d'exploitation multi-tenant", "Opérer des environnements clients avec séparation nette et qualité constante."),
       ("Enablement technique", "La profondeur produit pour les équipes de delivery, de l'architecture de déploiement aux flux d'incident."),
       ("Économie partenaires-d'abord", "Des conditions de programme pensées pour le revenu récurrent de service plutôt que la revente ponctuelle."),
     ])),
 dict(slug="technology-alliances",
   en=dict(title="Technology Alliances",
     claim="Make the ecosystem work as one control fabric.",
     intro="Security outcomes come from controls working together. The technology alliance program integrates third-party platforms with Harch capabilities — shared telemetry, coordinated response and validated interoperability.",
     points=[
       ("Validated integrations", "Jointly tested workflows documented for mutual customers."),
       ("Shared telemetry patterns", "Standard formats and API patterns so correlation works across vendors."),
       ("Joint roadmap input", "Alliance partners shape integration priorities on a defined cadence."),
       ("Co-delivered reference architectures", "Deployment patterns that assume both products from day one."),
     ]),
   fr=dict(title="Alliances technologiques",
     claim="Faire travailler l'écosystème comme un seul tissu de contrôle.",
     intro="Les résultats de sécurité viennent de contrôles qui travaillent ensemble. Le programme d'alliances technologiques intègre des plateformes tierces aux capacités Harch — télémétrie partagée, réponse coordonnée et interopérabilité validée.",
     points=[
       ("Intégrations validées", "Des flux testés en commun, documentés pour les clients mutuels."),
       ("Motifs de télémétrie partagée", "Formats et motifs d'API standards pour que la corrélation fonctionne entre éditeurs."),
       ("Contribution feuille de route conjointe", "Les partenaires d'alliance orientent les priorités d'intégration à cadence définie."),
       ("Architectures de référence co-délivrées", "Des motifs de déploiement qui supposent les deux produits dès le premier jour."),
     ])),
 dict(slug="resellers-distributors",
   en=dict(title="Resellers & Distributors",
     claim="Bring enterprise security capability to your market.",
     intro="Resellers and distributors extend availability of Harch capability through regional channels — with deal registration, enablement paths and margin structures built for security specialization.",
     points=[
       ("Deal registration", "Protected pricing on registered opportunities."),
       ("Security specialization track", "Enablement path that builds genuine security practice, not box-moving."),
       ("Regional market support", "Materials and terms adapted to local market realities."),
       ("Renewal transparency", "Predictable recurring terms for both you and the client."),
     ]),
   fr=dict(title="Revendeurs et distributeurs",
     claim="Apporter la capacité de sécurité d'entreprise sur votre marché.",
     intro="Revendeurs et distributeurs étendent la disponibilité de la capacité Harch par les canaux régionaux — avec enregistrement d'affaires, parcours d'enablement et structures de marge pensés pour la spécialisation sécurité.",
     points=[
       ("Enregistrement d'affaires", "Des prix protégés sur les opportunités déclarées."),
       ("Parcours de spécialisation sécurité", "Un chemin d'enablement qui bâtit une vraie pratique sécurité, pas du déplacement de boîtes."),
       ("Appui marché régional", "Matériels et conditions adaptés aux réalités locales."),
       ("Transparence des renouvellements", "Des conditions récurrentes prévisibles, pour vous comme pour le client."),
     ])),
]

COMPANY = {
 "about": dict(
   en=dict(title="About Harch Security",
     intro="Harch Security builds enterprise security capability across network, cloud, endpoint, identity and AI — and the professional services that operate it.",
     body=[
       ("What we do", "We assemble market-proven security disciplines into coherent programs: architecture and product capability across the seven domains, professional services that test and operate them, and bilingual delivery (English and French) for international organizations."),
       ("How we work", "Security programs succeed when they are specific. We start from the organization's actual exposures — sector, estate, maturity — and sequence controls by risk reduced per unit of effort, not by product catalog."),
       ("Language and reach", "Our documentation, site and services are fully bilingual, so international teams run the same program in English or French."),
     ],
     values=[
       ("Specificity over generality", "Recommendations tied to the client's actual estate, not industry averages."),
       ("Evidence over assertion", "Programs measured: coverage mapped, response time known, improvement tracked."),
       ("Architecture over accumulation", "Controls chosen for how they work together, not how they demo apart."),
       ("Bilingual by design", "English and French treated as first-class operating languages."),
     ]),
   fr=dict(title="À propos de Harch Security",
     intro="Harch Security bâtit la capacité de sécurité d'entreprise sur réseau, cloud, terminaux, identités et IA — et les services professionnels qui l'opèrent.",
     body=[
       ("Ce que nous faisons", "Nous assemblons des disciplines de sécurité éprouvées par le marché en programmes cohérents : architecture et capacité produit sur les sept domaines, services professionnels qui les testent et les opèrent, et delivery bilingue (anglais et français) pour les organisations internationales."),
       ("Notre méthode", "Un programme de sécurité réussit quand il est spécifique. Nous partons des expositions réelles de l'organisation — secteur, parc, maturité — et séquençons les contrôles par risque réduit par unité d'effort, pas par catalogue de produits."),
       ("Langue et portée", "Notre documentation, notre site et nos services sont entièrement bilingues : les équipes internationales conduisent le même programme en anglais comme en français."),
     ],
     values=[
       ("Le spécifique plutôt que le générique", "Des recommandations liées au parc réel du client, pas aux moyennes du secteur."),
       ("La preuve plutôt que l'affirmation", "Des programmes mesurés : couverture cartographiée, délai de réponse connu, progression suivie."),
       ("L'architecture plutôt que l'accumulation", "Des contrôles choisis pour leur coopération, pas pour leur démo isolée."),
       ("Bilingue par conception", "Anglais et français traités en langues d'exploitation de première classe."),
     ])),
 "careers": dict(
   en=dict(title="Careers",
     intro="We hire for judgment: security work rewards people who reason from evidence, write precisely and keep learning as the adversary does.",
     points=[
       ("What we look for", "Analysts and engineers who can explain their reasoning, change their mind on evidence, and document what they did."),
       ("How we work", "Small, senior teams; bilingual working environment; written-first culture with decisions documented."),
       ("Disciplines", "Detection engineering, incident response, cloud and identity security, security architecture."),
     ],
     apply="Introduce yourself by email with the work you are proudest of — not a keyword list. We read everything ourselves."),
   fr=dict(title="Carrières",
     intro="Nous recrutons le jugement : le travail de sécurité récompense celles et ceux qui raisonnent à partir de preuves, écrivent avec précision et continuent d'apprendre comme le fait l'adversaire.",
     points=[
       ("Ce que nous cherchons", "Des analystes et ingénieurs capables d'expliquer leur raisonnement, de changer d'avis sur preuve, et de documenter ce qu'ils ont fait."),
       ("Notre façon de travailler", "Petites équipes senior ; environnement bilingue ; culture écrite-d'abord avec décisions documentées."),
       ("Disciplines", "Ingénierie de détection, réponse aux incidents, sécurité cloud et identités, architecture de sécurité."),
     ],
     apply="Présentez-vous par email avec le travail dont vous êtes le plus fier — pas une liste de mots-clés. Nous lisons tout nous-mêmes.")),
 "newsroom": dict(
   en=dict(title="Newsroom",
     intro="Company announcements, publications and program updates are published here.",
     points=[
       ("Announcements", "Official announcements land here first — published only once verified, never speculated."),
       ("Publications", "Technical and program material — glossary expansions, architecture notes — appear in Resources."),
       ("Press contact", "For press inquiries, write to us and we will respond within one business day."),
     ]),
   fr=dict(title="Salle de presse",
     intro="Les annonces de l'entreprise, publications et mises à jour de programme sont publiées ici.",
     points=[
       ("Annonces", "Les annonces officielles arrivent ici en premier — publiées seulement une fois vérifiées, jamais spéculées."),
       ("Publications", "Le matériel technique et de programme — extensions du glossaire, notes d'architecture — paraît dans Ressources."),
       ("Contact presse", "Pour toute demande presse, écrivez-nous : réponse en un jour ouvré."),
     ])),
 "contact": dict(
   en=dict(title="Contact",
     intro="Tell us about your environment and priorities — or page us if something is already happening.",
     modes=[
       ("General and commercial — contact@harchsecurity.tech", "Programs, capabilities, partnerships: describe your context and we will route it to the right people."),
       ("Security incident — contact@harchsecurity.tech, INCIDENT in the subject", "If an incident is in progress, mark it clearly in the subject — incident mail is triaged first."),
     ],
     form_note="Email us at the address below. For incidents, put 'INCIDENT' in the subject line so it reaches the response queue first."),
   fr=dict(title="Contact",
     intro="Décrivez-nous votre environnement et vos priorités — ou appelez-nous si quelque chose est déjà en train d'arriver.",
     modes=[
       ("Général et commercial — contact@harchsecurity.tech", "Programmes, capacités, partenariats : décrivez votre contexte, nous l'aiguillerons aux bonnes personnes."),
       ("Incident de sécurité — contact@harchsecurity.tech, INCIDENT en objet", "Si un incident est en cours, signalez-le clairement dans l'objet — le courrier incident est trié en premier."),
     ],
     form_note="Écrivez-nous à l'adresse ci-dessous. Pour les incidents, mettez « INCIDENT » en objet pour rejoindre la file de réponse en priorité.")),
}

LEGAL = {
 "privacy": dict(
   en=dict(title="Privacy Policy",
     sections=[
       ("Data we collect", "When you use the contact form, the information you type (name, work email, company, sector, team size, timeline, and your message) is submitted to our server so we can respond; when you email us instead, the same information arrives by that channel. The free TLS scan sends the hostname you enter to our scan function; scan results are not stored."),
       ("Purpose and retention", "Contact information is used only for the purpose of the exchange that prompted it. We do not sell, rent or share personal data with third parties for their own marketing."),
       ("Your rights", "Depending on your jurisdiction, you may request access to, correction of, or deletion of personal data we hold about you, by writing to the contact address of this site."),
       ("Cookies", "This site uses no tracking cookies and embeds no third-party analytics or advertising scripts."),
     ]),
   fr=dict(title="Politique de confidentialité",
     sections=[
       ("Données collectées", "Quand vous utilisez le formulaire de contact, les informations saisies (nom, e-mail professionnel, entreprise, secteur, taille d'équipe, échéance et message) sont transmises à notre serveur pour nous permettre de répondre ; par email, les mêmes informations arrivent par ce canal. Le scan TLS gratuit envoie le nom d'hôte saisi à notre fonction de scan ; les résultats ne sont pas conservés."),
       ("Finalité et conservation", "Les coordonnées servent uniquement à l'échange qui les a motivées. Nous ne vendons, louons ni partageons de données personnelles avec des tiers pour leur propre marketing."),
       ("Vos droits", "Selon votre juridiction, vous pouvez demander l'accès, la rectification ou l'effacement des données personnelles que nous détenons sur vous, en écrivant à l'adresse de contact du site."),
       ("Cookies", "Ce site n'utilise aucun cookie de suivi et n'embarque aucun script tiers d'analytique ou de publicité."),
     ])),
 "responsible-disclosure": dict(
   en=dict(title="Responsible Disclosure Policy",
     sections=[
       ("Scope", "This policy applies to harchsecurity.tech and its public endpoints (the website, the free TLS scanner and its documented API surfaces). It does not extend to third-party infrastructure we do not operate."),
       ("How to report", "Use the contact form (subject: Other) or the email address in our security.txt file. Describe the finding, reproduction steps and impact. The free scanner is a read-only classifier of published properties; attempts to make it probe, stress or break cryptographic mechanisms are out of scope by design and by charter."),
       ("Our commitments", "We acknowledge reports within 5 business days. We do not pursue legal action against good-faith researchers who avoid privacy violations, service degradation and data exfiltration, and who give us a reasonable window before public disclosure."),
       ("Safe harbor", "If a finding involves a third-party service we operate on (for example our hosting platform), we relay it to the operator and coordinate the public timeline with them."),
     ]),
   fr=dict(title="Politique de divulgation responsable",
     sections=[
       ("Périmètre", "Cette politique s'applique à harchsecurity.tech et à ses points de terminaison publics (le site, le scanneur TLS gratuit et ses surfaces d'API documentées). Elle ne s'étend pas aux infrastructures tierces que nous n'exploitons pas."),
       ("Comment signaler", "Utilisez le formulaire de contact (sujet : Autre) ou l'adresse e-mail de notre fichier security.txt. Décrivez la constatation, les étapes de reproduction et l'impact. Le scanneur gratuit est un classificateur en lecture seule de propriétés publiées ; les tentatives de lui faire sonder, éprouver ou casser des mécanismes cryptographiques sont hors périmètre par conception et par charte."),
       ("Nos engagements", "Nous accusons réception sous 5 jours ouvrés. Nous n'engageons pas d'action juridique contre les chercheurs de bonne foi qui évitent les violations de vie privée, la dégradation du service et l'exfiltration de données, et qui nous laissent un délai raisonnable avant divulgation publique."),
       ("Terrain neutre", "Si une constatation implique un service tiers que nous utilisons (par exemple notre plateforme d'hébergement), nous la transmettons à l'opérateur et coordonnons le calendrier public avec lui."),
     ])),
 "terms": dict(
   en=dict(title="Terms of Use",
     sections=[
       ("Content", "The content of this site is provided for general information about security disciplines and programs. It does not constitute professional advice for your specific environment."),
       ("Use", "You may quote brief excerpts with attribution. Reproducing substantial parts of the site, or presenting it as your own, is not permitted."),
       ("Trademarks", "Product names referenced belong to their respective owners, used descriptively. Third-party marks remain the property of their owners."),
       ("Liability", "The site is provided as-is, without warranty. Usage of its content for operational decisions is your responsibility and should be validated against your own environment."),
     ]),
   fr=dict(title="Conditions d'utilisation",
     sections=[
       ("Contenu", "Le contenu de ce site est fourni à titre d'information générale sur les disciplines et programmes de sécurité. Il ne constitue pas un conseil professionnel pour votre environnement spécifique."),
       ("Usage", "Vous pouvez citer de brefs extraits avec attribution. La reproduction de parties substantielles du site, ou sa présentation comme œuvre propre, n'est pas permise."),
       ("Marques", "Les noms de produits cités appartiennent à leurs propriétaires respectifs et sont employés à titre descriptif. Les marques tierces restent la propriété de leurs détenteurs."),
       ("Responsabilité", "Le site est fourni en l'état, sans garantie. L'usage de son contenu pour des décisions opérationnelles relève de votre responsabilité et doit être validé contre votre propre environnement."),
     ])),
}

GET_STARTED = dict(
  en=dict(title="Get started",
    claim="Experience the program before committing — on your terms.",
    intro="Three ways to move: see the capability, scope your program, or page the response team. Choose the one that matches where you are.",
    cards=[
      ("Request a demo", "A structured walkthrough of the capabilities that matter to your environment, not a generic tour.", "demo"),
      ("Scope a program", "Tell us your estate and priorities; we return a sequenced program draft with rationale.", "scope"),
      ("24/7 incident", "Something is already happening? Incident contact is triaged first, at any hour.", "incident"),
    ]),
  fr=dict(title="Démarrer",
    claim="Faites l'expérience du programme avant de vous engager — à vos conditions.",
    intro="Trois façons d'avancer : voir la capacité, cadrer votre programme, ou appeler l'équipe de réponse. Choisissez selon où vous en êtes.",
    cards=[
      ("Demander une démo", "Une visite structurée des capacités utiles à votre environnement, pas une tournée générique.", "demo"),
      ("Cadrer un programme", "Décrivez votre parc et vos priorités ; nous revenons avec un brouillon de programme séquencé et justifié.", "scope"),
      ("Incident 24h/24", "Quelque chose se passe déjà ? Le contact incident est trié en premier, à toute heure.", "incident"),
    ]))

HOME = dict(
  en=dict(
    eyebrow="Enterprise security, end to end",
    h1="Security that spans your entire attack surface",
    sub="Harch Security builds and operates enterprise security programs across network, cloud, endpoint, identity and AI — products, solutions, 24/7 incident response and full English–French delivery.",
    pillars_title="Seven domains, one program",
    pillars_sub="Every domain maps to the controls, services and solutions that run it.",
    domains_intro="Product capability across seven security domains.",
    solutions_intro="Programs for the outcomes organizations actually pursue.",
    services_intro="Professional and managed services that test, operate and respond.",
    glossary_intro="Plain definitions of the terms this industry runs on."),
  fr=dict(
    eyebrow="Sécurité d'entreprise, de bout en bout",
    h1="Une sécurité qui couvre toute votre surface d'attaque",
    sub="Harch Security bâtit et opère des programmes de sécurité d'entreprise sur réseau, cloud, terminaux, identités et IA — produits, solutions, réponse aux incidents 24h/24 et un accompagnement bilingue anglais-français.",
    pillars_title="Sept domaines, un programme",
    pillars_sub="Chaque domaine relie les contrôles, services et solutions qui l'opèrent.",
    domains_intro="La capacité produit sur sept domaines de sécurité.",
    solutions_intro="Des programmes pour les résultats que les organisations poursuivent réellement.",
    services_intro="Les services professionnels et gérés qui testent, opèrent et répondent.",
    glossary_intro="Des définitions claires des termes clés de ce secteur."))
