#!/usr/bin/env python3
"""A1 DOM probe — white-box hero overlap + specific suspects (chantier 141).

Measures live geometry of the hero headline column vs the ScanReport window
card on /platform/white-box at 390px, plus targeted probes for:
  - black-box console card header row ("meridian" tab vs "demo" pill)
  - code-review hero diff card clipped lines (overflow-x behavior)
  - report run-band clipped line
  - status manifesto overlap ("not roadmap" vs "theater.")
  - header nav on home (wordmark / links / CTA overlap at 390px)
Saves a JSON result per route into evidence/A1/a1-probe-<slug>.json
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

BASE = "https://harchsecurity.tech"
OUT = "/home/z/my-project/harch-security/qa/chantier141/evidence/A1"

async def probe():
    results = {}
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        ctx = await browser.new_context(viewport={"width": 390, "height": 844},
                                        device_scale_factor=2, is_mobile=True,
                                        has_touch=True)
        page = await ctx.new_page()
        await page.emulate_media(reduced_motion="reduce")

        async def boxof(sel_js):
            return await page.evaluate(sel_js)

        # ---------- /platform/white-box hero ----------
        await page.goto(BASE + "/platform/white-box", wait_until="networkidle")
        await page.wait_for_timeout(1200)
        results["white-box-hero"] = await page.evaluate("""
        () => {
          const out = {};
          const h1 = document.querySelector('main h1');
          if (h1) { const r = h1.getBoundingClientRect();
            out.h1 = {x:r.x, y:r.y+scrollY, w:r.width, h:r.height, text:h1.textContent.slice(0,60)}; }
          const card = document.querySelector('main section .overflow-hidden');
          if (card) { const r = card.getBoundingClientRect();
            out.card = {x:r.x, y:r.y+scrollY, w:r.width, h:r.height, cls:card.className.slice(0,80)};
            out.cardCS = {ovx:getComputedStyle(card).overflowX, ovy:getComputedStyle(card).overflowY};
            const inner = card.firstElementChild;
            out.cardScroll = inner ? {sw: inner.scrollWidth, cw: inner.clientWidth} : null;
          }
          const sub = document.querySelector('main section p');
          if (sub) { const r = sub.getBoundingClientRect();
            out.sub = {x:r.x, y:r.y+scrollY, w:r.width, h:r.height, text:sub.textContent.slice(0,60)}; }
          const lines = [...document.querySelectorAll('main section *')].filter(e => e.children.length===0 &&
              /IDOR on \\/api\\/v1\\/orders/.test(e.textContent||''));
          out.idorLine = lines.map(e => { const r = e.getBoundingClientRect();
            return {x:r.x, y:r.y+scrollY, w:r.width, h:r.height, text:(e.textContent||'').slice(0,50)}; }).slice(0,3);
          return out;
        }""")
        await page.screenshot(path=f"{OUT}/a1-probe-whitebox-hero.png", clip={"x":0,"y":0,"width":390,"height":844})

        # ---------- /platform/black-box console header row ----------
        await page.goto(BASE + "/platform/black-box", wait_until="networkidle")
        await page.wait_for_timeout(1200)
        results["black-box-console"] = await page.evaluate("""
        () => {
          const hero = document.querySelector('main section');
          const texts = [...hero.querySelectorAll('*')].filter(e => e.children.length === 0);
          const pick = (re) => texts.filter(e => re.test((e.textContent||'').trim())).map(e => {
            const r = e.getBoundingClientRect();
            return {x:r.x, y:r.y+scrollY, w:r.width, h:r.height, text:(e.textContent||'').trim().slice(0,40)};
          }).slice(0,4);
          return {meridian: pick(/^meridian$/i), demo: pick(/^demo$/i), findings: pick(/^findings$/i), live: pick(/^live$/i)};
        }""")

        # ---------- /platform/code-review clipped code lines ----------
        await page.goto(BASE + "/platform/code-review", wait_until="networkidle")
        await page.wait_for_timeout(1200)
        results["code-review-clipped"] = await page.evaluate("""
        () => {
          const els = [...document.querySelectorAll('main *')].filter(e => e.children.length===0 &&
            /getInvoicePdf|invoice.findUni/.test(e.textContent||''));
          return els.map(e => {
            const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
            let clipper = null, p = e.parentElement;
            while (p && p !== document.body) { const pcs = getComputedStyle(p);
              if (pcs.overflowX !== 'visible') { clipper = {cls: p.className.toString().slice(0,90),
                                   ovx: pcs.overflowX, sw: p.scrollWidth, cw: p.clientWidth}; break; }
              p = p.parentElement; }
            return {x:r.x, y:r.y+scrollY, w:r.width, h:r.height, text:(e.textContent||'').slice(0,60), clipper};
          }).slice(0,4);
        }""")
        await page.evaluate("window.scrollTo(0, 700)"); await page.wait_for_timeout(400)
        await page.screenshot(path=f"{OUT}/a1-probe-codereview-diff.png")

        # ---------- /report clipped run band ----------
        await page.goto(BASE + "/report", wait_until="networkidle")
        await page.wait_for_timeout(1200)
        results["report-clipped"] = await page.evaluate("""
        () => {
          const els = [...document.querySelectorAll('main *')].filter(e => e.children.length===0 &&
            /Meridian Commerce · run/.test(e.textContent||''));
          return els.map(e => {
            const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
            return {x:r.x, y:r.y+scrollY, w:r.width, h:r.height, sw:e.scrollWidth, cw:e.clientWidth,
                    ws:cs.whiteSpace, ovx:cs.overflowX, text:(e.textContent||'').slice(0,80)};
          }).slice(0,3);
        }""")

        # ---------- /status manifesto ----------
        await page.goto(BASE + "/status", wait_until="networkidle")
        await page.wait_for_timeout(1200)
        results["status-manifesto"] = await page.evaluate("""
        () => {
          const els = [...document.querySelectorAll('main *')].filter(e => e.children.length===0 &&
            /roadmap|theater\\./i.test(e.textContent||''));
          return els.map(e => { const r = e.getBoundingClientRect();
            return {x:r.x, y:r.y+scrollY, w:r.width, h:r.height, text:(e.textContent||'').slice(0,60)}; }).slice(0,6);
        }""")

        # ---------- home header nav ----------
        await page.goto(BASE + "/", wait_until="networkidle")
        await page.wait_for_timeout(1200)
        results["home-header"] = await page.evaluate("""
        () => {
          const header = document.querySelector('header') || document.querySelector('body > div:first-child');
          const els = header ? [...header.querySelectorAll('a,button,summary')] : [];
          return els.map(e => { const r = e.getBoundingClientRect();
            return {tag:e.tagName, x:r.x, y:r.y, w:r.width, h:r.height,
                    text:(e.textContent||'').trim().slice(0,30), aria:e.getAttribute('aria-label')||''};
          });
        }""")

        await browser.close()
    return results

res = asyncio.run(probe())
path = f"{OUT}/a1-probe-suspects.json"
json.dump(res, open(path, "w"), indent=1)
print(json.dumps(res, indent=1))
print("saved", path)
