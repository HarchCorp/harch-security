"""B1 static source inventory of components/mocks/* — the depth grammar in code.

Counts per mock file: arbitrary shadow tokens (shadow-[...]), gradient
classes, z-index classes, transforms, backdrop/filter utilities; collects the
unique shadow values. Compared against the reference's console-window depth
treatment measured live (b1console-trident-home-1440x900.json).
"""
import json, os, re, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
MOCKS = os.path.join(REPO, "components", "mocks")
OUT = os.path.join(os.path.dirname(__file__), "..", "evidence", "B1",
                  "b1mocks-source-inventory.json")

PATTERNS = {
    "shadow_arb": re.compile(r"shadow-\[([^\]]+)\]"),
    "shadow_scale": re.compile(r"\bshadow-(?:sm|md|lg|xl|2xl|inner|none)\b"),
    "gradient": re.compile(r"(?:bg-)?(?:linear|radial)-gradient"),
    "bg_gradient_util": re.compile(r"bg-gradient-to-\w+|bg-\[.*gradient"),
    "z_index": re.compile(r"\bz-(\d+|auto|-\d+)\b"),
    "translate": re.compile(r"\btranslate-[xy]?-[\w.\-]+\b"),
    "scale": re.compile(r"\bscale-[\w.\-]+\b"),
    "rotate": re.compile(r"\brotate-[\w.\-]+\b"),
    "backdrop": re.compile(r"\bbackdrop-[\w\-]+"),
    "filter": re.compile(r"\b(?:blur|brightness|drop-shadow|grayscale)-[\w.\-]+"),
    "border": re.compile(r"\bborder-(?:[a-z0-9\-/]+)?\b"),
    "night_tone": re.compile(r"\b(?:bg-)?night-?\d*\b"),
    "paper_tone": re.compile(r"\b(?:bg-)?paper-?\d*\b"),
}

inventory = {}
for fn in sorted(os.listdir(MOCKS)):
    if not fn.endswith(".tsx"):
        continue
    src = open(os.path.join(MOCKS, fn), encoding="utf-8").read()
    lines = src.count("\n") + 1
    rec = {"lines": lines}
    for name, pat in PATTERNS.items():
        rec[name] = len(pat.findall(src))
    shadows = sorted(set(PATTERNS["shadow_arb"].findall(src)))
    rec["shadow_values"] = shadows
    inventory[fn] = rec

# whole-library totals
totals = {k: sum(r[k] for r in inventory.values())
          for k in ["shadow_arb", "shadow_scale", "gradient", "bg_gradient_util",
                    "z_index", "translate", "scale", "rotate", "backdrop",
                    "filter", "night_tone", "paper_tone"]}
all_shadow_vals = sorted({v for r in inventory.values() for v in r["shadow_values"]})

json.dump({"perFile": inventory, "totals": totals,
           "shadowValues": all_shadow_vals},
          open(OUT, "w"), indent=1)
print("totals:", json.dumps(totals))
print(f"{len(inventory)} mock files; {len(all_shadow_vals)} distinct arbitrary shadow values:")
for v in all_shadow_vals:
    print("  ", v)
