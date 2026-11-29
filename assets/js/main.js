/* Harch Security — main.js v6
   Nav behaviors, A-Z product filtering, subtle scroll reveal.
   No dependencies, progressive enhancement. */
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

  /* NOTE: no scroll-reveal by design (v6) — Cloudflare-grade pages render
     fully static; animated reveals caused ghost/empty sections in captures
     and mid-animation fades on tablets. */
})();
