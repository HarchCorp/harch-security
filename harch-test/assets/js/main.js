/* Harch Security — main.js v5
   Nav behaviors, A-Z product filtering, scroll reveal. No dependencies, progressive enhancement.
   v5 (2026-11): dark console design — reveal-on-scroll, fixed legacy v4 nav repair
   (previous release shipped corrupted selectors "aref]" that never matched). */
(function () {
  "use strict";

  document.documentElement.classList.add("js");

  /* Mobile nav toggle */
  var toggle = document.querySelector("[data-nav-toggle]");
  var wrap = document.getElementById("mainnav");
  if (toggle && wrap) {
    toggle.addEventListener("click", function () {
      var open = wrap.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* Mega menus: one open at a time; hover-open on pointer-precise devices */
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

  /* A-Z product filter */
  var chips = Array.prototype.slice.call(document.querySelectorAll(".chip[data-filter]"));
  var grid = document.getElementById("azGrid");
  var search = document.querySelector("[data-az-search]");
  if (chips.length && grid) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".az-card"));
    var active = "all";
    function apply() {
      var q = (search && search.value ? search.value.toLowerCase() : "");
      cards.forEach(function (c) {
        var groupOk = active === "all" || c.getAttribute("data-group") === active;
        var textOk = !q || c.textContent.toLowerCase().indexOf(q) !== -1;
        c.hidden = !(groupOk && textOk);
      });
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
  }

  /* Scroll reveal — sections, cards, stats, lists stagger in on first view */
  if ("IntersectionObserver" in window) {
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!reduce) {
      var targets = document.querySelectorAll(
        ".section-head, .card, .stat, .use-list li, .faq-item, .term, .incident-box, .contact-mail, .cta-in"
      );
      var groups = new Map();
      targets.forEach(function (el) {
        var key = el.parentElement;
        var n = (groups.get(key) || 0);
        groups.set(key, n + 1);
        el.classList.add("reveal");
        if (n < 8) el.style.transitionDelay = (n * 70) + "ms";
      });
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("in");
            io.unobserve(entry.target);
          }
        });
      }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
      targets.forEach(function (el) { io.observe(el); });
    }
  }
})();

/* --- v4 additions -------------------------------------------------------
   1) Repair legacy nav hrefs written before the template nav fix
      ("/ensolutions/x" -> "/en/solutions/x").
   2) Remap mega-menu product links that collapsed to a single wrong
      target ("/{loc}/products/ai-spm" for every product).
   3) Surface the v4 sections (blog, compliance, pricing, support) in
      the Resources mega-menu column and the footer, on pages generated
      before those sections existed. Idempotent. */
(function () {
  "use strict";
  var LANG = (document.documentElement.getAttribute("lang") || "en").slice(0, 2) === "fr" ? "fr" : "en";
  var LINKS = LANG === "fr"
    ? [["Blog", "blog"], ["Conformité", "compliance"], ["Offres", "pricing"], ["Assistance", "support"]]
    : [["Blog", "blog"], ["Compliance", "compliance"], ["Pricing", "pricing"], ["Support", "support"]];

  /* 1) Missing slash after the locale prefix on legacy pages. */
  Array.prototype.forEach.call(document.querySelectorAll("a[href]"), function (a) {
    var h = a.getAttribute("href");
    if (h && (h.indexOf("/en") === 0 || h.indexOf("/fr") === 0) && h.charAt(3) !== "/") {
      a.setAttribute("href", "/" + h.slice(1, 3) + "/" + h.slice(3));
    }
  });

  /* 2) Product links collapsed to a single wrong target. */
  var SLUGS = {
    "Next-Generation Firewall (NGFW)": "ngfw",
    "Web Application Firewall (WAF)": "waf",
    "DDoS Protection": "ddos-protection",
    "Protective DNS": "dns-protection",
    "API Security": "api-security",
    "Secure Access Service Edge (SASE)": "sase",
    "Zero Trust Network Access (ZTNA)": "ztna",
    "SD-WAN": "sd-wan",
    "Cloud Access Security Broker (CASB)": "casb",
    "Email Security": "email-security",
    "Data Loss Prevention (DLP)": "dlp",
    "Endpoint Protection Platform (EPP)": "epp",
    "Endpoint Detection & Response (EDR)": "edr",
    "Extended Detection & Response (XDR)": "xdr",
    "SIEM — Security Information & Event Management": "siem",
    "SOAR — Security Orchestration, Automation & Response": "soar",
    "Threat Intelligence Platform (TIP)": "threat-intelligence",
    "Vulnerability Management": "vulnerability-management",
    "Attack Surface Management (ASM)": "attack-surface-management",
    "Cloud-Native Application Protection Platform (CNAPP)": "cnapp",
    "Cloud Security Posture Management (CSPM)": "cspm",
    "Cloud Workload Protection Platform (CWPP)": "cwpp",
    "Cloud Infrastructure Entitlement Management (CIEM)": "ciem",
    "Kubernetes & Container Security": "kubernetes-container-security",
    "Identity & Access Management (IAM)": "iam",
    "Privileged Access Management (PAM)": "pam",
    "Identity Threat Detection & Response (ITDR)": "itdr",
    "Secrets Management": "secrets-management",
    "AI Gateway": "ai-gateway",
    "AI Runtime Security": "ai-runtime-security",
    "AI Security Posture Management (AI-SPM)": "ai-spm",
    "Pare-feu nouvelle génération (NGFW)": "ngfw",
    "Pare-feu applicatif (WAF)": "waf",
    "Protection contre les attaques DDoS": "ddos-protection",
    "DNS protectif": "dns-protection",
    "Sécurité des API": "api-security",
    "SASE (Secure Access Service Edge)": "sase",
    "Accès réseau Zero Trust (ZTNA)": "ztna",
    "Courtier de sécurité d'accès au cloud (CASB)": "casb",
    "Sécurité de la messagerie": "email-security",
    "Prévention des fuites de données (DLP)": "dlp",
    "Plateforme de protection des terminaux (EPP)": "epp",
    "Détection et réponse sur les terminaux (EDR)": "edr",
    "Détection et réponse étendue (XDR)": "xdr",
    "SIEM — gestion des informations et événements de sécurité": "siem",
    "SOAR — orchestration, automatisation et réponse de sécurité": "soar",
    "Plateforme de renseignement sur les menaces (TIP)": "threat-intelligence",
    "Gestion des vulnérabilités": "vulnerability-management",
    "Gestion de la surface d'attaque (ASM)": "attack-surface-management",
    "Plateforme de protection des applications cloud-natives (CNAPP)": "cnapp",
    "Gestion de la posture de sécurité du cloud (CSPM)": "cspm",
    "Plateforme de protection des charges de travail cloud (CWPP)": "cwpp",
    "Gestion des droits d'infrastructure cloud (CIEM)": "ciem",
    "Sécurité Kubernetes et des conteneurs": "kubernetes-container-security",
    "Gestion des identités et des accès (IAM)": "iam",
    "Gestion des accès à privilèges (PAM)": "pam",
    "Détection et réponse aux menaces sur les identités (ITDR)": "itdr",
    "Gestion des secrets": "secrets-management",
    "Passerelle IA (AI Gateway)": "ai-gateway",
    "Sécurité IA à l'exécution (AI Runtime Security)": "ai-runtime-security",
    "Gestion de la posture de sécurité de l'IA (AI-SPM)": "ai-spm"
  };
  Array.prototype.forEach.call(document.querySelectorAll('a[href*="/products/ai-spm"]'), function (a) {
    var t = (a.textContent || "").trim();
    var slug = SLUGS[t];
    if (slug && slug !== "ai-spm") {
      a.setAttribute("href", a.getAttribute("href").replace(/\/products\/ai-spm$/, "/products/" + slug));
    }
  });

  /* 3) v4 sections in the Resources mega-menu column and footer column. */
  function ensure(ul, beforeLast) {
    LINKS.forEach(function (item) {
      var href = "/" + LANG + "/" + item[1];
      if (ul.querySelector('a[href="' + href + '"]')) return;
      var a = document.createElement("a");
      a.href = href;
      a.textContent = item[0];
      var liEl = document.createElement("li");
      liEl.appendChild(a);
      if (beforeLast && ul.lastElementChild && ul.lastElementChild.tagName === "LI") {
        ul.insertBefore(liEl, ul.lastElementChild);
      } else {
        ul.appendChild(liEl);
      }
    });
  }
  Array.prototype.forEach.call(document.querySelectorAll(".mega-col"), function (col) {
    var h = col.querySelector(".mega-col-h");
    if (!h) return;
    var t = (h.textContent || "").trim();
    if (t === (LANG === "fr" ? "Ressources" : "Resources")) {
      var ul = col.querySelector("ul");
      if (ul) ensure(ul, true);
    }
  });
  Array.prototype.forEach.call(document.querySelectorAll(".footer-col"), function (col) {
    var h = col.querySelector(".footer-h");
    if (!h) return;
    var t = (h.textContent || "").trim();
    if (t === (LANG === "fr" ? "Ressources" : "Resources")) {
      var ul = col.querySelector("ul");
      if (ul) ensure(ul, false);
    }
  });
})();
