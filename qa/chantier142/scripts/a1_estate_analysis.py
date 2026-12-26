"""A1 analysis — summarize geom JSONs into a comparable table (both sites)."""
import json, os, glob

EVID = os.path.join(os.path.dirname(__file__), "..", "evidence", "A1")

def load(tag, site, route, vp):
    slug = (route.replace('/', '_').strip('_') or 'home')
    p = os.path.join(EVID, f"{tag}-{site}-{slug}-{vp}-geom.json")
    return json.load(open(p)) if os.path.exists(p) else None

def brief(d):
    if not d: return None
    secs = d.get("sections", [])
    h1 = None
    for s in secs:
        for h in s.get("headings", []):
            if h["level"] == "h1":
                h1 = h
                break
        if h1: break
    return {
        "docH": d.get("docH"),
        "nsec": len(secs),
        "secHs": [s["h"] for s in secs],
        "h1": (h1 and f"{h1['fontSize']}/{h1['weight']} w{h1['boxW']} {h1.get('lines')}L"),
        "h2s": [f"{h['fontSize']}/{h['weight']} w{h['boxW']} {h.get('lines')}L"
                 for s in secs for h in s.get("headings", []) if h["level"] == "h2"][:6],
    }

PAIRS = [
    ("solutions hub", ("harch", "/solutions"), ("trident", "/solutions")),
    ("solutions child", ("harch", "/solutions/startups"), ("trident", "/solutions")),
    ("platform hub", ("harch", "/platform"), ("trident", "/products")),
    ("platform child", ("harch", "/platform/agents"), ("trident", "/products")),
    ("how-it-works", ("harch", "/how-it-works"), ("trident", "/how-it-works")),
    ("editorial", ("harch", "/writing"), ("trident", "/blog")),
    ("about", ("harch", "/about"), ("trident", "/about")),
    ("contact/demo", ("harch", "/contact"), ("trident", "/demo")),
]

for name, (hs, hr), (ts, tr) in PAIRS:
    for vp in ["1440x900"]:
        hb, tb = brief(load("estate", hs, hr, vp)), brief(load("estate", ts, tr, vp))
        print(f"## {name} @{vp}")
        print(f"  HARCH  {hr}: docH={hb and hb['docH']} nsec={hb and hb['nsec']} h1={hb and hb['h1']}")
        print(f"         secHs={hb and hb['secHs']}")
        print(f"         h2s={hb and hb['h2s'][:4]}")
        print(f"  TRID   {tr}: docH={tb and tb['docH']} nsec={tb and tb['nsec']} h1={tb and tb['h1']}")
        print(f"         secHs={tb and tb['secHs']}")
        print(f"         h2s={tb and tb['h2s'][:4]}")
