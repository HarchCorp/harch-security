"""Shared harness for the C3 post-deploy challenge (chantier 142).

Independent inspector: every number here is a fresh instrument run on
https://harchsecurity.tech — never a re-read of the director's JSON.
Evidence to qa/chantier142/evidence/director/challenge/. Scripts ch_*.
"""
import json
import os

from playwright.sync_api import sync_playwright

BASE = "https://harchsecurity.tech"
EVID = os.path.join(os.path.dirname(__file__), "..", "evidence", "director", "challenge")


def ev_path(name):
    os.makedirs(EVID, exist_ok=True)
    return os.path.join(EVID, name)


def save(name, data):
    path = ev_path(name)
    with open(path, "w") as f:
        json.dump(data, f, indent=1, sort_keys=False)
    return path


def shot(page, name):
    path = ev_path(name)
    page.screenshot(path=path)
    return os.path.basename(path)


# generic in-page geometry helpers ------------------------------------------------

FIND_SECTION = r"""(needle) => {
  for (const s of document.querySelectorAll('section')) {
    const h = s.querySelector('h2, h1');
    if (h && h.textContent.includes(needle)) return s;
  }
  return null;
}"""


def find_section(page, needle):
    return page.evaluate(
        """(needle) => {
          for (const s of document.querySelectorAll('section')) {
            const h = s.querySelector('h2, h1');
            if (h && h.textContent.includes(needle)) return true;
          }
          return false;
        }""",
        needle,
    )


def overlaps_js():
    """Pairwise own-text overlap scan inside a root element (both visible)."""
    return r"""
    (rootSel) => {
      const root = typeof rootSel === 'string' ? document.querySelector(rootSel) : rootSel;
      if (!root) return null;
      const leaves = [];
      const walk = (el) => {
        for (const c of el.children) walk(c);
        const own = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).length > 0;
        if (!own) return;
        const cs = getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden') return;
        const r = el.getBoundingClientRect();
        if (r.width < 4 || r.height < 6) return;
        leaves.push({el, r, text: el.textContent.trim().slice(0, 40)});
      };
      walk(root);
      const hits = [];
      for (let i = 0; i < leaves.length; i++) {
        for (let j = i + 1; j < leaves.length; j++) {
          const a = leaves[i], b = leaves[j];
          if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
          const ox = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
          const oy = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
          if (ox > 3 && oy > 3) {
            hits.push({a: a.text, b: b.text, ox: +ox.toFixed(1), oy: +oy.toFixed(1),
                       ax: +a.r.x.toFixed(0), ay: +a.r.y.toFixed(0),
                       bx: +b.r.x.toFixed(0), by: +b.r.y.toFixed(0)});
          }
        }
      }
      return hits;
    }
    """


def clipped_text_js():
    """Text leaves clipped horizontally by a non-visible overflow-x ancestor."""
    return r"""
    () => {
      const out = [];
      for (const el of document.querySelectorAll('body *')) {
        const own = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).length > 0;
        if (!own) continue;
        const cs = getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        // nearest clipping ancestor
        let clipper = null, cur = el;
        while (cur && cur !== document.body) {
          const ccs = getComputedStyle(cur);
          if (ccs.overflowX !== 'visible') { clipper = cur; break; }
          cur = cur.parentElement;
        }
        if (!clipper) continue;
        if (el.scrollWidth > clipper.clientWidth + 2) {
          const hidden = el.parentElement.closest('[aria-hidden="true"]');
          out.push({
            text: el.textContent.trim().slice(0, 40),
            elW: el.getBoundingClientRect().width.toFixed(0),
            clipW: clipper.clientWidth,
            sw: el.scrollWidth,
            inDecor: !!hidden,
            cls: (clipper.className || '').toString().slice(0, 60),
          });
        }
      }
      return out;
    }
    """


def interactive_overlap_js():
    return r"""
    () => {
      const els = [...document.querySelectorAll('a, button')].filter(e => {
        const cs = getComputedStyle(e);
        if (cs.display === 'none' || cs.visibility === 'hidden') return false;
        const r = e.getBoundingClientRect();
        return r.width > 10 && r.height > 8 && r.bottom > 0 && r.right > 0
          && r.top < window.innerHeight && r.left < window.innerWidth;
      });
      const hits = [];
      for (let i = 0; i < els.length; i++) {
        for (let j = i + 1; j < els.length; j++) {
          const a = els[i], b = els[j];
          if (a.contains(b) || b.contains(a)) continue;
          const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
          const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
          const oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
          if (ox > 6 && oy > 6) {
            hits.push({a: (a.textContent || a.getAttribute('aria-label') || '').trim().slice(0, 30),
                       b: (b.textContent || b.getAttribute('aria-label') || '').trim().slice(0, 30),
                       ox: +ox.toFixed(0), oy: +oy.toFixed(0)});
          }
        }
      }
      return hits;
    }
    """
