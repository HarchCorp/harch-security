#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chantier 108 — évaluation globale, AXE INTERACTIONS (batterie cliquable).

Chaque système interactif du site est exercé sur sa page hôte (EN + sondes FR
+ mobile) : chrome global (thème, advisory, nav, recherche, to-top), home
(carrousel, rotor, pause, viz, widget, reveal, index /0.x), plateforme (m1-m4),
contact (formulaire multi-étapes avec /api/lead mocké), pricing (estimateur),
glossaire (lettres/chatés/recherche), blog, resources, solutions (filtre +
assistant), services (jr), industries (sec-chips), produits (xp, v26-sort),
proof (copie). Assertions sur l'état DOM observable ; échec enregistré, jamais
fatal. Sortie : qa/chantier108/interactions.json.
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "http://127.0.0.1:8088"
OUT = os.path.join(ROOT, "qa", "chantier108", "interactions.json")
DESKTOP = {"width": 1600, "height": 900}
MOBILE = {"width": 390, "height": 844}

results = []


def rec(system, page, name, ok, detail=""):
    results.append({"system": system, "page": page, "name": name,
                    "ok": bool(ok), "detail": str(detail)[:300]})
    print("  %s %s[%s] %s — %s" % ("OK " if ok else "ÉCH", system, page, name, detail if not ok else ""))


def ctxnew(browser, vp=DESKTOP, mobile=False):
    ctx = browser.new_context(viewport=vp, is_mobile=mobile, has_touch=mobile)
    pg = ctx.new_page()
    errs = []
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg._errs = errs
    return ctx, pg


def J(pg, expr):
    return pg.evaluate("(() => %s)()" % expr)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()

        # ============ CHROME GLOBAL — page ordinaire ============
        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/support", wait_until="load")

        r = J(pg, "document.documentElement.getAttribute('data-theme') || 'light'")
        pg.click("[data-theme-toggle]")
        r2 = J(pg, "document.documentElement.getAttribute('data-theme') || 'light'")
        rec("theme", "/en/support", "bascule sombre", r2 != r and r2 == "dark", "%s → %s" % (r, r2))
        pg.click("[data-theme-toggle]")
        r3 = J(pg, "document.documentElement.getAttribute('data-theme') || 'light'")
        rec("theme", "/en/support", "retour clair", r3 == r, "%s" % r3)
        # persistance
        pg.click("[data-theme-toggle]")
        pg.reload(wait_until="load")
        r4 = J(pg, "document.documentElement.getAttribute('data-theme') || 'light'")
        rec("theme", "/en/support", "persistance rechargement", r4 == "dark", r4)
        pg.click("[data-theme-toggle]")

        # advisory
        adv = J(pg, "(document.querySelector('[data-advisory]')||{}).outerHTML ? 1 : 0")
        if adv:
            pg.click("[data-advisory-close]")
            pg.wait_for_timeout(200)
            hid = J(pg, "(document.querySelector('[data-advisory]')||{hidden:true}).hidden === true || "
                        "(document.querySelector('[data-advisory]')||{}).offsetParent === null")
            rec("advisory", "/en/support", "fermeture", hid, hid)
            pg.reload(wait_until="load")
            hid2 = J(pg, "(document.querySelector('[data-advisory]')||{hidden:true}).hidden === true || "
                         "(document.querySelector('[data-advisory]')||{}).offsetParent === null")
            rec("advisory", "/en/support", "reste fermée après rechargement", hid2, hid2)

        # nav overlay
        pg.click("[data-open-nav]")
        pg.wait_for_timeout(350)
        st = J(pg, "(function(){const o=document.getElementById('navov'); const b=document.querySelector('[data-open-nav]');"
                   "return {open: o && o.classList.contains('is-open'), hidden: o && o.getAttribute('aria-hidden'),"
                   "exp: b && b.getAttribute('aria-expanded')};})()")
        rec("nav", "/en/support", "ouverture overlay", st.get("open") and st.get("hidden") == "false" and st.get("exp") == "true", st)
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(250)
        st2 = J(pg, "(function(){const o=document.getElementById('navov');"
                    "return {open: o && o.classList.contains('is-open'), hidden: o && o.getAttribute('aria-hidden')};})()")
        rec("nav", "/en/support", "Échap referme", not st2.get("open") and st2.get("hidden") == "true", st2)
        # lien de l'overlay → navigation
        pg.click("[data-open-nav]")
        pg.wait_for_timeout(350)
        link = J(pg, "(document.querySelector('#navov a[href]')||{}).getAttribute ? "
                     "document.querySelector('#navov a[href]').getAttribute('href') : ''")
        if link:
            with pg.expect_navigation():
                pg.click("#navov a[href]")
            rec("nav", "/en/support", "lien navigue", pg.url.endswith(link), "%s → %s" % (link, pg.url))
            pg.goto(BASE + "/en/support", wait_until="load")

        # recherche
        pg.click("[data-search-open]")
        focus_state = []
        for _ in range(20):
            pg.wait_for_timeout(100)
            f = J(pg, "(function(){const i=document.querySelector('[data-search-input]');"
                      "return {hidden: (document.querySelector('[data-search]')||{hidden:true}).hidden,"
                      "focused: document.activeElement === i,"
                      "ae: document.activeElement ? document.activeElement.tagName + '.' + (document.activeElement.className||'').split(' ')[0] : ''};})()")
            focus_state.append(f)
            if f.get("focused"):
                break
        rec("search", "/en/support", "ouverture + focus (≤2 s)", f.get("focused"), focus_state[-1])
        try:
            pg.fill("[data-search-input]", "quantum")
        except Exception as e:
            rec("search", "/en/support", "champ de recherche invisible (fill impossible)", False,
                "panel display:none — CSS .is-open jamais posé par le JS : " + str(e)[:90])
        try:
            nres = J(pg, "document.querySelectorAll('[data-search-results] li').length")
            rec("search", "/en/support", "résultats pour « quantum »", nres and nres > 0, nres)
            pg.focus("[data-search-input]")
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(250)
            rec("search", "/en/support", "Échap referme",
                J(pg, "(document.querySelector('[data-search]')||{hidden:true}).hidden === true"))
        except Exception as e:
            rec("search", "/en/support", "séquence Échap", False, str(e)[:90])

        # to-top
        pg.evaluate("window.scrollTo(0, 2400)")
        pg.wait_for_timeout(300)
        vis = J(pg, "(document.querySelector('[data-to-top]')||{hidden:true}).hidden === false")
        rec("to-top", "/en/support", "apparaît au scroll", vis, vis)
        pg.click("[data-to-top]")
        pg.wait_for_timeout(1000)
        rec("to-top", "/en/support", "remonte en haut", J(pg, "window.scrollY") < 60, J(pg, "window.scrollY"))
        ctx.close()

        # ============ HOME ============
        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/", wait_until="load")
        pg.wait_for_timeout(900)

        # rotor — AVANT toute interaction (le cycle est borné à la visibilité du hero,
        # IO 0.4 : cliquer les flèches plus bas fait sortir le h1 du seuil)
        t0 = J(pg, "(document.querySelector('.hl-txt')||{}).textContent")
        pg.wait_for_timeout(9000)
        t1 = J(pg, "(document.querySelector('.hl-txt')||{}).textContent")
        rec("rotor", "/en", "le mot cycle (hero visible)", t0 != t1, "%r → %r" % (t0, t1))
        # carrousel
        sl0 = J(pg, "document.querySelector('.sig-track').scrollLeft")
        pg.click("[data-sig-next]")
        pg.wait_for_timeout(900)
        sl1 = J(pg, "document.querySelector('.sig-track').scrollLeft")
        rec("carrousel", "/en", "flèche suivante avance", sl1 > sl0 + 50, "%s → %s" % (sl0, sl1))
        pg.click("[data-sig-prev]")
        pg.wait_for_timeout(900)
        sl2 = J(pg, "document.querySelector('.sig-track').scrollLeft")
        rec("carrousel", "/en", "flèche précédente revient", sl2 < sl1 - 50, "%s → %s" % (sl1, sl2))
        # chips (filtre) — les vrais boutons : .sig-tag[data-sig-tag]
        chip = pg.query_selector(".sig-tag[data-sig-tag]:not(.is-on)")
        if chip:
            tag = chip.get_attribute("data-sig-tag")
            before = J(pg, "document.querySelectorAll('.sig-slide').length")
            chip.click()
            pg.wait_for_timeout(500)
            after = J(pg, "(function(){const c=document.querySelector('.sig-tag[data-sig-tag=\"%s\"]');"
                          "return {pressed: c ? c.getAttribute('aria-pressed') : null,"
                          "matching: document.querySelectorAll('.sig-slide[data-sig-cat=\"%s\"]').length,"
                          "hiddenOthers: [...document.querySelectorAll('.sig-slide[data-sig-cat]:not([data-sig-cat=\"%s\"])')]."
                          "filter(s => getComputedStyle(s).display === 'none').length,"
                          "total: document.querySelectorAll('.sig-slide').length};})()" % (tag, tag, tag))
            filtered = after.get("total") == after.get("matching") or after.get("hiddenOthers") > 0
            rec("carrousel", "/en", "chip filtre (%s)" % tag,
                after.get("pressed") == "true" and filtered, after)
        # rotor retiré d'ici (test déplacé avant les interactions scrollantes)
        # pause vidéo d'ambiance
        vid = pg.query_selector("video[data-ambient]")
        if vid:
            playing = J(pg, "!document.querySelector('video[data-ambient]').paused")
            btn = pg.query_selector("[data-amb-pause]")
            if btn:
                btn.click()
                pg.wait_for_timeout(300)
                paused = J(pg, "document.querySelector('video[data-ambient]').paused")
                rec("amb-pause", "/en", "bouton pause fonctionne", playing and paused, "playing=%s paused=%s" % (playing, paused))
        # viz rows — après le correctif 108, les rangées sont VOLONTAIREMENT
        # inertes (aucune page ne les couple à une cible) : on vérifie qu'elles
        # ne promettent plus d'interactivité (role=button retiré)
        row = pg.query_selector("[data-viz-filter]")
        if row:
            inert = J(pg, "(function(){const r=document.querySelector('[data-viz-filter]');"
                       "return {role: r.getAttribute('role'), tabindex: r.getAttribute('tabindex')};})()")
            rec("viz-filter", "/en", "rangées non interactives (correctif 108)",
                inert.get("role") is None and inert.get("tabindex") is None, inert)
        # widget blog fermeture
        w = pg.query_selector("[data-widget-close]")
        if w:
            w.click()
            pg.wait_for_timeout(300)
            hid = J(pg, "(document.querySelector('[data-widget-blog]')||{hidden:true}).hidden === true || "
                        "(document.querySelector('.widget-blog')||{offsetParent:null}).offsetParent === null")
            rec("widget-blog", "/en", "fermeture du dock", hid, hid)
        # reveal
        if pg.query_selector(".vision-sec"):
            pg.evaluate("document.querySelector('.vision-sec').scrollIntoView({block:'center',behavior:'instant'})")
            pg.wait_for_timeout(800)
            r = J(pg, "(function(){return {rv: document.querySelector('.vision-sec').classList.contains('has-rv'), "
                      "live: document.querySelectorAll('.rv-ln.is-live').length, "
                      "past: document.querySelectorAll('.rv-ln.is-past').length};})()")
            rec("reveal", "/en", "révélation au scroll", r.get("rv") and (r.get("live") or r.get("past")), r)
        # software index
        if pg.query_selector(".c107-sw"):
            pg.evaluate("document.querySelector('.c107-sw').scrollIntoView({block:'start',behavior:'instant'})")
            pg.wait_for_timeout(700)
            inn = J(pg, "document.querySelectorAll('.c107-sw-row.is-in').length")
            rec("sw-index", "/en", "rangées activées à l'arrivée", inn and inn > 0, inn)
        if pg._errs:
            rec("console", "/en", "zéro erreur console", False, pg._errs[:3])
        else:
            rec("console", "/en", "zéro erreur console", True)
        ctx.close()

        # ============ PLATEFORME m1-m4 ============
        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/platform", wait_until="load")
        pg.wait_for_timeout(700)
        c0 = J(pg, "(document.querySelector('[data-m1-count]')||{textContent:''}).textContent")
        pg.fill("[data-m1-q]", "rsa")
        pg.wait_for_timeout(500)
        c1 = J(pg, "(document.querySelector('[data-m1-count]')||{textContent:''}).textContent")
        rec("m1", "platform", "recherche filtre les rangées", c0 != c1, "%r → %r" % (c0, c1))
        pg.fill("[data-m1-q]", "")
        # m1 pager — cliquer la DERNIÈRE page, lire la première rangée VISIBLE
        pg.wait_for_timeout(400)
        btns = pg.query_selector_all("[data-m1-pager] button")
        if btns and len(btns) > 1:
            first0 = J(pg, "(document.querySelector('[data-m1-row]:not([hidden]) code, [data-m1-row]:not([hidden]) td')||{textContent:''}).textContent")
            btns[-1].click()
            pg.wait_for_timeout(400)
            first1 = J(pg, "(document.querySelector('[data-m1-row]:not([hidden]) code, [data-m1-row]:not([hidden]) td')||{textContent:''}).textContent")
            rec("m1", "platform", "pagination change les rangées", first0 != first1, "%r → %r" % (first0, first1))
        # m2 — clic d'ARÊTE (line data-e) → panneau de preuve ; + un bouton chemin
        edge = pg.query_selector("[data-m2-svg] line[data-e]")
        if edge:
            # une arête 1px n'est pas pointable par un vrai pointeur — on
            # délègue l'activation au dispatch d'événement (comme un clic
            # utilisateur qui tombe sur l'arête) ; le handler svg doit tirer.
            J(pg, "document.querySelector('[data-m2-svg] line[data-e]').dispatchEvent("
               "new MouseEvent('click', {bubbles: true}))")
            pg.wait_for_timeout(400)
            pf = J(pg, "(function(){const p=document.querySelector('[data-m2-proof]');"
                       "return {hidden: p ? p.hidden : 'absent',"
                       "txt: p ? (p.textContent||'').slice(0,60) : ''};})()")
            rec("m2", "platform", "arête cliquée → preuve", pf.get("hidden") is False and len(pf.get("txt", "")) > 3, pf)
        pick = pg.query_selector("[data-m2-pick]")
        if pick and pg.query_selector_all("[data-m2-pick]").__len__() > 1:
            pick2 = pg.query_selector_all("[data-m2-pick]")[1]
            pick2.click()
            pg.wait_for_timeout(400)
            on = J(pg, "(function(){const ps=[...document.querySelectorAll('.mod-path')];"
                       "return ps.filter(p => p.classList.contains('is-on')).length;})()")
            rec("m2", "platform", "chemin sélectionné", on and on >= 1, on)
        cb = pg.query_selector("[data-m2-hide-inferred]")
        if cb:
            cb.click()
            pg.wait_for_timeout(300)
            st = J(pg, "(function(){const c=document.querySelector('[data-m2-hide-inferred]'); return {checked: c.checked};})()")
            rec("m2", "platform", "case inférés", st.get("checked") is True, st)
        # m3
        pg.click("[data-m3-next]")
        pg.wait_for_timeout(400)
        c = J(pg, "(document.querySelector('[data-m3-count]')||{textContent:''}).textContent")
        rec("m3", "platform", "étape suivante", "2/6" in str(c), c)
        # m4
        pg.click("[data-m4-filter='blocked']")
        pg.wait_for_timeout(400)
        st = J(pg, "(function(){const b=document.querySelector('[data-m4-filter=\\'blocked\\']');"
                   "return {pressed: b && b.getAttribute('aria-pressed'), "
                   "cards: document.querySelectorAll('[data-m4-card]').length};})()")
        rec("m4", "platform", "filtre readiness", st.get("pressed") == "true", st)
        if pg._errs:
            rec("console", "platform", "zéro erreur console", False, pg._errs[:3])
        ctx.close()

        # ============ CONTACT — formulaire multi-étapes + /api/lead mocké ============
        ctx, pg = ctxnew(browser)
        pg.route("**/api/lead", lambda route: route.fulfill(
            status=200, content_type="application/json",
            body=json.dumps({"ok": True, "ref": "QA-108-REF"})))
        pg.goto(BASE + "/en/contact", wait_until="load")
        pg.wait_for_timeout(600)
        form = pg.query_selector("[data-contact-form]")
        if form:
            # soumission vide → validation
            sub = pg.query_selector("[data-cform-submit]")
            if sub:
                sub.click()
                pg.wait_for_timeout(400)
                bad = J(pg, "document.querySelectorAll('.is-bad, [aria-invalid=true]').length")
                rec("cform", "contact", "validation soumission vide", bad and bad > 0, bad)
            # remplir et avancer
            fields = ["#cf-name", "#cf-mail", "#cf-co"]
            vals = {"#cf-name": "QA Chantier 108", "#cf-mail": "qa108@example.com", "#cf-co": "QA Bot"}
            for f in fields:
                try:
                    pg.fill(f, vals.get(f, "x"))
                except Exception as e:
                    rec("cform", "contact", "champ %s" % f, False, str(e)[:80])
            for sel_id in ("#cf-top", "#cf-size", "#cf-when"):
                try:
                    s = pg.query_selector(sel_id)
                    if s:
                        s.select_option(index=1)
                except Exception:
                    pass
            sub = pg.query_selector("[data-cform-submit]")
            if sub:
                sub.click()
                pg.wait_for_timeout(1500)
                okd = J(pg, "(document.querySelector('[data-cform-ok-d], [data-cform-ok-t], [data-form-ok]')||{textContent:''}).textContent")
                rec("cform", "contact", "soumission /api/lead (mock) → confirmation", "QA-108-REF" in str(okd) or len(str(okd)) > 4, okd)
        if pg._errs:
            rec("console", "contact", "zéro erreur console", False, pg._errs[:3])
        ctx.close()

        # ============ FR : cform validation + assistant ============
        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/fr/contact", wait_until="load")
        pg.wait_for_timeout(500)
        sub = pg.query_selector("[data-cform-submit]")
        if sub:
            sub.click()
            pg.wait_for_timeout(400)
            bad = J(pg, "document.querySelectorAll('.is-bad, [aria-invalid=true]').length")
            rec("cform", "/fr/contact", "validation en français", bad and bad > 0, bad)
        ctx.close()

        # ============ PRICING estimateur ============
        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/pricing", wait_until="load")
        pg.wait_for_timeout(600)
        qs = pg.query_selector_all("[data-est-q]")
        if qs:
            for grp_i in range(min(3, len(qs))):
                pass
            # cliquer le premier chip de chaque groupe : regrouper par parent
            groups = J(pg, "(function(){const gs=[...document.querySelectorAll('[data-est-q]')];"
                           "const seen={}; const out=[]; for (const g of gs){const p=g.closest('div,fieldset,section');"
                           "if(p && !seen[p.className+p.tagName]){seen[p.className+p.tagName]=1;}} "
                           "return gs.length;})()")
            clicked = 0
            for q in qs[:3]:
                q.click()
                clicked += 1
            pg.wait_for_timeout(500)
            out = J(pg, "(document.querySelector('[data-est-out]')||{textContent:''}).textContent")
            rec("est", "pricing", "l'estimateur rend un montant", len(str(out).strip()) > 3, str(out)[:120])
        ctx.close()

        # ============ GLOSSAIRE ============
        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/resources/glossary", wait_until="load")
        pg.wait_for_timeout(500)
        n0 = J(pg, "(document.querySelector('[data-gl-count]')||{textContent:'?'}).textContent")
        pg.fill("[data-gl-search]", "rsa")
        pg.wait_for_timeout(500)
        n1 = J(pg, "(document.querySelector('[data-gl-count]')||{textContent:'?'}).textContent")
        rec("gl", "glossary", "recherche filtre", n1 != n0, "%s → %s" % (n0, n1))
        pg.fill("[data-gl-search]", "")
        pg.wait_for_timeout(300)
        letter = pg.query_selector("button[data-gl-letter='C']")
        if letter:
            letter.click()
            pg.wait_for_timeout(400)
            c = J(pg, "(document.querySelector('[data-gl-count]')||{textContent:'?'}).textContent")
            rec("gl", "glossary", "filtre lettre", c != n0, c)
        cat = pg.query_selector("button[data-gl-cat]:not(.is-on)")
        if cat:
            cat.click()
            pg.wait_for_timeout(400)
            c2 = J(pg, "(document.querySelector('[data-gl-count]')||{textContent:'?'}).textContent")
            rec("gl", "glossary", "filtre catégorie", c2 != n0, c2)
        if pg._errs:
            rec("console", "glossary", "zéro erreur console", False, pg._errs[:3])
        ctx.close()

        # ============ BLOG ============
        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/blog", wait_until="load")
        pg.wait_for_timeout(500)
        n0 = J(pg, "(document.querySelector('[data-blog-n], [data-blog-count]')||{textContent:'?'}).textContent")
        pg.fill("[data-blog-q]", "morocco")
        pg.wait_for_timeout(500)
        n1 = J(pg, "(document.querySelector('[data-blog-n], [data-blog-count]')||{textContent:'?'}).textContent")
        rec("blog", "blog", "recherche filtre", n1 != n0, "%s → %s" % (n0, n1))
        pg.fill("[data-blog-q]", "")
        cat = pg.query_selector("[data-blog-cat]")
        if cat:
            cat.click()
            pg.wait_for_timeout(400)
            n2 = J(pg, "(document.querySelector('[data-blog-n], [data-blog-count]')||{textContent:'?'}).textContent")
            rec("blog", "blog", "catégorie filtre", n2 != n0, n2)
        ctx.close()

        # ============ RESOURCES (lib) ============
        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/resources", wait_until="load")
        pg.wait_for_timeout(500)
        if pg.query_selector("[data-lib-search]"):
            n0 = J(pg, "(document.querySelector('[data-lib-count]')||{textContent:'?'}).textContent")
            pg.fill("[data-lib-search]", "pqc")
            pg.wait_for_timeout(500)
            n1 = J(pg, "(document.querySelector('[data-lib-count]')||{textContent:'?'}).textContent")
            rec("lib", "resources", "recherche filtre", n1 != n0, "%s → %s" % (n0, n1))
        ctx.close()

        # ============ SOLUTIONS : filtre + assistant ============
        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/solutions", wait_until="load")
        pg.wait_for_timeout(600)
        f = pg.query_selector("button[data-sol-filter]:not(.is-on)")
        if f:
            before = J(pg, "[...document.querySelectorAll('.sol-card')].filter(c => getComputedStyle(c).visibility === 'visible').length")
            f.click()
            pg.wait_for_timeout(400)
            after = J(pg, "[...document.querySelectorAll('.sol-card')].filter(c => getComputedStyle(c).visibility === 'visible').length")
            btnst = J(pg, "(function(){const b=document.querySelector('button[data-sol-filter].is-on');"
                        "return {on: b ? b.getAttribute('data-sol-filter') : null};})()")
            rec("sol-filter", "solutions", "filtre masque les cartes", after != before and btnst.get("on"), "%d → %d %s" % (before, after, btnst))
        opt = pg.query_selector(".v26-opt")
        if opt:
            opt.click()
            pg.wait_for_timeout(500)
            res = J(pg, "(document.querySelector('[data-v26-res]')||{textContent:''}).textContent")
            rec("v26-wizard", "solutions", "option → recommandation", len(str(res).strip()) > 3, str(res)[:120])
        if pg._errs:
            rec("console", "solutions", "zéro erreur console", False, pg._errs[:3])
        ctx.close()

        # ============ SERVICES jr / INDUSTRIES sec-chips / PRODUCTS xp + sort ============
        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/services", wait_until="load")
        pg.wait_for_timeout(600)
        step = pg.query_selector("[data-jr]:not(.is-on)")
        if step:
            step.click()
            pg.wait_for_timeout(400)
            st = J(pg, "(function(){const s=document.querySelector('[data-jr=\\'%s\\']');"
                       "return {on: s && s.classList.contains('is-on')};})()" % step.get_attribute("data-jr"))
            rec("jr", "services", "étape jr cliquable", st.get("on"), st)
        ctx.close()

        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/industries", wait_until="load")
        pg.wait_for_timeout(600)
        chip = pg.query_selector("[data-sec-chips] button:not(.is-on), [data-sec-chips] [role=tab]:not([aria-selected=true])")
        if chip:
            chip.click()
            pg.wait_for_timeout(400)
            st = J(pg, "(function(){return {panes: document.querySelectorAll('[data-sec-pane]').length,"
                       "vis: [...document.querySelectorAll('[data-sec-pane]')].filter(p => p.offsetParent !== null).length};})()")
            rec("sec-chips", "industries", "onglet switch", st.get("vis", 0) >= 1, st)
        ctx.close()

        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/products", wait_until="load")
        pg.wait_for_timeout(600)
        tg = pg.query_selector(".xp-tg:not(.is-on)")
        if tg:
            tg.click()
            pg.wait_for_timeout(400)
            st = J(pg, "(function(){const t=document.querySelector('.xp-tg.is-on');"
                       "return {view: t ? t.getAttribute('data-xp-view') : null,"
                       "sel: t ? t.getAttribute('aria-selected') : null};})()")
            rec("xp", "products", "bascule de vue", st.get("view") == "az" and st.get("sel") == "true", st)
        ctx.close()

        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/xdr", wait_until="load")
        pg.wait_for_timeout(600)
        srt = pg.query_selector("[data-v26-sort]")
        if srt:
            first0 = J(pg, "(document.querySelector('[data-v26-table] tbody tr td')||{textContent:''}).textContent")
            srt.click()
            pg.wait_for_timeout(400)
            first1 = J(pg, "(document.querySelector('[data-v26-table] tbody tr td')||{textContent:''}).textContent")
            rec("v26-sort", "xdr", "tri des rangées", first0 != first1, "%r → %r" % (first0, first1))
        ctx.close()

        # ============ PROOF copie ============
        ctx, pg = ctxnew(browser)
        ctx.grant_permissions(["clipboard-read", "clipboard-write"])
        pg.goto(BASE + "/en/proof", wait_until="load")
        pg.wait_for_timeout(600)
        cp = pg.query_selector("[data-v26-copy]")
        if cp:
            cp.click()
            pg.wait_for_timeout(400)
            st = J(pg, "(document.querySelector('[data-v26-copied]')||{hidden:true}).hidden === false || "
                       "(document.querySelector('[data-v26-copied]')||{offsetParent:null}).offsetParent !== null")
            rec("v26-copy", "proof", "copie → état copié", st, st)
        ctx.close()

        # ============ f88 (industries hosting) ============
        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/manufacturing", wait_until="load")
        pg.wait_for_timeout(600)
        nxt = pg.query_selector("[data-f88-next]")
        if nxt:
            p0 = J(pg, "(document.querySelector('[data-f88-progress]')||{textContent:''}).textContent")
            nxt.click()
            pg.wait_for_timeout(400)
            p1 = J(pg, "(document.querySelector('[data-f88-progress]')||{textContent:''}).textContent")
            rec("f88", "manufacturing", "étape suivante", p1 != p0, "%r → %r" % (p0, p1))
        ctx.close()

        # ============ MOBILE 390 : chrome + carrousel tactile ============
        ctx, pg = ctxnew(browser, vp=MOBILE, mobile=True)
        pg.goto(BASE + "/en/", wait_until="load")
        pg.wait_for_timeout(800)
        arrows_hidden = J(pg, "[...document.querySelectorAll('.sig-arrow')].every(a => a.offsetParent === null)")
        rec("carrousel", "/en mobile", "flèches cachées en mobile", arrows_hidden)
        scrollable = J(pg, "(function(){const t=document.querySelector('.sig-track');"
                           "return t ? t.scrollWidth > t.clientWidth : null;})()")
        rec("carrousel", "/en mobile", "piste balayable au doigt", scrollable, scrollable)
        pg.click("[data-open-nav]")
        opened = None
        for _ in range(10):
            pg.wait_for_timeout(120)
            opened = J(pg, "(document.getElementById('navov')||{classList:''}).classList.contains('is-open')")
            if opened:
                break
        rec("nav", "/en mobile", "menu ouvre en mobile", opened, opened)
        pg.keyboard.press("Escape")
        sw_cw = J(pg, "[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
        rec("mobile", "/en", "aucun débordement 390", sw_cw[0] == sw_cw[1], sw_cw)
        ctx.close()

        # ============ Changement de langue ============
        ctx, pg = ctxnew(browser)
        pg.goto(BASE + "/en/method", wait_until="load")
        pg.wait_for_timeout(400)
        sw = pg.query_selector("a[hreflang='fr']")
        if sw:
            with pg.expect_navigation():
                sw.click()
            rec("langue", "method", "switch EN→FR conserve la page", pg.url.rstrip("/").endswith("/fr/method"), pg.url)
        ctx.close()

        browser.close()

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    ok = sum(1 for r in results if r["ok"])
    skipped = [r for r in results if not r["ok"] and ("absent" in str(r["detail"]).lower() or "hook" in str(r["detail"]).lower())]
    json.dump({"results": results, "ok": ok, "total": len(results)},
              open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("\n%d/%d tests OK" % (ok, len(results)))
    for r in results:
        if not r["ok"]:
            print("ÉCH  %s[%s] %s — %s" % (r["system"], r["page"], r["name"], r["detail"][:180]))
    print("→", OUT)


if __name__ == "__main__":
    main()
