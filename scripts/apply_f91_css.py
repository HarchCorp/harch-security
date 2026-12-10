# -*- coding: utf-8 -*-
"""Chantier 91 — injection de la couche CSS f91 dans main.css.

La couche est définie dans scripts/f91_css.py (F91_CSS) et appending
à la fin de site/src/harch/assets/css/main.css avec un marqueur de
section idempotent : si le marqueur existe déjà, le bloc précédent est
remplacé (re-exécution sûre, jamais de duplication).
"""
import re
import sys

sys.path.insert(0, "/home/z/my-project/scripts")
from f91_css import F91_CSS

MAIN = "/home/z/my-project/harch-security/site/src/harch/assets/css/main.css"
MARK_START = "/* ==[f91]== CHANTIER 91 — couche f91 « The Chain »"
MARK_END = "==[/f91]== */"

block = (
    "\n\n"
    + MARK_START + "\n"
    + F91_CSS.strip()
    + "\n" + MARK_END + "\n"
)

src = open(MAIN, encoding="utf-8").read()
pattern = re.compile(
    re.escape(MARK_START) + r".*?" + re.escape(MARK_END) + r"\n?",
    re.DOTALL,
)
if pattern.search(src):
    src = pattern.sub(block.strip() + "\n", src)
    action = "replaced"
elif "f91" in src:
    # marqueur absent mais traces f91 -> on refuse en aveugle
    sys.exit("f91 présent sans marqueur — inspection manuelle requise")
else:
    src = src.rstrip("\n") + "\n" + block
    action = "appended"

open(MAIN, "w", encoding="utf-8").write(src)
print(action, "- main.css ->", len(src), "octets")
