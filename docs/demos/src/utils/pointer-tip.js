/* PointerTip: our Tooltip following the pointer, for marks too small or too many to each carry one
 * (heatmap cells, map countries). Needs Tooltip.css.
 *   PointerTip.attach(host, function (target) { return 'text' or null; })
 * The text is a visual extra (aria-hidden): the host must give its values to screen readers itself. */
(function () {
  'use strict';
  if (window.PointerTip) return;
  var tip = null;
  function el() {
    if (tip) return tip;
    tip = document.createElement('div');
    tip.className = 'tooltip';
    tip.setAttribute('aria-hidden', 'true');
    tip.style.cssText = 'position:fixed;inset:0 auto auto 0;z-index:20;display:none;pointer-events:none;' +
      'padding:var(--ao-spacing-3) var(--ao-spacing-4);border-radius:var(--ao-radius-md)';
    document.body.appendChild(tip);
    return tip;
  }
  function hide() { if (tip) tip.style.display = 'none'; }
  function attach(host, textFor) {
    host.addEventListener('pointermove', function (e) {
      var text = textFor(e.target);
      if (!text) { hide(); return; }
      var t = el();
      t.textContent = text;
      t.style.display = 'flex';
      var r = t.getBoundingClientRect();
      t.style.transform = 'translate(' + Math.max(8, Math.min(innerWidth - r.width - 8, e.clientX + 12)) + 'px,' +
        Math.max(8, e.clientY - r.height - 12) + 'px)';
    });
    host.addEventListener('pointerleave', hide);
    host.addEventListener('pointercancel', hide);
  }
  window.PointerTip = { attach: attach, hide: hide };
})();
