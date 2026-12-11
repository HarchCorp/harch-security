# -*- coding: utf-8 -*-
"""Harch Security — Chantier 54 (reconstruction) : centre de connaissances
post-quantique.

Rebuild 2026-12-06 (session 11) : le travail original de la session 8-10
(hub + pages, EN/FR) a été détruit par le recyclage du sandbox avant tout
push — les commits locaux non poussés et leurs bundles sont perdus. Cette
reconstruction repart des captures QA survivantes (OCR des pages finales
rendues, /home/z/my-project/download/qa-screens/chantier54*) et des sources
publiques ; chaque affirmation factuelle reste sourcée par le registre
publié. Aucune page n'est publiée sans contenu réel.

Conventions :
- eyebrow fixe « POST-QUANTUM KNOWLEDGE » / « SAVOIR POST-QUANTIQUE »
- bloc d'honnêteté « Built on the published record » sous le hero
- sections numérotées 01-0n, cartes pour les pages voisines, sources liées.
"""

# ---------------------------------------------------------------------------
# Blocs partagés par locale
# ---------------------------------------------------------------------------
PQC_SHARED = {
    "en": dict(
        eyebrow="Post-quantum knowledge",
        sourcing_k="Built on the published record.",
        sourcing=("Every claim on this page cites a published standard, advisory or vendor "
                  "roadmap — the sources are linked below. Harch holds no inside knowledge "
                  "of undisclosed research, and claims none."),
        next_t="What to do next",
        next_s="The three working entry points on this site — all live, all verifiable.",
        next_cards=[
            ("/pqc-scan", "Scan a TLS endpoint",
             "Free, one handshake, certificate and transport layers judged against NIST IR 8547."),
            ("/pqc-assessment", "PQC exposure assessment",
             "Published fixed fees, defined scope: discovery, scoring, dependency mapping, prioritized plan."),
            ("/contact", "Talk to us",
             "Describe your estate and priorities — we answer with scope and sequencing, not a pitch."),
        ],
        continue_t="Continue through the knowledge center",
        continue_s="The neighboring pages in this cluster and the hub.",
        sources_t="Sources",
        sources_s="The published record behind this page.",
        also_t="Also on this site",
        faq_h="Frequently asked questions",
        scan_cta="Scan a TLS endpoint — free",
        scan_cta_2="PQC assessment — published fees",
    ),
    "fr": dict(
        eyebrow="Savoir post-quantique",
        sourcing_k="Construit sur le registre publié.",
        sourcing=("Chaque affirmation de cette page cite une norme, un avis ou une feuille de "
                  "route publiés — les sources sont liées ci-dessous. Harch ne détient aucune "
                  "connaissance interne d'un résultat de recherche non divulgué, et n'en "
                  "revendique aucune."),
        next_t="Que faire maintenant",
        next_s="Les trois points d'entrée opérationnels de ce site — tous réels, tous vérifiables.",
        next_cards=[
            ("/pqc-scan", "Scanner un point de terminaison TLS",
             "Gratuit, une poignée de main, couches certificat et transport jugées contre NIST IR 8547."),
            ("/pqc-assessment", "Évaluation d'exposition PQC",
             "Tarifs publiés, périmètre défini : découverte, scoring, cartographie des dépendances, plan priorisé."),
            ("/contact", "Nous parler",
             "Décrivez votre parc et vos priorités — nous répondons avec un périmètre et un séquençage, pas un argumentaire."),
        ],
        continue_t="Continuer dans le centre de connaissances",
        continue_s="Les pages voisines de ce groupe et le hub.",
        sources_t="Sources",
        sources_s="Le registre publié derrière cette page.",
        also_t="Aussi sur ce site",
        faq_h="Questions fréquentes",
        scan_cta="Scanner un point de terminaison TLS — gratuit",
        scan_cta_2="Évaluation PQC — tarifs publiés",
    ),
}

# ---------------------------------------------------------------------------
# Hub — « Post-quantum readiness »
# ---------------------------------------------------------------------------
PQC_HUB = {
    "en": dict(
        eyebrow="Knowledge center",
        title="Post-quantum readiness",
        claim=("The engineering reference for the cryptographic transition: what is "
               "standardized, what is deployed, what is scheduled — and what your "
               "organization should actually do about it."),
        what_t="An engineering reference, built on published sources",
        what_p=("Every date, algorithm name and deadline cited here comes from a published "
                 "standard, advisory or vendor roadmap — each knowledge page links its "
                 "sources. Harch holds no inside knowledge of any undisclosed research "
                 "finding, and nothing here claims one."),
        why_t="Why this subject became urgent in December 2026",
        why_p1=("On December 2, 2026, the U.S. National Security Agency, CISA and the Office "
                "of the National Cyber Director told organizations to accelerate the move to "
                "NIST's post-quantum cryptography standards, citing rapid advances in AI "
                "alongside the existing quantum-computing concern. Eight major technology "
                "companies — Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, "
                "OpenAI and Oracle — published a joint statement supporting that guidance "
                "the same day."),
        why_p2=("On December 5, OpenAI and Anthropic disclosed more precisely what had "
                "happened: researchers at both companies, while testing unreleased AI "
                "models, separately found weaknesses in some of the cryptography "
                "protecting the internet. The weaknesses are in the underlying mathematics, "
                "have always existed, do not affect NIST's post-quantum standards, and are "
                "not an immediate threat to the public. The UK's NCSC echoed the call the "
                "same week. The practical conclusion regulators drew is not panic — it is "
                "that migration work that was planned for years from now should start now."),
        why_p3=("This center exists because the gap between planning and doing is the actual "
                "risk: DigiCert's 2026 Quantum Readiness Outlook found 87% of organizations "
                "planning or testing post-quantum cryptography, but only 7% deploying it "
                "across most of their certificates. The material below is organized to close "
                "that gap — concepts first, then practice, then the enterprise context."),
        found_t="Foundations — the concepts, precisely",
        found_s=("What the standards are, what a quantum computer actually does to RSA and "
                 "ECC, what the December 2026 AI cryptanalysis news does and does not mean, "
                 "the algorithms in engineering terms, and the regulatory landscape beyond "
                 "the United States."),
        found_cards=[
            ("standards", "The NIST post-quantum standards, explained",
             "Three finalized algorithms, one transition report, and a procurement suite."),
            ("ai", "AI-assisted cryptanalysis and the quantum threat are not the same thing",
             "What was actually announced in December 2026, in the words of the organizations that announced it."),
            ("algorithms", "Inside the standardized algorithms",
             "ML-KEM, ML-DSA and SLH-DSA are no longer names in a paper — parameters, sizes, and the validation reality."),
            ("regulatory", "Beyond Washington: the post-quantum regulatory landscape",
             "The European Union, Germany, France and the United Kingdom have all published their own dates."),
        ],
        prac_t="Getting ready — the practice",
        prac_s=("How the work is actually sequenced: a migration roadmap grounded in your "
                "data lifetimes, the cloud providers' implementations compared — and a "
                "post-quantum TLS lab you can run yourself this week."),
        prac_cards=[
            ("roadmap", "How to build a realistic post-quantum migration roadmap",
             "A roadmap that survives contact with reality sequences by exposure and data lifetime, budgets for vendor dependencies."),
            ("tutorial", "A post-quantum TLS lab you can run this week",
             "Not a demo of ours — your own: OpenSSL 3.5 made hybrid post-quantum key exchange the default."),
            ("cloud", "Cloud post-quantum implementations, compared",
             "Five vendors, one honest reading: what each has actually shipped at the edge, in managed services and in the trust layer."),
        ],
        ent_t="Enterprise context — who needs what, when",
        ent_s=("The concrete pressure already applied on financial services, energy and "
               "critical infrastructure, and healthcare — the sectors where data "
               "lifetimes make « later » the most expensive answer."),
        ent_cards=[
            ("finserv", "PQC readiness for financial services",
             "The sector with the longest data lifetimes, the densest web of long-lived interconnections, and the regulators who have already written the letters."),
            ("energy", "Energy and critical infrastructure",
             "Substations, pipelines and grid software are engineered for decades — the deadlines land in the middle of those lifecycles."),
            ("healthcare", "Post-quantum readiness in healthcare",
             "Patient data must stay confidential for decades and lives inside systems bought on twenty-year cycles."),
        ],
        cal_t="The published calendar",
        cal_s=("Dated obligations and roadmaps from public sources — the reference list "
               "behind the deadlines cited throughout this center."),
        cal_items=[
            "2024-08 — NIST publishes FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA): the post-quantum standards are final.",
            "2026-06-22 — U.S. Executive Order 14412: federal high-value assets use post-quantum key establishment by end-2030, signatures by end-2031, full migration by 2035.",
            "2026-10-27 — NIST IR 8547 final: quantum-vulnerable algorithms deprecated after 2030, disallowed after 2035.",
            "2026-12-02 — NSA/CISA/ONCD joint call to accelerate migration; eight-company industry statement; UK NCSC highest-priority action by January 1, 2031.",
            "2026-12-03 — NY DFS industry letter: existing asset inventories, risk assessments, third-party pressure.",
            "2026-12-05 — OpenAI and Anthropic joint statement on recent cryptographic research findings — no detail disclosed, findings reported to the U.S. government.",
            "2027 — CNSA 2.0 compliance for new national-security-system acquisitions; Cloudflare targets a fully post-quantum edge.",
            "2029 — Google Cloud's published target for full post-quantum readiness across its platform.",
            "2030-2035 — The binding window: deprecation after 2030, disallowed after 2035 (NIST IR 8547); EU roadmap: high-risk use cases by end-2030, the rest by 2035.",
        ],
        cal_more=("timeline", "The post-quantum calendar: every date that matters, from one page"),
        tool_t="Where Harch tooling meets this subject",
        tool_s=("Honest scope: what runs today, and what it does — no capability is claimed "
                "beyond what is verifiably live."),
        tool_cards=[
            ("/pqc-scan", "Scan a TLS endpoint — free",
             "One handshake, two layers: the certificate's algorithm judged against NIST IR 8547, and whether the transport negotiates a quantum-safe key exchange. Runs live on this site."),
            ("/pqc-assessment", "PQC exposure assessment — published fees",
             "A scoped engagement: cryptographic discovery on the assets you designate, NIST IR 8547 scoring, dependency mapping and a prioritized migration plan. Three fixed-fee tiers."),
            ("/crypto-intelligence", "The cryptographic intelligence branch",
             "The engineering branch behind this center: the discovery engine, the risk-mapping application, the research laboratory and the governance ADRs — all public repositories."),
        ],
        faq_t="Questions this center answers",
        faq=[
            ("Is encryption broken today?",
             "No. No working attack on deployed public-key cryptography has been published, and no regulator claims one. What changed in December 2026 is the urgency of the migration schedule, not the strength of today's algorithms. The full answer lives on the FAQ page."),
            ("Do the AI findings break NIST's new algorithms?",
             "No. OpenAI and Anthropic both state the weaknesses affect the mathematics underlying current cryptography, not the NIST post-quantum standards, which rely on different mathematics."),
            ("Why migrate now then?",
             "Because recorded traffic has no expiry date, and because the part of the transition that takes years — inventory, vendor conversations, re-issuance — cannot be compressed at the end. The dates 2030/2035 are ceilings, not schedules."),
        ],
        faq_more=("faq", "All questions and answers"),
        also_cards=[
            ("glossary:post-quantum-cryptography", "Post-Quantum Cryptography (PQC)",
             "Cryptographic algorithms designed to resist attack by quantum computers, standardized by NIST in FIPS 203."),
            ("glossary:cryptographic-agility", "Cryptographic Agility",
             "The ability to replace a cryptographic mechanism without redesigning the system that uses it."),
            ("glossary:nist-ir-8547", "NIST IR 8547 — Transition to Post-Quantum Cryptography Standards",
             "The NIST internal report, finalized on October 27, 2026, that schedules the transition away from quantum-vulnerable algorithms."),
            ("blog:nist-ir-8547-what-changes", "NIST IR 8547 is final: what the 2030 and 2035 deadlines actually say",
             "The report that ended the debate about when — and it is stricter than the draft."),
            ("blog:cryptographic-inventory-where-rsa-hides", "Cryptographic inventory: where RSA actually hides in a modern enterprise",
             "The first deliverable of the whole transition, mapped to a real estate."),
        ],
    ),
    "fr": dict(
        eyebrow="Centre de connaissances",
        title="Préparation post-quantique",
        claim=("La référence d'ingénierie de la transition cryptographique : ce qui est "
               "normalisé, ce qui est déployé, ce qui est planifié — et ce que votre "
               "organisation doit réellement en faire."),
        what_t="Une référence d'ingénierie, construite sur des sources publiées",
        what_p=("Chaque date, nom d'algorithme et échéance citée ici provient d'une norme, "
                "d'un avis ou d'une feuille de route publiés — chaque page de connaissances "
                "lie ses sources. Harch ne détient aucune connaissance interne d'un résultat "
                "de recherche non divulgué, et rien ici n'en revendique."),
        why_t="Pourquoi le sujet est devenu urgent en décembre 2026",
        why_p1=("Le 2 décembre 2026, la NSA, la CISA et l'Office of the National Cyber "
                "Director américain ont demandé aux organisations d'accélérer la migration "
                "vers les normes post-quantiques du NIST, invoquant les progrès rapides de "
                "l'IA en sus de la menace quantique existante. Huit grands groupes "
                "technologiques — Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, "
                "OpenAI et Oracle — ont publié le même jour une déclaration commune "
                "soutenant cette orientation."),
        why_p2=("Le 5 décembre, OpenAI et Anthropic ont précisé ce qui s'était passé : leurs "
                "chercheurs, en testant des modèles d'IA non publiés, ont séparément trouvé "
                "des faiblesses dans une partie de la cryptographie qui protège l'internet. "
                "Ces faiblesses relèvent des mathématiques sous-jacentes, ont toujours "
                "existé, n'affectent pas les normes post-quantiques du NIST et ne "
                "constituent pas une menace immédiate pour le public. Le NCSC britannique a "
                "relayé l'appel la même semaine. La conclusion pratique des régulateurs "
                "n'est pas la panique — c'est que le travail de migration prévu pour dans "
                "des années doit commencer maintenant."),
        why_p3=("Ce centre existe parce que l'écart entre planifier et faire est le risque "
                "réel : le Quantum Readiness Outlook 2026 de DigiCert mesure 87 % "
                "d'organisations planifiant ou testant la cryptographie post-quantique, "
                "mais 7 % seulement la déployant sur l'essentiel de leurs certificats. Le "
                "matériel ci-dessous est organisé pour fermer cet écart — d'abord les "
                "concepts, puis la pratique, puis le contexte d'entreprise."),
        found_t="Fondations — les concepts, précisément",
        found_s=("Ce que sont les normes, ce que les nouvelles de décembre 2026 sur la "
                 "cryptanalyse par IA signifient — et ne signifient pas —, les algorithmes "
                 "en termes d'ingénierie, et le paysage réglementaire au-delà des "
                 "États-Unis."),
        found_cards=[
            ("standards", "Les normes post-quantiques du NIST, expliquées",
             "Trois algorithmes finalisés, un rapport de transition et une suite d'achat public."),
            ("ai", "La cryptanalyse assistée par IA et la menace quantique ne sont pas la même chose",
             "Ce qui a réellement été annoncé en décembre 2026, dans les mots des organisations qui l'ont annoncé."),
            ("algorithms", "À l'intérieur des algorithmes normalisés",
             "ML-KEM, ML-DSA et SLH-DSA ne sont plus des noms dans un article — paramètres, tailles et réalité de la validation."),
            ("regulatory", "Au-delà de Washington : le paysage réglementaire post-quantique",
             "L'Union européenne, l'Allemagne, la France et le Royaume-Uni ont tous publié leurs propres échéances."),
        ],
        prac_t="Se préparer — la pratique",
        prac_s=("Comment le travail est réellement séquencé : une feuille de route de "
                "migration fondée sur vos durées de vie des données, les implémentations "
                "des fournisseurs cloud comparées — et un laboratoire TLS post-quantique "
                "que vous pouvez exécuter vous-même cette semaine."),
        prac_cards=[
            ("roadmap", "Construire une feuille de route de migration post-quantique réaliste",
             "Une feuille de route qui survit au contact de la réalité séquence par exposition et durée de vie des données, et budgète les dépendances fournisseurs."),
            ("tutorial", "Un laboratoire TLS post-quantique à exécuter cette semaine",
             "Pas une démonstration de notre cru — la vôtre : OpenSSL 3.5 a fait de l'échange de clés hybride post-quantique la valeur par défaut."),
            ("cloud", "Implémentations post-quantiques du cloud, comparées",
             "Cinq fournisseurs, une lecture honnête : ce que chacun a réellement livré à la périphérie, dans les services gérés et dans la couche de confiance."),
        ],
        ent_t="Contexte d'entreprise — qui a besoin de quoi, quand",
        ent_s=("La pression concrète déjà exercée sur les services financiers, l'énergie et "
               "les infrastructures critiques, et la santé — les secteurs où les durées de "
               "vie des données rendent « plus tard » la réponse la plus chère."),
        ent_cards=[
            ("finserv", "Préparation PQC des services financiers",
             "Le secteur aux données les plus longues, au maillage le plus dense d'interconnexions durables — et aux régulateurs qui ont déjà écrit les lettres."),
            ("energy", "Énergie et infrastructures critiques",
             "Postes électriques, pipelines et logiciels de réseau sont conçus pour des décennies — les échéances tombent au milieu de ces cycles de vie."),
            ("healthcare", "Préparation post-quantique de la santé",
             "Les données patients doivent rester confidentielles pendant des décennies et vivent dans des systèmes achetés sur des cycles de vingt ans."),
        ],
        cal_t="Le calendrier publié",
        cal_s=("Obligations datées et feuilles de route de sources publiques — la liste de "
               "référence derrière les échéances citées dans tout ce centre."),
        cal_items=[
            "2024-08 — le NIST publie FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) et FIPS 205 (SLH-DSA) : les normes post-quantiques sont finales.",
            "2026-06-22 — décret exécutif américain 14412 : actifs fédéraux de haute valeur en établissement de clé post-quantique fin 2030, signatures fin 2031, migration complète 2035.",
            "2026-10-27 — NIST IR 8547 final : algorithmes vulnérables au quantique dépréciés après 2030, interdits après 2035.",
            "2026-12-02 — appel conjoint NSA/CISA/ONCD à accélérer la migration ; déclaration commune de huit entreprises ; NCSC britannique : actions prioritaires au 1er janvier 2031.",
            "2026-12-03 — lettre de la NY DFS aux entités réglementées : inventaires d'actifs existants, analyses de risque, pression sur les tiers.",
            "2026-12-05 — déclaration conjointe OpenAI et Anthropic sur les récents résultats de recherche cryptographique — aucun détail publié, résultats transmis au gouvernement américain.",
            "2027 — CNSA 2.0 : conformité pour les nouvelles acquisitions de systèmes de sécurité nationale ; Cloudflare vise une périphérie entièrement post-quantique.",
            "2029 — cible publiée de Google Cloud pour la préparation post-quantique complète de sa plateforme.",
            "2030-2035 — la fenêtre contraignante : dépréciation après 2030, interdiction après 2035 (NIST IR 8547) ; feuille de route UE : cas d'usage à haut risque fin 2030, le reste en 2035.",
        ],
        cal_more=("timeline", "Le calendrier post-quantique : toutes les dates qui comptent, sur une page"),
        tool_t="Où les outils Harch rencontrent ce sujet",
        tool_s=("Périmètre honnête : ce qui tourne aujourd'hui et ce que cela fait — aucune "
                "capacité n'est revendiquée au-delà de ce qui est vérifiablement en ligne."),
        tool_cards=[
            ("/pqc-scan", "Scanner un point de terminaison TLS — gratuit",
             "Une poignée de main, deux couches : l'algorithme du certificat jugé contre NIST IR 8547, et la négociation — ou non — d'un échange de clés résistant au quantique. Tourne en ligne sur ce site."),
            ("/pqc-assessment", "Évaluation d'exposition PQC — tarifs publiés",
             "Un engagement à périmètre défini : découverte cryptographique sur les actifs que vous désignez, scoring NIST IR 8547, cartographie des dépendances et plan de migration priorisé. Trois niveaux à tarif fixe."),
            ("/crypto-intelligence", "La branche d'intelligence cryptographique",
             "La branche d'ingénierie derrière ce centre : le moteur de découverte, l'application de cartographie des risques, le laboratoire de recherche et les ADR de gouvernance — des dépôts publics."),
        ],
        faq_t="Les questions auxquelles ce centre répond",
        faq=[
            ("Le chiffrement est-il cassé aujourd'hui ?",
             "Non. Aucune attaque fonctionnelle contre la cryptographie à clé publique déployée n'a été publiée, et aucun régulateur n'en revendique une. Ce qui a changé en décembre 2026, c'est l'urgence du calendrier de migration, pas la solidité des algorithmes actuels. La réponse complète vit sur la page FAQ."),
            ("Les résultats IA cassent-ils les nouveaux algorithmes du NIST ?",
             "Non. OpenAI et Anthropic précisent tous deux que les faiblesses touchent les mathématiques qui sous-tendent la cryptographie actuelle, pas les normes post-quantiques du NIST, qui reposent sur d'autres mathématiques."),
            ("Pourquoi migrer maintenant, alors ?",
             "Parce que le trafic enregistré n'a pas de date d'expiration, et parce que la partie de la transition qui prend des années — inventaire, conversations fournisseurs, réémission — ne peut pas être compressée à la fin. Les dates 2030/2035 sont des plafonds, pas des calendriers."),
        ],
        faq_more=("faq", "Toutes les questions et réponses"),
        also_cards=[
            ("glossary:post-quantum-cryptography", "Cryptographie post-quantique (PQC)",
             "Algorithmes cryptographiques conçus pour résister aux attaques par ordinateur quantique, normalisés par le NIST dans FIPS 203."),
            ("glossary:cryptographic-agility", "Agilité cryptographique",
             "La capacité de remplacer un mécanisme cryptographique sans concevoir à nouveau le système qui l'utilise."),
            ("glossary:nist-ir-8547", "NIST IR 8547 — Transition to Post-Quantum Cryptography Standards",
             "Le rapport interne du NIST, finalisé le 27 octobre 2026, qui planifie la transition hors des algorithmes vulnérables au quantique."),
            ("blog:nist-ir-8547-what-changes", "NIST IR 8547 est final : ce que les échéances 2030 et 2035 disent réellement",
             "Le rapport qui a clos le débat sur le quand — et il est plus strict que le brouillon."),
            ("blog:cryptographic-inventory-where-rsa-hides", "Inventaire cryptographique : où se cache réellement RSA dans une entreprise moderne",
             "Le premier livrable de toute la transition, cartographié sur un parc réel."),
        ],
    ),
}
# ---------------------------------------------------------------------------
# Pages de connaissances — slug : contenu EN/FR
# ---------------------------------------------------------------------------
PQC_PAGES = {}

PQC_PAGES["standards"] = {
    "en": dict(
        title="The NIST post-quantum standards, explained",
        claim=("Three finalized algorithms, one transition report, and a procurement suite — "
               "what each document actually says, and what standardization does not mean."),
        s1_t="Three standards, final since August 2024",
        s1_p=("The NIST post-quantum cryptography project concluded in August 2024 with "
              "three finalized standards: FIPS 203 defines ML-KEM (module-lattice key "
              "encapsulation) for key establishment, FIPS 204 defines ML-DSA for digital "
              "signatures, and FIPS 205 defines SLH-DSA, a stateless hash-based signature "
              "scheme. A fourth signature algorithm, FN-DSA, remains in draft as FIPS 206 "
              "and is not yet finalized — treat any product claiming FIPS 206 compliance "
              "with skepticism."),
        s1_p2=("These are not proposals. They carry the same status as AES or SHA-3: "
               "federal agencies may only use cryptography that is standardized, validated "
               "and implemented through accredited modules. That single fact is what "
               "converts an academic debate into procurement requirements."),
        s2_t="What each algorithm is for",
        s2_p=("ML-KEM replaces the key-establishment role of RSA key exchange and ECDH — "
              "the mechanisms that let two parties who have never met agree on a shared "
              "secret. ML-DSA replaces RSA and ECDSA signatures — certificates, code "
              "signing, document signing. SLH-DSA is the conservative alternative "
              "signature: larger and slower, based only on hash functions, chosen by NIST "
              "as a hedge so that the signature layer does not depend on a single "
              "mathematical structure."),
        s2_p2=("None of them requires a quantum computer to run. They execute on classical "
               "hardware — that is the point: post-quantum cryptography defends against "
               "quantum attackers while running on the infrastructure you already own."),
        s3_t="The transition report: NIST IR 8547",
        s3_p=("NIST IR 8547, finalized October 27, 2026, is the document that gives the "
              "standards dates. It maps each quantum-vulnerable algorithm family to its "
              "post-quantum replacement and sets the horizon: quantum-vulnerable "
              "algorithms are deprecated after 2030 and disallowed after 2035. "
              "Deprecation means new systems should not rely on them; disallowance means "
              "the cryptographic module validation program will not accept them."),
        s3_p2=("The final report is stricter than its draft, which deprecated only "
               "112-bit-strength parameters after 2030. The final text extends "
               "deprecation across the vulnerable families regardless of key size — a "
               "deliberate correction of the impression that RSA-3072 or P-384 could "
               "simply wait until 2035."),
        s4_t="What standardization does not mean",
        s4_p=("Standardized does not mean deployed, and does not mean validated: FIPS "
              "validation of modules implementing ML-KEM and ML-DSA is a separate, ongoing "
              "process. A vendor saying « we support NIST algorithms » may mean a "
              "non-validated prototype in a lab. The three questions that matter in "
              "procurement: is the product validated, is the algorithm in the default "
              "path, and is there a rollback."),
        s4_p2=("The standards also do not break the old cryptography — nothing published "
               "to date demonstrates a working attack. What they do is remove the argument "
               "for waiting: the replacement exists, it is standardized, and the sunset "
               "dates are official."),
        neighbors=[("timeline", "The post-quantum calendar: every date that matters, from one page"),
                   ("hub", "Post-Quantum Readiness"),
                   ("faq", "Post-quantum cryptography: frequently asked questions")],
        sources=[
            ("NIST IR 8547 (final) — Transition to Post-Quantum Cryptography Standards",
             "The transition plan, deprecation and disallowance dates",
             "https://csrc.nist.gov/pubs/ir/8547/final"),
            ("FIPS 203 — ML-KEM", "Key encapsulation standard",
             "https://csrc.nist.gov/pubs/fips/203/final"),
            ("FIPS 204 — ML-DSA", "Digital signature standard",
             "https://csrc.nist.gov/pubs/fips/204/final"),
            ("FIPS 205 — SLH-DSA", "Hash-based signature standard",
             "https://csrc.nist.gov/pubs/fips/205/final"),
        ],
    ),
    "fr": dict(
        title="Les normes post-quantiques du NIST, expliquées",
        claim=("Trois algorithmes finalisés, un rapport de transition et une suite "
               "d'achat public — ce que chaque document dit réellement, et ce que la "
               "normalisation ne signifie pas."),
        s1_t="Trois normes, finales depuis août 2024",
        s1_p=("Le projet de cryptographie post-quantique du NIST s'est conclu en août "
              "2024 par trois normes finalisées : FIPS 203 définit ML-KEM (encapsulation "
              "de clé sur réseaux modulaires) pour l'établissement de clé, FIPS 204 "
              "définit ML-DSA pour les signatures numériques, et FIPS 205 définit SLH-DSA, "
              "un schéma de signature sans état fondé sur les fonctions de hachage. Un "
              "quatrième algorithme de signature, FN-DSA, reste à l'état de brouillon "
              "comme FIPS 206 et n'est pas finalisé — considérez avec scepticisme tout "
              "produit revendiquant une conformité FIPS 206."),
        s1_p2=("Ce ne sont pas des propositions. Elles portent le même statut qu'AES ou "
               "SHA-3 : les agences fédérales ne peuvent utiliser que la cryptographie "
               "normalisée, validée et implémentée dans des modules accrédités. Ce fait "
               "seul transforme un débat académique en exigences d'achat."),
        s2_t="À quoi sert chaque algorithme",
        s2_p=("ML-KEM remonte le rôle d'établissement de clé de l'échange RSA et d'ECDH — "
              "les mécanismes par lesquels deux parties qui ne se sont jamais rencontrées "
              "conviennent d'un secret partagé. ML-DSA remplace les signatures RSA et "
              "ECDSA — certificats, signature de code, signature de documents. SLH-DSA est "
              "la signature alternative, conservatrice : plus grande et plus lente, fondée "
              "uniquement sur des fonctions de hachage, choisie par le NIST comme pari de "
              "sécurité pour que la couche signature ne dépende pas d'une seule structure "
              "mathématique."),
        s2_p2=("Aucun d'entre eux n'exige d'ordinateur quantique pour fonctionner. Ils "
               "s'exécutent sur du matériel classique — c'est le point : la cryptographie "
               "post-quantique se défend contre des attaquants quantiques en tournant sur "
               "l'infrastructure que vous possédez déjà."),
        s3_t="Le rapport de transition : NIST IR 8547",
        s3_p=("NIST IR 8547, finalisé le 27 octobre 2026, est le document qui donne aux "
              "normes leurs dates. Il associe chaque famille d'algorithmes vulnérables au "
              "quantique à son remplacement post-quantique et fixe l'horizon : les "
              "algorithmes vulnérables sont dépréciés après 2030 et interdits après 2035. "
              "La dépréciation signifie que les nouveaux systèmes ne devraient plus "
              "s'appuyer sur eux ; l'interdiction signifie que le programme de validation "
              "des modules cryptographiques ne les acceptera plus."),
        s3_p2=("Le rapport final est plus strict que son brouillon, qui ne dépréciait "
               "après 2030 que les paramètres de force 112 bits. Le texte final étend la "
               "dépréciation aux familles vulnérables sans égard pour la taille de clé — "
               "une correction délibérée de l'impression que RSA-3072 ou P-384 pourraient "
               "simplement attendre 2035."),
        s4_t="Ce que la normalisation ne signifie pas",
        s4_p=("Normalisé ne signifie pas déployé, et ne signifie pas validé : la validation "
              "FIPS des modules implémentant ML-KEM et ML-DSA est un processus distinct et "
              "en cours. Un fournisseur qui dit « nous soutenons les algorithmes du NIST » "
              "peut vouloir dire un prototype non validé dans un laboratoire. Les trois "
              "questions qui comptent en achat public : le produit est-il validé, "
              "l'algorithme est-il dans le chemin par défaut, et existe-t-il un retour "
              "arrière."),
        s4_p2=("Les normes ne cassent pas non plus l'ancienne cryptographie — rien de publié "
               "à ce jour ne démontre d'attaque fonctionnelle. Ce qu'elles font, c'est "
               "retirer l'argument de l'attente : le remplacement existe, il est normalisé, "
               "et les dates d'extinction sont officielles."),
        neighbors=[("timeline", "Le calendrier post-quantique : toutes les dates qui comptent, sur une page"),
                   ("hub", "Préparation post-quantique"),
                   ("faq", "Post-quantique : questions fréquentes")],
        sources=[
            ("NIST IR 8547 (final) — Transition to Post-Quantum Cryptography Standards",
             "Le plan de transition, dates de dépréciation et d'interdiction",
             "https://csrc.nist.gov/pubs/ir/8547/final"),
            ("FIPS 203 — ML-KEM", "Norme d'encapsulation de clé",
             "https://csrc.nist.gov/pubs/fips/203/final"),
            ("FIPS 204 — ML-DSA", "Norme de signature numérique",
             "https://csrc.nist.gov/pubs/fips/204/final"),
            ("FIPS 205 — SLH-DSA", "Norme de signature fondée sur hachage",
             "https://csrc.nist.gov/pubs/fips/205/final"),
        ],
    ),
}

PQC_PAGES["timeline"] = {
    "en": dict(
        title="The post-quantum calendar: every date that matters, from one page",
        claim=("Standards finalized, executive orders, regulatory letters, vendor roadmaps "
               "and sunset dates — consolidated, dated, and linked to the source each "
               "came from."),
        s1_t="How to read this calendar",
        s1_p=("Three kinds of dates appear below, and they do not carry the same force. "
              "Standards and regulations bind the organizations they name — federal "
              "agencies, regulated entities, national security systems. Industry roadmaps "
              "are commitments by the companies that published them, which is a different "
              "and still meaningful form of reliability: Google Cloud publishing 2029 for "
              "full readiness moves every customer's roadmap with it. And sunset dates "
              "are the outer horizon after which the old algorithms are not just "
              "discouraged but not validated."),
        s1_p2=("One caution that belongs on the page itself: dates on this page are as "
               "published at the time of writing. The reference list at the bottom links "
               "each source; a date that matters to a decision you are making deserves "
               "the click to confirm it still stands."),
        s2_t="The sequence, as it actually happened",
        s2_p=("The technical standards landed first, as they had to: FIPS 203, 204 and 205 "
              "finalized August 2024 gave the transition a defined target. The U.S. "
              "government then built the forcing functions: Executive Order 14412 in June "
              "2026 gave federal agencies hard dates — post-quantum key establishment for "
              "high-value assets by end-2030, signatures by end-2031, full migration by "
              "2035 — and NIST IR 8547, finalized October 27, 2026, set the "
              "algorithm-level deprecation (after 2030) and disallowance (after 2035) that "
              "everyone else quotes."),
        s2_p2=("December 2022's CNSA 2.0 already requires compliance on new "
              "national-security-system acquisitions from January 1, 2027. December 2026 "
              "added the urgency wave: NSA's advisory on December 2, the eight-company "
              "industry statement the same day, the UK NCSC's urgent-action statement with "
              "its January 1, 2031 priority deadline, NY DFS's industry letter on December "
              "3 directing regulated entities to their asset inventories and risk "
              "assessments, and the OpenAI and Anthropic disclosure on December 5. The EU "
              "roadmap runs in parallel: national plans complete and pilots started by "
              "end-2026, high-risk use cases migrated by end-2030, the rest by 2035 — with "
              "the ECB's supervisory priorities for 2027-2029 already scheduling a "
              "quantum-readiness survey of the banks it oversees."),
        s3_t="What is left deliberately open",
        s3_p=("No date exists for a cryptographically relevant quantum computer — any "
              "figure quoted for that is an estimate, not a schedule, and the December 2026 "
              "disclosures deliberately published no technical detail. FN-DSA (FIPS 206) "
              "remains draft. And no regulator has set a date requiring the general "
              "enterprise to complete migration: the binding dates belong to named sectors "
              "and governments, while everyone else inherits them through vendors, "
              "insurers and counterparties — which is exactly how the pressure reaches a "
              "company with no regulator of its own."),
        s4_t="The dated reference list",
        s4_p="Dated as published by each source — the skeleton of the calendar above.",
        ref_items=[
            "August 13, 2024 — FIPS 203, 204, 205 finalized and published.",
            "June 22, 2026 — Executive Order 14412: HVA key establishment end-2030, signatures end-2031, full migration 2035.",
            "October 27, 2026 — NIST IR 8547 final: deprecated after 2030, disallowed after 2035.",
            "November 19, 2026 — ECB supervisory priorities 2027-2029 schedule a quantum-readiness survey.",
            "December 2, 2026 — NSA advisory; CISA/NSA/ONCD joint statement; eight-company joint statement; UK NCSC urgent action, priorities by January 1, 2031.",
            "December 3, 2026 — NY DFS industry letter: inventories, risk assessments, third-party pressure.",
            "December 5, 2026 — OpenAI and Anthropic joint statement on recent cryptographic research.",
            "January 1, 2027 — CNSA 2.0 compliance for new NSS acquisitions.",
            "2027 — Cloudflare targets a fully post-quantum edge; OpenAI and Anthropic target H1 completion of internal migrations.",
            "2029 — Google Cloud's published target for full platform readiness.",
            "2030/2031/2035 — U.S. federal HVA key establishment / signatures / full migration; EU high-risk / full transition.",
        ],
        neighbors=[("hub", "Post-Quantum Readiness"),
                   ("standards", "The NIST post-quantum standards, explained"),
                   ("faq", "Post-quantum cryptography: frequently asked questions")],
        sources=[
            ("NIST IR 8547 (final)", "Deprecation and disallowance dates",
             "https://csrc.nist.gov/pubs/ir/8547/final"),
            ("Executive Order 14412, June 22, 2026", "Federal deadlines by asset class",
             "https://www.federalregister.gov/executive-order/14412"),
            ("NSA advisory, December 2, 2026", "The acceleration call",
             "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation"),
            ("UK NCSC statement", "The 2031 priority deadline",
             "https://www.ncsc.gov.uk/news/"),
            ("NY DFS industry letter, December 3, 2026", "Regulated-entity expectations",
             "https://www.dfs.ny.gov/"),
        ],
    ),
    "fr": dict(
        title="Le calendrier post-quantique : toutes les dates qui comptent, sur une page",
        claim=("Normes finalisées, décrets, lettres de régulateurs, feuilles de route "
               "d'éditeurs et dates d'extinction — consolidées, datées et liées à la "
               "source d'où chacune vient."),
        s1_t="Comment lire ce calendrier",
        s1_p=("Trois sortes de dates figurent ci-dessous, et elles ne portent pas la même "
              "force. Normes et régulations lient les organisations qu'elles nomment — "
              "agences fédérales, entités réglementées, systèmes de sécurité nationale. "
              "Les feuilles de route industrielles sont des engagements des entreprises qui "
              "les ont publiées, ce qui est une fiabilité différente mais réelle : Google "
              "Cloud publiant 2029 pour une préparation complète déplace la feuille de "
              "route de chacun de ses clients. Et les dates d'extinction sont l'horizon "
              "extérieur au-delà duquel les anciens algorithmes ne sont plus seulement "
              "déconseillés, mais plus validés."),
        s1_p2=("Une précaution qui appartient à la page elle-même : les dates ci-dessous "
               "sont telles que publiées au moment de la rédaction. La liste de référence "
               "en bas lie chaque source ; une date qui compte pour une décision que vous "
               "prenez mérite le clic pour confirmer qu'elle tient toujours."),
        s2_t="La séquence, telle qu'elle s'est réellement passée",
        s2_p=("Les normes techniques sont arrivées en premier, comme il le fallait : FIPS "
              "203, 204 et 205 finalisés en août 2024 ont donné à la transition une cible "
              "définie. Le gouvernement américain a ensuite construit les mécanismes de "
              "contrainte : le décret exécutif 14412 de juin 2026 a donné aux agences "
              "fédérales des dates dures — établissement de clé post-quantique pour les "
              "actifs de haute valeur fin 2030, signatures fin 2031, migration complète en "
              "2035 — et NIST IR 8547, finalisé le 27 octobre 2026, a fixé la dépréciation "
              "au niveau algorithme (après 2030) et l'interdiction (après 2035) que tous "
              "les autres citent."),
        s2_p2=("Le CNSA 2.0 de décembre 2022 exige déjà la conformité des nouvelles "
               "acquisitions de systèmes de sécurité nationale à partir du 1er janvier "
               "2027. Décembre 2026 a ajouté la vague d'urgence : l'avis de la NSA le 2 "
               "décembre, la déclaration commune des huit entreprises le même jour, la "
               "déclaration d'action urgente du NCSC britannique avec son échéance de "
               "priorité au 1er janvier 2031, la lettre de la NY DFS du 3 décembre "
               "dirigeant les entités réglementées vers leurs inventaires d'actifs et "
               "analyses de risque, et la divulgation d'OpenAI et Anthropic le 5 décembre. "
               "La feuille de route de l'UE court en parallèle : plans nationaux complets "
               "et pilotes démarrés fin 2026, cas d'usage à haut risque migrés fin 2030, le "
               "reste en 2035 — les priorités de supervision 2027-2029 de la BCE y "
               "programmant déjà une enquête de préparation quantique des banques qu'elle "
               "supervise."),
        s3_t="Ce qui est laissé volontairement ouvert",
        s3_p=("Aucune date n'existe pour un ordinateur quantique cryptographiquement "
              "pertinent — tout chiffre avancé pour cela est une estimation, pas un "
              "calendrier, et les divulgations de décembre 2026 n'ont volontairement "
              "publié aucun détail technique. FN-DSA (FIPS 206) reste un brouillon. Et "
              "aucun régulateur n'a fixé de date exigeant de l'entreprise en général "
              "qu'elle complète sa migration : les dates contraignantes appartiennent à "
              "des secteurs nommés et à des gouvernements, tous les autres les héritent "
              "par les fournisseurs, assureurs et contreparties — c'est exactement ainsi "
              "que la pression atteint une entreprise qui n'a pas de régulateur propre."),
        s4_t="La liste de référence datée",
        s4_p="Datée comme publiée par chaque source — le squelette du calendrier ci-dessus.",
        ref_items=[
            "13 août 2024 — FIPS 203, 204, 205 finalisés et publiés.",
            "22 juin 2026 — décret exécutif 14412 : établissement de clé HVA fin 2030, signatures fin 2031, migration complète 2035.",
            "27 octobre 2026 — NIST IR 8547 final : déprécié après 2030, interdit après 2035.",
            "19 novembre 2026 — les priorités de supervision BCE 2027-2029 programment une enquête de préparation quantique.",
            "2 décembre 2026 — avis NSA ; déclaration conjointe CISA/NSA/ONCD ; déclaration conjointe de huit entreprises ; action urgente du NCSC britannique, priorités au 1er janvier 2031.",
            "3 décembre 2026 — lettre de la NY DFS aux entités réglementées : inventaires, analyses de risque, pression sur les tiers.",
            "5 décembre 2026 — déclaration conjointe OpenAI et Anthropic sur les récents résultats cryptographiques.",
            "1er janvier 2027 — conformité CNSA 2.0 pour les nouvelles acquisitions NSS.",
            "2027 — Cloudflare vise une périphérie entièrement post-quantique ; OpenAI et Anthropic visent l'achèvement de leurs migrations internes au S1.",
            "2029 — cible publiée de Google Cloud pour la préparation complète de sa plateforme.",
            "2030/2031/2035 — établissement de clé HVA fédéral américain / signatures / migration complète ; UE haut risque / transition complète.",
        ],
        neighbors=[("hub", "Préparation post-quantique"),
                   ("standards", "Les normes post-quantiques du NIST, expliquées"),
                   ("faq", "Post-quantique : questions fréquentes")],
        sources=[
            ("NIST IR 8547 (final)", "Dates de dépréciation et d'interdiction",
             "https://csrc.nist.gov/pubs/ir/8547/final"),
            ("Décret exécutif 14412, 22 juin 2026", "Les échéances fédérales par classe d'actif",
             "https://www.federalregister.gov/executive-order/14412"),
            ("Avis NSA, 2 décembre 2026", "L'appel à l'accélération",
             "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation"),
            ("Déclaration du NCSC britannique", "L'échéance de priorité 2031",
             "https://www.ncsc.gov.uk/news/"),
            ("Lettre de la NY DFS, 3 décembre 2026", "Attentes envers les entités réglementées",
             "https://www.dfs.ny.gov/"),
        ],
    ),
}
PQC_PAGES["faq"] = {
    "en": dict(
        title="Post-quantum cryptography: frequently asked questions",
        claim=("The questions this center gets asked most — answered from the published "
               "record, with the sources linked under each cluster of answers."),
        faq=[
            ("Is today's encryption broken by quantum computers?",
             "No. No quantum computer today can break RSA-2048, and no working attack on deployed public-key cryptography has been published. The transition is scheduled because a future machine may exist inside the lifetime of data being recorded now — a scheduling problem, not a present breach."),
            ("Did the December 2026 AI findings break RSA?",
             "No. OpenAI and Anthropic stated that researchers found weaknesses in some of the mathematics protecting the internet, while testing unreleased AI models. They disclosed no methods, no algorithms, no timelines — and no working attack was demonstrated. The findings were reported to the U.S. government."),
            ("Do the AI findings affect NIST's post-quantum algorithms?",
             "No. Both companies state the weaknesses affect the underlying mathematics of current cryptography, not the NIST post-quantum standards — ML-KEM, ML-DSA and SLH-DSA rely on different mathematical structures."),
            ("What is store now, decrypt later?",
             "An adversary who records encrypted traffic today can decrypt it later, once a quantum computer capable of breaking that traffic's key establishment exists. Recorded traffic has no expiry date — the exposure window is set by the data's lifetime, not by the machine's arrival date."),
            ("Who is actually required to migrate, and by when?",
             "Named categories have binding dates: U.S. federal agencies (Executive Order 14412: key establishment for high-value assets by end-2030, signatures by end-2031, full migration by 2035), national security systems (CNSA 2.0 for new acquisitions from January 1, 2027), and — algorithm-level — every validated cryptographic module (NIST IR 8547: deprecated after 2030, disallowed after 2035). Everyone else inherits the dates through vendors, insurers and counterparties."),
            ("What should a normal organization do this quarter?",
             "Three things, in order: start the cryptographic inventory (what is used, where, protecting what), rank exposures by data lifetime and reachability, and open the vendor conversations that have the longest lead time. Nothing published asks a normal organization to migrate immediately — everything published asks it to start planning now."),
            ("Is browser traffic already post-quantum protected?",
             "Increasingly, yes — at the edge. By late 2026 a large share of human traffic reaching major CDNs negotiates the X25519MLKEM768 hybrid group; Cloudflare reported roughly 71% of human traffic on its network post-quantum-protected by October 2026. But the origin servers behind those CDNs accept the hybrid far less often — around 18% — and the certificate layer carrying site identities is still overwhelmingly classical."),
            ("What do the new algorithms cost in performance?",
             "For the dominant hybrid in TLS 1.3, measurements from the large rollouts show CPU cost comparable to classical ECDH, and handshakes complete in the same round trips. The visible cost is size: an ML-KEM-768 key exchange contributes roughly 1,200 bytes where X25519 contributes 32 — noticeable where message budgets, MTU or hardware storage were sized for the old world, negligible in ordinary web traffic."),
            ("What is a CBOM and why does everyone say to build one?",
             "A Cryptographic Bill of Materials: the inventory of what cryptography your estate actually uses, where, and protecting what. It is the first deliverable of the transition because you cannot sequence what you cannot see — and because NIST IR 8547's dates apply algorithm by algorithm, not estate by estate."),
            ("Do we have to replace all our hardware?",
             "Not in one motion. Software libraries and TLS stacks carry the new algorithms on existing hardware; the items that genuinely require new hardware are typically HSMs, smart cards and embedded devices with fixed crypto accelerators — which is exactly why the vendor-conversation list starts early."),
            ("What is hybrid key exchange and why do providers use it?",
             "A construction that combines a classical key exchange (X25519) with a post-quantum one (ML-KEM-768) in a single handshake, so the session stays secret unless both legs fall. Regulators endorse it as an acceptable transition step; vendors use it because it removes the compatibility gamble — clients that lack the new algorithms still connect."),
            ("Is symmetric cryptography (AES, SHA-2) affected too?",
             "Far less. Grover's algorithm gives quantum computers at most a quadratic speedup against symmetric primitives, so doubling key sizes restores the margin. The post-quantum transition concerns public-key cryptography — key establishment and signatures — which is where Shor's algorithm breaks the underlying assumptions outright."),
            ("What do cloud providers already cover for me?",
             "Mostly the edge, partly the services. Load balancers and CDN terminations negotiate hybrid post-quantum key exchange (default at Cloudflare, opt-in elsewhere); AWS KMS offers ML-DSA signing keys and hybrid TLS to KMS; Google Cloud has the NIST algorithms in Cloud KMS. Your origins, internal services and certificate hierarchy remain yours — the shared-responsibility line runs straight through the transition."),
            ("How long does a full migration take?",
             "The published programs that disclose durations describe years, not quarters — federal agencies got five to nine, and both announcing AI companies accelerated their own internal migrations to H1 2027. The long poles are inventory, vendor hardware cycles and certificate re-issuance, none of which compress well at the end."),
            ("Can we just wait for post-quantum to become mandatory for everyone?",
             "Waiting is itself a decision with a cost: recorded traffic, hardware refresh cycles and vendor product lifecycles all accrue while the calendar is fixed. And no regulator has promised the general enterprise a softer deadline than the named sectors — the pressure arrives through counterparties instead."),
            ("Where do the dates 2030 and 2035 come from?",
             "NIST IR 8547, finalized October 27, 2026: quantum-vulnerable algorithms are deprecated after 2030 and disallowed after 2035, at any key size. The same window appears in the EU roadmap, Germany's October 2026 guideline and Executive Order 14412's federal dates — the dates rhyme because they follow the same NIST horizon."),
        ],
        neighbors=[("hub", "Post-Quantum Readiness"),
                   ("standards", "The NIST post-quantum standards, explained"),
                   ("timeline", "The post-quantum calendar: every date that matters, from one page")],
        sources=[
            ("OpenAI / Anthropic joint statement (December 5, 2026)", "The disclosures and their limits",
             "https://openai.com/"),
            ("NIST IR 8547 (final)", "The 2030/2035 horizon",
             "https://csrc.nist.gov/pubs/ir/8547/final"),
            ("NSA advisory (December 2, 2026)", "Immediate actions and acquisition warnings",
             "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation"),
            ("Google Cloud PQC roadmap", "Provider coverage and the 2029 target",
             "https://cloud.google.com/security/resources/post-quantum-cryptography"),
        ],
    ),
    "fr": dict(
        title="Post-quantique : questions fréquentes",
        claim=("Les questions posées le plus souvent à ce centre — réponses tirées du "
               "registre publié, avec les sources liées sous chaque groupe de réponses."),
        faq=[
            ("Le chiffrement d'aujourd'hui est-il cassé par les ordinateurs quantiques ?",
             "Non. Aucun ordinateur quantique actuel ne peut casser RSA-2048, et aucune attaque fonctionnelle contre la cryptographie à clé publique déployée n'a été publiée. La transition est planifiée parce qu'une machine future peut exister pendant la durée de vie des données enregistrées aujourd'hui — un problème de calendrier, pas une faille présente."),
            ("Les résultats IA de décembre 2026 ont-ils cassé RSA ?",
             "Non. OpenAI et Anthropic ont indiqué que leurs chercheurs, en testant des modèles d'IA non publiés, avaient trouvé des faiblesses dans une partie des mathématiques qui protègent l'internet. Aucune méthode, aucun algorithme, aucune échéance n'ont été divulgués — et aucune attaque fonctionnelle n'a été démontrée. Les résultats ont été transmis au gouvernement américain."),
            ("Les résultats IA touchent-ils les algorithmes post-quantiques du NIST ?",
             "Non. Les deux entreprises précisent que les faiblesses touchent les mathématiques qui sous-tendent la cryptographie actuelle, pas les normes post-quantiques du NIST — ML-KEM, ML-DSA et SLH-DSA reposent sur d'autres structures mathématiques."),
            ("Qu'est-ce que « stocker maintenant, déchiffrer plus tard » ?",
             "Un adversaire qui enregistre aujourd'hui un trafic chiffré peut le déchiffrer plus tard, dès qu'existe un ordinateur quantique capable de casser l'établissement de clé de ce trafic. Le trafic enregistré n'a pas de date d'expiration — la fenêtre d'exposition est fixée par la durée de vie des données, pas par la date d'arrivée de la machine."),
            ("Qui est réellement obligé de migrer, et pour quand ?",
             "Des catégories nommées ont des dates contraignantes : les agences fédérales américaines (décret 14412 : établissement de clé pour les actifs de haute valeur fin 2030, signatures fin 2031, migration complète 2035), les systèmes de sécurité nationale (CNSA 2.0 pour les nouvelles acquisitions au 1er janvier 2027) et — au niveau algorithme — tout module cryptographique validé (NIST IR 8547 : déprécié après 2030, interdit après 2035). Tous les autres héritent de ces dates par les fournisseurs, assureurs et contreparties."),
            ("Que doit faire une organisation ordinaire ce trimestre ?",
             "Trois choses, dans l'ordre : démarrer l'inventaire cryptographique (ce qui est utilisé, où, protégeant quoi), classer les expositions par durée de vie des données et accessibilité, et ouvrir les conversations fournisseurs qui ont le plus long délai. Rien de publié n'exige d'une organisation ordinaire qu'elle migre immédiatement — tout ce qui est publié exige qu'elle planifie maintenant."),
            ("Le trafic navigateur est-il déjà protégé post-quantique ?",
             "De plus en plus — à la périphérie. Fin 2026, une large part du trafic humain atteignant les grands CDN négocie le groupe hybride X25519MLKEM768 ; Cloudflare a rapporté environ 71 % du trafic humain de son réseau protégé post-quantique en octobre 2026. Mais les serveurs d'origine derrière ces CDN acceptent bien plus rarement l'hybride — environ 18 % — et la couche certificat qui porte les identités reste massivement classique."),
            ("Que coûtent les nouveaux algorithmes en performance ?",
             "Pour l'hybride dominant en TLS 1.3, les mesures des grands déploiements montrent un coût CPU comparable à l'ECDH classique, et les poignées de main se complètent dans les mêmes allers-retours. Le coût visible est la taille : un échange de clé ML-KEM-768 apporte environ 1 200 octets là où X25519 en apporte 32 — perceptible là où les budgets de message, le MTU ou le stockage matériel étaient dimensionnés pour l'ancien monde, négligeable dans le trafic web ordinaire."),
            ("Qu'est-ce qu'un CBOM et pourquoi tout le monde dit-il d'en construire un ?",
             "Un Cryptographic Bill of Materials : l'inventaire de la cryptographie réellement utilisée par votre parc, où, et protégeant quoi. C'est le premier livrable de la transition parce qu'on ne peut pas séquencer ce qu'on ne voit pas — et parce que les dates de NIST IR 8547 s'appliquent algorithme par algorithme, pas parc par parc."),
            ("Devons-nous remplacer tout notre matériel ?",
             "Pas d'un seul mouvement. Les bibliothèques logicielles et les piles TLS portent les nouveaux algorithmes sur le matériel existant ; les éléments qui exigent réellement du nouveau matériel sont typiquement les HSM, cartes à puce et équipements embarqués à accélérateurs cryptographiques figés — c'est précisément pourquoi la liste des conversations fournisseurs démarre tôt."),
            ("Qu'est-ce que l'échange de clés hybride et pourquoi les fournisseurs l'utilisent-ils ?",
             "Une construction qui combine un échange de clé classique (X25519) et un échange post-quantique (ML-KEM-768) dans une seule poignée de main, de sorte que la session reste secrète sauf si les deux jambes tombent. Les régulateurs l'endorcent comme étape de transition acceptable ; les fournisseurs l'utilisent parce qu'il supprime le pari de compatibilité — les clients sans les nouveaux algorithmes se connectent toujours."),
            ("La cryptographie symétrique (AES, SHA-2) est-elle aussi touchée ?",
             "Beaucoup moins. L'algorithme de Grover donne aux ordinateurs quantiques au plus un gain quadratique sur les primitives symétriques : doubler les tailles de clé restaure la marge. La transition post-quantique concerne la cryptographie à clé publique — établissement de clé et signatures — là où l'algorithme de Shor casse les hypothèses sous-jacentes."),
            ("Que couvrent déjà pour moi les fournisseurs cloud ?",
             "Surtout la périphérie, en partie les services. Les répartiteurs de charge et les terminaisons CDN négocient l'échange de clés hybride post-quantique (par défaut chez Cloudflare, sur activation ailleurs) ; AWS KMS offre des clés de signature ML-DSA et le TLS hybride vers KMS ; Google Cloud a les algorithmes du NIST dans Cloud KMS. Vos origines, services internes et hiérarchie de certificats restent les vôtres — la ligne de responsabilité partagée traverse la transition tout droit."),
            ("Combien de temps prend une migration complète ?",
             "Les programmes publiés qui disclosurent leurs durées parlent en années, pas en trimestres — les agences fédérales ont eu de cinq à neuf ans, et les deux entreprises à l'origine de l'annonce IA ont accéléré leurs propres migrations internes au S1 2027. Les pôles longs sont l'inventaire, les cycles matériels fournisseurs et la réémission de certificats — aucun ne se compresse bien à la fin."),
            ("Pouvons-nous simplement attendre que le post-quantique devienne obligatoire pour tous ?",
             "Attendre est en soi une décision qui a un coût : trafic enregistré, cycles de renouvellement du matériel et cycles de vie des produits fournisseurs s'accumulent pendant que le calendrier reste fixe. Et aucun régulateur n'a promis à l'entreprise en général une échéance plus douce que celle des secteurs nommés — la pression arrive par les contreparties."),
            ("D'où viennent les dates 2030 et 2035 ?",
             "NIST IR 8547, finalisé le 27 octobre 2026 : les algorithmes vulnérables au quantique sont dépréciés après 2030 et interdits après 2035, quelle que soit la taille de clé. La même fenêtre apparaît dans la feuille de route de l'UE, la directive allemande d'octobre 2026 et les dates fédérales du décret 14412 — les dates se répondent parce qu'elles suivent le même horizon NIST."),
        ],
        neighbors=[("hub", "Préparation post-quantique"),
                   ("standards", "Les normes post-quantiques du NIST, expliquées"),
                   ("timeline", "Le calendrier post-quantique : toutes les dates qui comptent, sur une page")],
        sources=[
            ("Déclaration conjointe OpenAI / Anthropic (5 décembre 2026)", "Les divulgations et leurs limites",
             "https://openai.com/"),
            ("NIST IR 8547 (final)", "L'horizon 2030/2035",
             "https://csrc.nist.gov/pubs/ir/8547/final"),
            ("Avis NSA (2 décembre 2026)", "Actions immédiates et avertissements d'achat",
             "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation"),
            ("Feuille de route PQC de Google Cloud", "Couverture fournisseur et cible 2029",
             "https://cloud.google.com/security/resources/post-quantum-cryptography"),
        ],
    ),
}
PQC_PAGES["finserv"] = {
    "en": dict(
        title="PQC readiness for financial services",
        claim=("The sector with the longest data lifetimes, the densest web of long-lived "
               "interconnections, and the regulators who have already written the letters."),
        s1_t="Why this sector is first in the queue",
        s1_p=("Financial data is the definition of long-lived: transactions for litigation "
              "and audit horizons, client records for decades, KYC and AML files for "
              "regulatory retention periods. Combined with the sector's density of "
              "long-lived interconnections — SWIFT-style rails, correspondent banking, "
              "payment switches, market infrastructure — it presents the highest "
              "store-now-decrypt-later surface of any industry: traffic that is both "
              "high-value and systematically recorded."),
        s1_p2=("That is why supervisors moved early and in writing. The ECB's supervisory "
               "priorities for 2027-2029, published November 19, 2026, include a quantum "
               "computing readiness survey to assess banks' post-quantum migration plans — "
               "the supervisor of the eurozone's largest banks is now asking the question "
               "directly. In the U.S., NY DFS's December 3, 2026 industry letter tells "
               "regulated entities to use their existing Section 500.13 asset inventories "
               "to expedite the cryptographic inventory, to fold quantum risk into the "
               "500.9 risk assessment, and to press third-party service providers on "
               "their own readiness. EU finance additionally carries DORA's ICT "
               "risk-management frame, into which quantum risk now reads naturally."),
        s2_t="The honest regulator position",
        s2_p=("What none of these supervisory texts says: that encryption is broken, or "
              "that a deadline has been set for the sector's full migration. What they "
              "say: inventory now, assess now, press your vendors now, and be able to "
              "answer the readiness question when asked. The stance is supervisory "
              "hygiene — the sector is being asked to demonstrate a plan it can defend, "
              "not to declare completion. That is materially different from a compliance "
              "deadline, and a bank that presents an inflated posture will fare worse "
              "under examination than one presenting an honest inventory and a dated "
              "wave plan."),
        s2_p2=("The practical translations: the cryptographic inventory should align to "
               "the asset inventory already maintained for regulatory purposes; the risk "
               "assessment language can cite the published sources this page links; and "
               "vendor questionnaires should carry the third-party readiness items as "
               "standard clauses at renewal."),
        s3_t="The sequencing that fits a bank's estate",
        s3_p=("Wave one is the external, customer-facing estate — the internet banking "
              "and API surfaces — where hybrid key exchange is available in current TLS "
              "termination stacks and the DigiCert deployment numbers show the "
              "industry-wide gap. Wave two is the inter-institution rails and the "
              "payment infrastructure, where the counterparties are few and the "
              "recorded value is highest — these are conversations, not engineering "
              "projects. Wave three is internal: HSM estates (the regulated key custody "
              "story — FIPS 140-3 L3 hardware with post-quantum algorithms is dated on "
              "cloud roadmaps for 2028), the internal PKI, and the document and "
              "transaction signing that carries legal weight. The fourth wave is the "
              "long tail of terminal hardware, branch equipment and vendor appliances — "
              "which the procurement clause handles at renewal."),
        s3_p2=("Two sector-specific notes: crypto-agility is easiest to fund here "
               "because key management already has named owners (custody, HSM "
               "operations) — extend the existing mandate rather than inventing one; "
               "and the reporting relationship runs both ways — insurers and "
               "counterparties will ask your posture, and being asked is a "
               "customer-attraction problem if unanswered."),
        neighbors=[("hub", "Post-Quantum Readiness"),
                   ("roadmap", "How to build a realistic post-quantum migration roadmap"),
                   ("faq", "Post-quantum cryptography: frequently asked questions")],
        sources=[
            ("ECB supervisory priorities 2027-2029 (November 19, 2026)", "The quantum readiness survey of supervised banks",
             "https://www.bankingsupervision.europa.eu/"),
            ("NY DFS industry letter (December 3, 2026)", "Asset inventories, risk assessments, third parties",
             "https://www.dfs.ny.gov/"),
            ("DigiCert 2026 Quantum Readiness Outlook", "The 87%/7% gap the sector sits in",
             "https://www.digicert.com/"),
            ("NIST IR 8547", "The algorithm horizon the plans cite",
             "https://csrc.nist.gov/pubs/ir/8547/final"),
        ],
    ),
    "fr": dict(
        title="Préparation PQC des services financiers",
        claim=("Le secteur aux données les plus longues, au maillage le plus dense "
               "d'interconnexions durables — et aux régulateurs qui ont déjà écrit les "
               "lettres."),
        s1_t="Pourquoi ce secteur est premier dans la file",
        s1_p=("Les données financières sont la définition même du long cours : "
              "transactions sur les horizons de litige et d'audit, dossiers clients "
              "pour des décennies, fichiers KYC et AML pour les durées de conservation "
              "réglementaires. Combinées à la densité des interconnexions durables du "
              "secteur — rails type SWIFT, banques de correspondance, commutateurs de "
              "paiement, infrastructures de marché — elles présentent la plus grande "
              "surface « stocker-maintenant-déchiffrer-plus-tard » de toutes les "
              "industries : un trafic à la fois de haute valeur et systématiquement "
              "enregistré."),
        s1_p2=("C'est pourquoi les superviseurs ont bougé tôt et par écrit. Les "
               "priorités de supervision de la BCE pour 2027-2029, publiées le 19 "
               "novembre 2026, incluent une enquête de préparation à l'informatique "
               "quantique pour évaluer les plans de migration post-quantique des "
               "banques — le superviseur des plus grandes banques de la zone euro pose "
               "désormais la question directement. Aux États-Unis, la lettre de la NY "
               "DFS du 3 décembre 2026 demande aux entités réglementées d'utiliser "
               "leurs inventaires d'actifs existants (Section 500.13) pour accélérer "
               "l'inventaire cryptographique, d'intégrer le risque quantique à "
               "l'analyse de risque 500.9 et de presser leurs prestataires tiers sur "
               "leur propre préparation. La finance de l'UE porte en outre le cadre de "
               "gestion des risques TIC de DORA, dans lequel le risque quantique se "
               "lit désormais naturellement."),
        s2_t="La position honnête du régulateur",
        s2_p=("Ce qu'aucun de ces textes de supervision ne dit : que le chiffrement est "
              "cassé, ou qu'une échéance a été fixée pour la migration complète du "
              "secteur. Ce qu'ils disent : inventorier maintenant, évaluer maintenant, "
              "presser vos fournisseurs maintenant, et savoir répondre à la question de "
              "préparation quand elle viendra. La posture est d'hygiène prudentielle — "
              "on demande au secteur de démontrer un plan défendable, pas de déclarer "
              "l'achèvement. C'est matériellement différent d'une échéance de conformité, "
              "et une banque qui présente une posture gonflée s'en tirera plus mal à "
              "l'examen que celle qui présente un inventaire honnête et un plan par "
              "vagues daté."),
        s2_p2=("Les traductions pratiques : l'inventaire cryptographique doit s'aligner "
               "sur l'inventaire d'actifs déjà tenu à des fins réglementaires ; le "
               "langage de l'analyse de risque peut citer les sources publiées que "
               "cette page lie ; et les questionnaires fournisseurs doivent porter les "
               "clauses de préparation des tiers comme standard au renouvellement."),
        s3_t="Le séquençage qui convient à un parc bancaire",
        s3_p=("La vague un est le parc externe tourné client — banque en ligne et "
              "surfaces d'API — là où l'échange de clés hybride est disponible dans "
              "les piles de terminaison TLS actuelles et où les chiffres de déploiement "
              "de DigiCert montrent l'écart de toute l'industrie. La vague deux est "
              "les rails inter-institutions et l'infrastructure de paiement, où les "
              "contreparties sont peu nombreuses et la valeur enregistrée la plus "
              "élevée — ce sont des conversations, pas des projets d'ingénierie. La "
              "vague trois est interne : les parcs de HSM (le volet réglementé de la "
              "conservation de clés — le matériel FIPS 140-3 L3 aux algorithmes "
              "post-quantiques est daté sur les feuilles de route cloud pour 2028), la "
              "PKI interne, et la signature de documents et de transactions qui porte "
              "un poids juridique. La quatrième vague est la longue traîne du matériel "
              "de terminaison, des équipements d'agence et des appliances "
              "fournisseurs — que la clause d'achat traite au renouvellement."),
        s3_p2=("Deux notes propres au secteur : l'agilité cryptographique se finance le "
               "plus facilement ici parce que la gestion de clés a déjà des "
               "responsables nommés (conservation, opérations HSM) — étendez le mandat "
               "existant plutôt que d'en inventer un ; et la relation de reporting va "
               "dans les deux sens — assureurs et contreparties vous interrogeront sur "
               "votre posture, et être interrogé sans réponse est un problème "
               "d'attractivité client."),
        neighbors=[("hub", "Préparation post-quantique"),
                   ("roadmap", "Construire une feuille de route de migration post-quantique réaliste"),
                   ("faq", "Post-quantique : questions fréquentes")],
        sources=[
            ("Priorités de supervision BCE 2027-2029 (19 novembre 2026)", "L'enquête de préparation quantique des banques supervisées",
             "https://www.bankingsupervision.europa.eu/"),
            ("Lettre de la NY DFS (3 décembre 2026)", "Inventaires d'actifs, analyses de risque, tiers",
             "https://www.dfs.ny.gov/"),
            ("DigiCert 2026 Quantum Readiness Outlook", "L'écart 87 %/7 % dans lequel le secteur se tient",
             "https://www.digicert.com/"),
            ("NIST IR 8547", "L'horizon algorithme que les plans citent",
             "https://csrc.nist.gov/pubs/ir/8547/final"),
        ],
    ),
}

PQC_PAGES["roadmap"] = {
    "en": dict(
        title="How to build a realistic post-quantum migration roadmap",
        claim=("A roadmap that survives contact with reality sequences by exposure and "
               "data lifetime, budgets for vendor dependencies, and schedules "
               "validation before production."),
        s1_t="The phases regulators actually describe",
        s1_p=("The published guidance converges on the same shape. First, discovery: "
              "the cryptographic inventory — what is used, where, protecting what. "
              "Second, prioritization: rank by exposure, data lifetime and replacement "
              "difficulty, not by algorithm fashion. Third, remediation in waves: "
              "high-exposure long-lived secrets first. Fourth, validation: prove the "
              "new mechanisms work before production depends on them. NIST IR 8547 "
              "structures the standards side of this; the U.S. executive order gives "
              "federal agencies the dated version — key establishment for high-value "
              "assets by end-2030, signatures by end-2031, full migration by 2035."),
        s1_p2=("Notice what is absent from every official version: a demand that "
               "everything be post-quantum immediately. The roadmap is a sequencing "
               "document; its value is that it makes the constraints explicit instead "
               "of discovering them mid-project."),
        s2_t="The prioritization axes that hold up",
        s2_p=("Rank dependencies on three axes and let the ranking do the arguing. "
              "Exposure: reachable-and-recordable beats isolated. Data lifetime: "
              "twenty-year secrets outrank session tokens. Replacement difficulty: a "
              "configuration change this quarter beats a hardware swap in 2028. The "
              "intersection of the three gives the wave order — and produces the two "
              "lists every program needs: the first wave (high exposure, long "
              "lifetime, easy replacement), and the vendor-conversation list (high "
              "everything, hard replacement), which goes to procurement now because "
              "hardware cycles are the longest lead time in the program."),
        s2_p2=("The common sequencing error is the reverse: starting with the "
               "easy-but-irrelevant (rotating short-lived certificates nobody records) "
               "because it shows motion, while the recorded, long-lived flows wait. "
               "The second error is treating 2030/2035 as the schedule rather than the "
               "ceiling: your data lifetimes are the schedule; the regulation is only "
               "the latest possible completion date."),
        s3_t="What each wave contains",
        s3_p=("Wave one is external-facing key establishment on services carrying "
              "long-lived secrets — the hybrid groups exist for exactly this, on "
              "standard software, with measurable negotiation share. Wave two is "
              "internal high-value flows: VPNs, site-to-site links, backup "
              "replication. Wave three is the certificate and signature estate — "
              "internal PKI re-issuance, code signing, which has the 2031 federal "
              "horizon as its reference. Wave four is the long tail: embedded devices, "
              "legacy applications, vendor-blocked items — the items whose sequencing "
              "was decided in the inventory's vendor-conversation list, not by the "
              "roadmap."),
        s3_p2=("Every wave carries the same gates: a dry-run environment where the new "
               "mechanism is proven; a rollback path — hybrid deployment exists "
               "precisely so that compatibility is never a bet; and a metric — "
               "negotiation share, certificate counts re-issued, flows migrated — "
               "that tells you the wave actually happened rather than was announced."),
        s4_t="What breaks roadmaps, from the record",
        s4_p=("The failure modes are documented and repetitive. Discovery treated as a "
              "one-time project — the estate keeps changing, so the inventory must be "
              "a process. Size assumptions: ML-KEM ciphertexts and ML-DSA signatures "
              "are larger than classical counterparts, and handshakes, tokens, "
              "headers and database columns sized for RSA-era parameters fail in "
              "annoying, scattered ways. Vendor dependencies discovered late — the "
              "appliance that cannot be re-keyed belongs in wave one of vendor "
              "conversations, not wave four of engineering. And unvalidated "
              "« completion »: a migration is done when the negotiation logs say the "
              "new mechanisms carry the traffic, not when the project plan says so."),
        neighbors=[("hub", "Post-Quantum Readiness"),
                   ("finserv", "PQC readiness for financial services"),
                   ("cloud", "Cloud post-quantum implementations, compared")],
        sources=[
            ("NIST IR 8547 (final)", "The transition structure the roadmap follows",
             "https://csrc.nist.gov/pubs/ir/8547/final"),
            ("Executive Order 14412 (June 22, 2026)", "The dated federal version",
             "https://www.federalregister.gov/executive-order/14412"),
            ("CNSA 2.0", "National security systems acquisition requirements",
             "https://www.nsa.gov/"),
        ],
    ),
    "fr": dict(
        title="Construire une feuille de route de migration post-quantique réaliste",
        claim=("Une feuille de route qui survit au contact de la réalité séquence par "
               "exposition et durée de vie des données, budgète les dépendances "
               "fournisseurs et planifie la validation avant la production."),
        s1_t="Les phases que les régulateurs décrivent réellement",
        s1_p=("Les orientations publiées convergent vers la même forme. D'abord la "
              "découverte : l'inventaire cryptographique — ce qui est utilisé, où, "
              "protégeant quoi. Ensuite la priorisation : classer par exposition, "
              "durée de vie des données et difficulté de remplacement, pas par mode "
              "algorithmique. Puis la remédiation par vagues : les secrets "
              "longues-durée à haute exposition en premier. Enfin la validation : "
              "prouver que les nouveaux mécanismes fonctionnent avant que la "
              "production en dépende. NIST IR 8547 structure le volet normes ; le "
              "décret exécutif américain donne aux agences fédérales la version datée "
              "— établissement de clé pour les actifs de haute valeur fin 2030, "
              "signatures fin 2031, migration complète 2035."),
        s1_p2=("Remarquez ce qui manque dans toutes les versions officielles : "
               "l'exigence que tout soit post-quantique immédiatement. La feuille de "
               "route est un document de séquençage ; sa valeur est de rendre les "
               "contraintes explicites au lieu de les découvrir en plein projet."),
        s2_t="Les axes de priorisation qui tiennent",
        s2_p=("Classez les dépendances sur trois axes et laissez le classement faire "
              "l'argumentation. Exposition : joignable-et-enregistrable bat isolé. "
              "Durée de vie des données : les secrets de vingt ans passent devant les "
              "jetons de session. Difficulté de remplacement : un changement de "
              "configuration ce trimestre bat un remplacement matériel en 2028. "
              "L'intersection des trois donne l'ordre des vagues — et produit les "
              "deux listes dont chaque programme a besoin : la première vague "
              "(grande exposition, longue durée, remplacement facile), et la liste "
              "des conversations fournisseurs (tout élevé, remplacement difficile), "
              "qui part à l'achat maintenant parce que les cycles matériels sont le "
              "délai le plus long du programme."),
        s2_p2=("L'erreur de séquençage commune est l'inverse : commencer par "
               "l'irrelevant-facile (rotation de certificats courts que personne "
               "n'enregistre) parce que ça montre du mouvement, pendant que les flux "
               "enregistrés de longue durée attendent. La deuxième erreur est de "
               "traiter 2030/2035 comme le calendrier plutôt que comme le plafond : "
               "vos durées de vie des données sont le calendrier ; la réglementation "
               "n'est que la date d'achèvement la plus tardive possible."),
        s3_t="Ce que chaque vague contient",
        s3_p=("La vague un est l'établissement de clé tourné vers l'extérieur sur les "
              "services portant des secrets de longue durée — les groupes hybrides "
              "existent exactement pour cela, sur logiciel standard, avec une part de "
              "négociation mesurable. La vague deux est les flux internes de haute "
              "valeur : VPN, liens site-à-site, réplication de sauvegardes. La vague "
              "trois est le parc certificats et signatures — réémission de la PKI "
              "interne, signature de code, qui a l'horizon fédéral 2031 comme "
              "référence. La vague quatre est la longue traîne : équipements "
              "embarqués, applications héritées, éléments bloqués par les "
              "fournisseurs — les éléments dont le séquençage a été décidé dans la "
              "liste des conversations fournisseurs de l'inventaire, pas par la "
              "feuille de route."),
        s3_p2=("Chaque vague porte les mêmes portes : un environnement de répétition "
               "où le nouveau mécanisme est prouvé ; un chemin de retour arrière — "
               "le déploiement hybride existe précisément pour que la compatibilité "
               "ne soit jamais un pari ; et une métrique — part de négociation, "
               "certificats réémis, flux migrés — qui dit que la vague a réellement "
               "eu lieu plutôt qu'annoncée."),
        s4_t="Ce qui casse les feuilles de route, au vu du registre",
        s4_p=("Les modes d'échec sont documentés et répétitifs. La découverte traitée "
              "en projet ponctuel — le parc change sans cesse, l'inventaire doit être "
              "un processus. Les hypothèses de taille : textes chiffrés ML-KEM et "
              "signatures ML-DSA sont plus grands que leurs équivalents classiques, "
              "et poignées de main, jetons, en-têtes et colonnes de base de données "
              "dimensionnés pour l'ère RSA échouent de façon dispersée et agaçante. "
              "Les dépendances fournisseurs découvertes tard — l'appliance qu'on ne "
              "peut pas re-cléer appartient à la vague un des conversations "
              "fournisseurs, pas à la vague quatre de l'ingénierie. Et l'« achèvement » "
              "non validé : une migration est faite quand les journaux de négociation "
              "disent que les nouveaux mécanismes portent le trafic, pas quand le plan "
              "project le dit."),
        neighbors=[("hub", "Préparation post-quantique"),
                   ("finserv", "Préparation PQC des services financiers"),
                   ("cloud", "Implémentations post-quantiques du cloud, comparées")],
        sources=[
            ("NIST IR 8547 (final)", "La structure de transition que suit la feuille de route",
             "https://csrc.nist.gov/pubs/ir/8547/final"),
            ("Décret exécutif 14412 (22 juin 2026)", "La version fédérale datée",
             "https://www.federalregister.gov/executive-order/14412"),
            ("CNSA 2.0", "Exigences d'acquisition des systèmes de sécurité nationale",
             "https://www.nsa.gov/"),
        ],
    ),
}

PQC_PAGES["ai"] = {
    "en": dict(
        title="AI-assisted cryptanalysis and the quantum threat are not the same thing",
        claim=("What was actually announced in December 2026, in the words of the "
               "organizations that announced it — and the three distinctions every "
               "briefing must keep straight."),
        s1_t="What was actually said",
        s1_p=("On December 2, 2026, the NSA advised owners and operators of national "
              "security systems to immediately accelerate their transition to "
              "post-quantum cryptography, and — jointly with CISA and the Office of "
              "the National Cyber Director — stated that recent AI-enabled discoveries "
              "do not present an immediate threat to encryption in current use. On "
              "December 5, OpenAI and Anthropic explained the origin: researchers at "
              "both companies, while testing unreleased AI models, separately found "
              "weaknesses in some of the cryptography that protects the internet."),
        s1_p2=("The joint statement is unusually specific about what the findings are "
               "not: they are weaknesses in the underlying mathematics that have "
               "always existed; they do not affect NIST's post-quantum standards, "
               "which rely on different mathematics; they are not an immediate threat "
               "to the public. The companies reported the findings to the U.S. "
               "government, restricted access to them, tightened security around their "
               "most capable models, and declined to publish methods or timelines. "
               "The December 2 government announcement referenced these disclosures "
               "without detailing them."),
        s2_t="The three distinctions to keep straight",
        s2_p=("First: a weakness disclosed is not a break demonstrated. No working "
              "attack on deployed cryptography was published, and none of the "
              "statements claims one. Second: AI-assisted cryptanalysis is classical — "
              "it concerns the mathematics protecting today's systems, not a property "
              "of quantum computers, and it is precisely the class of risk the "
              "post-quantum standards were designed to sidestep. Third: urgency is "
              "about the response, not the threat level — the U.S. government's "
              "position is that migration work planned for later should start now, "
              "not that today's protections have failed."),
        s2_p2=("Blending these three into « AI has broken encryption » is the most "
               "common distortion of the December 2026 events, and it damages "
               "credibility in both directions — panic now, complacency later when "
               "the panic proves exaggerated."),
        s3_t="What an organization should conclude",
        s3_p=("The operational conclusions are concrete: adversaries were already able "
              "to record encrypted traffic, and the disclosures add no capability "
              "they lacked — but they do justify less slack in the migration "
              "schedule. Both announcing companies accelerated their own internal "
              "migrations to the first half of 2027, with critical systems earlier; "
              "that is the reference pace set by organizations with full engineering "
              "resources."),
        s3_p2=("For a typical enterprise, the honest reading is: keep the 2030-2035 "
               "regulatory horizons the floor, treat your data lifetimes as the real "
               "constraint, and start the inventory now — because the part of the "
               "transition that takes years is the part that cannot be compressed "
               "later."),
        neighbors=[("hub", "Post-Quantum Readiness"),
                   ("standards", "The NIST post-quantum standards, explained"),
                   ("timeline", "The post-quantum calendar: every date that matters, from one page")],
        sources=[
            ("NSA advisory (December 2, 2026)", "The acceleration call, in its own words",
             "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation"),
            ("OpenAI / Anthropic joint statement (December 5, 2026)", "The disclosures and their limits",
             "https://openai.com/"),
            ("UK NCSC statement (December 2026)", "The urgent-action echo",
             "https://www.ncsc.gov.uk/news/"),
        ],
    ),
    "fr": dict(
        title="La cryptanalyse assistée par IA et la menace quantique ne sont pas la même chose",
        claim=("Ce qui a réellement été annoncé en décembre 2026, dans les mots des "
               "organisations qui l'ont annoncé — et les trois distinctions que tout "
               "briefing doit garder droites."),
        s1_t="Ce qui a réellement été dit",
        s1_p=("Le 2 décembre 2026, la NSA a conseillé aux propriétaires et opérateurs "
              "de systèmes de sécurité nationale d'accélérer immédiatement leur "
              "transition vers la cryptographie post-quantique, et — conjointement "
              "avec la CISA et l'Office of the National Cyber Director — a déclaré "
              "que les récentes découvertes assistées par IA ne présentent pas de "
              "menace immédiate pour le chiffrement en usage courant. Le 5 décembre, "
              "OpenAI et Anthropic ont expliqué l'origine : leurs chercheurs, en "
              "testant des modèles d'IA non publiés, ont séparément trouvé des "
              "faiblesses dans une partie de la cryptographie qui protège l'internet."),
        s1_p2=("La déclaration conjointe est inhabituellement précise sur ce que les "
               "résultats ne sont pas : ce sont des faiblesses des mathématiques "
               "sous-jacentes qui ont toujours existé ; elles n'affectent pas les "
               "normes post-quantiques du NIST, qui reposent sur d'autres "
               "mathématiques ; elles ne constituent pas une menace immédiate pour "
               "le public. Les entreprises ont transmis les résultats au gouvernement "
               "américain, en ont restreint l'accès, ont renforcé la sécurité autour "
               "de leurs modèles les plus capables et refusé de publier méthodes ou "
               "calendriers. L'annonce gouvernementale du 2 décembre y faisait "
               "référence sans les détailler."),
        s2_t="Les trois distinctions à garder droites",
        s2_p=("Premièrement : une faiblesse divulguée n'est pas un cassage "
              "démontré. Aucune attaque fonctionnelle contre la cryptographie déployée "
              "n'a été publiée, et aucune des déclarations n'en revendique une. "
              "Deuxièmement : la cryptanalyse assistée par IA est classique — elle "
              "concerne les mathématiques qui protètent les systèmes actuels, pas une "
              "propriété des ordinateurs quantiques, et elle est précisément la classe "
              "de risque que les normes post-quantiques ont été conçues pour éviter. "
              "Troisièmement : l'urgence porte sur la réponse, pas sur le niveau de "
              "menace — la position du gouvernement américain est que le travail de "
              "migration prévu pour plus tard doit commencer maintenant, pas que les "
              "protections actuelles ont échoué."),
        s2_p2=("Fusionner ces trois distinctions en « l'IA a cassé le chiffrement » "
               "est la distorsion la plus courante des événements de décembre 2026, "
               "et elle abîme la crédibilité dans les deux sens — panique maintenant, "
               "complaisance ensuite quand la panique se révèle exagérée."),
        s3_t="Ce qu'une organisation doit en conclure",
        s3_p=("Les conclusions opérationnelles sont concrètes : les adversaires "
              "pouvaient déjà enregistrer le trafic chiffré, et les divulgations "
              "n'ajoutent aucune capacité qui leur manquait — mais elles justifient "
              "moins de mou dans le calendrier de migration. Les deux entreprises "
              "annonçantes ont accéléré leurs propres migrations internes au premier "
              "semestre 2027, les systèmes critiques avant ; c'est le rythme de "
              "référence fixé par des organisations aux ressources d'ingénierie "
              "complètes."),
        s3_p2=("Pour une entreprise type, la lecture honnête est : garder les horizons "
               "réglementaires 2030-2035 comme plancher, traiter vos durées de vie des "
               "données comme la vraie contrainte, et démarrer l'inventaire "
               "maintenant — parce que la partie de la transition qui prend des "
               "années est celle qu'on ne peut pas comprimer ensuite."),
        neighbors=[("hub", "Préparation post-quantique"),
                   ("standards", "Les normes post-quantiques du NIST, expliquées"),
                   ("timeline", "Le calendrier post-quantique : toutes les dates qui comptent, sur une page")],
        sources=[
            ("Avis NSA (2 décembre 2026)", "L'appel à l'accélération, dans ses propres mots",
             "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation"),
            ("Déclaration conjointe OpenAI / Anthropic (5 décembre 2026)", "Les divulgations et leurs limites",
             "https://openai.com/"),
            ("Déclaration du NCSC britannique (décembre 2026)", "L'écho de l'action urgente",
             "https://www.ncsc.gov.uk/news/"),
        ],
    ),
}
PQC_PAGES["algorithms"] = {
    "en": dict(
        title="Inside the standardized algorithms: parameters, sizes and the validation reality",
        claim=("ML-KEM, ML-DSA and SLH-DSA are no longer names in a paper — they are "
               "parameter sets, byte counts and measured handshake costs. This page is "
               "the engineering view."),
        s1_t="Three families, parameterized for different jobs",
        s1_p=("Each finalized standard defines not one algorithm but a small set of "
              "parameterizations. ML-KEM (FIPS 203) comes as ML-KEM-512, ML-KEM-768 and "
              "ML-KEM-1024, at security levels roughly matching AES-128, AES-192 and "
              "AES-256; NIST's guidance treats ML-KEM-768 as the default choice for key "
              "establishment. ML-DSA (FIPS 204) comes as ML-DSA-44, ML-DSA-65 and "
              "ML-DSA-87; ML-DSA-65 sits at the 128-bit security level. SLH-DSA (FIPS "
              "205) offers small and fast parameter sets — SLH-DSA-128s and 128f among "
              "them — with the size/speed tradeoff running in opposite directions."),
        s1_p2=("The parameter choice is an engineering decision, not a compliance "
               "checkbox: it fixes your key sizes, your signature sizes and your CPU "
               "cost. A device profile that can absorb an ML-DSA-65 signature will not "
               "necessarily absorb SLH-DSA, and a low-MTU link that tolerates an "
               "ML-KEM-768 handshake may struggle with ML-KEM-1024. Choosing the "
               "parameter set is one of the first concrete rows in a cryptographic "
               "inventory."),
        s2_t="What the sizes actually are",
        s2_p=("The numbers are public and stable. An ML-KEM-768 encapsulation key is "
              "1,184 bytes and a ciphertext 1,088 bytes, against 32 bytes for an X25519 "
              "key or an ECDH share. An ML-DSA-65 public key is 1,952 bytes and a "
              "signature about 3,309 bytes, against roughly 64 bytes for an Ed25519 "
              "signature or 70-odd for ECDSA on P-256. SLH-DSA at the 128-small "
              "setting still spends 7,856 bytes per signature. These sizes are the "
              "physics of the new algorithms — the security comes from structures with "
              "real length."),
        s2_p2=("In TLS 1.3 the dominant hybrid group, X25519MLKEM768, produces a "
               "key-exchange message of roughly 1,200 bytes, and the heavier "
               "SecP384r1MLKEM1024 hybrid about 1,700 bytes, per OpenSSL's own group "
               "documentation. The web absorbs this: handshakes complete in the same "
               "round trips, and measurements from the large rollouts show the CPU "
               "cost is comparable to classical ECDH for the standard hybrids. Where "
               "the sizes bite hardest is everywhere the web's assumptions do not hold "
               "— VPN concentrators on constrained links, embedded and IoT channels, "
               "DNSSEC records, smart-card and HSM storage, and any protocol with "
               "strict message limits."),
        s3_t="Designed safety properties worth knowing",
        s3_p=("ML-KEM inherits a deliberately defensive design: on a malformed or "
              "tampered ciphertext, decapsulation does not raise an error — it returns "
              "a pseudorandom secret, so an attacker learns nothing from the failure "
              "mode. This « implicit rejection » behavior is in the standard itself, "
              "and it matters operationally: an implementation that fails loudly on "
              "bad ciphertext is not just non-conformant, it is an oracle — the kind of "
              "observable difference that side-channel attacks feed on."),
        s3_p2=("The hybrid constructions add a second safety property: in "
               "X25519MLKEM768 the session stays secret unless both the classical and "
               "the post-quantum legs fall — the design rationale behind regulators "
               "and vendors converging on hybrids for this phase of the transition. "
               "And SLH-DSA remains the conservative hedge: its security rests only "
               "on hash-function assumptions, which is why it exists at all, and why "
               "it earns its size."),
        s4_t="Supported, validated, certified — three different states",
        s4_p=("The distinction decides procurement. « Supported » means an "
              "implementation exists in a mainstream library: OpenSSL 3.5, an LTS "
              "release supported to April 2030, ships ML-KEM, ML-DSA and SLH-DSA in "
              "its default provider and made X25519MLKEM768 the first group in its "
              "default TLS list. « Validated » means the module passed the "
              "Cryptographic Module Validation Program: the OpenSSL FIPS Provider "
              "received its FIPS 140-3 certificate — number 5586, issued November 13, "
              "2026 — with the post-quantum algorithms on its approved list. « Widely "
              "validated » is a third thing entirely: as of early December 2026, only "
              "a small minority of active CMVP certificates approve ML-KEM or ML-DSA "
              "— most modules in the program still predate the standards."),
        s4_p2=("The procurement question that follows: for any given product claim, "
               "which module holds the algorithm, what is its certificate number, and "
               "is the algorithm in the default path or behind a flag. A logo on a "
               "press release answers none of the three."),
        neighbors=[("standards", "The NIST post-quantum standards, explained"),
                   ("tutorial", "A post-quantum TLS lab you can run this week"),
                   ("cloud", "Cloud post-quantum implementations, compared")],
        sources=[
            ("FIPS 203 (final)", "ML-KEM parameters and sizes",
             "https://csrc.nist.gov/pubs/fips/203/final"),
            ("FIPS 204 (final)", "ML-DSA parameters and sizes",
             "https://csrc.nist.gov/pubs/fips/204/final"),
            ("FIPS 205 (final)", "SLH-DSA parameters and sizes",
             "https://csrc.nist.gov/pubs/fips/205/final"),
            ("OpenSSL 3.5 documentation", "The TLS group list and hybrid sizes",
             "https://docs.openssl.org/3.5/"),
        ],
    ),
    "fr": dict(
        title="À l'intérieur des algorithmes normalisés : paramètres, tailles et réalité de la validation",
        claim=("ML-KEM, ML-DSA et SLH-DSA ne sont plus des noms dans un article — ce "
               "sont des jeux de paramètres, des comptages d'octets et des coûts "
               "mesurés. Cette page est la vue ingénierie."),
        s1_t="Trois familles, paramétrées pour des tâches différentes",
        s1_p=("Chaque norme finalisée définit non pas un algorithme mais un petit jeu "
              "de paramétrages. ML-KEM (FIPS 203) existe en ML-KEM-512, ML-KEM-768 et "
              "ML-KEM-1024, à des niveaux de sécurité correspondant grossièrement à "
              "AES-128, AES-192 et AES-256 ; l'orientation du NIST traite ML-KEM-768 "
              "comme le choix par défaut pour l'établissement de clé. ML-DSA (FIPS 204) "
              "existe en ML-DSA-44, ML-DSA-65 et ML-DSA-87 ; ML-DSA-65 se situe au "
              "niveau de sécurité 128 bits. SLH-DSA (FIPS 205) offre des jeux petits "
              "et rapides — SLH-DSA-128s et 128f notamment — le compromis taille/vitesse "
              "courant dans des directions opposées."),
        s1_p2=("Le choix des paramètres est une décision d'ingénierie, pas une case de "
               "conformité : il fixe vos tailles de clés, vos tailles de signatures et "
               "votre coût CPU. Un profil d'équipement qui absorbe une signature "
               "ML-DSA-65 n'absorbera pas nécessairement SLH-DSA, et un lien à faible "
               "MTU qui tolère une poignée de main ML-KEM-768 peut peiner avec "
               "ML-KEM-1024. Choisir le jeu de paramètres est l'une des premières "
               "lignes concrètes d'un inventaire cryptographique."),
        s2_t="Ce que sont réellement les tailles",
        s2_p=("Les chiffres sont publics et stables. Une clé d'encapsulation ML-KEM-768 "
              "fait 1 184 octets et un texte chiffré 1 088 octets, contre 32 octets "
              "pour une clé X25519 ou un partage ECDH. Une clé publique ML-DSA-65 fait "
              "1 952 octets et une signature environ 3 309 octets, contre environ "
              "64 octets pour une signature Ed25519 ou quelque 70 pour ECDSA sur "
              "P-256. SLH-DSA au réglage 128-small dépense encore 7 856 octets par "
              "signature. Ces tailles sont la physique des nouveaux algorithmes — la "
              "sécurité vient de structures à vraie longueur."),
        s2_p2=("En TLS 1.3, le groupe hybride dominant, X25519MLKEM768, produit un "
               "message d'échange de clé d'environ 1 200 octets, et le plus lourd "
               "SecP384r1MLKEM1024 environ 1 700 octets, selon la documentation des "
               "groupes d'OpenSSL lui-même. Le web l'absorbe : les poignées de main se "
               "complètent dans les mêmes allers-retours, et les mesures des grands "
               "déploiements montrent un coût CPU comparable à l'ECDH classique pour "
               "les hybrides standards. Là où les tailles mordent le plus dur, c'est "
               "partout où les hypothèses du web ne tiennent pas — concentrateurs VPN "
               "sur liens contraints, canaux embarqués et IoT, enregistrements DNSSEC, "
               "stockage cartes à puce et HSM, et tout protocole aux limites de "
               "message strictes."),
        s3_t="Des propriétés de sûreté conçues, bonnes à connaître",
        s3_p=("ML-KEM hérite d'une conception volontairement défensive : sur un texte "
              "chiffré malformé ou falsifié, la décapsulation ne lève pas d'erreur — "
              "elle retourne un secret pseudorandom, si un attaquant n'apprend rien du "
              "mode d'échec. Ce comportement de « rejet implicite » est dans la norme "
              "elle-même, et il compte opérationnellement : une implémentation qui "
              "échoue bruyamment sur un mauvais texte chiffré n'est pas seulement non "
              "conforme, c'est un oracle — le type de différence observable dont les "
              "attaques par canal auxiliaire se nourrissent."),
        s3_p2=("Les constructions hybrides ajoutent une seconde propriété de sûreté : "
               "dans X25519MLKEM768, la session reste secrète sauf si les deux jambes, "
               "classique et post-quantique, tombent — la rationale de conception derrière "
               "la convergence des régulateurs et des fournisseurs sur les hybrides "
               "pour cette phase de la transition. Et SLH-DSA reste le pari "
               "conservateur : sa sécurité ne repose que sur des hypothèses de "
               "fonction de hachage, c'est pourquoi il existe, et pourquoi il mérite "
               "sa taille."),
        s4_t="Pris en charge, validé, certifié — trois états différents",
        s4_p=("La distinction décide de l'achat. « Pris en charge » signifie qu'une "
              "implémentation existe dans une bibliothèque majeure : OpenSSL 3.5, une "
              "version LTS soutenue jusqu'en avril 2030, livre ML-KEM, ML-DSA et "
              "SLH-DSA dans son fournisseur par défaut et a fait de X25519MLKEM768 le "
              "premier groupe de sa liste TLS par défaut. « Validé » signifie que le "
              "module a passé le Cryptographic Module Validation Program : le OpenSSL "
              "FIPS Provider a reçu son certificat FIPS 140-3 — numéro 5586, délivré "
              "le 13 novembre 2026 — avec les algorithmes post-quantiques sur sa "
              "liste approuvée. « Largement validé » est autre chose : début décembre "
              "2026, seule une petite minorité des certificats CMVP actifs approuvent "
              "ML-KEM ou ML-DSA — la plupart des modules du programme prédatent les "
              "normes."),
        s4_p2=("La question d'achat qui s'ensuit : pour toute revendication produit, "
               "quel module porte l'algorithme, quel est son numéro de certificat, et "
               "l'algorithme est-il dans le chemin par défaut ou derrière un drapeau. "
               "Un logo sur un communiqué de presse ne répond à aucune des trois."),
        neighbors=[("standards", "Les normes post-quantiques du NIST, expliquées"),
                   ("tutorial", "Un laboratoire TLS post-quantique à exécuter cette semaine"),
                   ("cloud", "Implémentations post-quantiques du cloud, comparées")],
        sources=[
            ("FIPS 203 (final)", "Paramètres et tailles ML-KEM",
             "https://csrc.nist.gov/pubs/fips/203/final"),
            ("FIPS 204 (final)", "Paramètres et tailles ML-DSA",
             "https://csrc.nist.gov/pubs/fips/204/final"),
            ("FIPS 205 (final)", "Paramètres et tailles SLH-DSA",
             "https://csrc.nist.gov/pubs/fips/205/final"),
            ("Documentation OpenSSL 3.5", "La liste des groupes TLS et les tailles hybrides",
             "https://docs.openssl.org/3.5/"),
        ],
    ),
}

PQC_PAGES["regulatory"] = {
    "en": dict(
        title="Beyond Washington: the post-quantum regulatory landscape in Europe and elsewhere",
        claim=("The December 2026 American push is the loudest signal, but it is not "
               "the only clock running: the European Union, Germany, France and the "
               "United Kingdom have all published their own dates — and the dates "
               "rhyme."),
        s1_t="Why a second clock matters",
        s1_p=("Most of the December 2026 reporting is American: the NSA/CISA/ONCD "
              "call, the eight-company statement, the federal Executive Order. But an "
              "operator in Paris, Frankfurt or London is not waiting on Washington. "
              "European institutions have published their own transition documents — "
              "earlier in some cases, with dates that converge on the same 2030-2035 "
              "window. For any organization operating across jurisdictions, the "
              "practical consequence is good news: the planning is the same plan, and "
              "it can be justified to any of these regulators with documents they "
              "wrote themselves."),
        s1_p2=("This page collects what each non-US authority has actually put in "
               "writing. The rules of the center apply: published documents only, no "
               "paraphrase presented as a quote, and the distinction between binding "
               "law, recommendation and position always kept visible."),
        s2_t="The European Union: a recommendation, a joint roadmap, and sector law",
        s2_p=("The European Commission adopted a Recommendation on a coordinated "
              "implementation roadmap for the transition to post-quantum cryptography "
              "on April 11, 2024, asking Member States to build national strategies "
              "with clear milestones. A joint EU roadmap followed with Member State "
              "agreement — reported as agreed in June 2025 — setting the end of 2030 "
              "for high-risk use cases and 2035 for the rest, the horizon the center's "
              "timeline page already carries. A recommendation is not legislation; its "
              "force comes from the institutions that implement it and the "
              "procurement that follows it."),
        s2_p2=("Around the recommendation sits law that binds regardless of quantum "
               "policy: the NIS2 directive, applicable since October 2024, makes "
               "energy, health, banking, transport and digital infrastructure "
               "operators « essential entities » with explicit risk-management duties "
               "that include cryptography; and the Cyber Resilience Act's main "
               "obligations for products with digital elements phase in from December "
               "2027, with supporting acts still being written. Post-quantum migration "
               "is how a NIS2-conformant cryptography story looks in the 2027-2030 "
               "control window — regulators will not ask « is it quantum-safe » as a "
               "courtesy question."),
        s3_t="Germany: the BSI guideline with dates",
        s3_p=("Germany's BSI has published post-quantum migration guidance since "
              "2020, updated repeatedly, and in October 2026 the German authorities "
              "issued a national migration guideline that puts structure on the "
              "calendar: cryptographic inventories by 2026, migration of high-risk "
              "systems by the end of 2030, and the broader transition largely "
              "complete by 2035. The guideline explicitly endorses hybrid key "
              "exchange as an acceptable step, the same construction the browser and "
              "cloud rollouts standardized."),
        s3_p2=("For operators of critical infrastructure, the context is the "
               "BSI-Kritis relationship — the sector rules already in force under "
               "the BSI Act. The German reading of the calendar is the strictest "
               "published outside the United States, and it matters beyond Germany "
               "because German critical-infrastructure customers propagate "
               "requirements to their supply chains."),
        s4_t="France and the United Kingdom: the national positions",
        s4_p=("France's ANSSI has recommended hybridization during the transition "
              "since its 2022 position on post-quantum cryptography, and published "
              "concrete migration guidance for operators; the French calendar "
              "references the same European horizon. The United Kingdom's NCSC — "
              "whose December 2026 statement called for urgent action with "
              "highest-priority items by January 1, 2031 — has carried post-quantum "
              "migration in its national cryptography guidance since the 2023 "
              "milestones. None of these documents imposes a deadline on the general "
              "enterprise; all of them make the inventory-and-prioritize posture the "
              "measurable expectation. The dates rhyme because they follow the same "
              "NIST horizon — and that is the practical gift: one plan satisfies "
              "every clock."),
        neighbors=[("timeline", "The post-quantum calendar: every date that matters, from one page"),
                   ("hub", "Post-Quantum Readiness"),
                   ("energy", "Energy and critical infrastructure: post-quantum on fifteen-year lifecycles")],
        sources=[
            ("European Commission Recommendation, April 11, 2024", "The coordinated roadmap request",
             "https://digital-strategy.ec.europa.eu/"),
            ("BSI migration guideline (October 2026)", "Inventories by 2026, high-risk by 2030, rest by 2035",
             "https://www.bsi.bund.de/"),
            ("ANSSI position on post-quantum cryptography", "Hybridization during transition",
             "https://cyber.gouv.fr/"),
            ("NCSC post-quantum guidance", "UK milestones and the 2031 priority deadline",
             "https://www.ncsc.gov.uk/"),
        ],
    ),
    "fr": dict(
        title="Au-delà de Washington : le paysage réglementaire post-quantique en Europe et ailleurs",
        claim=("La poussée américaine de décembre 2026 est le signal le plus fort, mais "
               "ce n'est pas la seule horloge qui tourne : l'Union européenne, "
               "l'Allemagne, la France et le Royaume-Uni ont tous publié leurs "
               "propres dates — et les dates se répondent."),
        s1_t="Pourquoi une seconde horloge compte",
        s1_p=("L'essentiel du reportage de décembre 2026 est américain : l'appel "
              "NSA/CISA/ONCD, la déclaration des huit entreprises, le décret exécutif "
              "fédéral. Mais un opérateur à Paris, Francfort ou Londres n'attend pas "
              "Washington. Les institutions européennes ont publié leurs propres "
              "documents de transition — plus tôt dans certains cas, avec des dates "
              "qui convergent vers la même fenêtre 2030-2035. Pour toute organisation "
              "opérant sur plusieurs juridictions, la conséquence pratique est une "
              "bonne nouvelle : la planification est la même, et elle peut être "
              "justifiée auprès de chacun de ces régulateurs avec des documents "
              "qu'ils ont écrits eux-mêmes."),
        s1_p2=("Cette page recueille ce que chaque autorité non-américaine a "
               "réellement mis par écrit. Les règles du centre s'appliquent : "
               "documents publiés seulement, aucune paraphrase présentée comme "
               "citation, et la distinction entre loi contraignante, recommandation "
               "et position toujours visible."),
        s2_t="L'Union européenne : une recommandation, une feuille de route commune et le droit sectoriel",
        s2_p=("La Commission européenne a adopté le 11 avril 2024 une recommandation "
              "sur une feuille de route de mise en œuvre coordonnée pour la transition "
              "vers la cryptographie post-quantique, demandant aux États membres "
              "d'élaborer des stratégies nationales à jalons clairs. Une feuille de "
              "route conjointe de l'UE a suivi avec l'accord des États membres — "
              "rapportée comme convenue en juin 2025 — fixant la fin 2030 pour les cas "
              "d'usage à haut risque et 2035 pour le reste, l'horizon que la page "
              "calendrier de ce centre porte déjà. Une recommandation n'est pas une "
              "législation ; sa force vient des institutions qui l'implémentent et "
              "des achats qui la suivent."),
        s2_p2=("Autour de la recommandation siège un droit qui lie indépendamment de "
               "la politique quantique : la directive NIS2, applicable depuis octobre "
               "2024, fait des opérateurs d'énergie, de santé, de banque, de transport "
               "et d'infrastructure numérique des « entités essentielles » avec des "
               "devoirs explicites de gestion des risques incluant la cryptographie ; "
               "et les obligations principales du Cyber Resilience Act pour les "
               "produits à éléments numériques entrent en vigueur à partir de "
               "décembre 2027, les actes d'application étant encore écrits. La "
               "migration post-quantique est ce que ressemble une histoire de "
               "cryptographie conforme NIS2 dans la fenêtre de contrôle 2027-2030 — "
               "les régulateurs ne demanderont pas « est-ce quantique-sûr » par "
               "politesse."),
        s3_t="L'Allemagne : la ligne directrice du BSI, avec des dates",
        s3_p=("Le BSI allemand publie des orientations de migration post-quantique "
              "depuis 2020, actualisées à plusieurs reprises, et en octobre 2026 les "
              "autorités allemandes ont publié une ligne directrice nationale de "
              "migration qui met de la structure sur le calendrier : inventaires "
              "cryptographiques d'ici 2026, migration des systèmes à haut risque "
              "d'ici fin 2030, et l'essentiel de la transition largement achevé en "
              "2035. La ligne directrice approuve explicitement l'échange de clés "
              "hybride comme étape acceptable — la même construction que les "
              "déploiements navigateurs et cloud ont standardisée."),
        s3_p2=("Pour les opérateurs d'infrastructures critiques, le contexte est la "
               "relation BSI-Kritis — les règles sectorielles déjà en vigueur sous la "
               "loi BSI. La lecture allemande du calendrier est la plus stricte "
               "publiée hors des États-Unis, et elle compte au-delà de l'Allemagne "
               "parce que les clients allemands d'infrastructures critiques "
               "propagent les exigences à leurs chaînes d'approvisionnement."),
        s4_t="La France et le Royaume-Uni : les positions nationales",
        s4_p=("L'ANSSI française recommande l'hybridation pendant la transition "
              "depuis sa position de 2022 sur la cryptographie post-quantique, et a "
              "publié des orientations de migration concrètes pour les opérateurs ; "
              "le calendrier français référence le même horizon européen. Le NCSC "
              "britannique — dont la déclaration de décembre 2026 appelait à l'action "
              "urgente avec les éléments prioritaires au 1er janvier 2031 — porte la "
              "migration post-quantique dans ses orientations nationales depuis les "
              "jalons de 2023. Aucun de ces documents n'impose d'échéance à "
              "l'entreprise en général ; tous font de la posture "
              "inventaire-et-prioriser l'attente mesurable. Les dates se répondent "
              "parce qu'elles suivent le même horizon NIST — et c'est le cadeau "
              "pratique : un plan satisfait toutes les horloges."),
        neighbors=[("timeline", "Le calendrier post-quantique : toutes les dates qui comptent, sur une page"),
                   ("hub", "Préparation post-quantique"),
                   ("energy", "Énergie et infrastructures critiques : le post-quantique sur des cycles de vie de quinze ans")],
        sources=[
            ("Recommandation de la Commission européenne, 11 avril 2024", "La demande de feuille de route coordonnée",
             "https://digital-strategy.ec.europa.eu/"),
            ("Ligne directrice de migration du BSI (octobre 2026)", "Inventaires d'ici 2026, haut risque 2030, le reste 2035",
             "https://www.bsi.bund.de/"),
            ("Position de l'ANSSI sur la cryptographie post-quantique", "L'hybridation pendant la transition",
             "https://cyber.gouv.fr/"),
            ("Orientations post-quantique du NCSC", "Jalons britanniques et échéance de priorité 2031",
             "https://www.ncsc.gov.uk/"),
        ],
    ),
}
PQC_PAGES["tutorial"] = {
    "en": dict(
        title="A post-quantum TLS lab you can run this week",
        claim=("Not a demo of ours — your own: OpenSSL 3.5 made a hybrid post-quantum key "
               "exchange the default, so a two-terminal experiment on hardware you "
               "already own shows exactly what the transition feels like."),
        s1_t="Check what you are actually running",
        s1_p=("The history matters for interpreting the answer: OpenSSL 3.5, released "
              "April 8, 2025 as an LTS release supported to April 2030, is the first "
              "version with ML-KEM, ML-DSA and SLH-DSA built into the default provider "
              "— and it put X25519MLKEM768 first in the default TLS 1.3 group list, so "
              "two OpenSSL 3.5 endpoints negotiate a hybrid post-quantum key exchange "
              "with zero configuration."),
        s1_p2=("Distributions matter more than you would like: Debian 13 and Ubuntu "
               "26.04 ship 3.5-series builds; Debian 12 and Ubuntu 24.04 still ship "
               "3.0-series OpenSSL, which has none of this. That gap — same hardware, "
               "different patch level — is a preview of what a cryptographic inventory "
               "finds across an estate."),
        s1_cmd="openssl version",
        s2_t="Watch a post-quantum handshake happen",
        s2_p=("The cleanest experiment needs two terminals. In one, start a test "
              "server; in the other, connect. The negotiated group line will name "
              "X25519MLKEM768 — one TLS 1.3 handshake where the session key is bound "
              "to both a classical and a lattice assumption. Repeat without the "
              "-groups flag and, on 3.5, you get the same outcome from the defaults."),
        s2_p2=("Against a real host you own, the same client command tells you whether "
               "that endpoint accepts the hybrid group today. Public scale examples "
               "exist: Cloudflare's edge and Google's load balancers accept "
               "X25519MLKEM768, which is how the large hybrid rollouts happened. One "
               "caution that this center repeats deliberately: a successful handshake "
               "on one path proves exactly that — one path. It says nothing about the "
               "rest of the estate, which is why the inventory comes before this page."),
        s2_cmds=[
            ("Terminal 1 — test server",
             "openssl s_server -accept 44330 -cert server.pem -key server.pem -groups X25519MLKEM768"),
            ("Terminal 2 — connect",
             "openssl s_client -connect localhost:44330 -groups X25519MLKEM768 -brief"),
            ("Or against a real host you own",
             "openssl s_client -connect host:443 -servername host -groups X25519MLKEM768 -brief"),
        ],
        s3_t="Generate the keys and look at the sizes",
        s3_p=("Two commands produce post-quantum keys on the spot, and a third shows "
              "what they look like. This is the moment the sizes from the algorithms "
              "page become concrete: a 1,184-byte encapsulation key, a signature "
              "counted in kilobytes rather than bytes. Then sign something and measure."),
        s3_p2=("The sizes are not trivia. Certificate chains, JWTs, code-signing "
               "manifests, DNSSEC records and HSM key slots were sized for a world of "
               "32-to-256-byte objects. Feeling the difference first-hand is the "
               "cheapest requirements-gathering exercise a migration team can run — "
               "it turns « PQC later » into a list of actual interfaces that need "
               "capacity checks."),
        s3_cmds=[
            ("Generate an ML-KEM keypair",
             "openssl genpkey -algorithm ML-KEM-768 -out mlkem.pem"),
            ("Generate an ML-DSA keypair",
             "openssl genpkey -algorithm ML-DSA-65 -out mldsa.pem"),
            ("Inspect the key material",
             "openssl pkey -in mldsa.pem -text -noout"),
        ],
        s4_t="What this experiment does not prove",
        s4_p=("Library support is not validation: the algorithms in the default "
              "provider are not FIPS 140-3 validated; the validated OpenSSL FIPS "
              "Provider received its certificate only in November 2026. A lab "
              "handshake is not a rollout: production brings certificates, HSMs, "
              "client heterogeneity, monitoring, and rollback. And OpenSSL's built-in "
              "set is not the whole algorithm zoo — the Open Quantum Safe project's "
              "oqs-provider remains the reference for the broader experimental set, "
              "including on OpenSSL 3.0 systems that cannot yet upgrade."),
        s4_p2=("The experiment's honest value is exactly this: it takes the transition "
               "out of the press-release register and into the engineering register. "
               "After an afternoon in this lab, the migration conversation in your "
               "organization has commands, sizes and observed handshakes in it — and "
               "every subsequent vendor claim can be tested with the same tools."),
        lab_note_k="Where Harch runs its own experiments",
        lab_note=("This tutorial covers the public OpenSSL path. The Harch "
                  "cryptographic laboratory — a separate, charter-governed repository "
                  "— keeps the branch's reproducible experiments and research notes, "
                  "including the factorization record and the quantum-threat material "
                  "cited by this center. It shares no code with the commercial "
                  "tools."),
        neighbors=[("algorithms", "Inside the standardized algorithms: parameters, sizes and the validation reality"),
                   ("cloud", "Cloud post-quantum implementations, compared"),
                   ("hub", "Post-Quantum Readiness")],
        sources=[
            ("OpenSSL 3.5 release notes (April 8, 2025)", "The default-provider algorithms and TLS group list",
             "https://docs.openssl.org/3.5/"),
            ("OpenSSL genpkey manual (3.5)", "ML-KEM and ML-DSA key generation",
             "https://docs.openssl.org/3.5/man1/openssl-genpkey/"),
            ("Open Quantum Safe project", "The broader experimental algorithm set",
             "https://openquantumsafe.org/"),
        ],
    ),
    "fr": dict(
        title="Un laboratoire TLS post-quantique à exécuter cette semaine",
        claim=("Pas une démonstration de notre cru — la vôtre : OpenSSL 3.5 a fait de "
               "l'échange de clés hybride post-quantique la valeur par défaut, donc une "
               "expérience à deux terminaux sur le matériel que vous possédez déjà "
               "montre exactement ce que la transition fait ressentir."),
        s1_t="Vérifiez ce que vous exécutez réellement",
        s1_p=("L'historique compte pour interpréter la réponse : OpenSSL 3.5, publié "
              "le 8 avril 2025 comme version LTS soutenue jusqu'en avril 2030, est la "
              "première version avec ML-KEM, ML-DSA et SLH-DSA intégrés au "
              "fournisseur par défaut — et elle a mis X25519MLKEM768 en tête de la "
              "liste des groupes TLS 1.3 par défaut, si bien que deux extrémités "
              "OpenSSL 3.5 négocient un échange de clés hybride post-quantique sans "
              "aucune configuration."),
        s1_p2=("Les distributions comptent plus que vous ne le voudriez : Debian 13 "
               "et Ubuntu 26.04 livrent des builds série 3.5 ; Debian 12 et Ubuntu "
               "24.04 livrent encore OpenSSL série 3.0, qui n'a rien de tout cela. Cet "
               "écart — même matériel, niveau de correctif différent — est un avant-goût "
               "de ce qu'un inventaire cryptographique trouve sur un parc."),
        s1_cmd="openssl version",
        s2_t="Regardez une poignée de main post-quantique se produire",
        s2_p=("L'expérience la plus propre demande deux terminaux. Dans l'un, "
              "démarrez un serveur de test ; dans l'autre, connectez-vous. La ligne du "
              "groupe négocié nommera X25519MLKEM768 — une poignée de main TLS 1.3 où "
              "la clé de session est liée à la fois à une hypothèse classique et à une "
              "hypothèse sur réseaux. Répétez sans le drapeau -groups et, sur 3.5, "
              "vous obtenez le même résultat par les défauts."),
        s2_p2=("Contre un hôte réel qui vous appartient, la même commande client vous "
               "dit si ce point de terminaison accepte le groupe hybride aujourd'hui. "
               "Des exemples à l'échelle publique existent : la périphérie de "
               "Cloudflare et les répartiteurs de charge de Google acceptent "
               "X25519MLKEM768 — c'est ainsi que se sont faits les grands déploiements "
               "hybrides. Une prudence que ce centre répète délibérément : une poignée "
               "de main réussie sur un chemin prouve exactement cela — un chemin. Elle "
               "ne dit rien du reste du parc, raison pour laquelle l'inventaire vient "
               "avant cette page."),
        s2_cmds=[
            ("Terminal 1 — serveur de test",
             "openssl s_server -accept 44330 -cert server.pem -key server.pem -groups X25519MLKEM768"),
            ("Terminal 2 — connexion",
             "openssl s_client -connect localhost:44330 -groups X25519MLKEM768 -brief"),
            ("Ou contre un hôte réel qui vous appartient",
             "openssl s_client -connect host:443 -servername host -groups X25519MLKEM768 -brief"),
        ],
        s3_t="Générez les clés et regardez les tailles",
        s3_p=("Deux commandes produisent des clés post-quantiques sur place, et une "
              "troisième montre à quoi elles ressemblent. C'est le moment où les "
              "tailles de la page algorithmes deviennent concrètes : une clé "
              "d'encapsulation de 1 184 octets, une signature comptée en kilooctets "
              "plutôt qu'en octets. Signez ensuite quelque chose et mesurez."),
        s3_p2=("Les tailles ne sont pas trivia. Chaînes de certificats, JWT, manifestes "
               "de signature de code, enregistrements DNSSEC et emplacements de clés "
               "HSM ont été dimensionnés pour un monde d'objets de 32 à 256 octets. "
               "Ressentir la différence de première main est l'exercice de recueil "
               "d'exigences le moins cher qu'une équipe de migration puisse exécuter — "
               "il transforme « le post-quantique plus tard » en une liste "
               "d'interfaces réelles à vérifier en capacité."),
        s3_cmds=[
            ("Générer une paire de clés ML-KEM",
             "openssl genpkey -algorithm ML-KEM-768 -out mlkem.pem"),
            ("Générer une paire de clés ML-DSA",
             "openssl genpkey -algorithm ML-DSA-65 -out mldsa.pem"),
            ("Inspecter le matériau de clé",
             "openssl pkey -in mldsa.pem -text -noout"),
        ],
        s4_t="Ce que cette expérience ne prouve pas",
        s4_p=("Le soutien d'une bibliothèque n'est pas une validation : les "
              "algorithmes du fournisseur par défaut ne sont pas validés FIPS 140-3 ; "
              "le OpenSSL FIPS Provider validé n'a reçu son certificat qu'en novembre "
              "2026. Une poignée de main de laboratoire n'est pas un déploiement : la "
              "production apporte certificats, HSM, hétérogénéité des clients, "
              "supervision et retour arrière. Et l'ensemble intégré d'OpenSSL n'est "
              "pas tout le zoo d'algorithmes — l'oqs-provider du projet Open Quantum "
              "Safe reste la référence pour l'ensemble expérimental plus large, y "
              "commeme sur les systèmes OpenSSL 3.0 qui ne peuvent pas encore monter "
              "de version."),
        s4_p2=("La valeur honnête de l'expérience est exactement celle-ci : elle fait "
               "passer la transition du registre du communiqué de presse au registre "
               "de l'ingénierie. Après un après-midi dans ce laboratoire, la "
               "conversation de migration dans votre organisation contient des "
               "commandes, des tailles et des poignées de main observées — et toute "
               "revendication fournisseur ultérieure peut être testée avec les mêmes "
               "outils."),
        lab_note_k="Où Harch exécute ses propres expériences",
        lab_note=("Ce tutoriel couvre le chemin OpenSSL public. Le laboratoire "
                  "cryptographique de Harch — un dépôt distinct, régi par charte — "
                  "tient les expériences reproductibles et les notes de recherche de "
                  "la branche, dont le record de factorisation et le matériau de "
                  "menace quantique cités par ce centre. Il ne partage aucun code "
                  "avec les outils commerciaux."),
        neighbors=[("algorithms", "À l'intérieur des algorithmes normalisés : paramètres, tailles et réalité de la validation"),
                   ("cloud", "Implémentations post-quantiques du cloud, comparées"),
                   ("hub", "Préparation post-quantique")],
        sources=[
            ("Notes de version OpenSSL 3.5 (8 avril 2025)", "Les algorithmes du fournisseur par défaut et la liste de groupes TLS",
             "https://docs.openssl.org/3.5/"),
            ("Manuel openssl-genpkey (3.5)", "Génération de clés ML-KEM et ML-DSA",
             "https://docs.openssl.org/3.5/man1/openssl-genpkey/"),
            ("Projet Open Quantum Safe", "L'ensemble expérimental plus large",
             "https://openquantumsafe.org/"),
        ],
    ),
}

PQC_PAGES["cloud"] = {
    "en": dict(
        title="Cloud post-quantum implementations, compared",
        claim=("Five vendors, one honest reading: what each has actually shipped at "
               "the edge, in managed services and in the trust layer — versus what "
               "remains a published roadmap with a date on it."),
        s1_t="How to read a vendor post-quantum claim",
        s1_p=("Every provider above signed or echoed the December 2026 acceleration "
              "call; none of them are at the same place. The three states that matter: "
              "shipped and default — the feature is on with no action; shipped and "
              "opt-in — the capability exists in production and you must configure "
              "it; roadmap — the vendor has published intent with a date. A migration "
              "plan built on roadmap items as if they were defaults is a plan with a "
              "hole in it."),
        s1_p2=("The second distinction is layer: edge key exchange (visitor to "
               "provider), origin connections (provider to your servers), managed "
               "crypto services (KMS signing, KEMs), and certificates (the trust "
               "layer). Providers lead at the edge, because that is where they "
               "control both sides; your side of the responsibility model moves "
               "slower everywhere else — the traffic numbers show it: by October 2026, "
               "roughly 71 percent of human traffic reaching Cloudflare's network "
               "used post-quantum key exchange, while only about 18 percent of the "
               "origin servers Cloudflare connects to accepted the hybrid group."),
        s2_t="The edge: where the hybrid rollouts actually live",
        s2_p=("Cloudflare turned X25519MLKEM768 on as the default at its edge years "
              "into a staged rollout, and now reports the majority of human traffic "
              "post-quantum-protected; its Project Quantum Leap commits the company "
              "to being fully post-quantum — including post-quantum certificates on "
              "proxied hostnames — across 2027. Google Cloud's load balancers accept "
              "the X25519MLKEM768 hybrid for TLS 1.3 today as an opt-in set through "
              "an SSL policy, within a published platform roadmap to full "
              "post-quantum readiness by 2029. Microsoft brought hybrid ML-KEM key "
              "exchange to the Windows TLS stack itself — the Schannel update of "
              "July 14, 2026, GA in Windows 11 and Windows Server 2025 — shipped "
              "and opt-in: the hybrid groups are present in the OS and enabled by "
              "configuration."),
        s2_p2=("The honest reading: the edge problem is solved where the two largest "
               "networks terminate traffic — default at Cloudflare, opt-in at Google "
               "and in Windows. What the edge does not solve is everything behind it — "
               "origins, internal services, and the certificate layer that identities "
               "hang on."),
        s3_t="Managed services and the trust layer",
        s3_p=("AWS has moved furthest into operational post-quantum cryptography as "
              "a service: ML-DSA signing keys in AWS KMS through the standard "
              "CreateKey, Sign and Verify APIs, and a hybrid post-quantum TLS option "
              "for connections to KMS itself, built on AWS-LC and s2n-tls — the "
              "same stack behind hybrid key exchange on AWS service endpoints and "
              "load balancers. Google Cloud's position is breadth with dates: "
              "quantum-safe key exchange offered on its API endpoints including "
              "google.com and *.googleapis.com, the same X25519MLKEM768 hybrid "
              "available on load balancers opt-in through an SSL policy, and the NIST "
              "algorithms — ML-KEM, ML-DSA, SLH-DSA — generally available in Cloud "
              "KMS for encryption and signing keys, inside a platform roadmap "
              "converging on full readiness by 2029."),
        s3_p2=("Microsoft's sequence reached deeper into enterprise PKI: ML-KEM and "
               "ML-DSA as Windows crypto primitives since November 2025, then ML-DSA "
               "certificate issuance in Active Directory Certificate Services from "
               "May 2026 — with the operational constraint that an existing CA cannot "
               "be upgraded in place; a parallel hierarchy is required. Oracle's "
               "entry is notable because of what it governs: Oracle Database 19c "
               "Release Update 19.32 introduced a Next Generation cryptographic "
               "provider supporting TLS 1.3, post-quantum hybrid key exchange and "
               "FIPS 140-3 mode — with a deliberate compatibility path: TLS 1.2 "
               "clients keep working while the estate migrates. A database that "
               "speaks post-quantum TLS to its clients is the first appearance of "
               "the transition inside enterprise middleware, not just at the web "
               "edge."),
        s4_t="Your side of every row",
        s4_p=("The provider comparison is also a list of what remains yours. Edge "
              "hybrids do not protect origin connections: the 18-percent origin "
              "number above is the gap, and it is customer infrastructure. "
              "Post-quantum certificates barely exist publicly — the trust layer is "
              "where the 2027-2030 roadmap items concentrate, including Cloudflare's "
              "certificate commitments and Microsoft's pilot roots using ML-DSA-87 "
              "from its August 2026 TLS pilot program. And validation is scarce "
              "everywhere: check which module holds any given capability, not which "
              "logo announced it."),
        s4_p2=("The practical use of this page: paste each row into your provider "
               "conversations. Which load balancers, which policy, which certificate "
               "authority, which module validation — the answers are published for "
               "all five vendors, and the differences between them are exactly the "
               "substance of a migration plan."),
        neighbors=[("roadmap", "How to build a realistic post-quantum migration roadmap"),
                   ("tutorial", "A post-quantum TLS lab you can run this week"),
                   ("hub", "Post-Quantum Readiness")],
        sources=[
            ("Cloudflare Project Quantum Leap", "The edge rollout and the 71%/18% numbers",
             "https://blog.cloudflare.com/"),
            ("Google Cloud post-quantum roadmap", "The 2029 target and the KMS availability",
             "https://cloud.google.com/security/resources/post-quantum-cryptography"),
            ("AWS KMS ML-DSA signing", "The managed-service entry",
             "https://docs.aws.amazon.com/kms/"),
            ("Microsoft Schannel ML-KEM update (July 14, 2026)", "The Windows TLS stack entry",
             "https://learn.microsoft.com/"),
        ],
    ),
    "fr": dict(
        title="Implémentations post-quantiques du cloud, comparées",
        claim=("Cinq fournisseurs, une lecture honnête : ce que chacun a réellement "
               "livré à la périphérie, dans les services gérés et dans la couche de "
               "confiance — face à ce qui reste une feuille de route publiée avec "
               "une date dessus."),
        s1_t="Comment lire une revendication post-quantique de fournisseur",
        s1_p=("Chaque fournisseur ci-dessus a signé ou relayé l'appel à "
              "l'accélération de décembre 2026 ; aucun n'est au même endroit. Les "
              "trois états qui comptent : livré et par défaut — la fonction est "
              "active sans action ; livré et sur activation — la capacité existe en "
              "production et vous devez la configurer ; feuille de route — le "
              "fournisseur a publié une intention avec une date. Un plan de "
              "migration bâti sur des éléments de feuille de route comme s'ils "
              "étaient des défauts est un plan avec un trou dedans."),
        s1_p2=("La seconde distinction est la couche : échange de clés de "
               "péripérie (visiteur vers fournisseur), connexions d'origine "
               "(fournisseur vers vos serveurs), services cryptographiques gérés "
               "(signature KMS, KEM), et certificats (la couche de confiance). Les "
               "fournisseurs mènent à la périphérie, parce que c'est là qu'ils "
               "contrôlent les deux côtés ; votre côté du modèle de responsabilité "
               "avance plus lentement partout ailleurs — les chiffres de trafic le "
               "montrent : en octobre 2026, environ 71 % du trafic humain atteignant "
               "le réseau de Cloudflare utilisait l'échange de clés post-quantique, "
               "tandis qu'environ 18 % seulement des serveurs d'origine auxquels "
               "Cloudflare se connecte acceptaient le groupe hybride."),
        s2_t="La périphérie : là où les déploiements hybrides vivent réellement",
        s2_p=("Cloudflare a activé X25519MLKEM768 par défaut à sa périphérie au bout "
              "d'années de déploiement étagé, et rapporte désormais la majorité du "
              "trafic humain protégée post-quantique ; son Project Quantum Leap "
              "engage l'entreprise à être entièrement post-quantique — certificats "
              "post-quantiques sur les noms d'hôtes mandatés compris — au fil de "
              "2027. Les répartiteurs de charge de Google Cloud acceptent "
              "l'hybride X25519MLKEM768 pour TLS 1.3 aujourd'hui comme jeu sur "
              "activation via une politique SSL, dans une feuille de route de "
              "plateforme publiée vers la préparation post-quantique complète en "
              "2029. Microsoft a porté l'échange de clés hybride ML-KEM dans la pile "
              "TLS de Windows elle-même — la mise à jour Schannel du 14 juillet 2026, "
              "GA dans Windows 11 et Windows Server 2025 — livrée et sur activation : "
              "les groupes hybrides sont présents dans l'OS et activés par "
              "configuration."),
        s2_p2=("La lecture honnête : le problème de périphérie est résolu là où les "
               "deux plus grands réseaux terminent le trafic — par défaut chez "
               "Cloudflare, sur activation chez Google et dans Windows. Ce que la "
               "périphérie ne résout pas, c'est tout ce qui se trouve derrière — "
               "origines, services internes, et la couche certificat sur laquelle "
               "les identités pendent."),
        s3_t="Services gérés et couche de confiance",
        s3_p=("AWS est allé le plus loin dans la cryptographie post-quantique "
              "opérationnelle en tant que service : clés de signature ML-DSA dans "
              "AWS KMS via les API standard CreateKey, Sign et Verify, et une option "
              "TLS post-quantique hybride pour les connexions à KMS lui-même, bâtie "
              "sur AWS-LC et s2n-tls — la même pile derrière l'échange de clés "
              "hybride sur les points de terminaison de service AWS et les "
              "répartiteurs de charge. La position de Google Cloud est "
              "l'étendue avec des dates : échange de clés quantique-sûr offert sur "
              "ses points de terminaison d'API dont google.com et *.googleapis.com, "
              "le même hybride X25519MLKEM768 disponible sur les répartiteurs sur "
              "activation via une politique SSL, et les algorithmes du NIST — "
              "ML-KEM, ML-DSA, SLH-DSA — généralement disponibles dans Cloud KMS "
              "pour clés de chiffrement et de signature, dans une feuille de route "
              "de plateforme convergeant vers la préparation complète en 2029."),
        s3_p2=("La séquence de Microsoft est allée plus profond dans la PKI "
               "d'entreprise : ML-KEM et ML-DSA comme primitives cryptographiques "
               "de Windows depuis novembre 2025, puis émission de certificats "
               "ML-DSA dans Active Directory Certificate Services depuis mai 2026 "
               "— avec la contrainte opérationnelle qu'une AC existante ne peut pas "
               "être mise à niveau en place ; une hiérarchie parallèle est requise. "
               "L'entrée d'Oracle est notable par ce qu'elle gouverne : Oracle "
               "Database 19c Release Update 19.32 a introduit un fournisseur "
               "cryptographique « Next Generation » soutenant TLS 1.3, l'échange de "
               "clés hybride post-quantique et le mode FIPS 140-3 — avec un chemin "
               "de compatibilité délibéré : les clients TLS 1.2 continuent de "
               "fonctionner pendant que le parc migre. Une base de données qui "
               "parle TLS post-quantique à ses clients est la première apparition "
               "de la transition dans l'intergiciel d'entreprise, pas seulement à "
               "la périphérie web."),
        s4_t="Votre côté de chaque ligne",
        s4_p=("La comparaison fournisseurs est aussi la liste de ce qui reste à "
              "vous. Les hybrides de périphérie ne protègent pas les connexions "
              "d'origine : le chiffre de 18 % d'origines ci-dessus est l'écart, et "
              "c'est de l'infrastructure client. Les certificats post-quantiques "
              "existent à peine publiquement — la couche de confiance est là où se "
              "concentrent les éléments de feuille de route 2027-2030, dont les "
              "engagements de certificats de Cloudflare et les racines pilotes de "
              "Microsoft utilisant ML-DSA-87 depuis son programme pilote TLS "
              "d'août 2026. Et la validation est rare partout : vérifiez quel "
              "module porte chaque capacité, pas quel logo l'a annoncée."),
        s4_p2=("L'usage pratique de cette page : collez chaque ligne dans vos "
               "conversations fournisseurs. Quels répartiteurs, quelle politique, "
               "quelle autorité de certification, quelle validation de module — les "
               "réponses sont publiées pour les cinq fournisseurs, et les "
               "différences entre eux sont exactement la substance d'un plan de "
               "migration."),
        neighbors=[("roadmap", "Construire une feuille de route de migration post-quantique réaliste"),
                   ("tutorial", "Un laboratoire TLS post-quantique à exécuter cette semaine"),
                   ("hub", "Préparation post-quantique")],
        sources=[
            ("Cloudflare Project Quantum Leap", "Le déploiement de périphérie et les chiffres 71 %/18 %",
             "https://blog.cloudflare.com/"),
            ("Feuille de route post-quantique de Google Cloud", "La cible 2029 et la disponibilité KMS",
             "https://cloud.google.com/security/resources/post-quantum-cryptography"),
            ("Signature ML-DSA dans AWS KMS", "L'entrée service géré",
             "https://docs.aws.amazon.com/kms/"),
            ("Mise à jour Schannel ML-KEM de Microsoft (14 juillet 2026)", "L'entrée pile TLS Windows",
             "https://learn.microsoft.com/"),
        ],
    ),
}
PQC_PAGES["energy"] = {
    "en": dict(
        title="Energy and critical infrastructure: post-quantum on fifteen-year lifecycles",
        claim=("Substations, pipelines and grid software are engineered for decades — "
               "the published post-quantum deadlines land in the middle of those "
               "lifecycles, and CISA has written the OT-specific guidance."),
        s1_t="Why OT is the hard case",
        s1_p=("Operational technology breaks the assumptions the web migration runs "
              "on. Assets are engineered for fifteen-to-thirty-year service lives; "
              "channels are constrained, sometimes serial, sometimes radio — where a "
              "kilobyte-scale post-quantum signature is a real cost on a serial or "
              "radio channel. And change control is different in kind: a firmware "
              "update on a controller can require functional-safety revalidation, so "
              "« just patch it » is not an engineering answer. CISA's Post-Quantum "
              "Considerations for Operational Technology was written precisely "
              "because this environment does not inherit the web's migration path."),
        s1_p2=("The agency's frame is sober rather than alarmist: the quantum risk to "
               "ICS is real but future, the classical security problems are present, "
               "and the two share a tool — a cryptographic inventory that says what "
               "is actually running where. The document's core ask is that quantum "
               "risk planning becomes part of OT security governance now, while "
               "being explicit that operational safety takes precedence over any "
               "cryptographic deadline."),
        s2_t="The regulatory frame around grid and pipeline operators",
        s2_p=("In Europe the sector is squarely inside the law: energy is a "
              "first-class essential-entity sector under NIS2, in force since October "
              "2024, with risk-management duties that include cryptography; the "
              "German October 2026 guideline — inventory by 2026, high-risk systems "
              "by 2030, the rest by 2035 — speaks directly to critical-infrastructure "
              "operators under the BSI regime. In the United States, the federal "
              "instruments are general: Executive Order 14412 and NIST IR 8547 apply "
              "where federal systems interconnect, and the December 2026 joint "
              "statement addresses « organizations » without a sector carve-out — "
              "the grid operator's vendors and regulators will read it as addressed "
              "to them."),
        s2_p2=("The practical reading for an operator: none of these documents demands "
               "that a substation be retrofitted by Tuesday. All of them establish "
               "that cryptographic visibility — knowing what algorithms protect which "
               "flows — is now a governance expectation, and that purchase decisions "
               "after 2030 are the hard floor. The regulatory risk for OT is not an "
               "impossible deadline; it is an audit question about an inventory that "
               "does not exist yet."),
        s3_t="What actually gets migrated first",
        s3_p=("The sequence that respects engineering reality moves from the outside "
              "in. First the IT and DMZ layers: TLS on the head-end systems, "
              "historian dashboards, remote-access VPNs into the OT network — "
              "standard software, standard hybrid groups, reversible. Second the "
              "long-lived telemetry and telecontrol channels, where protocol "
              "constraints and device lifecycles dominate: these are vendor "
              "conversations with 2027-2030 horizons, not this year's projects. "
              "Third the embedded and safety-adjacent estate, where the answer may "
              "honestly be compensating controls until the next hardware generation "
              "— documented as such in the inventory."),
        s3_p2=("What the sequence never does: let the perfect deadline break the "
               "running plant. The CISA guidance is explicit that safety takes "
               "precedence — and an operator who can show a dated, honest wave plan "
               "with a vendor-conversation list is doing exactly what every published "
               "document in this center asks of the sector."),
        neighbors=[("regulatory", "Beyond Washington: the post-quantum regulatory landscape in Europe and elsewhere"),
                   ("healthcare", "Post-quantum readiness in healthcare: the longest secrets in any industry"),
                   ("hub", "Post-Quantum Readiness")],
        sources=[
            ("CISA — Post-Quantum Considerations for Operational Technology", "The OT-specific guidance",
             "https://www.cisa.gov/"),
            ("NIS2 directive (in force since October 2024)", "Energy as an essential-entity sector",
             "https://digital-strategy.ec.europa.eu/"),
            ("BSI migration guideline (October 2026)", "The strictest non-US calendar",
             "https://www.bsi.bund.de/"),
        ],
    ),
    "fr": dict(
        title="Énergie et infrastructures critiques : le post-quantique sur des cycles de vie de quinze ans",
        claim=("Postes électriques, pipelines et logiciels de réseau sont conçus pour "
               "des décennies — les échéances post-quantiques publiées tombent au "
               "milieu de ces cycles de vie, et la CISA a écrit l'orientation "
               "spécifique à l'OT."),
        s1_t="Pourquoi l'OT est le cas difficile",
        s1_p=("La technologie opérationnelle casse les hypothèses sur lesquelles "
              "court la migration web. Les actifs sont conçus pour des durées de "
              "service de quinze à trente ans ; les canaux sont contraints, parfois "
              "série, parfois radio — là où une signature post-quantique de "
              "l'ordre du kilooctet est un coût réel sur un canal série ou radio. Et "
              "le contrôle des changements est différent en nature : une mise à jour "
              "de micrologiciel sur un automate peut exiger une revalidation de "
              "sécurité fonctionnelle, si bien que « corrige-le simplement » n'est "
              "pas une réponse d'ingénierie. Le document de la CISA, Post-Quantum "
              "Considerations for Operational Technology, a été écrit précisément "
              "parce que cet environnement n'hérite pas du chemin de migration du "
              "web."),
        s1_p2=("Le cadrage de l'agence est sobre plutôt qu'alarmiste : le risque "
               "quantique pour les ICS est réel mais futur, les problèmes de "
               "sécurité classiques sont présents, et les deux partagent un outil — "
               "un inventaire cryptographique qui dit ce qui tourne réellement où. "
               "La demande centrale du document est que la planification du risque "
               "quantique fasse partie maintenant de la gouvernance de sécurité OT, "
               "tout en étant explicite que la sécurité opérationnelle prime sur "
               "toute échéance cryptographique."),
        s2_t="Le cadre réglementaire autour des opérateurs de réseau et de pipeline",
        s2_p=("En Europe, le secteur est carrément dans la loi : l'énergie est un "
              "secteur d'entités essentielles de première classe sous NIS2, en "
              "vigueur depuis octobre 2024, avec des devoirs de gestion des risques "
              "incluant la cryptographie ; la ligne directrice allemande d'octobre "
              "2026 — inventaire d'ici 2026, systèmes à haut risque 2030, le reste "
              "2035 — parle directement aux opérateurs d'infrastructures critiques "
              "sous le régime du BSI. Aux États-Unis, les instruments fédéraux sont "
              "généraux : le décret exécutif 14412 et NIST IR 8547 s'appliquent là "
              "où les systèmes fédéraux s'interconnectent, et la déclaration "
              "conjointe de décembre 2026 s'adresse aux « organisations » sans "
              "exception sectorielle — les fournisseurs et régulateurs de "
              "l'opérateur de réseau la liront comme adressée à eux."),
        s2_p2=("La lecture pratique pour un opérateur : aucun de ces documents "
               "n'exige qu'un poste électrique soit rétrofité mardi. Tous "
               "établissent que la visibilité cryptographique — savoir quels "
               "algorithmes protèdent quels flux — est désormais une attente de "
               "gouvernance, et que les décisions d'achat après 2030 sont le plancher "
               "dur. Le risque réglementaire pour l'OT n'est pas une échéance "
               "impossible ; c'est une question d'audit sur un inventaire qui "
               "n'existe pas encore."),
        s3_t="Ce qui migre réellement en premier",
        s3_p=("La séquence qui respecte la réalité d'ingénierie va de l'extérieur "
              "vers l'intérieur. D'abord les couches IT et DMZ : TLS sur les "
              "systèmes de tête, tableaux de bord d'historiens, VPN d'accès distant "
              "dans le réseau OT — logiciel standard, groupes hybrides standard, "
              "réversible. Ensuite les canaux de télémesure et de télécommande de "
              "longue durée, où les contraintes de protocole et les cycles de vie "
              "des équipements dominent : ce sont des conversations fournisseurs "
              "aux horizons 2027-2030, pas les projets de cette année. Enfin le "
              "parc embarqué et adjacent à la sûreté, où la réponse honnête peut "
              "être des contrôles compensatoires jusqu'à la génération matérielle "
              "suivante — documentée comme telle dans l'inventaire."),
        s3_p2=("Ce que la séquence ne fait jamais : laisser l'échéance parfaite "
               "casser l'usine en marche. L'orientation de la CISA est explicite "
               "que la sûreté prime — et un opérateur qui montre un plan par vagues "
               "daté et honnête avec une liste de conversations fournisseurs fait "
               "exactement ce que chaque document publié de ce centre demande au "
               "secteur."),
        neighbors=[("regulatory", "Au-delà de Washington : le paysage réglementaire post-quantique en Europe et ailleurs"),
                   ("healthcare", "Préparation post-quantique de la santé : les secrets les plus longs de toutes les industries"),
                   ("hub", "Préparation post-quantique")],
        sources=[
            ("CISA — Post-Quantum Considerations for Operational Technology", "L'orientation spécifique OT",
             "https://www.cisa.gov/"),
            ("Directive NIS2 (en vigueur depuis octobre 2024)", "L'énergie comme secteur d'entités essentielles",
             "https://digital-strategy.ec.europa.eu/"),
            ("Ligne directrice de migration du BSI (octobre 2026)", "Le calendrier non-américain le plus strict",
             "https://www.bsi.bund.de/"),
        ],
    ),
}

PQC_PAGES["healthcare"] = {
    "en": dict(
        title="Post-quantum readiness in healthcare: the longest secrets in any industry",
        claim=("Patient data must stay confidential for decades and lives inside "
               "systems bought on twenty-year cycles — which makes healthcare the "
               "sector where « later » is the most expensive answer."),
        s1_t="The lifetime problem, stated precisely",
        s1_p=("A diagnosis recorded today can carry a confidentiality obligation "
              "measured in human lifetimes: records laws, research value and "
              "clinical consequences keep patient information sensitive for "
              "decades, not years. Store-now-decrypt-later therefore hits "
              "healthcare with full force: interfaces that carry diagnoses — HL7 "
              "and FHIR exchanges, imaging traffic between modalities, PACS "
              "archives, telehealth sessions — are the recordings that matter, and "
              "they exist today."),
        s1_p2=("The deadlines land inside that window. Data crossing a hospital "
               "interface in 2026 under classical key exchange is exposed across "
               "the entire migration period; a quantum adversary's hypothetical "
               "later capability is not needed for that exposure to matter, only "
               "the recording needs to happen now. This is the arithmetic that "
               "makes « we will look at it after 2030 » a strange sentence in a "
               "health context: 2030 is not far away in patient-record time."),
        s2_t="What the guidance actually says to health organizations",
        s2_p=("Nothing in the published record singles out hospitals for special "
              "treatment — and that is the point: the general instruments apply "
              "with full force. NIST IR 8547's deprecation and disallowance dates "
              "apply to the same algorithms health systems run. CISA's "
              "operational-technology guidance, written partly for the "
              "medical-device environment, is explicit that quantum risk planning "
              "is part of operational security, and its joint statements with NSA "
              "and ONCD address « organizations » — a hospital network is one. In "
              "Europe, health providers are essential entities under NIS2, with "
              "risk-management duties in force since October 2024."),
        s2_p2=("The U.S. regulatory frame is HIPAA's Security Rule, where encryption "
               "is an addressable specification rather than a mandate — which "
               "historically let organizations document around it. The post-quantum "
               "reading does not change the rule; it changes the risk analysis "
               "underneath it: a security officer who writes « encryption adequate "
               "for current threats » in 2026 and « recorded traffic » in the threat "
               "model has a harder sentence to write honestly every quarter that "
               "passes."),
        s3_t="The estate reality: devices, vendors, decades",
        s3_p=("The medical estate runs on hardware with long certifications and "
              "longer lifecycles: imaging modalities, infusion pumps, lab "
              "analyzers, and the middleware that binds them. Post-quantum "
              "capability in the middle of that estate is a vendor roadmap item, "
              "not a configuration toggle — which puts healthcare's "
              "vendor-conversation list at the very front of the program, exactly "
              "as the roadmap page sequences it."),
        s3_p2=("The wave plan that fits a hospital network: the clinical-data "
               "interfaces first (the recorded, long-lived secrets — HL7/FHIR, "
               "imaging, archives), the identity and access layer second, the "
               "device estate third — with compensating monitoring where the "
               "device cannot yet move, documented as such. And one honest "
               "note: nothing here is medical advice or a compliance opinion — "
               "it is the published cryptographic record, applied to the sector "
               "whose secrets live longest."),
        neighbors=[("energy", "Energy and critical infrastructure: post-quantum on fifteen-year lifecycles"),
                   ("regulatory", "Beyond Washington: the post-quantum regulatory landscape in Europe and elsewhere"),
                   ("hub", "Post-Quantum Readiness")],
        sources=[
            ("NIST IR 8547 (final)", "The algorithm dates health systems run under",
             "https://csrc.nist.gov/pubs/ir/8547/final"),
            ("CISA — Post-Quantum Considerations for Operational Technology", "The medical-device environment guidance",
             "https://www.cisa.gov/"),
            ("NIS2 directive", "Health providers as essential entities",
             "https://digital-strategy.ec.europa.eu/"),
            ("HHS / HIPAA Security Rule", "The addressable encryption specification",
             "https://www.hhs.gov/"),
        ],
    ),
    "fr": dict(
        title="Préparation post-quantique de la santé : les secrets les plus longs de toutes les industries",
        claim=("Les données patients doivent rester confidentielles pendant des "
               "décennies et vivent dans des systèmes achetés sur des cycles de "
               "vingt ans — ce qui fait de la santé le secteur où « plus tard » "
               "est la réponse la plus chère."),
        s1_t="Le problème des durées de vie, énoncé précisément",
        s1_p=("Un diagnostic enregistré aujourd'hui peut porter une obligation de "
              "confidentialité mesurée en durées de vie humaines : lois sur les "
              "dossiers, valeur de recherche et conséquences cliniques maintiennent "
              "l'information patient sensible pendant des décennies, pas des "
              "années. « Stocker-maintenant-déchiffrer-plus-tard » frappe donc la "
              "santé de plein fouet : les interfaces qui portent les diagnostics — "
              "échanges HL7 et FHIR, trafic d'imagerie entre modalités, archives "
              "PACS, sessions de télésanté — sont les enregistrements qui comptent, "
              "et ils existent aujourd'hui."),
        s1_p2=("Les échéances tombent dans cette fenêtre. Les données traversant une "
               "interface hospitalière en 2026 sous échange de clé classique sont "
               "exposées sur toute la période de migration ; la capacité "
               "hypothétique ultérieure d'un adversaire quantique n'est pas "
               "nécessaire pour que cette exposition compte — seul "
               "l'enregistrement doit avoir lieu maintenant. C'est l'arithmétique "
               "qui rend « nous verrons après 2030 » une phrase étrange en contexte "
               "de santé : 2030 n'est pas loin en temps de dossier patient."),
        s2_t="Ce que les orientations disent réellement aux organisations de santé",
        s2_p=("Rien dans le registre publié ne réserve aux hôpitaux un traitement "
              "particulier — et c'est le point : les instruments généraux "
              "s'appliquent de pleine force. Les dates de dépréciation et "
              "d'interdiction de NIST IR 8547 s'appliquent aux mêmes algorithmes "
              "que ceux qu'exécutent les systèmes de santé. L'orientation OT de la "
              "CISA, écrite en partie pour l'environnement des dispositifs médicaux, "
              "est explicite que la planification du risque quantique fait partie "
              "de la sécurité opérationnelle, et ses déclarations conjointes avec "
              "la NSA et l'ONCD s'adressent aux « organisations » — un réseau "
              "hospitalier en est une. En Europe, les acteurs de santé sont des "
              "entités essentielles sous NIS2, avec des devoirs de gestion des "
              "risques en vigueur depuis octobre 2024."),
        s2_p2=("Le cadre réglementaire américain est la règle de sûreté de HIPAA, "
               "où le chiffrement est une spécification « adressable » plutôt "
               "qu'un mandat — ce qui a historiquement permis de documenter "
               "autour. La lecture post-quantique ne change pas la règle ; elle "
               "change l'analyse de risque en dessous : un responsable de la "
               "sécurité qui écrit « chiffrement adéquat aux menaces actuelles » "
               "en 2026 et « trafic enregistré » dans le modèle de menace a une "
               "phrase plus dure à écrire honnêtement chaque trimestre qui passe."),
        s3_t="La réalité du parc : dispositifs, fournisseurs, décennies",
        s3_p=("Le parc médical tourne sur du matériel à longues certifications et "
              "cycles de vie plus longs encore : modalités d'imagerie, pompes à "
              "perfusion, analyseurs de laboratoire, et l'intergiciel qui les lie. "
              "La capacité post-quantique au milieu de ce parc est un élément de "
              "feuille de route fournisseur, pas un réglage de configuration — ce "
              "qui met la liste des conversations fournisseurs de la santé au tout "
              "début du programme, exactement comme la page feuille de route le "
              "séquence."),
        s3_p2=("Le plan par vagues qui convient à un réseau hospitalier : les "
               "interfaces de données cliniques d'abord (les secrets enregistrés "
               "de longue durée — HL7/FHIR, imagerie, archives), la couche "
               "identité et accès ensuite, le parc de dispositifs enfin — avec "
               "surveillance compensatoire là où le dispositif ne peut pas encore "
               "bouger, documentée comme telle. Et une note honnête : rien ici "
               "n'est un avis médical ni une opinion de conformité — c'est le "
               "registre cryptographique publié, appliqué au secteur dont les "
               "secrets vivent le plus longtemps."),
        neighbors=[("energy", "Énergie et infrastructures critiques : le post-quantique sur des cycles de vie de quinze ans"),
                   ("regulatory", "Au-delà de Washington : le paysage réglementaire post-quantique en Europe et ailleurs"),
                   ("hub", "Préparation post-quantique")],
        sources=[
            ("NIST IR 8547 (final)", "Les dates d'algorithmes sous lesquelles tournent les systèmes de santé",
             "https://csrc.nist.gov/pubs/ir/8547/final"),
            ("CISA — Post-Quantum Considerations for Operational Technology", "L'orientation de l'environnement des dispositifs médicaux",
             "https://www.cisa.gov/"),
            ("Directive NIS2", "Les acteurs de santé comme entités essentielles",
             "https://digital-strategy.ec.europa.eu/"),
            ("HHS / règle de sûreté HIPAA", "La spécification de chiffrement adressable",
             "https://www.hhs.gov/"),
        ],
    ),
}
# ---CHUNK-APPEND-MARKER---
