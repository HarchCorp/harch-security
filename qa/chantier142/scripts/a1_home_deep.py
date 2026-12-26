"""A1 homepage deep audit — both sites, 3 desktop viewports, section shots @1440."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from a1_common import run, DESKTOP_VIEWPORTS

if __name__ == "__main__":
    for site in ["trident", "harch"]:
        run(site, ["/"], DESKTOP_VIEWPORTS, tag="home",
            section_shots=True, extra_shots=True, fullpage=True)
    print("home deep done")
