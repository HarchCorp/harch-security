#!/usr/bin/env python3
"""Wave-1 visual QA sweep: full-page screenshots at 4 viewports for all EN
pages, FR pages at desktop + FR home at all viewports, plus objective layout
metrics (horizontal overflow, h1 count, page height) per page/viewport."""
import json, subprocess, sys, time, os

BASE = "http://localhost:3000"
OUT = "/home/z/my-project/download/qa-screens"
os.makedirs(OUT, exist_ok=True)

EN_PAGES = [
    ("home", ""),
    ("about", "/about"),
    ("contact", "/contact"),
    ("capabilities", "/capabilities"),
    ("capabilities-security-assessments", "/capabilities/security-assessments"),
    ("capabilities-vulnerability-management", "/capabilities/vulnerability-management"),
    ("industries", "/industries"),
    ("audiences", "/audiences"),
    ("platform", "/platform"),
    ("platform-architecture", "/platform/architecture"),
    ("platform-ai-workforce", "/platform/ai-workforce"),
    ("platform-task-lifecycle", "/platform/task-lifecycle"),
    ("platform-model-gateway", "/platform/model-gateway"),
    ("platform-evidence-engine", "/platform/evidence-engine"),
    ("platform-validation", "/platform/validation"),
    ("platform-reporting", "/platform/reporting"),
    ("platform-security-architecture", "/platform/security-architecture"),
    ("trust", "/trust"),
    ("trust-methodology", "/trust/methodology"),
    ("trust-authorization", "/trust/authorization"),
    ("trust-human-oversight", "/trust/human-oversight"),
    ("trust-governance", "/trust/governance"),
    ("trust-data-protection", "/trust/data-protection"),
    ("insights", "/insights"),
    ("insights-concepts", "/insights/concepts"),
    ("legal-privacy", "/legal/privacy"),
    ("legal-terms", "/legal/terms"),
    ("legal-cookies", "/legal/cookies"),
]

FR_PAGES = [
    ("home", ""),
    ("about", "/a-propos"),
    ("contact", "/contact"),
    ("capabilities", "/capacites"),
    ("capabilities-security-assessments", "/capacites/evaluations-de-securite"),
    ("capabilities-vulnerability-management", "/capacites/gestion-des-vulnerabilites"),
    ("industries", "/secteurs"),
    ("audiences", "/profils"),
    ("platform", "/plateforme"),
    ("platform-architecture", "/plateforme/architecture"),
    ("platform-ai-workforce", "/plateforme/effectif-ia"),
    ("platform-task-lifecycle", "/plateforme/cycle-de-vie-taches"),
    ("platform-model-gateway", "/plateforme/passerelle-modeles"),
    ("platform-evidence-engine", "/plateforme/moteur-de-preuves"),
    ("platform-validation", "/plateforme/validation"),
    ("platform-reporting", "/plateforme/rapports"),
    ("platform-security-architecture", "/plateforme/architecture-securite"),
    ("trust", "/confiance"),
    ("trust-methodology", "/confiance/methodologie"),
    ("trust-authorization", "/confiance/autorisation"),
    ("trust-human-oversight", "/confiance/supervision-humaine"),
    ("trust-governance", "/confiance/gouvernance"),
    ("trust-data-protection", "/confiance/protection-donnees"),
    ("insights", "/connaissances"),
    ("insights-concepts", "/connaissances/concepts"),
    ("legal-privacy", "/legal/confidentialite"),
    ("legal-terms", "/legal/conditions-utilisation"),
    ("legal-cookies", "/legal/cookies"),
]

VIEWPORTS = [("1920", "1080"), ("1440", "900"), ("1024", "768"), ("390", "844")]

def ab(*args, timeout=90):
    return subprocess.run(["agent-browser", *args], capture_output=True, text=True, timeout=timeout)

def shoot(locale, name, path, w, h, metrics):
    ab("set", "viewport", w, h)
    ab("open", f"{BASE}/{locale}{path}" if path else f"{BASE}/{locale}")
    ab("wait", "--load", "networkidle", "--timeout", "20000")
    # force reveal animations to their final state for full-page capture
    ab("eval", "document.querySelectorAll('.reveal').forEach(el=>el.classList.add('is-visible')); document.getAnimations().forEach(a=>a.finish && a.finish()); 'ok'")
    time.sleep(0.3)
    shot = os.path.join(OUT, locale, f"{w}", f"{name}.png")
    os.makedirs(os.path.dirname(shot), exist_ok=True)
    ab("screenshot", "--full", shot)
    m = ab("eval", "JSON.stringify({sw: document.documentElement.scrollWidth, iw: window.innerWidth, h1: document.querySelectorAll('h1').length, h2: document.querySelectorAll('h2').length, imgs: document.images.length, noAlt: Array.from(document.images).filter(i=>!i.alt).length, ph: document.body.scrollHeight})")
    try:
        metrics[f"{locale}/{name}@{w}"] = json.loads(m.stdout.strip().splitlines()[-1])
    except Exception:
        metrics[f"{locale}/{name}@{w}"] = {"raw": m.stdout[:200], "err": m.stderr[:200]}

def main():
    metrics = {}
    # EN: full matrix
    for name, path in EN_PAGES:
        for w, h in VIEWPORTS:
            shoot("en", name, path, w, h, metrics)
            print(f"en {name} @{w} done", flush=True)
    # FR: home at all viewports, others at 1920 + 390 (overflow parity check)
    for name, path in FR_PAGES:
        for w, h in (VIEWPORTS if name == "home" else [("1920", "1080"), ("390", "844")]):
            shoot("fr", name, path, w, h, metrics)
            print(f"fr {name} @{w} done", flush=True)
    with open(os.path.join(OUT, "metrics.json"), "w") as f:
        json.dump(metrics, f, indent=1)
    # summarize defects
    overflows = {k: v for k, v in metrics.items() if isinstance(v, dict) and v.get("sw", 0) > (v.get("iw", 0) + 1)}
    h1s = {k: v.get("h1") for k, v in metrics.items() if isinstance(v, dict)}
    bad_h1 = {k: n for k, n in h1s.items() if n != 1}
    noalt = {k: v for k, v in metrics.items() if isinstance(v, dict) and v.get("noAlt", 0) > 0}
    print("\n=== HORIZONTAL OVERFLOW ===", overflows or "none")
    print("=== H1 COUNT != 1 ===", bad_h1 or "none")
    print("=== IMAGES WITHOUT ALT ===", noalt or "none")

if __name__ == "__main__":
    main()
