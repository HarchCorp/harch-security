#!/usr/bin/env python3
"""Wave-2 knowledge catalog update: guides section, live lanes, honest counts."""
import json

EN_GUIDES = {
    "meta": {
        "title": "Guides — practical, when the practice is real",
        "description": "Planned practical guides for security buyers and builders. The index is live; guides publish only with substance.",
    },
    "hero": {
        "label": "Guides",
        "title": "Guides, when the practice is real",
        "lede": "Guides are for doing: choosing a security direction, reading an assessment, running a remediation loop. They arrive after the concept library settles — the index opens now, honestly empty of guides.",
    },
    "planned": {
        "label": "The planned set",
        "title": "First guides, in preparation",
        "note": "Each guide will be written from practice inside the platform — nothing publishes as filler.",
        "items": [
            "How to read a security assessment",
            "How to scope an authorized engagement",
            "A remediation loop that actually closes",
            "Choosing evidence over promises",
            "Reading a findings ledger",
            "Questions to ask any security company",
        ],
    },
    "closing": {
        "label": "Guides",
        "title": "The index is live; the guides arrive with substance",
        "lede": "No guide publishes before the practice behind it is real — the same rule that governs every page here.",
    },
}

FR_GUIDES = {
    "meta": {
        "title": "Guides — pratiques, quand la pratique est réelle",
        "description": "Guides pratiques prévus pour acheteurs et bâtisseurs de sécurité. L'index est en ligne ; les guides paraîtront avec du fond.",
    },
    "hero": {
        "label": "Guides",
        "title": "Des guides, quand la pratique est réelle",
        "lede": "Les guides servent à faire : choisir une direction de sécurité, lire une évaluation, mener une boucle de remédiation. Ils arrivent après la stabilisation de la bibliothèque de concepts — l'index s'ouvre maintenant, honnêtement sans guides.",
    },
    "planned": {
        "label": "La série prévue",
        "title": "Premiers guides, en préparation",
        "note": "Chaque guide sera écrit depuis la pratique au sein de la plateforme — rien ne paraîtra comme remplissage.",
        "items": [
            "Lire une évaluation de sécurité",
            "Définir le périmètre d'un engagement autorisé",
            "Une boucle de remédiation qui se referme vraiment",
            "Choisir les preuves plutôt que les promesses",
            "Lire un registre de constats",
            "Les questions à poser à toute entreprise de sécurité",
        ],
    },
    "closing": {
        "label": "Guides",
        "title": "L'index est en ligne ; les guides arriveront avec du fond",
        "lede": "Aucun guide ne paraîtra avant que la pratique derrière lui soit réelle — la même règle qui gouverne chaque page ici.",
    },
}


def patch(path, guides, loc):
    d = json.load(open(path, encoding="utf-8"))

    # 1. lanes: concepts (7 live), glossary (implemented, 19 terms)
    for lane in d["index"]["lanes"]["items"]:
        if lane["title"] == "Security concepts":
            lane["line"] = (
                "One concept per page — penetration testing, red teaming, threat modeling, "
                "vulnerability management and more, each explained from first principles with "
                "cross-links. Seven explainers are live; the set grows one page at a time."
            )
        elif lane["title"] == "The glossary":
            lane["status"] = "implemented"
            lane["line"] = (
                "Nineteen terms live — every term this site uses, defined the way we use it, "
                "cross-linked to the concept pages that explain it and the platform pages that use it."
            )
            lane["href"] = "/insights/glossary"

    # 2. concepts index honesty
    d["concepts"]["hero"]["lede"] = (
        "Each explainer takes one concept — what it is, what it is not, where the term is abused — "
        "and defines it the way the platform uses it. Seven explainers are live; the remaining titles "
        "stay planned until their pages carry real substance."
    )
    d["concepts"]["planned"]["title"] = "The remaining 14, in preparation"
    d["concepts"]["closing"]["title"] = "Seven live, the rest on the way — no stubs"
    d["concepts"]["closing"]["lede"] = (
        "The library opens with seven substantive explainers and grows one page at a time — "
        "no thin pages will be published to fill the map."
    )

    # 3. guides section
    d["guides"] = guides

    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"patched {path} ({loc})")


# French lane titles differ — translate equivalently by position (lanes order is stable).
FR_LANE_LINES = {
    1: (
        "Un concept par page — test d'intrusion, red teaming, modélisation des menaces, gestion des "
        "vulnérabilités et plus, chacun expliqué depuis les premiers principes avec renvois. "
        "Sept explicatifs sont en ligne ; la série grandit une page à la fois."
    ),
    2: (
        "Dix-neuf termes en ligne — chaque terme que ce site emploie, défini comme nous l'employons, "
        "relié aux pages de concepts qui l'expliquent et aux pages de plateforme qui l'utilisent."
    ),
}


def patch_fr(path):
    d = json.load(open(path, encoding="utf-8"))
    items = d["index"]["lanes"]["items"]
    items[1]["line"] = FR_LANE_LINES[1]
    items[2]["status"] = "implemented"
    items[2]["line"] = FR_LANE_LINES[2]
    items[2]["href"] = "/insights/glossary"

    d["concepts"]["hero"]["lede"] = (
        "Chaque explicatif prend un concept — ce qu'il est, ce qu'il n'est pas, où le terme est "
        "détourné — et le définit comme la plateforme l'emploie. Sept explicatifs sont en ligne ; "
        "les autres titres restent prévus jusqu'à ce que leurs pages portent du vrai fond."
    )
    d["concepts"]["planned"]["title"] = "Les 14 restants, en préparation"
    d["concepts"]["closing"]["title"] = "Sept en ligne, les autres suivront — aucun remplissage"
    d["concepts"]["closing"]["lede"] = (
        "La bibliothèque s'ouvre avec sept explicatifs consistants et grandit une page à la fois — "
        "aucune page maigre ne sera publiée pour remplir la carte."
    )
    d["guides"] = FR_GUIDES
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"patched {path} (fr)")


patch("src/messages/en/knowledge.json", EN_GUIDES, "en")
patch_fr("src/messages/fr/knowledge.json")
