/* Harch Security — v1 behaviors. No dependencies. */
(function () {
  'use strict';

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* reveal on scroll */
  var els = Array.prototype.slice.call(document.querySelectorAll('[data-reveal]'));
  function show(el) { el.classList.add('in'); }
  if (reduce || !('IntersectionObserver' in window) || els.length === 0) {
    els.forEach(show);
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { show(e.target); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    els.forEach(function (el) { io.observe(el); });
  }

  /* footer year */
  var yr = document.getElementById('yr');
  if (yr) yr.textContent = String(new Date().getFullYear());

  /* telemetry — illustrative highlight cycle (values are not live data) */
  var tele = document.getElementById('tele');
  if (tele && !reduce) {
    var rows = Array.prototype.slice.call(tele.querySelectorAll('tr'));
    if (rows.length) {
      var i = 0;
      window.setInterval(function () {
        rows.forEach(function (r) { r.classList.remove('tick'); });
        rows[i % rows.length].classList.add('tick');
        i += 1;
      }, 2400);
    }
  }

  /* pulse line — illustrative signal, decorative only */
  var cv = document.getElementById('pulse');
  if (cv && cv.getContext && !reduce) {
    var ctx = cv.getContext('2d');
    var t = 0, W = cv.width, H = cv.height;
    (function draw() {
      ctx.clearRect(0, 0, W, H);
      ctx.strokeStyle = 'rgba(200, 162, 75, 0.85)';
      ctx.lineWidth = 1;
      ctx.beginPath();
      for (var x = 0; x <= W; x += 2) {
        var y = H / 2 + Math.sin((x + t) * 0.055) * (H / 4) * (0.55 + 0.45 * Math.sin(x * 0.012 + t * 0.004));
        if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.stroke();
      t += 1.4;
      window.requestAnimationFrame(draw);
    })();
  }
})();
