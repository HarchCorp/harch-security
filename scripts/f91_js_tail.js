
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
    if (closeBtn) closeBtn.focus();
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
