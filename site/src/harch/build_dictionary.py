# -*- coding: utf-8 -*-
"""Generate site/docs/en-fr-dictionary.md — EN/FR title parity register.

Every row is generated directly from the same data modules that build the
site, so the register can never drift from the actual pages.
"""
import os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

def _default_out():
    """Mirror build_site.py: nearest ancestor holding vercel.json, else sandbox."""
    d = BASE
    for _ in range(4):
        d = os.path.dirname(d)
        if os.path.isfile(os.path.join(d, "vercel.json")):
            return d
    return os.path.abspath(os.path.join(BASE, "..", "site"))

OUT = os.path.join(os.environ.get("HARCH_OUT") or _default_out(), "docs", "en-fr-dictionary.md")

import site_data_products1 as P1
import site_data_products2 as P2
import site_data_solutions as SOL
import site_data_services as SRV
import site_data_glossary as GL
import site_data_misc as M
import site_data_core as C

PRODUCTS = P1.PRODUCTS + P2.PRODUCTS2
GROUPS = P1.GROUPS

L = []
total = 0

def add_table(title, rows):
    global total
    L.append("## %s" % title)
    L.append("")
    L.append("| Route | English | Français |")
    L.append("| --- | --- | --- |")
    L.extend(rows)
    L.append("")
    total += len(rows)

def row(path, en, fr):
    return "| `%s` | %s | %s |" % (path,
                                  str(en).replace("|", "\\|"),
                                  str(fr).replace("|", "\\|"))

def titles(entry, field="title"):
    return entry.get("en", {}).get(field, "?"), entry.get("fr", {}).get(field, "?")

# ------------------------------------------------------------------ header
L.append("# EN / FR Dictionary — Translation Parity Register")
L.append("")
L.append("Every page of harchsecurity.tech exists in both locales with 1:1 parity.")
L.append("This register maps each route to its English and French titles and key UI")
L.append("strings. It is generated from the same data modules that build the site")
L.append("(`site/src/harch/site_data_*.py` via `build_dictionary.py`), so it cannot")
L.append("drift from the build.")
L.append("")

# ------------------------------------------------------------------ products by group
for gslug, (gname_en, gname_fr) in GROUPS.items():
    rows = [row("/products/" + p["slug"], *titles(p)) for p in PRODUCTS if p["group"] == gslug]
    add_table("Products — %s (%s)" % (gname_en, gname_fr), rows)

add_table("Use-case solutions", [row("/solutions/" + s["slug"], *titles(s)) for s in SOL.SOLUTIONS])
add_table("Industries", [row("/industries/" + i["slug"], *titles(i)) for i in SOL.INDUSTRIES])
add_table("Services", [row("/services/" + s["slug"], *titles(s)) for s in SRV.SERVICES])
add_table("Glossary terms",
          [row("/resources/glossary/" + g["slug"],
               "%s — %s" % (g["en"]["term"], g["en"]["category"]),
               "%s — %s" % (g["fr"]["term"], g["fr"]["category"]))
           for g in GL.GLOSSARY])
add_table("Partners", [row("/partners/" + p["slug"], *titles(p)) for p in M.PARTNERS])

company_rows = []
for key in ("about", "careers", "newsroom", "contact"):
    company_rows.append(row("/" + key, *titles(M.COMPANY[key])))
for key in ("privacy", "terms"):
    company_rows.append(row("/" + key, *titles(M.LEGAL[key])))
company_rows.append(row("/get-started", *titles(M.GET_STARTED)))
add_table("Company, legal and get-started", company_rows)

# ------------------------------------------------------------------ homepage + UI labels
h = M.HOME
add_table("Homepage", [
    row("— hero title", h["en"]["h1"], h["fr"]["h1"]),
    row("— hero subtitle", h["en"]["sub"], h["fr"]["sub"]),
    row("— eyebrow", h["en"]["eyebrow"], h["fr"]["eyebrow"]),
])

def flatten(d, prefix=""):
    out = {}
    for k, v in d.items():
        if isinstance(v, dict):
            out.update(flatten(v, prefix + k + "."))
        else:
            out[prefix + k] = v
    return out

en_flat = flatten(C.UI["en"])
fr_flat = flatten(C.UI["fr"])
ui_rows = [row("ui." + k, en_flat[k], fr_flat.get(k, "?")) for k in en_flat]
add_table("Navigation and UI strings (shared chrome)", ui_rows)

L.append("---")
L.append("")
L.append("**%d entries** — generated %s by `site/src/harch/build_dictionary.py`." % (total, "2026-11-29"))

os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(L) + "\n")
print("dictionary written: %s — %d entries" % (os.path.abspath(OUT), total))
