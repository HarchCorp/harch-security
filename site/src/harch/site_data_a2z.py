# -*- coding: utf-8 -*-
"""Harch Security — pages structurelles A→Z (chantier 111-B).

Contenu EN/FR des 10 pages structurelles : trust, docs, status, events,
faq, changelog, press, demo, leadership, sitemap-page. Toutes les données
ci-dessous sont des faits vérifiables du dépôt (git log, api/, vercel.json,
.well-known/security.txt, dist/assets/) ou des renvois vers des pages qui
portent déjà le fait. Rien d'inventé : pas de fausses dates, pas de faux
clients, pas de certifications non détenues, pas d'uptime mesuré nulle part.

Types de blocs consommés par build_a2z.py :
  ("p",     [paragraphes])                prose
  ("list",  [items])                      liste à icônes
  ("cards", [(titre, description)])      grille de cartes
  ("links", [(href, titre, description)])  cartes-liens (href résolu par u()
                                           sauf mailto:/http(s):///#//assets)
  ("table", (en-têtes, lignes))           table ; lignes = listes de cellules
  ("cmd",   (label, code))                bloc commande mono (label peut être None)
  ("faq",   [(question, réponse)])        accordéon
  ("facts", [(n, suffixe, libellé)])      compteurs animés data-count ;
                                           n = None → total de pages calculé
                                           au build par build_a2z
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
if BASE not in sys.path:
    sys.path.insert(0, BASE)

# ---------------------------------------------------------------------------
# Faits tirés des sources du dépôt (api/scan.py, api/lead.py, api/report.py,
# .well-known/security.txt, vercel.json, git log) — cités, jamais gonflés.
# ---------------------------------------------------------------------------
PRESS_EMAIL = "amine@harchcorp.com"
SECURITY_TXT_FIELDS = [
    ("Contact", "mailto:amine@harchcorp.com — https://harchsecurity.tech/en/contact"),
    ("Expires", "2027-12-31T23:59:00Z"),
    ("Preferred-Languages", "en, fr"),
    ("Policy", "https://harchsecurity.tech/en/responsible-disclosure"),
    ("Canonical", "https://harchsecurity.tech/.well-known/security.txt"),
]
KB_VERSION_SHORT = "engine-v0.2.3+tls-ext"
SCAN_CURL = 'curl "https://harchsecurity.tech/api/scan?host=example.com"'
SCAN_PY = ('python3 -c \'import json,urllib.request as u; '
           'print(json.dumps(json.load(u.urlopen('
           '"https://harchsecurity.tech/api/scan?host=example.com")), '
           'indent=2))\'')
LEAD_CURL = ('curl -X POST https://harchsecurity.tech/api/lead '
             '-H "Content-Type: application/json" '
             '-d \'{"name":"…","email":"…","message":"…",'
             '"consent":true,"elapsed_ms":42000}\'')
LEAD_PROBE = 'curl https://harchsecurity.tech/api/lead'

A2Z_PAGES = {

# ===========================================================================
# 1 — /trust : Trust center
# ===========================================================================
"trust": {
 "prio": "0.6",
 "en": {
  "eyebrow": "Trust center",
  "title": "Trust center",
  "claim": ("The security posture of this site, stated plainly: what it runs "
            "on, what it does not run, who processes what, and how to report "
            "a flaw."),
  "meta": ("Harch Security trust center: the site's own security posture, "
           "responsible disclosure, GDPR and Moroccan Law 09-08, data "
           "handling and the real sub-processors."),
  "cta1": ("Run a free scan", "/pqc-scan"),
  "cta2": ("Read the privacy policy", "/privacy"),
  "trail": [("Company", "/about")],
  "sections": [
   {"id": "posture", "t": "How this site is built",
    "sub": "Static by construction — nothing executes on the server to serve a page.",
    "blocks": [
     ("p", ["harchsecurity.tech is a static site. Every page is generated "
            "before deployment by a Python build (site/src/harch/build_v4.py) "
            "and served as plain HTML from a CDN — no database, no CMS, no "
            "account to compromise on the page path.",
            "The only script the pages load is one self-hosted file "
            "(/assets/js/main.js). No third-party script, no analytics tag, "
            "no ad network. The site search runs against a static JSON index "
            "built with the pages — it executes in your browser, not on a "
            "server."]),
     ("cards", [
       ("Static by construction", "Pages exist as HTML before deployment; a build regenerates the whole site and a battery (test_build.sh) checks it."),
       ("One script, self-hosted", "main.js is ours and ours alone; fonts, icons and media are served from the same origin."),
       ("No tracking cookies", "Theme and language choices live in the browser's localStorage — on your device, not in a cookie."),
       ("Search runs locally", "The search index is a static JSON file; querying it never leaves your browser.")])]},
   {"id": "disclosure", "t": "Responsible disclosure",
    "sub": "A security company should be reachable about its own site — here is the exact channel.",
    "blocks": [
     ("p", ["We run a published disclosure policy. An RFC 9116 "
            "security.txt file is served at harchsecurity.tech/.well-known/"
            "security.txt and points to the policy page and the mailbox "
            "where reports are read. The file's content, as served:"]),
     ("table", (("Field", "Value"), SECURITY_TXT_FIELDS)),
     ("links", [
       ("/responsible-disclosure", "The disclosure policy", "Scope, expectations and timelines for reports."),
       ("/contact", "Contact", "The form submits server-side; reports can also arrive by mail.")])]},
   {"id": "compliance", "t": "GDPR and Moroccan Law 09-08",
    "sub": "The compliance posture is documented, not advertised.",
    "blocks": [
     ("p", ["The site's compliance posture — GDPR and the Moroccan Law "
            "09-08 on the protection of personal data — is documented on the "
            "compliance page, together with how engagements run under "
            "written scope.",
            "We list no certification we do not hold. Attestations relevant "
            "to a specific contract are provided on request, and the "
            "request is answered in writing."]),
     ("links", [
       ("/compliance", "Compliance", "GDPR and Law 09-08, as they apply to this site and to engagements."),
       ("/privacy", "Privacy policy", "What data the site handles, for what purpose, and how to ask for deletion.")])]},
   {"id": "data", "t": "What data the site handles",
    "sub": "Three paths touch data — all three are documented in the code that receives them.",
    "blocks": [
     ("p", ["The contact form, the scan request and the scan report. The "
            "scan reads only the published properties your endpoint "
            "announces in one TLS handshake — one handshake, no probing — "
            "and the scan result carries the hostname and its findings, "
            "nothing else.",
            "Form submissions carry the fields you fill in. The intake "
            "function keeps no IP address and sets no fingerprint; what it "
            "stores and for how long is on the privacy page. The scan API "
            "response is not stored at all — it is returned to your "
            "browser, and the report PDF is rendered from a signed token "
            "that holds the hostname and verdict counts only."]),
     ("links", [
       ("/privacy", "Privacy policy", "Data handling rules: what is kept, why, and how to ask for deletion."),
       ("/docs", "Documentation", "The exact request and response of each interface, from the source.")])]},
   {"id": "subprocessors", "t": "Sub-processors",
    "sub": "Two — and the site can name them because the deployment is in the repository.",
    "blocks": [
     ("p", ["The site is served by Vercel — the repository's vercel.json "
            "configures the deployment, and the three API functions "
            "(/api/scan, /api/lead, /api/report) run on the same platform. "
            "The source code lives on GitHub under the HarchCorp "
            "organization."]),
     ("table", (("Sub-processor", "Role", "What it processes"), [
        ("Vercel", "Hosting and CDN of the site and its three API functions",
         "Page requests from visitors; function logs for the API calls"),
        ("GitHub", "Source code hosting (organization HarchCorp)",
         "The repositories and their history")]))]},
   {"id": "faq", "t": "Questions",
    "sub": "The four we get about the site itself.",
    "blocks": [
     ("faq", [
       ("Does the site set cookies?",
        "No. The theme and language choices are stored in the browser's localStorage, which stays on your device — no cookie banner, because no tracking cookie is set."),
       ("Where is this site hosted?",
        "On Vercel, as a static deployment built from the repository; the same platform runs the three API functions. The configuration is in the repository's vercel.json — it is checkable, not a claim."),
       ("How do I report a security flaw on this site?",
        "Through the responsible disclosure policy, or the contacts published in /.well-known/security.txt — reports are read at amine@harchcorp.com."),
       ("Do you claim ISO 27001, SOC 2 or similar?",
        "No. We claim no certification we do not hold. Attestations relevant to a specific engagement are provided on request.")])]}
  ]},
 "fr": {
  "eyebrow": "Centre de confiance",
  "title": "Centre de confiance",
  "claim": ("La posture sécurité de ce site, dite sans détour : sur quoi il "
            "tourne, ce qu'il ne fait pas tourner, qui traite quoi, et "
            "comment signaler une faille."),
  "meta": ("Centre de confiance Harch Security : posture sécurité du site, "
           "divulgation responsable, RGPD et loi marocaine 09-08, traitement "
           "des données et sous-traitants réels."),
  "cta1": ("Scanner un point gratuitement", "/pqc-scan"),
  "cta2": ("Lire la politique de confidentialité", "/privacy"),
  "trail": [("Entreprise", "/about")],
  "sections": [
   {"id": "posture", "t": "Comment ce site est construit",
    "sub": "Statique par construction — rien ne s'exécute côté serveur pour servir une page.",
    "blocks": [
     ("p", ["harchsecurity.tech est un site statique. Chaque page est "
            "générée avant le déploiement par un build Python "
            "(site/src/harch/build_v4.py) et servie en HTML depuis un CDN — "
            "pas de base de données, pas de CMS, pas de compte à compromettre "
            "sur le chemin des pages.",
            "Le seul script chargé par les pages est un fichier "
            "auto-hébergé (/assets/js/main.js). Aucun script tiers, aucune "
            "balise d'analytique, aucun réseau publicitaire. La recherche du "
            "site interroge un index JSON statique construit avec les pages — "
            "l'exécution a lieu dans votre navigateur, pas sur un serveur."]),
     ("cards", [
       ("Statique par construction", "Les pages existent en HTML avant le déploiement ; un build régénère tout le site et une batterie (test_build.sh) le vérifie."),
       ("Un script, auto-hébergé", "main.js est le nôtre et le seul ; fontes, icônes et médias sont servis depuis la même origine."),
       ("Aucun cookie de suivi", "Les choix de thème et de langue vivent dans le localStorage du navigateur — sur votre appareil, pas dans un cookie."),
       ("Recherche locale", "L'index de recherche est un fichier JSON statique ; l'interroger ne quitte jamais votre navigateur.")])]},
   {"id": "disclosure", "t": "Divulgation responsable",
    "sub": "Une société de sécurité doit être joignable au sujet de son propre site — voici le canal exact.",
    "blocks": [
     ("p", ["Nous appliquons une politique de divulgation publiée. Un "
            "fichier security.txt (RFC 9116) est servi sur harchsecurity.tech/"
            ".well-known/security.txt et pointe vers la page de politique et "
            "la boîte où les rapports sont lus. Le contenu du fichier, tel "
            "que servi :"]),
     ("table", (("Champ", "Valeur"), [
        ("Contact", "mailto:amine@harchcorp.com — https://harchsecurity.tech/en/contact"),
        ("Expires", "2027-12-31T23:59:00Z"),
        ("Preferred-Languages", "en, fr"),
        ("Policy", "https://harchsecurity.tech/en/responsible-disclosure"),
        ("Canonical", "https://harchsecurity.tech/.well-known/security.txt")])),
     ("links", [
       ("/responsible-disclosure", "La politique de divulgation", "Périmètre, attentes et délais pour les rapports."),
       ("/contact", "Contact", "Le formulaire soumet côté serveur ; les rapports peuvent aussi arriver par courriel.")])]},
   {"id": "compliance", "t": "RGPD et loi marocaine 09-08",
    "sub": "La conformité est documentée, pas vantée.",
    "blocks": [
     ("p", ["La posture de conformité du site — RGPD et la loi marocaine "
            "09-08 relative à la protection des données à caractère "
            "personnel — est documentée sur la page conformité, avec la "
            "manière dont les engagements se déroulent sous périmètre écrit.",
            "Nous n'affichons aucune certification que nous ne détenons pas. "
            "Les attestations utiles à un contrat sont fournies sur demande, "
            "et la demande est répondue par écrit."]),
     ("links", [
       ("/compliance", "Conformité", "RGPD et loi 09-08, tels qu'ils s'appliquent au site et aux engagements."),
       ("/privacy", "Politique de confidentialité", "Quelles données le site traite, pour quel usage, et comment demander leur suppression.")])]},
   {"id": "data", "t": "Quelles données le site traite",
    "sub": "Trois chemins touchent des données — les trois sont documentés dans le code qui les reçoit.",
    "blocks": [
     ("p", ["Le formulaire de contact, la demande de scan et le rapport de "
            "scan. Le scan lit uniquement les propriétés publiées que votre "
            "point annonce dans une poignée TLS — une poignée, aucun "
            "sondage — et le résultat du scan porte le nom d'hôte et ses "
            "constats, rien d'autre.",
            "Les envois de formulaire portent les champs que vous remplissez. "
            "La fonction d'intake ne conserve aucune adresse IP et ne pose "
            "aucune empreinte ; ce qu'elle stocke, et pour combien de temps, "
            "est sur la page confidentialité. La réponse du scan, elle, "
            "n'est pas stockée — elle est rendue à votre navigateur, et le "
            "PDF de rapport est rendu depuis un jeton signé qui ne porte que "
            "le nom d'hôte et les compteurs de verdicts."]),
     ("links", [
       ("/privacy", "Politique de confidentialité", "Les règles de traitement : ce qui est conservé, pourquoi, et comment demander la suppression."),
       ("/docs", "Documentation", "La requête et la réponse exactes de chaque interface, lues dans la source.")])]},
   {"id": "subprocessors", "t": "Sous-traitants",
    "sub": "Deux — et le site peut les nommer parce que le déploiement est dans le dépôt.",
    "blocks": [
     ("p", ["Le site est servi par Vercel — le vercel.json du dépôt "
            "configure le déploiement, et les trois fonctions d'API "
            "(/api/scan, /api/lead, /api/report) tournent sur la même "
            "plateforme. Le code source vit sur GitHub, sous l'organisation "
            "HarchCorp."]),
     ("table", (("Sous-traitant", "Rôle", "Ce qu'il traite"), [
        ("Vercel", "Hébergement et CDN du site et de ses trois fonctions d'API",
         "Les requêtes de pages des visiteurs ; les journaux de fonctions pour les appels d'API"),
        ("GitHub", "Hébergement du code source (organisation HarchCorp)",
         "Les dépôts et leur historique")]))]},
   {"id": "faq", "t": "Questions",
    "sub": "Les quatre qu'on nous pose sur le site lui-même.",
    "blocks": [
     ("faq", [
       ("Le site pose-t-il des cookies ?",
        "Non. Les choix de thème et de langue sont stockés dans le localStorage du navigateur, qui reste sur votre appareil — pas de bandeau cookies, puisqu'aucun cookie de suivi n'est posé."),
       ("Où ce site est-il hébergé ?",
        "Sur Vercel, en déploiement statique construit depuis le dépôt ; la même plateforme exécute les trois fonctions d'API. La configuration est dans le vercel.json du dépôt — cela se vérifie, ce n'est pas une affirmation en l'air."),
       ("Comment signaler une faille sur ce site ?",
        "Par la politique de divulgation responsable, ou par les contacts publiés dans /.well-known/security.txt — les rapports sont lus à amine@harchcorp.com."),
       ("Détenez-vous ISO 27001, SOC 2 ou équivalent ?",
        "Non. Nous n'affichons aucune certification que nous ne détenons pas. Les attestations utiles à un engagement précis sont fournies sur demande.")])]}
  ]}
},

# ===========================================================================
# 2 — /docs : Documentation
# ===========================================================================
"docs": {
 "prio": "0.7",
 "en": {
  "eyebrow": "Documentation",
  "title": "Documentation",
  "claim": ("The public interfaces of this site, documented from the "
            "source: the scan API, the contact intake, the report token, the "
            "assessment input, and how a CBOM is read."),
  "meta": ("Harch Security API documentation: /api/scan parameters, curl "
           "examples and JSON response; /api/lead intake; the /api/report "
           "token; PQC assessment input; reading a CBOM."),
  "cta1": ("Open the scan page", "/pqc-scan"),
  "cta2": ("Read the proof dossier", "/proof"),
  "trail": [("Resources", "/resources")],
  "sections": [
   {"id": "scan", "t": "GET /api/scan — the free TLS scan",
    "sub": "One parameter, one live handshake, one JSON response — no key, no account.",
    "blocks": [
     ("p", ["One query parameter: host — a plain public hostname (letters, "
            "digits, hyphens and dots; IDN and localhost are refused). The "
            "function opens one TLS handshake against host:443 with an "
            "8-second timeout, classifies what the handshake announces "
            "against a published knowledge base, and returns JSON.",
            "The scan page is a plain GET form — without JavaScript, the "
            "result opens as this raw JSON."]),
     ("cmd", (None, SCAN_CURL)),
     ("cmd", ("with the Python standard library", SCAN_PY)),
     ("table", (("Response field", "Content"), [
        ("host, port", "The host you asked for; port is 443"),
        ("tls_version, cipher", "What the handshake negotiated"),
        ("subject, issuer, sans, not_after", "The certificate's published identity and expiry"),
        ("findings[]", "One row per surface — certificate signature, certificate public key, negotiated cipher suite, TLS version, key-exchange group, certificate expiry — each with value, family, quantum_vulnerable, nist verdict and label"),
        ("summary", "Counts: quantum_vulnerable, already_pqc, total"),
        ("elapsed_ms", "Handshake duration, measured server-side"),
        ("kb_version", "The knowledge-base version used (" + KB_VERSION_SHORT + ")"),
        ("token", "HMAC-signed report token (see /api/report below)"),
        ("defensive_note", "Restates what the scan is: one handshake, published properties only")])),
     ("table", (("Status", "When", "Detail"), [
        ("400", "host missing", "host parameter required"),
        ("400", "host invalid or unresolvable", "Use a plain public hostname, e.g. example.com"),
        ("200 + tls_error", "unverifiable certificate chain", "Reported as a configuration finding; no result served from an untrusted handshake"),
        ("502", "connection refused / network error", "Target unreachable on port 443"),
        ("504", "timeout", "No TLS answer within 8 seconds")]))]},
   {"id": "endpoints", "t": "The other two endpoints",
    "sub": "The contact intake and the report flow — plain HTTP, JSON, no key.",
    "blocks": [
     ("p", ["POST /api/lead receives the contact form server-side: name, "
            "email, company, sector, topic (demo, audit, incident, partner "
            "or other), size, when, message, consent and locale. Anti-spam "
            "is server-side: a honeypot field and a minimum fill time. The "
            "response returns a tracking reference you can quote."]),
     ("cmd", (None, LEAD_CURL)),
     ("p", ["GET /api/lead is a one-line health probe — it answers that the "
            "endpoint is live and names its version:"]),
     ("cmd", (None, LEAD_PROBE)),
     ("list", [
       "The lead response: ok, a HAR-… reference, the storage mode as it actually ran, and the received timestamp.",
       "No IP logging, no fingerprinting, no cookies in the intake function — the privacy page states what is kept.",
       "/api/report takes the token from a scan result: format=pdf renders the A4 report from the token alone and stores nothing; the email-me path stores exactly the email given, like the contact form.",
       "Tokens are HMAC-signed, valid 6 hours, and carry the hostname, verdict counts and compact findings — up to 5 for an estate scan."]),
     ("links", [
       ("/trust", "Trust center", "The site's own posture: what runs, what is stored, which sub-processors."),
       ("/privacy", "Privacy policy", "What each of these paths keeps, and for how long.")])]},
   {"id": "assessment", "t": "PQC assessment — input and scope",
    "sub": "A written scope per tier, in writing before anything is signed.",
    "blocks": [
     ("p", ["The fixed-fee PQC assessment takes a written scope — endpoints "
            "and estates in, written exposure report out. The input format "
            "and what each tier covers is documented on the offer page; the "
            "fees are published there too, so they are not repeated here.",
            "The scan API above is the same defensive read the assessment "
            "starts from — a tier scopes how far it goes."]),
     ("links", [
       ("/pqc-assessment", "PQC assessment", "The three tiers, their scopes and the published fees."),
       ("/pricing", "Pricing", "The site's fee pages in one place."),
       ("/method", "The engagement method", "How any engagement runs, phase by phase, deliverable by deliverable.")])]},
   {"id": "cbom", "t": "Reading a CBOM",
    "sub": "A cryptographic bill of materials: every cryptographic asset and relation, inventoried.",
    "blocks": [
     ("p", ["A CBOM inventories the cryptographic estate — keys, "
            "certificates, algorithms and the dependencies between them. "
            "The knowledge center covers how one is built and read; the "
            "cryptographic intelligence branch covers what the inventory "
            "finds in practice; the platform page shows the explorer (M1) "
            "running on a pinned laboratory CBOM whose fingerprint is "
            "verified at every build."]),
     ("links", [
       ("/pqc", "Post-quantum readiness", "The knowledge center — 13 pages, EN/FR, sources cited."),
       ("/pqc/tutorial", "The TLS lab, step by step", "Where RSA hides and how a scan reads it."),
       ("/crypto-intelligence", "Cryptographic intelligence", "The branch that reads inventories for a living."),
       ("/platform", "The platform", "M1 — the CBOM explorer — on the pinned lab artifacts.")])]},
   {"id": "proof", "t": "Verifiable proofs",
    "sub": "Every claim on this page can be replayed.",
    "blocks": [
     ("p", ["The site regenerates from source in one command; the integrity "
            "battery checks parity, the sitemap and the URLs; the proof "
            "dossier pins the artifacts those commands rely on."]),
     ("cmd", ("rebuild the whole site from source", "python3 site/src/harch/build_v4.py")),
     ("cmd", ("static integrity battery", "bash scripts/test_build.sh")),
     ("links", [
       ("/proof", "The proof dossier", "Pinned artifacts, fingerprints, replayable batteries, honest boundaries.")])]},
   {"id": "faq", "t": "Questions",
    "sub": "The four that come from scripts, not browsers.",
    "blocks": [
     ("faq", [
       ("Is there a rate limit on /api/scan?",
        "None is enforced in the function itself; the platform's standard protections apply. The scan is one handshake per call, deliberately bounded."),
       ("Does the API log my IP address?",
        "The function writes no request lines and keeps no IP; the scan response is not stored. What the platform's own function logs retain is stated in the trust center."),
       ("Can I call these from a script?",
        "Yes — plain HTTP GET and POST with JSON. The curl examples above are the whole protocol; there is no key to obtain."),
       ("Where is the knowledge-base version?",
        "In the kb_version field of every scan response. The same published NIST IR 8547 knowledge base that powers the scan is the one cited across the knowledge center.")])]}
  ]},
 "fr": {
  "eyebrow": "Documentation",
  "title": "Documentation",
  "claim": ("Les interfaces publiques de ce site, documentées depuis la "
            "source : l'API de scan, l'intake de contact, le jeton de "
            "rapport, le format d'entrée de l'évaluation, et la lecture d'un "
            "CBOM."),
  "meta": ("Documentation des API Harch Security : paramètres et exemples "
           "curl de /api/scan, format de réponse JSON ; /api/lead ; le "
           "jeton /api/report ; l'entrée d'évaluation PQC ; lire un CBOM."),
  "cta1": ("Ouvrir la page de scan", "/pqc-scan"),
  "cta2": ("Lire le dossier de preuve", "/proof"),
  "trail": [("Ressources", "/resources")],
  "sections": [
   {"id": "scan", "t": "GET /api/scan — le scan TLS gratuit",
    "sub": "Un paramètre, une poignée TLS en direct, une réponse JSON — sans clé, sans compte.",
    "blocks": [
     ("p", ["Un paramètre de requête : host — un nom d'hôte public simple "
            "(lettres, chiffres, traits d'union et points ; l'IDN et "
            "localhost sont refusés). La fonction ouvre une poignée TLS vers "
            "host:443 avec un délai de 8 secondes, classe ce que la poignée "
            "annonce contre une base de connaissances publiée, et rend du "
            "JSON.",
            "La page de scan est un simple formulaire GET — sans JavaScript, "
            "le résultat s'ouvre comme ce JSON brut."]),
     ("cmd", (None, SCAN_CURL)),
     ("cmd", ("avec la bibliothèque standard Python", SCAN_PY)),
     ("table", (("Champ de réponse", "Contenu"), [
        ("host, port", "L'hôte demandé ; le port est 443"),
        ("tls_version, cipher", "Ce que la poignée a négocié"),
        ("subject, issuer, sans, not_after", "L'identité publiée du certificat et son expiration"),
        ("findings[]", "Une ligne par surface — signature du certificat, clé publique du certificat, suite négociée, version TLS, groupe d'échange de clés, expiration — chacune avec valeur, famille, quantum_vulnerable, verdict NIST et son libellé"),
        ("summary", "Les compteurs : quantum_vulnerable, already_pqc, total"),
        ("elapsed_ms", "Durée de la poignée, mesurée côté serveur"),
        ("kb_version", "La version de la base de connaissances utilisée (" + KB_VERSION_SHORT + ")"),
        ("token", "Jeton de rapport signé HMAC (voir /api/report ci-dessous)"),
        ("defensive_note", "Rappelle ce qu'est le scan : une poignée, des propriétés publiées, rien d'autre")])),
     ("table", (("Statut", "Quand", "Détail"), [
        ("400", "host absent", "host parameter required"),
        ("400", "host invalide ou irrésoluble", "Use a plain public hostname, e.g. example.com"),
        ("200 + tls_error", "chaîne de certificats invérifiable", "Consigné comme constat de configuration ; aucun résultat servi depuis une poignée non fiable"),
        ("502", "connexion refusée / erreur réseau", "Cible injoignable sur le port 443"),
        ("504", "délai dépassé", "Aucune réponse TLS sous 8 secondes")]))]},
   {"id": "endpoints", "t": "Les deux autres points d'entrée",
    "sub": "L'intake de contact et le flux de rapport — HTTP simple, JSON, sans clé.",
    "blocks": [
     ("p", ["POST /api/lead reçoit le formulaire de contact côté serveur : "
            "name, email, company, sector, topic (demo, audit, incident, "
            "partner ou other), size, when, message, consent et locale. "
            "L'anti-spam est côté serveur : un champ leurre et un temps "
            "minimal de remplissage. La réponse rend une référence de suivi "
            "à citer dans tout échange."]),
     ("cmd", (None, LEAD_CURL)),
     ("p", ["GET /api/lead est une sonde de santé en une ligne — elle "
            "répond que le point d'entrée est en ligne et nomme sa "
            "version :"]),
     ("cmd", (None, LEAD_PROBE)),
     ("list", [
       "La réponse du lead : ok, une référence HAR-…, le mode de stockage tel qu'il s'est réellement exécuté, et l'horodatage de réception.",
       "Aucune journalisation d'IP, aucune empreinte, aucun cookie dans la fonction d'intake — la page confidentialité énonce ce qui est conservé.",
       "/api/report prend le jeton d'un résultat de scan : format=pdf rend le rapport A4 depuis le seul jeton et ne stocke rien ; le chemin « envoyez-le-moi » stocke exactement l'e-mail donné, comme le formulaire de contact.",
       "Les jetons sont signés HMAC, valables 6 heures, et portent le nom d'hôte, les compteurs de verdicts et les constats compacts — jusqu'à 5 pour un scan de parc."]),
     ("links", [
       ("/trust", "Centre de confiance", "La posture du site : ce qui tourne, ce qui est stocké, quels sous-traitants."),
       ("/privacy", "Politique de confidentialité", "Ce que chacun de ces chemins conserve, et pour combien de temps.")])]},
   {"id": "assessment", "t": "Évaluation PQC — entrée et périmètre",
    "sub": "Un périmètre écrit par niveau, par écrit avant de signer quoi que ce soit.",
    "blocks": [
     ("p", ["L'évaluation PQC à tarif fixe prend un périmètre écrit — des "
            "points et des parcs en entrée, un rapport d'exposition écrit en "
            "sortie. Le format d'entrée et ce que chaque niveau couvre sont "
            "documentés sur la page d'offre ; les tarifs y sont publiés "
            "aussi, donc non répétés ici.",
            "L'API de scan ci-dessus est la même lecture défensive par "
            "laquelle l'évaluation commence — un niveau borne jusqu'où elle "
            "va."]),
     ("links", [
       ("/pqc-assessment", "Évaluation PQC", "Les trois niveaux, leurs périmètres et les tarifs publiés."),
       ("/pricing", "Tarifs", "Les pages de tarifs du site, en un endroit."),
       ("/method", "La méthode d'intervention", "Comment se déroule tout engagement, phase par phase, livrable par livrable.")])]},
   {"id": "cbom", "t": "Lire un CBOM",
    "sub": "Une nomenclature cryptographique : chaque actif cryptographique et ses relations, inventoriés.",
    "blocks": [
     ("p", ["Un CBOM inventorie le parc cryptographique — clés, certificats, "
            "algorithmes et les dépendances entre eux. Le centre de "
            "connaissances couvre la construction et la lecture ; la branche "
            "d'intelligence cryptographique couvre ce que l'inventaire "
            "trouve en pratique ; la page plateforme montre l'explorateur "
            "(M1) tournant sur un CBOM de laboratoire épinglé, dont "
            "l'empreinte est vérifiée à chaque build."]),
     ("links", [
       ("/pqc", "Préparation post-quantique", "Le centre de connaissances — 13 pages, EN/FR, sources citées."),
       ("/pqc/tutorial", "Le laboratoire TLS, pas à pas", "Où se cache RSA et comment un scan le lit."),
       ("/crypto-intelligence", "Intelligence cryptographique", "La branche qui lit des inventaires professionnellement."),
       ("/platform", "La plateforme", "M1 — l'explorateur CBOM — sur les artefacts épinglés du laboratoire.")])]},
   {"id": "proof", "t": "Preuves vérifiables",
    "sub": "Chaque affirmation de cette page peut être rejouée.",
    "blocks": [
     ("p", ["Le site se régénère depuis la source en une commande ; la "
            "batterie d'intégrité vérifie la parité, le sitemap et les "
            "URLs ; le dossier de preuve épingle les artefacts sur lesquels "
            "ces commandes s'appuient."]),
     ("cmd", ("régénérer tout le site depuis la source", "python3 site/src/harch/build_v4.py")),
     ("cmd", ("batterie d'intégrité statique", "bash scripts/test_build.sh")),
     ("links", [
       ("/proof", "Le dossier de preuve", "Artefacts épinglés, empreintes, batteries rejouables, frontières honnêtes.")])]},
   {"id": "faq", "t": "Questions",
    "sub": "Les quatre qui viennent des scripts, pas des navigateurs.",
    "blocks": [
     ("faq", [
       ("Y a-t-il une limite d'appels sur /api/scan ?",
        "Aucune n'est imposée par la fonction elle-même ; les protections standard de la plateforme s'appliquent. Le scan est une poignée par appel, volontairement borné."),
       ("L'API journalise-t-elle mon adresse IP ?",
        "La fonction n'écrit aucune ligne de requête et ne conserve aucune IP ; la réponse du scan n'est pas stockée. Ce que les journaux de fonctions de la plateforme retiennent est énoncé au centre de confiance."),
       ("Puis-je appeler ces API depuis un script ?",
        "Oui — de l'HTTP simple en GET et POST avec du JSON. Les exemples curl ci-dessus sont tout le protocole ; il n'y a aucune clé à obtenir."),
       ("Où est la version de la base de connaissances ?",
        "Dans le champ kb_version de chaque réponse de scan. La même base de connaissances NIST IR 8547 publiée qui alimente le scan est celle citée dans tout le centre de connaissances.")])]}
  ]}
},

# ===========================================================================
# 3 — /status : Status
# ===========================================================================
"status": {
 "prio": "0.5",
 "en": {
  "eyebrow": "Status",
  "title": "Status",
  "claim": ("The state of the public components as observed at build time — "
            "no client telemetry, no invented uptime: every line carries its "
            "own public check."),
  "meta": ("Harch Security status: the static site, the scan API, the lead "
           "API and the repository — each with a public way to verify it "
           "yourself, and no invented uptime."),
  "cta1": ("Test the scan now", "/pqc-scan"),
  "cta2": ("Report an issue", "/contact"),
  "trail": [("Support", "/support")],
  "sections": [
   {"id": "method", "t": "How this page knows",
    "sub": "Generated at build, honest by design.",
    "blocks": [
     ("p", ["This page is generated at build time and states what was "
            "observed then. The site runs no telemetry from your visits, so "
            "there is no live dashboard behind it — a number we did not "
            "measure would be invented, and this page does not invent.",
            "The substitute is verifiability: every component below carries "
            "a public check you can run yourself, at any time, without an "
            "account."])]},
   {"id": "components", "t": "Components and their checks",
    "sub": "Each row was confirmed by the build that rendered this page.",
    "blocks": [
     ("table", (("Component", "Observed at build", "Verify it now"), [
        ("The static site (EN/FR)", "Generated and served — this page is part of it",
         "Open any page; the language switch works on every one"),
        ("/api/scan — free TLS scanner", "Live function, publicly callable",
         "Run a scan on /pqc-scan, or curl /api/scan?host=… as documented"),
        ("/api/lead — contact intake", "Live function",
         "GET /api/lead answers a one-line health probe"),
        ("/api/report — report token flow", "Live function",
         "Scan a host, then request the PDF with the token"),
        ("GitHub (HarchCorp)", "Public repository", "github.com/HarchCorp"),
        ("The build battery", "Green at the build that rendered this page",
         "bash scripts/test_build.sh — commands on /proof")]))]},
   {"id": "legend", "t": "Reading the table",
    "sub": "What observed at build means — and what it does not.",
    "blocks": [
     ("list", [
       "Observed at build means: the build that generated this page confirmed the component in its own way — generation for the site, deployment contract for the functions, public availability for the repository.",
       "It does not mean live monitoring: an edge failure between two builds will not appear here before the next build — the verification column is the real-time check, and it is yours to run.",
       "The scan API depends on the target host answering TLS — a scan timeout is often the target's posture, not ours; the response says which of the two it is.",
       "This page never displays an uptime percentage, because the site does not collect the visits that would measure one."])]},
   {"id": "report", "t": "If something is down",
    "sub": "Tell us — the report is read, not filed.",
    "blocks": [
     ("p", ["Send the URL, the time and what you saw through the contact "
            "form — reports are read at amine@harchcorp.com. For security "
            "issues on the site itself, the disclosure channel is the right "
            "one: the security.txt file and the policy page."]),
     ("links", [
       ("/contact", "Contact", "The form submits server-side; include the URL and the time."),
       ("/trust", "Trust center", "The disclosure channel, the sub-processors, the data paths.")])]},
   {"id": "faq", "t": "Questions",
    "sub": "Three about the honesty of this page.",
    "blocks": [
     ("faq", [
       ("Why is there no uptime percentage?",
        "Because the site does not measure its own uptime from your visits — a number we did not measure would be invented. Every component above has a public check instead: each is testable by anyone, at any time."),
       ("What does observed at build mean?",
        "The build that rendered this page confirmed the components in its own way — it generated the site, and the functions and repository were deployed and public. A redeploy refreshes this page."),
       ("Does this page update itself?",
        "No — it regenerates at each build. It does not stream live state; the verification column is the live state, and it runs from your side.")])]}
  ]},
 "fr": {
  "eyebrow": "Statut",
  "title": "Statut",
  "claim": ("L'état des composants publics constaté au build — aucune "
            "télémétrie client, aucun uptime inventé : chaque ligne porte sa "
            "propre vérification publique."),
  "meta": ("Statut Harch Security : le site statique, l'API de scan, "
           "l'intake de contact et le dépôt — chacun avec sa vérification "
           "publique, sans uptime inventé."),
  "cta1": ("Tester le scan maintenant", "/pqc-scan"),
  "cta2": ("Signaler un problème", "/contact"),
  "trail": [("Assistance", "/support")],
  "sections": [
   {"id": "method", "t": "Comment cette page sait",
    "sub": "Générée au build, honnête par construction.",
    "blocks": [
     ("p", ["Cette page est générée au build et énonce ce qui a été constaté "
            "alors. Le site n'exécute aucune télémétrie depuis vos visites, "
            "il n'y a donc pas de tableau de bord en direct derrière elle — "
            "un chiffre non mesuré serait inventé, et cette page "
            "n'invente pas.",
            "Le substitut, c'est la vérifiabilité : chaque composant "
            "ci-dessous porte un contrôle public que vous pouvez exécuter "
            "vous-même, à tout moment, sans compte."])]},
   {"id": "components", "t": "Composants et leurs contrôles",
    "sub": "Chaque ligne a été confirmée par le build qui a rendu cette page.",
    "blocks": [
     ("table", (("Composant", "Constaté au build", "Le vérifier maintenant"), [
        ("Le site statique (EN/FR)", "Généré et servi — cette page en fait partie",
         "Ouvrez n'importe quelle page ; le sélecteur de langue y fonctionne"),
        ("/api/scan — scanneur TLS gratuit", "Fonction en ligne, appelable publiquement",
         "Lancez un scan sur /pqc-scan, ou curl /api/scan?host=… comme documenté"),
        ("/api/lead — intake de contact", "Fonction en ligne",
         "GET /api/lead répond une sonde de santé en une ligne"),
        ("/api/report — flux du jeton de rapport", "Fonction en ligne",
         "Scannez un hôte, puis demandez le PDF avec le jeton"),
        ("GitHub (HarchCorp)", "Dépôt public", "github.com/HarchCorp"),
        ("La batterie de build", "Vérte au build qui a rendu cette page",
         "bash scripts/test_build.sh — commandes sur /proof")]))]},
   {"id": "legend", "t": "Lire la table",
    "sub": "Ce que constaté au build veut dire — et ne veut pas dire.",
    "blocks": [
     ("list", [
       "Constaté au build signifie : le build qui a généré cette page a confirmé le composant à sa manière — génération pour le site, contrat de déploiement pour les fonctions, disponibilité publique pour le dépôt.",
       "Cela ne signifie pas supervision en continu : une défaillance de bord entre deux builds n'apparaîtra pas ici avant le build suivant — la colonne de vérification est le contrôle en temps réel, et il est à vous d'exécuter.",
       "L'API de scan dépend de la réponse TLS de l'hôte visé — un délai dépassé est souvent la posture de la cible, pas la nôtre ; la réponse dit laquelle des deux c'est.",
       "Cette page n'affiche jamais de pourcentage de disponibilité, parce que le site ne collecte pas les visites qui permettraient de le mesurer."])]},
   {"id": "report", "t": "Si quelque chose est en panne",
    "sub": "Dites-le — le signalement est lu, pas classé.",
    "blocks": [
     ("p", ["Envoyez l'URL, l'heure et ce que vous avez vu via le "
            "formulaire de contact — les signalements sont lus à "
            "amine@harchcorp.com. Pour les problèmes de sécurité du site "
            "lui-même, le canal de divulgation est le bon : le fichier "
            "security.txt et la page de politique."]),
     ("links", [
       ("/contact", "Contact", "Le formulaire soumet côté serveur ; mettez l'URL et l'heure."),
       ("/trust", "Centre de confiance", "Le canal de divulgation, les sous-traitants, les chemins de données.")])]},
   {"id": "faq", "t": "Questions",
    "sub": "Trois sur l'honnêteté de cette page.",
    "blocks": [
     ("faq", [
       ("Pourquoi aucun pourcentage de disponibilité ?",
        "Parce que le site ne mesure pas sa propre disponibilité depuis vos visites — un chiffre non mesuré serait inventé. Chaque composant ci-dessus a plutôt un contrôle public : chacun est testable par quiconque, à tout moment."),
       ("Que signifie constaté au build ?",
        "Le build qui a rendu cette page a confirmé les composants à sa manière — il a généré le site, et les fonctions et le dépôt étaient déployés et publics. Un redéploiement actualise cette page."),
       ("Cette page se met-elle à jour d'elle-même ?",
        "Non — elle se régénère à chaque build. Elle ne diffuse pas d'état en direct ; la colonne de vérification EST l'état en direct, et elle s'exécute de votre côté.")])]}
  ]}
},

# ===========================================================================
# 4 — /events : Events
# ===========================================================================
"events": {
 "prio": "0.6",
 "en": {
  "eyebrow": "Events",
  "title": "Events",
  "claim": ("Three session formats with their real rundown — a monthly PQC "
            "webinar, a CBOM workshop, a press briefing. Dates are set on "
            "request; nothing here is a calendar of events that did not "
            "happen."),
  "meta": ("Harch Security events: the monthly post-quantum webinar, the "
           "CBOM workshop and the press briefing — formats run on request, "
           "in English or French, remote."),
  "cta1": ("Request a session", "/contact"),
  "cta2": ("Read the knowledge center", "/pqc"),
  "trail": [("Company", "/about")],
  "sections": [
   {"id": "formats", "t": "The three formats",
    "sub": "Each one exists because it keeps being asked for.",
    "blocks": [
     ("cards", [
       ("Monthly PQC webinar — 45 min", "The state of the standards, a live scan, and where the deadlines actually bite. Remote, for security leads and architects."),
       ("CBOM workshop — 90 min", "A guided read of a real cryptographic bill of materials, from inventory to migration paths. Remote, for engineers and AppSec teams."),
       ("Press briefing — 30 min", "The one-page facts, what the free scan shows and does not, and questions on the record. Remote, for journalists.")])]},
   {"id": "runway", "t": "The rundown, format by format",
    "sub": "What actually happens during the minutes — stated here so you know what you are booking.",
    "blocks": [
     ("p", ["Monthly PQC webinar (45 minutes):"]),
     ("table", (("Minutes", "What runs"), [
        ("0–10", "The state of the standards — FIPS 203/204/205 and the NIST IR 8547 dates"),
        ("10–25", "A live scan of a volunteer host on /pqc-scan, verdicts read line by line"),
        ("25–35", "What a CBOM is, and where RSA hides — the inventory in practice"),
        ("35–45", "Questions")])),
     ("p", ["CBOM workshop (90 minutes):"]),
     ("table", (("Minutes", "What runs"), [
        ("0–15", "Recap: what a CBOM inventories — assets, relations, blind spots"),
        ("15–45", "Guided reading of the pinned lab CBOM on /platform (the M1 explorer)"),
        ("45–70", "Dependency paths and migration sequencing — the M2 and M4 gestures"),
        ("70–85", "Your estate first: which surfaces to inventory before anything else"),
        ("85–90", "Next steps")])),
     ("p", ["Press briefing (30 minutes):"]),
     ("table", (("Minutes", "What runs"), [
        ("0–5", "The one-page facts — pages, languages, free scan, published fees"),
        ("5–15", "What the free scan shows — and what it deliberately does not"),
        ("15–25", "Questions on the record"),
        ("25–30", "Boilerplate and assets handed out (press kit)")]))]},
   {"id": "logistics", "t": "Scheduling and languages",
    "sub": "Dates on request — that is the whole calendar.",
    "blocks": [
     ("list", [
       "Dates are announced on request and confirmed by email — the site has no calendar integration and no booking bot.",
       "Sessions run remotely; registration is the contact form with the event topic.",
       "English or French — both on request; slides follow the audience's language.",
       "A session creates no engagement and no obligation — it is a conversation first."])]},
   {"id": "boundaries", "t": "What this page is not",
    "sub": "No archive of events we cannot source, no automated booking.",
    "blocks": [
     ("p", ["There is no list of past webinars with dates and attendance "
            "figures, because a list we cannot source would be invented. "
            "When a session runs and its material is worth keeping, it "
            "appears in the newsroom — with its date.",
            "A recording of a session you attended can be requested; we "
            "publish no recording archive."])]},
   {"id": "faq", "t": "Questions",
    "sub": "Three that come up before booking.",
    "blocks": [
     ("faq", [
       ("Are sessions billed?",
        "No — a session is a conversation, not an engagement. Billed work happens under a written scope with published fees (/pricing); talking costs nothing."),
       ("In which language do sessions run?",
        "English or French, both on request — the delivery is bilingual and the slides follow the audience."),
       ("Can we get a recording?",
        "On request, for a session you attended. There is no public recording archive, and none is claimed.")])]}
  ]},
 "fr": {
  "eyebrow": "Événements",
  "title": "Événements",
  "claim": ("Trois formats de session avec leur vrai déroulé — un webinaire "
            "PQC mensuel, un atelier CBOM, un briefing presse. Les dates se "
            "fixent sur demande ; rien ici n'est un calendrier d'événements "
            "qui n'ont pas eu lieu."),
  "meta": ("Événements Harch Security : webinaire post-quantique mensuel, "
           "atelier CBOM et briefing presse — formats animés sur demande, en "
           "anglais ou en français, à distance."),
  "cta1": ("Demander une session", "/contact"),
  "cta2": ("Lire le centre de connaissances", "/pqc"),
  "trail": [("Entreprise", "/about")],
  "sections": [
   {"id": "formats", "t": "Les trois formats",
    "sub": "Chacun existe parce qu'on nous le demande sans arrêt.",
    "blocks": [
     ("cards", [
       ("Webinaire PQC mensuel — 45 min", "L'état des normes, un scan en direct, et où les échéances mordent vraiment. À distance, pour responsables sécurité et architectes."),
       ("Atelier CBOM — 90 min", "La lecture guidée d'une vraie nomenclature cryptographique, de l'inventaire aux chemins de migration. À distance, pour ingénieurs et équipes AppSec."),
       ("Briefing presse — 30 min", "Les faits en une page, ce que le scan gratuit montre et ne montre pas, et les questions sur le record. À distance, pour les journalistes.")])]},
   {"id": "runway", "t": "Le déroulé, format par format",
    "sub": "Ce qui se passe réellement pendant les minutes — énoncé ici pour que vous sachiez ce que vous réservez.",
    "blocks": [
     ("p", ["Webinaire PQC mensuel (45 minutes) :"]),
     ("table", (("Minutes", "Ce qui se déroule"), [
        ("0–10", "L'état des normes — FIPS 203/204/205 et les dates de la NIST IR 8547"),
        ("10–25", "Un scan en direct d'un hôte volontaire sur /pqc-scan, verdicts lus ligne à ligne"),
        ("25–35", "Ce qu'est un CBOM, et où se cache RSA — l'inventaire en pratique"),
        ("35–45", "Questions")])),
     ("p", ["Atelier CBOM (90 minutes) :"]),
     ("table", (("Minutes", "Ce qui se déroule"), [
        ("0–15", "Rappel : ce qu'un CBOM inventorie — actifs, relations, angles morts"),
        ("15–45", "Lecture guidée du CBOM épinglé du laboratoire sur /platform (l'explorateur M1)"),
        ("45–70", "Chemins de dépendances et séquençage de migration — les gestes M2 et M4"),
        ("70–85", "Votre parc d'abord : quelles surfaces inventorier avant toute chose"),
        ("85–90", "Suites")])),
     ("p", ["Briefing presse (30 minutes) :"]),
     ("table", (("Minutes", "Ce qui se déroule"), [
        ("0–5", "Les faits en une page — pages, langues, scan gratuit, tarifs publiés"),
        ("5–15", "Ce que le scan gratuit montre — et ce qu'il ne montre pas volontairement"),
        ("15–25", "Questions sur le record"),
        ("25–30", "Boilerplate et actifs distribués (kit de presse)")]))]},
   {"id": "logistics", "t": "Agendement et langues",
    "sub": "Des dates sur demande — c'est tout le calendrier.",
    "blocks": [
     ("list", [
       "Les dates s'annoncent sur demande et se confirment par courriel — le site n'a ni intégration d'agenda ni robot de réservation.",
       "Les sessions se tiennent à distance ; l'inscription passe par le formulaire de contact avec le sujet événement.",
       "Anglais ou français — les deux sur demande ; les diapositives suivent la langue de l'auditoire.",
       "Une session ne crée ni engagement ni obligation — c'est d'abord une conversation."])]},
   {"id": "boundaries", "t": "Ce que cette page n'est pas",
    "sub": "Pas d'archive d'événements non sourçables, pas de réservation automatisée.",
    "blocks": [
     ("p", ["Il n'y a pas de liste de webinaires passés avec dates et "
            "chiffres de fréquentation, parce qu'une liste non sourcée "
            "serait inventée. Quand une session a lieu et que son matériel "
            "mérite d'être gardé, il paraît dans la salle de presse — avec "
            "sa date.",
            "Un enregistrement d'une session à laquelle vous avez assisté "
            "peut être demandé ; nous ne publions aucune archive "
            "d'enregistrements."])]},
   {"id": "faq", "t": "Questions",
    "sub": "Trois qui reviennent avant la réservation.",
    "blocks": [
     ("faq", [
       ("Les sessions sont-elles facturées ?",
        "Non — une session est une conversation, pas un engagement. Le travail facturé se fait sous périmètre écrit et tarifs publiés (/pricing) ; parler ne coûte rien."),
       ("En quelle langue les sessions se déroulent-elles ?",
        "Anglais ou français, les deux sur demande — l'accompagnement est bilingue et les diapositives suivent l'auditoire."),
       ("Pouvons-nous obtenir un enregistrement ?",
        "Sur demande, pour une session à laquelle vous avez assisté. Il n'existe pas d'archive publique d'enregistrements, et aucune n'est revendiquée.")])]}
  ]}
},

# ===========================================================================
# 5 — /faq : FAQ
# ===========================================================================
"faq": {
 "prio": "0.7",
 "en": {
  "eyebrow": "FAQ",
  "title": "Frequently asked questions",
  "claim": ("The transverse questions — coverage, the free scan, data, "
            "pricing, delays, languages — answered from the pages that carry "
            "the facts, not from memory."),
  "meta": ("Harch Security FAQ: what we cover, the free TLS scan, data "
           "handling, published pricing, engagement delays, bilingual "
           "delivery, and why post-quantum now."),
  "cta1": ("Start with the scan", "/pqc-scan"),
  "cta2": ("Read the get-started guide", "/get-started"),
  "trail": [("Resources", "/resources")],
  "sections": [
   {"id": "scope", "t": "Coverage and languages",
    "sub": "The three questions that open most conversations.",
    "blocks": [
     ("faq", [
       ("What does Harch Security cover?",
        "Enterprise security programs across network, cloud, endpoint, identity and AI — the products pages carry the capability map, solutions the use cases, services the delivery, and the post-quantum center the cryptography."),
       ("Do you deliver in English and French?",
        "Yes — full English–French delivery is part of the offer. This site itself is built in strict EN/FR parity, and the parity is checked by the build battery on every rebuild."),
       ("Products, solutions, services — what is the relationship?",
        "Products are the capabilities; solutions are the use cases they combine into; services are how people deliver them. A fourth layer, the platform, is where the cryptographic work runs.")])]},
   {"id": "scan", "t": "The free scan",
    "sub": "The one thing everyone tries first — here is what it is.",
    "blocks": [
     ("faq", [
       ("Is the TLS scan really free?",
        "Yes — no account, no key, one GET request to /api/scan. It reads the published properties of one endpoint's TLS handshake and classifies them against the published NIST IR 8547 knowledge base."),
       ("What does the scan do to my host?",
        "One handshake, defensive only: it classifies what your endpoint already announces; it never attempts to break, stress or weaken any mechanism. The boundary text is on the scan page and repeated in every response."),
       ("Do you keep my scan data?",
        "The scan result is returned to your browser and not stored. The report token carries the hostname and verdict counts only; the email-me path stores exactly the email you give, under the privacy policy — and the self-serve PDF stores nothing at all.")])]},
   {"id": "engagement", "t": "Engagements",
    "sub": "How work starts, what it costs, how long it takes.",
    "blocks": [
     ("faq", [
       ("How do we start?",
        "The get-started page routes by need; the contact form submits server-side (no mailto dead-end) and a first session frames the scope. For the post-quantum question specifically, the free scan is the shortest first step."),
       ("What does work cost?",
        "Published fixed fees: the PQC assessment has three tiers at published prices on its page, and the pricing page gathers the site's fees. Anything scoped beyond them is quoted in writing before anything is signed."),
       ("What are the delays?",
        "Every engagement follows the same five phases documented on the method page — scoping, then delivery, then reporting. The delay depends on the scope and is stated in the written scope before signature; we do not quote numbers we have not run.")])]},
   {"id": "platform", "t": "Platform and the post-quantum question",
    "sub": "Where it runs, what the modules are, why now.",
    "blocks": [
     ("faq", [
       ("Where is the site hosted?",
        "On Vercel, as a static deployment from the repository; the three API functions run on the same platform. The configuration is public in the repository's vercel.json — the trust center carries the details."),
       ("What are the M1–M5 modules?",
        "The transformation system on /platform: M1 the CBOM explorer, M2 the dependency path walker, M3 the governed approval flow, M4 the migration sequencer, and M5 the live TLS scanner on /pqc-scan. The first four run on pinned laboratory artifacts whose fingerprints are verified at every build."),
       ("Why post-quantum now?",
        "NIST IR 8547 sets the deadlines — quantum-vulnerable algorithms deprecated by 2030, disallowed by 2035 — and harvest-now-decrypt-later means today's captured traffic is already tomorrow's exposure. The knowledge center's timeline page carries the dates and their sources.")])]},
   {"id": "next", "t": "Where to read next",
    "sub": "Every answer above has a page that carries it in full.",
    "blocks": [
     ("links", [
       ("/get-started", "Get started", "The routing page — by need, with the matrix."),
       ("/pqc-scan", "The free scan", "The tool itself, boundaries stated."),
       ("/pqc-assessment", "PQC assessment", "The three fixed-fee tiers and their scopes."),
       ("/pricing", "Pricing", "The site's fee pages in one place."),
       ("/method", "The engagement method", "Phases, deliverables, authorization rules, confidentiality."),
       ("/privacy", "Privacy policy", "What is kept, why, and how to ask for deletion.")])]}
  ]},
 "fr": {
  "eyebrow": "FAQ",
  "title": "Questions fréquentes",
  "claim": ("Les questions transverses — couverture, scan gratuit, données, "
            "tarifs, délais, langues — répondues depuis les pages qui "
            "portent les faits, pas de mémoire."),
  "meta": ("FAQ Harch Security : ce que nous couvrons, le scan TLS gratuit, "
           "le traitement des données, les tarifs publiés, les délais "
           "d'engagement, l'accompagnement bilingue, et pourquoi le "
           "post-quantique maintenant."),
  "cta1": ("Commencer par le scan", "/pqc-scan"),
  "cta2": ("Lire le guide de démarrage", "/get-started"),
  "trail": [("Ressources", "/resources")],
  "sections": [
   {"id": "scope", "t": "Couverture et langues",
    "sub": "Les trois questions qui ouvrent la plupart des conversations.",
    "blocks": [
     ("faq", [
       ("Que couvre Harch Security ?",
        "Des programmes de sécurité d'entreprise sur réseau, cloud, terminaux, identités et IA — les pages produits portent la carte des capacités, solutions les cas d'usage, services la livraison, et le centre post-quantique la cryptographie."),
       ("Livrez-vous en anglais et en français ?",
        "Oui — l'accompagnement bilingue anglais-français fait partie de l'offre. Ce site lui-même est construit en parité stricte EN/FR, et cette parité est vérifiée par la batterie de build à chaque reconstruction."),
       ("Produits, solutions, services — quelle différence ?",
        "Les produits sont les capacités ; les solutions sont les cas d'usage qu'elles combinent ; les services sont la manière dont des gens les délivrent. Une quatrième couche, la plateforme, est là où le travail cryptographique s'exécute.")])]},
   {"id": "scan", "t": "Le scan gratuit",
    "sub": "La première chose que tout le monde essaie — voici ce que c'est.",
    "blocks": [
     ("faq", [
       ("Le scan TLS est-il vraiment gratuit ?",
        "Oui — sans compte, sans clé, une requête GET sur /api/scan. Il lit les propriétés publiées de la poignée TLS d'un point et les classe contre la base de connaissances NIST IR 8547 publiée."),
       ("Que fait le scan à mon hôte ?",
        "Une poignée, défensive seulement : il classe ce que votre point annonce déjà ; il ne tente jamais de casser, de stresser ni d'affaiblir un mécanisme. Le texte de frontière est sur la page de scan et répété dans chaque réponse."),
       ("Gardez-vous mes données de scan ?",
        "Le résultat du scan est rendu à votre navigateur et n'est pas stocké. Le jeton de rapport ne porte que le nom d'hôte et les compteurs de verdicts ; le chemin « envoyez-le-moi » stocke exactement l'e-mail donné, sous la politique de confidentialité — et le PDF libre-service ne stocke rien du tout.")])]},
   {"id": "engagement", "t": "Les engagements",
    "sub": "Comment le travail commence, ce qu'il coûte, combien il dure.",
    "blocks": [
     ("faq", [
       ("Comment commence-t-on ?",
        "La page de démarrage route selon le besoin ; le formulaire de contact soumet côté serveur (pas de mailto mort) et une première session cadre le périmètre. Pour la question post-quantique précisément, le scan gratuit est le plus court premier pas."),
       ("Combien coûte le travail ?",
        "Des tarifs fixes publiés : l'évaluation PQC a trois niveaux à prix publiés sur sa page, et la page tarifs rassemble les frais du site. Tout périmètre au-delà se chiffre par écrit avant de signer quoi que ce soit."),
       ("Quels sont les délais ?",
        "Tout engagement suit les cinq phases documentées sur la page méthode — cadrage, puis exécution, puis restitution. Le délai dépend du périmètre et il est énoncé dans le périmètre écrit avant signature ; nous ne citons pas de chiffres que nous n'avons pas exécutés.")])]},
   {"id": "platform", "t": "Plateforme et question post-quantique",
    "sub": "Où ça tourne, ce que sont les modules, pourquoi maintenant.",
    "blocks": [
     ("faq", [
       ("Où le site est-il hébergé ?",
        "Sur Vercel, en déploiement statique depuis le dépôt ; les trois fonctions d'API tournent sur la même plateforme. La configuration est publique dans le vercel.json du dépôt — le centre de confiance porte le détail."),
       ("Que sont les modules M1–M5 ?",
        "Le système de transformation sur /platform : M1 l'explorateur CBOM, M2 le marcheur de chemins de dépendances, M3 le flux d'approbation gouverné, M4 le séquenceur de migration, et M5 le scanneur TLS en direct sur /pqc-scan. Les quatre premiers tournent sur des artefacts de laboratoire épinglés dont les empreintes sont vérifiées à chaque build."),
       ("Pourquoi le post-quantique maintenant ?",
        "La NIST IR 8547 fixe les échéances — algorithmes vulnérables au quantique dépréciés en 2030, interdits en 2035 — et « moissonner maintenant, déchiffrer plus tard » veut dire que le trafic capturé aujourd'hui est déjà l'exposition de demain. La page calendrier du centre de connaissances porte les dates et leurs sources.")])]},
   {"id": "next", "t": "Où lire ensuite",
    "sub": "Chaque réponse ci-dessus a une page qui la porte en entier.",
    "blocks": [
     ("links", [
       ("/get-started", "Démarrer", "La page de routage — par besoin, avec la matrice."),
       ("/pqc-scan", "Le scan gratuit", "L'outil lui-même, frontières énoncées."),
       ("/pqc-assessment", "Évaluation PQC", "Les trois niveaux à tarif fixe et leurs périmètres."),
       ("/pricing", "Tarifs", "Les pages de tarifs du site, en un endroit."),
       ("/method", "La méthode d'intervention", "Phases, livrables, règles d'autorisation, confidentialité."),
       ("/privacy", "Politique de confidentialité", "Ce qui est conservé, pourquoi, et comment demander la suppression.")])]}
  ]}
},

# ===========================================================================
# 6 — /changelog : Changelog
# ===========================================================================
"changelog": {
 "prio": "0.5",
 "en": {
  "eyebrow": "Changelog",
  "title": "Changelog",
  "claim": ("The public build history of this site, taken from the "
            "repository's own commit log — what shipped, when, with no "
            "dates promised for what has not shipped."),
  "meta": ("Harch Security changelog: the shipped work — the scan API, the "
           "PQC knowledge center, the platform modules, the proof dossier — "
           "each row a real commit date."),
  "cta1": ("Read the proof dossier", "/proof"),
  "cta2": ("See the platform", "/platform"),
  "trail": [("Company", "/about")],
  "sections": [
   {"id": "register", "t": "What this register is",
    "sub": "The site is generated from a repository — its history is the record.",
    "blocks": [
     ("p", ["Every line below condenses work that is in the repository's "
            "commit log, under its chantier number, with the commit's own "
            "date. Nothing is listed that is not in the repository, and "
            "nothing is dated that did not happen on that date.",
            "The register regenerates at every build — the page you read is "
            "the current state of a public history."])]},
   {"id": "history", "t": "Shipped",
    "sub": "The builds that shaped the public site — dates are the commit dates.",
    "blocks": [
     ("table", (("Date", "Work shipped", "Where to see it"), [
        ("2026-12-04", "Chantiers 36–41 — the free TLS scan live (/api/scan), the two-layer scanner (identity + transport), the scan→report bridge, the estate scan up to 5 hosts; the contact intake server-side (/api/lead)", "/pqc-scan, /docs"),
        ("2026-12-05", "Chantiers 43–44 — the self-serve PDF report rendered from a signed token; the outbound report-email path", "/docs"),
        ("2026-12-06", "Chantiers 54–55 — the post-quantum knowledge center: 13 pages in EN/FR; the site's identity turned post-quantum first", "/pqc"),
        ("2026-12-08", "Chantiers 84–85 — the platform modules M1–M4, interactive on the pinned lab artifacts", "/platform"),
        ("2026-12-09", "Chantiers 87–88 — the proof dossier and the instruments: the parameter explorer, the timeline, the full experience reconstruction", "/proof"),
        ("2026-12-11", "Chantier 108 — the site-wide evaluation: 996 page loadings measured, five functional ruptures repaired", "—"),
        ("2026-12-11", "Chantier 109 — 584 legacy files purged (dist 42→19 MB), all 336 pages of that build byte-identical to production", "—"),
        ("2026-12-11", "Chantier 110 — home page language parity EN/FR", "—")]))]},
   {"id": "milestones", "t": "Product milestones",
    "sub": "The things that exist because of that history.",
    "blocks": [
     ("links", [
       ("/platform", "M1–M5 — the transformation system", "The five modules, on pinned lab artifacts with verified fingerprints."),
       ("/pqc-scan", "The free TLS scanner", "Live since 2026-12-04 — one handshake, published properties."),
       ("/pqc", "The PQC knowledge center", "13 pages, EN/FR, since 2026-12-06 — sources cited on every page."),
       ("/pqc-assessment", "The fixed-fee assessment", "Three tiers, published fees, written scope."),
       ("/proof", "The proof dossier", "Pinned artifacts, replayable batteries, honest boundaries.")])]},
   {"id": "boundaries", "t": "Boundaries",
    "sub": "This register records shipped work only.",
    "blocks": [
     ("p", ["No roadmap dates: nothing on this page promises when future "
            "work ships. Future chantiers appear here after they ship, at "
            "the next build — not before.",
            "The page counts pages at the moment it regenerates: the numbers "
            "in the history rows describe the builds they describe, not "
            "always this one."])]},
   {"id": "faq", "t": "Questions",
    "sub": "Three about the register itself.",
    "blocks": [
     ("faq", [
       ("Where do these dates come from?",
        "The repository's commit log — every row cites a commit under its chantier number. The register regenerates at each build from the same history."),
       ("Why do the dates cluster in December 2026?",
        "Because the public repository's history covers this build campaign; earlier work was re-baselined when the history was re-signed (chantier 104). The shipped software is older than the public log of it."),
       ("Can I verify a row?",
        "Yes — rebuild the site and run the batteries; the commands are on the proof page. The changelog and the build say the same thing, or one of them is wrong.")])]}
  ]},
 "fr": {
  "eyebrow": "Journal des versions",
  "title": "Journal des versions",
  "claim": ("L'historique public des constructions de ce site, pris dans le "
            "journal des commits du dépôt — ce qui a été livré, quand, sans "
            "aucune date promise pour ce qui n'est pas livré."),
  "meta": ("Journal des versions Harch Security : le travail livré — l'API "
           "de scan, le centre PQC, les modules de plateforme, le dossier de "
           "preuve — chaque ligne datée d'un vrai commit."),
  "cta1": ("Lire le dossier de preuve", "/proof"),
  "cta2": ("Voir la plateforme", "/platform"),
  "trail": [("Entreprise", "/about")],
  "sections": [
   {"id": "register", "t": "Ce que ce registre est",
    "sub": "Le site est généré depuis un dépôt — son historique est le registre.",
    "blocks": [
     ("p", ["Chaque ligne ci-dessous condense du travail présent dans le "
            "journal des commits du dépôt, sous son numéro de chantier, avec "
            "la date du commit. Rien n'est listé qui ne soit pas dans le "
            "dépôt, et rien n'est daté qui ne soit pas arrivé à cette date.",
            "Le registre se régénère à chaque build — la page que vous lisez "
            "est l'état courant d'un historique public."])]},
   {"id": "history", "t": "Livré",
    "sub": "Les constructions qui ont façonné le site public — les dates sont celles des commits.",
    "blocks": [
     ("table", (("Date", "Travail livré", "Où le voir"), [
        ("2026-12-04", "Chantiers 36–41 — le scan TLS gratuit en ligne (/api/scan), le scanneur deux couches (identité + transport), le pont scan→rapport, le scan de parc jusqu'à 5 hôtes ; l'intake de contact côté serveur (/api/lead)", "/pqc-scan, /docs"),
        ("2026-12-05", "Chantiers 43–44 — le rapport PDF libre-service rendu depuis un jeton signé ; le chemin d'e-mail sortant du rapport", "/docs"),
        ("2026-12-06", "Chantiers 54–55 — le centre de connaissances post-quantique : 13 pages EN/FR ; l'identité du site passée post-quantique d'abord", "/pqc"),
        ("2026-12-08", "Chantiers 84–85 — les modules de plateforme M1–M4, interactifs sur les artefacts épinglés du laboratoire", "/platform"),
        ("2026-12-09", "Chantiers 87–88 — le dossier de preuve et les instruments : l'exploreur de paramètres, la timeline, la reconstruction complète de l'expérience", "/proof"),
        ("2026-12-11", "Chantier 108 — l'évaluation globale du site : 996 chargements mesurés, cinq ruptures fonctionnelles réparées", "—"),
        ("2026-12-11", "Chantier 109 — 584 fichiers anciens purgés (dist 42→19 Mo), les 336 pages d'alors byte-identiques à la production", "—"),
        ("2026-12-11", "Chantier 110 — parité de langue EN/FR de la page d'accueil", "—")]))]},
   {"id": "milestones", "t": "Jalons produit",
    "sub": "Les choses qui existent grâce à cet historique.",
    "blocks": [
     ("links", [
       ("/platform", "M1–M5 — le système de transformation", "Les cinq modules, sur des artefacts épinglés aux empreintes vérifiées."),
       ("/pqc-scan", "Le scanneur TLS gratuit", "En ligne depuis le 2026-12-04 — une poignée, des propriétés publiées."),
       ("/pqc", "Le centre de connaissances PQC", "13 pages, EN/FR, depuis le 2026-12-06 — sources citées sur chaque page."),
       ("/pqc-assessment", "L'évaluation à tarif fixe", "Trois niveaux, tarifs publiés, périmètre écrit."),
       ("/proof", "Le dossier de preuve", "Artefacts épinglés, batteries rejouables, frontières honnêtes.")])]},
   {"id": "boundaries", "t": "Frontières",
    "sub": "Ce registre ne consigne que du travail livré.",
    "blocks": [
     ("p", ["Pas de dates de feuille de route : rien sur cette page ne "
            "promet quand un travail futur paraîtra. Les chantiers futurs "
            "apparaissent ici après leur livraison, au build suivant — pas "
            "avant.",
            "La page compte les pages au moment où elle se régénère : les "
            "chiffres des lignes d'historique décrivent les constructions "
            "qu'elles décrivent, pas toujours celle-ci."])]},
   {"id": "faq", "t": "Questions",
    "sub": "Trois sur le registre lui-même.",
    "blocks": [
     ("faq", [
       ("D'où viennent ces dates ?",
        "Du journal des commits du dépôt — chaque ligne cite un commit sous son numéro de chantier. Le registre se régénère à chaque build depuis le même historique."),
       ("Pourquoi les dates se concentrent-elles en décembre 2026 ?",
        "Parce que l'historique public du dépôt couvre cette campagne de construction ; le travail antérieur a été rebaseliné quand l'historique a été re-signé (chantier 104). Le logiciel livré est plus ancien que son journal public."),
       ("Puis-je vérifier une ligne ?",
        "Oui — reconstruisez le site et rejouez les batteries ; les commandes sont sur la page de preuve. Le journal et le build disent la même chose, sinon l'un des deux a tort.")])]}
  ]}
},

# ===========================================================================
# 7 — /press : Press kit
# ===========================================================================
"press": {
 "prio": "0.5",
 "en": {
  "eyebrow": "Press kit",
  "title": "Press kit",
  "claim": ("The public assets and facts, ready to lift: logos, "
            "boilerplate, the numbers that are true — and a mailbox that "
            "answers."),
  "meta": ("Harch Security press kit: SVG logos and lockups, boilerplate, "
           "verifiable public facts and the press contact line."),
  "cta1": ("Write to the press line", "mailto:" + PRESS_EMAIL),
  "cta2": ("Read the newsroom", "/newsroom"),
  "trail": [("Newsroom", "/newsroom")],
  "sections": [
   {"id": "assets", "t": "Logos and lockups",
    "sub": "SVG, as served by the site — no variants behind a form.",
    "blocks": [
     ("p", ["Five files, direct links. Use them as served: the mark is "
            "designed to sit on flat backgrounds; the mono version is for "
            "single-ink contexts — print, etching, one color."]),
     ("links", [
       ("/assets/mark-dark.svg", "mark-dark.svg", "The mark for dark backgrounds."),
       ("/assets/mark-light.svg", "mark-light.svg", "The mark for light backgrounds."),
       ("/assets/mark-mono.svg", "mark-mono.svg", "The mark, single ink."),
       ("/assets/lockup-dark.svg", "lockup-dark.svg", "The full lockup for dark backgrounds."),
       ("/assets/lockup-light.svg", "lockup-light.svg", "The full lockup for light backgrounds.")])]},
   {"id": "boilerplate", "t": "Boilerplate",
    "sub": "Four sentences, checked against the site's own pages.",
    "blocks": [
     ("p", ["Harch Security builds and operates enterprise security "
            "programs across network, cloud, endpoint, identity and AI — "
            "products, solutions, 24/7 incident response, and full "
            "English–French delivery. Its public site is generated from a "
            "repository and served as static pages in both languages; the "
            "free TLS scan on its /pqc-scan page reads what an endpoint "
            "announces today and classifies it against the published "
            "post-quantum deadlines. Fixed fees for scoped work are "
            "published on the pricing pages; the proof dossier carries the "
            "fingerprints that make the claims checkable. The French "
            "edition of this page carries the French version of this "
            "text."])]},
   {"id": "facts", "t": "Public facts",
    "sub": "Counted at build, from the same data that builds the pages.",
    "blocks": [
     ("facts", [
       (None, "", "HTML pages, EN+FR — counted at build"),
       (2, "", "languages, full parity"),
       (13, "", "PQC knowledge-center pages"),
       (50, "", "glossary terms"),
       (3, "", "fixed-fee assessment tiers, published")]),
     ("p", ["The page count is reconciled by the build itself — the A–Z "
            "index page carries the same counter. The French edition of "
            "this page carries the same numbers."])]},
   {"id": "contact", "t": "Press contact",
    "sub": "One line, and it is the founder's.",
    "blocks": [
     ("p", ["The press line is amine@harchcorp.com — the founder's "
            "mailbox, the same one the security.txt file points to. "
            "Interviews and fact-checking: the changelog cites its commits, "
            "and the proof dossier carries the fingerprints — verification "
            "does not require our cooperation."]),
     ("links", [
       ("mailto:" + PRESS_EMAIL, "amine@harchcorp.com", "The press line — response by email."),
       ("/newsroom", "Newsroom", "The public record as it is published."),
       ("/proof", "The proof dossier", "For fact-checking: fingerprints and replayable batteries.")])]},
   {"id": "faq", "t": "Questions",
    "sub": "Three from the desk.",
    "blocks": [
     ("faq", [
       ("Can we fact-check the claims before publication?",
        "Yes — the changelog cites its commits, the proof dossier carries the fingerprints and the rebuild commands. Verification does not require our cooperation."),
       ("In which formats do the logos exist?",
        "SVG, as served by the site — no raster or source variants are published. If a format is missing for your outlet, ask the press line."),
       ("Who speaks on the record?",
        "The founder, Amine Harchelkorane — the press mailbox above reaches him directly.")])]}
  ]},
 "fr": {
  "eyebrow": "Kit de presse",
  "title": "Kit de presse",
  "claim": ("Les actifs publics et les faits, prêts à reprendre : logos, "
            "boilerplate, les chiffres qui sont vrais — et une boîte qui "
            "répond."),
  "meta": ("Kit de presse Harch Security : logos et lockups SVG, boilerplate "
           "bilingue, faits publics vérifiables et contact presse."),
  "cta1": ("Écrire à la ligne presse", "mailto:" + PRESS_EMAIL),
  "cta2": ("Lire la salle de presse", "/newsroom"),
  "trail": [("Salle de presse", "/newsroom")],
  "sections": [
   {"id": "assets", "t": "Logos et lockups",
    "sub": "En SVG, tels que le site les sert — aucune variante derrière un formulaire.",
    "blocks": [
     ("p", ["Cinq fichiers, liens directs. Utilisez-les tels quels : la "
            "marque est conçue pour poser sur des fonds pleins ; la version "
            "mono sert aux contextes à une seule encre — impression, "
            "gravure, une couleur."]),
     ("links", [
       ("/assets/mark-dark.svg", "mark-dark.svg", "La marque pour fonds sombres."),
       ("/assets/mark-light.svg", "mark-light.svg", "La marque pour fonds clairs."),
       ("/assets/mark-mono.svg", "mark-mono.svg", "La marque, encre unique."),
       ("/assets/lockup-dark.svg", "lockup-dark.svg", "Le lockup complet pour fonds sombres."),
       ("/assets/lockup-light.svg", "lockup-light.svg", "Le lockup complet pour fonds clairs.")])]},
   {"id": "boilerplate", "t": "Boilerplate",
    "sub": "Quatre phrases, recoupées sur les propres pages du site.",
    "blocks": [
     ("p", ["Harch Security bâtit et opère des programmes de sécurité "
            "d'entreprise sur réseau, cloud, terminaux, identités et IA — "
            "produits, solutions, réponse aux incidents 24h/24 et "
            "accompagnement bilingue anglais-français. Son site public est "
            "généré depuis un dépôt et servi en pages statiques dans les "
            "deux langues ; le scan TLS gratuit de sa page /pqc-scan lit ce "
            "qu'un point annonce aujourd'hui et le classe contre les "
            "échéances post-quantiques publiées. Les tarifs fixes du travail "
            "à périmètre sont publiés sur les pages de tarifs ; le dossier "
            "de preuve porte les empreintes qui rendent les affirmations "
            "vérifiables. L'édition anglaise de cette page porte la version "
            "anglaise de ce texte."])]},
   {"id": "facts", "t": "Faits publics",
    "sub": "Comptés au build, depuis les mêmes données qui construisent les pages.",
    "blocks": [
     ("facts", [
       (None, "", "pages HTML, EN+FR — comptées au build"),
       (2, "", "langues, parité complète"),
       (13, "", "pages au centre PQC"),
       (50, "", "termes au glossaire"),
       (3, "", "niveaux d'évaluation à tarif fixe, publiés")]),
     ("p", ["Le compte de pages se réconcilie au build lui-même — la page "
            "d'index A–Z porte le même compteur. L'édition anglaise de "
            "cette page porte les mêmes chiffres."])]},
   {"id": "contact", "t": "Contact presse",
    "sub": "Une ligne, et c'est celle du fondateur.",
    "blocks": [
     ("p", ["La ligne presse est amine@harchcorp.com — la boîte du "
            "fondateur, celle-là même que pointe le fichier security.txt. "
            "Entretiens et vérifications : le journal des versions cite ses "
            "commits, et le dossier de preuve porte les empreintes — "
            "vérifier ne demande pas notre coopération."]),
     ("links", [
       ("mailto:" + PRESS_EMAIL, "amine@harchcorp.com", "La ligne presse — réponse par courriel."),
       ("/newsroom", "Salle de presse", "Le registre public tel que publié."),
       ("/proof", "Le dossier de preuve", "Pour vérifier : empreintes et batteries rejouables.")])]},
   {"id": "faq", "t": "Questions",
    "sub": "Trois depuis le bureau.",
    "blocks": [
     ("faq", [
       ("Pouvons-nous recouper les affirmations avant publication ?",
        "Oui — le journal des versions cite ses commits, le dossier de preuve porte les empreintes et les commandes de reconstruction. Vérifier ne demande pas notre coopération."),
       ("En quels formats les logos existent-ils ?",
        "En SVG, tels que le site les sert — aucune variante raster ou source n'est publiée. S'il manque un format pour votre média, demandez-le à la ligne presse."),
       ("Qui parle sur le record ?",
        "Le fondateur, Amine Harchelkorane — la boîte presse ci-dessus l'atteint directement.")])]}
  ]}
},

# ===========================================================================
# 8 — /demo : Demo
# ===========================================================================
"demo": {
 "prio": "0.8",
 "en": {
  "eyebrow": "Demo",
  "title": "Demo",
  "claim": ("What a demo actually covers: the M1→M5 parcours on real lab "
            "data, a live TLS scan, and a CBOM read together — three "
            "formats, honestly bounded."),
  "meta": ("Book a Harch Security demo: 30, 45 or 90 minutes covering the "
           "live TLS scan, a CBOM read and the M1–M5 platform parcours on "
           "real pinned lab artifacts."),
  "cta1": ("Book a demo", "/contact"),
  "cta2": ("Try the scan first", "/pqc-scan"),
  # CHANTIER 115 — ligne de preuve du hero : la page démo est une page de
  # conversion du parcours d'argent (audit VLM : « no trust signals on
  # viewport, booking flow unknown ») — les faits déjà publiés sur la page
  # montent sous le CTA : SLA de réponse, trois formats, bilingue.
  "proof": ["Reply within 1 business day", "30 / 45 / 90 min formats", "EN / FR"],
  "trail": [("Get started", "/get-started")],
  "sections": [
   {"id": "covers", "t": "What a demo covers",
    "sub": "Three things, and the boundary around them is part of the demo.",
    "blocks": [
     ("cards", [
       ("A live TLS scan (M5)", "One handshake against a host you name, verdicts read line by line — the same public scan, narrated."),
       ("A CBOM read", "The pinned laboratory CBOM on /platform: assets, relations, blind spots — what an inventory actually looks like."),
       ("The M1→M5 parcours", "Explorer, dependency paths, governed approvals, migration sequencing — how the pieces chain on real recorded data.")]),
     ("p", ["The parcours runs on pinned laboratory artifacts — the honest "
            "boundary, stated up front: a demo is not a run against your "
            "estate. Your own host enters only through the free scan, which "
            "is one read-only handshake you authorize."])]},
   {"id": "formats", "t": "Three formats",
    "sub": "Distinct contents — not the same slide deck at three lengths.",
    "blocks": [
     ("table", (("Format", "Duration", "Audience", "What it contains"), [
        ("Scan walkthrough", "30 min", "Security leads", "The live scan, verdict reading, what the free tool covers and what the assessment adds"),
        ("Scan + CBOM", "45 min", "Security leads and engineers", "The scan, then a guided CBOM read — inventory, relations, where RSA hides"),
        ("Full parcours", "90 min", "Engineers and management together", "The M1→M5 chain end to end, your host scanned live, sequencing and roadmap questions")]))]},
   {"id": "prepare", "t": "Ten minutes of preparation",
    "sub": "A checklist — everything on it is optional except the first.",
    "blocks": [
     ("list", [
       "A hostname you are comfortable having scanned — public host, one read-only handshake, your call (we can scan one of ours instead).",
       "The questions you actually have — a demo answers them or says it cannot.",
       "Who attends: technical, management, or both (this picks the format).",
       "Nothing else: no prep call, no material to send. An NDA can be requested before the session."])]},
   {"id": "logistics", "t": "Booking and logistics",
    "sub": "A request — no calendar integration, honestly.",
    "blocks": [
     ("list", [
       "Booking is the contact form with the demo topic preselected — confirmed by email, scheduled by reply.",
       "The site has no embedded calendar and no booking bot; that is deliberate.",
       "Remote sessions, English or French — both on request.",
       "A demo creates no engagement and is not billed; billed work happens under a written scope with published fees."])]},
   {"id": "faq", "t": "Questions",
    "sub": "Four that come up at booking time.",
    "blocks": [
     ("faq", [
       ("Is a demo billed?",
        "No — a demo is a conversation. Billed work happens under a written scope with published fees; talking costs nothing."),
       ("Will you run the platform against our systems?",
        "No — the parcours runs on pinned laboratory artifacts. Your host enters only through the free scan: one read-only handshake you authorize."),
       ("Can engineers and management attend the same session?",
        "Yes — that is exactly the 90-minute format. The 45-minute one splits the difference; the 30-minute one stays technical."),
       ("In which language does the demo run?",
        "English or French, both on request — the delivery is bilingual.")])]}
  ]},
 "fr": {
  "eyebrow": "Démonstration",
  "title": "Démonstration",
  "claim": ("Ce qu'une démo couvre réellement : le parcours M1→M5 sur des "
            "données réelles de laboratoire, un scan TLS en direct, et une "
            "lecture de CBOM — trois formats, frontières énoncées."),
  "meta": ("Réserver une démo Harch Security : 30, 45 ou 90 minutes couvrant "
           "le scan TLS en direct, la lecture d'un CBOM et le parcours M1→M5 "
           "de la plateforme sur des artefacts épinglés."),
  "cta1": ("Réserver une démo", "/contact"),
  "cta2": ("Essayer d'abord le scan", "/pqc-scan"),
  # CHANTIER 115 — ligne de preuve du hero (miroir FR de l'édition EN).
  "proof": ["Réponse sous 1 jour ouvré", "Formats 30 / 45 / 90 min", "EN / FR"],
  "trail": [("Démarrer", "/get-started")],
  "sections": [
   {"id": "covers", "t": "Ce que couvre une démo",
    "sub": "Trois choses — et la frontière autour d'elles fait partie de la démo.",
    "blocks": [
     ("cards", [
       ("Un scan TLS en direct (M5)", "Une poignée vers un hôte que vous nommez, verdicts lus ligne à ligne — le même scan public, narré."),
       ("Une lecture de CBOM", "Le CBOM de laboratoire épinglé sur /platform : actifs, relations, angles morts — à quoi ressemble un vrai inventaire."),
       ("Le parcours M1→M5", "Explorateur, chemins de dépendances, approbations gouvernées, séquençage de migration — comment les pièces s'enchaînent sur des données réellement enregistrées.")]),
     ("p", ["Le parcours tourne sur des artefacts de laboratoire épinglés — "
            "la frontière honnête, dite d'emblée : une démo n'est pas une "
            "exécution contre votre parc. Votre hôte n'entre que par le scan "
            "gratuit, une poignée en lecture seule que vous autorisez."])]},
   {"id": "formats", "t": "Trois formats",
    "sub": "Des contenus distincts — pas le même deck à trois longueurs.",
    "blocks": [
     ("table", (("Format", "Durée", "Auditoire", "Ce qu'il contient"), [
        ("Parcours du scan", "30 min", "Responsables sécurité", "Le scan en direct, la lecture des verdicts, ce que l'outil gratuit couvre et ce que l'évaluation ajoute"),
        ("Scan + CBOM", "45 min", "Responsables et ingénieurs", "Le scan, puis une lecture guidée de CBOM — inventaire, relations, où se cache RSA"),
        ("Parcours complet", "90 min", "Ingénieurs et direction ensemble", "La chaîne M1→M5 de bout en bout, votre hôte scanné en direct, questions de séquençage et de feuille de route")]))]},
   {"id": "prepare", "t": "Dix minutes de préparation",
    "sub": "Une liste — tout y est optionnel sauf la première ligne.",
    "blocks": [
     ("list", [
       "Un nom d'hôte que vous êtes à l'aise de faire scanner — hôte public, une poignée en lecture seule, votre décision (nous pouvons scanner l'un des nôtres à la place).",
       "Les questions que vous avez vraiment — une démo y répond ou dit qu'elle ne peut pas.",
       "Qui assiste : technique, direction, ou les deux (c'est ce qui choisit le format).",
       "Rien d'autre : pas d'appel de préparation, pas de matériel à envoyer. Un NDA peut être demandé avant la session."])]},
   {"id": "logistics", "t": "Réservation et logistique",
    "sub": "Une demande — pas d'intégration d'agenda, honnêtement.",
    "blocks": [
     ("list", [
       "La réservation passe par le formulaire de contact avec le sujet démo présélectionné — confirmée par courriel, agendée en réponse.",
       "Le site n'a ni agenda intégré ni robot de réservation ; c'est délibéré.",
       "Sessions à distance, anglais ou français — les deux sur demande.",
       "Une démo ne crée aucun engagement et n'est pas facturée ; le travail facturé se fait sous périmètre écrit et tarifs publiés."])]},
   {"id": "faq", "t": "Questions",
    "sub": "Quatre qui reviennent au moment de réserver.",
    "blocks": [
     ("faq", [
       ("Une démo est-elle facturée ?",
        "Non — une démo est une conversation. Le travail facturé se fait sous périmètre écrit et tarifs publiés ; parler ne coûte rien."),
       ("Ferez-vous tourner la plateforme sur nos systèmes ?",
        "Non — le parcours tourne sur des artefacts de laboratoire épinglés. Votre hôte n'entre que par le scan gratuit : une poignée en lecture seule que vous autorisez."),
       ("Ingénieurs et direction peuvent-ils assister à la même session ?",
        "Oui — c'est exactement le format de 90 minutes. Celui de 45 fait l'entre-deux ; celui de 30 reste technique."),
       ("En quelle langue la démo se déroule-t-elle ?",
        "Anglais ou français, les deux sur demande — l'accompagnement est bilingue.")])]}
  ]}
},

# ===========================================================================
# 9 — /leadership : Leadership
# ===========================================================================
"leadership": {
 "prio": "0.6",
 "en": {
  "eyebrow": "Leadership",
  "title": "Leadership",
  "claim": ("The verifiable part is small and true: a founder, a direct "
            "line, and four areas of responsibility — nothing invented "
            "around them."),
  "meta": ("Harch Security leadership: founder Amine Harchelkorane, the "
           "direct contact line, and the four covered areas — product, "
           "engineering, cryptographic research, operations."),
  "cta1": ("Write to the founder", "mailto:" + PRESS_EMAIL),
  "cta2": ("See open roles", "/careers"),
  "trail": [("Company", "/about")],
  "sections": [
   {"id": "founder", "t": "The founder",
    "sub": "One name, one line — and no invented biography around it.",
    "blocks": [
     ("p", ["Harch Security is led by its founder, Amine Harchelkorane. The "
            "line is direct: the press, the security reports and the "
            "business mail all land in the same mailbox, "
            "amine@harchcorp.com — and it is read.",
            "There is no crafted bio on this page, deliberately: the "
            "verifiable record is the published work — the site, the "
            "repository, the changelog. Where a résumé would sit, we point "
            "at that instead."]),
     ("links", [
       ("mailto:" + PRESS_EMAIL, "amine@harchcorp.com", "The founder's mailbox — direct."),
       ("/contact", "Contact", "The form for everything that is not a direct line."),
       ("/changelog", "The changelog", "What shipped and when — the public record.")])]},
   {"id": "areas", "t": "The four covered areas",
    "sub": "Leadership as responsibilities, not as a chart of names.",
    "blocks": [
     ("cards", [
       ("Product", "The five platform modules and their sequencing — the transformation system on /platform."),
       ("Engineering", "The build system itself: a site generated, tested and deployed from a repository — /proof."),
       ("Cryptographic research", "The knowledge center and the published knowledge base behind the scan — /pqc, /crypto-intelligence."),
       ("Operations", "Delivery under the written method, 24/7 incident response included — /method, /services.")])]},
   {"id": "record", "t": "The record over the résumé",
    "sub": "What can be verified, in place of what would be claimed.",
    "blocks": [
     ("p", ["Leadership pages usually carry bios and headshots; this one "
            "carries pointers to work that can be checked instead. Three "
            "will do for a start:"]),
     ("links", [
       ("/changelog", "The changelog", "What shipped, when, from the repository's own history."),
       ("/proof", "The proof dossier", "Fingerprints, replayable batteries, honest boundaries."),
       ("/newsroom", "The newsroom", "The public record as it is published.")])]},
   {"id": "join", "t": "Joining",
    "sub": "The team grows against real work.",
    "blocks": [
     ("p", ["Open roles and the hiring posture are on the careers page — "
            "the work is real, the bar is stated, and the process is "
            "documented there."]),
     ("links", [
       ("/careers", "Careers", "Open roles and how the hiring runs.")])]},
   {"id": "faq", "t": "Questions",
    "sub": "Three this page anticipates.",
    "blocks": [
     ("faq", [
       ("Who leads Harch Security?",
        "The founder, Amine Harchelkorane. The mailbox on this page reaches him directly — it is the same line the security.txt file points to."),
       ("Is there a management team page with bios?",
        "No — leadership here is stated as four areas of responsibility, not as invented bios. What can be verified is the published work: the site, the repository, the changelog."),
       ("How do I reach leadership?",
        "amine@harchcorp.com — directly, or through the contact form if a written trail suits better.")])]}
  ]},
 "fr": {
  "eyebrow": "Direction",
  "title": "Direction",
  "claim": ("La partie vérifiable est petite et vraie : un fondateur, une "
            "ligne directe, et quatre domaines de responsabilité — rien "
            "d'inventé autour."),
  "meta": ("Direction Harch Security : le fondateur Amine Harchelkorane, la "
           "ligne de contact directe, et les quatre domaines couverts — "
           "produit, ingénierie, recherche cryptographique, opérations."),
  "cta1": ("Écrire au fondateur", "mailto:" + PRESS_EMAIL),
  "cta2": ("Voir les rôles ouverts", "/careers"),
  "trail": [("Entreprise", "/about")],
  "sections": [
   {"id": "founder", "t": "Le fondateur",
    "sub": "Un nom, une ligne — et aucune biographie inventée autour.",
    "blocks": [
     ("p", ["Harch Security est menée par son fondateur, Amine "
            "Harchelkorane. La ligne est directe : la presse, les rapports "
            "de sécurité et le courrier d'affaires atterrissent dans la "
            "même boîte, amine@harchcorp.com — et elle est lue.",
            "Il n'y a aucune biographie façonnée sur cette page, "
            "délibérément : le registre vérifiable, c'est le travail publié "
            "— le site, le dépôt, le journal des versions. Là où un CV "
            "serait assis, on pointe cela à la place."]),
     ("links", [
       ("mailto:" + PRESS_EMAIL, "amine@harchcorp.com", "La boîte du fondateur — directe."),
       ("/contact", "Contact", "Le formulaire pour tout ce qui n'est pas une ligne directe."),
       ("/changelog", "Le journal des versions", "Ce qui a été livré, et quand — le registre public.")])]},
   {"id": "areas", "t": "Les quatre domaines couverts",
    "sub": "La direction comme des responsabilités, pas comme un organigramme de noms.",
    "blocks": [
     ("cards", [
       ("Produit", "Les cinq modules de la plateforme et leur séquençage — le système de transformation sur /platform."),
       ("Ingénierie", "Le système de build lui-même : un site généré, testé et déployé depuis un dépôt — /proof."),
       ("Recherche cryptographique", "Le centre de connaissances et la base publiée derrière le scan — /pqc, /crypto-intelligence."),
       ("Opérations", "La livraison sous la méthode écrite, réponse aux incidents 24h/24 comprise — /method, /services.")])]},
   {"id": "record", "t": "Le registre plutôt que le CV",
    "sub": "Ce qui peut se vérifier, à la place de ce qui serait affirmé.",
    "blocks": [
     ("p", ["Les pages de direction portent d'ordinaire des bios et des "
            "portraits ; celle-ci porte des pointeurs vers du travail qui "
            "se vérifie. Trois suffisent pour commencer :"]),
     ("links", [
       ("/changelog", "Le journal des versions", "Ce qui a été livré, quand, depuis l'historique du dépôt."),
       ("/proof", "Le dossier de preuve", "Empreintes, batteries rejouables, frontières honnêtes."),
       ("/newsroom", "La salle de presse", "Le registre public tel que publié.")])]},
   {"id": "join", "t": "Rejoindre",
    "sub": "L'équipe grandit contre du vrai travail.",
    "blocks": [
     ("p", ["Les rôles ouverts et la posture d'embauche sont sur la page "
            "carrières — le travail est réel, l'exigence est énoncée, et le "
            "processus y est documenté."]),
     ("links", [
       ("/careers", "Carrières", "Les rôles ouverts et le déroulement des recrutements.")])]},
   {"id": "faq", "t": "Questions",
    "sub": "Trois auxquelles cette page s'attend.",
    "blocks": [
     ("faq", [
       ("Qui dirige Harch Security ?",
        "Le fondateur, Amine Harchelkorane. La boîte de cette page l'atteint directement — c'est la même ligne que pointe le fichier security.txt."),
       ("Existe-t-il une page d'équipe de direction avec des bios ?",
        "Non — la direction ici s'énonce comme quatre domaines de responsabilité, pas comme des bios inventées. Ce qui peut se vérifier, c'est le travail publié : le site, le dépôt, le journal des versions."),
       ("Comment joindre la direction ?",
        "amine@harchcorp.com — directement, ou par le formulaire de contact si une trace écrite convient mieux.")])]}
  ]}
},

# ===========================================================================
# 10 — /sitemap-page : Site index A–Z (les listes sont calculées au build
# par build_a2z depuis les modules site_data_* ; seuls les libellés
# localisés vivent ici).
# ===========================================================================
"sitemap": {
 "prio": "0.4",
 "route": "/sitemap-page",
 "en": {
  "eyebrow": "Site index",
  "title": "Site index A–Z",
  "claim": ("The whole map, built from the same data that builds the pages: "
            "every route, grouped by section, with a count the build itself "
            "reconciles."),
  "meta": ("The full site index of harchsecurity.tech — every page by "
           "section: products, solutions, industries, services, glossary, "
           "PQC center, platform, company and the structural pages."),
  "cta1": ("Scan an endpoint", "/pqc-scan"),
  "cta2": ("Get started", "/get-started"),
  "trail": [("Company", "/about")],
  "labels": {
    "count_t": "The count, reconciled at build",
    "count_s": "The counters below are computed from the same data modules that generate the pages — they cannot disagree with the build.",
    "pages": "HTML pages, EN+FR",
    "langs": "languages, full parity",
    "products_n": "product pages",
    "gloss_n": "glossary terms",
    "pqc_n": "PQC knowledge-center pages",
    "notes_n": "blog notes",
    "catalog_t": "Products",
    "catalog_s": "The hub, the seven groups and every capability page.",
    "solutions_t": "Solutions, industries, services, partners",
    "solutions_s": "Use cases, sectors, delivery and the three partner tracks.",
    "knowledge_t": "Knowledge",
    "knowledge_s": "The glossary, the post-quantum center, the blog and the resources.",
    "platform_t": "Platform and offers",
    "platform_s": "The transformation system, the tools and the fee pages.",
    "company_t": "Company, legal and structure",
    "company_s": "The about pages, the legal set, the get-started funnel and the ten structural pages.",
    "hub_products": "Products hub",
    "hub_solutions": "Solutions hub",
    "hub_industries": "Industries hub",
    "hub_services": "Services hub",
    "hub_glossary": "Glossary index",
    "hub_partners": "Partners hub",
    "hub_pqc": "PQC knowledge center",
    "hub_blog": "Blog",
    "hub_resources": "Resources hub",
    "col_groups": "Groups",
    "col_products": "Product pages",
    "col_solutions": "Solutions",
    "col_industries": "Industries",
    "col_services": "Services",
    "col_partners": "Partners",
    "col_glossary": "Glossary — A–Z",
    "col_pqc": "Post-quantum readiness",
    "col_notes": "Blog notes",
    "col_platform": "Platform and tools",
    "col_fees": "Fees and support",
    "col_company": "Company",
    "col_legal": "Legal",
    "col_start": "Start",
    "col_structure": "Structural pages",
    "home": "Home",
    "design_system": "Design system (internal reference)"
  },
  "sections": []},
 "fr": {
  "eyebrow": "Index du site",
  "title": "Index A–Z du site",
  "claim": ("La carte entière, construite depuis les mêmes données qui "
            "construisent les pages : chaque route, par section, avec un "
            "compte que le build réconcilie lui-même."),
  "meta": ("L'index complet de harchsecurity.tech — chaque page par "
           "section : produits, solutions, secteurs, services, glossaire, "
           "centre PQC, plateforme, entreprise et pages structurelles."),
  "cta1": ("Scanner un point", "/pqc-scan"),
  "cta2": ("Démarrer", "/get-started"),
  "trail": [("Entreprise", "/about")],
  "labels": {
    "count_t": "Le compte, réconcilié au build",
    "count_s": "Les compteurs ci-dessous se calculent depuis les mêmes modules de données qui génèrent les pages — ils ne peuvent pas contredire le build.",
    "pages": "pages HTML, EN+FR",
    "langs": "langues, parité complète",
    "products_n": "pages produit",
    "gloss_n": "termes au glossaire",
    "pqc_n": "pages au centre PQC",
    "notes_n": "notes de blog",
    "catalog_t": "Produits",
    "catalog_s": "Le hub, les sept groupes et chaque page de capacité.",
    "solutions_t": "Solutions, secteurs, services, partenaires",
    "solutions_s": "Cas d'usage, secteurs, livraison et les trois parcours partenaires.",
    "knowledge_t": "Savoir",
    "knowledge_s": "Le glossaire, le centre post-quantique, le blog et les ressources.",
    "platform_t": "Plateforme et offres",
    "platform_s": "Le système de transformation, les outils et les pages de tarifs.",
    "company_t": "Entreprise, légal et structure",
    "company_s": "Les pages société, l'ensemble légal, l'entonnoir de démarrage et les dix pages structurelles.",
    "hub_products": "Hub produits",
    "hub_solutions": "Hub solutions",
    "hub_industries": "Hub secteurs",
    "hub_services": "Hub services",
    "hub_glossary": "Index du glossaire",
    "hub_partners": "Hub partenaires",
    "hub_pqc": "Centre de connaissances PQC",
    "hub_blog": "Blog",
    "hub_resources": "Hub ressources",
    "col_groups": "Groupes",
    "col_products": "Pages produit",
    "col_solutions": "Solutions",
    "col_industries": "Secteurs",
    "col_services": "Services",
    "col_partners": "Partenaires",
    "col_glossary": "Glossaire — A–Z",
    "col_pqc": "Préparation post-quantique",
    "col_notes": "Notes de blog",
    "col_platform": "Plateforme et outils",
    "col_fees": "Tarifs et assistance",
    "col_company": "Entreprise",
    "col_legal": "Légal",
    "col_start": "Démarrer",
    "col_structure": "Pages structurelles",
    "home": "Accueil",
    "design_system": "Système de design (référence interne)"
  },
  "sections": []}
},
}
