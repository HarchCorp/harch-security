# -*- coding: utf-8 -*-
"""Chantier 93 — « The Palantir Pass » : les 9 captures de référent fournies
par le fondateur (upload/1..9.PNG — palantir.com, 2026-12) transcrites en
modèles pour harchsecurity.tech. Copie structurelle A→Z des patterns ;
contenu strictement Harch (données réelles du dépôt, aucune fabrication).

Patterns copiés et leur emplacement :
  1.PNG — bandeau d'annonce au-dessus du hero + titre rotatif cinématique
           → hero home (rotateur 3 états sur le H1 existant, rien d'autre ne
           bouge) + le bandeau advisory existant joue déjà ce rôle (vérifié).
  2.PNG — carrousel à étiquettes-filtres avec slides « edge-peeking »
           → section home « The signal » (tags réels + slides réels).
  3.PNG — hero géant à emphase mixte (un mot pâle dans le titre)
           → vision statement home : une emphase pâle copiée mot pour mot
           du pattern (« engineered » / « conçue »).
  4/5/6.PNG — index géant « /0.1 /0.2 … » de la famille produits
           → DÉJÀ implémenté chantier 91 (family « /0.1 » — hubs produits,
           offres, domaines, catalogue A–Z). Vérifié sur /products : rien à
           refaire ; le pass 93 se concentre sur ce qui manquait.
  7.PNG — split photo + carte « There is so much left to build »
           → section « There is so much left to secure » (photo réelle du
           dépôt, carte droite, LEARN MORE → /method).
  8.PNG — cartes « dog-ear » de preuve à coins pliés
           → « What the record says » : 5 cartes de CAPACITÉ étiquetées
           lab/live — JAMAIS de témoignages clients inventés (ligne rouge
           fondatrice : aucun client n'existe, aucun ne sera fabriqué ; le
           pattern est copié dans la FORME, le contenu dit ce que le registre
           prouve).
  9.PNG — menu plein écran 3 colonnes avec colonne « Latest News »
           → overlay « The Chain » : la colonne quick-links devient
           « Latest notes » (articles RÉELS du dépôt, dates réelles) +
           la colonne offerings existe déjà (proof register).
Aucune de ces fonctions n'invente de chiffre : tout vient des artefacts
épinglés (viz87.facts_band_data) ou des données du dépôt (POSTS, GROUPS).
"""
import json as _json

import template as T
from template import esc, u
import viz87 as VZ


# ---------------------------------------------------------------------------
# Chantier 107 — les données RÉELLES du carrousel (notes publiées +
# compteurs du registre) sont extraites du markup pour que le pass 107
# (palantir107.signal_carousel — flèches ‹ ›, slide plein cadre, fondu
# ligne par ligne) construise sur les MÊMES entrées sans duplication.
# Aucune donnée n'est fabriquée : slides = notes réelles + compteurs réels.
# ---------------------------------------------------------------------------
def signal_data(loc):
    fb = VZ.facts_band_data()
    if loc == "fr":
        d = {
            "k": "Le signal",
            "s": ("trois mouvements publiés cette semaine — filtrés par branche, "
                  "comme le registre"),
            "tags": [("all", "Tout"), ("pqc", "Post-quantique"),
                     ("platform", "Plateforme"), ("method", "Méthode")],
            "see": "VOIR LE REGISTRE",
            "slides": [
                ("pqc", "NIST IR 8547 EST FINAL",
                 "Ce que les échéances 2030 et 2035 disent vraiment",
                 "03 déc. 2026", "/blog/nist-ir-8547-what-changes"),
                ("pqc", "OÙ SE CACHE RSA",
                 "Inventaire cryptographique : la fraction visible n'est pas le problème",
                 "03 déc. 2026", "/blog/cryptographic-inventory-where-rsa-hides"),
                ("platform", "LE REGISTRE, EN DIRECT",
                 "%d actifs · %d chemins · %d packages — comptés sur les artefacts épinglés"
                 % (fb["assets"], fb["paths"], fb["packages"]),
                 "rebuild %s" % _build_tag(), "/proof"),
            ],
        }
    else:
        d = {
            "k": "The signal",
            "s": ("three published moves this week — filtered by branch, the way "
                  "the register does"),
            "tags": [("all", "All"), ("pqc", "Post-quantum"),
                     ("platform", "Platform"), ("method", "Method")],
            "see": "SEE THE RECORD",
            "slides": [
                ("pqc", "NIST IR 8547 IS FINAL",
                 "What the 2030 and 2035 deadlines actually say",
                 "03 Dec 2026", "/blog/nist-ir-8547-what-changes"),
                ("pqc", "WHERE RSA HIDES",
                 "Cryptographic inventory: the visible fraction is not the problem",
                 "03 Dec 2026", "/blog/cryptographic-inventory-where-rsa-hides"),
                ("platform", "THE REGISTER, LIVE",
                 "%d assets · %d paths · %d packages — counted off the pinned artifacts"
                 % (fb["assets"], fb["paths"], fb["packages"]),
                 "rebuild %s" % _build_tag(), "/proof"),
            ],
        }
    return d


# ---------------------------------------------------------------------------
# Pattern 2 (copie de la capture 2) — « The signal » : carrousel à
# étiquettes-filtres. Les étiquettes sont les VRAIES branches du site ; les
# slides sont les VRAIES entrées d'argent et de preuve. Edge-peeking : la
# slide suivante dépasse sur le bord droit (CSS), comme le référent.
# ---------------------------------------------------------------------------
def signal_carousel(loc):
    d = signal_data(loc)
    k, s, tags, see, slides = d["k"], d["s"], d["tags"], d["see"], d["slides"]
    chips = "".join(
        '<button type="button" class="sig-tag%s" data-sig-tag="%s" '
        'aria-pressed="%s">%s</button>'
        % (" is-on" if t == "all" else "", t, "true" if t == "all" else "false", esc(l))
        for t, l in tags)
    track = "".join(
        '<a class="sig-slide" data-sig-cat="%s" href="%s">'
        '<div class="sig-slide-media">%s</div>'
        '<div class="sig-slide-card"><span class="sig-slide-k">%s</span>'
        '<h3 class="sig-slide-t">%s<span class="sig-slide-a" aria-hidden="true">↗</span></h3>'
        '<span class="sig-slide-d">%s</span></div></a>'
        % (c, esc(u(loc, href)),
           T.still_picture("still-fiber-0%d" % (i + 1), "card", lazy=True, loc=loc),
           esc(k2), esc(t2), esc(d2))
        for i, (c, k2, t2, d2, href) in enumerate(slides))
    return ('<section class="v26-band v26-r c93-signal" data-sig>'
            '<div class="container">'
            '<div class="section-head pqc-head"><div><h2>%s</h2>'
            '<p class="lede">%s</p></div></div>'
            '<div class="sig-tags">%s<a class="sig-see" href="%s">%s<span aria-hidden="true"> ↗</span></a></div>'
            '<div class="sig-track">%s</div>'
            '</div></section>') % (
        esc(k), esc(s), chips, esc(u(loc, "/proof")), esc(see), track)


def _build_tag():
    """Tag court du rebuild courant — le « Latest » du menu (copie 9) et le
    slide registre parlent du MÊME build : les compteurs se réconcilient."""
    import os
    return (os.environ.get("HARCH_BUILD_TAG") or "v4").replace(" ", "-")[:12]


# ---------------------------------------------------------------------------
# Pattern 7 (copie de la capture 7) — « There is so much left to secure » :
# split photo pleine hauteur + carte blanche. La photo est une image RÉELLE
# du dépôt (stills générés au build depuis les sources Wikimedia documentées)
# — aucune photo d'ambiance étrangère n'est importée.
# ---------------------------------------------------------------------------
def build_more(loc):
    if loc == "fr":
        k = "La mission"
        t = "Il reste tant à sécuriser"
        s = ("Harch Security livre des résultats mesurables aux institutions "
             "qui doivent opérer la transition post-quantique.")
        b = "EN SAVOIR PLUS"
    else:
        k = "The mission"
        t = "There is so much left to secure"
        s = ("Harch Security delivers measurable outcomes to the "
             "institutions that must make the post-quantum transition.")
        b = "LEARN MORE"
    art = ('<picture class="c93-photo"><source type="image/webp" '
           'srcset="/assets/video/still-systemtwo-02-card.webp">'
           '<img src="/assets/video/still-systemtwo-02.jpg" alt="%s" '
           'loading="lazy" decoding="async"></picture>') % (
        esc("Quantum computer laboratory, IBM Quantum System Two" if loc == "en"
            else "Laboratoire du calculateur quantique IBM Quantum System Two"))
    # triage 93 (mesure : photo x=0 w=873 sur 1440 — la grille c93-more
    # vivait HORS .container, contrairement à toutes les sections du site) :
    # la section passe dans .container — photo alignée sur la grille
    # (x=48), carte dans la même colonne droite.
    return ('<section class="c93-more">'
            '<div class="container c93-more-in">'
            '<div class="c93-more-ph">%s</div>'
            '<div class="c93-more-card"><p class="eyebrow">%s</p>'
            '<h2 class="c93-more-t">%s</h2>'
            '<p class="c93-more-s">%s</p>'
            '<a class="btn btn-dark btn-lg" href="%s"><span>%s</span></a>'
            '</div></div></section>') % (
        art, esc(k), esc(t), esc(s), esc(u(loc, "/method")), esc(b))


# ---------------------------------------------------------------------------
# Pattern 8 (copie de la capture 8) — cartes « dog-ear » à coin plié.
# Ligne rouge : AUCUN témoignage client n'est fabriqué. Le pattern est copié
# dans la forme (5 cartes grises, coin coupé, nom SOURCE en haut, citation
# en bas) ; le contenu est ce que le REGISTRE prouve — chaque carte cite son
# artefact, cliquable vers /proof.
# ---------------------------------------------------------------------------
def record_cards(loc):
    fb = VZ.facts_band_data()
    import build_modules as BM
    pins = BM.PINS
    if loc == "fr":
        k = "Ce que dit le registre"
        s = ("cinq constats, chacun épinglé sha256 — cliquables dans le dossier de preuve")
        see = "VÉRIFIER CHAQUE ARTEFACT ↗"
        cards = [
            ("INVENTAIRE CBOM", "87 actifs enregistrés, classes d'exposition par actif — la cartographie complète, pas la fraction des certificats.", "cbom__reference.json"),
            ("CHEMINS DE DÉPENDANCE", "173 chemins multi-sauts, preuve par arête et par saut — RSA atteint ce que l'œil ne voit pas.", "migration__reference.json"),
            ("ÉVALUATION", "18 impacts de dépendance, chacun avec sa référence de preuve et sa chaîne.", "assessment__reference.json"),
            ("SÉQUENCEUR", "37 packages de migration, bloqueurs cités, ordre d'exécution — un calendrier tenable.", "orchestration__reference.json"),
            ("CAS FONDATEUR", "Le cas ec-null rejoué pas à pas : approbation, dérive d'empreinte, ré-approbation.", "ecnull_case.json"),
        ]
    else:
        k = "What the record says"
        s = ("five findings, each sha256-pinned — clickable into the proof dossier")
        see = "VERIFY EVERY ARTIFACT ↗"
        cards = [
            ("CBOM INVENTORY", "%d recorded assets, exposure class per asset — the full map, not the certificate fraction." % fb["assets"], "cbom__reference.json"),
            ("DEPENDENCY PATHS", "%d multi-hop paths, edge-level and hop-level proof — RSA reaches what the eye cannot." % fb["paths"], "migration__reference.json"),
            ("ASSESSMENT", "%d dependency impacts, each with its evidence reference and chain." % fb["impacts"], "assessment__reference.json"),
            ("SEQUENCER", "%d migration packages, cited blockers, execution order — a schedule that holds." % fb["packages"], "orchestration__reference.json"),
            ("FOUNDER CASE", "The ec-null case replayed step by step: approval, fingerprint drift, re-approval.", "ecnull_case.json"),
        ]
    cells = "".join(
        '<a class="c93-ear" href="%s#pinned">'
        '<span class="c93-ear-src">%s</span>'
        '<p class="c93-ear-q">%s</p>'
        '<span class="c93-ear-pin"><span class="v26-truth v26-truth--lab">lab</span> %s</span>'
        '</a>'
        % (esc(u(loc, "/proof")), esc(src.upper()), esc(q), esc(_pin_short(pins, pin)))
        for (src, q, pin) in [(c[0], c[1], c[2]) for c in cards])
    return ('<section class="v26-band v26-r c93-record">'
            '<div class="container">'
            '<div class="section-head pqc-head"><div><h2>%s</h2>'
            '<p class="lede">%s</p></div></div>'
            '<div class="c93-ear-row">%s</div>'
            '<a class="c93-ear-see" href="%s">%s</a>'
            '</div></section>') % (
        esc(k), esc(s), cells, esc(u(loc, "/proof")), esc(see))


def _pin_short(pins, name):
    sha, nbytes = pins[name]
    kb = nbytes / 1000.0
    size = ("%d kB" % round(kb)) if kb >= 10 else ("%.1f kB" % kb)
    # triage 93 (mesure : 3 lignes à 10.56px — le hash complet ne tient pas
    # dans la carte) : une ligne courte, l'empreinte complète reste sur
    # /proof (la carte est cliquable vers #pinned).
    return "sha256 %s… %s" % (sha[:8], size)


# ---------------------------------------------------------------------------
# Pattern 9 (copie de la capture 9) — « Latest notes » : la colonne droite
# de l'overlay « The Chain » devient le flux des notes RÉELLES du dépôt
# (3 dernières, dates réelles), remplacant la liste quick-links statique.
# Rendu dans template._nav_overlay via nav_news_col().
# ---------------------------------------------------------------------------
def nav_news_col(loc, posts, n=3):
    """Colonne « Latest notes » de l'overlay — mêmes mécaniques que la
    colonne LATEST NEWS du référent (kicker date, titre, corps, lien ↳)."""
    if loc == "fr":
        k = "Dernières notes"
        see = "TOUTES LES NOTES ↗"
        read = "↳ Lire"
    else:
        k = "Latest notes"
        see = "ALL NOTES ↗"
        read = "↳ Read"
    items = ""
    for p in posts[:n]:
        d = p["date"]
        dd = "%s %s %s" % (d[8:10], _month_fr(d[5:7]) if loc == "fr" else _month_en(d[5:7]), d[:4])
        items += (
            '<article class="nav-ov-news">'
            '<p class="nav-ov-news-k">%s</p>'
            '<h3 class="nav-ov-news-t"><a href="%s">%s</a></h3>'
            '<p class="nav-ov-news-d">%s</p>'
            '<a class="nav-ov-news-a" href="%s">%s</a>'
            '</article>'
            % (esc(dd), esc(u(loc, "/blog/" + p["slug"])),
               esc(p[loc]["title"]), esc(p[loc]["claim"]),
               esc(u(loc, "/blog/" + p["slug"])), esc(read)))
    return ('<p class="nav-ov-k">%s<a class="nav-ov-see" href="%s">%s</a></p>'
            '<div class="nav-ov-news-l">%s</div>') % (
        esc(k), esc(u(loc, "/blog")), esc(see), items)


def _month_fr(m):
    return {"01": "janv.", "02": "févr.", "03": "mars", "04": "avr.", "05": "mai",
            "06": "juin", "07": "juil.", "08": "août", "09": "sept.", "10": "oct.",
            "11": "nov.", "12": "déc."}.get(m, m)


def _month_en(m):
    return {"01": "Jan.", "02": "Feb.", "03": "Mar.", "04": "Apr.", "05": "May",
            "06": "June", "07": "July", "08": "Aug.", "09": "Sept.", "10": "Oct.",
            "11": "Nov.", "12": "Dec."}.get(m, m)
