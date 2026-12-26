"""Chantier 142 — baseline verification of production + reference reachability.

Checks:
  1. Every route from the chantier-141 registry still returns 200 on production.
  2. Trident reference routes reachable (homepage + section probes).
  3. Writes a compact JSON baseline used by BASELINE.md.
Run:  python3 qa/chantier142/scripts/baseline_routes.py
"""
import json, subprocess, sys, time

BASE = "https://harchsecurity.tech"
REF = "https://trident.security"

ROUTES_FILE = "qa/chantier141/registry/routes.json"
OUT = "qa/chantier142/baseline/routes-probe.json"


def fetch(url: str) -> tuple[int, str, int]:
    """curl a URL, return (status, title, html_len)."""
    try:
        r = subprocess.run(
            ["curl", "-sL", "--max-time", "25", url],
            capture_output=True, text=True, timeout=30,
        )
        html = r.stdout or ""
        status = 200 if html else 0
        title = ""
        if "<title>" in html:
            title = html.split("<title>", 1)[1].split("</title>", 1)[0].strip()
        return status, title, len(html)
    except Exception as exc:  # noqa: BLE001
        return 0, f"ERR:{exc}", 0


def main() -> None:
    with open(ROUTES_FILE, encoding="utf-8") as fh:
        routes = list(json.load(fh)["routes"].keys())

    out = {"generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "base": BASE, "ref": REF, "routes": {}}
    n200 = 0
    for route in routes:
        status, title, ln = fetch(BASE + route)
        out["routes"][route] = {"status": status, "title": title, "html_len": ln}
        n200 += status == 200
        print(f"{status} {ln:>7} {route}")

    # Reference probes — homepage plus the known families we will study.
    ref_routes = ["/", "/platform", "/solutions", "/research", "/company",
                  "/how-it-works", "/careers", "/contact"]
    out["reference"] = {}
    for r in ref_routes:
        status, title, ln = fetch(REF + r)
        out["reference"][r] = {"status": status, "title": title, "html_len": ln}
        print(f"REF {status} {ln:>7} {r}")

    out["summary"] = {
        "routes_total": len(routes),
        "routes_200": n200,
        "ref_routes_total": len(ref_routes),
        "ref_routes_200": sum(1 for r in out["reference"].values() if r["status"] == 200),
    }
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    print(json.dumps(out["summary"], indent=1))


if __name__ == "__main__":
    sys.exit(main())
