# -*- coding: utf-8 -*-
"""Chantier 120 — build_compare.py : les 3 pages comparaisons (EN/FR).

/compare/ssl-labs-alternatives        — la matrice honnête des scanners TLS
/compare/pqc-readiness-checkers       — ce qu'un contrôle PQC doit tester
/compare/tls-ssl-checkers             — vérificateurs TLS/SSL comparés

Règle de vérité (mission fondateur) : chaque fait concurrentiel vient des
sources ouvertes vérifiées en recherche (robots.txt, pages outils, normes)
— harch-seo/02-seo-programmatique.md §1 ; chaque donnée chiffrée Harch
vient de data/pqc-index/measurements.json (mesuré, daté). Aucun test
concurrentiel inventé : ce que chaque outil fait est documenté par sa
propre page, citée. La matrice porte sa date de vérification.

Pages indexables, self-canonical, hreflang via le mécanisme v4, sitemap
0.8. Les trois partagent la matrice (l'actif de données), pas le texte :
intro, angles et FAQ sont distincts par page — la version FR est une
contextualisation francophone, pas une traduction molle.
"""
import json
import os

import template as T
from template import esc, u, page, hero, section, faq
import build_site as B
from template import C as TC

# ---------------------------------------------------------------------------
# La matrice — un fait par cellule, une source par ligne.
# Vérifié le 2026-12-21 (robots.txt et pages outils ouverts pendant la
# recherche — rapport 02 §1). "pq" = verdict de l'échange de clés post-
# quantique dans la poignée de main TLS.
# ---------------------------------------------------------------------------
VERIFY_DATE_EN = "verified 21 December 2026"
VERIFY_DATE_FR = "vérifié le 21 décembre 2026"

# (nom, fait libre, signup, pq_verdict, result_pages, lang, note, source_url, source_label)
MATRIX = [
    ("SSL Labs (Qualys)",
     True, False, False, False, "EN",
     "The reference tester since 2009. Its own analyze page documents no post-quantum handshake test, and its results are kept out of search engines by its robots.txt (Disallow: /ssltest/analyze.html).",
     "https://www.ssllabs.com/robots.txt", "ssllabs.com/robots.txt"),
    ("internet.nl",
     True, False, False, False, "NL/EN",
     "The Dutch platform's website test covers TLS and IPv6; result pages are blocked from indexing by its robots.txt (Disallow: /site/). No post-quantum verdict on its public test page.",
     "https://internet.nl/robots.txt", "internet.nl/robots.txt"),
    ("Mozilla Observatory (MDN)",
     True, False, False, False, "EN",
     "The HTTP Observatory grades response headers — a different job from a TLS handshake test. Results render client-side, with no static per-host report URL.",
     "https://developer.mozilla.org/en-US/observatory", "developer.mozilla.org/en-US/observatory"),
    ("CryptCheck",
     True, False, False, False, "FR",
     "The French checker's report URLs are allowed by an empty robots.txt, but the page it serves is a JavaScript shell — no data in the initial HTML.",
     "https://cryptcheck.fr/https/example.com", "cryptcheck.fr/https/example.com"),
    ("ImmuniWeb SSL Test",
     "Community Edition", "Full results", False, False, "EN",
     "Free landing pages exist for each test; result pages are blocked (Disallow: */ok/). No PQ column documented on the free SSL test; no prices published.",
     "https://www.immuniweb.com/robots.txt", "immuniweb.com/robots.txt"),
    ("Hardenize",
     True, False, False, False, "EN",
     "An open robots.txt, but its /demo/ returns 404 — no public, stable report pages to read.",
     "https://www.hardenize.com/robots.txt", "hardenize.com/robots.txt"),
    ("SSL Shopper",
     True, False, False, False, "EN",
     "A form-based checker with no per-host result pages — fine for a one-shot lookup, nothing to cite in an audit.",
     "https://www.sslshopper.com/robots.txt", "sslshopper.com/robots.txt"),
    ("Harch Security",
     True, False, True, True, "EN/FR",
     "Post-quantum verdict per layer (X25519MLKEM768 detection), native EN/FR, prices published, and 40 measured host profiles (/tls/<hostname>/) readable and indexable. The scan stores nothing.",
     "https://harchsecurity.tech/en/pqc-scan", "harchsecurity.tech/en/pqc-scan"),
]

MATRIX_FR = [
    ("SSL Labs (Qualys)",
     True, False, False, False, "EN",
     "Le testeur de référence depuis 2009. Sa propre page d'analyse ne documente aucun test de poignée de main post-quantique, et ses résultats sont tenus hors des moteurs par son robots.txt (Disallow: /ssltest/analyze.html).",
     "https://www.ssllabs.com/robots.txt", "ssllabs.com/robots.txt"),
    ("internet.nl",
     True, False, False, False, "NL/EN",
     "Le test de site de la plateforme néerlandaise couvre TLS et IPv6 ; les pages de résultats sont bloquées à l'indexation par son robots.txt (Disallow: /site/). Aucun verdict post-quantique sur sa page de test publique.",
     "https://internet.nl/robots.txt", "internet.nl/robots.txt"),
    ("Mozilla Observatory (MDN)",
     True, False, False, False, "EN",
     "L'HTTP Observatory note des en-têtes de réponse — un métier différent d'un test de poignée de main TLS. Les résultats sont rendus côté client, sans URL de rapport statique par hôte.",
     "https://developer.mozilla.org/en-US/observatory", "developer.mozilla.org/en-US/observatory"),
    ("CryptCheck",
     True, False, False, False, "FR",
     "Les URL de rapports du vérificateur français sont autorisées par un robots.txt vide, mais la page servie est une coquille JavaScript — aucune donnée dans le HTML initial.",
     "https://cryptcheck.fr/https/example.com", "cryptcheck.fr/https/example.com"),
    ("ImmuniWeb SSL Test",
     "Édition communautaire", "Résultats complets", False, False, "EN",
     "Des pages d'atterrissage gratuites existent pour chaque test ; les pages de résultats sont bloquées (Disallow: */ok/). Aucune colonne PQC documentée sur le test SSL gratuit ; aucun prix publié.",
     "https://www.immuniweb.com/robots.txt", "immuniweb.com/robots.txt"),
    ("Hardenize",
     True, False, False, False, "EN",
     "Un robots.txt ouvert, mais son /demo/ renvoie 404 — aucune page de rapport publique et stable à lire.",
     "https://www.hardenize.com/robots.txt", "hardenize.com/robots.txt"),
    ("SSL Shopper",
     True, False, False, False, "EN",
     "Un vérificateur par formulaire, sans pages de résultats par hôte — suffisant pour une vérification ponctuelle, rien à citer dans un audit.",
     "https://www.sslshopper.com/robots.txt", "sslshopper.com/robots.txt"),
    ("Harch Security",
     True, False, True, True, "EN/FR",
     "Verdict post-quantique par couche (détection X25519MLKEM768), EN/FR natif, prix publiés, et 40 profils d'hôtes mesurés (/tls/<hostname>/) lisibles et indexables. Le scan ne stocke rien.",
     "https://harchsecurity.tech/fr/pqc-scan", "harchsecurity.tech/fr/pqc-scan"),
]


def _yn(v, loc):
    if v is True:
        return "✓" if loc == "en" else "oui"
    if v is False:
        return "—" if loc == "en" else "non"
    return esc(v)


def _matrix_table(loc, rows):
    if loc == "en":
        heads = ["Tool", "Free tier", "Signup", "PQ verdict", "Result pages<br>indexable", "UI language"]
    else:
        heads = ["Outil", "Gratuit", "Inscription", "Verdict PQ", "Pages de résultats<br>indexables", "Langue"]
    body = []
    for name, free, signup, pq, idx, lang, note, src, src_label in rows:
        cells = "".join("<td>%s</td>" % _yn(x, loc) for x in (free, signup, pq, idx))
        body.append(
            '<tr><th scope="row"><a class="cmp-link" href="%s" rel="nofollow noopener" target="_blank">%s</a></th>'
            "%s<td>%s</td></tr>"
            % (esc(src), esc(name), cells, esc(lang)))
        body.append(
            '<tr class="cmp-note-row"><td colspan="6">%s <span class="mod-note">— <a href="%s" rel="nofollow noopener" target="_blank">%s</a></span></td></tr>'
            % (esc(note), esc(src), esc(src_label)))
    return ('<div class="est-table-wrap"><table class="est-table cmp-matrix">'
            "<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>"
            % ("".join("<th>%s</th>" % h for h in heads), "".join(body)))


# ---------------------------------------------------------------------------
# Textes par page — EN puis FR
# ---------------------------------------------------------------------------
PAGES = {
    "/compare/ssl-labs-alternatives": {
      "slug": "ssl-labs-alternatives",
      "en": dict(
        title="SSL Labs alternatives — compared, with sources",
        claim=("The 2026 landscape of free TLS testers, honestly compared: what "
               "each tool actually tests, whether its results are citable, and "
               "the post-quantum column none of the incumbents shows."),
        seo_title="SSL Labs alternatives — 8 TLS testers compared (2026)",
        seo_desc=("Looking beyond SSL Labs? 8 free TLS testers compared on what they "
                  "really test, PQC verdicts, citable results and languages — every "
                  "fact sourced from the tools' own pages, verified December 2026."),
        intro=[
            ("SSL Labs set the standard for TLS testing — and it still does its job well. "
             "But two things changed since it was designed: the NIST IR 8547 schedule now "
             "dates the retirement of RSA and ECC (deprecated after 2030, disallowed "
             "after 2035), and search engines, AI assistants and audit reports now need "
             "test results that can actually be cited and linked."),
            ("This comparison answers a narrow question: which free tester should you use "
             "in 2026 — for what job, in which language, with what evidence trail? Every "
             "cell in the matrix below is documented by the tool's own robots.txt or "
             "public page, %s. No benchmark was invented; nothing was tested behind "
             "closed doors." % VERIFY_DATE_EN),
            ("The one question none of the incumbent testers answers: does this host "
             "already negotiate the post-quantum hybrid? When we measured 42 of the "
             "web's most-visited sites with our own scanner, 29 of 40 already offered "
             "X25519MLKEM768 — a fact invisible to every matrix column that stops at "
             "TLS 1.3 and cipher suites. That measurement is public: the Harch PQC "
             "Index, dated and re-runnable."),
        ],
        angle_h="Why look beyond SSL Labs at all",
        angle=[
            ("Three honest reasons, none of them marketing. First: SSL Labs' own analyze "
             "page documents no post-quantum handshake test — its grading stops at the "
             "classical world, because that is what it was built to grade. Second: SSL "
             "Labs deliberately keeps its result pages out of search engines "
             "(robots.txt, Disallow: /ssltest/analyze.html) — its reports are for humans, "
             "not for citations. Third: the interface is English-only, while the "
             "regulatory wave (NIST IR 8547, EU preparations) is hitting francophone "
             "teams too."),
            ("None of these is a flaw. They are choices that left a space open — and the "
             "matrix below shows who occupies it, and how."),
        ],
        faq=[
            ("Is this comparison biased toward Harch?",
             "The matrix only states what each tool's own pages document, with the source linked in every row. Harch is in the matrix with its own limits stated: a per-scan public report page exists and expires after 6 hours (a verdict is a moment, not a status), the static host profiles cover 40 hosts today, and the scanner reads published properties — one handshake, no probing."),
            ("Why does 'results indexable' matter?",
             "Because a finding you cannot link is a finding you cannot cite — in an audit report, a ticket, or a message to your CDN provider. SSL Labs and internet.nl block their result pages by robots.txt by design; CryptCheck serves an empty shell. If you need evidence, the tool must produce a stable, readable page."),
            ("What does the PQ verdict column mean?",
             "Whether the tester reports if the host's TLS handshake already uses a post-quantum key exchange (the X25519MLKEM768 hybrid of FIPS 203). Under NIST IR 8547, classical public-key cryptography is deprecated after 2030 and disallowed after 2035 — a tester that cannot see that layer cannot tell you where you stand on the schedule."),
        ],
        sources_h="Sources — opened and verified %s" % VERIFY_DATE_EN,
      ),
      "fr": dict(
        title="Alternatives à SSL Labs — comparées, sources à l'appui",
        claim=("Le paysage 2026 des testeurs TLS gratuits, comparés honnêtement : ce "
               "que chaque outil teste réellement, si ses résultats sont citables, "
               "et la colonne post-quantique qu'aucun acteur en place n'affiche."),
        seo_title="Alternatives à SSL Labs — 8 testeurs TLS comparés (2026)",
        seo_desc=("Au-delà de SSL Labs ? 8 testeurs TLS gratuits comparés : ce qu'ils "
                  "testent vraiment, verdicts PQC, résultats citables et langues — "
                  "chaque fait sourcé depuis les pages des outils eux-mêmes, vérifié "
                  "décembre 2026."),
        intro=[
            ("SSL Labs a fixé le standard du test TLS — et il fait toujours ce travail "
             "correctement. Mais deux choses ont changé depuis sa conception : le "
             "calendrier NIST IR 8547 date désormais la retraite de RSA et de l'ECC "
             "(dépréciées après 2030, interdites après 2035), et les moteurs, les "
             "assistants IA et les rapports d'audit ont besoin de résultats qu'on peut "
             "réellement citer et lier."),
            ("Cette comparaison répond à une question précise : quel testeur gratuit "
             "utiliser en 2026 — pour quel travail, dans quelle langue, avec quelle "
             "piste de preuve ? Chaque cellule de la matrice ci-dessous est documentée "
             "par le robots.txt ou la page publique de l'outil concerné, %s. Aucun "
             "benchmark inventé ; rien n'a été testé en coulisses." % VERIFY_DATE_FR),
            ("La question à laquelle aucun testeur en place ne répond : cet hôte "
             "négocie-t-il déjà l'hybride post-quantique ? Quand nous avons mesuré "
             "42 des sites les plus visités du web avec notre propre scanner, 29 sur "
             "40 proposaient déjà X25519MLKEM768 — un fait invisible à toute matrice "
             "qui s'arrête à TLS 1.3 et aux suites. Cette mesure est publique : "
             "l'Index PQC Harch, daté et rejouable."),
        ],
        angle_h="Pourquoi chercher au-delà de SSL Labs",
        angle=[
            ("Trois raisons honnêtes, aucune publicitaire. Un : la propre page d'analyse "
             "de SSL Labs ne documente aucun test de poignée de main post-quantique — "
             "sa notation s'arrête au monde classique, parce que c'est ce pour quoi "
             "elle a été construite. Deux : SSL Labs maintient volontairement ses pages "
             "de résultats hors des moteurs (robots.txt, Disallow: /ssltest/analyze.html) — "
             "ses rapports sont pour des humains, pas pour des citations. Trois : "
             "l'interface est en anglais seul, alors que la vague réglementaire "
             "(NIST IR 8547, préparatifs européens) touche aussi les équipes "
             "francophones."),
            ("Aucun de ces constats n'est un défaut. Ce sont des choix qui ont laissé "
             "un espace ouvert — la matrice ci-dessous montre qui l'occupe, et comment."),
        ],
        faq=[
            ("Cette comparaison est-elle biaisée en faveur de Harch ?",
             "La matrice ne dit que ce que les pages des outils documentent, source liée sur chaque ligne. Harch y figure avec ses propres limites énoncées : une page de rapport public par scan existe et expire après 6 heures (un verdict est un moment, pas un statut), les profils d'hôtes statiques couvrent 40 hôtes aujourd'hui, et le scanner lit les propriétés publiées — une poignée de main, aucun sondage."),
            ("Pourquoi « pages indexables » est-il important ?",
             "Parce qu'un constat qu'on ne peut pas lier est un constat qu'on ne peut pas citer — dans un rapport d'audit, un ticket, ou un message à votre CDN. SSL Labs et internet.nl bloquent leurs pages de résultats par robots.txt, par design ; CryptCheck sert une coquille vide. S'il vous faut une preuve, l'outil doit produire une page stable et lisible."),
            ("Que signifie la colonne « verdict PQ » ?",
             "Si le testeur rapporte que la poignée de main TLS de l'hôte utilise déjà un échange de clés post-quantique (l'hybride X25519MLKEM768 de FIPS 203). Selon NIST IR 8547, la cryptographie à clé publique classique est dépréciée après 2030 et interdite après 2035 — un testeur qui ne voit pas cette couche ne peut pas vous dire où vous en êtes sur le calendrier."),
        ],
        sources_h="Sources — ouvertes et vérifiées %s" % VERIFY_DATE_FR,
      ),
    },
    "/compare/pqc-readiness-checkers": {
      "slug": "pqc-readiness-checkers",
      "en": dict(
        title="Post-quantum readiness checkers — what they must test",
        claim=("NIST IR 8547 dates the retirement of classical cryptography. A "
               "readiness check that cannot see the post-quantum layer is not a "
               "readiness check — here is what the free tools actually cover."),
        seo_title="Post-quantum readiness checkers — what they must test (2026)",
        seo_desc=("Which TLS checkers actually test post-quantum readiness? The layers a "
                  "PQC check must cover per NIST IR 8547, and what 7 free testers really "
                  "measure — facts sourced from the tools' own pages, December 2026."),
        intro=[
            ("NIST IR 8547 does not ask whether you are thinking about post-quantum "
             "cryptography. It dates the end of the classical era: RSA and ECC "
             "deprecated after 2030, disallowed after 2035, regardless of key size. "
             "A readiness checker, to deserve the name, must answer three questions: "
             "does the TLS handshake already negotiate a PQ key exchange, what "
             "algorithms do the certificates use, and what remains to inventory."),
            ("Most TLS testers predate the question entirely. Their pages are open — "
             "that is how the matrix below was built: one documented fact per cell, "
             "%s. No cell says more than its source." % VERIFY_DATE_EN),
            ("The measurement matters more than the list. Our own scanner measured 42 "
             "flagship sites on 21 December 2026: 29 of 40 reachable already negotiate "
             "the X25519MLKEM768 hybrid — proof that the post-quantum layer is "
             "deployable now, and visible to a checker that looks for it."),
        ],
        angle_h="The three layers a real readiness check must see",
        angle=[
            ("Layer 1 — the key exchange. The session's confidentiality rides on the "
             "handshake's key exchange group. The deployable answer today is the "
             "hybrid: X25519MLKEM768 (FIPS 203), already enabled in major browsers "
             "and CDNs. A checker that reports TLS 1.3 but not the kex group misses "
             "the entire schedule. Layer 2 — the certificate signatures. A PQ key "
             "exchange in front of a classical signature is a half-migration; the "
             "checker must name the signature algorithm. Layer 3 — the inventory. "
             "One public endpoint is one surface; a readiness verdict needs the "
             "estate. That is why our census account exists: hosts, countdowns and "
             "verdicts in one table."),
            ("No free tester covers all three layers today. The matrix shows exactly "
             "where each one stops — with the source for each claim."),
        ],
        faq=[
            ("What does 'PQ verdict' mean here?",
             "That the tester reports whether the host's TLS handshake already offers a post-quantum key exchange — specifically the X25519MLKEM768 hybrid standardised through FIPS 203. Among the testers compared, only Harch's scanner reports this today, because it offers the group and reads what the endpoint selects."),
            ("Why does harvest-now-decrypt-later make this urgent?",
             "Traffic recorded today can be decrypted later, once quantum computers arrive. The confidentiality of today's sessions is what the PQ key exchange protects immediately — which is why a readiness check that ignores the handshake layer misses the only layer where acting now changes yesterday's exposure."),
            ("Does a good TLS 1.3 grade mean readiness?",
             "No. TLS 1.3 is the transport baseline that made the hybrid possible, but a host can have an A-grade TLS 1.3 configuration and a purely classical key exchange. Readiness against NIST IR 8547 is a property of the algorithms, not of the protocol version."),
        ],
        sources_h="Sources — opened and verified %s" % VERIFY_DATE_EN,
      ),
      "fr": dict(
        title="Contrôles de préparation post-quantique — ce qu'ils doivent tester",
        claim=("NIST IR 8547 date la retraite de la cryptographie classique. Un contrôle "
               "de préparation qui ne voit pas la couche post-quantique n'est pas un "
               "contrôle — voici ce que les outils gratuits couvrent vraiment."),
        seo_title="Vérificateurs de préparation post-quantique — ce qu'ils testent (2026)",
        seo_desc=("Quels vérificateurs TLS testent vraiment le post-quantique ? Les "
                  "couches qu'un contrôle PQC doit couvrir selon NIST IR 8547, et ce "
                  "que 7 outils gratuits mesurent réellement — faits sourcés depuis "
                  "les pages des outils, décembre 2026."),
        intro=[
            ("NIST IR 8547 ne demande pas si vous réfléchissez à la cryptographie "
             "post-quantique. Il date la fin de l'ère classique : RSA et ECC "
             "dépréciées après 2030, interdites après 2035, quelle que soit la "
             "taille de clé. Un contrôle de préparation, pour mériter son nom, doit "
             "répondre à trois questions : la poignée de main TLS négocie-t-elle déjà "
             "un échange de clés PQ, quels algorithmes utilisent les certificats, et "
             "que reste-t-il à inventorier."),
            ("La plupart des testeurs TLS sont antérieurs à la question. Leurs pages "
             "sont ouvertes — c'est ainsi que la matrice ci-dessous a été construite : "
             "un fait documenté par cellule, %s. Aucune cellule ne dit plus que sa "
             "source." % VERIFY_DATE_FR),
            ("La mesure compte plus que la liste. Notre propre scanner a mesuré 42 "
             "sites phares le 21 décembre 2026 : 29 sur 40 joignables négocient déjà "
             "l'hybride X25519MLKEM768 — la preuve que la couche post-quantique se "
             "déploie maintenant, et qu'elle est visible pour un contrôle qui la "
             "cherche."),
        ],
        angle_h="Les trois couches qu'un vrai contrôle doit voir",
        angle=[
            ("Couche 1 — l'échange de clés. La confidentialité de la session repose "
             "sur le groupe d'échange de la poignée de main. La réponse déployable "
             "aujourd'hui est l'hybride : X25519MLKEM768 (FIPS 203), déjà actif dans "
             "les grands navigateurs et CDN. Un contrôle qui rapporte TLS 1.3 mais "
             "pas le groupe d'échange rate tout le calendrier. Couche 2 — les "
             "signatures de certificats. Un échange de clés PQ devant une signature "
             "classique est une demi-migration ; le contrôle doit nommer "
             "l'algorithme de signature. Couche 3 — l'inventaire. Un point de "
             "terminaison public est une surface ; un verdict de préparation exige "
             "le parc. C'est pour ça que notre compte Recensement existe : hôtes, "
             "comptes à rebours et verdicts dans un seul tableau."),
            ("Aucun testeur gratuit ne couvre les trois couches aujourd'hui. La "
             "matrice montre exactement où chacun s'arrête — avec la source de chaque "
             "affirmation."),
        ],
        faq=[
            ("Que signifie « verdict PQ » ici ?",
             "Que le testeur rapporte si la poignée de main TLS de l'hôte propose déjà un échange de clés post-quantique — précisément l'hybride X25519MLKEM768 normalisé par FIPS 203. Parmi les testeurs comparés, seul le scanner Harch le rapporte aujourd'hui, parce qu'il propose le groupe et lit ce que le point de terminaison choisit."),
            ("Pourquoi « récolter maintenant, déchiffrer plus tard » rend-il cela urgent ?",
             "Un trafic enregistré aujourd'hui peut être déchiffré plus tard, quand les ordinateurs quantiques arriveront. La confidentialité des sessions d'aujourd'hui, c'est ce que l'échange de clés PQ protège immédiatement — voilà pourquoi un contrôle qui ignore la couche de poignée de main manque la seule couche où agir maintenant change l'exposition d'hier."),
            ("Une bonne note TLS 1.3 signifie-t-elle préparation ?",
             "Non. TLS 1.3 est la base de transport qui a rendu l'hybride possible, mais un hôte peut afficher une configuration TLS 1.3 notée A et un échange de clés purement classique. La préparation au calendrier NIST IR 8547 est une propriété des algorithmes, pas de la version du protocole."),
        ],
        sources_h="Sources — ouvertes et vérifiées %s" % VERIFY_DATE_FR,
      ),
    },
    "/compare/tls-ssl-checkers": {
      "slug": "tls-ssl-checkers",
      "en": dict(
        title="TLS and SSL checkers — compared on depth and evidence",
        claim=("A certificate expiry widget, a header grader, a full handshake test — "
               "not the same job. Eight free checkers, sorted by what they actually "
               "measure, with every claim sourced."),
        seo_title="TLS/SSL checkers compared — depth, freshness, evidence (2026)",
        seo_desc=("TLS checker comparison 2026: which tools check certificate expiry, "
                  "which grade headers, which read the full handshake — and which ones "
                  "produce citable results. 8 free checkers, facts sourced and verified."),
        intro=[
            ("TLS 1.0 and 1.1 are formally deprecated (RFC 8996). TLS 1.3 adoption "
             "keeps climbing, tracked publicly by SSL Pulse. And NIST IR 8547 now "
             "dates the next transition. Between those three facts sits a crowded "
             "shelf of 'SSL checkers' — whose depth varies from a certificate "
             "expiry widget to a full handshake analysis."),
            ("The comparison below sorts eight free checkers by what they measure, "
             "and by the evidence they leave behind: can you link the result in an "
             "audit, or does it evaporate with the page? One documented fact per "
             "cell, %s — the tools' own pages are the sources." % VERIFY_DATE_EN),
            ("Depth has a simple test: does the checker read what the endpoint "
             "actually negotiates, or only what it certifies? The handshake's key "
             "exchange group — including the post-quantum X25519MLKEM768 hybrid — "
             "is where the 2026 question lives. Our scanner measures exactly that "
             "layer, one handshake per host, storing nothing."),
        ],
        angle_h="Four depths of checking — know which one you are running",
        angle=[
            ("Depth 1 — certificate metadata: expiry, issuer, chain. Useful, and "
             "available from any one-shot widget. Depth 2 — response headers: what "
             "Mozilla's Observatory grades; a different discipline from TLS. "
             "Depth 3 — the negotiated handshake: protocol version, cipher suite, "
             "key exchange group. Depth 4 — the schedule layer: is the key exchange "
             "post-quantum, where does this host sit against NIST IR 8547."),
            ("Most checkers on the shelf stop at depth 2. The matrix says which — "
             "and our own limits are stated in it too: Harch reads published "
             "properties only, one handshake per layer, no probing."),
        ],
        faq=[
            ("Do I need a checker at all if my CA auto-renews?",
             "Auto-renewal covers the certificate it knows about. The outages documented in the field come from the certificates nobody tracked — provisioned by a team that no longer exists, on a load balancer nobody owns. A checker that inventories the estate, not just the known list, is what closes that gap."),
            ("What is the difference between an SSL checker and a TLS tester?",
             "Nothing but age in the name: SSL is the deprecated protocol family; TLS is its successor. 'SSL checker' survives in search queries, 'TLS tester' in tools. Both check the same modern handshakes — the matrix treats them as one category and says what each tool measures."),
            ("Why does Harch store nothing?",
             "Because the test sends one hostname and reads one handshake — there is nothing worth keeping, and saying so is checkable: the scan function's code is public, with its logging suppressed and a no-store response. Privacy-first is a design decision here, not a promise on a landing page."),
        ],
        sources_h="Sources — opened and verified %s" % VERIFY_DATE_EN,
      ),
      "fr": dict(
        title="Vérificateurs TLS et SSL — comparés en profondeur et en preuve",
        claim=("Un widget d'expiration, un noteur d'en-têtes, un test complet de "
               "poignée de main — pas le même métier. Huit vérificateurs gratuits, "
               "triés par ce qu'ils mesurent vraiment, chaque affirmation sourcée."),
        seo_title="Vérificateurs TLS/SSL comparés — profondeur, fraîcheur, preuve (2026)",
        seo_desc=("Comparaison des vérificateurs TLS 2026 : qui vérifie l'expiration de "
                  "certificat, qui note les en-têtes, qui lit la poignée de main "
                  "complète — et qui produit des résultats citables. 8 outils gratuits, "
                  "faits sourcés et vérifiés."),
        intro=[
            ("TLS 1.0 et 1.1 sont formellement dépréciés (RFC 8996). L'adoption de "
             "TLS 1.3 continue de grimper, suivie publiquement par SSL Pulse. Et "
             "NIST IR 8547 date désormais la transition suivante. Entre ces trois "
             "faits s'aligne une étagère bondée de « vérificateurs SSL » — dont la "
             "profondeur va du widget d'expiration de certificat à l'analyse "
             "complète de poignée de main."),
            ("La comparaison ci-dessous trie huit vérificateurs gratuits selon ce "
             "qu'ils mesurent, et selon la preuve qu'ils laissent : peut-on lier le "
             "résultat dans un audit, ou s'évapore-t-il avec la page ? Un fait "
             "documenté par cellule, %s — les pages des outils sont les sources." % VERIFY_DATE_FR),
            ("La profondeur a un test simple : le vérificateur lit-il ce que le "
             "point de terminaison négocie réellement, ou seulement ce qu'il "
             "certifie ? Le groupe d'échange de clés de la poignée de main — "
             "l'hybride post-quantique X25519MLKEM768 compris — est là où vit la "
             "question 2026. Notre scanner mesure exactement cette couche : une "
             "poignée de main par hôte, rien stocké."),
        ],
        angle_h="Quatre profondeurs de contrôle — savez laquelle vous exécutez",
        angle=[
            ("Profondeur 1 — métadonnées du certificat : expiration, émetteur, "
             "chaîne. Utile, et disponible dans tout widget ponctuel. Profondeur 2 — "
             "en-têtes de réponse : ce que note l'Observatory de Mozilla ; une "
             "discipline différente du TLS. Profondeur 3 — la poignée de main "
             "négociée : version du protocole, suite, groupe d'échange de clés. "
             "Profondeur 4 — la couche calendrier : l'échange est-il "
             "post-quantique, où cet hôte se situe-t-il au regard de NIST IR 8547."),
            ("La plupart des vérificateurs de l'étagère s'arrêtent à la profondeur 2. "
             "La matrice dit lesquels — et nos propres limites y sont énoncées aussi : "
             "Harch lit les propriétés publiées uniquement, une poignée de main par "
             "couche, aucun sondage."),
        ],
        faq=[
            ("Ai-je besoin d'un vérificateur si mon AC se renouvelle automatiquement ?",
             "Le renouvellement automatique couvre le certificat qu'il connaît. Les pannes documentées sur le terrain viennent des certificats que personne ne suivait — provisionnés par une équipe qui n'existe plus, sur un répartiteur de charge que personne ne possède. Un vérificateur qui inventorie le parc, pas seulement la liste connue, ferme cet écart."),
            ("Quelle différence entre « vérificateur SSL » et « testeur TLS » ?",
             "Rien que l'âge du nom : SSL est la famille de protocoles dépréciée ; TLS est son successeur. « Vérificateur SSL » survit dans les requêtes, « testeur TLS » dans les outils. Les deux vérifient les mêmes poignées de main modernes — la matrice les traite comme une seule catégorie et dit ce que chaque outil mesure."),
            ("Pourquoi Harch ne stocke-t-il rien ?",
             "Parce que le test envoie un nom d'hôte et lit une poignée de main — il n'y a rien qui vaille la peine d'être gardé, et c'est vérifiable : le code de la fonction de scan est public, sa journalisation supprimée, sa réponse en no-store. Le privacy-first y est une décision de conception, pas une promesse de page d'atterrissage."),
        ],
        sources_h="Sources — ouvertes et vérifiées %s" % VERIFY_DATE_FR,
      ),
    },
}

STANDARDS = [
    ("NIST IR 8547 (final)", "https://csrc.nist.gov/pubs/ir/8547/final",
     "The transition schedule: classical public-key algorithms deprecated after 2030, disallowed after 2035.",
     "Le calendrier de transition : algorithmes à clé publique classiques dépréciés après 2030, interdits après 2035."),
    ("RFC 8446", "https://datatracker.ietf.org/doc/html/rfc8446",
     "TLS 1.3 — the transport baseline that made the hybrid key exchanges possible.",
     "TLS 1.3 — la base de transport qui a rendu possibles les échanges de clés hybrides."),
    ("RFC 8996", "https://www.rfc-editor.org/rfc/rfc8996",
     "Formal deprecation of TLS 1.0 and TLS 1.1.",
     "Dépréciation formelle de TLS 1.0 et TLS 1.1."),
    ("SSL Pulse", "https://www.ssllabs.com/ssl-pulse/",
     "The public tracker of TLS adoption across the web's most-visited sites.",
     "Le suivi public de l'adoption TLS sur les sites les plus visités du web."),
    ("Harch PQC Index", "https://harchsecurity.tech/en/pqc-index/",
     "42 flagship sites, 40 measured, 29 negotiating X25519MLKEM768 — measured 21 December 2026.",
     "42 sites phares, 40 mesurés, 29 négocient X25519MLKEM768 — mesuré le 21 décembre 2026."),
]


def _sources(loc):
    rows = "".join(
        '<li><a href="%s" rel="noopener" target="_blank">%s</a><span class="mod-note"> — %s</span></li>'
        % (esc(url), esc(name), esc(desc_en if loc == "en" else desc_fr))
        for name, url, desc_en, desc_fr in STANDARDS)
    # tool sources live inside the matrix rows; standards here
    return '<ul class="census-def-list cmp-sources">%s</ul>' % rows


def _render(loc, meta, url_path):
    rows = MATRIX if loc == "en" else MATRIX_FR
    ui = TC.UI[loc]
    res_label = ui["nav"]["resources"]
    body = hero(loc, res_label, meta["title"], meta["claim"],
                u(loc, "/pqc-scan"),
                ("Run the free scan" if loc == "en" else "Lancer le scan gratuit"),
                u(loc, "/pqc-index"),
                ("The PQC Index — measured" if loc == "en" else "L'Index PQC — mesuré"),
                primary_acid=True)
    intro_html = "".join("<p>%s</p>" % esc(p) for p in meta["intro"])
    body += ('<section class="section reveal"><div class="container">'
             '<div class="prose">%s</div></div></section>' % intro_html)
    # the matrix
    if loc == "en":
        tbl_h = "The matrix — one documented fact per cell"
        tbl_s = ("Every row links its own source. « PQ verdict » = does the tester report "
                 "the post-quantum key exchange of the handshake. « Result pages "
                 "indexable » = does a finished test leave a page you can link in an audit.")
    else:
        tbl_h = "La matrice — un fait documenté par cellule"
        tbl_s = ("Chaque ligne lie sa propre source. « Verdict PQ » = le testeur "
                 "rapporte-t-il l'échange de clés post-quantique de la poignée de main. "
                 "« Pages indexables » = un test terminé laisse-t-il une page qu'on peut "
                 "lier dans un audit.")
    body += section(tbl_h, _matrix_table(loc, rows), sub=tbl_s)
    # the angle
    angle_html = "".join("<p>%s</p>" % esc(p) for p in meta["angle"])
    body += ('<section class="section reveal alt"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>'
             '<div class="prose">%s</div></div></section>' % (esc(meta["angle_h"]), angle_html))
    # sources
    body += section(meta["sources_h"], _sources(loc), cls="alt")
    # FAQ
    body += section(ui["sections"]["faq"], faq(meta["faq"]))
    # CTA strip
    if loc == "en":
        k = "THE FREE SCANNER"
        t = "Run the check the others do not run"
        d = ("One hostname, one handshake per layer — the post-quantum verdict included, "
             "nothing stored, no signup.")
        b = "Scan a host free"
    else:
        k = "LE SCANNER GRATUIT"
        t = "Exécutez le contrôle que les autres n'exécutent pas"
        d = ("Un nom d'hôte, une poignée de main par couche — le verdict post-quantique "
             "compris, rien stocké, sans inscription.")
        b = "Scanner un hôte gratuitement"
    body += ('<section class="section reveal"><div class="container">'
             '<div class="offer-strip"><div><p class="offer-k">%s</p>'
             '<h3 class="offer-t">%s</h3><p class="offer-d">%s</p></div>'
             '<a class="btn btn-acid" href="%s"><span>%s</span></a></div>'
             '</div></section>' % (esc(k), esc(t), esc(d), u(loc, "/pqc-scan"), esc(b)))
    # comparison siblings
    sibs = [p for p in PAGES if p != url_path]
    if loc == "en":
        sib_h = "The other comparisons"
    else:
        sib_h = "Les autres comparaisons"
    links = "".join(
        '<li><a href="%s">%s</a></li>' % (u(loc, p), esc(PAGES[p]["en" if loc == "en" else "fr"]["title"]))
        for p in sibs)
    body += ('<section class="section reveal alt"><div class="container">'
             '<div class="section-head"><h2>%s</h2></div>'
             '<ul class="census-def-list">%s</ul></div></section>' % (esc(sib_h), links))
    ld = [
        {"@context": "https://schema.org", "@type": "Article",
         "headline": meta["title"],
         "description": meta["seo_desc"],
         "inLanguage": loc,
         "datePublished": "2026-12-21", "dateModified": "2026-12-21",
         "author": {"@type": "Organization", "name": "Harch Security",
                    "url": "https://harchsecurity.tech"},
         "isAccessibleForFree": True,
         "url": "https://harchsecurity.tech%s" % u(loc, url_path)},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in meta["faq"]]},
    ]
    return page(loc, url_path, meta["seo_title"] + B.BRAND_TAIL[loc],
                B.cut(meta["seo_desc"]), body,
                [(res_label, "/resources"), (meta["title"], None)],
                ld=B._ld_jsonld(ld))


def build():
    """Écrit les 3 pages comparaisons × 2 locales. Retourne les entrées sitemap.
    Chemins identiques EN/FR (convention du site : /fr/pricing, /fr/account…)
    — le mécanisme hreflang v4 (sitemap + head) suppose l'équivalence stricte."""
    entries = []
    for url_path, meta in PAGES.items():
        for loc in ("en", "fr"):
            B.W("%s%s.html" % (loc, url_path), _render(loc, meta[loc], url_path))
            if loc == "en":
                entries.append((url_path, "0.8"))
    print("Chantier 120 — Comparisons: 3 pages × 2 locales")
    return entries
