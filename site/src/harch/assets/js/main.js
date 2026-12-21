/* Harch Security — main.js v10 “Chergui”
   Header state, floating pill nav + mega dropdowns + mobile drawer, hero news
   card, domain rail carousel, architecture explorer (auto-tour), journey,
   products capability explorer, solutions filter, glossary explorer, library,
   A–Z catalog, diagnostic wizard, 2-step contact form, site search (Ctrl+K),
   sticky TOC, tooltips, reveal, counters, progress, back-to-top.
   No dependencies, progressive enhancement, reduced-motion aware. */
(function () {
  "use strict";
  var docEl = document.documentElement;
  docEl.classList.add("js");
  var REDUCED = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var HOVERABLE = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* ------------------------------------------------- CHANTIER 100 (restart) :
     theme toggle — INVERSÉ. Défaut PAPIER (aucun attribut) ; le mode sombre
     est l'option explicite (data-theme="dark"), mémorisée. Le pré-paint
     inline dans <head> a déjà posé l'attribut (zéro flash). */
  var themeBtn = document.querySelector("[data-theme-toggle]");
  var syncThemeBtn = function () {
    if (!themeBtn) return;
    var dark = docEl.getAttribute("data-theme") === "dark";
    themeBtn.setAttribute("aria-pressed", dark ? "true" : "false");
    themeBtn.classList.toggle("is-dark", dark);
  };
  if (themeBtn) {
    syncThemeBtn();
    themeBtn.addEventListener("click", function () {
      var dark = docEl.getAttribute("data-theme") === "dark";
      if (dark) {
        docEl.removeAttribute("data-theme");
        try { localStorage.setItem("harch-theme", "paper"); } catch (e) {}
      } else {
        docEl.setAttribute("data-theme", "dark");
        try { localStorage.setItem("harch-theme", "dark"); } catch (e) {}
      }
      syncThemeBtn();
    });
  }

  /* ---------------------------------------------------------------- header state */
  var header = document.querySelector(".header");
  var lastY = window.scrollY || 0;
  var navTimer = null;
  var onScrollHeader = function () {
    if (!header) return;
    var y = window.scrollY;
    header.classList.toggle("is-solid", y > 24);
    /* v23 (mesuré sur le référent) : la navbar se replie (translateY -4.5rem)
       pendant le défilement descendant, puis REVIENT à l'arrêt — les captures
       au repos du référent montrent la navbar présente. Bloquée pendant un
       mega-menu ouvert ou le drawer mobile. */
    var mainnav = document.getElementById("mainnav");
    var menuOpen = document.body.classList.contains("mega-open");
    var drawer = !!(mainnav && mainnav.classList.contains("is-open"));
    if (y > 320 && y > lastY + 4 && !menuOpen && !drawer) {
      header.classList.add("is-hidden");
      if (navTimer) clearTimeout(navTimer);
      navTimer = setTimeout(function () { header.classList.remove("is-hidden"); }, 420);
    } else if (y < lastY - 4 || y < 120) {
      header.classList.remove("is-hidden");
    }
    lastY = y;
  };
  window.addEventListener("scroll", onScrollHeader, { passive: true });
  onScrollHeader();

  /* ---------------------------------------------------------------- widget blog */
  /* v23 : plusieurs widgets par page (hero bas-droit + vision haut-droit) */
  Array.prototype.forEach.call(document.querySelectorAll("[data-widget-blog]"), function (widget) {
    var wx = widget.querySelector("[data-widget-close]");
    if (wx) wx.addEventListener("click", function () { widget.hidden = true; });
  });

  /* ---------------------------------------------------------------- nav + drawer */
  var toggle = document.querySelector("[data-nav-toggle]");
  var wrap = document.getElementById("mainnav");
  function closeDrawer() {
    if (!wrap) return;
    wrap.classList.remove("is-open");
    if (toggle) toggle.setAttribute("aria-expanded", "false");
    document.body.style.overflow = "";
  }
  if (toggle && wrap) {
    toggle.addEventListener("click", function () {
      var open = wrap.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.style.overflow = open ? "hidden" : "";
    });
  }

  var items = Array.prototype.slice.call(document.querySelectorAll("[data-nav]"));
  items.forEach(function (item) {
    item.addEventListener("toggle", function () {
      if (item.open) {
        items.forEach(function (other) {
          if (other !== item && other.open) other.open = false;
        });
      }
    });
    if (HOVERABLE && window.innerWidth >= 1050) {
      item.addEventListener("mouseenter", function () { item.open = true; });
      item.addEventListener("mouseleave", function () { item.open = false; });
      var link = item.querySelector("summary a");
      if (link) link.addEventListener("focus", function () { item.open = true; });
    }
    // Chantier 24 (Axe 4, a11y clavier) : Enter sur le lien du summary ouvre
    // le mega-menu au lieu de naviguer — le lien reste accessible via son
    // bouton dédié dans le menu, et Shift+Enter force la navigation directe.
    var summaryLink = item.querySelector("summary a");
    if (summaryLink) {
      summaryLink.addEventListener("keydown", function (e) {
        if (e.key === "Enter" && !e.shiftKey) {
          e.preventDefault();
          item.open = !item.open;
        }
      });
    }
  });
  document.addEventListener("click", function (e) {
    items.forEach(function (item) {
      if (item.open && !item.contains(e.target)) item.open = false;
    });
  }, true);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      items.forEach(function (i) { i.open = false; });
      closeDrawer();
    }
  });
  window.addEventListener("resize", function () {
    if (window.innerWidth >= 1050) closeDrawer();
  });

  /* scrim body state while any overlay is open */
  function syncPulse() {
    var menuOpen = items.some(function (i) { return i.open; });
    document.body.classList.toggle("mega-open", menuOpen);
  }
  items.forEach(function (item) { item.addEventListener("toggle", syncPulse); });

  /* rail carousel — flèches */
  Array.prototype.forEach.call(document.querySelectorAll("[data-rail]"), function (rail) {
    var nav = rail.closest(".rail-sec") ? rail.closest(".rail-sec").querySelector("[data-rail-nav]") : null;
    if (!nav) return;
    var prev = nav.querySelector("[data-rail-prev]");
    var next = nav.querySelector("[data-rail-next]");
    var STEP = function () { return Math.min(rail.clientWidth * 0.85, rail.scrollWidth); };
    if (prev) prev.addEventListener("click", function () {
      rail.scrollBy({ left: -STEP(), behavior: REDUCED ? "auto" : "smooth" });
    });
    if (next) next.addEventListener("click", function () {
      rail.scrollBy({ left: STEP(), behavior: REDUCED ? "auto" : "smooth" });
    });
  });

  /* ---------------------------------------------------------------- A–Z catalog */
  (function () {
    var chips = Array.prototype.slice.call(document.querySelectorAll(".chip[data-filter]"));
    var grid = document.getElementById("azGrid");
    var search = document.querySelector("[data-az-search]");
    var count = document.querySelector("[data-az-count]");
    var empty = document.querySelector("[data-az-empty]");
    if (!chips.length || !grid) return;
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".az-row"));
    var active = "all";
    var total = cards.length;
    function apply() {
      var q = (search && search.value ? search.value.toLowerCase() : "");
      var shown = 0;
      cards.forEach(function (c) {
        var groupOk = active === "all" || c.getAttribute("data-group") === active;
        var textOk = !q || c.textContent.toLowerCase().indexOf(q) !== -1;
        var vis = groupOk && textOk;
        c.hidden = !vis;
        if (vis) shown++;
      });
      if (count) {
        var base = count.getAttribute("data-total");
        if (!base) { count.setAttribute("data-total", count.textContent); base = count.textContent; }
        count.textContent = shown === total ? base : count.textContent.replace(/^[\d]+/, String(shown));
      }
      if (empty) empty.hidden = shown > 0;
    }
    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        chips.forEach(function (c) { c.classList.remove("is-on"); });
        chip.classList.add("is-on");
        active = chip.getAttribute("data-filter");
        apply();
      });
    });
    if (search) search.addEventListener("input", apply);
    var reset = document.querySelector("[data-az-reset]");
    if (reset) reset.addEventListener("click", function () {
      chips.forEach(function (c) { c.classList.remove("is-on"); });
      if (chips[0]) chips[0].classList.add("is-on");
      active = "all";
      if (search) search.value = "";
      apply();
    });
  })();

  /* ---------------------------------------------------------------- reveal */
  (function () {
    var els = Array.prototype.slice.call(document.querySelectorAll(".reveal, .will-fade"));
    if (!els.length) return;
    function forceReveal() { els.forEach(function (el) { el.classList.add("is-in"); }); }
    if (REDUCED || !("IntersectionObserver" in window)) { forceReveal(); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -6% 0px", threshold: 0.02 });
    els.forEach(function (el) { io.observe(el); });
    setTimeout(forceReveal, 1600);
  })();

  /* ---------------------------------------------------------------- counters */
  (function () {
    var els = document.querySelectorAll("[data-count]");
    if (!els.length) return;
    function finish(el) {
      el.textContent = el.getAttribute("data-count") + (el.getAttribute("data-suffix") || "");
      el.setAttribute("data-done", "1");
    }
    function run(el) {
      if (el.getAttribute("data-done")) return;
      var target = parseInt(el.getAttribute("data-count"), 10) || 0;
      var suffix = el.getAttribute("data-suffix") || "";
      if (REDUCED) { finish(el); return; }
      var t0 = null, DUR = 950;
      function step(ts) {
        if (!t0) t0 = ts;
        var p = Math.min((ts - t0) / DUR, 1);
        var eased = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(target * eased) + suffix;
        if (p < 1) requestAnimationFrame(step); else finish(el);
      }
      requestAnimationFrame(step);
    }
    if (!("IntersectionObserver" in window)) {
      Array.prototype.forEach.call(els, finish); return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { io.unobserve(e.target); run(e.target); }
      });
    }, { threshold: 0.4 });
    Array.prototype.forEach.call(els, function (el) { io.observe(el); });
    setTimeout(function () { Array.prototype.forEach.call(els, finish); }, 2600);
  })();

  /* ---------------------------------------------------------------- FAQ — one open at a time */
  Array.prototype.forEach.call(document.querySelectorAll(".faq"), function (group) {
    var list = group.querySelectorAll("details.faq-item");
    Array.prototype.forEach.call(list, function (it) {
      it.addEventListener("toggle", function () {
        if (it.open) Array.prototype.forEach.call(list, function (o) {
          if (o !== it && o.open) o.open = false;
        });
      });
    });
  });

  /* ---------------------------------------------------------------- site search */
  (function () {
    var root = document.querySelector("[data-search]");
    if (!root) return;
    var input = root.querySelector("[data-search-input]");
    var results = root.querySelector("[data-search-results]");
    var noneMsg = root.querySelector("[data-search-none]");
    var lastFocus = null, idx = -1, items2 = [], INDEX = null;
    var LANG = docEl.getAttribute("lang") || "en";
    function load(cb) {
      if (INDEX) return cb();
      fetch("/assets/js/search-index.json").then(function (r) { return r.json(); })
        .then(function (data) {
          INDEX = (data || []).filter(function (it) { return it.l === LANG; });
          cb();
        })
        .catch(function () { INDEX = []; cb(); });
    }
    /* Chantier 108 — correctif : le CSS affiche .search-panel/.search-backdrop
       via .is-open (display:block) ; le JS ne posait que l'attribut hidden du
       racine → panneau jamais visible, page verrouillée (body overflow),
       Échap mort (focus hors du dialogue). On pose/retire la classe partout,
       et Échap fonctionne au niveau document tant que le panneau est ouvert. */
    function open() {
      lastFocus = document.activeElement;
      root.hidden = false;
      var panel = root.querySelector(".search-panel");
      var backdrop = root.querySelector(".search-backdrop");
      if (panel) panel.classList.add("is-open");
      if (backdrop) backdrop.classList.add("is-open");
      document.body.style.overflow = "hidden";
      load(function () { input.focus(); render(input.value); });
    }
    function close() {
      root.hidden = true;
      var panel = root.querySelector(".search-panel");
      var backdrop = root.querySelector(".search-backdrop");
      if (panel) panel.classList.remove("is-open");
      if (backdrop) backdrop.classList.remove("is-open");
      document.body.style.overflow = "";
      idx = -1;
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    }
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && !root.hidden) { e.preventDefault(); close(); }
    });
    function score(q, it) {
      var t = it.t.toLowerCase(), d = (it.d || "").toLowerCase();
      if (t.indexOf(q) === 0) return 0;
      if (t.indexOf(q) !== -1) return 1;
      if (d.indexOf(q) !== -1) return 2;
      return 9;
    }
    function render(val) {
      var q = (val || "").trim().toLowerCase();
      results.innerHTML = ""; items2 = []; idx = -1;
      if (!q) { noneMsg.hidden = true; return; }
      var hits = [];
      for (var i = 0; i < INDEX.length; i++) {
        var s = score(q, INDEX[i]);
        if (s < 9) hits.push([s, INDEX[i]]);
      }
      hits.sort(function (a, b) { return a[0] - b[0] || a[1].t.length - b[1].t.length; });
      hits = hits.slice(0, 12);
      noneMsg.hidden = hits.length > 0;
      hits.forEach(function (h) {
        var it = h[1];
        var li = document.createElement("li");
        var a = document.createElement("a"); a.href = it.u;
        var t = document.createElement("span"); t.className = "sr-t"; t.textContent = it.t;
        var s = document.createElement("span"); s.className = "sr-s"; s.textContent = it.s;
        a.appendChild(t); a.appendChild(s); li.appendChild(a);
        results.appendChild(li); items2.push(li);
      });
    }
    function move(d) {
      if (!items2.length) return;
      idx = (idx + d + items2.length) % items2.length;
      items2.forEach(function (li, i) { li.classList.toggle("is-cur", i === idx); });
      var link = items2[idx].querySelector("a");
      items2.forEach(function (li) {
        var a = li.querySelector("a"); if (a) a.classList.toggle("is-cur", li === items2[idx]);
      });
      if (link) link.scrollIntoView({ block: "nearest" });
    }
    Array.prototype.forEach.call(document.querySelectorAll("[data-search-open]"), function (b) {
      b.addEventListener("click", open);
    });
    Array.prototype.forEach.call(root.querySelectorAll("[data-search-close]"), function (b) {
      b.addEventListener("click", close);
    });
    input.addEventListener("input", function () { render(input.value); });
    root.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { e.preventDefault(); close(); }
      else if (e.key === "ArrowDown") { e.preventDefault(); move(1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); }
      else if (e.key === "Enter") {
        e.preventDefault();
        var cur = items2[idx] && items2[idx].querySelector("a");
        if (cur) window.location.assign(cur.href);
      }
    });
    document.addEventListener("keydown", function (e) {
      if ((e.ctrlKey || e.metaKey) && (e.key === "k" || e.key === "K")) {
        e.preventDefault();
        if (root.hidden) open(); else close();
      }
    });
  })();

  /* ---------------------------------------------------------------- diagnostic wizard */
  (function () {
    var box = document.querySelector("[data-diag]");
    if (!box) return;
    var dataEl = document.querySelector("[data-diag-data]");
    if (!dataEl) return;
    var data;
    try { data = JSON.parse(dataEl.textContent); } catch (e) { return; }
    var out = box.querySelector("[data-diag-out]");
    var ph = box.querySelector("[data-diag-ph]");
    if (!out || !ph) return;
    var tEl = out.querySelector(".diag-out-t");
    var dEl = out.querySelector(".diag-out-d");
    var cEl = out.querySelector(".diag-out-ctas");
    var state = {};
    function mkA(label, href, cls) {
      var a = document.createElement("a");
      a.className = cls; a.href = href;
      var l = document.createElement("span"); l.textContent = label;
      a.appendChild(l);
      return a;
    }
    function show() {
      var sec = data.sector[state.sector] || {};
      var prio = data.priority[state.priority] || {};
      var mat = data.maturity[state.maturity] || {};
      var sol = prio.s || {};
      var srv = mat.v || {};
      if (tEl) tEl.textContent = sol.t || "";
      if (dEl) dEl.textContent = (mat.d || "") + (sol.d ? " " + sol.d : "");
      if (cEl) {
        cEl.innerHTML = "";
        if (sol.u) cEl.appendChild(mkA(data.strings.cta1, sol.u, "btn btn-primary"));
        if (srv.u) cEl.appendChild(mkA(data.strings.cta2, srv.u, "btn btn-outline"));
        if (sec.u) {
          var p = document.createElement("p"); p.className = "diag-out-sec";
          var lead = document.createElement("span");
          lead.textContent = (data.strings.sec_lead || "") + " ";
          var a3 = mkA(sec.t, sec.u, "diag-out-sec-link");
          a3.textContent = sec.t;
          p.appendChild(lead); p.appendChild(a3); cEl.appendChild(p);
        }
      }
      ph.hidden = true;
      out.hidden = false;
      out.classList.remove("in"); void out.offsetWidth; out.classList.add("in");
    }
    Array.prototype.forEach.call(box.querySelectorAll("[data-diag-q]"), function (btn) {
      btn.addEventListener("click", function () {
        var q = btn.getAttribute("data-diag-q");
        state[q] = btn.getAttribute("data-diag-v");
        Array.prototype.forEach.call(box.querySelectorAll('[data-diag-q="' + q + '"]'), function (b) {
          b.classList.toggle("is-on", b === btn);
        });
        if (state.sector && state.priority && state.maturity) show();
      });
    });
    var reset = box.querySelector("[data-diag-reset]");
    if (reset) reset.addEventListener("click", function () {
      state = {};
      Array.prototype.forEach.call(box.querySelectorAll("[data-diag-q]"), function (b) {
        b.classList.remove("is-on");
      });
      out.hidden = true; ph.hidden = false;
    });
    /* pre-seed the most common profile so the section never ships blank */
    try {
      ["finance", "soc", "mid"].forEach(function (v, qi) {
        var q = ["sector", "priority", "maturity"][qi];
        var c = box.querySelector('[data-diag-q="' + q + '"][data-diag-v="' + v + '"]')
             || box.querySelector('[data-diag-q="' + q + '"]');
        if (!c) return;
        state[q] = c.getAttribute("data-diag-v");
        Array.prototype.forEach.call(box.querySelectorAll('[data-diag-q="' + q + '"]'), function (b) {
          b.classList.toggle("is-on", b === c);
        });
      });
      if (state.sector && state.priority && state.maturity) show();
    } catch (e) { /* neutral */ }
  })();

  /* ---------------------------------------------------------------- 2-step contact form */
  (function () {
    var form = document.querySelector("[data-contact-form]");
    if (!form) return;
    var sEl = document.querySelector("[data-cform-strings]");
    var S = {};
    try { S = JSON.parse(sEl.textContent); } catch (e) { S = {}; }
    // Chantier 24 (Axe 1) : anti-spam passif — le time-trap mesure le temps
    // passé sur le formulaire ; un robot soumet en quelques secondes.
    var t0 = Date.now();
    // ?topic=incident|audit|partner|other présélectionne le sujet (routing
    // d'intention : liens « Pager la réponse », « Devenir partenaire »…)
    try {
      var qp = new URLSearchParams(window.location.search);
      var qtopic = qp.get("topic");
      if (qtopic) {
        var topSel0 = form.querySelector("#cf-top");
        var allowed = { demo: 1, audit: 1, incident: 1, partner: 1, other: 1 };
        if (topSel0 && allowed[qtopic]) topSel0.value = qtopic;
      }
    } catch (e) { /* neutral */ }
    var ok = document.querySelector("[data-form-ok]");
    var mailtoA = ok ? ok.querySelector("[data-mailto]") : null;
    var copyB = ok ? ok.querySelector("[data-copy]") : null;
    var head = document.querySelector(".cform-head");
    var steps = Array.prototype.slice.call(form.querySelectorAll(".cform-step"));
    var back = form.querySelector("[data-cform-back]");
    var cur = 1;
    function setErr(el, msg) {
      var f = el.closest ? el.closest(".field") : null;
      if (!f) return;
      var e = f.querySelector("[data-err]");
      f.classList.toggle("is-bad", !!msg);
      if (e) e.textContent = msg || "";
    }
    function val(sel) { var el = form.querySelector(sel); return el ? el.value.trim() : ""; }
    function valid(step) {
      var bad = false;
      if (step === 1) {
        var name = form.querySelector("#cf-name");
        var mail = form.querySelector("#cf-mail");
        if (!name.value.trim()) { setErr(name, S.req); bad = true; } else setErr(name, "");
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail.value.trim())) { setErr(mail, S.mailbad); bad = true; } else setErr(mail, "");
      } else {
        var msg = form.querySelector("#cf-msg");
        var okc = form.querySelector("#cf-ok");
        if (msg.value.trim().length < 20) { setErr(msg, S.msgshort); bad = true; } else setErr(msg, "");
        if (!okc.checked) { setErr(okc, S.req); bad = true; } else setErr(okc, "");
      }
      return !bad;
    }
    function showStep(n) {
      cur = n;
      steps.forEach(function (s) { s.hidden = s.getAttribute("data-step") !== String(n); });
      var prog = form.querySelectorAll("[data-cform-progress] i");
      if (prog[0]) { prog[0].classList.toggle("is-done", n >= 1); }
      if (prog[1]) { prog[1].classList.toggle("is-done", n >= 2); }
      if (back) back.hidden = n === 1;
      var submit = form.querySelector("[data-cform-submit]");
      if (submit) {
        var lbl = submit.querySelector("span");
        /* CHANTIER 88 — 3e étape récapitulatif avant l'envoi réel */
        var txt = n === 1 ? (S.next || "Continue") :
                  (n === 2 ? (S.review || "Review") : (S.send || "Send"));
        if (lbl) lbl.textContent = txt; else submit.textContent = txt;
      }
      if (n === 3) fillRecap();
    }
    function fillRecap() {
      var rc = form.querySelector("[data-cform-recap]");
      if (!rc) return;
      function val(id) { var el = form.querySelector(id); return el ? (el.value || "—") : "—"; }
      function sel(id) {
        var el = form.querySelector(id);
        if (!el || el.selectedIndex < 0) return "—";
        return el.options[el.selectedIndex].text || "—";
      }
      var secSel = form.querySelector("#cf-sec");
      var secT = (secSel && secSel.selectedIndex > 0) ? secSel.options[secSel.selectedIndex].text : "—";
      var rows = [
        [S.lname || "Name", val("#cf-name")],
        [S.lmail || "Email", val("#cf-mail")],
        [S.lco || "Company", val("#cf-co")],
        [S.lsec || "Sector", secT],
        [S.lsize || "Team size", sel("#cf-size")],
        [S.lwhen || "Timeline", sel("#cf-when")],
        [S.ltopic || "Topic", sel("#cf-top")],
        [S.lmsg || "Message", val("#cf-msg")]
      ];
      rc.innerHTML = "<h3>" + (S.recap_h || "You are about to send:") + "</h3><dl>" +
        rows.map(function (r) {
          return "<dt>" + r[0] + "</dt><dd>" + String(r[1]).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;") + "</dd>";
        }).join("") + "</dl>";
    }
    if (back) back.addEventListener("click", function () { showStep(cur > 1 ? cur - 1 : 1); });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (cur === 1) {
        if (!valid(1)) {
          var fb = form.querySelector('.cform-step[data-step="1"] .is-bad input');
          if (fb) fb.focus();
          return;
        }
        showStep(2);
        var m = form.querySelector("#cf-msg");
        if (m) m.focus();
        return;
      }
      if (cur === 2) {
        if (!valid(2)) {
          var fb2 = form.querySelector('.cform-step[data-step="2"] .is-bad textarea, .cform-step[data-step="2"] .is-bad input');
          if (fb2) fb2.focus();
          return;
        }
        showStep(3);
        var rc = form.querySelector("[data-cform-recap]");
        if (rc) rc.focus();
        return;
      }
      // Anti-spam passif : honeypot rempli ou soumission quasi instantanée →
      // on fait semblant de réussir (aucune indice pour le robot), rien ne part.
      // Chantier 56 : le bouton mailto du panneau de succès doit rester mort
      // sur ce chemin — le template porte l'adresse réelle depuis le chantier
      // 51, il ne faut pas la livrer au robot dans le DOM du faux succès.
      var hp = form.querySelector("#cf-city");
      if ((hp && hp.value) || (Date.now() - t0) < 2500) {
        if (mailtoA) mailtoA.setAttribute("href", "#");
        form.hidden = true;
        if (head) head.hidden = true;
        if (ok) ok.hidden = false;
        return;
      }
      var secSel = form.querySelector("#cf-sec");
      var topSel = form.querySelector("#cf-top");
      var sizeSel = form.querySelector("#cf-size");
      var whenSel = form.querySelector("#cf-when");
      var secT = (secSel && secSel.selectedIndex > 0) ? secSel.options[secSel.selectedIndex].text : "";
      var topicV = topSel ? topSel.value : "";
      var topicT = (topSel && topSel.selectedIndex >= 0) ? topSel.options[topSel.selectedIndex].text : "";
      var sizeT = (sizeSel && sizeSel.selectedIndex >= 0) ? sizeSel.options[sizeSel.selectedIndex].text : "";
      var whenT = (whenSel && whenSel.selectedIndex >= 0) ? whenSel.options[whenSel.selectedIndex].text : "";
      var subject = topicT + (topicV === "incident" ? " — INCIDENT" : "");
      // Chantier 37 : la soumission part désormais CÔTÉ SERVEUR (/api/lead).
      // Le chemin mailto (client mail du visiteur) reste en second recours.
      // La fonction applique le même anti-spam côté serveur (time-trap +
      // honeypot portés) et répond avec la référence de suivi définitive.
      var lang = document.documentElement.getAttribute("lang");
      var payload = {
        name: val("#cf-name"), email: val("#cf-mail"),
        company: val("#cf-co"), sector: secT, topic: topicV,
        size: (sizeSel && sizeSel.selectedIndex >= 0) ? sizeSel.value : "unknown",
        when: (whenSel && whenSel.selectedIndex >= 0) ? whenSel.value : "explore",
        message: val("#cf-msg"),
        consent: !!(form.querySelector("#cf-ok") && form.querySelector("#cf-ok").checked),
        elapsed_ms: Date.now() - t0,
        locale: lang === "fr" ? "fr" : "en"
      };
      var submitBtn = form.querySelector("[data-cform-submit]");
      var lblSpan = submitBtn ? submitBtn.querySelector("span") : null;
      var lblOld = lblSpan ? lblSpan.textContent : "";
      if (lblSpan) lblSpan.textContent = S.sending || "Sending…";
      if (submitBtn) submitBtn.disabled = true;
      // Chantier 51 suite : un panneau de succès PAR chemin, honnête sur chacun —
      // reçu serveur (titre/texte serveur, bouton mailto réel) ou recours
      // messagerie (titre/texte du recours, messagerie ouverte par mailtoFallback).
      var setOkCopy = function (mode) {
        if (!ok) return;
        var tEl = ok.querySelector("[data-cform-ok-t]");
        var dEl = ok.querySelector("[data-cform-ok-d]");
        if (mode === "fallback") {
          if (tEl && S.ok_fb_t) tEl.textContent = S.ok_fb_t;
          if (dEl && S.ok_fb_d) dEl.textContent = S.ok_fb_d;
        } else {
          if (tEl && S.ok_srv_t) tEl.textContent = S.ok_srv_t;
          if (dEl && S.ok_srv_d) dEl.textContent = S.ok_srv_d;
          // le bouton mailto doit être vivant même sur le chemin serveur
          if (mailtoA) {
            mailtoA.href = "mailto:" + S.mail +
              "?subject=" + encodeURIComponent(subject || "Contact — Harch Security");
            var mSpan = mailtoA.querySelector("span");
            if (mSpan && S.ok_mail) mSpan.textContent = S.ok_mail;
          }
        }
      };
      var finish = function (ref, note, mode) {
        form.hidden = true;
        if (head) head.hidden = true;
        if (ok) ok.hidden = false;
        setOkCopy(mode || "srv");
        var refEl = ok ? ok.querySelector("[data-cform-ref]") : null;
        if (refEl) refEl.textContent = ref;
        var noteEl = ok ? ok.querySelector("[data-cform-note]") : null;
        if (noteEl && note) { noteEl.textContent = note; noteEl.hidden = false; }
      };
      var mailtoFallback = function (ref) {
        var lines = [
          (S.lref || "Reference") + ": " + ref,
          val("#cf-name") ? (S.lname || "Name") + ": " + val("#cf-name") : "",
          val("#cf-mail") ? "E-mail: " + val("#cf-mail") : "",
          val("#cf-co") ? (S.lco || "Company") + ": " + val("#cf-co") : "",
          secT ? (S.lsec || "Sector") + ": " + secT : "",
          sizeT ? (S.lsize || "Team size") + ": " + sizeT : "",
          whenT ? (S.lwhen || "Timeline") + ": " + whenT : "",
          (S.ltopic || "Topic") + ": " + topicT,
          "",
          val("#cf-msg")
        ];
        var href = "mailto:" + S.mail +
          "?subject=" + encodeURIComponent(subject) +
          "&body=" + encodeURIComponent(lines.filter(function (x) { return x !== ""; }).join("\n"));
        if (mailtoA) { mailtoA.href = href; if (mailtoA.querySelector("span")) mailtoA.querySelector("span").textContent = S.mail; else mailtoA.textContent = S.mail; }
        try { window.location.href = href; } catch (err) { /* panel shows the link */ }
      };
      fetch("/api/lead", {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify(payload)
      }).then(function (r) {
        return r.json().then(function (j) { return { ok: r.ok, j: j }; });
      }).then(function (p) {
        if (lblSpan) lblSpan.textContent = lblOld;
        if (submitBtn) submitBtn.disabled = false;
        if (p.ok && p.j && p.j.ok) {
          // parti : référence serveur, note de confirmation, PAS de mailto auto —
          // texte « reçu » + bouton mailto vivant en recours (chantier 51 suite)
          finish(p.j.ref, p.j.note, "srv");
          return;
        }
        // le serveur n'a pas accepté (champ invalide ou spam — ce dernier
        // répond ok:false en 200) : affichage du panneau + mailto en second
        // recours — texte honnête du recours (chantier 51 suite)
        var ref2 = "HS-" + Date.now().toString(36).toUpperCase();
        finish(ref2, "", "fallback");
        mailtoFallback(ref2);
      }).catch(function () {
        // réseau indisponible : panneau + mailto manuel — texte du recours
        if (lblSpan) lblSpan.textContent = lblOld;
        if (submitBtn) submitBtn.disabled = false;
        var ref3 = "HS-" + Date.now().toString(36).toUpperCase();
        finish(ref3, "", "fallback");
        mailtoFallback(ref3);
      });
    });
    form.addEventListener("input", function (e) {
      var t = e.target;
      if (t.closest && t.closest(".is-bad")) setErr(t, "");
    });
    if (copyB) copyB.addEventListener("click", function () {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        var orig = copyB.textContent;
        navigator.clipboard.writeText(S.mail).then(function () {
          copyB.textContent = S.copied || orig;
          setTimeout(function () { copyB.textContent = orig; }, 2200);
        });
      }
    });
  })();

  /* ---------------------------------------------------------------- architecture explorer */
  (function () {
    var root = document.querySelector("[data-arch]");
    if (!root) return;
    var slabs = Array.prototype.slice.call(root.querySelectorAll("[data-arch]"));
    var panels = Array.prototype.slice.call(root.querySelectorAll(".arch-panel"));
    var idx = 0, timer = null, touched = false;
    function go(n, user) {
      idx = (n + slabs.length) % slabs.length;
      slabs.forEach(function (s, i) {
        var on = i === idx;
        s.classList.toggle("is-on", on);
        s.setAttribute("aria-expanded", on ? "true" : "false");
      });
      panels.forEach(function (p, i) { p.hidden = i !== idx; p.classList.toggle("is-on", i === idx); });
      if (user) { touched = true; stop(); }
    }
    function stop() { if (timer) { clearInterval(timer); timer = null; } }
    slabs.forEach(function (s, i) {
      s.addEventListener("click", function () { go(i, true); });
      s.addEventListener("focus", function () { go(i, true); });
    });
    if (!REDUCED && "IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (e.isIntersecting) {
            if (!timer && !touched) timer = setInterval(function () { if (!touched) go(idx + 1); }, 5200);
          } else { stop(); }
        });
      }, { threshold: 0.3 });
      io.observe(root);
      root.addEventListener("keydown", function (e) {
        if (e.key === "ArrowDown" || e.key === "ArrowUp") {
          e.preventDefault(); go(idx + (e.key === "ArrowDown" ? 1 : -1), true);
        }
      });
    }
  })();

  /* ---------------------------------------------------------------- service journey */
  (function () {
    var root = document.querySelector("[data-jr-root]");
    if (!root) return;
    var steps = Array.prototype.slice.call(root.querySelectorAll("[data-jr]"));
    var panels = Array.prototype.slice.call(root.querySelectorAll(".jr-panel"));
    var line = root.querySelector(".jr-line");
    function paint(i) {
      if (line) line.style.width = (((i + 0.5) / steps.length) * 100).toFixed(1) + "%";
    }
    steps.forEach(function (s, i) {
      s.addEventListener("click", function () {
        steps.forEach(function (o, j) {
          o.classList.toggle("is-on", j === i);
          o.classList.toggle("is-done", j < i);
          o.setAttribute("aria-expanded", j === i ? "true" : "false");
        });
        panels.forEach(function (p, j) { p.hidden = j !== i; p.classList.toggle("is-on", j === i); });
        paint(i);
      });
    });
    paint(0);
  })();

  /* ---------------------------------------------------------------- capability explorer + view toggle */
  (function () {
    var root = document.querySelector("[data-xp-root]");
    if (!root) return;
    var rail = Array.prototype.slice.call(root.querySelectorAll("[data-xp]"));
    var panels = Array.prototype.slice.call(root.querySelectorAll(".xp-panel"));
    rail.forEach(function (b, i) {
      b.addEventListener("click", function () {
        rail.forEach(function (o, j) { o.classList.toggle("is-on", j === i); o.setAttribute("aria-expanded", j === i ? "true" : "false"); });
        panels.forEach(function (p, j) { p.hidden = j !== i; p.classList.toggle("is-on", j === i); });
      });
    });
    var tgs = Array.prototype.slice.call(document.querySelectorAll("[data-xp-view]"));
    var views = Array.prototype.slice.call(document.querySelectorAll(".xp-view"));
    function setView(v) {
      tgs.forEach(function (t) {
        var on = t.getAttribute("data-xp-view") === v;
        t.classList.toggle("is-on", on);
        t.setAttribute("aria-selected", on ? "true" : "false");
      });
      views.forEach(function (w) { w.hidden = w.getAttribute("data-view") !== v; });
      if (history && history.replaceState) history.replaceState(null, "", v === "az" ? "#az" : "#explorer");
    }
    tgs.forEach(function (t) { t.addEventListener("click", function () { setView(t.getAttribute("data-xp-view")); }); });
    if (location.hash === "#az") setView("az");
  })();

  /* ---------------------------------------------------------------- solutions filter */
  (function () {
    var pills = Array.prototype.slice.call(document.querySelectorAll("[data-sol-filter]"));
    var grid = document.querySelector("[data-sol-grid]");
    if (!pills.length || !grid) return;
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".sol-card"));
    pills.forEach(function (p) {
      p.addEventListener("click", function () {
        pills.forEach(function (o) { o.classList.remove("is-on"); });
        p.classList.add("is-on");
        var f = p.getAttribute("data-sol-filter");
        cards.forEach(function (c) {
          c.classList.toggle("is-hidden", f !== "all" && c.getAttribute("data-family") !== f);
        });
      });
    });
  })();

  /* ---------------------------------------------------------------- glossary explorer */
  (function () {
    var grid = document.querySelector("[data-gl-grid]");
    if (!grid) return;
    var search = document.querySelector("[data-gl-search]");
    var count = document.querySelector("[data-gl-count]");
    var empty = document.querySelector("[data-gl-empty]");
    var items = Array.prototype.slice.call(grid.querySelectorAll(".gl-item"));
    var cat = "all", letter = "all";
    var base = count ? count.textContent : "";
    function apply() {
      var q = (search && search.value ? search.value.toLowerCase() : "");
      var shown = 0;
      items.forEach(function (it) {
        var okCat = cat === "all" || it.getAttribute("data-gl-cat") === cat;
        var okLet = letter === "all" || it.getAttribute("data-gl-letter") === letter;
        var okQ = !q || it.textContent.toLowerCase().indexOf(q) !== -1;
        var vis = okCat && okLet && okQ;
        it.hidden = !vis;
        if (vis) shown++;
      });
      if (count) count.textContent = base.replace(/^[\d]+/, String(shown));
      if (empty) empty.hidden = shown > 0;
      var letters = document.querySelectorAll("[data-gl-letter]");
      if (letters.length) {
        var avail = {};
        items.forEach(function (it) {
          if ((!q || it.textContent.toLowerCase().indexOf(q) !== -1) && (cat === "all" || it.getAttribute("data-gl-cat") === cat)) avail[it.getAttribute("data-gl-letter")] = 1;
        });
        letters.forEach(function (l) {
          var v = l.getAttribute("data-gl-letter");
          l.classList.toggle("is-off", v !== "all" && !avail[v]);
        });
      }
    }
    Array.prototype.forEach.call(document.querySelectorAll("[data-gl-cat]"), function (c) {
      c.addEventListener("click", function () {
        Array.prototype.forEach.call(document.querySelectorAll("[data-gl-cat]"), function (o) { o.classList.remove("is-on"); });
        c.classList.add("is-on");
        cat = c.getAttribute("data-gl-cat");
        apply();
      });
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-gl-letter]"), function (l) {
      l.addEventListener("click", function () {
        Array.prototype.forEach.call(document.querySelectorAll("[data-gl-letter]"), function (o) { o.classList.remove("is-on"); });
        l.classList.add("is-on");
        letter = l.getAttribute("data-gl-letter");
        apply();
      });
    });
    if (search) search.addEventListener("input", apply);
    var reset = document.querySelector("[data-gl-reset]");
    if (reset) reset.addEventListener("click", function () {
      cat = "all"; letter = "all";
      if (search) search.value = "";
      Array.prototype.forEach.call(document.querySelectorAll("[data-gl-cat]"), function (o) { o.classList.toggle("is-on", o.getAttribute("data-gl-cat") === "all"); });
      Array.prototype.forEach.call(document.querySelectorAll("[data-gl-letter]"), function (o) { o.classList.toggle("is-on", o.getAttribute("data-gl-letter") === "all"); });
      apply();
    });
  })();

  /* ---------------------------------------------------------------- resources library */
  (function () {
    var grid = document.querySelector("[data-lib-grid]");
    if (!grid) return;
    var tabs = Array.prototype.slice.call(document.querySelectorAll("[data-lib]"));
    var search = document.querySelector("[data-lib-search]");
    var count = document.querySelector("[data-lib-count]");
    var empty = document.querySelector("[data-lib-empty]");
    var items = Array.prototype.slice.call(grid.querySelectorAll(".lib-card"));
    var kind = "all";
    var base = count ? count.textContent : "";
    function apply() {
      var q = (search && search.value ? search.value.toLowerCase() : "");
      var shown = 0;
      items.forEach(function (it) {
        var okK = kind === "all" || it.getAttribute("data-lib-kind") === kind;
        var okQ = !q || it.textContent.toLowerCase().indexOf(q) !== -1;
        var vis = okK && okQ;
        it.classList.toggle("is-off", !vis);
        if (vis) shown++;
      });
      if (count) count.textContent = base.replace(/^[\d]+/, String(shown));
      if (empty) empty.hidden = shown > 0;
    }
    tabs.forEach(function (t) {
      t.addEventListener("click", function () {
        tabs.forEach(function (o) { o.classList.remove("is-on"); });
        t.classList.add("is-on");
        kind = t.getAttribute("data-lib");
        apply();
      });
    });
    if (search) search.addEventListener("input", apply);
  })();

  /* ---------------------------------------------------------------- sticky TOC (detail pages) */
  (function () {
    var main = document.getElementById("main");
    if (!main) return;
    var crumbs = document.querySelectorAll(".breadcrumb li");
    if (crumbs.length < 3) return;
    var hs = Array.prototype.slice.call(main.querySelectorAll(".section h2"));
    if (hs.length < 3) return;
    /* CHANTIER 122 : le sommaire flottant est un outil de LECTURE (pages de
       contenu). Les écrans d'application noindex (Compte Recensement :
       /account, /account/estate) l'excluent — mesuré au DOM, il recouvrait
       les boutons Re-scan/Remove des premières lignes du tableau du parc
       (nav.toc ∩ boutons = 54×28 px, capture en-estate-drawer-d). */
    var robots = document.querySelector('meta[name="robots"]');
    if (robots && /noindex/.test(robots.getAttribute("content") || "")) return;
    var toc = document.createElement("nav");
    toc.className = "toc";
    toc.setAttribute("aria-label", "Sections");
    var head = document.createElement("p");
    head.className = "toc-h";
    toc.appendChild(head);
    var links = [];
    hs.forEach(function (h, i) {
      if (!h.textContent.trim()) return;
      var sec = h.closest("section");
      if (!sec) return;
      if (!sec.id) sec.id = "sec-" + i;
      var a = document.createElement("a");
      a.href = "#" + sec.id;
      a.textContent = h.textContent;
      a.addEventListener("click", function (e) {
        e.preventDefault();
        sec.scrollIntoView({ behavior: REDUCED ? "auto" : "smooth", block: "start" });
      });
      toc.appendChild(a);
      links.push({ a: a, sec: sec });
    });
    if (links.length < 3) return;
    document.body.appendChild(toc);
    /* chantier 117 : le sommaire flottant (fixe, centré à droite) recouvrait
       la couverture de l'article au premier écran — il n'apparaît que quand
       son bord haut franchit la première section de lecture. */
    function vis() {
      var topEdge = (window.innerHeight - toc.offsetHeight) / 2;
      toc.classList.toggle("has-toc", window.scrollY + topEdge >= links[0].sec.offsetTop);
    }
    window.addEventListener("scroll", vis, { passive: true });
    vis();
    function spy() {
      var y = window.scrollY + 170, cur = 0;
      links.forEach(function (l, i) { if (l.sec.offsetTop <= y) cur = i; });
      links.forEach(function (l, i) { l.a.classList.toggle("is-on", i === cur); });
    }
    window.addEventListener("scroll", spy, { passive: true });
    spy();
  })();

  /* ---------------------------------------------------------------- tooltips */
  (function () {
    var tips = Array.prototype.slice.call(document.querySelectorAll("[data-tip]"));
    if (!tips.length) return;
    var box = document.createElement("div");
    box.className = "tipbox";
    box.setAttribute("role", "tooltip");
    document.body.appendChild(box);
    function show(el) {
      box.textContent = el.getAttribute("data-tip");
      box.classList.add("show");
      var r = el.getBoundingClientRect();
      var bw = box.offsetWidth, bh = box.offsetHeight;
      var x = Math.min(Math.max(10, r.left + r.width / 2 - bw / 2), window.innerWidth - bw - 10);
      var y = r.top - bh - 10;
      if (y < 8) y = r.bottom + 10;
      box.style.left = x + "px";
      box.style.top = y + "px";
    }
    function hide() { box.classList.remove("show"); }
    tips.forEach(function (el) {
      el.addEventListener("mouseenter", function () { show(el); });
      el.addEventListener("focus", function () { show(el); });
      el.addEventListener("mouseleave", hide);
      el.addEventListener("blur", hide);
    });
  })();

  /* ---------------------------------------------------------------- progress + back-to-top */
  (function () {
    var bar = document.querySelector("[data-progress]");
    var top = document.querySelector("[data-to-top]");
    var ticking = false;
    function onScroll() {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        var h = docEl.scrollHeight - window.innerHeight;
        if (bar) bar.style.width = (h > 0 ? (window.scrollY / h) * 100 : 0) + "%";
        if (top) {
          /* chantier 106 : le bouton était mort — le CSS ne l'affiche que via
             .is-on (opacité), jamais togglé ; hidden seul ne suffit pas. */
          var showTop = window.scrollY > 640;
          top.hidden = !showTop;
          top.classList.toggle("is-on", showTop);
        }
        ticking = false;
      });
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    if (top) top.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: REDUCED ? "auto" : "smooth" });
    });
  })();
})();

/* ================================================================ v17 FILM+ */
(function () {
  "use strict";
  var REDUCED = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var HOVERABLE = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

/* ================================================================ v17 FILM
   Real footage layer (Pexels License — no AI imagery). Poster first, video
   source attached only when the layer enters the viewport; paused when off
   screen or when the tab is hidden. Reduced motion keeps the poster still. */
(function () {
  if (document.querySelector(".scroll-progress")) return;
  var bar = document.createElement("div");
  bar.className = "scroll-progress";
  bar.setAttribute("aria-hidden", "true");
  document.body.appendChild(bar);
  var update = function () {
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    var p = max > 0 ? h.scrollTop / max : 0;
    bar.style.transform = "scaleX(" + p + ")";
  };
  window.addEventListener("scroll", update, { passive: true });
  window.addEventListener("resize", update);
  update();
})();

/* ================================================================ MAGNETIC CTAs */
(function () {
  if (!HOVERABLE || REDUCED) return;
  var cta = document.querySelector(".hero .btn-primary, .hero-cta .btn-primary, .page-hero .btn-primary");
  if (!cta) return;
  Array.prototype.forEach.call(
    document.querySelectorAll(".hero .btn-primary, .page-hero .btn-primary"), function (b) {
      b.setAttribute("data-magnetic", "");
      b.addEventListener("mousemove", function (e) {
        var r = b.getBoundingClientRect();
        var x = (e.clientX - r.left - r.width / 2) / (r.width / 2);
        var y = (e.clientY - r.top - r.height / 2) / (r.height / 2);
        b.style.setProperty("--mx", (x * 7).toFixed(1) + "px");
        b.style.setProperty("--my", (y * 5).toFixed(1) + "px");
      });
      b.addEventListener("mouseleave", function () {
        b.style.setProperty("--mx", "0px"); b.style.setProperty("--my", "0px");
      });
    });
})();

/* ================================================================ HERO ART TILT */
(function () {
  if (!HOVERABLE || REDUCED) return;
  var art = document.querySelector(".page-hero-art");
  if (!art) return;
  var host = art.closest(".page-hero") || art;
  art.setAttribute("data-tilt", "");
  host.addEventListener("mousemove", function (e) {
    var r = host.getBoundingClientRect();
    var x = (e.clientX - r.left) / r.width - 0.5;
    var y = (e.clientY - r.top) / r.height - 0.5;
    art.classList.add("is-tilting");
    art.style.transform = "perspective(900px) rotateY(" + (x * 5).toFixed(2) + "deg) rotateX(" + (-y * 4).toFixed(2) + "deg)";
  });
  host.addEventListener("mouseleave", function () {
    art.classList.remove("is-tilting");
    art.style.transform = "";
  });
})();

/* ================================================================ STAGGERED CARD REVEALS */
(function () {
  var grids = Array.prototype.slice.call(document.querySelectorAll(".grid.cards"));
  if (!grids.length) return;
  if (REDUCED || !("IntersectionObserver" in window)) {
    grids.forEach(function (g) { g.classList.add("reveal-stagger", "is-in"); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
    });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });
  grids.forEach(function (g) {
    g.classList.add("reveal-stagger");
    io.observe(g);
  });
  setTimeout(function () { grids.forEach(function (g) { g.classList.add("is-in"); }); }, 2400);
})();
})();

/* ================================================================ v18 MICRO-INTERACTION LAYER
   Magnetic CTAs, card tilt + cursor shine, smooth FAQ, hover mega-menu,
   "/" search shortcut, copy toast, hero headline stagger.
   Reduced-motion aware, desktop-only where pointer-dependent. */
(function () {
  var REDUCED = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var HOVERABLE = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  var FINE = HOVERABLE && !REDUCED;

  /* -- magnetic CTAs -------------------------------------------------- */
  (function () {
    if (!FINE) return;
    var btns = document.querySelectorAll(".btn");
    if (!btns.length) return;
    Array.prototype.forEach.call(btns, function (b) {
      b.addEventListener("mousemove", function (e) {
        var r = b.getBoundingClientRect();
        var x = (e.clientX - r.left - r.width / 2) / (r.width / 2);
        var y = (e.clientY - r.top - r.height / 2) / (r.height / 2);
        b.style.setProperty("--mag-x", (x * 5).toFixed(2) + "px");
        b.style.setProperty("--mag-y", (y * 4).toFixed(2) + "px");
        b.classList.add("is-magnetic");
      });
      b.addEventListener("mouseleave", function () {
        b.classList.remove("is-magnetic");
      });
    });
  })();

  /* -- card tilt + cursor shine ---------------------------------------- */
  (function () {
    if (!FINE) return;
    var cards = document.querySelectorAll(".grid.cards > .card");
    if (!cards.length) return;
    Array.prototype.forEach.call(cards, function (c) {
      c.addEventListener("pointermove", function (e) {
        var r = c.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width;
        var y = (e.clientY - r.top) / r.height;
        c.style.setProperty("--mx", (x * 100).toFixed(1) + "%");
        c.style.setProperty("--my", (y * 100).toFixed(1) + "%");
        var ty = ((y - 0.5) * -2.4).toFixed(2);
        var tx = ((x - 0.5) * 3.2).toFixed(2);
        c.style.setProperty("--rx", tx + "deg");
        c.style.setProperty("--ry", ty + "deg");
        c.classList.add("is-tilt");
      });
      c.addEventListener("pointerleave", function () {
        c.classList.remove("is-tilt");
      });
    });
  })();

  /* -- smooth FAQ accordion -------------------------------------------- */
  (function () {
    var items = document.querySelectorAll("details.faq-item");
    if (!items.length || REDUCED) return;
    Array.prototype.forEach.call(items, function (d) {
      var a = d.querySelector(".faq-a");
      if (!a) return;
      a.style.display = "grid";
      a.style.gridTemplateRows = "0fr";
      a.style.overflow = "hidden";
      d.addEventListener("toggle", function () {
        a.style.transition = "grid-template-rows .28s cubic-bezier(.2,.7,.2,1)";
        a.style.gridTemplateRows = d.open ? "1fr" : "0fr";
        d.classList.toggle("is-open", !!d.open);
      });
    });
  })();

  /* -- hover mega-menu : module historique supprimé (v23 pass 11) -------
     Doublait le module nav principal (mouseleave/outside-closer document
     mouseover) et fermait le mega ouvert au repos sur /products (SCR-003). */

  /* -- "/" focuses search ----------------------------------------------- */
  (function () {
    document.addEventListener("keydown", function (e) {
      if (e.key !== "/" || e.ctrlKey || e.metaKey || e.altKey) return;
      var t = e.target;
      if (t && (t.tagName === "INPUT" || t.tagName === "TEXTAREA" || t.isContentEditable)) return;
      var btn = document.querySelector("[data-search-open]");
      if (btn) { e.preventDefault(); btn.click(); }
    });
  })();

  /* -- global copy toast ------------------------------------------------- */
  (function () {
    var zone = document.querySelector("[data-copy]");
    if (!zone) return;
    var box = document.createElement("div");
    box.className = "toast";
    box.setAttribute("role", "status");
    box.setAttribute("aria-live", "polite");
    box.textContent = "Copied";
    document.body.appendChild(box);
    var timer = null;
    document.addEventListener("click", function (e) {
      var el = e.target.closest("[data-copy]");
      if (!el) return;
      var val = el.getAttribute("data-copy") || el.textContent.trim();
      if (!val || !navigator.clipboard) return;
      navigator.clipboard.writeText(val).then(function () {
        box.classList.add("is-on");
        clearTimeout(timer);
        timer = setTimeout(function () { box.classList.remove("is-on"); }, 1600);
      });
    });
  })();

  /* -- hero headline stagger ---------------------------------------------- */
  (function () {
    if (REDUCED) return;
    var h = document.querySelector(".hero-home");
    if (!h) return;
    requestAnimationFrame(function () { h.classList.add("hero-go"); });
  })();

  /* -- page-hero eyebrow/title entrance ----------------------------------- */
  (function () {
    if (REDUCED) return;
    var h = document.querySelector(".page-hero");
    if (!h) return;
    requestAnimationFrame(function () { h.classList.add("hero-go"); });
  })();

  /* -- rail carousel: keyboard arrows ----------------------------------------- */
  (function () {
    var rail = document.querySelector("[data-rail]");
    if (!rail) return;
    rail.setAttribute("tabindex", "0");
    rail.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
        var nxt = document.querySelector("[data-rail-next]");
        var prv = document.querySelector("[data-rail-prev]");
        if (!nxt || !prv) return;
        e.preventDefault();
        (e.key === "ArrowRight" ? nxt : prv).click();
      }
    });
  })();
})();

/* ================================================================ v18 WIDGET LAYER
   Sector matrix (industries), engagement estimator (pricing),
   blog category filter + search. No dependencies. */

/* -- sector matrix ------------------------------------------------------ */
(function () {
  var chips = document.querySelectorAll("[data-sec-chips] [data-sec]");
  if (!chips.length) return;
  var panes = document.querySelectorAll("[data-sec-pane]");
  function pick(slug) {
    Array.prototype.forEach.call(chips, function (c) {
      var on = c.getAttribute("data-sec") === slug;
      c.classList.toggle("is-on", on);
      c.setAttribute("aria-pressed", on ? "true" : "false");
    });
    Array.prototype.forEach.call(panes, function (p) {
      var on = p.getAttribute("data-sec-pane") === slug;
      p.classList.toggle("is-on", on);
      p.hidden = !on;
    });
  }
  Array.prototype.forEach.call(chips, function (c) {
    c.addEventListener("click", function () { pick(c.getAttribute("data-sec")); });
  });
  panes && panes[0] && pick(panes[0].getAttribute("data-sec-pane"));
})();

/* -- engagement estimator ----------------------------------------------- */
(function () {
  var box = document.querySelector("[data-est]");
  if (!box) return;
  var data;
  try { data = JSON.parse(box.getAttribute("data-est")); }
  catch (e) { return; }
  var sel = [null, null, null];
  var chips = box.querySelectorAll("[data-est-q]");
  var hint = box.querySelector("[data-est-hint]");
  var out = box.querySelector("[data-est-out]");
  var modelEl = box.querySelector("[data-est-model]");
  var descEl = box.querySelector("[data-est-desc]");
  function render() {
    if (sel[0] === null || sel[1] === null || sel[2] === null) return;
    var estate = sel[0], cov = sel[1], prio = sel[2];
    var key;
    if (prio === 0) key = "p";
    else if (prio === 2) key = (estate === 2) ? "mr" : "r";
    else key = (cov === 2 || estate === 2) ? "mr" : "m";
    var m = data[key];
    if (!m) return;
    modelEl.textContent = m[0];
    descEl.textContent = m[1];
    out.hidden = false;
    hint.hidden = true;
    out.classList.remove("pop"); void out.offsetWidth; out.classList.add("pop");
  }
  Array.prototype.forEach.call(chips, function (c) {
    c.addEventListener("click", function () {
      var g = +c.getAttribute("data-est-q");
      sel[g] = +c.getAttribute("data-est-v");
      Array.prototype.forEach.call(box.querySelectorAll('[data-est-q="' + g + '"]'), function (o) {
        var on = o === c;
        o.classList.toggle("is-on", on);
        o.setAttribute("aria-pressed", on ? "true" : "false");
      });
      render();
    });
  });
  var reset = box.querySelector("[data-est-reset]");
  if (reset) reset.addEventListener("click", function () {
    sel = [null, null, null];
    Array.prototype.forEach.call(chips, function (c) {
      c.classList.remove("is-on");
      c.setAttribute("aria-pressed", "false");
    });
    out.hidden = true;
    if (hint) hint.hidden = false;
  });
  /* pre-seed the most requested profile so the estimator visibly computes */
  try {
    [1, 2, 1].forEach(function (v, g) {
      var c = box.querySelector('[data-est-q="' + g + '"][data-est-v="' + v + '"]');
      if (!c) return;
      c.classList.add("is-on");
      c.setAttribute("aria-pressed", "true");
      sel[g] = v;
    });
    render();
    if (hint) hint.hidden = true;
  } catch (e) { /* neutral */ }
})();

/* -- blog filter ---------------------------------------------------------- */
(function () {
  var grid = document.querySelector("[data-blog-grid]");
  if (!grid) return;
  var chips = document.querySelectorAll("[data-blog-cat]");
  var input = document.querySelector("[data-blog-q]");
  var nEl = document.querySelector("[data-blog-n]");
  var empty = document.querySelector("[data-blog-empty]");
  var cards = Array.prototype.slice.call(grid.querySelectorAll("[data-cat]"));
  var cat = "all", q = "";
  var nFmt = (nEl && nEl.textContent) || "";
  var total = cards.length;
  function apply() {
    var shown = 0;
    cards.forEach(function (c) {
      var okCat = cat === "all" || c.getAttribute("data-cat") === cat || c.getAttribute("data-cat") === "all";
      var okQ = !q || (c.getAttribute("data-q") || "").indexOf(q) !== -1;
      var on = okCat && okQ;
      c.style.display = on ? "" : "none";
      if (on) shown++;
    });
    if (nEl) nEl.textContent = shown + " / " + total + (nFmt.indexOf("article") !== -1 ? " articles" : " articles");
    if (empty) empty.hidden = shown !== 0;
  }
  Array.prototype.forEach.call(chips, function (c) {
    c.addEventListener("click", function () {
      cat = c.getAttribute("data-blog-cat");
      Array.prototype.forEach.call(chips, function (o) {
        var on = o === c;
        o.classList.toggle("is-on", on);
        o.setAttribute("aria-pressed", on ? "true" : "false");
      });
      apply();
    });
  });
  if (input) input.addEventListener("input", function () {
    q = input.value.trim().toLowerCase();
    apply();
  });
  var reset = document.querySelector("[data-blog-reset]");
  if (reset) reset.addEventListener("click", function () {
    cat = "all"; q = ""; if (input) input.value = "";
    Array.prototype.forEach.call(chips, function (o) {
      var on = o.getAttribute("data-blog-cat") === "all";
      o.classList.toggle("is-on", on);
      o.setAttribute("aria-pressed", on ? "true" : "false");
    });
    apply();
  });
})();

/* ================================================================ v17 FILM LAYER (chantier 63)
   Real footage layer: poster first, video source attached only when the
   layer enters the viewport; paused when off screen or when the tab is
   hidden. Reduced motion keeps the poster still. The visual identity is
   untouched — the video simply starts when the visitor approaches it. */
(function () {
  var vids = Array.prototype.slice.call(document.querySelectorAll("video[data-ambient-src]"));
  if (!vids.length) return;
  var REDUCED = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var saveData = navigator.connection && navigator.connection.saveData;

  function start(v) {
    if (v.__started) return;
    v.__started = true;
    if (REDUCED || saveData) return;           // poster statique (économie/motion réduit)
    var s = document.createElement("source");
    s.setAttribute("src", v.getAttribute("data-ambient-src"));
    v.appendChild(s);
    v.load();
    var p = v.play();
    if (p && p.catch) p.catch(function () {}); // autoplay policy : poster reste
  }

  if (!("IntersectionObserver" in window)) {
    vids.forEach(start);                       // vieux navigateurs : comportement d'avant
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      var v = e.target;
      if (e.isIntersecting) { start(v); }
      else if (v.__started && !v.paused) { v.pause(); }  // hors écran : on ne brûle pas de CPU
    });
  }, { rootMargin: "0px 0px 25% 0px", threshold: 0.05 });
  vids.forEach(function (v) {
    io.observe(v);
    document.addEventListener("visibilitychange", function () {
      if (document.hidden && v.__started && !v.paused) v.pause();
    });
  });
})();

/* =========================================================================
   CHANTIER 84 — modules M1/M2 de /platform (v25-modules.md)
   Contrat : lecture SEULE des octets figés à la build (fiches pré-rendues
   pour M1 — l'interaction bascule la visibilité ; JSON inline compact pour
   M2 — le SVG est une PRÉSENTATION des chemins enregistrés, pas une
   simulation). Zéro appel réseau, zéro écriture.
   ========================================================================= */
(function () {
  "use strict";

  /* ---------- M1 — CBOM Explorer : bascule de fiches pré-rendues --------- */
  var m1 = document.querySelector('[data-module="m1"]');
  if (m1) {
    var list = m1.querySelector("[data-m1-list]");
    if (list) {
      list.addEventListener("click", function (e) {
        var btn = e.target.closest("button[data-m1-asset]");
        if (!btn) return;
        var idx = btn.getAttribute("data-m1-asset");
        list.querySelectorAll("button[data-m1-asset]").forEach(function (b) {
          b.setAttribute("aria-pressed", b === btn ? "true" : "false");
        });
        m1.querySelectorAll("[data-m1-set]").forEach(function (s) {
          s.hidden = s.getAttribute("data-m1-set") !== idx;
        });
      });
    }
  }

  /* ---------- M2 — Dependency Path Walker : SVG de chemins enregistrés -- */
  var m2 = document.querySelector('[data-module="m2"]');
  if (m2) {
    var src = null;
    try { src = JSON.parse(document.getElementById("m2-data").textContent); }
    catch (err) { src = null; }
    if (!src) return;
    var NS = "http://www.w3.org/2000/svg";
    var sel = m2.querySelector("[data-m2-select]");
    var svg = m2.querySelector("[data-m2-svg]");
    var rail = m2.querySelector("[data-m2-rail]");
    var hideInf = m2.querySelector("[data-m2-hide-inferred]");
    var proof = m2.querySelector("[data-m2-proof]");
    var edgePool = [];
    var showAll = false; /* v115 : rail plafonné à 8 chemins tant que « tout afficher » n'est pas cliqué */
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    // tables de jetons (détokenisation : les mêmes octets de l'artefact)
    var N = src.nodes, ST = src.states, EV = src.evs, SRC = src.srcs, P = src.paths;
    svg.classList.add("is-live");

    /* chantier 85 — panneau de preuve : l'arête cliquée cite son id de
       relation, ses extrémités, son état et son evidence (le saut
       enregistré). Aucune donnée fabriquée : tout vient des jetons. */
    function fillProof(e) {
      if (!proof || !e) return;
      proof.hidden = false;
      proof.innerHTML =
        '<p class="m2-proof-t">' + proof.getAttribute("data-l-t") + '</p>' +
        '<dl><dt>' + proof.getAttribute("data-l-rel") + '</dt><dd><b>' + e.rel + '</b></dd>' +
        '<dt>' + proof.getAttribute("data-l-ep") + '</dt><dd>' + e.from + ' → ' + e.to + '</dd>' +
        '<dt>' + proof.getAttribute("data-l-st") + '</dt><dd><span class="hop-state hop-state--' + e.state + '">' + e.state + '</span></dd>' +
        '<dt>' + proof.getAttribute("data-l-ev") + '</dt><dd>' + (e.ev || '—') + '</dd></dl>';
    }
    function highlightLine(idx) {
      svg.querySelectorAll("line").forEach(function (l) {
        l.classList.toggle("mod-edge--on", l.getAttribute("data-e") === String(idx));
      });
    }
    function showProofByPool(idx) {
      fillProof(edgePool[idx]);
      highlightLine(idx);
    }

    function el(tag, attrs) {
      var n = document.createElementNS(NS, tag);
      for (var k in attrs) { n.setAttribute(k, attrs[k]); }
      return n;
    }
    function shorten(id) {
      id = String(id || "");
      return id.length > 14 ? id.slice(0, 8) + "…" + id.slice(-4) : id;
    }
    // chemins d'une source (index de jeton de source)
    function pathsOf(si) {
      return P.filter(function (p) { return p[0] === si; });
    }
    // nœuds = source + tous les atteints ; niveaux = index de saut
    function draw(si, activePath) {
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      edgePool.length = 0;
      var ps = pathsOf(si);
      if (!ps.length) return;
      var levels = {}, nodes = {}, edges = [];
      function nodeAt(idx, lvl) {
        var id = N[idx];
        if (!nodes[id]) { nodes[id] = { id: id, lvl: lvl }; }
        else if (lvl < nodes[id].lvl) { nodes[id].lvl = lvl; }
        levels[nodes[id].lvl] = true;
      }
      nodeAt(si, 0);
      ps.forEach(function (p) {
        var hops = p[4] || [];
        hops.forEach(function (h, i) {
          nodeAt(h[0], i + 1); nodeAt(h[3], i + 2);
          edges.push({ from: h[0], to: h[3], rel: h[1], state: ST[h[2]], ev: EV[h[4]],
                       on: p === activePath });
        });
      });
      var lvls = Object.keys(levels).map(Number).sort(function (a, b) { return a - b; });
      var W = 640, colW = Math.min(150, (W - 40) / Math.max(lvls.length, 1));
      var perLvl = {};
      Object.keys(nodes).forEach(function (k) {
        var n = nodes[k]; perLvl[n.lvl] = (perLvl[n.lvl] || 0) + 1;
      });
      var yIdx = {};
      /* v115 : hauteur dynamique — avant, rows = min(perLvl, 8) faisait
         empiler 3 nœuds par rangée dès qu'un niveau dépassait 8 nœuds
         (chevauchement de labels mesuré par le VLM). Une rangée par nœud,
         hauteur qui suit, plus aucun empilement. */
      var maxRows = Math.max.apply(null, Object.keys(perLvl).map(function (k) { return perLvl[k]; }));
      var H = Math.max(240, maxRows * 26 + 36), pad = 18;
      svg.setAttribute("viewBox", "0 0 " + W + " " + H);
      Object.keys(nodes).forEach(function (k) {
        var n = nodes[k];
        var x = 30 + lvls.indexOf(n.lvl) * colW;
        var rows = perLvl[n.lvl] || 1;
        var rowH = (H - 2 * pad) / Math.max(rows, 1);
        yIdx[n.lvl] = (yIdx[n.lvl] === undefined ? 0 : yIdx[n.lvl] + 1);
        var row = yIdx[n.lvl] % rows;
        n.x = x; n.y = pad + row * rowH + rowH / 2;
      });
      // arêtes d'abord (dessous) — chaque ligne porte l'index de sa preuve
      edges.forEach(function (e) {
        var a = nodes[N[e.from]], b = nodes[N[e.to]];
        if (!a || !b) return;
        var line = el("line", {
          x1: a.x + 8, y1: a.y, x2: b.x - 8, y2: b.y,
          class: "mod-edge" + (e.state === "confirmed" ? " mod-edge--confirmed" : "")
                 + (e.on ? " mod-edge--on" : "")
        });
        line.setAttribute("data-rel", e.rel);
        line.setAttribute("data-e", String(edgePool.length));
        edgePool.push({ rel: e.rel, from: N[e.from], to: N[e.to], state: e.state, ev: e.ev });
        svg.appendChild(line);
      });
      // nœuds
      Object.keys(nodes).forEach(function (k) {
        var n = nodes[k];
        var g = el("g", { "data-n": n.id });
        var r = el("rect", { x: n.x - 8, y: n.y - 9, width: 8, height: 18,
                             rx: 3, class: "mod-node" + (n.id === N[si] ? " mod-node--src" : "") });
        var t = el("text", { x: n.x + 6, y: n.y + 4, class: "mod-node-lbl" });
        t.textContent = shorten(n.id);
        /* v115 : tooltip natif SVG — le libellé raccourci garde l'identité
           complet au survol (allégation VLM « libellés tronqués illisibles »). */
        var tip = document.createElementNS("http://www.w3.org/2000/svg", "title");
        tip.textContent = n.id;
        g.appendChild(tip);
        g.appendChild(r); g.appendChild(t);
        svg.appendChild(g);
      });
    }
    // rail : liste des chemins (boutons) + hops du chemin actif
    // chantier 85 — chaque saut est un BOUTON : clic → preuve de l'arête
    // (relation id, extrémités, état, evidence) dans le panneau dédié.
    function renderRail(si) {
      var ps = pathsOf(si);
      var html = [];
      /* v115 : plafond d'affichage — au-delà de 8 chemins, le rail se replie
         derrière « tout afficher » (le mur de ~35 lignes identiques tue la
         lecture ; l'information reste à un clic). */
      var CAP = 8;
      var shown = ps.length > CAP && !showAll ? ps.slice(0, CAP) : ps;
      shown.forEach(function (p, i) {
        var hops = p[4] || [];
        var hopsHtml = hops.map(function (h) {
          return '<li><button type="button" data-m2-hop="' + h[1] + '|' + N[h[0]] + '|' + N[h[3]] + '">'
               + '<span class="hop-state hop-state--' + ST[h[2]] + '">' + ST[h[2]] + '</span> '
               + '<b>' + h[1] + '</b> ' + N[h[0]] + ' → ' + N[h[3]]
               + (EV[h[4]] ? ' <span style="opacity:.65">· ' + EV[h[4]] + '</span>' : '') + '</button></li>';
        }).join("");
        /* v115 : chaque rangée porte sa CIBLE — des rangées « depth 2 ·
           confirmed · inferred hops 0 » identiques étaient lues comme du
           remplissage ; la destination réelle différencie chaque chemin. */
        var tgt = hops.length ? N[hops[hops.length - 1][3]] : N[p[0]];
        tgt = String(tgt || "").split("/").pop();
        html.push(
          '<div class="mod-path" data-m2-path="' + i + '">'
          + '<button type="button" data-m2-pick="' + i + '">'
          + '<span class="mod-path-k">path ' + (i + 1) + '</span>'
          + '<span>depth ' + p[2] + ' · ' + ST[p[1]] + ' · ' + hops.length + ' hop' + (hops.length > 1 ? 's' : '') + ' · → ' + tgt + '</span></button>'
          + '<ol class="mod-rail-hops"' + (i === 0 ? "" : " hidden") + '>' + hopsHtml + '</ol>'
          + '</div>');
      });
      if (ps.length > CAP && !showAll) {
        html.push('<button type="button" class="mod-rail-more" data-m2-show-all">'
                 + (ps.length - CAP) + ' more path' + (ps.length - CAP > 1 ? 's' : '')
                 + ' — show all ' + ps.length + '</button>');
      }
      rail.innerHTML = html.join("");
      var moreBtn = rail.querySelector("[data-m2-show-all]");
      if (moreBtn) moreBtn.addEventListener("click", function () {
        showAll = true; renderRail(si);
        var first = rail.querySelector(".mod-path");
        if (first) { first.querySelector(".mod-rail-hops").hidden = false; first.classList.add("is-on"); }
      });
      rail.querySelectorAll("[data-m2-pick]").forEach(function (b) {
        b.addEventListener("click", function () {
          var i = +b.getAttribute("data-m2-pick");
          rail.querySelectorAll(".mod-path").forEach(function (d, j) {
            d.querySelector(".mod-rail-hops").hidden = j !== i;
            d.classList.toggle("is-on", j === i);
          });
          draw(si, ps[i]);
        });
      });
    }

    /* chantier 85 — clic d'ARÊTE sur la carte → preuve ; clic de NŒUD source
       → relance du parcours depuis lui (les nœuds non-sources sont refusés
       avec le message enregistré — jamais de simulation). */
    svg.addEventListener("click", function (ev) {
      var t = ev.target;
      if (t && t.getAttribute && t.getAttribute("data-e") !== null && t.tagName === "line") {
        showProofByPool(+t.getAttribute("data-e"));
        return;
      }
      var g = t && t.closest && t.closest("g[data-n]");
      if (g) {
        var id = g.getAttribute("data-n");
        var tok = N.indexOf(id);
        var pos = SRC.indexOf(tok);
        if (tok >= 0 && pos >= 0) {
          sel.value = String(pos);
          onChange();
        } else if (proof) {
          proof.hidden = false;
          proof.innerHTML = '<p class="m2-proof-t">' + proof.getAttribute("data-l-nosrc") + '</p>';
        }
      }
    });
    /* chantier 85 — clic d'un saut du rail → preuve de l'arête
       correspondante (délégation UNIQUE, hors renderRail). */
    rail.addEventListener("click", function (ev) {
      var btn = ev.target.closest("button[data-m2-hop]");
      if (!btn) return;
      var parts = btn.getAttribute("data-m2-hop").split("|");
      for (var k = 0; k < edgePool.length; k++) {
        if (edgePool[k].rel === parts[0] && edgePool[k].from === parts[1]
            && edgePool[k].to === parts[2]) { showProofByPool(k); return; }
      }
    });
    function onChange() {
      var si = SRC[+sel.value];
      showAll = false; /* v115 : changement de source → le plafond du rail se réapplique */
      draw(si, pathsOf(si)[0]);
      renderRail(si);
    }
    sel.addEventListener("change", onChange);
    onChange();
    if (hideInf) {
      hideInf.addEventListener("change", function () {
        svg.classList.toggle("hide-inferred", hideInf.checked);
      });
    }
  }
})();

/* ==========================================================================
   CHANTIER 85 — Interactive Product Experience (v25-modules, enrichissement)
   M3 : replay du cas fondateur ec-null (6 étapes réelles pré-rendues, reset).
   M4 : fiches de packages pré-rendues + filtre readiness.
   M1 : dataset lab 87 actifs — filtre par classe + recherche.
   Règle : les interactions modifient l'état affiché de la démonstration en
   basculant des panneaux PRÉ-RENDUS par la build — zéro rendu client, zéro
   donnée fabriquée, dégradation sans JS = contenu équivalent visible.
   ========================================================================= */
(function () {
  "use strict";

  /* ---------- M3 — Governed Approval Flow : replay pas à pas ---------- */
  var m3 = document.querySelector('[data-module="m3"]');
  if (m3) {
    var stages = m3.querySelectorAll("[data-m3-stage]");
    if (stages.length) {
      var dots = m3.querySelectorAll("[data-m3-dot]");
      var count = m3.querySelector("[data-m3-count]");
      var prev = m3.querySelector("[data-m3-prev]");
      var next = m3.querySelector("[data-m3-next]");
      var reset = m3.querySelector("[data-m3-reset]");
      var pat = count ? (count.getAttribute("data-pattern") || "") : "";
      var i = 0;

      function show(n) {
        i = Math.max(0, Math.min(stages.length - 1, n));
        stages.forEach(function (s, j) { s.hidden = j !== i; });
        dots.forEach(function (d, j) {
          d.setAttribute("aria-pressed", j === i ? "true" : "false");
          d.classList.toggle("is-on", j === i);
        });
        if (count) count.textContent = pat.replace("%d", String(i + 1));
        if (prev) prev.disabled = i === 0;
        if (next) next.disabled = i === stages.length - 1;
      }

      if (prev) prev.addEventListener("click", function () { show(i - 1); });
      if (next) next.addEventListener("click", function () { show(i + 1); });
      if (reset) reset.addEventListener("click", function () { show(0); });
      dots.forEach(function (d) {
        d.addEventListener("click", function () { show(+d.getAttribute("data-m3-dot")); });
      });
      show(0);
    }
  }
})();

(function () {
  "use strict";

  /* ---------- M4 — Migration Sequencer : fiche + filtre readiness ----- */
  var m4 = document.querySelector('[data-module="m4"]');
  if (m4) {
    var cards = m4.querySelectorAll("[data-m4-card]");
    var sheets = m4.querySelectorAll("[data-m4-sheet-for]");
    var chips = m4.querySelectorAll("[data-m4-filter]");
    var cur = null;

    function selectCard(btn) {
      var gp = btn.getAttribute("data-m4-card");
      cards.forEach(function (c) {
        c.setAttribute("aria-pressed", c === btn ? "true" : "false");
      });
      sheets.forEach(function (s) {
        s.hidden = s.getAttribute("data-m4-sheet-for") !== gp;
      });
      cur = gp;
    }

    function applyFilter(f) {
      chips.forEach(function (c) {
        c.setAttribute("aria-pressed", c.getAttribute("data-m4-filter") === f
                       ? "true" : "false");
      });
      cards.forEach(function (c) {
        c.hidden = f !== "all" && c.getAttribute("data-m4-cls") !== f;
      });
      var curBtn = null;
      cards.forEach(function (c) {
        if (c.getAttribute("data-m4-card") === cur && !c.hidden) curBtn = c;
      });
      if (!curBtn) {
        for (var j = 0; j < cards.length; j++) {
          if (!cards[j].hidden) { curBtn = cards[j]; break; }
        }
      }
      if (curBtn) selectCard(curBtn);
    }

    cards.forEach(function (c) {
      c.addEventListener("click", function () { selectCard(c); });
    });
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        applyFilter(c.getAttribute("data-m4-filter"));
      });
    });
    if (cards.length) selectCard(cards[0]);
  }
})();

(function () {
  "use strict";

  /* ---------- M1 — CBOM Explorer : dataset lab (filtre + recherche) ----- */
  var m1 = document.querySelector('[data-module="m1"]');
  if (m1) {
    var ds = m1.querySelector(".m1-ds");
    if (!ds) return;
    var rows = m1.querySelectorAll("[data-m1-row]");
    var chips = m1.querySelectorAll("[data-m1-cls]");
    var input = m1.querySelector("[data-m1-q]");
    var countEl = m1.querySelector("[data-m1-count]");
    if (!rows.length || !countEl) return;
    var word = countEl.getAttribute("data-word") || "";
    var n = countEl.getAttribute("data-n") || String(rows.length);
    var cls = "all";
    var needle = "";
    /* CHANTIER 87 — pagination virtuelle (20/page) : les 87 lignes se
       lisent en pages ; le pager est régénéré à chaque filtre. */
    var page = 0, PER = 20;
    var pager = m1.querySelector("[data-m1-pager]");

    function apply() {
      var v = 0;
      var match = [];
      rows.forEach(function (r) {
        var ok = (cls === "all" || r.getAttribute("data-cls") === cls) &&
                 (!needle || (r.getAttribute("data-q") || "").indexOf(needle) !== -1);
        if (ok) { match.push(r); v++; }
        else { r.hidden = true; }
      });
      var pages = Math.max(1, Math.ceil(v / PER));
      if (page >= pages) page = pages - 1;
      match.forEach(function (r, i) {
        r.hidden = !(i >= page * PER && i < (page + 1) * PER);
      });
      /* le compteur porte SON contexte : lignes visibles / total, puis
         classe active et recherche — jamais un chiffre nu ambigu (VLM 85). */
      countEl.textContent = v + " / " + n + " " + word
        + (cls !== "all" ? " · " + cls : "")
        + (needle ? " · « " + needle + " »" : "")
        + (pages > 1 ? " · " + (page + 1) + "/" + pages : "");
      chips.forEach(function (c) {
        c.setAttribute("aria-pressed", c.getAttribute("data-m1-cls") === cls
                       ? "true" : "false");
      });
      if (pager) {
        pager.textContent = "";
        for (var p = 0; p < pages; p++) {
          (function (p) {
            var b = document.createElement("button");
            b.type = "button";
            b.textContent = p + 1;
            b.setAttribute("aria-current", p === page ? "true" : "false");
            b.setAttribute("aria-label", "page " + (p + 1));
            b.addEventListener("click", function () { page = p; apply(); });
            pager.appendChild(b);
          })(p);
        }
      }
    }

    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        cls = c.getAttribute("data-m1-cls");
        apply();
      });
    });
    if (input) {
      input.addEventListener("input", function () {
        needle = input.value.toLowerCase().trim();
        apply();
      });
    }
    apply();
  }
})();

/* ================================================================ CHANTIER 87
   v26 « Salle des instruments » — primitives d'interaction.
   Contrat commun (INTERACTION-ARCHITECTURE.md) : état réel, clavier, ARIA,
   responsive, prefers-reduced-motion, zéro shell décoratif. */

/* ---------- 87.A reveal v26 (sections + figures) ---------- */
(function () {
  var els = document.querySelectorAll(".v26-r");
  if (!els.length || !("IntersectionObserver" in window)) {
    els.forEach(function (el) { el.classList.add("is-in"); });
    return;
  }
  document.documentElement.classList.add("viz-on");
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); }
    });
  }, { rootMargin: "0px 0px -12% 0px", threshold: 0.05 });
  els.forEach(function (el) { io.observe(el); });
})();

/* ---------- 87.B TerminalPlayer (home — le scan devient vivant) ----------
   Machine : idle → typing (hostname) → lookup → handshake → verdict.
   Le verdict est le RÉSULTAT ENREGISTRÉ du dataset épinglé (lab) : le
   terminal n'invente rien, il rejoue une exécution enregistrée et le dit. */
(function () {
  var root = document.querySelector("[data-v26-term]");
  if (!root) return;
  var body = root.querySelector(".v26-term__body");
  var replay = root.querySelector("[data-v26-replay]");
  var lines = JSON.parse((body && body.getAttribute("data-v26-lines")) || "[]");
  var typing = JSON.parse((body && body.getAttribute("data-v26-typing")) || "[]");
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var timers = [], running = false;

  function clear() { while (timers.length) clearTimeout(timers.pop()); }
  function renderLine(l) {
    var d = document.createElement("span");
    d.className = "v26-term__l v26-term__l--" + (l.c || "");
    d.textContent = l.t;
    body.appendChild(d);
    return d;
  }
  function caretAt(el) {
    var c = document.createElement("i");
    c.className = "v26-term__caret";
    c.setAttribute("aria-hidden", "true");
    el.appendChild(c);
    return c;
  }
  function scroll() { body.scrollTop = body.scrollHeight; }
  function play() {
    clear(); body.textContent = ""; running = true;
    if (reduced) {
      typing.concat(lines).forEach(function (l) { renderLine(l); });
      running = false;
      root.setAttribute("data-v26-state", "done");
      return;
    }
    var t = 0;
    /* phase 1 : frappe du hostname, caractère par caractère */
    var intro = typing[0] || { t: "harch scan --host", c: "in" };
    var holder = renderLine({ t: "", c: "in" });
    var caret = caretAt(holder);
    var txt = intro.t;
    for (var i = 0; i < txt.length; i++) {
      (function (i) {
        timers.push(setTimeout(function () {
          holder.insertBefore(document.createTextNode(txt[i]), caret);
          scroll();
        }, t));
        t += 62;
      })(i);
    }
    /* phase 2 : les lignes enregistrées */
    var first = true;
    lines.forEach(function (l) {
      timers.push(setTimeout(function () {
        if (first) { caret.remove(); first = false; }
        renderLine(l); scroll();
      }, t));
      t += 260;
    });
    timers.push(setTimeout(function () {
      running = false;
      root.setAttribute("data-v26-state", "done");
    }, t + 150));
  }
  if (replay) {
    replay.addEventListener("click", function () { if (!running) play(); });
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (e.isIntersecting && root.getAttribute("data-v26-state") !== "done" && !running) {
        play(); io.disconnect();
      }
    });
  }, { threshold: 0.35 });
  io.observe(root);
  root.setAttribute("data-v26-state", "idle");
})();

/* ---------- 87.C ScrollChron (récit chaîne — l'étape active s'allume) --- */
(function () {
  var steps = document.querySelectorAll(".v26-chron-step");
  if (!steps.length) return;
  function upd() {
    steps.forEach(function (s) {
      var r = s.getBoundingClientRect();
      var on = r.top < window.innerHeight * 0.72 && r.bottom > 80;
      s.classList.toggle("is-active", on);
    });
  }
  window.addEventListener("scroll", upd, { passive: true });
  window.addEventListener("resize", upd);
  upd();
})();

/* ---------- 87.D StepWizard (dots + panneaux + résultat) ---------- */
(function () {
  document.querySelectorAll("[data-v26-wizard]").forEach(function (root) {
    var steps = Array.prototype.slice.call(root.querySelectorAll(".v26-wizard__step"));
    var dots = Array.prototype.slice.call(root.querySelectorAll(".v26-wizard__dot"));
    var prev = root.querySelector("[data-v26-prev]");
    var next = root.querySelector("[data-v26-next]");
    var res = root.querySelector(".v26-wizard__res");
    var i = 0;
    function show(n) {
      i = Math.max(0, Math.min(steps.length - 1, n));
      steps.forEach(function (s, k) { s.classList.toggle("is-on", k === i); });
      dots.forEach(function (d, k) { d.setAttribute("aria-current", k === i ? "true" : "false"); d.classList.toggle("is-on", k === i); });
      if (prev) prev.disabled = i === 0;
      if (next) next.hidden = i === steps.length - 1;
    }
    dots.forEach(function (d, k) {
      d.addEventListener("click", function () { show(k); });
      d.addEventListener("keydown", function (e) {
        if (e.key === "ArrowRight") show(k + 1);
        if (e.key === "ArrowLeft") show(k - 1);
      });
    });
    if (prev) prev.addEventListener("click", function () { show(i - 1); });
    /* les options cochent et font avancer */
    root.querySelectorAll(".v26-opt").forEach(function (o) {
      o.addEventListener("click", function () {
        var g = o.closest(".v26-wizard__step");
        g.querySelectorAll(".v26-opt").forEach(function (x) { x.setAttribute("aria-pressed", "false"); });
        o.setAttribute("aria-pressed", "true");
        if (res) {
          var rec = (root.getAttribute("data-v26-recs") || "");
          try { var map = JSON.parse(rec); } catch (e) { map = {}; }
          Object.keys(map).forEach(function (k) {
            if (o.getAttribute("data-k") === k) {
              res.innerHTML = map[k];
            }
          });
        }
        /* 87 — matrice déterministe : chaque option porte des poids
           (data-w="dest:poids,...") ; le résultat recompte tout. */
        var W = {};
        root.querySelectorAll('.v26-opt[aria-pressed="true"]').forEach(function (sel) {
          (sel.getAttribute("data-w") || "").split(",").forEach(function (pair) {
            var kv = pair.split(":");
            if (kv[0]) W[kv[0]] = (W[kv[0]] || 0) + (parseFloat(kv[1]) || 1);
          });
        });
        var dests = Object.keys(W).sort(function (a, b) { return W[b] - W[a]; });
        var out = root.querySelector("[data-v26-res]");
        if (out && dests.length) {
          var links = root.getAttribute("data-v26-links") || "{}";
          try { links = JSON.parse(links); } catch (e) { links = {}; }
          var hdr = out.getAttribute("data-v26-h") || "";
          out.innerHTML = "<strong>" + esc87(hdr) + "</strong> " +
            dests.slice(0, 2).map(function (d) {
              return '<a class="v26-match__chip" href="' + (links[d] || "#") + '">' +
                esc87(d) + " · " + W[d] + "</a>";
            }).join(" ");
        }
        setTimeout(function () { show(steps.indexOf(g) + 1); }, 160);
      });
    });
    show(0);
  });
})();

function esc87(s) {
  return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;")
    .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

/* ---------- 87.E TableExplorer (tri + pagination virtuelle) ---------- */
(function () {
  document.querySelectorAll("[data-v26-table]").forEach(function (root) {
    var table = root.querySelector("table");
    if (!table) return;
    var tbody = table.querySelector("tbody");
    var rows = Array.prototype.slice.call(tbody.querySelectorAll("tr"));
    var PAGE = parseInt(root.getAttribute("data-v26-page") || "20", 10);
    var page = 0, sortCol = -1, sortDir = 1;
    var pager = root.querySelector(".v26-pager");
    var counter = root.querySelector("[data-v26-count]");
    function render() {
      rows.forEach(function (r) { r.hidden = false; });
      var shown = rows.slice(page * PAGE, page * PAGE + PAGE);
      rows.forEach(function (r) { if (shown.indexOf(r) === -1) r.hidden = true; });
      if (pager) {
        var np = Math.ceil(rows.length / PAGE);
        pager.textContent = "";
        for (var p = 0; p < np; p++) {
          (function (p) {
            var b = document.createElement("button");
            b.type = "button";
            b.textContent = p + 1;
            b.setAttribute("aria-current", p === page ? "true" : "false");
            b.setAttribute("aria-label", "page " + (p + 1));
            b.addEventListener("click", function () { page = p; render(); });
            pager.appendChild(b);
          })(p);
        }
      }
      if (counter) {
        counter.textContent = counter.getAttribute("data-v26-count")
          .replace("{a}", page * PAGE + 1).replace("{b}", Math.min(rows.length, (page + 1) * PAGE))
          .replace("{n}", rows.length);
      }
    }
    Array.prototype.forEach.call(table.querySelectorAll("th"), function (th, ci) {
      if (!th.hasAttribute("data-v26-sort")) return;
      th.setAttribute("tabindex", "0");
      th.setAttribute("role", "button");
      function apply() {
        sortDir = (sortCol === ci) ? -sortDir : 1;
        sortCol = ci;
        var val = function (tr) {
          var td = tr.children[ci];
          return (td.getAttribute("data-v") || td.textContent || "").trim();
        };
        var num = function (tr) {
          var t = val(tr).replace(/[^\d.\-]/g, "");
          return t === "" || isNaN(parseFloat(t)) ? -Infinity : parseFloat(t);
        };
        var allnum = rows.every(function (tr) { return !isNaN(parseFloat(val(tr).replace(/[^\d.\-]/g, ""))) || val(tr) === ""; });
        rows.sort(function (a, b) {
          if (allnum) { return (num(a) - num(b)) * sortDir; }
          var x = val(a).toLowerCase(), y = val(b).toLowerCase();
          return x < y ? -sortDir : x > y ? sortDir : 0;
        });
        /* le tri doit RÉORDONNER le DOM, pas seulement le tableau */
        rows.forEach(function (r) { tbody.appendChild(r); });
        page = 0;
        render();
        table.querySelectorAll("th").forEach(function (t) { t.removeAttribute("aria-sort"); t.querySelector(".v26-sort") && (t.querySelector(".v26-sort").textContent = ""); });
        th.setAttribute("aria-sort", sortDir === 1 ? "ascending" : "descending");
        var s = th.querySelector(".v26-sort"); if (s) s.textContent = sortDir === 1 ? "↑" : "↓";
      }
      th.addEventListener("click", apply);
      th.addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") { e.preventDefault(); apply(); }
      });
    });
    render();
  });
})();

/* ---------- 87.F DistBars (cliquer une classe de la figure filtre la
   table liée — la dataviz est un instrument, pas une image) ---------- */
(function () {
  document.querySelectorAll("[data-v26-dist-link]").forEach(function (pair) {
    var viz = document.querySelector(pair.getAttribute("data-v26-dist-link"));
    var target = document.querySelector(pair.getAttribute("data-v26-dist-target"));
    if (!viz || !target) return;
    viz.querySelectorAll(".viz-row").forEach(function (row) {
      var k = row.getAttribute("data-viz-filter");
      function fire() {
        var chip = target.querySelector('[data-m1-cls="' + k + '"]') ||
                   target.querySelector('[data-chip="' + k + '"]');
        if (chip) { chip.click(); }
        viz.querySelectorAll(".viz-row").forEach(function (r2) { r2.classList.toggle("is-on", r2 === row); });
      }
      row.addEventListener("click", fire);
      row.addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") { e.preventDefault(); fire(); }
      });
    });
  });
})();

/* ---------- 87.G EvidenceDrawer (preuve latérale) ---------- */
(function () {
  var drawer = document.querySelector("[data-v26-drawer]");
  if (!drawer) return;
  var veil = drawer.nextElementSibling && drawer.nextElementSibling.classList.contains("v26-drawer__veil")
    ? drawer.nextElementSibling : null;
  var lastFocus = null;
  function open(html, title) {
    lastFocus = document.activeElement;
    drawer.querySelector("[data-v26-drawer-body]").innerHTML = html;
    var t = drawer.querySelector("[data-v26-drawer-title]");
    if (t && title) t.textContent = title;
    drawer.classList.add("is-open");
    if (veil) veil.classList.add("is-open");
    drawer.setAttribute("aria-hidden", "false");
    var x = drawer.querySelector(".v26-drawer__x");
    if (x) x.focus();
  }
  function close() {
    drawer.classList.remove("is-open");
    if (veil) veil.classList.remove("is-open");
    drawer.setAttribute("aria-hidden", "true");
    if (lastFocus) lastFocus.focus();
  }
  document.querySelectorAll("[data-v26-evidence]").forEach(function (el) {
    el.classList.add("v26-hit");
    el.setAttribute("tabindex", "0");
    el.setAttribute("role", "button");
    function fire(e) {
      if (e) e.preventDefault();
      open(el.getAttribute("data-v26-body") || "", el.getAttribute("data-v26-title") || "");
    }
    el.addEventListener("click", fire);
    el.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); fire(); }
    });
  });
  var x = drawer.querySelector(".v26-drawer__x");
  if (x) x.addEventListener("click", close);
  if (veil) veil.addEventListener("click", close);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && drawer.classList.contains("is-open")) close();
  });
  drawer.setAttribute("aria-hidden", "true");
})();

/* ---------- 87.H VerdictTeach (le verdict s'explique) ---------- */
(function () {
  document.querySelectorAll(".v26-verdict").forEach(function (v) {
    var head = v.querySelector(".v26-verdict__head");
    if (!head) return;
    var tgl = v.querySelector(".v26-verdict__tgl");
    function fire() {
      var open = v.classList.toggle("is-open");
      if (tgl) tgl.setAttribute("aria-expanded", open ? "true" : "false");
    }
    head.addEventListener("click", fire);
    head.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); fire(); }
    });
  });
})();

/* ---------- 87.I CopyChip (copier un fait, feedback « copied ») -------- */
(function () {
  document.querySelectorAll("[data-v26-copy]").forEach(function (el) {
    el.classList.add("v26-hit");
    el.setAttribute("tabindex", "0");
    function fire(e) {
      e.preventDefault();
      var txt = el.getAttribute("data-v26-copy") || el.textContent;
      var done = function () {
        var old = el.getAttribute("data-v26-l");
        el.textContent = el.getAttribute("data-v26-copied") || "copied ✓";
        setTimeout(function () { el.textContent = old; }, 1400);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(txt).then(done, done);
      } else { done(); }
    }
    el.addEventListener("click", fire);
    el.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); fire(); }
    });
    if (!el.getAttribute("data-v26-l")) el.setAttribute("data-v26-l", el.textContent);
  });
})();

/* ---------- 87.J NeedSelector (matrice : les non-correspondants
   s'éteignent, les recommandations montent) ---------- */
(function () {
  document.querySelectorAll("[data-v26-need]").forEach(function (ctrl) {
    var k = ctrl.getAttribute("data-v26-need");
    ctrl.addEventListener("click", function () {
      var map = {};
      try { map = JSON.parse(ctrl.closest("[data-v26-needs]").getAttribute("data-v26-needs") || "{}"); } catch (e) {}
      var want = ctrl.getAttribute("aria-pressed") !== "true";
      ctrl.setAttribute("aria-pressed", want ? "true" : "false");
      var on = [];
      document.querySelectorAll('[data-v26-need="' + k + '"]').forEach(function (c2) {
        if (c2 !== ctrl) c2.setAttribute("aria-pressed", "false");
      });
      document.querySelectorAll("[data-v26-tags]").forEach(function (card) {
        var tags = (card.getAttribute("data-v26-tags") || "").split(",");
        var hit = !document.querySelector('[data-v26-need][aria-pressed="true"]') ||
          tags.indexOf(k) >= 0;
        card.classList.toggle("is-drop", !hit);
        if (hit) on.push(card);
      });
      var res = document.querySelector("[data-v26-need-res]");
      if (res) {
        if (!document.querySelector('[data-v26-need][aria-pressed="true"]')) {
          res.textContent = res.getAttribute("data-v26-all") || "";
        } else {
          res.textContent = (res.getAttribute("data-v26-some") || "{n}") + on.length;
        }
      }
    });
  });
})();

/* ================================================================ CHANTIER 88
   « Complete Experience Reconstruction » — couche des familles.
   Même contrat que 87 : état réel, clavier, ARIA, responsive,
   prefers-reduced-motion, zéro shell décoratif. Les primitives
   alimentent les chaînes de menace sectorielles, les mécanismes de
   solution, les canvas de service, la lecture instrumentée, les
   trieurs d'exigences et la recherche instantanée. */

/* ---------- 88.A StepFlow (chaînes, mécanismes, canvas, process) --------
   Un conteneur [data-f88-flow] porte des nœuds [data-f88-step] (cliquables,
   role=tab) et des panneaux [data-f88-panel]. prev/next + compteur.
   Dégradation no-JS : premier panneau visible, reste caché — le contenu
   complet reste lisible dans le flux du document (panneaux empilés). */
(function () {
  document.querySelectorAll("[data-f88-flow]").forEach(function (root) {
    var nodes = Array.prototype.slice.call(root.querySelectorAll("[data-f88-step]"));
    var panels = Array.prototype.slice.call(root.querySelectorAll("[data-f88-panel]"));
    if (!nodes.length || !panels.length) return;
    var prev = root.querySelector("[data-f88-prev]");
    var next = root.querySelector("[data-f88-next]");
    var pos = root.querySelector("[data-f88-pos]");
    var cur = 0;
    function show(i) {
      cur = (i + nodes.length) % nodes.length;
      nodes.forEach(function (n, ni) {
        var on = ni === cur;
        n.classList.toggle("is-on", on);
        n.setAttribute("aria-selected", on ? "true" : "false");
        n.setAttribute("tabindex", on ? "0" : "-1");
      });
      panels.forEach(function (p, pi) {
        p.hidden = pi !== cur;
        p.classList.toggle("is-on", pi === cur);
      });
      if (pos) pos.textContent = (cur + 1) + " / " + nodes.length;
      if (prev) prev.disabled = cur === 0;
      if (next) next.disabled = cur === nodes.length - 1;
    }
    nodes.forEach(function (n, ni) {
      n.addEventListener("click", function () { show(ni); });
      n.addEventListener("keydown", function (e) {
        if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
          e.preventDefault();
          show(cur + (e.key === "ArrowRight" ? 1 : -1));
        } else if (e.key === "Enter" || e.key === " ") {
          e.preventDefault(); show(ni);
        }
      });
    });
    if (prev) prev.addEventListener("click", function () { show(cur - 1); });
    if (next) next.addEventListener("click", function () { show(cur + 1); });
    show(0);
  });
})();

/* ---------- 88.B TOCScrollSpy + rail de lecture (articles de blog) --------
   [data-f88-toc] : nav sticky. Les liens ciblent des ancres h2/h3 ;
   IntersectionObserver maintient le lien actif + une barre de progression
   de lecture (transform scaleX, GPU-friendly). no-JS : TOC = liens
   statiques classiques. */
(function () {
  var toc = document.querySelector("[data-f88-toc]");
  if (!toc) return;
  var links = Array.prototype.slice.call(toc.querySelectorAll("a"));
  var bar = document.querySelector("[data-f88-progress]");
  var secs = links.map(function (l) {
    return document.querySelector(l.getAttribute("href")) || null;
  }).filter(Boolean);
  if (!secs.length) return;
  function setActive(id) {
    links.forEach(function (l) {
      var on = l.getAttribute("href") === "#" + id;
      l.classList.toggle("is-cur", on);
      if (on) l.setAttribute("aria-current", "true");
      else l.removeAttribute("aria-current");
    });
  }
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) setActive(en.target.id);
      });
    }, { rootMargin: "-15% 0px -70% 0px", threshold: 0 });
    secs.forEach(function (s) { io.observe(s); });
  }
  if (bar) {
    var fill = bar.querySelector("i") || bar;
    var upd = function () {
      var h = document.documentElement;
      var max = h.scrollHeight - h.clientHeight;
      var p = max > 0 ? Math.min(1, h.scrollTop / max) : 0;
      fill.style.transform = "scaleX(" + p + ")";
    };
    window.addEventListener("scroll", upd, { passive: true });
    upd();
  }
})();

/* ---------- 88.C RankChips (hub industries : trier par exigence) ---------
   [data-f88-rank] : chips à poids publié (data-f88-w sur chaque carte =
   matrice JSON embarquée, v26-wizard pattern : la règle est publique).
   Le clic réordonne le DOM (order = document, aria-live annonce). */
(function () {
  var ctrl = document.querySelector("[data-f88-rank]");
  if (!ctrl) return;
  var grid = document.querySelector("[data-f88-rank-grid]");
  if (!grid) return;
  var cards = Array.prototype.slice.call(grid.children);
  var live = document.querySelector("[data-f88-rank-live]");
  function by(dim) {
    return cards.slice().sort(function (a, b) {
      var wa = parseFloat(a.getAttribute("data-w-" + dim) || "0");
      var wb = parseFloat(b.getAttribute("data-w-" + dim) || "0");
      return wb - wa;   // poids haut = exigence forte d'abord
    });
  }
  ctrl.querySelectorAll("[data-f88-rank-btn]").forEach(function (b) {
    b.addEventListener("click", function () {
      var dim = b.getAttribute("data-f88-rank-btn");
      ctrl.querySelectorAll("[data-f88-rank-btn]").forEach(function (x) {
        x.setAttribute("aria-pressed", x === b ? "true" : "false");
      });
      by(dim).forEach(function (c) { grid.appendChild(c); });
      if (live) {
        live.textContent = (live.getAttribute("data-f88-label") || "") + " " +
          (b.textContent || dim).toLowerCase();
      }
    });
  });
})();

/* ---------- 88.D InstantSearch (glossaire & collections) ------------------
   [data-f88-search] : input → filtre [data-f88-item] sur data-q
   (texte normalisé au build). Compteur + état vide + reset. no-JS :
   liste alphabétique complète intacte. */
(function () {
  var input = document.querySelector("[data-f88-search]");
  if (!input) return;
  var scope = document.querySelector(input.getAttribute("data-f88-search") || "") || document;
  var items = Array.prototype.slice.call(scope.querySelectorAll("[data-f88-item]"));
  var count = document.querySelector("[data-f88-count]");
  var empty = document.querySelector("[data-f88-empty]");
  var reset = document.querySelector("[data-f88-reset]");
  function apply() {
    var q = input.value.toLowerCase().trim();
    var n = 0;
    items.forEach(function (it) {
      var hay = (it.getAttribute("data-q") || it.textContent).toLowerCase();
      var hit = !q || hay.indexOf(q) >= 0;
      it.hidden = !hit;
      if (hit) n++;
    });
    if (count) count.textContent = (count.getAttribute("data-f88-label") || "{n}") + " " + n;
    if (empty) empty.hidden = n !== 0;
  }
  input.addEventListener("input", apply);
  if (reset) reset.addEventListener("click", function () { input.value = ""; apply(); input.focus(); });
  apply();
})();

/* ---------- 88.E ChronReveal (about : la timeline s'allume au scroll) ---- */
(function () {
  var root = document.querySelector("[data-f88-chron]");
  if (!root) return;
  var steps = root.querySelectorAll(".f88-chron-step");
  if (!steps.length || !("IntersectionObserver" in window)) {
    steps.forEach(function (s) { s.classList.add("is-in"); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); }
    });
  }, { rootMargin: "0px 0px -10% 0px", threshold: 0.15 });
  steps.forEach(function (s) { io.observe(s); });
})();

/* ---------- 88.F Accordéon capacités (datasheets produit) ----------------
   <details class="f88-acc"> natifs — aucun JS nécessaire ; ce bloc ne
   pose que l'état ouvert du premier (le cap le plus important se lit
   déplié), le reste est l'accessibilité native de l'élément. */
(function () {
  document.querySelectorAll("details.f88-acc").forEach(function (d, i) {
    if (i === 0) d.open = true;
  });
})();

/* ==========================================================================
   CHANTIER 91 — couche f91 « The Chain » (module terminal)
   1) état du header minimal .hdr (solide au défilement)
   2) A5 advisory détachable — mémorisé (localStorage), décalage du chrome
   3) A2 overlay « The Chain » — ouverture/fermeture, focus, ESC, scroll-lock
   Convention du fichier : ES5, aucun dépendance, reduced-motion aware.
   ========================================================================== */
(function () {
  "use strict";
  if (!document.body.classList.contains("f91")) return;

  var body = document.body;

  /* ------------------------------------------------- 91.1 état du header */
  var hdr = document.querySelector(".hdr");
  if (hdr) {
    var onScrollHdr = function () {
      hdr.classList.toggle("is-solid", (window.scrollY || 0) > 24);
    };
    window.addEventListener("scroll", onScrollHdr, { passive: true });
    onScrollHdr();
  }

  /* ------------------------------------------------- 91.2 A5 advisory */
  var ADV_KEY = "harch-adv-ir8547";   // versionné par contenu : changer le
                                      // message = changer la clé = re-show
  var adv = document.querySelector("[data-advisory]");
  var advDismiss = function (persist) {
    if (!adv) return;
    if (persist) { try { localStorage.setItem(ADV_KEY, "1"); } catch (e) {} }
    adv.remove();
    adv = null;
    body.classList.remove("has-advisory");
    document.documentElement.style.removeProperty("--adv-h");
    try { window.dispatchEvent(new Event("resize")); } catch (e) {}
  };
  if (adv) {
    var dismissed = false;
    try { dismissed = localStorage.getItem(ADV_KEY) === "1"; } catch (e) {}
    if (dismissed) {
      advDismiss(false);
    } else {
      var syncAdv = function () {
        var h = adv ? adv.offsetHeight : 0;
        body.classList.add("has-advisory");
        document.documentElement.style.setProperty("--adv-h", h + "px");
      };
      syncAdv();
      window.addEventListener("resize", syncAdv);
      // CHANTIER 112 (QA mobile) : la mesure tombait AVANT le chargement
      // des webfonts — le texte se réemballait ensuite sur 3 lignes (70 px)
      // tandis que --adv-h restait à la hauteur fallback (53 px) : le header
      // fixe recouvrait la 3e ligne. Re-mesure quand les polices sont prêtes.
      if (document.fonts && document.fonts.ready) {
        document.fonts.ready.then(function () { syncAdv(); });
      }
      var advX = adv.querySelector("[data-advisory-close]");
      if (advX) advX.addEventListener("click", function () { advDismiss(true); });
    }
  }

  /* ------------------------------------------------- 91.3 A2 overlay nav */
  var ov = document.getElementById("navov");
  var openBtn = document.querySelector("[data-open-nav]");
  var closeBtn = ov ? ov.querySelector("[data-close-nav]") : null;
  var lastFocus = null;

  var openNav = function () {
    if (!ov) return;
    lastFocus = document.activeElement;
    ov.classList.add("is-open");
    ov.setAttribute("aria-hidden", "false");
    if (openBtn) openBtn.setAttribute("aria-expanded", "true");
    body.style.overflow = "hidden";
    /* le focus échoue silencieusement pendant la transition visibility
       (280 ms) — posé au-delà, l'overlay est focusable au clavier. */
    window.setTimeout(function () {
      if (ov.classList.contains("is-open") && closeBtn) closeBtn.focus();
    }, 320);
  };
  var closeNav = function () {
    if (!ov || !ov.classList.contains("is-open")) return;
    ov.classList.remove("is-open");
    ov.setAttribute("aria-hidden", "true");
    if (openBtn) openBtn.setAttribute("aria-expanded", "false");
    body.style.overflow = "";
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  };
  if (ov) {
    if (openBtn) openBtn.addEventListener("click", openNav);
    if (closeBtn) closeBtn.addEventListener("click", closeNav);
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && ov.classList.contains("is-open")) closeNav();
    });
    /* le focus ne s'échappe pas de l'overlay ouvert (boucle Tab) */
    ov.addEventListener("keydown", function (e) {
      if (e.key !== "Tab") return;
      var f = ov.querySelectorAll(
        'a[href],button:not([disabled]),[tabindex]:not([tabindex="-1"])'
      );
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    /* navigation → l'overlay se ferme (le navigateur suit le lien) */
    Array.prototype.forEach.call(ov.querySelectorAll("a[href]"), function (a) {
      a.addEventListener("click", function () { closeNav(); });
    });
  }
})();

/* ---------- 93.A HeroRotor (chantier 93 — capture 1 : titre rotatif) ------
   La 2e ligne du H1 cycle entre ses états (fade/slide doux), 4 s par état.
   Sans-JS : la ligne reste sur son premier état (le mot d'origine).
   reduced-motion : aucun cycle — mot d'origine. */
(function () {
  var el = document.querySelector("[data-hero-rotor]");
  if (!el) return;
  var states = [];
  try { states = JSON.parse(el.getAttribute("data-hero-rotor")) || []; } catch (e) { return; }
  if (states.length < 2) return;
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduced) return;
  /* la ligne est rendue « mot courant + span texte » : le texte cyclable
     vit dans hl-txt pour transitionner sans toucher au caret ni au layout. */
  var txt = el.querySelector(".hl-txt");
  if (!txt) {
    /* fallback structure : envelopper le texte brut */
    var raw = el.textContent;
    var first = states[0];
    var rest = raw.replace(first, "").replace(/^\s+|\s+$/g, "");
    el.textContent = "";
    var t = document.createElement("span");
    t.className = "hl-txt";
    t.textContent = first;
    el.appendChild(t);
    txt = t;
  }
  var i = 0;
  function show(n) {
    el.classList.add("is-swapping");
    window.setTimeout(function () {
      i = n % states.length;
      txt.textContent = states[i];
      el.classList.remove("is-swapping");
    }, 500);
  }
  var timer = null;
  function start() {
    if (timer) return;
    timer = setInterval(function () { show(i + 1); }, 4000);
  }
  function stop() { if (timer) { clearInterval(timer); timer = null; } }
  /* visibilité : le cycle ne tourne que sur un hero visible */
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { e.isIntersecting ? start() : stop(); });
    }, { threshold: 0.4 });
    io.observe(el);
    document.addEventListener("visibilitychange", function () {
      document.hidden ? stop() : start();
    });
  } else {
    start();
  }
})();

/* ---------- 93.B SignalFilter (chantier 93 — capture 2 : tag-filter) ------
   Les étiquettes filtrent les slides du carrousel (data-sig-cat). « all »
   montre tout ; une catégorie masque les slides hors-catégorie (hidden).
   Sans-JS : tout est visible — aucun contenu n'est perdu. */
(function () {
  var root = document.querySelector("[data-sig]");
  if (!root) return;
  var tags = root.querySelectorAll("[data-sig-tag]");
  var slides = root.querySelectorAll(".sig-slide");
  if (!tags.length || !slides.length) return;
  Array.prototype.forEach.call(tags, function (t) {
    t.addEventListener("click", function () {
      var cat = t.getAttribute("data-sig-tag");
      Array.prototype.forEach.call(tags, function (x) {
        var on = x === t;
        x.classList.toggle("is-on", on);
        x.setAttribute("aria-pressed", on ? "true" : "false");
      });
      Array.prototype.forEach.call(slides, function (s) {
        var match = cat === "all" || s.getAttribute("data-sig-cat") === cat;
        if (match) {
          s.removeAttribute("hidden");
        } else {
          s.setAttribute("hidden", "");
        }
      });
      /* la piste revient au départ — le premier slide visible reste lisible */
      var track = root.querySelector(".sig-track");
      if (track) track.scrollTo({ left: 0, behavior: "smooth" });
    });
  });
})();

/* ---------- 104.A HeroCin — capture 1 : plein écran vidéo + pause -------
   Le hero home est un écran de cinéma : vidéo de fond, pause explicite.
   reduced-motion : la vidéo n'est pas lancée (poster statique) — le
   bouton pause reste et bascule en reprenant l'état réel du média.
   no-js : rien — la vidéo ne part pas sans JS (autoplay géré ici). */
(function () {
  var vids = document.querySelectorAll("video[data-ambient]");
  if (!vids.length) return;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var play = function (v) {
    if (reduce.matches) { v.pause(); v.removeAttribute("autoplay"); return; }
    var p = v.play();
    if (p && p.catch) p.catch(function () { /* autoplay refusé : poster */ });
  };
  Array.prototype.forEach.call(vids, function (v) {
    /* autoplay réel seulement ici — l'attribut HTML n'est PAS posé,
       reduced-motion et no-js voient le poster. */
    play(v);
  });
  var btn = document.querySelector("[data-amb-pause]");
  if (!btn) return;
  var v0 = vids[0];
  var setIcon = function (paused) {
    btn.setAttribute("aria-pressed", paused ? "true" : "false");
    btn.innerHTML = paused
      ? '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'
      : '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>';
  };
  setIcon(v0.paused);
  btn.addEventListener("click", function () {
    if (v0.paused) { var p = v0.play(); if (p && p.catch) p.catch(function(){}); }
    else { v0.pause(); }
  });
  v0.addEventListener("play", function () { setIcon(false); });
  v0.addEventListener("pause", function () { setIcon(true); });
  reduce.addEventListener && reduce.addEventListener("change", function () {
    if (reduce.matches) { vids.pause ? null : null; Array.prototype.forEach.call(vids, function (v) { v.pause(); }); }
  });
})();

/* ===== 107 (chantier) — copies des 10 nouvelles captures ===== */

/* ---------- 107.A SigNav (captures 0043/0045/0046 — directive 1) --------
   Le carrousel du 93 gagne les mécaniques du référent : flèches ‹ ›
   (track.scrollBy ± une slide, smooth — auto en reduced-motion),
   estompage des slides inactives (.is-off), slide active (.is-active,
   fondu .sig-ln), et sync VISUELLE de la chip depuis scrollLeft
   (.is-view — aria-pressed du filtre inchangé : l'état pressé reste
   celui du filtre, l'état « en vue » n'est qu'une indication visuelle).
   Sans-JS : rien ne change (chips + swipe scroll-snap du 93). */
(function () {
  var root = document.querySelector("[data-sig]");
  if (!root) return;
  var track = root.querySelector(".sig-track");
  if (!track) return;
  var slides = Array.prototype.slice.call(root.querySelectorAll(".sig-slide"));
  var tags = Array.prototype.slice.call(root.querySelectorAll("[data-sig-tag]"));
  if (!slides.length) return;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  root.classList.add("has-sig-js");

  function slideStep() {
    var gap = parseFloat(window.getComputedStyle(track).getPropertyValue("gap")) || 0;
    return slides[0].getBoundingClientRect().width + gap;
  }
  var prev = root.querySelector("[data-sig-prev]");
  var next = root.querySelector("[data-sig-next]");
  if (prev) prev.addEventListener("click", function () {
    track.scrollBy({ left: -slideStep(), behavior: reduce ? "auto" : "smooth" });
  });
  if (next) next.addEventListener("click", function () {
    track.scrollBy({ left: slideStep(), behavior: reduce ? "auto" : "smooth" });
  });

  function sync() {
    var base = track.getBoundingClientRect().left;
    var sl = 0;
    var best = -1, bd = Infinity;
    slides.forEach(function (s, i) {
      if (s.hasAttribute("hidden")) return;
      var d = Math.abs(s.getBoundingClientRect().left - base);
      if (d < bd) { bd = d; best = i; }
    });
    if (best < 0) return;
    slides.forEach(function (s, i) {
      var on = i === best;
      s.classList.toggle("is-active", on);
      s.classList.toggle("is-off", !on);
    });
    /* chip « en vue » : la catégorie de la slide visible s'indique
       visuellement — l'état pressé (aria-pressed) du filtre ne bouge pas. */
    var cat = slides[best].getAttribute("data-sig-cat");
    tags.forEach(function (t) {
      t.classList.toggle("is-view", t.getAttribute("data-sig-tag") === cat);
    });
  }
  var ticking = false;
  track.addEventListener("scroll", function () {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () { sync(); ticking = false; });
  }, { passive: true });
  sync();
})();

/* ---------- 107.B RevealLines (captures 0044/0046 — directive 2) ---------
   Révélation typographique ligne par ligne au scroll : la ligne la plus
   proche du point focal (40 % du viewport) passe à l'encre pleine
   (.is-live), celles au-dessus restent pâles (.is-past), celles en
   dessous pâles neutres. L'état pâle n'est posé que si JS actif + non
   reduced-motion (classe .has-rv) — sinon le statement rend comme avant.
   Section gardée par IntersectionObserver : hors écran, tout est pâle. */
(function () {
  var sec = document.querySelector(".vision-sec");
  if (!sec) return;
  var lines = Array.prototype.slice.call(sec.querySelectorAll(".rv-ln"));
  if (lines.length < 2) return;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduce) return;

  function mark() {
    var focus = window.innerHeight * 0.4;
    var best = -1, bd = Infinity;
    lines.forEach(function (ln, i) {
      var r = ln.getBoundingClientRect();
      if (!r.height) return;
      var c = r.top + r.height / 2;
      var d = Math.abs(c - focus);
      if (d < bd) { bd = d; best = i; }
    });
    if (best < 0) return;
    lines.forEach(function (ln, i) {
      ln.classList.toggle("is-live", i === best);
      ln.classList.toggle("is-past", i < best);
    });
  }
  var visible = false;
  var ticking = false;
  function onScroll() {
    if (!visible || ticking) return;
    ticking = true;
    requestAnimationFrame(function () { mark(); ticking = false; });
  }
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        visible = e.isIntersecting;
        if (visible) {
          sec.classList.add("has-rv");
          mark();
        } else {
          /* hors écran : retour à l'état pâle neutre (référent 0044) */
          lines.forEach(function (ln) {
            ln.classList.remove("is-live");
            ln.classList.remove("is-past");
          });
        }
      });
    }, { threshold: 0.15 });
    io.observe(sec);
  } else {
    visible = true;
    sec.classList.add("has-rv");
  }
  window.addEventListener("scroll", onScroll, { passive: true });
})();

/* ---------- 107.C SwIndex (capture 0048 — directive 11) -----------------
   L'index décimal /0.x des familles s'assombrit à l'arrivée de la rangée
   dans le viewport (compteur dynamique du référent) — le survol fait le
   reste (CSS). Sans-JS : l'index reste gris pâle lisible. */
(function () {
  var rows = Array.prototype.slice.call(document.querySelectorAll(".c107-sw-row"));
  if (!rows.length || !("IntersectionObserver" in window)) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      e.target.classList.toggle("is-in", e.isIntersecting);
    });
  }, { threshold: 0.4 });
  rows.forEach(function (r) { io.observe(r); });
})();


/* ================================================================ CHANTIER 111
   Kit d'interactions universel v111 — « une quinzaine d'interactions par
   page ». Chaque module est un IIFE autonome, progressif (sans JS : rien ne
   manque), respectueux de prefers-reduced-motion, sans dépendance.
   A. Toast   B. Raccourcis clavier + panneau d'aide   C. Partage
   D. Sommaire flottant (scrollspy)   E. Rétroaction de page
   F. Copier les extraits de code   G. Lightbox images
   H. Spotlight cartes   I. Infobulles de termes du glossaire
   J. Temps de lecture   K. Révélation automatique des sections. */
(function () {
  "use strict";
  var docEl = document.documentElement;
  var REDUCED = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var HOVERABLE = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  var LANG = (docEl.getAttribute("lang") || "en") === "fr" ? "fr" : "en";
  var MAIN = document.querySelector("main");
  var IS_HOME = document.body.classList.contains("home-hero");

  var I18N = {
    fr: {
      copied: "Lien copié", copyOk: "Extrait copié", toc: "Sur cette page",
      min: "min de lecture", useful: "Cette page vous a été utile ?",
      yes: "Oui", no: "Non", thanks: "Merci — noté pour la prochaine visite.",
      local: "Votre réponse reste locale à cette session.",
      whyNo: "Qu'est-ce qui manque ?", r1: "Trop long", r2: "Pas assez concret",
      r3: "Trop technique", r4: "Il manque un exemple", glossary: "Glossaire",
      copy: "Copier", print: "Imprimer cette page", feedback: "Votre avis"
    },
    en: {
      copied: "Link copied", copyOk: "Snippet copied", toc: "On this page",
      min: "min read", useful: "Was this page useful?",
      yes: "Yes", no: "No", thanks: "Thank you — noted for the next visit.",
      local: "Your answer stays local to this session.",
      whyNo: "What was missing?", r1: "Too long", r2: "Not concrete enough",
      r3: "Too technical", r4: "Missing an example", glossary: "Glossary",
      copy: "Copy", print: "Print this page", feedback: "Your feedback"
    }
  };
  var T = I18N[LANG];

  /* ---------------- 111.A — Toast ---------------- */
  var toastHost = null;
  function toast(msg) {
    if (!toastHost) {
      toastHost = document.createElement("div");
      toastHost.className = "v111-toasts";
      toastHost.setAttribute("role", "status");
      toastHost.setAttribute("aria-live", "polite");
      document.body.appendChild(toastHost);
    }
    var t = document.createElement("div");
    t.className = "v111-toast";
    t.textContent = msg;
    toastHost.appendChild(t);
    requestAnimationFrame(function () { t.classList.add("is-in"); });
    setTimeout(function () {
      t.classList.remove("is-in");
      setTimeout(function () { t.remove(); }, 350);
    }, 2400);
  }

  /* ---------------- 111.B — Raccourcis + aide ---------------- */
  var helpBtn = document.querySelector("[data-v111-help]");
  var helpPanel = document.querySelector("[data-v111-help-panel]");
  var shareBtn = document.querySelector("[data-v111-share]");
  var sharePanel = document.querySelector("[data-v111-share-panel]");

  function openPanel(panel, btn) {
    if (!panel) return;
    panel.hidden = false;
    requestAnimationFrame(function () { panel.classList.add("is-open"); });
    if (btn) btn.classList.add("is-active");
    var first = panel.querySelector("button");
    if (first) first.focus();
  }
  function closePanel(panel, btn) {
    if (!panel || panel.hidden) return;
    panel.classList.remove("is-open");
    if (btn) btn.classList.remove("is-active");
    setTimeout(function () { panel.hidden = true; }, 220);
  }
  function anyOpen() {
    return [helpPanel, sharePanel].filter(function (p) { return p && !p.hidden; });
  }
  if (helpBtn && helpPanel) {
    helpBtn.hidden = false;
    helpBtn.addEventListener("click", function () {
      (helpPanel.hidden ? openPanel(helpPanel, helpBtn) : closePanel(helpPanel, helpBtn));
    });
    helpPanel.addEventListener("click", function (e) {
      if (e.target === helpPanel) closePanel(helpPanel, helpBtn);
    });
  }
  if (shareBtn && sharePanel) {
    shareBtn.hidden = false;
    shareBtn.addEventListener("click", function () {
      (sharePanel.hidden ? openPanel(sharePanel, shareBtn) : closePanel(sharePanel, shareBtn));
    });
    sharePanel.addEventListener("click", function (e) {
      if (e.target === sharePanel) closePanel(sharePanel, shareBtn);
    });
  }

  function copyLink() {
    var url = location.href;
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(function () { toast(T.copied); },
        function () { toast(url); });
    } else { toast(url); }
  }
  function goSiblingLang() {
    var want = LANG === "fr" ? "en" : "fr";
    var alt = document.querySelector('link[rel="alternate"][hreflang="' + want + '"]');
    if (alt) location.href = alt.getAttribute("href");
  }
  function typing(e) {
    var t = e.target;
    return t && (t.tagName === "INPUT" || t.tagName === "TEXTAREA" ||
      t.tagName === "SELECT" || t.isContentEditable);
  }
  document.addEventListener("keydown", function (e) {
    if (typing(e)) return;
    /* Échap ferme le panneau ouvert */
    if (e.key === "Escape") {
      var open = anyOpen();
      if (open.length) { open.forEach(function (p) {
        closePanel(p, p === helpPanel ? helpBtn : shareBtn);
      }); return; }
      return;
    }
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    var k = e.key;
    if (k === "?") {
      e.preventDefault();
      if (helpPanel) (helpPanel.hidden ? openPanel(helpPanel, helpBtn) : closePanel(helpPanel, helpBtn));
    } else if (k === "t" || k === "T") {
      var tg = document.querySelector("[data-theme-toggle]");
      if (tg) tg.click();
    } else if (k === "l" || k === "L") {
      goSiblingLang();
    } else if (k === "c" || k === "C") {
      e.preventDefault();
      copyLink();
    } else if (k === "p" || k === "P") {
      e.preventDefault();
      window.print();
    }
  });
  /* boutons visibles [data-v111-print] — « Imprimer cette page » */
  Array.prototype.forEach.call(document.querySelectorAll("[data-v111-print]"), function (b) {
    b.addEventListener("click", function () { window.print(); });
  });

  /* ---------------- 111.C — Partage ---------------- */
  if (sharePanel) {
    sharePanel.addEventListener("click", function (e) {
      var act = e.target.closest("[data-v111-share-act]");
      if (!act) return;
      var kind = act.getAttribute("data-v111-share-act");
      var url = encodeURIComponent(location.href);
      var title = encodeURIComponent(document.title.replace(" | Harch Security", ""));
      if (kind === "copy") {
        copyLink();
        closePanel(sharePanel, shareBtn);
      } else if (kind === "print") {
        closePanel(sharePanel, shareBtn);
        window.print();
      } else if (kind === "mail") {
        location.href = "mailto:?subject=" + title + "&body=" + title + "%0A" + url;
      } else if (kind === "x") {
        window.open("https://x.com/intent/post?text=" + title + "&url=" + url, "_blank", "noopener");
      } else if (kind === "li") {
        window.open("https://www.linkedin.com/sharing/share-offsite/?url=" + url, "_blank", "noopener");
      }
    });
  }

  /* ---------------- 111.D — Sommaire (scrollspy) ----------------
     V111.1 (correctif VLM) : le rail FIXE chevauchait le contenu à 1600px
     (container 1392px — aucune marge). Le sommaire vit désormais EN FLUX :
     un accordéon « Sur cette page » injecté après le fil d'Ariane, ouvert
     sur desktop ≥981px, fermé en mobile. Le rail flottant ne survit que
     ≥1768px, où la marge latérale le contient réellement hors contenu. */
  (function () {
    if (!MAIN || IS_HOME) return;
    var hs = Array.prototype.slice.call(MAIN.querySelectorAll("h2[id]"));
    if (hs.length < 3) return;
    var links_html = hs.map(function (h) {
      var label = h.textContent.trim();
      if (label.length > 46) label = label.slice(0, 45) + "…";
      return '<li><a href="#' + h.id + '">' + label + "</a></li>";
    }).join("");
    function bind(container) {
      Array.prototype.forEach.call(container.querySelectorAll("a"), function (a) {
        a.addEventListener("click", function (e) {
          var el = document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1)));
          if (!el) return;
          e.preventDefault();
          el.scrollIntoView({ behavior: REDUCED ? "auto" : "smooth", block: "start" });
          if (history.replaceState) history.replaceState(null, "", a.getAttribute("href"));
        });
      });
    }
    /* accordéon en flux — l'ancre d'injection : après le fil d'Ariane s'il
       existe, sinon au début du premier .section du main. */
    var host = MAIN.querySelector(".breadcrumb") || MAIN.querySelector(".section");
    if (host) {
      var toc = document.createElement("details");
      toc.className = "v111-tocin";
      var isDesk = window.matchMedia("(min-width: 981px)").matches;
      if (isDesk) toc.setAttribute("open", "");
      toc.innerHTML = '<summary><span class="v111-tocin-k">' + T.toc +
        '</span><span class="v111-tocin-n">' + hs.length + "</span></summary>" +
        '<ul class="v111-toc-l">' + links_html + "</ul>";
      if (MAIN.querySelector(".breadcrumb")) {
        host.parentNode.insertBefore(toc, host.nextSibling);
      } else {
        host.parentNode.insertBefore(toc, host);
      }
      bind(toc);
    }
    /* rail flottant — uniquement là où il tient SANS chevaucher (≥1768px) */
    var rail = document.createElement("nav");
    rail.className = "v111-toc";
    rail.setAttribute("aria-label", T.toc);
    rail.innerHTML = '<p class="v111-toc-t">' + T.toc + '</p><ul class="v111-toc-l">' + links_html + "</ul>";
    document.body.appendChild(rail);
    bind(rail);
    var links = Array.prototype.slice.call(rail.querySelectorAll("a"));
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (en) {
          if (en.isIntersecting) {
            var id = en.target.id;
            links.forEach(function (a) {
              a.classList.toggle("is-cur", a.getAttribute("href") === "#" + id);
            });
            var inflow = Array.prototype.slice.call(
              document.querySelectorAll(".v111-tocin a"));
            inflow.forEach(function (a) {
              a.classList.toggle("is-cur", a.getAttribute("href") === "#" + id);
            });
          }
        });
      }, { rootMargin: "-18% 0px -70% 0px", threshold: 0 });
      hs.forEach(function (h) { io.observe(h); });
    }
  })();

  /* 111.D-bis — rail A→Z : le lien ?letter=X depuis une page-terme
     active le filtre par initiale sur l'index du glossaire. */
  (function () {
    try {
      var ls = new URLSearchParams(location.search).get("letter");
      if (!ls) return;
      var btn = document.querySelector('[data-gl-letter="' + CSS.escape(ls) + '"]');
      if (btn) btn.click();
    } catch (e) { /* opérotation best-effort */ }
  })();

  /* ---------------- 111.E — Rétroaction de page ---------------- */
  (function () {
    if (!MAIN || IS_HOME) return;
    var band = document.querySelector(".cta-band");
    var fb = document.createElement("section");
    fb.className = "v111-fb";
    fb.setAttribute("aria-label", T.feedback);
    function renderStep(html) {
      fb.innerHTML = '<p class="v111-fb-q">' + html + '</p><p class="v111-fb-note">' + T.local + "</p>";
    }
    function step1() {
      renderStep(T.useful +
        ' <button class="v111-fb-b" data-v111-fb="1">' + T.yes + "</button>" +
        ' <button class="v111-fb-b" data-v111-fb="0">' + T.no + "</button>");
      fb.querySelectorAll("[data-v111-fb]").forEach(function (b) {
        b.addEventListener("click", function () {
          if (b.getAttribute("data-v111-fb") === "1") { done(); }
          else step2();
        });
      });
    }
    function step2() {
      renderStep(T.whyNo +
        ["r1", "r2", "r3", "r4"].map(function (k) {
          return '<button class="v111-fb-b" data-v111-r="' + k + '">' + T[k] + "</button>";
        }).join(" "));
      fb.querySelectorAll("[data-v111-r]").forEach(function (b) {
        b.addEventListener("click", done);
      });
    }
    function done() {
      renderStep(T.thanks);
      fb.classList.add("is-done");
      toast(T.thanks);
    }
    step1();
    if (band && band.parentNode) band.parentNode.insertBefore(fb, band);
    else MAIN.appendChild(fb);
  })();

  /* ---------------- 111.F — Copier les extraits de code ---------------- */
  (function () {
    if (!MAIN) return;
    var pres = Array.prototype.slice.call(MAIN.querySelectorAll("pre"));
    pres.forEach(function (pre) {
      if (pre.closest(".v111-lb") || pre.getAttribute("data-v111-copy")) return;
      pre.setAttribute("data-v111-copy", "1");
      var btn = document.createElement("button");
      btn.className = "v111-copy";
      btn.type = "button";
      btn.textContent = T.copy;
      btn.setAttribute("aria-label", T.copy);
      pre.appendChild(btn);
      btn.addEventListener("click", function () {
        var txt = pre.getAttribute("data-code") || pre.innerText;
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(txt).then(function () {
            btn.classList.add("is-ok"); toast(T.copyOk);
            setTimeout(function () { btn.classList.remove("is-ok"); }, 1400);
          });
        }
      });
    });
    /* boutons génériques [data-v111-copy-val] — « copier cette définition »,
       « copier le lien du terme »… la valeur est dans l'attribut. */
    Array.prototype.forEach.call(MAIN.querySelectorAll("[data-v111-copy-val]"), function (b) {
      b.addEventListener("click", function () {
        var val = b.getAttribute("data-v111-copy-val") || "";
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(val).then(function () {
            b.classList.add("is-ok"); toast(T.copyOk);
            setTimeout(function () { b.classList.remove("is-ok"); }, 1400);
          }, function () { toast(val); });
        } else { toast(val); }
      });
    });
  })();

  /* ---------------- 111.G — Lightbox images ---------------- */
  (function () {
    if (!MAIN) return;
    var imgs = Array.prototype.slice.call(
      MAIN.querySelectorAll("figure img, .media-plate img"));
    /* une image DANS un lien reste navigation d'abord (cartes blog,
       carrousel) — la lightbox ne s'ouvre que sur les figures libres. */
    imgs = imgs.filter(function (img) { return !img.closest("a"); });
    if (!imgs.length) return;
    var lb = document.createElement("div");
    lb.className = "v111-lb";
    lb.hidden = true;
    lb.setAttribute("role", "dialog");
    lb.setAttribute("aria-modal", "true");
    lb.innerHTML = '<button class="v111-lb-x" aria-label="×">\u00d7</button><figure><img alt=""></figure>';
    document.body.appendChild(lb);
    var cap = document.createElement("figcaption");
    lb.querySelector("figure").appendChild(cap);
    var lastFocus = null;
    function open(img) {
      lastFocus = document.activeElement;
      var fig = img.closest("figure");
      var src = img.currentSrc || img.src;
      lb.querySelector("img").src = src;
      lb.querySelector("img").alt = img.alt || "";
      cap.textContent = (fig && fig.querySelector("figcaption") ? fig.querySelector("figcaption").textContent : "") || img.alt || "";
      lb.hidden = false;
      document.body.style.overflow = "hidden";
      requestAnimationFrame(function () { lb.classList.add("is-open"); });
      lb.querySelector(".v111-lb-x").focus();
    }
    function close() {
      lb.classList.remove("is-open");
      setTimeout(function () { lb.hidden = true; }, 200);
      document.body.style.overflow = "";
      if (lastFocus) lastFocus.focus();
    }
    imgs.forEach(function (img) {
      img.classList.add("v111-zoom");
      img.addEventListener("click", function () { open(img); });
    });
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    lb.querySelector(".v111-lb-x").addEventListener("click", close);
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && !lb.hidden) close();
    });
  })();

  /* ---------------- 111.H — Spotlight sur cartes ---------------- */
  (function () {
    if (!HOVERABLE || REDUCED || !MAIN) return;
    var sel = ".card, .lib-card, .gl-item, .sol-card, .stack-card, .blog-card, .az-item";
    MAIN.addEventListener("pointermove", function (e) {
      var card = e.target.closest(sel);
      if (!card) return;
      var r = card.getBoundingClientRect();
      card.style.setProperty("--v111-x", ((e.clientX - r.left) / r.width * 100).toFixed(1) + "%");
      card.style.setProperty("--v111-y", ((e.clientY - r.top) / r.height * 100).toFixed(1) + "%");
    }, { passive: true });
  })();

  /* ---------------- 111.I — Infobulles de termes du glossaire ---------------- */
  (function () {
    if (!MAIN) return;
    fetch("/assets/js/glossary-terms.json").then(function (r) { return r.json(); })
      .then(function (data) {
        if (!data || !data.length) return;
        var terms = data.map(function (t) {
          var name = LANG === "fr" ? t.f : t.e;
          var def = (LANG === "fr" ? t.df : t.de) || "";
          return { name: name, def: def, slug: t.s };
        }).filter(function (t) { return t.name && t.name.length >= 5 && t.name.length <= 32; })
          .sort(function (a, b) { return b.name.length - a.name.length; });
        var wrapped = 0;
        var pop = document.createElement("div");
        pop.className = "v111-pop";
        pop.setAttribute("role", "tooltip");
        document.body.appendChild(pop);
        function showPop(el, t) {
          var d = t.def.length > 150 ? t.def.slice(0, 149) + "…" : t.def;
          pop.innerHTML = "<b>" + t.name + "</b>" + d + "<span class=\u0022v111-pop-k\u0022>" + T.glossary + " \u2192</span>";
          pop.classList.add("show");
          var r = el.getBoundingClientRect();
          pop.style.left = Math.min(Math.max(10, r.left + r.width / 2 - pop.offsetWidth / 2),
            window.innerWidth - pop.offsetWidth - 10) + "px";
          var y = r.top - pop.offsetHeight - 10;
          pop.style.top = (y < 8 ? r.bottom + 10 : y) + "px";
        }
        function hidePop() { pop.classList.remove("show"); }

        var zones = Array.prototype.slice.call(MAIN.querySelectorAll(".prose p, .prose li, .faq-a p"));
        zones.forEach(function (node) {
          if (wrapped >= 20) return;
          terms.forEach(function (t) {
            if (wrapped >= 20 || t.done) return;
            var walker = document.createTreeWalker(node, NodeFilter.SHOW_TEXT);
            var txtNode;
            while ((txtNode = walker.nextNode())) {
              if (txtNode.parentNode.closest("a,button,h1,h2,h3,h4,h5,h6,code,pre,kbd")) continue;
              var idx = txtNode.nodeValue.indexOf(t.name);
              if (idx === -1) continue;
              var after = txtNode.splitText(idx + t.name.length);
              var hit = txtNode.splitText(idx);
              var b = document.createElement("button");
              b.type = "button";
              b.className = "term-ln";
              b.setAttribute("data-term-slug", t.slug);
              b.innerHTML = t.name;
              hit.parentNode.replaceChild(b, hit);
              after.nodeValue = after.nodeValue;
              b.addEventListener("mouseenter", function () { showPop(b, t); });
              b.addEventListener("mouseleave", hidePop);
              b.addEventListener("focus", function () { showPop(b, t); });
              b.addEventListener("blur", hidePop);
              b.addEventListener("click", function () {
                location.href = "/" + LANG + "/resources/glossary/" + t.slug;
              });
              t.done = true;
              wrapped++;
              break;
            }
          });
        });
      }).catch(function () { /* index absent : silencieux */ });
  })();

  /* ---------------- 111.J — Temps de lecture ---------------- */
  (function () {
    if (!MAIN || IS_HOME) return;
    /* CHANTIER 115 — pas de « temps de lecture » sur les pages de conversion
       (contact, démo, tarifs, démarrer) : la file d'argent n'est pas une
       lecture, et le badge y invitait au mauvais réflexe — deux audits VLM
       indépendants du parcours d'argent le lisaient en prime comme un
       fragment de template cassé, isolé sous l'en-tête. Les pages de contenu
       (centre PQC, docs, blog, glossaire) conservent le badge : c'est là
       qu'il a du sens. */
    /* CHANTIER 119 (lentille CISO) : le scanner est un OUTIL, pas une
       lecture — « ≤ 3 MIN READ » sur /pqc-scan se lisait « blog post »
       (audit VLM live). L'évaluation, l'index mesuré et les écrans du
       compte suivent : aucun badge de lecture sur un outil ou un écran. */
    if (/\/(contact|demo|pricing|get-started|pqc-scan|pqc-assessment|pqc-index|account)(\.html)?(\/.*)?\/?$/.test(location.pathname)) return;
    var words = (MAIN.textContent || "").trim().split(/\s+/).length;
    if (words < 350) return;
    var mins = Math.max(1, Math.min(15, Math.round(words / 200)));
    /* CHANTIER 115 (suite) — plus de repli .page-hero : sans fil d'Ariane
       ni sommaire (les hubs produits, solutions, industries…), le badge
       tombait SOUS les CTA du hero et se lisait en fragment cassé (deux
       verdicts VLM). Un badge de temps de lecture n'a de sens qu'en tête
       d'un vrai contexte de lecture — sinon, rien. */
    var host = document.querySelector(".v111-tocin") ||
      document.querySelector(".breadcrumb .container");
    if (!host) return;
    var chip = document.createElement("span");
    chip.className = "v111-read";
    chip.textContent = "\u2248 " + mins + " " + T.min;
    host.appendChild(chip);
  })();

  /* ---------------- 111.K — Révélation auto des sections ---------------- */
  (function () {
    if (!MAIN || REDUCED) return;
    var secs = Array.prototype.slice.call(
      MAIN.querySelectorAll(":scope > .section, :scope > section.section"));
    var cand = secs.filter(function (s) {
      return !s.classList.contains("is-in") && !s.querySelector(":scope > .is-in") &&
        getComputedStyle(s).opacity !== "0" && !s.classList.contains("reveal");
    });
    if (!cand.length) return;
    cand.forEach(function (s) { s.classList.add("reveal", "v111-rv"); });
    if (!("IntersectionObserver" in window)) {
      cand.forEach(function (s) { s.classList.add("is-in"); }); return;
    }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -5% 0px", threshold: 0.03 });
    cand.forEach(function (s) { io.observe(s); });
    setTimeout(function () { cand.forEach(function (s) { s.classList.add("is-in"); }); }, 1800);
  })();
})();
