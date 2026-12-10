/* Chantier 91A — prototype.js : interactions partagées des 3 prototypes.
   Vanilla, zéro dépendance. Chaque module ne s'active que si son DOM existe. */
(function () {
  "use strict";
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- A5 : bandeau advisory détachable (localStorage) ---------- */
  var adv = $(".advisory");
  if (adv) {
    var KEY = "harch91a-adv-dismissed";
    try { if (localStorage.getItem(KEY) === "1") adv.hidden = true; } catch (e) {}
    var x = $(".advisory__x", adv);
    if (x) x.addEventListener("click", function () {
      adv.hidden = true;
      try { localStorage.setItem(KEY, "1"); } catch (e) {}
    });
  }

  /* ---------- A2 : l'overlay « The Chain » ---------- */
  var ov = $("#navov");
  var btnOpen = $("[data-open-nav]");
  var btnClose = $("#navclose");
  function ovOpen() {
    if (!ov) return;
    ov.setAttribute("aria-hidden", "false");
    document.documentElement.style.overflow = "hidden";
    ov.classList.add("ov-anim");
    if (btnOpen) btnOpen.setAttribute("aria-expanded", "true");
    var first = $(".nav-ov__a", ov); if (first) first.focus();
  }
  function ovClose() {
    if (!ov) return;
    ov.setAttribute("aria-hidden", "true");
    document.documentElement.style.overflow = "";
    if (btnOpen) { btnOpen.setAttribute("aria-expanded", "false"); btnOpen.focus(); }
  }
  if (btnOpen) btnOpen.addEventListener("click", ovOpen);
  if (btnClose) btnClose.addEventListener("click", ovClose);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && ov && ov.getAttribute("aria-hidden") === "false") ovClose();
    /* ⌘K / Ctrl-K → champ de recherche (si présent) */
    if ((e.metaKey || e.ctrlKey) && (e.key === "k" || e.key === "K")) {
      var s = $("[data-search-input]"); if (s) { e.preventDefault(); s.focus(); }
    }
  });
  /* sous-listes dépliables dans l'overlay */
  $$(".nav-ov__a[data-sub]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      var li = a.closest(".nav-ov__it");
      if (li && li.querySelector(".nav-ov__sub")) {
        e.preventDefault();
        li.classList.toggle("is-open");
        a.setAttribute("aria-expanded", li.classList.contains("is-open") ? "true" : "false");
      }
    });
  });

  /* ---------- B4 : index à filets — lignes dépliables ---------- */
  $$("[data-idx-expand]").forEach(function (row) {
    row.addEventListener("click", function () {
      var body = row.nextElementSibling;
      if (!body) return;
      var open = row.classList.toggle("is-open");
      if (body.classList) body.classList.toggle("is-open", open);
      row.setAttribute("aria-expanded", open ? "true" : "false");
    });
    row.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); row.click(); }
    });
  });

  /* ---------- D2 : onglets ---------- */
  $$("[data-tabs]").forEach(function (wrap) {
    var as = $$("[role=tab]", wrap);
    function panes() {
      return as.map(function (a) { return document.getElementById(a.getAttribute("data-panel")); })
               .filter(Boolean);
    }
    function sel(t) {
      as.forEach(function (a) {
        var on = a === t;
        a.setAttribute("aria-selected", on ? "true" : "false");
        a.tabIndex = on ? 0 : -1;
      });
      panes().forEach(function (p) {
        p.hidden = (p.id !== t.getAttribute("data-panel"));
      });
    }
    as.forEach(function (a, i) {
      a.addEventListener("click", function () { sel(a); });
      a.addEventListener("keydown", function (e) {
        if (e.key === "ArrowRight") { sel(as[(i + 1) % as.length]); as[(i + 1) % as.length].focus(); }
        if (e.key === "ArrowLeft") { sel(as[(i - 1 + as.length) % as.length]); as[(i - 1 + as.length) % as.length].focus(); }
      });
    });
  });

  /* ---------- M1 : filtres par classe d'exposition (chips) ---------- */
  $$("[data-filter-table]").forEach(function (group) {
    var table = $(group.getAttribute("data-filter-table"));
    var chips = $$(".chip", group);
    function apply() {
      var on = chips.filter(function (c) { return c.getAttribute("aria-pressed") === "true"; });
      var classes = on.map(function (c) { return c.getAttribute("data-value"); });
      var all = on.length === 0 || on.length === chips.length;
      var search = ($("[data-table-search]") || {}).value || "";
      search = search.toLowerCase();
      var shown = 0;
      $$("tbody tr", table).forEach(function (tr) {
        var cl = tr.getAttribute("data-class") || "";
        var txt = tr.textContent.toLowerCase();
        var ok = (all || classes.indexOf(cl) !== -1) && (!search || txt.indexOf(search) !== -1);
        tr.hidden = !ok; if (ok) shown++;
      });
      var count = $("[data-row-count]");
      if (count) count.textContent = String(shown);
    }
    chips.forEach(function (c) {
      c.setAttribute("aria-pressed", "true");
      c.addEventListener("click", function () {
        c.setAttribute("aria-pressed", c.getAttribute("aria-pressed") === "true" ? "false" : "true");
        apply();
      });
    });
    var s = $("[data-table-search]");
    if (s) s.addEventListener("input", apply);
    var reset = $("[data-filter-reset]");
    if (reset) reset.addEventListener("click", function () {
      chips.forEach(function (c) { c.setAttribute("aria-pressed", "true"); });
      if (s) s.value = "";
      apply();
    });
    apply();
  });

  /* ---------- M1 : fiche actif (sélection de ligne, 1re pré-sélectionnée) ---------- */
  $$("[data-asset-table]").forEach(function (tbl) {
    var rec = $("[data-asset-record]");
    if (!rec) return;
    $$("tbody tr", tbl).forEach(function (tr) {
      tr.setAttribute("tabindex", "0");
      tr.addEventListener("click", function () {
        var id = tr.getAttribute("data-id");
        var payload = document.getElementById("asset-" + id.replace(/[^a-z0-9_-]/gi, "-"));
        $$("tbody tr", tbl).forEach(function (r) { r.classList.remove("is-sel"); });
        tr.classList.add("is-sel");
        rec.innerHTML = payload ? payload.innerHTML : "";
        rec.closest(".rec").classList.add("is-live");
        var hint = $("[data-record-hint]"); if (hint) hint.hidden = true;
      });
    });
    /* pré-sélection : la première ligne visible — le panneau n'est jamais vide */
    var first = $$("tbody tr", tbl).filter(function (tr) { return !tr.hidden; })[0];
    if (first) { first.click(); first.classList.remove("is-sel"); first.classList.add("is-sel"); }
  });

  /* ---------- C : TOC scrollspy + rail de lecture ---------- */
  var tocLinks = $$("[data-toc] a");
  if (tocLinks.length && "IntersectionObserver" in window) {
    var map = {};
    tocLinks.forEach(function (a) {
      var h = document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1)));
      if (h) map[h.id] = a;
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          tocLinks.forEach(function (a) { a.classList.remove("is-active"); });
          if (map[en.target.id]) map[en.target.id].classList.add("is-active");
        }
      });
    }, { rootMargin: "-15% 0px -70% 0px" });
    Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
  }
  var rail = $$(".reading__rail i");
  if (rail.length) {
    var secs = $$("[data-reading-sec]");
    var io2 = ("IntersectionObserver" in window) && new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        var i = secs.indexOf(en.target);
        if (en.isIntersecting && i >= 0) {
          rail.forEach(function (r, j) { r.classList.toggle("on", j <= i); });
        }
      });
    }, { rootMargin: "-20% 0px -70% 0px" });
    secs.forEach(function (s) { io2.observe(s); });
  }

  /* ---------- D1 : « Copy spec » — copie Markdown de la fiche ---------- */
  $$("[data-copy-spec]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var src = document.getElementById(btn.getAttribute("data-copy-spec"));
      if (!src) return;
      var txt = src.textContent.trim();
      var done = function () {
        var old = btn.textContent;
        btn.textContent = btn.getAttribute("data-done-label") || "Copied";
        btn.classList.add("is-done");
        setTimeout(function () { btn.textContent = old; btn.classList.remove("is-done"); }, 1800);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(txt).then(done, done);
      } else {
        var ta = document.createElement("textarea");
        ta.value = txt; document.body.appendChild(ta); ta.select();
        try { document.execCommand("copy"); } catch (e) {}
        document.body.removeChild(ta); done();
      }
    });
  });

  /* ---------- A3 : page /search — recherche groupée en direct ---------- */
  var searchRoot = $("[data-search-page]");
  if (searchRoot) {
    var input = $("[data-search-input]");
    var indexEl = document.getElementById("search-index");
    var INDEX = [];
    try { INDEX = JSON.parse(indexEl.textContent); } catch (e) {}
    var groups = {};
    INDEX.forEach(function (r) {
      var hay = ((r.t || "") + " " + (r.m || "") + " " + (r.k || "")).toLowerCase();
      r._hay = hay;
      (groups[r.g] = groups[r.g] || []).push(r);
    });
    var ORDER = searchRoot.getAttribute("data-groups") || "";
    var order = ORDER ? ORDER.split("|") : Object.keys(groups);
    var empty = $("[data-search-empty]", searchRoot);
    function render(q) {
      q = q.trim().toLowerCase();
      var total = 0;
      var html = "";
      order.forEach(function (g) {
        var rs = (groups[g] || []).filter(function (r) { return !q || r._hay.indexOf(q) !== -1; });
        if (!rs.length) return;
        total += rs.length;
        var gh = "";
        function hl(str) {
          if (!q || !str) return str;
          var i = str.toLowerCase().indexOf(q);
          if (i < 0) return str;
          return str.slice(0, i) + "<mark>" + str.slice(i, i + q.length) + "</mark>" + str.slice(i + q.length);
        }
        rs.forEach(function (r) {
          gh += '<a class="sres" href="' + r.u + '">' +
            '<span class="sres__t">' + hl(r.t) + '<span class="sres__cat">' + (r.k || g) + '</span></span>' +
            '<span class="sres__m">' + hl(r.m || "") + '</span></a>';
        });
        html += '<section class="sgroup"><p class="sgroup__k"><span>' + g + '</span><b>' + rs.length + "</b></p>" + gh + "</section>";
      });
      var out = $("[data-search-out]", searchRoot);
      out.innerHTML = html;
      if (empty) empty.hidden = total > 0 || !q;
      var c = $("[data-search-count]");
      if (c) c.textContent = q ? String(total) : String(INDEX.length);
    }
    if (input) {
      input.addEventListener("input", function () { render(input.value); });
      render("");
      /* navigation clavier → ⌘K déjà global */
    }
  }

  /* ---------- C : glossaire — filtre instantané ---------- */
  var glossInput = (document.querySelector(".gloss") && document.querySelector("[data-search-input]"));
  if (glossInput && !searchRoot) {
    var gitems = $$(".gloss");
    var gcount = $("[data-gloss-count]");
    var gfilter = function () {
      var q = glossInput.value.trim().toLowerCase();
      var n = 0;
      gitems.forEach(function (el) {
        var hit = !q || el.textContent.toLowerCase().indexOf(q) !== -1;
        el.hidden = !hit; if (hit) n++;
      });
      if (gcount) gcount.textContent = String(n);
    };
    glossInput.addEventListener("input", gfilter);
    gfilter();
  }

  /* ---------- B : rail modules — raccourcis clavier 1–6 ---------- */
  var modrail = $(".modrail");
  if (modrail) {
    document.addEventListener("keydown", function (e) {
      if (e.target && /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      var links = $$("a", modrail);
      var n = parseInt(e.key, 10);
      if (n >= 1 && n <= links.length) window.location = links[n - 1].href;
    });
  }

  /* ---------- gabarit : masquer la barre mobile sur la page scan ---------- */
  if (document.body.hasAttribute("data-no-mbar")) {
    var mb = $(".mbar"); if (mb) mb.remove();
  }
})();
