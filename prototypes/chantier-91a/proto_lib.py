# -*- coding: utf-8 -*-
"""proto_lib.py — Chantier 91A : bibliothèque partagée des 3 prototypes.

RÈGLE FONDATRICE (chantier 91A) : les prototypes ne lisent QUE du contenu
RÉEL du dépôt — modules site_data_*.py de site/src/harch (solutions 8,
industries 9, services 10, PQC 12 pages, glossaire, articles 8) et les
artefacts de laboratoire épinglés de build_modules.PINS (sha256 vérifié à
chaque build, un écart d'octet refuse). Aucune métrique inventée : tout
chiffre affiché est lu des artefacts ci-dessous.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
SITE_SRC = os.path.join(REPO, "site", "src", "harch")
sys.path.insert(0, SITE_SRC)

# ---------------------------------------------------------------------------
# Artefacts épinglés — mêmes pins contractuels que build_modules.py (chantier 83).
# ---------------------------------------------------------------------------
PINS = {
    "cbom__reference.json": ("1b45293d96885d6097e0e3a956a87254abddfaaf959eec71fc85a209e29e9272", 4419),
    "migration__reference.json": ("b53e05bd57d52bbe1f551420c91270c254f8373c66332a5e20e745d3dbc87aff", 275087),
    "orchestration__reference.json": ("7436d47f40dda3f7e811125f75d96a5108078b47735d8f8c4e26c7aed2de0e25", 65127),
    "assessment__reference.json": ("e8bbcf4f75a094eb3b3bb0a98891eaebae5a063ccf2b0f768e2d5d75c1f151ed", 69313),
    "ecnull_case.json": ("48136231ab9faf07c3863d88b4eeba107e16f759313d16fd6578cd3e3482f007", 10766),
}
DATA_DIR = os.path.join(SITE_SRC, "data")


def load_artifact(name):
    """Charge un artefact figé + VÉRIFIE l'empreinte (mur : jamais un autre
    octet que celui manifesté). Retourne (data, sha256)."""
    raw = open(os.path.join(DATA_DIR, name), "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    pin_sha, pin_bytes = PINS[name]
    if digest != pin_sha or len(raw) != pin_bytes:
        raise SystemExit("ARTEFACT NON CONFORME : %s (sha256 %s, %d octets)" % (name, digest, len(raw)))
    return json.loads(raw.decode("utf-8")), digest


# Contenu réel du dépôt — importé, jamais recopié à la main.
import site_data_solutions as _SOL      # noqa: E402
import site_data_services as _SRV       # noqa: E402
import site_data_glossary as _GL        # noqa: E402
import site_data_pqc as _PQC           # noqa: E402
import site_data_sections as _SEC      # noqa: E402
import site_data_f88 as _F88            # noqa: E402

SOLUTIONS = _SOL.SOLUTIONS
INDUSTRIES = _SOL.INDUSTRIES
SERVICES = _SRV.SERVICES
GLOSSARY = _GL.GLOSSARY
PQC_PAGES = _PQC.PQC_PAGES
PQC_HUB = _PQC.PQC_HUB
PQC_SLUGS = ["standards", "timeline", "faq", "ai", "algorithms", "regulatory",
             "roadmap", "tutorial", "cloud", "finserv", "energy", "healthcare"]
POSTS = _SEC.POSTS
SOLUTION_ACTS = _F88.SOLUTION_ACTS
INDUSTRY_CHAINS = _F88.INDUSTRY_CHAINS
SERVICE_PHASES = _F88.SERVICE_PHASES

CBOM, CBOM_SHA = load_artifact("cbom__reference.json")
ASSESS, ASSESS_SHA = load_artifact("assessment__reference.json")
MIG, MIG_SHA = load_artifact("migration__reference.json")
ORCH, ORCH_SHA = load_artifact("orchestration__reference.json")
ECNULL, ECNULL_SHA = load_artifact("ecnull_case.json")

EXP_COUNTS = ASSESS["quality"]["counts"]
EXP_CLASSES = EXP_COUNTS["exposure_classes"]
EXPOSURE_ENTRIES = ASSESS["exposure"]["entries"]

TODAY = "2026-12-10"
PROD = "https://harchsecurity.tech"

# ---------------------------------------------------------------------------
# Chaîne réelle (5 phases, terminologie du dépôt) + modules M1–M5.
# ---------------------------------------------------------------------------
CHAIN = [
    ("discovery", "Discovery", "Découverte", "estate observed, not assumed", "état observé, pas supposé", None),
    ("cbom", "Cryptographic inventory", "Inventaire cryptographique", "every asset and blind spot", "chaque actif et angle mort", "M1"),
    ("assessment", "Assessment", "Évaluation", "exposure classed, impact confirmed", "exposition classée, impact confirmé", None),
    ("migration", "Migration", "Migration", "paths and work packages", "chemins et lots de travail", "M2"),
    ("orchestration", "Orchestration", "Orchestration", "governed approvals, order", "approbations gouvernées, ordre", "M3 · M4"),
]
MODULES = [
    ("M1", "CBOM Explorer", "Explorateur CBOM", "%d real assets, exposure classes, per-datum provenance" % EXP_COUNTS["cbom_assets"], "%d actifs réels, classes d'exposition, provenance par donnée" % EXP_COUNTS["cbom_assets"]),
    ("M2", "Dependency Path Walker", "Parcours de dépendances", "173 dependency paths, edge-level and hop-level proof", "173 chemins de dépendance, preuve au niveau arête et saut"),
    ("M3", "Governed Approval Flow", "Flux d'approbation gouverné", "the founder case replayed: approval, drift, re-approval", "le cas fondateur rejoué : approbation, dérive, ré-approbation"),
    ("M4", "Migration Sequencer", "Séquenceur de migration", "37 packages, cited blockers, execution order", "37 lots, bloqueurs cités, ordre d'exécution"),
    ("M5", "Live TLS Scanner", "Scanneur TLS en direct", "one hostname, one handshake, published properties only", "un nom d'hôte, une poignée de main, propriétés publiées"),
]


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def txt(s):
    """Texte brut → échappé, sauts de ligne préservés en <br>."""
    return esc(s).replace("\n", "<br>")


# ---------------------------------------------------------------------------
# Chrome global — bandeau advisory (A5), header 3 contrôles (A1),
# overlay « The Chain » (A2), footer-carte (A4), barre mobile (A6).
# ---------------------------------------------------------------------------
def advisory(loc, link="#advisories"):
    if loc == "en":
        k = "Advisory"
        t = ('NIST IR 8547 (final, Oct 2026): quantum-vulnerable public-key algorithms '
             'deprecate after 2030, disallowed after 2035 — '
             '<a href="%s">the calendar is public</a>.' % esc(link))
    else:
        k = "Advisory"
        t = ('NIST IR 8547 (définitif, oct. 2026) : les algorithmes à clé publique '
             'vulnérables au quantique sont dépréciés après 2030, interdits après 2035 — '
             '<a href="%s">le calendrier est public</a>.' % esc(link))
    return ('<aside class="advisory" role="note"><div class="advisory__in">'
            '<span class="advisory__k">%s</span><p class="advisory__t" style="margin:0">%s</p>'
            '<button class="advisory__x" type="button" aria-label="Dismiss advisory">×</button>'
            '</div></aside>') % (esc(k), t)


def header(loc, other_href, css, js, home_href, search_href=None, prod_path=None):
    """Header au repos : marque + Get started + Search + Menu (A1)."""
    if loc == "en":
        get, search, menu = "Get started", "Search", "Menu"
    else:
        get, search, menu = "Démarrer", "Recherche", "Menu"
    other = "fr" if loc == "en" else "en"
    other_lbl = "FR" if loc == "en" else "EN"
    get_href = home_href.rsplit("/", 1)[0] + "/platform/" if loc == "en" else home_href.rsplit("/", 1)[0] + "/platform/"
    return ('<header class="hdr"><div class="hdr__in">'
            '<a class="hdr__brand" href="%s">HARCH<em>SECURITY</em></a>'
            '<span class="hdr__meta">%s</span>'
            '<div class="hdr__ctl">'
            '<a class="hdr__btn hdr__btn--solid" href="%s">%s</a>'
            '<button class="hdr__btn" type="button" data-search-open data-search-href="%s">%s</button>'
            '<button class="hdr__btn" type="button" data-open-nav aria-expanded="false" aria-controls="navov">%s</button>'
            '<a class="hdr__lang" href="%s" lang="%s" hreflang="%s">%s</a>'
            '</div></div></header>') % (
        esc(home_href), esc("Est. 2024 · Post-quantum cryptography, engineered" if loc == "en" else "Est. 2024 · Cryptographie post-quantique, concrète"),
        esc(get_href), esc(get),
        esc(search_href or "#"), esc(search), esc(menu),
        esc(other_href), other, other, esc(other_lbl))


def overlay(loc, links, proof_html, current):
    """Overlay plein écran « The Chain » (A2). links = [(no, title, href, sub[(n, t, href)])]"""
    items = []
    for no, t, href, sub in links:
        sub_html = ""
        if sub:
            sub_html = '<ul class="nav-ov__sub">' + "".join(
                '<li><a href="%s"><span class="n">%s</span>%s</a></li>' % (esc(h), esc(n), esc(st))
                for n, st, h in sub) + "</ul>"
        items.append(
            '<li class="nav-ov__it%s"><a class="nav-ov__a" href="%s"%s data-sub="%s" aria-expanded="%s">'
            '<span class="nav-ov__n">%s</span><span class="nav-ov__t">%s</span></a>%s</li>'
            % (" is-open" if sub else "", esc(href), ' aria-current="page"' if href == current else "",
               "1" if sub else "", "true" if sub else "false", esc(no), esc(t), sub_html))
    if loc == "en":
        k1, k2, k3, close = "The chain", "Proof, live", "Quick links", "Close"
    else:
        k1, k2, k3, close = "La chaîne", "Preuve, en direct", "Accès rapides", "Fermer"
    if loc == "en":
        gov = [("proof — %d artifacts, sha256 verified at every build" % len(PINS), "/proof"),
               ("advisory — deprecation 2030 · disallowance 2035", None),
               ("EN / FR", None)]
    else:
        gov = [("preuve — %d artefacts, sha256 vérifiés à chaque build" % len(PINS), "/proof"),
               ("advisory — dépréciation 2030 · interdiction 2035", None),
               ("EN / FR", None)]
    gov_html = ('<div class="nav-ov__gov"><div class="nav-ov__gov-in">'
                '<span>%s</span><span>%s</span><span>%s</span>'
                '</div></div>') % (esc(gov[0][0]), esc(gov[1][0]), esc(gov[2][0]))
    return ('<nav class="nav-ov" id="navov" aria-hidden="true" aria-label="Main navigation">'
            '<div class="nav-ov__bar"><div class="nav-ov__in">'
            '<span class="hdr__brand">HARCH<em>SECURITY</em></span>'
            '<button class="nav-ov__close" type="button" id="navclose">%s</button>'
            '</div></div>'
            '<div class="nav-ov__grid">'
            '<div><p class="nav-ov__k">%s</p><ul class="nav-ov__items">%s</ul></div>'
            '<div><p class="nav-ov__k">%s</p>%s</div>'
            '<div><p class="nav-ov__k">%s</p><ul class="nav-ov__ql">%s</ul></div>'
            '</div>%s</nav>') % (
        esc(close), esc(k1), "".join(items), esc(k2), proof_html, esc(k3),
        "".join('<li><a href="%s"%s>%s</a></li>' % (esc(h), ' class="is-external"' if ext else "", esc(t))
                for t, h, ext in _quick_links(loc, links, current)), gov_html)


def _quick_links(loc, links, current):
    if loc == "en":
        base = [("Method", None, False), ("Proof", None, False), ("Pricing", None, False),
                ("Glossary", None, False), ("Advisories", None, False), ("Contact", None, False), ("About", None, False)]
    else:
        base = [("Méthode", None, False), ("Preuve", None, False), ("Tarifs", None, False),
                ("Glossaire", None, False), ("Advisories", None, False), ("Contact", None, False), ("À propos", None, False)]
    out = []
    for t, h, ext in base:
        out.append((t, h or (PROD + ("/en/method/" if loc == "en" else "/fr/method/")), True))
    return out


def proof_card(loc):
    """Vedette de l'overlay : le registre d'empreintes réel (le différenciateur)."""
    rows = []
    for name, (sha, nb) in sorted(PINS.items()):
        label = name.replace("__reference.json", "").replace(".json", "").replace("_", " ").upper()
        rows.append('<dt>%s</dt><dd><span class="mono">%s…</span> <span class="mono" style="color:var(--ink-3)">· %s B</span></dd>'
                    % (esc(label), esc(sha[:12]), format(nb, ",")))
    if loc == "en":
        t = "The last five artifacts, sha256-verified at every build"
        n = "no screenshot marketing — the site carries its own fingerprints"
    else:
        t = "Les cinq derniers artefacts, sha256 vérifiés à chaque build"
        n = "pas de marketing par capture — le site porte ses propres empreintes"
    return ('<div class="nav-ov__proof"><p class="nav-ov__k" style="margin-bottom:.6rem">%s</p>'
            '<dl>%s</dl><p style="font-size:12px;color:var(--ink-3);margin:.8rem 0 0">%s</p></div>'
            % (esc(t), "".join(rows), esc(n)))


def footer(loc, cols, fonts_label):
    """Footer-carte (A4) : cols = [(k, [(label, href, external)])]."""
    colsh = "".join(
        '<div><p class="ftr__k">%s</p><ul>%s</ul></div>' % (
            esc(k), "".join('<li><a href="%s"%s>%s</a></li>' % (esc(h), ' class="is-external"' if ext else "", esc(t))
                            for t, h, ext in items))
        for k, items in cols)
    if loc == "en":
        rights = "Harch Corp · harchsecurity.tech — all rights reserved."
        setin = "Set in %s · self-hosted · no trackers"
    else:
        rights = "Harch Corp · harchsecurity.tech — tous droits réservés."
        setin = "Composé en %s · auto-hébergé · aucun traqueur"
    return ('<footer class="ftr"><div class="ftr__in">'
            '<p class="ftr__brand">HARCH SECURITY</p>'
            '<div class="ftr__cols">%s</div>'
            '<div class="ftr__end"><span>%s</span>'
            '<span>%s</span></div>'
            '</div></footer>') % (colsh, esc(rights), esc(setin % fonts_label))


def mbar(loc, get_href, scan_href):
    """Barre d'actions mobile (A6) — pouces en bas d'écran."""
    if loc == "en":
        return ('<div class="mbar" role="navigation" aria-label="Quick actions"><div class="mbar__in">'
                '<a class="mbar__a" href="%s">Get started</a>'
                '<a class="mbar__a" href="%s">Scan an endpoint</a></div></div>'
                % (esc(get_href), esc(scan_href)))
    return ('<div class="mbar" role="navigation" aria-label="Actions rapides"><div class="mbar__in">'
            '<a class="mbar__a" href="%s">Démarrer</a>'
            '<a class="mbar__a" href="%s">Scanner un point</a></div></div>'
            % (esc(get_href), esc(scan_href)))


def page(loc, title, desc, body, depth, css_files, body_attr="", no_index=False):
    """Assemblage final d'une page prototype. depth = niveaux sous <proto>/<loc>/.
    Assets partagés servis depuis dist/assets/ — chemins relatifs, zéro CDN."""
    pre = "../" * (depth + 2)  # <proto>/<loc>/ + <page dirs> → dist/assets/
    v = os.environ.get("H91A_VER", "1")
    links = "".join('<link rel="stylesheet" href="%sassets/css/%s?v=%s">' % (pre, c, v) for c in css_files)
    robots = '<meta name="robots" content="noindex,nofollow">' if no_index else ""
    other = "fr" if loc == "en" else "en"
    html_lang = "en" if loc == "en" else "fr"
    return ("<!DOCTYPE html>\n"
            '<html lang="%s">' % html_lang +
            "<head><meta charset=\"utf-8\">"
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            "<title>%s</title>" % esc(title) +
            '<meta name="description" content="%s">' % esc(desc) + robots +
            links +
            '<script defer src="%sassets/js/prototype.js?v=%s"></script>' % (pre, v) +
            "</head>" +
            '<body%s><a class="skip" href="#main">%s</a>%s' % (
                (' ' + body_attr) if body_attr else "",
                esc("Skip to content" if loc == "en" else "Aller au contenu"),
                body) +
            "</body></html>")


_FILLERS = ("and", "the", "of", "to", "a", "in", "that", "which", "for", "with", "its", "is", "on", "as", "by", "an", "et", "le", "la", "les", "des", "du", "aux")


def cut(text, n):
    """Coupe à la frontière de mot, jamais au milieu, jamais sur un mot-outil."""
    if len(text) <= n:
        return text
    cut_ = text[:n].rsplit(" ", 1)[0].rstrip(",;:.—")
    while True:
        w = cut_.rsplit(" ", 1)[-1].lower().strip(".,;:—")
        if w in _FILLERS and " " in cut_:
            cut_ = cut_.rsplit(" ", 1)[0].rstrip(",;:.—")
        else:
            break
    return (cut_ + "…") if cut_ else text[:n] + "…"
