# -*- coding: utf-8 -*-
"""build_91a.py — Chantier 91A : assemble les 3 prototypes dans dist/.

Usage : python3 build_91a.py [a|b|c|all]
Les trois prototypes partagent dist/assets/ (fontes auto-hébergées + css + js).
Chaque prototype est autoporteur : a/ = Corporate (LEDGER), b/ = Product
(INSTRUMENT), c/ = Knowledge (ATHENAEUM) — EN/FR, liens relatifs, zéro CDN.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "dist")

ROOT_EN = """<!DOCTYPE html>
<html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="refresh" content="0; url=%s"><title>Harch Security — 91A</title></head>
<body><p style="font-family:system-ui;padding:2rem">Redirecting… <a href="%s">continue</a></p></body></html>"""


def index_page():
    """Le portique du dépôt de prototypes : trois directions, une décision."""
    return """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Chantier 91A — The three prototypes</title>
<style>
body{margin:0;font:400 15px/1.55 system-ui;background:#0f0f0f;color:#ece9e2;padding:0 0 4rem}
a{color:inherit;text-decoration:none}
.w{max-width:64rem;margin:0 auto;padding:0 1.4rem}
h1{font-size:34px;font-weight:400;margin:0 0 .6rem}
p.lead{color:#9c988e;max-width:56ch}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:#2b2b28;border:1px solid #2b2b28;margin-top:2.4rem}
.p{background:#141412;padding:1.6rem;min-height:16rem;display:flex;flex-direction:column;gap:.7rem}
.p:hover{background:#191916}
.k{font-family:ui-monospace,monospace;font-size:10px;letter-spacing:.18em;text-transform:uppercase;color:#8b877d}
.t{font-size:21px;line-height:1.2}
.d{font-size:13.5px;color:#9c988e;flex:1}
.go{font-family:ui-monospace,monospace;font-size:11px;letter-spacing:.08em;border:1px solid #4a4840;padding:.5rem .8rem;display:inline-flex;gap:.4rem;width:fit-content}
.p:hover .go{border-color:#ece9e2}
.sw{display:flex;gap:.4rem;margin-top:.4rem}
.sw i{width:14px;height:14px;display:inline-block;border:1px solid #0006}
code{font-family:ui-monospace,monospace;font-size:12px;color:#c9c6bf}
@media(max-width:860px){.grid{grid-template-columns:1fr}}
</style></head><body><div class="w">
<p class="k">Chantier 91A · prototypes · noindex</p>
<h1>Three prototypes, one decision</h1>
<p class="lead">Each prototype below is fully navigable, EN/FR, built on the real repo content and the sha256-pinned
laboratory artifacts. Each carries a genuinely distinct art direction. Open each, navigate it — then read the
decision gate.</p>
<div class="grid">
<a class="p" href="a/en/"><span class="k">Prototype A · Corporate</span><span class="t">LEDGER</span>
<span class="d">The technical journal — ivory paper, ink, one oxide accent, hairline indexes, numbered acts.
For the corporate face: home, platform, solutions, industries, services.</span>
<span class="sw"><i style="background:#F6F2E9"></i><i style="background:#1C1913"></i><i style="background:#963A1E"></i></span>
<span class="go">a/en/ →</span></a>
<a class="p" href="b/en/"><span class="k">Prototype B · Product</span><span class="t">INSTRUMENT</span>
<span class="d">The instrument room — deep night, cream ink, brass module markers, telemetry readouts.
M1 CBOM Explorer through M5 Live TLS Scanner, on the real pinned artifacts.</span>
<span class="sw"><i style="background:#0B0E15"></i><i style="background:#EAE5D7"></i><i style="background:#C29A55"></i></span>
<span class="go">b/en/ →</span></a>
<a class="p" href="c/en/"><span class="k">Prototype C · Knowledge</span><span class="t">ATHENAEUM</span>
<span class="d">The reading room — bottle green, parchment, gilt markers, three-pane docs, stamped figures.
/learn hub, standards, timeline, glossary, search, architecture.</span>
<span class="sw"><i style="background:#0F251C"></i><i style="background:#F0EAD8"></i><i style="background:#C4A25C"></i></span>
<span class="go">c/en/ →</span></a>
</div>
<p class="lead" style="margin-top:2rem">Serve locally: <code>python3 -m http.server</code> in <code>dist/</code>, or open
<code>a/en/index.html</code> directly. Nothing is deployed to production — the decision gate comes first.</p>
</div></body></html>"""


def copy_assets():
    src = os.path.join(HERE, "assets")
    dst = os.path.join(DIST, "assets")
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def emit(pages, sub):
    for path, html in pages.items():
        full = os.path.join(DIST, sub, path + (".html" if not path.endswith("index") else ".html"))
        full = os.path.join(DIST, sub, path + ".html")
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(html)


def root_redirects():
    for sub in ("a", "b", "c"):
        for loc in ("en", "fr"):
            d = os.path.join(DIST, sub, loc)
            os.makedirs(d, exist_ok=True)
            if not os.path.exists(os.path.join(d, "index.html")):
                with open(os.path.join(DIST, sub, loc, "index.html"), "w") as f:
                    f.write("<!-- built by build_91a.py -->")
        rd = os.path.join(DIST, sub, "index.html")
        with open(rd, "w", encoding="utf-8") as f:
            f.write(ROOT_EN % ("en", "en/", "en/"))


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if not os.path.isdir(DIST):
        os.makedirs(DIST)
    if what in ("all", "a"):
        import pages_a
        emit(pages_a.build(), "a")
        print("A (ledger): %d pages" % len(pages_a.build()))
    if what in ("all", "b"):
        import pages_b
        emit(pages_b.build(), "b")
        print("B (instrument): %d pages" % len(pages_b.build()))
    if what in ("all", "c"):
        import pages_c
        emit(pages_c.build(), "c")
        print("C (athenaeum): %d pages" % len(pages_c.build()))
    copy_assets()
    root_redirects()
    with open(os.path.join(DIST, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_page())
    print("dist/ assembled.")


if __name__ == "__main__":
    main()
