"""A1 estate sweep — interior routes of both sites.

1440x900 full sweep (primary desktop audit viewport); 1280x800 + 1920x1280
spot-check on family representatives. Evidence: top/mid/fullpage PNG + geom JSON.
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from a1_common import run, DESKTOP_VIEWPORTS

HARCH = ["/solutions", "/solutions/startups", "/solutions/enterprise",
         "/platform", "/platform/agents", "/platform/black-box",
         "/how-it-works", "/writing", "/guides", "/about", "/contact",
         "/report", "/security", "/status"]
TRIDENT = ["/products", "/solutions", "/how-it-works", "/blog",
           "/resources", "/about", "/enterprise", "/attack", "/demo",
           "/integrations", "/compare"]

SPOT_VPS = [("1280x800", 1280, 800), ("1920x1280", 1920, 1280)]

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "harch"):
        run("harch", HARCH, [("1440x900", 1440, 900)], tag="estate", fullpage=True)
        run("harch", ["/solutions", "/platform", "/how-it-works", "/writing", "/about"],
            SPOT_VPS, tag="estate", fullpage=False)
    if which in ("all", "trident"):
        run("trident", TRIDENT, [("1440x900", 1440, 900)], tag="estate", fullpage=True)
        run("trident", ["/products", "/how-it-works", "/about", "/solutions"],
            SPOT_VPS, tag="estate", fullpage=False)
    print("estate done")
