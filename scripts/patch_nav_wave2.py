#!/usr/bin/env python3
"""Wave-2 navigation integration: menus point to real pages, resources family added."""
import json

EN = {
    "families": {"company": "Company", "resources": "Resources"},
    "engagement_item": {"label": "The engagement lifecycle", "href": "/capabilities/engagement-lifecycle", "status": "in-development"},
    "guides_item": {"label": "Practical guides", "href": "/insights/guides", "status": "in-development"},
    "disciplines_group": "Disciplines",
    "resources_menu": {
        "groups": [
            {"label": "For builders", "items": [
                {"label": "Platform documentation", "href": "/resources/documentation", "status": "implemented"},
                {"label": "Knowledge library", "href": "/insights", "status": "implemented"},
                {"label": "Glossary A–Z", "href": "/insights/glossary", "status": "implemented"},
                {"label": "Practical guides", "href": "/insights/guides", "status": "in-development"},
            ]},
        ],
        "promo": {
            "title": "Documented from the implementation",
            "line": "Platform concepts and the real operator API surface, documented as built.",
            "cta": "Read the documentation",
            "href": "/resources/documentation",
        },
    },
    "footer_site_add": {"label": "Resources", "href": "/resources"},
    "footer_direction_add": [
        {"label": "Glossary", "href": "/insights/glossary"},
        {"label": "Documentation", "href": "/resources/documentation"},
    ],
}

FR = {
    "families": {"company": "Entreprise", "resources": "Ressources"},
    "engagement_item": {"label": "Le cycle de vie des engagements", "href": "/capabilities/engagement-lifecycle", "status": "in-development"},
    "guides_item": {"label": "Guides pratiques", "href": "/insights/guides", "status": "in-development"},
    "disciplines_group": "Disciplines",
    "resources_menu": {
        "groups": [
            {"label": "Pour les bâtisseurs", "items": [
                {"label": "Documentation de la plateforme", "href": "/resources/documentation", "status": "implemented"},
                {"label": "Bibliothèque de connaissances", "href": "/insights", "status": "implemented"},
                {"label": "Glossaire A–Z", "href": "/insights/glossary", "status": "implemented"},
                {"label": "Guides pratiques", "href": "/insights/guides", "status": "in-development"},
            ]},
        ],
        "promo": {
            "title": "Documentée depuis l'implémentation",
            "line": "Les concepts de la plateforme et la surface API opérateur réelle, documentées telles que construites.",
            "cta": "Lire la documentation",
            "href": "/resources/documentation",
        },
    },
    "footer_site_add": {"label": "Ressources", "href": "/resources"},
    "footer_direction_add": [
        {"label": "Glossaire", "href": "/insights/glossary"},
        {"label": "Documentation", "href": "/resources/documentation"},
    ],
}

HREF_REMAP = {
    "/capabilities#application-security": "/capabilities/application-security",
    "/capabilities#infrastructure-cloud": "/capabilities/infrastructure-cloud-security",
    "/capabilities#ai-security-posture": "/capabilities/ai-security-posture",
    "/industries#financial-services": "/industries/financial-services",
    "/industries#saas-technology": "/industries/saas-technology",
    "/industries#industrial-ot": "/industries/industrial-ot",
    "/industries#healthcare": "/industries/healthcare",
    "/industries#insurance": "/industries/insurance",
    "/audiences#business-leaders": "/audiences/business-leaders",
    "/audiences#security-professionals": "/audiences/security-professionals",
    "/audiences#developers-engineering": "/audiences/developers-engineering",
    "/audiences#it-directors": "/audiences/it-directors",
    "/insights#glossary": "/insights/glossary",
}


def group_containing(menu, needle):
    for g in menu["groups"]:
        if any(needle in (item.get("href") or "") for item in g["items"]):
            return g
    return None


def walk_remap(node):
    if isinstance(node, dict):
        href = node.get("href")
        if isinstance(href, str) and href in HREF_REMAP:
            node["href"] = HREF_REMAP[href]
            if node["href"] == "/insights/glossary":
                node["status"] = "implemented"
        for v in node.values():
            walk_remap(v)
    elif isinstance(node, list):
        for v in node:
            walk_remap(v)


def patch(path, L):
    d = json.load(open(path, encoding="utf-8"))
    header = d["header"]

    # families additions
    header["families"].update(L["families"])

    # locate groups by content BEFORE remap
    caps = header["menus"]["capabilities"]
    service_group = group_containing(caps, "/capabilities/security-assessments")
    disciplines_group = group_containing(caps, "#application-security") or group_containing(caps, "application-security")

    # remap all hrefs (in place)
    walk_remap(header)

    # capabilities: rename disciplines group, add engagement item to service group
    if disciplines_group is not None:
        disciplines_group["label"] = L["disciplines_group"]
    if service_group is not None and not any(
        i["href"] == "/capabilities/engagement-lifecycle" for i in service_group["items"]
    ):
        service_group["items"].append(L["engagement_item"])

    # insights: add guides item to the library group
    ins = header["menus"]["insights"]
    library_group = group_containing(ins, "/insights")
    if library_group is not None and not any(
        i["href"] == "/insights/guides" for i in library_group["items"]
    ):
        library_group["items"].append(L["guides_item"])

    # resources menu
    header["menus"]["resources"] = L["resources_menu"]

    # footer: content-based group detection
    footer = d["footer"]
    for grp in footer["groups"]:
        hrefs = [l["href"] for l in grp["links"]]
        if "/" in hrefs and "/resources" not in hrefs:
            grp["links"].append(L["footer_site_add"])
        if "/industries" in hrefs:
            for add in L["footer_direction_add"]:
                if add["href"] not in hrefs:
                    grp["links"].append(add)

    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"patched {path}")


patch("src/messages/en/common.json", EN)
patch("src/messages/fr/common.json", FR)

# validate
for p in ("src/messages/en/common.json", "src/messages/fr/common.json"):
    json.load(open(p, encoding="utf-8"))
    d = json.load(open(p, encoding="utf-8"))
    fam = d["header"]["families"]
    print(p, "| families:", list(fam.keys()), "| menus:", list(d["header"]["menus"].keys()))
print("VALID")
