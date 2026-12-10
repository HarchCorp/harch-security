#!/usr/bin/env python3
"""Chantier 91 — remplace _footer (template.py) par la footer-carte A4."""

TP = "/home/z/my-project/harch-security/site/src/harch/template.py"

NEW = '''def _footer(loc, path=""):
    ui = C.UI[loc]; f_ = ui["footer"]; s = STRINGS[loc]
    other = "fr" if loc == "en" else "en"
    # CHANTIER 91 — A4 : le footer devient la CARTE RÉELLE du site (référence
    # Palantir ~71 liens / 4 colonnes). Chaque entrée pointe vers une page
    # construite — l'intégrité est vérifiée par test_build.sh. La barre
    # d'actions mobile (A6, chantier 69) et la signature sha256 du build sont
    # conservées : le site se prouve en continu.
    if loc == "fr":
        m_scan = "Scan TLS gratuit"
        tag = "Sécurité d'entreprise — de bout en bout."
        legal = "HARCH SECURITY 2026 · TOUS DROITS RÉSERVÉS"
        credits = "IMAGES ET VIDÉOS : PHOENIX DUSTSTORM — CC BY 3.0 · IMPERIAL SAND DUNES — DOMAINE PUBLIC · CNC PLASMA — CC0"
        follow = "Suivre"
        c1_h = "Post-quantique"
        c1 = [("Le centre de connaissances", "/pqc"), ("Normes — FIPS 203/204/205", "/pqc/standards"),
              ("Le calendrier de la migration", "/pqc/timeline"), ("Les algorithmes, en détail", "/pqc/algorithms"),
              ("Cryptanalyse par IA", "/pqc/ai"), ("Réglementation et échéances", "/pqc/regulatory"),
              ("Feuille de route de migration", "/pqc/roadmap"), ("Laboratoire TLS pas à pas", "/pqc/tutorial"),
              ("Clouds, comparés", "/pqc/cloud"), ("Questions fréquentes", "/pqc/faq"),
              ("Évaluation PQC — tarifs publiés", "/pqc-assessment"), ("Scan TLS gratuit", "/pqc-scan")]
        c2_h = "Plateforme & produits"
        c2 = [("Le système de transformation", "/platform"),
              ("M1 — Explorateur CBOM", "/platform#m1"), ("M2 — Marcheur de chemins", "/platform#m2"),
              ("M3 — Flux d'approbation", "/platform#m3"), ("M4 — Séquenceur de migration", "/platform#m4"),
              ("M5 — Scanneur TLS en direct", "/pqc-scan"), ("Registre d'empreintes /proof", "/proof")] + [
             (g[1], "/products/" + slug) for slug, g in GROUPS.items()]
        c3_h = "Solutions"
        c3 = [("Toutes les solutions", "/solutions")] + [(x[loc]["title"], "/solutions/" + x["slug"]) for x in SOLUTIONS]
        c4_h = "Secteurs"
        c4 = [("Tous les secteurs", "/industries")] + [(x[loc]["title"], "/industries/" + x["slug"]) for x in INDUSTRIES]
        c5_h = "Services"
        c5 = [("Tous les services", "/services")] + [(x[loc]["title"], "/services/" + x["slug"]) for x in SERVICES] + [
             ("Assistance", "/support"), ("Conformité", "/compliance")]
        c6_h = "Entreprise & savoir"
        c6 = [("À propos", "/about"), ("La méthode d'intervention", "/method"), ("Preuve — /proof", "/proof"),
              ("Tarifs", "/pricing"), ("Partenaires", "/partners"), ("Salle de presse", "/newsroom"),
              ("Carrières", "/careers"), ("Contact", "/contact"), ("Démarrer", "/get-started"),
              ("Glossaire — %d termes" % len(GLOSSARY), "/resources/glossary"), ("Blog", "/blog"),
              ("Ressources", "/resources"), ("Intelligence cryptographique", "/crypto-intelligence")]
    else:
        m_scan = "Free TLS scan"
        tag = "Enterprise security — end to end."
        legal = "HARCH SECURITY 2026 · ALL RIGHTS RESERVED"
        credits = "FOOTAGE & STILLS: PHOENIX DUSTSTORM — CC BY 3.0 · IMPERIAL SAND DUNES — PUBLIC DOMAIN · CNC PLASMA — CC0"
        follow = "Follow"
        c1_h = "Post-quantum"
        c1 = [("The knowledge center", "/pqc"), ("Standards — FIPS 203/204/205", "/pqc/standards"),
              ("The migration timeline", "/pqc/timeline"), ("Inside the algorithms", "/pqc/algorithms"),
              ("AI cryptanalysis", "/pqc/ai"), ("Regulation and deadlines", "/pqc/regulatory"),
              ("Migration roadmap", "/pqc/roadmap"), ("A TLS lab, step by step", "/pqc/tutorial"),
              ("Clouds, compared", "/pqc/cloud"), ("FAQ", "/pqc/faq"),
              ("PQC assessment — published fees", "/pqc-assessment"), ("Free TLS scan", "/pqc-scan")]
        c2_h = "Platform & products"
        c2 = [("The transformation system", "/platform"),
              ("M1 — CBOM Explorer", "/platform#m1"), ("M2 — Dependency Path Walker", "/platform#m2"),
              ("M3 — Governed Approval Flow", "/platform#m3"), ("M4 — Migration Sequencer", "/platform#m4"),
              ("M5 — Live TLS Scanner", "/pqc-scan"), ("Proof registry /proof", "/proof")] + [
             (g[0], "/products/" + slug) for slug, g in GROUPS.items()]
        c3_h = "Solutions"
        c3 = [("All solutions", "/solutions")] + [(x[loc]["title"], "/solutions/" + x["slug"]) for x in SOLUTIONS]
        c4_h = "Industries"
        c4 = [("All industries", "/industries")] + [(x[loc]["title"], "/industries/" + x["slug"]) for x in INDUSTRIES]
        c5_h = "Services"
        c5 = [("All services", "/services")] + [(x[loc]["title"], "/services/" + x["slug"]) for x in SERVICES] + [
             ("Support", "/support"), ("Compliance", "/compliance")]
        c6_h = "Company & learn"
        c6 = [("About", "/about"), ("The engagement method", "/method"), ("Proof — /proof", "/proof"),
              ("Pricing", "/pricing"), ("Partners", "/partners"), ("Newsroom", "/newsroom"),
              ("Careers", "/careers"), ("Contact", "/contact"), ("Get started", "/get-started"),
              ("Glossary — %d terms" % len(GLOSSARY), "/resources/glossary"), ("Blog", "/blog"),
              ("Resources", "/resources"), ("Cryptographic Intelligence", "/crypto-intelligence")]
    def soc(net, label, d):
        return ('<a class="footer-soc" href="https://%s.com/harchsecurity" target="_blank" rel="noopener" aria-label="%s">'
                '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true">%s</svg></a>' % (net, label, d))
    soc_row = ("<p class=\\"footer-h\\">%s</p><div class=\\"footer-social\\">%s%s%s</div>" % (
        esc(follow),
        soc("linkedin", "LinkedIn", '<path d="M4.98 3.5C4.98 4.88 3.87 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.24 8.31h4.52V23H.24zM8.34 8.31h4.33v2h.06c.6-1.14 2.08-2.34 4.28-2.34 4.58 0 5.42 3.01 5.42 6.92V23h-4.51v-7.13c0-1.7-.03-3.88-2.37-3.88-2.37 0-2.73 1.85-2.73 3.76V23H8.34z"/>'),
        soc("x", "X", '<path d="M18.9 1.15h3.68l-8.04 9.19L24 22.85h-7.4l-5.8-7.59-6.64 7.59H.47l8.6-9.83L0 1.15h7.6l5.24 6.93zm-1.29 19.5h2.04L6.49 3.24H4.3z"/>'),
        soc("github", "GitHub", '<path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.11.79-.25.79-.55v-2.15c-3.2.7-3.87-1.36-3.87-1.36-.53-1.33-1.28-1.69-1.28-1.69-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.76 2.7 1.25 3.36.96.1-.75.4-1.25.73-1.54-2.55-.29-5.23-1.28-5.23-5.69 0-1.26.45-2.28 1.19-3.09-.12-.29-.51-1.45.11-3.03 0 0 .97-.31 3.18 1.18a11.06 11.06 0 0 1 5.78 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.58.23 2.74.12 3.03.74.81 1.18 1.83 1.18 3.09 0 4.42-2.69 5.39-5.25 5.68.41.35.78 1.05.78 2.11v3.13c0 .3.2.67.8.55A11.52 11.52 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5z"/>')))
    def col(title, links):
        return '<div class="footer-col"><p class="footer-h">%s</p><ul>%s</ul></div>' % (
            esc(title), "".join('<li><a href="%s">%s</a></li>' % (u(loc, h), esc(t)) for t, h in links))
    # Signature C : l'empreinte du BUNDLE de build — donnée réelle et
    # vérifiable (sha256 du main.css servi), déterministe par construction.
    global SITE_HASH
    try:
        SITE_HASH
    except NameError:
        import hashlib as _hl
        SITE_HASH = _hl.sha256(open(os.path.join(os.path.dirname(__file__), 'assets', 'css', 'main.css'), 'rb').read()).hexdigest()[:16]
    gs = esc(ui['topbar']['get_started'])
    return f"""<footer class="footer footer--map">
 <div class="container">
  <div class="footer-grid">
   <div class="footer-brand">{logo_svg(dark=True)}<p class="footer-brand-name">Harch <span>Security</span></p><p class="footer-tag">{esc(tag)}</p><p class="footer-mail"><a href="mailto:{esc(s['topbar_email'])}">{esc(s['topbar_email'])}</a></p><div class="footer-soc-block">{soc_row}</div></div>
   <div class="footer-cols footer-cols--map">
   {col(c1_h, c1)}
   {col(c2_h, c2)}
   {col(c3_h, c3)}
   {col(c4_h, c4)}
   {col(c5_h, c5)}
   {col(c6_h, c6)}
   </div>
  </div>
  <div class="footer-legal">
   <p>{esc(legal)}</p>
   <div class="footer-legal-links">
    <a href="{u(loc, '/privacy')}">{esc(f_['privacy'])}</a>
    <a href="{u(loc, '/terms')}">{esc(f_['terms'])}</a>
    <a class="lang-switch" href="{u(other, path)}" lang="{other}" hreflang="{other}">{esc(ui['lang_switch'])}</a>
   </div>
  </div>
  <p class="footer-credits">{esc(credits)}</p>
 </div>
 <div class="footer-sig" aria-hidden="true"><span class="footer-sig-h">sha256:{SITE_HASH}</span></div>
</footer>
<div class="mobile-actionbar" data-mobile-actionbar>
 <a class="mobile-actionbar-b mobile-actionbar-primary" href="{u(loc, '/pqc-scan')}"><span>{esc(m_scan)}</span></a>
 <a class="mobile-actionbar-b mobile-actionbar-secondary" href="{u(loc, '/get-started')}"><span>{gs}</span></a>
</div>"""

'''

with open(TP, encoding="utf-8") as fh:
    src = fh.read().split("\n")

i_start = next(i for i, l in enumerate(src) if l.startswith("def _footer(loc, path=\""))
# find end: the line '</div>"""' that closes the mobile-actionbar f-string
i_end = next(i for i in range(i_start, len(src)) if src[i].strip() == '</div>"""')
assert src[i_start + 1].strip().startswith("ui = C.UI[loc]"), "anchor A"
out = src[:i_start] + NEW.split("\n") + src[i_end + 1:]
with open(TP, "w", encoding="utf-8") as fh:
    fh.write("\n".join(out))
print("footer spliced OK — old lines %d-%d replaced, new total %d" % (i_start + 1, i_end + 1, len(out)))
