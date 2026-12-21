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
   # CHANTIER 122 r2 : la ligne qui rend le cas mixte lisible — un hôte peut
   # négocier l'hybride PQ (échange de clés) ET porter un certificat
   # vulnérable au quantique. Sans elle, l'audit VLM lisait une
   # « incohérence » entre le journal et le verdict.
   score_layers=("How to read the verdict: it counts the certificate layer (NIST IR 8547). "
                 "A host can be quantum-vulnerable on its certificate while its key "
                 "exchange negotiates the post-quantum hybrid — two layers, measured "
                 "independently, one handshake each."),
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
   # ---- CHANTIER 122 — la mémoire du parc (history, journal, rounds, digest)
   since_k="Since your last visit",
   since_changed="hosts changed",
   # r3 : accord au singulier — « 1 host changed », pas « 1 hosts changed »
   since_changed_1="host changed",
   since_exp="expiring within 30 days",
   since_exp_1="host expiring within 30 days",
   since_expired="expired",
   since_expired_1="expired",
   since_pqlost="lost the PQ hybrid",
   since_pqlost_1="lost the PQ hybrid",
   since_ok="Nothing changed since your last visit — measurements below are current.",
   since_first="First visit on this estate — every change from here on lands in the journal.",
   rounds_k="The rounds",
   rounds_idle="Measurements older than 7 days are re-scanned automatically when this page opens.",
   rounds_run="Refreshing stale hosts… {a}/{b}",
   rounds_done="{n} hosts re-measured — history and journal updated.",
   rounds_fresh="All measurements are under 7 days old — nothing to refresh.",
   rounds_btn="Scan the whole estate now",
   rounds_all="Scanning the estate… {a}/{b}",
   # CHANTIER 122 : honnêteté d'infrastructure — ce qui tourne (la ronde
   # locale) et ce qui dépend d'infra non disponible (planification serveur,
   # alertes e-mail = phase 2, documentée au moment de la création du compte).
   rounds_note=("Server-side scheduled scanning and e-mail alerts are Phase 2 — today "
               "the rounds run each time this page is open, in this browser."),
   journal_k="The journal",
   journal_t="What changed — written by the measurements, not by you",
   journal_none=("No change recorded yet. Every scan — yours or the automatic rounds — writes "
                 "here: renewals, lost or gained PQ hybrids, TLS changes, failures."),
   hist_t="History",
   hist_tag="Tag (client, site, group)",
   hist_tag_ph="client A",
   hist_tag_save="Save tag",
   hist_report="Open the citable report",
   hist_prev="previous",
   filter_all="All",
   trend_t="Your estate over time",
   trend_none="The trend draws itself as measurements accumulate — one point per day.",
   trend_leg_qv="hosts carrying quantum-vulnerable keys",
   trend_leg_pq="hosts negotiating the PQ hybrid",
   exp_digest="Estate report (HTML)",
   exp_digest_d=("A standalone, printable state-of-the-estate document: score, trend, table "
                 "and journal — dated, self-contained, for your hierarchy or your auditor."),
   wall_req_t="Request block activation",
   wall_req_d=("No payment form on purpose: the founder activates blocks personally — you send "
               "the request, the invoice arrives by e-mail, the counter rises the same day."),
   wall_req_email="E-mail for the invoice",
   wall_req_note="Anything to add (optional)",
   wall_req_b="Send the activation request",
   wall_req_sent=("Request recorded — reference {ref}. The reply and the invoice come by "
                  "e-mail; your block is activated manually."),
   wall_req_err="The request failed — check the e-mail field and retry.",
   wall_req_running="Sending…",
   ev_renewed="certificate renewed — expiry moved to {n} ({d})",
   ev_shortened="expiry moved earlier — now {n} ({d})",
   ev_expired="certificate EXPIRED — was valid until {n}",
   ev_pq_lost="lost the post-quantum hybrid — key exchange is classical again ({n})",
   ev_pq_gained="now negotiates the post-quantum hybrid ({n})",
   ev_tls="TLS version changed: {o} → {n}",
   ev_issuer="certificate issuer changed: {o} → {n}",
   ev_qv_up="quantum-vulnerable findings: {o} → {n}",
   ev_qv_down="quantum-vulnerable findings: {o} → {n} — improved",
   ev_err_new="scan started failing: {n}",
   ev_err_gone="reachable again — scan succeeds",
   ev_added="host added to the estate",
   ev_removed="host removed from the estate",
   ev_days="+{n} days",
   ev_daysneg="{n} days",
   ev_dunit="days",
   dv_qv="quantum-vulnerable",
   dv_ok="no migration pressure",
   dv_na="not measured",
   dig_title="State of the estate",
   dig_gen="Generated",
   dig_operator="Operator",
   dig_hosts="Hosts",
   dig_qv="Quantum-vulnerable",
   dig_pq="PQ hybrid",
   dig_next="Soonest expiry",
   dig_journal="Journal — latest recorded changes",
   dig_table="Measurements",
   dig_footer=("Defensive measurements only: one TLS handshake per layer, published properties "
               "read from what each endpoint already announces — nothing is broken, stressed "
               "or weakened (NIST IR 8547 knowledge base). This document was generated "
               "client-side from the operator's local Census vault and carries its own dates; "
               "every measurement keeps its timestamp in the vault. harchsecurity.tech"),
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
   # CHANTIER 122 r2 : cf. version EN — le cas mixte dit en une ligne.
   score_layers=("Comment lire le verdict : il compte la couche certificat (NIST IR 8547). "
                 "Un hôte peut être vulnérable au quantique sur son certificat "
                 "tout en négociant l'échange de clés post-quantique — deux couches, "
                 "mesurées indépendamment, une poignée TLS chacune."),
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
   # ---- CHANTIER 122 — la mémoire du parc (historique, journal, ronde, rapport)
   since_k="Depuis votre dernière visite",
   since_changed="hôtes ont changé",
   # r3 : accord au singulier — « 1 hôte a changé », pas « 1 hôtes ont changé »
   # (défaut réel relevé par l'audit VLM live du 122)
   since_changed_1="hôte a changé",
   since_exp="expirent sous 30 jours",
   since_exp_1="expire sous 30 jours",
   since_expired="expirés",
   since_expired_1="expiré",
   since_pqlost="ont perdu l'hybride PQ",
   since_pqlost_1="a perdu l'hybride PQ",
   since_ok="Rien n'a changé depuis votre dernière visite — les mesures ci-dessous sont à jour.",
   since_first="Première visite sur ce parc — chaque changement à venir entre au journal.",
   rounds_k="La ronde",
   rounds_idle="Les mesures de plus de 7 jours sont re-scannées automatiquement à l'ouverture de cette page.",
   rounds_run="Rafraîchissement des hôtes périmés… {a}/{b}",
   rounds_done="{n} hôtes re-mesurés — historique et journal mis à jour.",
   rounds_fresh="Toutes les mesures ont moins de 7 jours — rien à rafraîchir.",
   rounds_btn="Scanner tout le parc maintenant",
   rounds_all="Scan du parc… {a}/{b}",
   # CHANTIER 122 : honnêteté d'infrastructure — cf. version EN.
   rounds_note=("La planification serveur et les alertes e-mail sont en phase 2 — "
               "aujourd'hui, la ronde tourne à chaque ouverture de cette page, dans ce navigateur."),
   journal_k="Le journal",
   journal_t="Ce qui a changé — écrit par les mesures, pas par vous",
   journal_none=("Aucun changement enregistré pour l'instant. Chaque scan — le vôtre ou la ronde "
                 "automatique — écrit ici : renouvellements, hybrides PQ perdus ou gagnés, "
                 "changements TLS, échecs."),
   hist_t="Historique",
   hist_tag="Étiquette (client, site, groupe)",
   hist_tag_ph="client A",
   hist_tag_save="Enregistrer l'étiquette",
   hist_report="Ouvrir le rapport citable",
   hist_prev="précédent",
   filter_all="Tous",
   trend_t="Votre parc dans le temps",
   trend_none="La tendance se dessine à mesure que les mesures s'accumulent — un point par jour.",
   trend_leg_qv="hôtes portant des clés vulnérables au quantique",
   trend_leg_pq="hôtes négociant l'hybride PQ",
   exp_digest="Rapport de parc (HTML)",
   exp_digest_d=("Un document autonome et imprimable de l'état du parc : score, tendance, tableau "
                 "et journal — daté, autonome, pour votre hiérarchie ou votre auditeur."),
   wall_req_t="Demander l'activation d'un bloc",
   wall_req_d=("Pas de formulaire de paiement, exprès : le fondateur active les blocs personnellement — "
               "vous envoyez la demande, la facture arrive par e-mail, le compteur monte le jour même."),
   wall_req_email="E-mail pour la facture",
   wall_req_note="Quelque chose à ajouter (facultatif)",
   wall_req_b="Envoyer la demande d'activation",
   wall_req_sent=("Demande enregistrée — référence {ref}. La réponse et la facture arrivent par "
                  "e-mail ; votre bloc est activé manuellement."),
   wall_req_err="La demande a échoué — vérifiez le champ e-mail et réessayez.",
   wall_req_running="Envoi…",
   ev_renewed="certificat renouvelé — expiration déplacée au {n} ({d})",
   ev_shortened="expiration avancée — désormais {n} ({d})",
   ev_expired="certificat EXPIRÉ — valable jusqu'au {n}",
   ev_pq_lost="hybride post-quantique perdu — l'échange de clés redevient classique ({n})",
   ev_pq_gained="négocie désormais l'hybride post-quantique ({n})",
   ev_tls="version TLS changée : {o} → {n}",
   ev_issuer="émetteur du certificat changé : {o} → {n}",
   ev_qv_up="constats vulnérables au quantique : {o} → {n}",
   ev_qv_down="constats vulnérables au quantique : {o} → {n} — amélioré",
   ev_err_new="le scan échoue désormais : {n}",
   ev_err_gone="de nouveau joignable — le scan réussit",
   ev_added="hôte ajouté au parc",
   ev_removed="hôte retiré du parc",
   ev_days="+{n} jours",
   ev_daysneg="{n} jours",
   ev_dunit="jours",
   dv_qv="vulnérable au quantique",
   dv_ok="pas de pression de migration",
   dv_na="non mesuré",
   dig_title="État du parc",
   dig_gen="Généré le",
   dig_operator="Opérateur",
   dig_hosts="Hôtes",
   dig_qv="Vulnérables au quantique",
   dig_pq="Hybride PQ",
   dig_next="Expiration la plus proche",
   dig_journal="Journal — derniers changements enregistrés",
   dig_table="Mesures",
   dig_footer=("Mesures défensives uniquement : une poignée TLS par couche, propriétés publiées "
               "lues dans ce que chaque point de terminaison annonce déjà — rien n'est cassé, "
               "éprouvé ni affaibli (base de connaissances NIST IR 8547). Ce document a été généré "
               "côté client depuis le coffre Recensement local de l'opérateur et porte ses propres "
               "dates ; chaque mesure conserve son horodatage dans le coffre. harchsecurity.tech"),
 ),
}

VAULT_KEY = "harch.census.v1"
FREE_HOSTS = 5

# CHANTIER 122 — la mémoire du parc : les constantes du cycle de vie.
# Une mesure de plus de STALE_DAYS jours est « périmée » → la ronde la
# re-scanne à l'ouverture de la page (plafonnée à ROUNDS_CAP par visite,
# séquentielle, 1,2 s d'espacement — jamais une salve parallèle).
STALE_DAYS = 7
ROUNDS_CAP = 8
HISTORY_CAP = 30      # mesures conservées par hôte
JOURNAL_CAP = 150     # événements conservés dans le journal du parc
SCORE_CAP = 120       # jours de tendance conservés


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
            "A journal of what changed — renewals, lost PQ hybrids, written by the scans",
            ".ics alerts in YOUR calendar: D-30, D-14, D-7, D-day",
            "CSV, estate file and a printable estate report — exportable at any time",
        ]
        priv = "Your estate lives in this browser — it never leaves unless you export it."
    else:
        k = "Le compte, défini"
        definition = ("Un compte = un parc : chaque hôte que vous scannez, son "
                      "compte à rebours d'expiration et son verdict "
                      "post-quantique, dans un seul tableau.")
        bullets = [
            "Compte à rebours par hôte — le nombre des pannes de 2 h",
            "Un journal de ce qui a changé — renouvellements, hybrides PQ perdus, écrit par les scans",
            "Alertes .ics dans VOTRE calendrier : J-30, J-14, J-7, J-J",
            "CSV, fichier de parc et rapport de parc imprimable — exportables à tout moment",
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
    # ---- 3. le mur (le 6e hôte) — caché jusqu'au refus d'ajout.
    # CHANTIER 122 : le mur ne renvoie plus seulement vers /pricing — il
    # embarque la demande d'activation de bloc (dernier kilomètre du revenu,
    # sans formulaire de paiement : le fondateur facture manuellement, dit
    # sans détour sur l'écran).
    wf_email = ('<label class="est-label" for="wall-email">%s</label>'
                '<input class="est-input" id="wall-email" type="email" maxlength="254" '
                'autocomplete="email" placeholder="operator@company.com" data-wall-email>') % esc(s["wall_req_email"])
    wf_note = ('<label class="est-label" for="wall-note">%s</label>'
               '<textarea class="est-area" id="wall-note" rows="2" maxlength="600" '
               'data-wall-note></textarea>') % esc(s["wall_req_note"])
    # kicker factuel (pas de doublon avec le titre du formulaire)
    wf_k = ("No card here — invoice by e-mail" if loc == "en"
            else "Pas de carte ici — facture par e-mail")
    wall_form = (
        '<form class="est-wall-form" data-wall-form>'
        '<input type="hidden" name="company_url" value="">'
        '<p class="offer-k">%s</p>'
        '<h4 class="est-wall-form-t">%s</h4>'
        '<p class="est-wall-form-d">%s</p>'
        '%s%s'
        '<p class="est-err" data-wall-err hidden></p>'
        '<button class="btn btn-primary btn-sm" type="submit" data-wall-btn><span>%s</span></button>'
        '<p class="est-wall-ok mod-note" data-wall-ok hidden></p>'
        '</form>') % (
        esc(wf_k), esc(s["wall_req_t"]), esc(s["wall_req_d"]),
        wf_email, wf_note, esc(s["wall_req_b"]))
    wall = (
        '<div class="est-wall" data-est-wall hidden>'
        '<div class="est-wall-main"><p class="offer-k">%s</p><h3 class="offer-t">%s</h3>'
        '<p class="offer-d">%s</p>'
        '<a class="btn btn-primary" href="%s"><span>%s</span></a></div>'
        '%s'
        '</div>') % (
        esc(d["eyebrow"]), esc(d["wall_t"]), esc(d["wall_d"]),
        u(loc, "/pricing") + "#census", esc(d["wall_cta"]), wall_form)
    # ---- 4. le tableau du parc (rendu JS) + la ronde + les filtres (CHANTIER 122)
    tbl_head = (
        '<thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead>'
        % (esc(s["tbl_host"]), esc(s["tbl_exp"]), esc(s["tbl_pqc"]),
           esc(s["tbl_tls"]), esc(s["tbl_kex"]), esc(s["tbl_act"])))
    rounds = (
        '<div class="est-rounds">'
        '<p class="offer-k">%s</p>'
        '<p class="est-rounds-status" data-rounds-status>%s</p>'
        '<p class="est-rounds-note">%s</p>'
        '<button type="button" class="btn btn-outline btn-sm" data-scan-all><span>%s</span></button>'
        '</div>') % (esc(s["rounds_k"]), esc(s["rounds_idle"]), esc(s["rounds_note"]), esc(s["rounds_btn"]))
    filters = '<div class="est-filters" data-est-filters hidden></div>'
    tbl = ('%s%s<div class="est-table-wrap"><table class="est-table">%s'
           '<tbody data-est-body></tbody></table></div>'
           '<p class="est-empty mod-note" data-est-empty>%s</p>') % (
        rounds, filters, tbl_head, esc(s["add_empty"]))
    # ---- 5. score de parc + tendance (CHANTIER 122 : la tendance se dessine
    # depuis score_history — un point par jour, SVG inline, aucune dépendance)
    # + la ligne deux couches (r2) : le cas mixte (certificat QV + hybride PQ)
    # est le cas d'école du produit — il doit se lire sans friction.
    score = (
        '<div class="est-score" data-est-score hidden>'
        '<p class="offer-k">%s</p>'
        '<p class="est-score-n" data-est-score-n></p>'
        '<p class="mod-note">%s</p>'
        '<p class="est-score-cta"><a class="btn btn-primary" data-est-score-href href="%s">'
        '<span>%s</span></a></p>'
        '<div class="est-trend" data-est-trend hidden>'
        '<p class="est-trend-t">%s</p>'
        '<div class="est-trend-svg" data-trend-svg></div>'
        '<p class="mod-note" data-trend-note>%s</p>'
        '</div>'
        '</div>') % (
        esc(s["score_k"]), esc(s["score_layers"]),
        u(loc, "/pqc-assessment") + "?from=estate", esc(s["score_cta"]),
        esc(s["trend_t"]), esc(s["trend_none"]))
    # ---- 6. exports (CHANTIER 122 : + le rapport de parc HTML autonome)
    exp_ics = ('<button type="button" class="btn btn-outline" data-exp-ics><span>%s</span></button>'
               '<p class="mod-note">%s</p>') % (esc(s["exp_ics"]), esc(s["exp_ics_d"]))
    exp_csv = ('<button type="button" class="btn btn-outline" data-exp-csv><span>%s</span></button>'
               '<p class="mod-note">%s</p>') % (esc(s["exp_csv"]), esc(s["exp_csv_d"]))
    exp_file = ('<button type="button" class="btn btn-outline" data-exp-file><span>%s</span></button>'
                '<p class="mod-note">%s</p>') % (esc(s["exp_file"]), esc(s["exp_file_d"]))
    exp_digest = ('<button type="button" class="btn btn-outline" data-exp-digest><span>%s</span></button>'
                  '<p class="mod-note">%s</p>') % (esc(s["exp_digest"]), esc(s["exp_digest_d"]))
    exp_imp = ('<label class="btn btn-outline btn-sm"><span>%s</span>'
               '<input type="file" accept="application/json,.json" hidden data-est-import>'
               '</label>') % esc(s["exp_imp"])
    exports = ('<div class="grid cards">'
               '<article class="card">%s</article>'
               '<article class="card">%s</article>'
               '<article class="card">%s</article>'
               '<article class="card">%s</article>'
               '</div><div class="est-imp">%s</div>') % (exp_ics, exp_csv, exp_file, exp_digest, exp_imp)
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
    # ---- 4c. « depuis votre dernière visite » (CHANTIER 122) — rempli par JS
    since = (
        '<div class="est-since" data-est-since hidden>'
        '<p class="offer-k">%s</p>'
        '<div class="est-since-cells" data-since-cells></div>'
        '</div>') % esc(s["since_k"])
    # ---- 4d. le journal (CHANTIER 122) — rempli par JS
    journal = (
        '<ol class="est-journal" data-journal></ol>'
        '<p class="mod-note" data-journal-none>%s</p>') % esc(s["journal_none"])
    # assemblage
    body += ('<section class="section reveal"><div class="container">%s%s</div></section>') % (strip, since)
    body += ('<section class="section reveal alt"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>%s%s%s%s</div></section>') % (
        esc(s["add_t"]), add, wall, add_note, sugg)
    body += ('<section class="section reveal alt"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>%s%s</div></section>') % (
        esc(d["name"]), tbl, score)
    body += ('<section class="section reveal"><div class="container">'
             '<div class="section-head"><p class="offer-k">%s</p><h2>%s</h2></div>%s</div></section>') % (
        esc(s["journal_k"]), esc(s["journal_t"]), journal)
    body += ('<section class="section reveal alt"><div class="container">'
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
                              # CHANTIER 122 (fix e2e) : le panneau « continuer en
                              # tant que {email} » plantait — cont_d manquait au
                              # payload (Cannot read properties of undefined).
                              cont_d=s["cont_d"],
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
    return (v && (v.v === 1 || v.v === 2)) ? v : null;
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
    // le coffre local d'abord : le compte ne dépend jamais du réseau.
    // CHANTIER 122 : coffre v2 — last_visit, journal, score_history (la mémoire).
    vaultSet({v: 2, email: email, name: name.trim(), created_at: new Date().toISOString(),
              last_visit: "", hosts: [], journal: [], score_history: []});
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
      // CHANTIER 122 : l'import accepte les fichiers v1 ET v2 et normalise
      // vers v2 (historique par hôte reconstruit depuis last_scan si absent).
      var v0 = vaultGet() || {v: 2, email: j.email || "", name: "", created_at: new Date().toISOString(),
                               last_visit: "", hosts: [], journal: [], score_history: []};
      v0.hosts = (j.hosts || []).map(function (h) {
        return {host: h.host, tag: h.tag || "", added_at: h.added_at || "",
                history: h.history || (h.last_scan && !h.last_scan.error ? [h.last_scan] : []),
                last_scan: h.last_scan || null};
      });
      v0.journal = j.journal || [];
      v0.score_history = j.score_history || [];
      v0.last_visit = j.last_visit || "";
      v0.v = 2;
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
    """CHANTIER 122 — le JS du parc : la mémoire complète du Compte Recensement.

    Coffre v2 (migration v1→v2 à la lecture), historique par hôte (30 mesures),
    journal des changements (150 événements, détectés par le moteur de diff
    entre deux mesures), tendance du parc (un point par jour, 120 jours, SVG
    inline sans dépendance — r2 : DEUX courbes, la pression QV ambre et la
    couverture PQ verte), la ronde (re-scan automatique des mesures
    périmées > 7 jours, ≤ 8 par visite, séquentielle et visible ; à la fin
    le bandeau « depuis votre dernière visite » se re-calcule), les étiquettes
    par hôte (mode MSP) et
    leurs filtres, le rapport citable par hôte (jeton HMAC du chantier 121),
    le rapport de parc HTML autonome et imprimable, et la demande
    d'activation de bloc au mur (dernier kilomètre du revenu — sans
    formulaire de paiement, le fondateur facture par e-mail).
    """
    s = _L[loc]
    d = CENSUS[loc]
    payload = dict(s)
    payload.update(dict(
        loc=loc, key=VAULT_KEY, free=FREE_HOSTS,
        acc_url=u(loc, "/account"),
        stale_ms=STALE_DAYS * 86400000,
        rounds_cap=ROUNDS_CAP, hist_cap=HISTORY_CAP,
        journal_cap=JOURNAL_CAP, score_cap=SCORE_CAP,
        report_base="/api/report?format=html&token=",
        brand="Harch Security",
    ))
    jsp = json.dumps(payload, ensure_ascii=False)
    js = """
(function () {
  "use strict";
  var S = %s;
  var KEY = S.key, T0 = Date.now();
  var openHost = null;   // tiroir ouvert — survit aux re-rendus du tableau
  var FILTER = "";       // étiquette de filtre active ("" = tous les hôtes)

  // ---- le coffre (v1 -> v2 : la mémoire migre à la lecture, sans perte)
  function rawGet() {
    try { var v = JSON.parse(localStorage.getItem(KEY) || "null"); }
    catch (e) { return null; }
    return v;
  }
  function migrate(v) {
    if (v && v.v === 2) return v;
    if (v && v.v === 1) {
      return {v: 2, email: v.email || "", name: v.name || "",
              created_at: v.created_at || "", last_visit: "",
              journal: [], score_history: [],
              hosts: (v.hosts || []).map(function (h) {
                return {host: h.host, tag: "", added_at: h.added_at || "",
                        history: (h.last_scan && !h.last_scan.error) ? [h.last_scan] : [],
                        last_scan: h.last_scan || null};
              })};
    }
    return null;
  }
  function vaultGet() { return migrate(rawGet()); }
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

  // ---- petits helpers
  function esc(t) { var d = document.createElement("div"); d.textContent = String(t == null ? "" : t); return d.innerHTML; }
  function escA(t) { return esc(t).replace(/"/g, "&quot;"); }
  function hostOk(h) { return /^[a-z0-9.-]+$/.test(h) && h.indexOf("..") === -1 && h.length <= 253; }
  function daysLeft(na) {
    if (!na) return null;
    var t = Date.parse(na);
    if (isNaN(t)) return null;
    return Math.ceil((t - Date.now()) / 86400000);
  }
  function fmtDays(n) {
    if (n === null || n === undefined) return S.tbl_never;
    if (n < 0) return S.tbl_expired;
    return n + " " + (n === 1 ? S.tbl_day : S.tbl_days);
  }
  function fmtT(t, o) { return t.replace(/\\{(\\w+)\\}/g, function (m, k) { return (k in o) ? String(o[k]) : m; }); }
  function d8(na) {
    var t = Date.parse(na);
    if (isNaN(t)) return String(na);
    return new Date(t).toISOString().slice(0, 10);
  }
  function dayKey(ts) {
    var d = new Date(ts);
    return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2);
  }

  // ---- le journal : événements localisés au RENDU (le coffre reste
  // neutre en langue — un opérateur peut basculer EN/FR sans rien perdre)
  function E(host, k, o, n, dd) {
    return {t: new Date().toISOString(), h: host, k: k, o: o || "", n: n || "", d: dd || ""};
  }
  function pushEvents(evs) {
    if (!evs || !evs.length) return;
    V.journal = evs.concat(V.journal || []);
    if (V.journal.length > S.journal_cap) V.journal.length = S.journal_cap;
  }
  function evText(e) {
    var f = S["ev_" + e.k];
    if (!f) return e.k;
    return fmtT(f, {n: e.n, o: e.o, d: e.d});
  }

  // ---- le moteur de diff (CHANTIER 122) : deux mesures, un verdict
  function tsOf(na) { return na ? Date.parse(na) : NaN; }
  function diffScan(host, prev, next) {
    var evs = [];
    if (!prev) return evs;
    if (prev.error && !next.error) { evs.push(E(host, "err_gone")); return evs; }
    if (!prev.error && next.error) { evs.push(E(host, "err_new", "", next.error)); return evs; }
    if (prev.error && next.error) return evs;
    var pt = tsOf(prev.not_after), nt = tsOf(next.not_after);
    if (!isNaN(pt) && !isNaN(nt) && pt !== nt) {
      var dd = Math.round((nt - pt) / 86400000);
      var wasOk = (prev.days === null || prev.days === undefined || prev.days >= 0);
      if (wasOk && next.days !== null && next.days !== undefined && next.days < 0) {
        evs.push(E(host, "expired", "", d8(next.not_after)));
      } else if (dd > 0) {
        evs.push(E(host, "renewed", "", d8(next.not_after), "+" + dd + " " + S.ev_dunit));
      } else if (dd < 0) {
        evs.push(E(host, "shortened", "", d8(next.not_after), dd + " " + S.ev_dunit));
      }
    }
    if (prev.kex_pq === true && next.kex_pq === false) evs.push(E(host, "pq_lost", "", next.kex_group || ""));
    if (prev.kex_pq === false && next.kex_pq === true) evs.push(E(host, "pq_gained", "", next.kex_group || ""));
    if (prev.tls && next.tls && prev.tls !== next.tls) evs.push(E(host, "tls", prev.tls, next.tls));
    if (prev.issuer && next.issuer && prev.issuer !== next.issuer) evs.push(E(host, "issuer", prev.issuer, next.issuer));
    var pq = prev.qv || 0, nq = next.qv || 0;
    if (nq > pq) evs.push(E(host, "qv_up", String(pq), String(nq)));
    else if (nq < pq) evs.push(E(host, "qv_down", String(pq), String(nq)));
    return evs;
  }

  // ---- recordScan : UNE mesure traverse tout le pipeline
  // (historique -> diff -> journal -> score -> rendu)
  function recordScan(host, j, ok) {
    var h = V.hosts.filter(function (x) { return x.host === host; })[0];
    if (!h) return;
    var sc;
    if (!ok) {
      sc = {error: (j && j.error) || "network", not_after: null, days: null};
    } else {
      var kex = null;
      (j.findings || []).forEach(function (f) { if (f.surface === "Key-exchange group (transport)") kex = f.value; });
      sc = {not_after: j.not_after, days: daysLeft(j.not_after),
            tls: j.tls_version, cipher: j.cipher,
            kex_group: kex, kex_pq: (kex === "X25519MLKEM768"),
            qv: (j.summary && j.summary.quantum_vulnerable) || 0,
            issuer: j.issuer, subject: j.subject,
            scanned_at: j.scanned_at, elapsed_ms: j.elapsed_ms, token: j.token || null};
    }
    var evs = diffScan(host, h.last_scan, sc);
    if (!h.history) h.history = [];
    h.history.unshift(sc);
    if (h.history.length > S.hist_cap) h.history.length = S.hist_cap;
    h.last_scan = sc;
    pushEvents(evs);
    recordScore();
    save();
  }

  // ---- la tendance : un point par jour (qv mesurés du parc)
  function recordScore() {
    var scanned = V.hosts.filter(function (h) { return h.last_scan && !h.last_scan.error; });
    var qv = scanned.filter(function (h) { return (h.last_scan.qv || 0) > 0; }).length;
    var pq = scanned.filter(function (h) { return h.last_scan.kex_pq === true; }).length;
    var day = dayKey(Date.now());
    var sh = V.score_history || [];
    if (sh.length && sh[sh.length - 1].d === day) {
      sh[sh.length - 1] = {d: day, qv: qv, pq: pq, n: scanned.length};
    } else {
      sh.push({d: day, qv: qv, pq: pq, n: scanned.length});
    }
    if (sh.length > S.score_cap) sh = sh.slice(sh.length - S.score_cap);
    V.score_history = sh;
  }
  // CHANTIER 122 r2 : DEUX courbes — la pression (QV, ambre) ET la couverture
  // PQ (vert). Un point du coffre sans champ pq (coffre antérieur) fait
  // simplement un segment absent — pas de fausse ligne.
  function sparkSvg(cls) {
    var pts = (V.score_history || []).slice(-60);
    if (pts.length < 2) return "";
    var w = 300, h = 64, pad = 8;
    var max = 1;
    pts.forEach(function (p) {
      if ((p.qv || 0) > max) max = p.qv;
      if ((p.pq || 0) > max) max = p.pq;
    });
    var step = (w - 2 * pad) / (pts.length - 1);
    function yOf(v) { return h - pad - (v / max) * (h - 2 * pad); }
    function lineFor(f) {
      var segs = [], cur = [];
      pts.forEach(function (p, i) {
        if (typeof p[f] !== "number") {
          if (cur.length > 1) segs.push(cur);
          cur = [];
          return;
        }
        cur.push((pad + i * step).toFixed(1) + "," + yOf(p[f]).toFixed(1));
      });
      if (cur.length > 1) segs.push(cur);
      return segs.map(function (sg) {
        return '<polyline points="' + sg.join(" ") + '" class="' + cls + '-line ' + cls + '-line--' + f + '"/>';
      }).join("");
    }
    var lastX = pad + (pts.length - 1) * step;
    var lastY = yOf(pts[pts.length - 1].qv || 0);
    return '<svg class="' + cls + '-spark" viewBox="0 0 300 64" preserveAspectRatio="none" role="img" aria-label="' + esc(S.trend_t) + '">'
      + '<line x1="' + pad + '" y1="' + (h - pad) + '" x2="' + (w - pad) + '" y2="' + (h - pad) + '" class="' + cls + '-spark-base"/>'
      + lineFor("qv") + lineFor("pq")
      + '<circle cx="' + lastX.toFixed(1) + '" cy="' + lastY.toFixed(1) + '" r="3" class="' + cls + '-dot ' + cls + '-dot--qv"/>'
      + '</svg>';
  }
  function legHtml(cls) {
    return '<p class="' + cls + '-leg"><span class="' + cls + '-legk ' + cls + '-legk--qv"></span>' + esc(S.trend_leg_qv)
      + '<span class="' + cls + '-legk ' + cls + '-legk--pq"></span>' + esc(S.trend_leg_pq) + "</p>";
  }

  function verdictOf(h) {
    var sc = h.last_scan;
    // une mesure en échec n'est PAS « pas de pression de migration » —
    // le scan n'a rien mesuré (le journal note l'échec, l'historique le garde).
    if (!sc || sc.error) return '<span class="scan-badge scan-badge--na">' + esc(S.dv_na) + '</span>';
    if (sc.qv > 0) return '<span class="scan-badge scan-badge--qv">' + esc(S.dv_qv) + '</span>';
    return '<span class="scan-badge scan-badge--ok">' + esc(S.dv_ok) + '</span>';
  }

  // ---- le tableau + les tiroirs d'historique
  function drawerRow(host) {
    return '<tr class="est-drawer" data-drawer="' + escA(host) + '" hidden><td colspan="6">'
      + '<div class="est-drawer-in" data-drawer-in="' + escA(host) + '"></div></td></tr>';
  }
  function renderTable() {
    if (!body) return;
    if (!V.hosts.length) {
      body.innerHTML = "";
      if (emptyEl) emptyEl.hidden = false;
    } else {
      if (emptyEl) emptyEl.hidden = true;
      var hosts = V.hosts;
      if (FILTER) hosts = hosts.filter(function (h) { return (h.tag || "") === FILTER; });
      if (!hosts.length) {
        body.innerHTML = '<tr><td colspan="6" class="est-none">' + esc(FILTER) + "</td></tr>";
      } else {
        body.innerHTML = hosts.map(function (h) {
          var sc = h.last_scan;
          var exp = sc ? (fmtDays(sc.days) + (sc.not_after ? " · " + esc(sc.not_after) : "")) : S.tbl_never;
          var tls = sc ? ((sc.tls || "?") + (sc.cipher ? " · " + esc(sc.cipher) : "")) : "—";
          var kex = sc ? ((sc.kex_group || "—") + (sc.kex_pq === true ? " · PQ-hybrid" : (sc.kex_pq === false ? "" : " · ?"))) : "—";
          var kexHtml = sc ? ('<span class="est-kex' + (sc.kex_pq === true ? " est-kex--pq" : "") + '">' + esc(kex) + "</span>") : "—";
          var tagChip = h.tag ? ' <span class="est-tag">' + esc(h.tag) + "</span>" : "";
          var reportL = (sc && sc.token)
            ? ' <a class="text-link" target="_blank" rel="noopener" href="' + S.report_base + encodeURIComponent(sc.token) + '">' + esc(S.hist_report) + "</a>"
            : "";
          return '<tr>'
            + '<td><button type="button" class="est-host-b" data-hist="' + escA(h.host) + '" title="' + escA(S.hist_t) + '"><code class="est-host">' + esc(h.host) + "</code></button>" + tagChip + "</td>"
            + "<td>" + exp + "</td>"
            + "<td>" + verdictOf(h) + "</td>"
            + "<td>" + (sc ? esc(tls) : "—") + "</td>"
            + "<td>" + kexHtml + "</td>"
            + '<td class="est-act">'
            + '<button type="button" class="text-link" data-rescan="' + escA(h.host) + '">' + esc(S.tbl_rescan) + "</button>"
            + reportL
            + ' <button type="button" class="text-link" data-del="' + escA(h.host) + '">' + esc(S.tbl_del) + "</button>"
            + "</td></tr>" + drawerRow(h.host);
        }).join("");
        if (openHost) fillDrawer(openHost, false);
      }
    }
    var n = V.hosts.length;
    if (cntEl) {
      cntEl.textContent = (n < S.free)
        ? (n + "/" + S.free + " — " + (S.free - n) + " " + S.free_counter)
        : (n + "/" + S.free + " — " + S.free_counter_full);
      cntEl.classList.toggle("est-counter--full", n >= S.free);
    }
    renderFilters();
  }
  function renderFilters() {
    var el = document.querySelector("[data-est-filters]");
    if (!el) return;
    var tags = [];
    V.hosts.forEach(function (h) { if (h.tag && tags.indexOf(h.tag) < 0) tags.push(h.tag); });
    if (!tags.length) { el.hidden = true; el.innerHTML = ""; FILTER = ""; return; }
    el.hidden = false;
    var html = '<button type="button" class="chip' + (FILTER ? "" : " is-on") + '" data-filter="">' + esc(S.filter_all) + "</button>";
    tags.forEach(function (t) {
      html += '<button type="button" class="chip' + (FILTER === t ? " is-on" : "") + '" data-filter="' + escA(t) + '">' + esc(t) + "</button>";
    });
    el.innerHTML = html;
  }
  function fillDrawer(host, toggle) {
    var row = document.querySelector('[data-drawer="' + host + '"]');
    if (!row) return;
    if (toggle && openHost === host) { row.hidden = true; openHost = null; return; }
    var inn = document.querySelector('[data-drawer-in="' + host + '"]');
    var h = V.hosts.filter(function (x) { return x.host === host; })[0];
    if (!h || !inn) return;
    var hist = (h.history || []).slice(0, 6);
    var items = hist.map(function (m, i) {
      var when = m.scanned_at ? m.scanned_at.slice(0, 10) : "";
      var st = m.error ? esc(m.error) : (fmtDays(m.days) + " · " + esc(m.tls || "?") + " · " + esc(m.kex_group || "—") + (m.kex_pq === true ? " · PQ" : ""));
      var delta = "";
      if (i + 1 < hist.length && !m.error && !hist[i + 1].error) {
        var a = tsOf(hist[i + 1].not_after), b2 = tsOf(m.not_after);
        if (!isNaN(a) && !isNaN(b2) && b2 !== a) delta = ((b2 - a) > 0 ? "+" : "") + Math.round((b2 - a) / 86400000) + " " + S.ev_dunit;
      }
      return '<li><span class="est-hist-when">' + esc(when) + '</span><span class="est-hist-v">' + st + "</span>"
        + (delta ? '<span class="est-hist-delta' + (delta.charAt(0) === "+" ? " est-hist-delta--up" : " est-hist-delta--down") + '">' + esc(delta) + "</span>" : "") + "</li>";
    }).join("");
    var rep = (h.last_scan && h.last_scan.token)
      ? '<a class="text-link" target="_blank" rel="noopener" href="' + S.report_base + encodeURIComponent(h.last_scan.token) + '">' + esc(S.hist_report) + "</a>"
      : "";
    inn.innerHTML =
      '<p class="offer-k">' + esc(S.hist_t) + "</p>"
      + (items ? '<ol class="est-hist">' + items + "</ol>" : '<p class="mod-note">' + esc(S.tbl_never) + "</p>")
      + '<label class="est-label">' + esc(S.hist_tag) + "</label>"
      + '<div class="est-tag-row"><input class="est-input" data-tag-in="' + escA(host) + '" maxlength="40" placeholder="' + escA(S.hist_tag_ph) + '" value="' + escA(h.tag || "") + '">'
      + '<button type="button" class="btn btn-outline btn-sm" data-tag-save="' + escA(host) + '"><span>' + esc(S.hist_tag_save) + "</span></button></div>"
      + (rep ? '<p class="est-drawer-rep">' + rep + "</p>" : "");
    row.hidden = false;
    openHost = host;
  }

  // ---- bandeaux, score, journal, tendance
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
    renderTrend();
  }
  function renderTrend() {
    var tr = document.querySelector("[data-est-trend]");
    if (!tr) return;
    var svgEl = tr.querySelector("[data-trend-svg]");
    var note = tr.querySelector("[data-trend-note]");
    var pts = (V.score_history || []).filter(function (p) { return typeof p.qv === "number"; });
    tr.hidden = false;
    if (pts.length < 2) {
      if (svgEl) svgEl.innerHTML = "";
      if (note) note.hidden = false;
      return;
    }
    if (note) note.hidden = true;
    if (svgEl) svgEl.innerHTML = sparkSvg("est") + legHtml("est");
  }
  var TONE = {renewed: "good", pq_gained: "good", qv_down: "good", err_gone: "good", added: "good",
              expired: "bad", pq_lost: "bad", err_new: "bad",
              shortened: "warn", qv_up: "warn", tls: "warn", issuer: "warn", removed: "warn"};
  function renderJournal() {
    var jEl = document.querySelector("[data-journal]");
    if (!jEl) return;
    var noneEl = document.querySelector("[data-journal-none]");
    var list = V.journal || [];
    if (!list.length) {
      jEl.innerHTML = "";
      if (noneEl) noneEl.hidden = false;
      return;
    }
    if (noneEl) noneEl.hidden = true;
    jEl.innerHTML = list.slice(0, 20).map(function (e) {
      return '<li class="est-j-ev est-j-ev--' + (TONE[e.k] || "") + '">'
        + '<p class="est-j-meta"><span class="est-j-date">' + esc((e.t || "").slice(0, 10)) + '</span><code class="est-j-host">' + esc(e.h) + "</code></p>"
        + '<p class="est-j-tx">' + esc(evText(e)) + "</p></li>";
    }).join("");
  }
  function renderSince(lv) {
    var el = document.querySelector("[data-est-since]");
    if (!el) return;
    var cells = el.querySelector("[data-since-cells]");
    if (!cells) return;
    var since = lv ? Date.parse(lv) : NaN;
    if (isNaN(since)) {
      el.hidden = false;
      cells.innerHTML = '<p class="est-since-line">' + esc(S.since_first) + "</p>";
      return;
    }
    var chHosts = {}, pqLost = 0;
    (V.journal || []).forEach(function (e) {
      if (Date.parse(e.t) > since) {
        if (e.k !== "added" && e.k !== "removed") chHosts[e.h] = 1;
        if (e.k === "pq_lost") pqLost++;
      }
    });
    var exp30 = 0, expiredN = 0;
    V.hosts.forEach(function (h) {
      var sc = h.last_scan;
      if (!sc || sc.error) return;
      var dd = sc.days;
      if (dd === null || dd === undefined) return;
      if (dd < 0) expiredN++; else if (dd <= 30) exp30++;
    });
    var changedN = Object.keys(chHosts).length;
    if (!changedN && !exp30 && !expiredN && !pqLost) {
      el.hidden = false;
      cells.innerHTML = '<p class="est-since-line">' + esc(S.since_ok) + "</p>";
      return;
    }
    var html = "";
    // r3 : accord au singulier quand le fait ne touche qu'un hôte
    // (« 1 hôte a changé » / « 1 host changed » — défaut réel VLM live).
    function cell(n, label) { return '<div class="est-since-cell"><p class="est-since-n">' + n + "</p><p>" + esc(label) + "</p></div>"; }
    if (changedN) html += cell(changedN, changedN === 1 ? S.since_changed_1 : S.since_changed);
    if (exp30) html += cell(exp30, exp30 === 1 ? S.since_exp_1 : S.since_exp);
    if (expiredN) html += cell(expiredN, expiredN === 1 ? S.since_expired_1 : S.since_expired);
    if (pqLost) html += cell(pqLost, pqLost === 1 ? S.since_pqlost_1 : S.since_pqlost);
    el.hidden = false;
    cells.innerHTML = html;
  }

  function render() {
    renderTable();
    renderStrip();
    renderScore();
    renderJournal();
  }
  function save() { vaultSet(V); render(); }

  // ---- ajouter des hôtes (le journal note l'arrivée)
  function addHosts(list) {
    var added = [], bad = [], dup = [];
    list.forEach(function (h) {
      if (!hostOk(h)) { if (bad.indexOf(h) < 0) bad.push(h); return; }
      if (V.hosts.some(function (x) { return x.host === h; })) { dup.push(h); return; }
      if (V.hosts.length >= S.free) return;
      V.hosts.push({host: h, tag: "", added_at: new Date().toISOString(), last_scan: null, history: []});
      added.push(h);
      pushEvents([E(h, "added")]);
    });
    var over = list.filter(function (h) { return hostOk(h) && !dup.some(function (x) { return x === h; }) && !added.some(function (x) { return x === h; }) && !V.hosts.some(function (x) { return x.host === h; }); });
    var msgs = [];
    if (bad.length) msgs.push(S.add_bad + " " + bad.join(", "));
    if (dup.length) msgs.push(S.add_dup + " " + dup.join(", "));
    if (over.length && V.hosts.length >= S.free) {
      msgs.push(S.add_limit);
      if (wallEl) wallEl.hidden = false;
    } else if (wallEl && V.hosts.length < S.free) {
      wallEl.hidden = true;
    }
    if (errEl) { errEl.hidden = !msgs.length; errEl.textContent = msgs.join(" · "); }
    return added;
  }

  // ---- le scan réel (une file, jamais une salve)
  function scanHost(host, done) {
    fetch("/api/scan?host=" + encodeURIComponent(host), {headers: {Accept: "application/json"}})
      .then(function (r) { return r.json().then(function (j) { return {ok: r.ok, j: j}; }); })
      .then(function (p) { recordScan(host, p.j, p.ok); if (done) done(); })
      .catch(function () { recordScan(host, null, false); if (done) done(); });
  }

  var form = document.querySelector("[data-est-form]");
  if (form) form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var ta = document.querySelector("[data-est-hosts]");
    var raw = (ta && ta.value || "").trim();
    if (!raw) { if (errEl) { errEl.hidden = false; errEl.textContent = S.add_empty; } return; }
    var list = raw.split(/[\\n,\\s;]+/).map(function (l) {
      return l.trim().toLowerCase().replace(/^https?:\\/\\//, "").replace(/\\/$/, "").split(":")[0].split("/")[0];
    }).filter(Boolean);
    var added = addHosts(list);
    if (ta) ta.value = "";
    runQueue(added, S.rounds_all);
  });

  // ---- la ronde + le scan global (visibles, séquentiels, plafonnés)
  function setStatus(t) { var el = document.querySelector("[data-rounds-status]"); if (el) el.textContent = t; }
  var QBUSY = false;
  function runQueue(list, label) {
    if (!list || !list.length) return;
    var i = 0;
    QBUSY = true;
    function next() {
      if (i >= list.length) {
        QBUSY = false;
        setStatus(fmtT(S.rounds_done, {n: list.length}));
        // la ronde vient d'écrire — le bandeau « depuis votre dernière
        // visite » se re-calcule immédiatement (LV0 = la visite d'avant).
        renderSince(typeof LV0 === "string" ? LV0 : "");
        return;
      }
      var h = list[i]; i = i + 1;
      setStatus(fmtT(label, {a: i, b: list.length}));
      scanHost(h, next);
    }
    setStatus(fmtT(label, {a: 0, b: list.length}));
    next();
  }
  function theRounds() {
    if (document.visibilityState && document.visibilityState !== "visible") return;
    if (QBUSY) return;
    var stale = V.hosts.filter(function (h) {
      return h.last_scan && h.last_scan.scanned_at && (Date.now() - Date.parse(h.last_scan.scanned_at)) > S.stale_ms;
    }).slice(0, S.rounds_cap).map(function (h) { return h.host; });
    if (!stale.length) { setStatus(S.rounds_fresh); return; }
    runQueue(stale, S.rounds_run);
  }
  var allBtn = document.querySelector("[data-scan-all]");
  if (allBtn) allBtn.addEventListener("click", function () {
    runQueue(V.hosts.map(function (h) { return h.host; }), S.rounds_all);
  });

  // ---- interactions déléguées : re-scan, retrait, tiroir, filtre, étiquette
  document.addEventListener("click", function (ev) {
    var rs = ev.target.closest ? ev.target.closest("[data-rescan]") : null;
    if (rs) { scanHost(rs.getAttribute("data-rescan"), function () {}); return; }
    var dl = ev.target.closest ? ev.target.closest("[data-del]") : null;
    if (dl) {
      var host = dl.getAttribute("data-del");
      pushEvents([E(host, "removed")]);
      V.hosts = V.hosts.filter(function (x) { return x.host !== host; });
      if (openHost === host) openHost = null;
      save();
      return;
    }
    var hb = ev.target.closest ? ev.target.closest("[data-hist]") : null;
    if (hb) { fillDrawer(hb.getAttribute("data-hist"), true); return; }
    var fl = ev.target.closest ? ev.target.closest("[data-filter]") : null;
    if (fl) { FILTER = fl.getAttribute("data-filter") || ""; renderTable(); return; }
    var tg = ev.target.closest ? ev.target.closest("[data-tag-save]") : null;
    if (tg) {
      var th = tg.getAttribute("data-tag-save");
      var inp = document.querySelector('[data-tag-in="' + th + '"]');
      var val = inp ? (inp.value || "").trim().slice(0, 40) : "";
      var hh = V.hosts.filter(function (x) { return x.host === th; })[0];
      if (hh) { hh.tag = val; save(); }
      return;
    }
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key !== "Enter") return;
    var inp = ev.target.closest ? ev.target.closest("[data-tag-in]") : null;
    if (!inp) return;
    ev.preventDefault();
    var th = inp.getAttribute("data-tag-in");
    var btn = document.querySelector('[data-tag-save="' + th + '"]');
    if (btn) btn.click();
  });

  // ---- pré-remplissage depuis le scanner (?hosts=a,b,c) — la falaise naturelle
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
      runQueue(added0, S.rounds_all);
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
            return '<button type="button" class="chip" data-sugg-add="' + escA(n) + '">' + esc(n) + " · " + esc(S.sugg_add) + "</button>";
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

  // ---- la demande d'activation de bloc au mur (dernier kilomètre du revenu)
  var wf = document.querySelector("[data-wall-form]");
  if (wf) {
    var wef = wf.querySelector("[data-wall-email]");
    if (wef && V.email) wef.value = V.email;
    var werr = wf.querySelector("[data-wall-err]");
    var wok = wf.querySelector("[data-wall-ok]");
    wf.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var email = ((wef || {}).value || "").trim().toLowerCase();
      function wfail(m) { if (werr) { werr.hidden = false; werr.textContent = m; } if (wok) wok.hidden = true; }
      if (!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(email)) { wfail(S.wall_req_err); return; }
      var btn = wf.querySelector("[data-wall-btn]");
      var span = btn ? (btn.querySelector("span") || btn) : null;
      var old = span ? span.textContent : "";
      if (span) span.textContent = S.wall_req_running;
      var note = (wf.querySelector("[data-wall-note]") || {}).value || "";
      var msg = (S.loc === "fr"
        ? "Demande d'activation de bloc Recensement — " + V.hosts.length + " hôtes dans le parc local, mur du 6e hôte atteint. Bloc de 25 hôtes à 9 €/mois demandé."
        : "Census block activation request — " + V.hosts.length + " hosts in the local estate, 6th-host wall reached. Block of 25 hosts at EUR 9/month requested.");
      if (note) msg += " " + note;
      fetch("/api/lead", {method: "POST",
        headers: {"Content-Type": "application/json", "Accept": "application/json"},
        body: JSON.stringify({name: V.name || email.split("@")[0], email: email,
                              topic: "block", consent: true,
                              elapsed_ms: Date.now() - T0, locale: S.loc,
                              when: "now", size: "unknown", message: msg})
      }).then(function (r) { return r.json(); }).then(function (j) {
        if (j && j.ok) {
          if (werr) werr.hidden = true;
          if (wok) { wok.hidden = false; wok.textContent = fmtT(S.wall_req_sent, {ref: j.ref || ""}); }
          if (btn) btn.disabled = true;
          if (span) span.textContent = old;
        } else { wfail(S.wall_req_err); if (span) span.textContent = old; }
      }).catch(function () { wfail(S.wall_req_err); if (span) span.textContent = old; });
    });
  }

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
        lines.push("SUMMARY:" + S.ics_prefix + ": " + (h.tag ? h.tag + " · " : "") + h.host + " (" + p[1] + ")");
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
    var rows = [["host", "tag", "expires", "days_left", "tls", "cipher", "key_exchange", "pq_hybrid_kex", "qv_findings", "issuer", "scanned_at", "report_url"]];
    V.hosts.forEach(function (h) {
      var sc = h.last_scan || {};
      rows.push([h.host, h.tag || "", sc.not_after || "", sc.days === null || sc.days === undefined ? "" : sc.days,
                 sc.tls || "", sc.cipher || "", sc.kex_group || "",
                 sc.kex_pq === true ? "yes" : (sc.kex_pq === false ? "no" : ""), sc.qv || 0, sc.issuer || "",
                 sc.scanned_at || "", sc.token ? (S.report_base + sc.token) : ""]);
    });
    var csv = rows.map(function (r) {
      return r.map(function (c) { return '"' + String(c == null ? "" : c).replace(/"/g, '""') + '"'; }).join(",");
    }).join("\\r\\n");
    download("harch-census-estate.csv", new Blob(["\\ufeff" + csv], {type: "text/csv;charset=utf-8"}));
  });
  var fileBtn = document.querySelector("[data-exp-file]");
  if (fileBtn) fileBtn.addEventListener("click", function () {
    var out = {format: "harch-census-estate", v: 2,
               exported_at: new Date().toISOString(),
               email: V.email || "", last_visit: V.last_visit || "",
               hosts: V.hosts, journal: V.journal || [], score_history: V.score_history || []};
    download("harch-estate.json", new Blob([JSON.stringify(out, null, 1)], {type: "application/json"}));
  });
  var imp = document.querySelector("[data-est-import]");
  if (imp) imp.addEventListener("change", function () {
    var f = imp.files && imp.files[0];
    if (!f) return;
    f.text().then(function (txt) {
      var j; try { j = JSON.parse(txt); } catch (e) { j = null; }
      if (j && j.format === "harch-census-estate" && j.hosts) {
        V.hosts = (j.hosts || []).map(function (h) {
          return {host: h.host, tag: h.tag || "", added_at: h.added_at || "",
                  history: h.history || (h.last_scan && !h.last_scan.error ? [h.last_scan] : []),
                  last_scan: h.last_scan || null};
        });
        V.journal = j.journal || [];
        V.score_history = j.score_history || [];
        V.v = 2;
        save();
      }
    });
  });

  // ---- le rapport de parc HTML autonome (l'artefact de gouvernance)
  function digestDoc() {
    var today = dayKey(Date.now());
    var scanned = V.hosts.filter(function (h) { return h.last_scan && !h.last_scan.error; });
    var qv = scanned.filter(function (h) { return (h.last_scan.qv || 0) > 0; }).length;
    var pq = scanned.filter(function (h) { return h.last_scan.kex_pq === true; }).length;
    var next = null;
    scanned.forEach(function (h) { var dd = h.last_scan.days; if (dd !== null && dd !== undefined && (next === null || dd < next)) next = dd; });
    function verdictTxt(h) {
      var sc = h.last_scan;
      if (!sc || sc.error) return S.dv_na;
      return (sc.qv || 0) > 0 ? S.dv_qv : S.dv_ok;
    }
    var rows = V.hosts.map(function (h) {
      var sc = h.last_scan || {};
      return "<tr><td><code>" + esc(h.host) + "</code></td><td>" + esc(h.tag || "") + "</td><td>" + esc(sc.not_after || "") + "</td><td>"
        + (sc.days === null || sc.days === undefined ? "" : String(sc.days)) + "</td><td>" + esc(sc.tls || "") + "</td><td>"
        + esc(sc.kex_group || "") + "</td><td>" + esc(verdictTxt(h)) + "</td></tr>";
    }).join("");
    var jr = (V.journal || []).slice(0, 15).map(function (e) {
      return "<li><b>" + esc((e.t || "").slice(0, 10)) + "</b> — <code>" + esc(e.h) + "</code> — " + esc(evText(e)) + "</li>";
    }).join("");
    var L = [];
    L.push("<!doctype html><html lang=\\"" + S.loc + "\\"><head><meta charset=\\"utf-8\\">");
    L.push("<title>" + esc(S.brand) + " — " + esc(S.dig_title) + " — " + today + "</title>");
    L.push("<style>");
    L.push("body{font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:#141414;background:#fff;max-width:52rem;margin:0 auto;padding:2.5rem 1.5rem;box-sizing:border-box}");
    L.push(".dg-brand{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.8rem;letter-spacing:.14em;text-transform:uppercase;color:#555;margin:0}");
    L.push("h1{font-size:1.6rem;margin:.4rem 0 .2rem}");
    L.push(".dg-meta{color:#555;font-size:.85rem;margin:0 0 2rem}");
    L.push(".dg-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:.8rem;margin:0 0 1.6rem}");
    L.push(".dg-cell{border:1px solid #ddd;padding:.8rem}");
    L.push(".dg-cell b{display:block;font-size:1.3rem}");
    L.push(".dg-cell span{color:#555;font-size:.72rem;letter-spacing:.06em;text-transform:uppercase}");
    L.push("h2{font-size:1.05rem;margin:2.2rem 0 .8rem}");
    L.push("table{width:100%%;border-collapse:collapse;font-size:.85rem}");
    L.push("th,td{border:1px solid #ddd;padding:.45rem .55rem;text-align:left;vertical-align:top}");
    L.push("th{background:#f6f6f6;font-size:.72rem;letter-spacing:.05em;text-transform:uppercase}");
    L.push("code{font-family:ui-monospace,Menlo,Consolas,monospace}");
    L.push("ol{padding-left:1.2rem;font-size:.88rem;margin:0}");
    L.push(".dg-j li{margin:.3rem 0}");
    L.push(".dg-spark{display:block;width:100%%;max-width:24rem;margin:.6rem 0 .5rem}");
    L.push(".dg-spark-base{stroke:#ddd;stroke-width:1}");
    L.push(".dg-line{fill:none;stroke-width:2;stroke-linejoin:round;stroke-linecap:round}");
    L.push(".dg-line--qv{stroke:#a8681f}");
    L.push(".dg-line--pq{stroke:#2e7d4f}");
    L.push(".dg-dot--qv{fill:#a8681f}");
    L.push(".dg-leg{margin:0 0 1.2rem;font-size:.72rem;color:#555;display:flex;gap:1.1rem;flex-wrap:wrap}");
    L.push(".dg-legk{display:inline-block;width:.95rem;height:2px;vertical-align:middle;margin-right:.35rem}");
    L.push(".dg-legk--qv{background:#a8681f}");
    L.push(".dg-legk--pq{background:#2e7d4f}");
    L.push(".dg-foot{margin-top:2.5rem;border-top:1px solid #ddd;padding-top:1rem;color:#555;font-size:.78rem}");
    L.push(".dg-layers{margin:.5rem 0 0;font-size:.75rem;color:#555;border-inline-start:2px solid #ddd;padding-left:.6rem}");
    L.push("@media print{body{padding:0;max-width:none}}");
    L.push("</style></head><body>");
    L.push("<p class=\\"dg-brand\\">" + esc(S.brand) + "</p>");
    L.push("<h1>" + esc(S.dig_title) + "</h1>");
    L.push("<p class=\\"dg-meta\\">" + esc(S.dig_gen) + " " + today + " · " + esc(S.dig_operator) + ": " + esc(V.email || "") + "</p>");
    L.push("<div class=\\"dg-grid\\">");
    L.push("<div class=\\"dg-cell\\"><b>" + V.hosts.length + "</b><span>" + esc(S.dig_hosts) + "</span></div>");
    L.push("<div class=\\"dg-cell\\"><b>" + scanned.length + "</b><span>" + esc(S.tbl_scanned) + "</span></div>");
    L.push("<div class=\\"dg-cell\\"><b>" + qv + "/" + scanned.length + "</b><span>" + esc(S.dig_qv) + "</span></div>");
    L.push("<div class=\\"dg-cell\\"><b>" + pq + "/" + scanned.length + "</b><span>" + esc(S.dig_pq) + "</span></div>");
    L.push("<div class=\\"dg-cell\\"><b>" + (next === null ? "—" : next + " d") + "</b><span>" + esc(S.dig_next) + "</span></div>");
    L.push("</div>");
    var sp = sparkSvg("dg");
    if (sp) L.push(sp + legHtml("dg"));
    L.push("<h2>" + esc(S.dig_journal) + "</h2>");
    L.push(jr ? "<ol class=\\"dg-j\\">" + jr + "</ol>" : "<p>—</p>");
    L.push("<h2>" + esc(S.dig_table) + "</h2>");
    L.push("<table><thead><tr><th>" + esc(S.tbl_host) + "</th><th>" + esc(S.hist_tag) + "</th><th>" + esc(S.tbl_exp)
      + "</th><th>" + esc(S.ev_dunit) + "</th><th>" + esc(S.tbl_tls) + "</th><th>" + esc(S.tbl_kex)
      + "</th><th>" + esc(S.tbl_pqc) + "</th></tr></thead><tbody>" + rows + "</tbody></table>");
    // CHANTIER 122 r2 : la ligne deux couches — sans elle, le cas mixte
    // (journal « négocie l'hybride PQ » vs verdict « vulnérable au
    // quantique ») se lit comme une incohérence (audit VLM du digest).
    L.push("<p class=\\"dg-layers\\">" + esc(S.score_layers) + "</p>");
    L.push("<p class=\\"dg-foot\\">" + esc(S.dig_footer) + "</p>");
    L.push("</body></html>");
    return L.join("\\n");
  }
  var dgBtn = document.querySelector("[data-exp-digest]");
  if (dgBtn) dgBtn.addEventListener("click", function () {
    if (!V.hosts.length) return;
    download("harch-estate-report-" + dayKey(Date.now()) + ".html",
             new Blob([digestDoc()], {type: "text/html;charset=utf-8"}));
  });

  // ---- initialisation : rendu, bandeau, horodatage de visite, ronde
  var LV0 = V.last_visit || "";   // la visite PRÉCÉDENTE — le bandeau s'y réfère
  render();
  renderSince(LV0);
  V.last_visit = new Date().toISOString();
  vaultSet(V);
  setTimeout(theRounds, 1200);
})();
"""
    return js % jsp


# ---------------------------------------------------------------------------
# build() — écrit les 4 écrans, aucune entrée sitemap (noindex assumé)
# ---------------------------------------------------------------------------
def build():
    for loc in ("en", "fr"):
        B.W("%s/account.html" % loc, render_account(loc))
        B.W("%s/account/estate.html" % loc, render_estate(loc))
    print("Chantier 118 — Census account: /account + /account/estate (EN+FR, noindex)")
    return []
