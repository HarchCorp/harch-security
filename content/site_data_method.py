# -*- coding: utf-8 -*-
"""Harch Security — chantier 24 (Axe 2) : page /method.

Méthodologie d'intervention documentée : les cinq phases d'un engagement,
les livrables concrets par famille de prestation, les règles d'autorisation
et de confidentialité. Aucune référence client, aucun chiffre non mesuré :
la crédibilité vient de la précision du processus, pas de preuves inventées.
"""

# Les 5 phases d'un engagement — ce qui se passe, dans quel ordre, et ce qui
# est produit à chaque étape. Sérieux opérationnel : rien n'est implicite.
PHASES = [
 ("scope",
  ("Scoping", "Cadrage"),
  ("Environment, priorities and constraints are established in a working session — estate inventory, existing controls, compliance obligations, risk appetite. The output is a written scope: what is in, what is out, what success looks like.",
   "L'environnement, les priorités et les contraintes sont établis en session de travail — inventaire du parc, contrôles existants, obligations de conformité, appétence au risque. Le résultat est un périmètre écrit : ce qui est inclus, ce qui est exclu, à quoi ressemble le succès."),
  ("Written scope document", "Document de périmètre écrit")),
 ("plan",
  ("Sequencing", "Séquençage"),
  ("Controls are ranked by risk reduced per unit of effort, not by catalog order or vendor preference. Dependencies are mapped: what must exist before what. The output is a sequenced plan with owners and dates.",
   "Les contrôles sont classés par risque réduit par unité d'effort, pas par ordre de catalogue ni par préférence d'éditeur. Les dépendances sont cartographiées : ce qui doit exister avant quoi. Le résultat est un plan séquencé avec responsables et dates."),
  ("Sequenced plan with owners and dates", "Plan séquencé avec responsables et dates")),
 ("deliver",
  ("Delivery", "Réalisation"),
  ("Work is executed against the written scope. Every intervention on your estate happens under the authorization rules agreed in phase 1 — see the engagement rules below. Progress is reported on the agreed cadence, with blockers surfaced early.",
   "Le travail est exécuté selon le périmètre écrit. Chaque intervention sur votre parc suit les règles d'autorisation convenues en phase 1 — voir les règles d'engagement ci-dessous. La progression est rapportée à la cadence convenue, les blocages remontés tôt."),
  ("Progress reports on the agreed cadence", "Rapports de progression à la cadence convenue")),
 ("evidence",
  ("Evidence", "Preuve"),
  ("Each delivered control is evidenced: coverage maps, configuration exports, test results, response-time measurements. Evidence is what makes a program defensible to auditors, insurers and management — assertions are not.",
   "Chaque contrôle livré est prouvé : cartes de couverture, exports de configuration, résultats de tests, mesures de temps de réponse. La preuve est ce qui rend un programme défendable devant auditeurs, assureurs et direction — pas les affirmations."),
  ("Evidence pack per deliverable", "Dossier de preuve par livrable")),
 ("improve",
  ("Improvement loop", "Boucle d'amélioration"),
  ("Findings from operations feed the next sequencing round: detection gaps become content, incidents become control changes, audit findings become priorities. The program gets measurably better each quarter instead of accumulating complexity.",
   "Les constats de l'exploitation nourrissent le prochain tour de séquençage : les lacunes de détection deviennent du contenu, les incidents des changements de contrôle, les constats d'audit des priorités. Le programme s'améliore mesurablement chaque trimestre au lieu d'empiler de la complexité."),
  ("Quarterly review with next sequencing round", "Revue trimestrielle avec prochain tour de séquençage")),
]

# Livrables concrets par famille de prestation — ce que le client reçoit,
# format et granularité. C'est la réponse à « que paye-t-on, exactement ? ».
DELIVERABLES = [
 ("assessment",
  ("Assessments & audits", "Évaluations et audits"),
  [("Findings register", "Registre de constats"),
   ("Each finding: severity, affected assets, evidence, remediation path and effort estimate.", "Chaque constat : sévérité, actifs concernés, preuve, chemin de remédiation et estimation d'effort."),
   ("Risk-ranked register in writing, reviewable line by line.", "Registre classé par risque, par écrit, revuable ligne par ligne.")],
  [("Executive summary", "Synthèse direction"),
   ("What matters, in the language of the business — exposure, priority, budget direction.", "Ce qui compte, dans la langue du métier — exposition, priorité, direction budgétaire."),
   ("2–4 pages, no jargon walls.", "2 à 4 pages, sans mur de jargon.")],
  [("Technical annex", "Annexe technique"),
   ("Full detail for the teams who will execute: configs, payloads, reproductions.", "Détail complet pour les équipes qui exécuteront : configurations, charges, reproductions."),
   ("Complete, versioned, reusable in your tooling.", "Complète, versionnée, réutilisable dans vos outillages.")]),
 ("pentest",
  ("Penetration testing", "Tests d'intrusion"),
  [("Attack narrative", "Narratif d'attaque"),
   ("The path an attacker would actually take, step by step, with evidence at each hop.", "Le chemin qu'un attaquant prendrait réellement, pas à pas, avec preuve à chaque étape."),
   ("Reproducible chain, not a list of scan output.", "Chaîne reproductible, pas une liste de sorties de scan.")],
  [("Remediation playbook", "Playbook de remédiation"),
   ("For each exploited weakness: fix, verification test, residual risk.", "Pour chaque faiblesse exploitée : correctif, test de vérification, risque résiduel."),
   ("Ordered by attacker value, not CVSS alone.", "Ordonné par valeur pour l'attaquant, pas par CVSS seul.")],
  [("Retest clause", "Clause de re-test"),
   ("Fixes are retested within the engagement window — a finding closed is a finding verified.", "Les correctifs sont re-testés dans la fenêtre d'engagement — un constat fermé est un constat vérifié."),
   ("Included in scope, not a change order.", "Inclus dans le périmètre, pas en avenant.")]),
 ("managed",
  ("Managed services (MDR, monitoring)", "Services gérés (MDR, supervision)"),
  [("Operating charter", "Charte d'exploitation"),
   ("What we monitor, what we do without asking, what needs your approval, escalation paths, response targets.", "Ce que nous supervisons, ce que nous faisons sans demander, ce qui requiert votre approbation, chemins d'escalade, objectifs de réponse."),
   ("Signed before the first alert is handled.", "Signée avant la première alerte traitée.")],
  [("Monthly operations report", "Rapport d'exploitation mensuel"),
   ("Alerts triaged, incidents contained, response times measured, detection gaps found.", "Alertes triées, incidents endigués, temps de réponse mesurés, lacunes de détection trouvées."),
   ("Measured figures, not activity theater.", "Chiffres mesurés, pas de théâtre d'activité.")],
  [("Quarterly detection review", "Revue de détection trimestrielle"),
   ("Content added, tuned, retired; coverage against your actual telemetry.", "Contenu ajouté, ajusté, retiré ; couverture face à votre télémétrie réelle."),
   ("Coverage map maintained, not asserted.", "Carte de couverture maintenue, pas affirmée.")]),
 ("incident",
  ("Incident response", "Réponse aux incidents"),
  [("Engagement report", "Rapport d'engagement"),
   ("Timestamped facts, actions taken, decisions and their owners, next steps.", "Faits horodatés, actions menées, décisions et leurs responsables, prochaines étapes."),
   ("In writing within one business day of stabilization.", "Par écrit sous un jour ouvré après stabilisation.")],
  [("Post-incident review", "Revue post-incident"),
   ("Root cause, timeline, what worked, what did not, control changes ordered.", "Cause racine, chronologie, ce qui a marché, ce qui n'a pas marché, changements de contrôle ordonnés."),
   ("Feeds the improvement loop — the incident becomes program input.", "Nourrit la boucle d'amélioration — l'incident devient entrée du programme.")],
  [("Evidence preservation log", "Journal de conservation des preuves"),
   ("Chain of custody for artifacts, hashes, access records.", "Chaîne de conservation pour artefacts, hachés, journaux d'accès."),
   ("Usable in legal and regulatory proceedings.", "Utilisable en procédure légale et réglementaire.")]),
]

# Règles d'autorisation — ce qui peut être fait, par qui, avec quelle
# validation. Le cadre qui rassure une direction sur un prestataire sécurité.
AUTH_RULES = [
 ("read-only",
  ("Read-only by default", "Lecture seule par défaut"),
  ("Discovery and assessment activities operate in observation mode: queries, exports and passive collection. Nothing is modified on your estate without an explicit change window.",
   "Les activités de découverte et d'évaluation opèrent en mode observation : requêtes, exports et collecte passive. Rien n'est modifié sur votre parc sans fenêtre de changement explicite.")),
 ("windows",
  ("Change windows, named humans", "Fenêtres de changement, humains nommés"),
  ("Any action that modifies state — isolation, blocking, disabling — runs in a change window you approve, executed by a named engineer, logged with before/after evidence.",
   "Toute action modifiant l'état — isolation, blocage, désactivation — s'exécute dans une fenêtre de changement que vous approuvez, par un ingénieur nommé, tracée avec preuves avant/après.")),
 ("escalation",
  ("Two-person rule for destructive actions", "Règle à deux pour les actions destructrices"),
  ("Actions that destroy or render unrecoverable (wipe, revoke all sessions) require a second senior approval on record — from our side and, where possible, yours.",
   "Les actions qui détruisent ou rendent irrécupérable (effacement, révocation de toutes les sessions) exigent une seconde approbation senior tracée — de notre côté et, quand c'est possible, du vôtre.")),
 ("break-glass",
  ("Live incidents: act, then document", "Incidents en cours : agir, puis documenter"),
  ("When containment cannot wait, pre-agreed containment actions execute immediately under the operating charter, and every action is documented within the hour.",
   "Quand l'endiguement ne peut attendre, les actions d'endiguement pré-agréées s'exécutent immédiatement sous la charte d'exploitation, et chaque action est documentée sous l'heure.")),
]

# Confidentialité — ce que nous voyons, ce que nous gardons, ce que nous
# détruisons. Sans stockage superflu, sans réutilisation.
CONFIDENTIALITY = [
 ("data",
  ("What we see", "Ce que nous voyons"),
  ("Engagements require access to telemetry, configurations and, during incidents, potentially sensitive artifacts. Access is scoped to the engagement, granted per named engineer, and revoked at closure.",
   "Les engagements requièrent l'accès à la télémétrie, aux configurations et, pendant les incidents, à des artefacts potentiellement sensibles. L'accès est limité à l'engagement, accordé par ingénieur nommé, et révoqué à la clôture.")),
 ("retention",
  ("What we keep — and destroy", "Ce que nous gardons — et détruisons"),
  ("Deliverables are yours. Working data (telemetry copies, scan output, evidence) is destroyed at engagement closure unless you request otherwise in writing; destruction is confirmed in the closure report.",
   "Les livrables sont à vous. Les données de travail (copies de télémétrie, sorties de scan, preuves) sont détruites à la clôture de l'engagement sauf demande écrite contraire ; la destruction est confirmée dans le rapport de clôture.")),
 ("nondisclosure",
  ("Mutual NDA as the default", "NDA mutuel par défaut"),
  ("We sign a mutual NDA before any environment access, at our initiative. Engagement references are only ever published with your explicit written consent — and today we publish none.",
   "Nous signons un NDA mutuel avant tout accès à l'environnement, à notre initiative. Les références d'engagement ne sont publiées qu'avec votre consentement écrit explicite — et aujourd'hui nous n'en publions aucune.")),
 ("contact-data",
  ("Your contact data", "Vos données de contact"),
  ("Messages sent to us carry your name, e-mail and context. The contact form submits straight to our server — no trackers, no third parties, no device fingerprint; requests are kept only to reply and deleted on request.",
   "Les messages que vous nous adressez portent votre nom, votre e-mail et votre contexte. Le formulaire de contact part directement vers notre serveur — ni traceurs, ni tiers, ni empreinte d'appareil ; les demandes sont conservées uniquement pour répondre et supprimées sur demande.")),
]
