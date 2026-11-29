/* Harch Security — main.js v8 "Sentinel"
   Nav behaviors, A–Z catalog (count + empty state), safe scroll reveal,
   animated counters, site search overlay (Ctrl+K), diagnostic wizard,
   contact form validation, scroll progress + back-to-top.
   No dependencies, progressive enhancement, reduced-motion aware. */
(function () {
  "use strict";
  var docEl = document.documentElement;
  docEl.classList.add("js");
  docEl.classList.add("rjs");
  var REDUCED = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------------------------------------------------------------- nav */
  var toggle = document.querySelector("[data-nav-toggle]");
  var wrap = document.getElementById("mainnav");
  if (toggle && wrap) {
    toggle.addEventListener("click", function () {
      var open = wrap.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  var items = Array.prototype.slice.call(document.querySelectorAll("[data-nav]"));
  var hoverable = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  items.forEach(function (item) {
    item.addEventListener("toggle", function () {
      if (item.open) {
        items.forEach(function (other) {
          if (other !== item && other.open) other.open = false;
        });
      }
    });
    if (hoverable) {
      item.addEventListener("mouseenter", function () { item.open = true; });
      item.addEventListener("mouseleave", function () { item.open = false; });
      var link = item.querySelector("summary a");
      if (link) link.addEventListener("focus", function () { item.open = true; });
    }
  });
  document.addEventListener("click", function (e) {
    items.forEach(function (item) {
      if (item.open && !item.contains(e.target)) item.open = false;
    });
  }, true);

  /* pause the SOC ticker while any overlay (nav mega / search) is open */
  function syncPulse() {
    var menuOpen = items.some(function (i) { return i.open; });
    var searchOpen = false;
    var sr = document.querySelector("[data-search]");
    if (sr) searchOpen = !sr.hidden;
    document.body.classList.toggle("pulse-hold", menuOpen || searchOpen);
  }
  items.forEach(function (item) { item.addEventListener("toggle", syncPulse); });
  var pulseObs = new MutationObserver(syncPulse);
  var srRoot = document.querySelector("[data-search]");
  if (srRoot) pulseObs.observe(srRoot, { attributes: true, attributeFilter: ["hidden"] });
  if ("MutationObserver" in window) { /* guarded above */ }

  /* ---------------------------------------------------------------- A–Z catalog */
  (function () {
    var chips = Array.prototype.slice.call(document.querySelectorAll(".chip[data-filter]"));
    var grid = document.getElementById("azGrid");
    var search = document.querySelector("[data-az-search]");
    var count = document.querySelector("[data-az-count]");
    var empty = document.querySelector("[data-az-empty]");
    if (!chips.length || !grid) return;
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".az-card"));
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
    var els = Array.prototype.slice.call(document.querySelectorAll(".reveal"));
    if (!els.length) return;
    function forceReveal() {
      els.forEach(function (el) { el.classList.add("is-in"); });
    }
    if (REDUCED || !("IntersectionObserver" in window)) { forceReveal(); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -6% 0px", threshold: 0.02 });
    els.forEach(function (el) { io.observe(el); });
    setTimeout(forceReveal, 1600); /* never leave content hidden */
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
    var lastFocus = null, idx = -1, items = [], INDEX = null;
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
    function open() {
      lastFocus = document.activeElement;
      root.hidden = false;
      document.body.style.overflow = "hidden";
      load(function () { input.focus(); render(input.value); });
    }
    function close() {
      root.hidden = true;
      document.body.style.overflow = "";
      idx = -1;
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    }
    function score(q, it) {
      var t = it.t.toLowerCase(), d = (it.d || "").toLowerCase();
      if (t.indexOf(q) === 0) return 0;
      if (t.indexOf(q) !== -1) return 1;
      if (d.indexOf(q) !== -1) return 2;
      if (it.s.toLowerCase().indexOf(q) !== -1) return 3;
      return 9;
    }
    function render(val) {
      var q = (val || "").trim().toLowerCase();
      results.innerHTML = ""; items = []; idx = -1;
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
        results.appendChild(li); items.push(li);
      });
    }
    function move(d) {
      if (!items.length) return;
      idx = (idx + d + items.length) % items.length;
      items.forEach(function (li, i) { li.classList.toggle("sel", i === idx); });
      items[idx].scrollIntoView({ block: "nearest" });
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
        if (items[idx]) { var a = items[idx].querySelector("a"); if (a) window.location.assign(a.href); }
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
      a.className = cls; a.href = href; a.textContent = label;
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
  })();

  /* ---------------------------------------------------------------- contact form */
  (function () {
    var form = document.querySelector("[data-contact-form]");
    if (!form) return;
    var sEl = document.querySelector("[data-cform-strings]");
    var S = {};
    try { S = JSON.parse(sEl.textContent); } catch (e) { S = {}; }
    var ok = document.querySelector("[data-form-ok]");
    var mailtoA = ok ? ok.querySelector("[data-mailto]") : null;
    var copyB = ok ? ok.querySelector("[data-copy]") : null;
    var head = document.querySelector(".cform-head");

    function setErr(el, msg) {
      var f = el.closest ? el.closest(".field") : null;
      if (!f) return;
      var e = f.querySelector("[data-err]");
      f.classList.toggle("is-bad", !!msg);
      if (e) e.textContent = msg || "";
    }
    function val(sel) { var el = form.querySelector(sel); return el ? el.value.trim() : ""; }
    function validate() {
      var bad = false;
      var name = form.querySelector("#cf-name");
      var mail = form.querySelector("#cf-mail");
      var msg = form.querySelector("#cf-msg");
      var okc = form.querySelector("#cf-ok");
      if (!name.value.trim()) { setErr(name, S.req); bad = true; } else setErr(name, "");
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail.value.trim())) { setErr(mail, S.mailbad); bad = true; } else setErr(mail, "");
      if (msg.value.trim().length < 20) { setErr(msg, S.msgshort); bad = true; } else setErr(msg, "");
      if (!okc.checked) { setErr(okc, S.req); bad = true; } else setErr(okc, "");
      return !bad;
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!validate()) {
        var firstBad = form.querySelector(".is-bad input, .is-bad textarea");
        if (firstBad) firstBad.focus();
        return;
      }
      var secSel = form.querySelector("#cf-sec");
      var topSel = form.querySelector("#cf-top");
      var secT = (secSel && secSel.selectedIndex > 0) ? secSel.options[secSel.selectedIndex].text : "";
      var topicV = topSel ? topSel.value : "";
      var topicT = (topSel && topSel.selectedIndex >= 0) ? topSel.options[topSel.selectedIndex].text : "";
      var subject = topicT + (topicV === "incident" ? " — INCIDENT" : "");
      var lines = [
        val("#cf-name") ? "Nom : " + val("#cf-name") : "",
        val("#cf-mail") ? "E-mail : " + val("#cf-mail") : "",
        val("#cf-co") ? "Entreprise : " + val("#cf-co") : "",
        secT ? "Secteur : " + secT : "",
        "Sujet : " + topicT,
        "",
        val("#cf-msg")
      ];
      var href = "mailto:" + S.mail +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(lines.filter(function (x) { return x !== ""; }).join("\n"));
      if (mailtoA) mailtoA.href = href;
      form.hidden = true;
      if (head) head.hidden = true;
      if (ok) ok.hidden = false;
      try { window.location.href = href; } catch (err) { /* mailto may be blocked — panel shows the link */ }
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
          if (window.scrollY > 640) { top.hidden = false; top.classList.add("show"); }
          else top.classList.remove("show");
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
