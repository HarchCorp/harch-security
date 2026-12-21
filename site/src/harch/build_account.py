# -*- coding: utf-8 -*-
"""Chantier 118 — build_account.py : le Compte Recensement, écrans A→Z.

/account        — création de compte (60 s : e-mail + consentement), reprise
                  du coffre local existant, import d'un fichier de parc.
/account/estate — le tableau de bord du parc : ajouter des hôtes (coller,
                  ?hosts= depuis le scanner, suggestions crt.sh), scan réel
                  via /api/scan, compte à rebours d'expiration par hôte,
                  verdict PQC par couche, score de parc, export CSV + .ics
                  (J-30/14/7/1/J-J dans SON calendrier) + fichier de parc
                  signé exportable/importable, compteur « N/5 gratuits »,
                  mur au 6e hôte (9 €/mois par bloc de 25 — publié).

LE type de compte (docs/CHANTIER-118/A2Z-MAP.md §2.1) : un opérateur, un
parc, un compteur. Coffre local par décision assumée (privacy-first) ; la
création produit AUSSI un enregistrement serveur minimal via /api/lead
(topic=signup) pour que le fondateur sache qui a ouvert un compte. Phase 2
(sync Blob + alertes email) documentée — les URL, les écrans, les prix et
le mur ne changent pas quand elle arrive.

Les deux écrans sont noindex (écrans d'application, pas de contenu public)
et n'entrent pas au sitemap.
"""
import json
import os

import template as T
from template import esc, u, page, hero, hero_tool, section, faq
import build_site as B
from site_data_offers import CENSUS


# ---------------------------------------------------------------------------
# Chaîne du cycle de vie (le même vocabulaire que la carte A→Z)
# ---------------------------------------------------------------------------
_L = {
 "en": dict(
   signup_eyebrow="The one account",
   signup_title="Census account",
   signup_cta="Create my Census account — 60 seconds, no credit card",
   signup_email="Your e-mail",
   signup_email_ph="operator@company.com",
   signup_name="Name or company (optional)",
   signup_name_ph="Jane Doe",
   # CHANTIER 119 (lentille CISO) : le consentement devient une déclaration
   # de traitement professionnelle — la version précédente (« the founder
   # sees who opened an account ») était lue par l'audit VLM comme un
   # anti-signal entreprise (« could kill the conversion »). Le fait reste
   # identique et honnête : un enregistrement minimal, e-mail + date, pour
   # prévenir quand la phase 2 arrive.
   signup_consent=("I agree to a minimal server record — my e-mail and the "
                   "date — so we can notify me when server-side sync and "
                   "e-mail alerts ship. Nothing else is sent."),
   signup_running="Creating…",
   signup_done="Vault created — opening your estate…",
   signup_err_email="Enter a valid e-mail (operator@company.com).",
   signup_err_consent="The consent box is required — it is what the server record is for.",
   signup_err_exists=("You already have a vault on this browser. Continue below, or erase "
                      "it to start over."),
   cont_t="A vault exists on this browser",
   cont_d=("Continue as {email} — your estate lives in this browser and leaves it only "
           "when you export it."),
   cont_b="Open my estate",
   cont_erase="Erase this vault",
   cont_erased="Vault erased. You can create a new one.",
   import_t="Have an estate file?",
   import_d="Import a previously exported harch-estate.json — hosts and last scans land in the vault.",
   import_b="Import estate file",
   import_bad="This file is not a Harch estate file.",
   est_eyebrow="Census account",
   est_title="Your estate",
   est_cta="Add hosts",
   est_cta2="How the account works",
   add_t="Add hosts",
   add_d=("One hostname per line — paste your list. Anything scannable on port 443. "
          "First 5 hosts are free, forever."),
   add_ph="www.example.com\napi.example.com\nvpn.example.com",
   add_b="Add and scan",
   add_running="Scanning",
   add_empty="Enter at least one hostname.",
   add_bad="Not added (invalid hostname):",
   add_dup="Already in your estate:",
   add_limit="Free limit reached — the 6th host opens a block.",
   free_counter="free hosts left",
   free_counter_full="the next host opens a block",
   strip_hosts="hosts in your estate",
   strip_next="soonest expiry",
   strip_qv="quantum-vulnerable (measured)",
   strip_pq="negotiate the PQ hybrid",
   strip_none="—",
   strip_never="not scanned yet",
   sugg_t="Suggestions from public certificate logs",
   sugg_d=("crt.sh logs every certificate issued for a domain — the census effect: "
           "subdomains you may not know you own."),
   sugg_b="Suggest subdomains",
   sugg_ph="example.com",
   sugg_running="Reading the public log…",
   sugg_none="No additional subdomain found in the public log.",
   sugg_err="The public log (crt.sh) did not answer — try again later.",
   sugg_add="Add",
   tbl_host="Host",
   tbl_exp="Expires",
   tbl_pqc="Post-quantum verdict",
   tbl_tls="TLS",
   tbl_kex="Key exchange",
   tbl_act="Actions",
   tbl_rescan="Re-scan",
   tbl_del="Remove",
   tbl_never="not scanned yet",
   tbl_days="days",
   tbl_day="day",
   tbl_expired="EXPIRED",
   tbl_scanned="measured",
   score_t="Estate score",
   score_none="Add and scan hosts — the score computes from real measurements, not guesses.",
   score_qv=("hosts carry quantum-vulnerable public-key cryptography — "
             "measured against the NIST IR 8547 schedule"),
   score_ok="hosts measured — no quantum-vulnerable finding on their surfaces",
   score_cta="Get the written assessment — Baseline, €1,900 fixed",
   score_k="Estate exposure",
   exp_t="Exports",
   exp_ics="Calendar alerts (.ics)",
   exp_ics_d="D-30, D-14, D-7, D-1 and D-day — in YOUR calendar (Google, Outlook, Apple). No server needed.",
   exp_csv="Estate CSV",
   exp_csv_d="host, expiry, days, TLS, cipher, key exchange, verdicts — for the audit trail.",
   exp_file="Estate file (JSON)",
   exp_file_d="Your whole vault, signed by export date — move it to another browser or machine.",
   exp_imp="Import",
   path_k="NEW HERE?",
   path_t="The whole path is published",
   path_d="Ten steps from a free scan to a written assessment — drawn by us, stated openly.",
   path_b="Read the path",
   err_scan="The scan failed for",
   err_scan_dns="not resolvable",
   err_scan_net="unreachable",
   ics_prefix="TLS certificate expires",
 ),
 "fr": dict(
   signup_eyebrow="Le compte unique",
   signup_title="Compte Recensement",
   signup_cta="Créer mon compte Recensement — 60 secondes, sans carte",
   signup_email="Votre e-mail",
   signup_email_ph="operateur@entreprise.com",
   signup_name="Nom ou société (facultatif)",
   signup_name_ph="Jeanne Dupont",
   # CHANTIER 119 : cf. version EN — déclaration de traitement professionnelle.
   signup_consent=("J'accepte un enregistrement serveur minimal — mon e-mail "
                   "et la date — pour être prévenu quand la synchronisation "
                   "serveur et les alertes e-mail arrivent. Rien d'autre n'est "
                   "envoyé."),
   signup_running="Création…",
   signup_done="Coffre créé — ouverture de votre parc…",
   signup_err_email="Saisissez un e-mail valide (operateur@entreprise.com).",
   signup_err_consent="La case de consentement est requise — c'est elle qui fonde l'enregistrement serveur.",
   signup_err_exists=("Un coffre existe déjà sur ce navigateur. Continuez ci-dessous, ou "
                      "effacez-le pour repartir de zéro."),
   cont_t="Un coffre existe sur ce navigateur",
   cont_d=("Continuer en tant que {email} — votre parc vit dans ce navigateur et ne le "
           "quitte que si vous l'exportez."),
   cont_b="Ouvrir mon parc",
   cont_erase="Effacer ce coffre",
   cont_erased="Coffre effacé. Vous pouvez en créer un nouveau.",
   import_t="Vous avez un fichier de parc ?",
   import_d="Importez un harch-estate.json exporté auparavant — hôtes et derniers scans atterrissent dans le coffre.",
   import_b="Importer le fichier de parc",
   import_bad="Ce fichier n'est pas un fichier de parc Harch.",
   est_eyebrow="Compte Recensement",
   est_title="Votre parc",
   est_cta="Ajouter des hôtes",
   est_cta2="Comment le compte fonctionne",
   add_t="Ajouter des hôtes",
   add_d=("Un nom d'hôte par ligne — collez votre liste. Tout ce qui répond sur le port 443. "
          "Les 5 premiers hôtes sont gratuits, pour toujours."),
   add_ph="www.exemple.com\napi.exemple.com\nvpn.exemple.com",
   add_b="Ajouter et scanner",
   add_running="Scan",
   add_empty="Saisissez au moins un nom d'hôte.",
   add_bad="Non ajouté (nom d'hôte invalide) :",
   add_dup="Déjà dans votre parc :",
   add_limit="Limite gratuite atteinte — le 6e hôte ouvre un bloc.",
   free_counter="hôtes gratuits restants",
   free_counter_full="le prochain hôte ouvre un bloc",
   strip_hosts="hôtes dans votre parc",
   strip_next="expiration la plus proche",
   strip_qv="vulnérables au quantique (mesuré)",
   strip_pq="négocient l'hybride PQ",
   strip_none="—",
   strip_never="pas encore scanné",
   sugg_t="Suggestions issues des journaux publics de certificats",
   sugg_d=("crt.sh journalise chaque certificat émis pour un domaine — l'effet recensement : "
           "des sous-domaines que vous ne savez peut-être pas posséder."),
   sugg_b="Suggérer des sous-domaines",
   sugg_ph="exemple.com",
   sugg_running="Lecture du journal public…",
   sugg_none="Aucun sous-domaine supplémentaire trouvé dans le journal public.",
   sugg_err="Le journal public (crt.sh) n'a pas répondu — réessayez plus tard.",
   sugg_add="Ajouter",
   tbl_host="Hôte",
   tbl_exp="Expiration",
   tbl_pqc="Verdict post-quantique",
   tbl_tls="TLS",
   tbl_kex="Échange de clés",
   tbl_act="Actions",
   tbl_rescan="Re-scanner",
   tbl_del="Retirer",
   tbl_never="pas encore scanné",
   tbl_days="jours",
   tbl_day="jour",
   tbl_expired="EXPIRÉ",
   tbl_scanned="mesuré",
   score_t="Score du parc",
   score_none="Ajoutez et scannez des hôtes — le score se calcule sur des mesures réelles, pas sur des suppositions.",
   score_qv=("hôtes portent de la cryptographie à clé publique vulnérable au quantique — "
             "mesurée au calendrier NIST IR 8547"),
   score_ok="hôtes mesurés — aucun constat vulnérable au quantique sur leurs surfaces",
   score_cta="Obtenir l'évaluation écrite — Baseline, 1 900 € fixe",
   score_k="Exposition du parc",
   exp_t="Exports",
   exp_ics="Alertes calendrier (.ics)",
   exp_ics_d="J-30, J-14, J-7, J-1 et J-J — dans VOTRE calendrier (Google, Outlook, Apple). Aucun serveur requis.",
   exp_csv="CSV du parc",
   exp_csv_d="hôte, expiration, jours, TLS, suite, échange de clés, verdicts — pour la piste d'audit.",
   exp_file="Fichier de parc (JSON)",
   exp_file_d="Tout votre coffre, daté à l'export — à déplacer vers un autre navigateur ou une autre machine.",
   exp_imp="Importer",
   path_k="NOUVEAU ICI ?",
   path_t="Le chemin entier est publié",
   path_d="Dix étapes du scan gratuit à l'évaluation écrite — dessinées par nous, dites ouvertement.",
   path_b="Lire le chemin",
   err_scan="Le scan a échoué pour",
   err_scan_dns="non résolvable",
   err_scan_net="injoignable",
   ics_prefix="Expiration du certificat TLS",
 ),
}

VAULT_KEY = "harch.census.v1"
FREE_HOSTS = 5


def _noindex(html):
    """noindex,follow — écran d'application, pas une page de contenu.
    CHANTIER 119 (lentille CISO) : les widgets flottants de partage/aide sont
    retirés de ces deux écrans — l'audit VLM live lisait deux boutons sans
    étiquette en collision avec la bande de prix (« unclear purpose »). Un
    écran d'application n'est pas une page à partager."""
    import re as _re
    html = html.replace("</head>", '<meta name="robots" content="noindex,follow">\n</head>', 1)
    # les boutons FAB partent — les panneaux restent mais jamais ouvrables
    html = _re.sub(r'<button class="v111-fab[^>]*>.*?</button>', "", html, flags=_re.S)
    return html


# ---------------------------------------------------------------------------
# Le panneau de définition (CHANTIER 119) — « Census account » est expliqué
# à CÔTÉ du formulaire, pas en dessous du pli : l'audit VLM live demandait
# « is this a product name? a billing tier? » au premier viewport.
# ---------------------------------------------------------------------------
def _census_def_panel(loc):
    d = CENSUS[loc]
    if loc == "en":
        k = "The account, defined"
        definition = ("One account = one estate: every host you scan, its expiry "
                      "countdown and its post-quantum verdict, in one table.")
        bullets = [
            "Expiry countdown per host — the 2 a.m. outage number",
            ".ics alerts in YOUR calendar: D-30, D-14, D-7, D-day",
            "CSV + signed estate file — exportable at any time",
        ]
        priv = "Your estate lives in this browser — it never leaves unless you export it."
    else:
        k = "Le compte, défini"
        definition = ("Un compte = un parc : chaque hôte que vous scannez, son "
                      "compte à rebours d'expiration et son verdict "
                      "post-quantique, dans un seul tableau.")
        bullets = [
            "Compte à rebours par hôte — le nombre des pannes de 2 h",
            "Alertes .ics dans VOTRE calendrier : J-30, J-14, J-7, J-J",
            "CSV + fichier de parc signé — exportable à tout moment",
        ]
        priv = "Votre parc vit dans ce navigateur — il ne le quitte que si vous l'exportez."
    items = "".join("<li>%s</li>" % esc(x) for x in bullets)
    return (
        '<div class="census-def">'
        '<p class="census-def-k">%s</p>'
        '<p class="census-def-t">%s</p>'
        '<ul class="census-def-list">%s</ul>'
        '<p class="census-def-price">%s</p>'
        '<p class="census-def-priv">%s</p>'
        '</div>') % (esc(k), esc(definition), items,
                    esc(d["price_line"]), esc(priv))


# ---------------------------------------------------------------------------
# /account — création + reprise + import
# ---------------------------------------------------------------------------
def render_account(loc):
    d = CENSUS[loc]
    s = _L[loc]
    # CHANTIER 119 (r2) : « Privacy policy » devient un VRAI lien vers /privacy —
    # l'audit VLM : « a privacy statement that isn't clickable is an
    # overpromise ».
    priv_l = "Privacy policy" if loc == "en" else "Politique de confidentialité"
    priv_u = u(loc, "/privacy")
    form = (
        '<form class="est-form" data-acc-form>'
        '<input type="hidden" name="company_url" value="" data-acc-hp>'
        '<label class="est-label" for="acc-name">%s</label>'
        '<input class="est-input" id="acc-name" type="text" autocomplete="name" '
        'maxlength="200" placeholder="%s" data-acc-name>'
        '<label class="est-label" for="acc-email">%s</label>'
        '<input class="est-input" id="acc-email" type="email" required maxlength="254" '
        'autocomplete="email" placeholder="%s" data-acc-email>'
        '<label class="est-check"><input type="checkbox" data-acc-consent>'
        '<span>%s <a class="text-link" href="%s">%s</a>.</span></label>'
        '<p class="est-err" data-acc-err hidden></p>'
        '<button class="btn btn-acid btn-lg" type="submit" data-acc-btn><span>%s</span></button>'
        '</form>') % (
        esc(s["signup_name"]), esc(s["signup_name_ph"]),
        esc(s["signup_email"]), esc(s["signup_email_ph"]),
        esc(s["signup_consent"]), priv_u, esc(priv_l), esc(s["signup_cta"]))
    # Panneau « continuer » (remplace le formulaire si un coffre existe — JS)
    cont = (
        '<div class="est-cont" data-acc-cont hidden>'
        '<h3 class="est-cont-t">%s</h3>'
        '<p class="est-cont-d" data-acc-cont-d></p>'
        '<div class="est-cont-cta">'
        '<a class="btn btn-acid" href="%s"><span>%s</span></a>'
        '<button type="button" class="text-link" data-acc-erase>%s</button>'
        '</div>'
        '<p class="est-cont-note" data-acc-erased hidden>%s</p>'
        '</div>') % (
        esc(s["cont_t"]), esc(u(loc, "/account/estate")),
        esc(s["cont_b"]), esc(s["cont_erase"]), esc(s["cont_erased"]))
    tool = form + cont
    # CHANTIER 119 : panneau de définition à droite du formulaire — le hero
    # n'est plus un formulaire orphelin sur 40% de la largeur.
    body = hero_tool(loc, d["eyebrow"], s["signup_title"], d["claim"], tool,
                     u(loc, "/pricing") + "#census", s["est_cta2"],
                     art=_census_def_panel(loc))
    # CHANTIER 119 : la ligne de prix vit DANS le panneau de définition du
    # hero — plus de bande orpheline sous le hero (« orphaned content in a
    # sea of padding », audit VLM live).
    # Privacy — dite sans détour (docs/CHANTIER-118/A2Z-MAP.md §5)
    body += ('<section class="section reveal alt"><div class="container">'
             '<div class="v26-aside"><h3>%s</h3><p>%s</p>'
             '<p class="mod-note">%s</p></div></div></section>') % (
        esc(d["privacy_t"]), esc(d["privacy_d"]), esc(d["privacy_note"]))
    # Import d'un fichier de parc (le coffre voyage)
    body += ('<section class="section reveal"><div class="container">'
             '<div class="v26-aside"><h3>%s</h3><p>%s</p>'
             '<label class="btn btn-outline btn-sm"><span>%s</span>'
             '<input type="file" accept="application/json,.json" hidden data-acc-import>'
             '</label>'
             '<p class="est-err" data-acc-import-err hidden></p></div></div></section>') % (
        esc(s["import_t"]), esc(s["import_d"]), esc(s["import_b"]))
    body += section(d["includes_t"], _includes_grid(loc), cls="alt")
    body += section(T.C.UI[loc]["sections"]["faq"], faq(d["faq"]), cls="alt")
    html = page(loc, "/account", s["signup_title"] + B.BRAND_TAIL[loc],
                B.cut(d["claim"]), body, [(s["signup_title"], None)],
                extra_script=_account_js(loc))
    return _noindex(html)


def _includes_grid(loc):
    d = CENSUS[loc]
    cells = "".join(
        '<article class="card"><h3 class="card-t">%s</h3><p class="card-d">%s</p></article>'
        % (esc(t), esc(x)) for t, x in d["includes"])
    return '<div class="grid cards">%s</div>' % cells


# ---------------------------------------------------------------------------
# /account/estate — le tableau de bord
# ---------------------------------------------------------------------------
def render_estate(loc):
    d = CENSUS[loc]
    s = _L[loc]
    body = hero(loc, s["est_eyebrow"], s["est_title"],
                ("Every host you scan, its countdown and its post-quantum verdict — "
                 "in one table, in this browser." if loc == "en" else
                 "Chaque hôte que vous scannez, son compte à rebours et son verdict "
                 "post-quantique — dans un seul tableau, dans ce navigateur."),
                "#add", s["est_cta"], u(loc, "/pricing") + "#census",
                s["est_cta2"], primary_acid=True)
    # ---- 1. ajout des hôtes
    add = (
        '<form class="est-form" data-est-form id="add">'
        '<label class="est-label" for="est-hosts">%s</label>'
        '<textarea class="est-area" id="est-hosts" rows="4" spellcheck="false" '
        'autocomplete="off" placeholder="%s" data-est-hosts></textarea>'
        '<div class="est-row-btns">'
        '<button class="btn btn-acid" type="submit" data-est-add><span>%s</span></button>'
        '<p class="est-counter" data-est-counter></p>'
        '</div>'
        '<p class="est-err" data-est-err hidden></p>'
        '</form>') % (
        esc(s["add_t"]), esc(s["add_ph"]), esc(s["add_b"]))
    add_note = ('<p class="mod-note">%s</p>' % esc(s["add_d"]))
    # ---- 2. suggestions crt.sh
    sugg = (
        '<div class="est-sugg">'
        '<p class="est-sugg-t">%s</p><p class="est-sugg-d">%s</p>'
        '<div class="est-sugg-row">'
        '<input class="est-input" type="text" inputmode="url" spellcheck="false" '
        'placeholder="%s" data-sugg-domain>'
        '<button type="button" class="btn btn-outline btn-sm" data-sugg-btn><span>%s</span></button>'
        '</div>'
        '<p class="est-sugg-out" data-sugg-out hidden></p>'
        '<div class="chips" data-sugg-chips></div>'
        '</div>') % (
        esc(s["sugg_t"]), esc(s["sugg_d"]), esc(s["sugg_ph"]), esc(s["sugg_b"]))
    # ---- 3. le mur (le 6e hôte) — caché jusqu'au refus d'ajout
    wall = (
        '<div class="est-wall" data-est-wall hidden>'
        '<div><p class="offer-k">%s</p><h3 class="offer-t">%s</h3>'
        '<p class="offer-d">%s</p></div>'
        '<a class="btn btn-primary" href="%s"><span>%s</span></a></div>') % (
        esc(d["eyebrow"]), esc(d["wall_t"]), esc(d["wall_d"]),
        u(loc, "/pricing") + "#census", esc(d["wall_cta"]))
    # ---- 4. le tableau du parc (rendu JS)
    tbl_head = (
        '<thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead>'
        % (esc(s["tbl_host"]), esc(s["tbl_exp"]), esc(s["tbl_pqc"]),
           esc(s["tbl_tls"]), esc(s["tbl_kex"]), esc(s["tbl_act"])))
    tbl = ('<div class="est-table-wrap"><table class="est-table">%s'
           '<tbody data-est-body></tbody></table></div>'
           '<p class="est-empty mod-note" data-est-empty>%s</p>') % (
        tbl_head, esc(s["add_empty"]))
    # ---- 5. score de parc
    score = (
        '<div class="est-score" data-est-score hidden>'
        '<p class="offer-k">%s</p>'
        '<p class="est-score-n" data-est-score-n></p>'
        '<p class="est-score-cta"><a class="btn btn-primary" data-est-score-href href="%s">'
        '<span>%s</span></a></p></div>') % (
        esc(s["score_k"]),
        u(loc, "/pqc-assessment") + "?from=estate", esc(s["score_cta"]))
    # ---- 6. exports
    exp_ics = ('<button type="button" class="btn btn-outline" data-exp-ics><span>%s</span></button>'
               '<p class="mod-note">%s</p>') % (esc(s["exp_ics"]), esc(s["exp_ics_d"]))
    exp_csv = ('<button type="button" class="btn btn-outline" data-exp-csv><span>%s</span></button>'
               '<p class="mod-note">%s</p>') % (esc(s["exp_csv"]), esc(s["exp_csv_d"]))
    exp_file = ('<button type="button" class="btn btn-outline" data-exp-file><span>%s</span></button>'
                '<p class="mod-note">%s</p>') % (esc(s["exp_file"]), esc(s["exp_file_d"]))
    exp_imp = ('<label class="btn btn-outline btn-sm"><span>%s</span>'
               '<input type="file" accept="application/json,.json" hidden data-est-import>'
               '</label>') % esc(s["exp_imp"])
    exports = ('<div class="grid cards">'
               '<article class="card">%s</article>'
               '<article class="card">%s</article>'
               '<article class="card">%s</article>'
               '</div><div class="est-imp">%s</div>') % (exp_ics, exp_csv, exp_file, exp_imp)
    # ---- 4b. le bandeau de synthèse (le regard du matin) — rempli par JS
    strip = ('<div class="est-strip" data-est-strip hidden>'
             '<div class="price-strip-cell"><p class="price-strip-n" data-strip-hosts>0</p>'
             '<p class="price-strip-k">%s</p></div>'
             '<div class="price-strip-cell"><p class="price-strip-n" data-strip-next>%s</p>'
             '<p class="price-strip-k">%s</p></div>'
             '<div class="price-strip-cell"><p class="price-strip-n" data-strip-qv>0/0</p>'
             '<p class="price-strip-k">%s</p></div>'
             '<div class="price-strip-cell"><p class="price-strip-n" data-strip-pq>0/0</p>'
             '<p class="price-strip-k">%s</p></div>'
             '</div>') % (
        esc(s["strip_hosts"]), esc(s["strip_none"]), esc(s["strip_next"]),
        esc(s["strip_qv"]), esc(s["strip_pq"]))
    # assemblage
    body += ('<section class="section reveal"><div class="container">%s</div></section>') % strip
    body += ('<section class="section reveal alt"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>%s%s%s%s</div></section>') % (
        esc(s["add_t"]), add, wall, add_note, sugg)
    body += ('<section class="section reveal alt"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>%s%s</div></section>') % (
        esc(d["name"]), tbl, score)
    body += ('<section class="section reveal"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>%s</div></section>') % (
        esc(s["exp_t"]), exports)
    body += ('<section class="section reveal alt"><div class="container">'
             '<div class="v26-aside"><h3>%s</h3><p>%s</p>'
             '<p class="mod-note">%s</p></div></div></section>') % (
        esc(d["privacy_t"]), esc(d["privacy_d"]), esc(d["privacy_note"]))
    body += section(T.C.UI[loc]["sections"]["faq"], faq(d["faq"]))
    body += ('<section class="section reveal"><div class="container">'
             '<div class="offer-strip"><div><p class="offer-k">%s</p>'
             '<h3 class="offer-t">%s</h3><p class="offer-d">%s</p></div>'
             '<a class="btn btn-outline" href="%s"><span>%s</span></a></div>'
             '</div></section>') % (
        esc(s["path_k"]), esc(s["path_t"]), esc(s["path_d"]),
        u(loc, "/get-started") + "#path", esc(s["path_b"]))
    html = page(loc, "/account/estate", s["est_title"] + B.BRAND_TAIL[loc],
                B.cut(d["claim"]), body, [(s["signup_title"], "/account"), (s["est_title"], None)],
                extra_script=_estate_js(loc))
    return _noindex(html)


# ---------------------------------------------------------------------------
# JS — /account (création, reprise, import)
# ---------------------------------------------------------------------------
def _account_js(loc):
    s = _L[loc]
    payload = json.dumps(dict(loc=loc, key=VAULT_KEY,
                              err_email=s["signup_err_email"],
                              err_consent=s["signup_err_consent"],
                              err_exists=s["signup_err_exists"],
                              running=s["signup_running"],
                              done=s["signup_done"],
                              import_bad=s["import_bad"],
                              estate_url=u(loc, "/account/estate"),
                              t0_note=("Census account created from the account page — local "
                                       "vault, no password theater, phase 2 documented."
                                       if loc == "en" else
                                       "Compte Recensement créé depuis la page compte — coffre "
                                       "local, pas de théâtre du mot de passe, phase 2 documentée.")),
                             ensure_ascii=False)
    js = """
(function () {
  "use strict";
  var S = %s;
  var KEY = S.key, T0 = Date.now();
  function vaultGet() {
    try { var v = JSON.parse(localStorage.getItem(KEY) || "null"); }
    catch (e) { return null; }
    return (v && v.v === 1) ? v : null;
  }
  function vaultSet(v) { localStorage.setItem(KEY, JSON.stringify(v)); }
  var form = document.querySelector("[data-acc-form]");
  var cont = document.querySelector("[data-acc-cont]");
  var v = vaultGet();
  if (v && form && cont) {
    form.hidden = true;
    cont.hidden = false;
    var dEl = cont.querySelector("[data-acc-cont-d]");
    if (dEl) dEl.textContent = S.cont_d.replace("{email}", v.email || "");
  }
  var erase = document.querySelector("[data-acc-erase]");
  if (erase) erase.addEventListener("click", function () {
    localStorage.removeItem(KEY);
    var n = document.querySelector("[data-acc-erased]");
    if (n) { n.hidden = false; }
    if (cont) cont.hidden = true;
    if (form) { form.hidden = false; }
  });
  if (form) form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var err = document.querySelector("[data-acc-err]");
    function fail(m) { if (err) { err.hidden = false; err.textContent = m; } }
    var email = (document.querySelector("[data-acc-email]") || {}).value || "";
    var name = (document.querySelector("[data-acc-name]") || {}).value || "";
    var consent = !!(document.querySelector("[data-acc-consent]") || {}).checked;
    email = email.trim().toLowerCase();
    if (!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(email)) { fail(S.err_email); return; }
    if (!consent) { fail(S.err_consent); return; }
    if (vaultGet()) { fail(S.err_exists); return; }
    var btn = document.querySelector("[data-acc-btn] span") || document.querySelector("[data-acc-btn]");
    var old = btn ? btn.textContent : "";
    if (btn) btn.textContent = S.running;
    // le coffre local d'abord : le compte ne dépend jamais du réseau
    vaultSet({v: 1, email: email, name: name.trim(), created_at: new Date().toISOString(), hosts: []});
    // l'enregistrement serveur minimal ensuite (courtoisie — le coffre vit déjà)
    fetch("/api/lead", {method: "POST",
      headers: {"Content-Type": "application/json", "Accept": "application/json"},
      body: JSON.stringify({name: name.trim() || email.split("@")[0], email: email,
                            topic: "signup", consent: true,
                            elapsed_ms: Date.now() - T0, locale: S.loc,
                            when: "explore", size: "unknown",
                            message: S.t0_note})
    }).catch(function () {}).then(function () {
      if (btn) btn.textContent = S.done;
      window.setTimeout(function () { window.location.href = S.estate_url + "?welcome=1"; }, 350);
    });
  });
  // import d'un fichier de parc : atterrit dans le coffre, ouvre le parc
  var imp = document.querySelector("[data-acc-import]");
  if (imp) imp.addEventListener("change", function () {
    var f = imp.files && imp.files[0];
    if (!f) return;
    var out = document.querySelector("[data-acc-import-err]");
    f.text().then(function (txt) {
      var j;
      try { j = JSON.parse(txt); } catch (e) { j = null; }
      if (!j || j.format !== "harch-census-estate" || !j.hosts) {
        if (out) { out.hidden = false; out.textContent = S.import_bad; }
        return;
      }
      var v0 = vaultGet() || {v: 1, email: j.email || "", name: "", created_at: new Date().toISOString(), hosts: []};
      v0.hosts = j.hosts;
      vaultSet(v0);
      window.location.href = S.estate_url + "?welcome=1";
    });
  });
})();
"""
    return js % payload


# ---------------------------------------------------------------------------
# JS — /account/estate (le parc complet : ajouter/scanner/exporter/mur/score)
# ---------------------------------------------------------------------------
def _estate_js(loc):
    s = _L[loc]
    d = CENSUS[loc]
    payload = json.dumps(dict(
        loc=loc, key=VAULT_KEY, free=FREE_HOSTS,
        acc_url=u(loc, "/account"),
        signup_title=s["signup_title"],
        days=s["tbl_days"], day=s["tbl_day"], expired=s["tbl_expired"],
        never=s["tbl_never"], scanned=s["tbl_scanned"],
        rescan=s["tbl_rescan"],
        running=s["add_running"], empty=s["add_empty"],
        bad=s["add_bad"], dup=s["add_dup"], limit=s["add_limit"],
        counter_fmt=s["free_counter"], counter_full=s["free_counter_full"],
        strip_never=s["strip_never"],
        sugg_running=s["sugg_running"], sugg_none=s["sugg_none"],
        sugg_err=s["sugg_err"], sugg_add=s["sugg_add"],
        score_none=s["score_none"], score_qv=s["score_qv"],
        score_ok=s["score_ok"],
        wall_t=d["wall_t"],
        err_scan=s["err_scan"], err_dns=s["err_scan_dns"],
        err_net=s["err_scan_net"],
        ics_prefix=s["ics_prefix"],
        brand="Harch Security",
    ), ensure_ascii=False)
    # « del » est un mot-clé Python : il entre en clé littérale après coup
    # (côté JS, S.del reste un nom de propriété valide).
    payload = json.loads(payload)
    payload["del"] = s["tbl_del"]
    payload = json.dumps(payload, ensure_ascii=False)
    js = """
(function () {
  "use strict";
  var S = %s;
  var KEY = S.key;
  function vaultGet() {
    try { var v = JSON.parse(localStorage.getItem(KEY) || "null"); }
    catch (e) { return null; }
    return (v && v.v === 1) ? v : null;
  }
  function vaultSet(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) {} }
  var V = vaultGet();
  var body = document.querySelector("[data-est-body]");
  var emptyEl = document.querySelector("[data-est-empty]");
  var cntEl = document.querySelector("[data-est-counter]");
  var errEl = document.querySelector("[data-est-err]");
  var wallEl = document.querySelector("[data-est-wall]");
  var scoreEl = document.querySelector("[data-est-score]");
  var stripEl = document.querySelector("[data-est-strip]");
  if (!V) { window.location.href = S.acc_url; return; }
  function esc(t) { var d = document.createElement("div"); d.textContent = String(t == null ? "" : t); return d.innerHTML; }
  function hostOk(h) { return /^[a-z0-9.-]+$/.test(h) && h.indexOf("..") === -1 && h.length <= 253; }
  function daysLeft(na) {
    if (!na) return null;
    var t = Date.parse(na);
    if (isNaN(t)) return null;
    return Math.ceil((t - Date.now()) / 86400000);
  }
  function fmtDays(n) {
    if (n === null) return S.never;
    if (n < 0) return S.expired;
    return n + " " + (n === 1 ? S.day : S.days);
  }
  function verdictOf(h) {
    var sc = h.last_scan;
    if (!sc) return '<span class="scan-badge scan-badge--na">no verdict</span>';
    if (sc.qv > 0) return '<span class="scan-badge scan-badge--qv">quantum-vulnerable</span>';
    return '<span class="scan-badge scan-badge--ok">no migration pressure</span>';
  }
  function render() {
    if (!body) return;
    if (!V.hosts.length) {
      body.innerHTML = "";
      if (emptyEl) emptyEl.hidden = false;
    } else {
      if (emptyEl) emptyEl.hidden = true;
      body.innerHTML = V.hosts.map(function (h) {
        var sc = h.last_scan;
        var exp = sc ? (fmtDays(sc.days) + (sc.not_after ? " · " + esc(sc.not_after) : "")) : S.never;
        var tls = sc ? ((sc.tls || "?") + (sc.cipher ? " · " + esc(sc.cipher) : "")) : "—";
        var kex = sc ? ((sc.kex_group || "—") + (sc.kex_pq === true ? " · PQ-hybrid ✓" : (sc.kex_pq === false ? "" : " · ?"))) : "—";
        var kexHtml = sc ? ('<span class="est-kex' + (sc.kex_pq === true ? " est-kex--pq" : "") + '">' + esc(kex) + "</span>") : "—";
        return '<tr>'
          + '<td><code class="est-host">' + esc(h.host) + "</code></td>"
          + "<td>" + exp + "</td>"
          + "<td>" + verdictOf(h) + "</td>"
          + "<td>" + (sc ? esc(tls) : "—") + "</td>"
          + "<td>" + kexHtml + "</td>"
          + '<td class="est-act">'
          + '<button type="button" class="text-link" data-rescan="' + esc(h.host) + '">' + esc(S.rescan) + "</button> "
          + '<button type="button" class="text-link" data-del="' + esc(h.host) + '">' + esc(S.del) + "</button>"
          + "</td></tr>";
      }).join("");
    }
    var n = V.hosts.length;
    if (cntEl) {
      cntEl.textContent = (n < S.free)
        ? (n + "/" + S.free + " — " + (S.free - n) + " " + S.counter_fmt)
        : (n + "/" + S.free + " — " + S.counter_full);
      cntEl.classList.toggle("est-counter--full", n >= S.free);
    }
    renderStrip();
    renderScore();
  }
  function renderStrip() {
    if (!stripEl) return;
    if (!V.hosts.length) { stripEl.hidden = true; return; }
    var scanned = V.hosts.filter(function (h) { return h.last_scan && !h.last_scan.error; });
    var next = null;
    scanned.forEach(function (h) {
      var d = h.last_scan.days;
      if (d !== null && d !== undefined && (next === null || d < next)) next = d;
    });
    var qv = scanned.filter(function (h) { return (h.last_scan.qv || 0) > 0; }).length;
    var pq = scanned.filter(function (h) { return h.last_scan.kex_pq === true; }).length;
    var c = stripEl.querySelector("[data-strip-hosts]");
    if (c) c.textContent = String(V.hosts.length);
    var c2 = stripEl.querySelector("[data-strip-next]");
    if (c2) c2.textContent = (next === null) ? S.strip_never : (next + " d");
    var c3 = stripEl.querySelector("[data-strip-qv]");
    if (c3) c3.textContent = qv + "/" + scanned.length;
    var c4 = stripEl.querySelector("[data-strip-pq]");
    if (c4) c4.textContent = pq + "/" + scanned.length;
    stripEl.hidden = false;
  }
  function renderScore() {
    if (!scoreEl) return;
    var scanned = V.hosts.filter(function (h) { return h.last_scan; });
    if (!scanned.length) { scoreEl.hidden = true; return; }
    var qv = scanned.filter(function (h) { return (h.last_scan.qv || 0) > 0; }).length;
    var n = scanned.length;
    var line = qv > 0
      ? "<b>" + qv + "</b>/" + n + " " + esc(S.score_qv)
      : "<b>0</b>/" + n + " " + esc(S.score_ok);
    var el = scoreEl.querySelector("[data-est-score-n]");
    if (el) el.innerHTML = line;
    scoreEl.hidden = false;
  }
  function save() { vaultSet(V); render(); }
  function addHosts(list) {
    var added = [], bad = [], dup = [];
    list.forEach(function (h) {
      if (!hostOk(h)) { if (bad.indexOf(h) < 0) bad.push(h); return; }
      if (V.hosts.some(function (x) { return x.host === h; })) { dup.push(h); return; }
      if (V.hosts.length >= S.free) return;
      V.hosts.push({host: h, added_at: new Date().toISOString(), last_scan: null});
      added.push(h);
    });
    var over = list.filter(function (h) { return hostOk(h) && !dup.some(function (x) { return x === h; }) && !added.some(function (x) { return x === h; }) && !V.hosts.some(function (x) { return x.host === h; }); });
    var msgs = [];
    if (bad.length) msgs.push(S.bad + " " + bad.join(", "));
    if (dup.length) msgs.push(S.dup + " " + dup.join(", "));
    if (over.length && V.hosts.length >= S.free) {
      msgs.push(S.limit);
      if (wallEl) wallEl.hidden = false;
    } else if (wallEl && V.hosts.length < S.free) {
      wallEl.hidden = true;
    }
    if (errEl) { errEl.hidden = !msgs.length; errEl.textContent = msgs.join(" · "); }
    return added;
  }
  function scanHost(host, done) {
    fetch("/api/scan?host=" + encodeURIComponent(host), {headers: {Accept: "application/json"}})
      .then(function (r) { return r.json().then(function (j) { return {ok: r.ok, j: j}; }); })
      .then(function (p) {
        var h = V.hosts.filter(function (x) { return x.host === host; })[0];
        if (!h) { done(); return; }
        if (!p.ok) {
          h.last_scan = {error: (p.j && p.j.error) || "network", not_after: null, days: null};
        } else {
          var j = p.j;
          var kex = null;
          (j.findings || []).forEach(function (f) { if (f.surface === "Key-exchange group (transport)") kex = f.value; });
          h.last_scan = {
            not_after: j.not_after,
            days: daysLeft(j.not_after),
            tls: j.tls_version, cipher: j.cipher,
            kex_group: kex, kex_pq: (kex === "X25519MLKEM768"),
            qv: (j.summary && j.summary.quantum_vulnerable) || 0,
            issuer: j.issuer, subject: j.subject,
            scanned_at: j.scanned_at, elapsed_ms: j.elapsed_ms
          };
        }
        save();
        done();
      })
      .catch(function () {
        var h = V.hosts.filter(function (x) { return x.host === host; })[0];
        if (h) { h.last_scan = {error: "network", not_after: null, days: null}; save(); }
        done();
      });
  }
  var form = document.querySelector("[data-est-form]");
  if (form) form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var ta = document.querySelector("[data-est-hosts]");
    var raw = (ta && ta.value || "").trim();
    if (!raw) { if (errEl) { errEl.hidden = false; errEl.textContent = S.empty; } return; }
    var list = raw.split(/[\\n,\\s;]+/).map(function (l) {
      return l.trim().toLowerCase().replace(/^https?:\\/\\//, "").replace(/\\/$/, "").split(":")[0].split("/")[0];
    }).filter(Boolean);
    var added = addHosts(list);
    if (ta) ta.value = "";
    var i = 0;
    function next() {
      if (i >= added.length) return;
      var h = added[i]; i = i + 1;
      scanHost(h, next);
    }
    next();
  });
  document.addEventListener("click", function (ev) {
    var rs = ev.target.closest ? ev.target.closest("[data-rescan]") : null;
    if (rs) { scanHost(rs.getAttribute("data-rescan"), function () {}); return; }
    var dl = ev.target.closest ? ev.target.closest("[data-del]") : null;
    if (dl) {
      var host = dl.getAttribute("data-del");
      V.hosts = V.hosts.filter(function (x) { return x.host !== host; });
      save();
    }
  });
  // pré-remplissage depuis le scanner (?hosts=a,b,c) — la falaise naturelle
  var q = window.location.search.replace("?", "").split("&");
  var hostsParam = "";
  q.forEach(function (kv) {
    var p = kv.split("=");
    if (p[0] === "hosts") hostsParam = decodeURIComponent(p[1] || "");
  });
  if (hostsParam) {
    var pre = hostsParam.split(",").map(function (h) { return h.trim().toLowerCase(); }).filter(function (h) { return h && hostOk(h); });
    if (pre.length) {
      var added0 = addHosts(pre);
      var i0 = 0;
      function next0() {
        if (i0 >= added0.length) return;
        var h = added0[i0]; i0 = i0 + 1;
        scanHost(h, next0);
      }
      next0();
    }
  }
  // ---- suggestions crt.sh (l'effet recensement)
  var suggBtn = document.querySelector("[data-sugg-btn]");
  if (suggBtn) suggBtn.addEventListener("click", function () {
    var dom = (document.querySelector("[data-sugg-domain]") || {}).value || "";
    dom = dom.trim().toLowerCase().replace(/^https?:\\/\\//, "").replace(/\\/$/, "");
    if (!dom) return;
    var out = document.querySelector("[data-sugg-out]");
    var chips = document.querySelector("[data-sugg-chips]");
    if (out) { out.hidden = false; out.textContent = S.sugg_running; }
    if (chips) chips.innerHTML = "";
    fetch("https://crt.sh/?q=%%25." + encodeURIComponent(dom) + "&output=json")
      .then(function (r) { return r.json(); })
      .then(function (j) {
        var seen = {}, names = [];
        (j || []).forEach(function (e) {
          (e.name_value || "").split("\\n").forEach(function (nv) {
            nv = nv.trim().toLowerCase().replace(/^\\*\\./, "");
            if (!nv || nv.indexOf(" ") >= 0 || nv.indexOf(".") < 0) return;
            if (!seen[nv] && !V.hosts.some(function (x) { return x.host === nv; })) { seen[nv] = 1; names.push(nv); }
          });
        });
        names = names.slice(0, 8);
        if (out) {
          out.hidden = false;
          out.textContent = names.length ? "" : S.sugg_none;
        }
        if (chips) {
          chips.innerHTML = names.map(function (n) {
            return '<button type="button" class="chip" data-sugg-add="' + esc(n) + '">' + esc(n) + " · " + esc(S.sugg_add) + "</button>";
          }).join("");
        }
      })
      .catch(function () { if (out) { out.hidden = false; out.textContent = S.sugg_err; } });
  });
  document.addEventListener("click", function (ev) {
    var c = ev.target.closest ? ev.target.closest("[data-sugg-add]") : null;
    if (!c) return;
    addHosts([c.getAttribute("data-sugg-add")]);
    c.remove();
  });
  // ---- exports
  function download(name, blob) {
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url; a.download = name;
    document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(url); a.remove(); }, 400);
  }
  var icsBtn = document.querySelector("[data-exp-ics]");
  if (icsBtn) icsBtn.addEventListener("click", function () {
    var lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Harch Security//Census//EN", "CALSCALE:GREGORIAN"];
    V.hosts.forEach(function (h) {
      var t = h.last_scan && h.last_scan.not_after ? Date.parse(h.last_scan.not_after) : NaN;
      if (isNaN(t)) return;
      var exp = new Date(t);
      function dstr(off) {
        var d = new Date(exp.getTime() - off * 86400000);
        var m = (d.getMonth() + 1 < 10 ? "0" : "") + (d.getMonth() + 1);
        var day = (d.getDate() < 10 ? "0" : "") + d.getDate();
        return d.getFullYear() + m + day;
      }
      [[30, "D-30"], [14, "D-14"], [7, "D-7"], [1, "D-1"], [0, "D-day"]].forEach(function (p) {
        var d = new Date(exp.getTime() - p[0] * 86400000);
        var d2 = new Date(d.getTime() + 86400000);
        function f(x) {
          var m = (x.getMonth() + 1 < 10 ? "0" : "") + (x.getMonth() + 1);
          var day = (x.getDate() < 10 ? "0" : "") + x.getDate();
          return x.getFullYear() + m + day;
        }
        lines.push("BEGIN:VEVENT");
        lines.push("UID:" + h.host + "-" + p[1] + "@harchsecurity.tech");
        lines.push("DTSTAMP:" + new Date().toISOString().replace(/[-:]/g, "").split(".")[0] + "Z");
        lines.push("DTSTART;VALUE=DATE:" + f(d));
        lines.push("DTEND;VALUE=DATE:" + f(d2));
        lines.push("SUMMARY:" + S.ics_prefix + ": " + h.host + " (" + p[1] + ")");
        lines.push("DESCRIPTION:Measured by Harch Security — Census account. " + (h.last_scan.not_after || ""));
        lines.push("END:VEVENT");
      });
    });
    lines.push("END:VCALENDAR");
    if (lines.length <= 4) return;
    download("harch-census.ics", new Blob([lines.join("\\r\\n")], {type: "text/calendar;charset=utf-8"}));
  });
  var csvBtn = document.querySelector("[data-exp-csv]");
  if (csvBtn) csvBtn.addEventListener("click", function () {
    var rows = [["host", "expires", "days_left", "tls", "cipher", "key_exchange", "pq_hybrid_kex", "qv_findings", "issuer"]];
    V.hosts.forEach(function (h) {
      var sc = h.last_scan || {};
      rows.push([h.host, sc.not_after || "", sc.days === null || sc.days === undefined ? "" : sc.days,
                 sc.tls || "", sc.cipher || "", sc.kex_group || "",
                 sc.kex_pq === true ? "yes" : (sc.kex_pq === false ? "no" : ""), sc.qv || 0, sc.issuer || ""]);
    });
    var csv = rows.map(function (r) {
      return r.map(function (c) { return '"' + String(c == null ? "" : c).replace(/"/g, '""') + '"'; }).join(",");
    }).join("\\r\\n");
    download("harch-census-estate.csv", new Blob(["\\ufeff" + csv], {type: "text/csv;charset=utf-8"}));
  });
  var fileBtn = document.querySelector("[data-exp-file]");
  if (fileBtn) fileBtn.addEventListener("click", function () {
    var out = {format: "harch-census-estate", v: 1,
               exported_at: new Date().toISOString(),
               email: V.email || "", hosts: V.hosts};
    download("harch-estate.json", new Blob([JSON.stringify(out, null, 1)], {type: "application/json"}));
  });
  var imp = document.querySelector("[data-est-import]");
  if (imp) imp.addEventListener("change", function () {
    var f = imp.files && imp.files[0];
    if (!f) return;
    f.text().then(function (txt) {
      var j; try { j = JSON.parse(txt); } catch (e) { j = null; }
      if (j && j.format === "harch-census-estate" && j.hosts) {
        V.hosts = j.hosts;
        save();
      }
    });
  });
  render();
})();
"""
    return js % payload


# ---------------------------------------------------------------------------
# build() — écrit les 4 écrans, aucune entrée sitemap (noindex assumé)
# ---------------------------------------------------------------------------
def build():
    for loc in ("en", "fr"):
        B.W("%s/account.html" % loc, render_account(loc))
        B.W("%s/account/estate.html" % loc, render_estate(loc))
    print("Chantier 118 — Census account: /account + /account/estate (EN+FR, noindex)")
    return []
