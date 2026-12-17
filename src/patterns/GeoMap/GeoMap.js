/* GeoMap: draws the outlines into `.geo-map__svg` and runs zoom and move. Needs world-map-data.js and
 * src/utils/pointer-tip.js.
 *   GeoMap.render(host, {
 *     data: { US: 345756, GB: 234233 },                       // ISO 3166 two-letter codes
 *     format: function (value) { return '345,756 visitors'; },
 *     empty: 'no sessions'
 *   })
 * The map is an image to screen readers: label the svg, and put the values in a table beside it. */
(function () {
  'use strict';
  if (window.GeoMap) return;
  var NUM = new Intl.NumberFormat('en-GB');
  var LEVELS = [1, 1.5, 2.5, 4];
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function render(host, o) {
    var map = window.WORLD_MAP, svg = host.querySelector('.geo-map__svg');
    var data = o.data || {}, max = Math.max.apply(null, Object.keys(data).map(function (k) { return data[k]; }).concat(1));
    var format = o.format || NUM.format;
    svg.innerHTML = Object.keys(map.countries).map(function (code) {
      var c = map.countries[code], v = data[code];
      return '<path d="' + c.d + '" class="geo-map__country' + (v ? ' geo-map__country--data" style="--geo-map-level:' + (v / max).toFixed(3) : '') +
        '" data-tip="' + esc(c.n + ' · ' + (v ? format(v) : o.empty || 'no data')) + '"></path>';
    }).join('');
    if (host.dataset.geoMapReady) return;   /* a second render only repaints */
    host.dataset.geoMapReady = '1';

    var W = map.width, H = map.height, level = 0, cx = W / 2, cy = H / 2, drag = null;
    var zoomIn = host.querySelector('[data-zoom="in"]'), zoomOut = host.querySelector('[data-zoom="out"]');
    function draw() {
      var w = W / LEVELS[level], h = H / LEVELS[level];
      cx = Math.min(W - w / 2, Math.max(w / 2, cx));
      cy = Math.min(H - h / 2, Math.max(h / 2, cy));
      svg.setAttribute('viewBox', [cx - w / 2, cy - h / 2, w, h].join(' '));
      host.classList.toggle('geo-map--zoomed', level > 0);
      if (level) svg.setAttribute('tabindex', '0'); else svg.removeAttribute('tabindex');
      zoomIn.disabled = level === LEVELS.length - 1;
      zoomOut.disabled = level === 0;
    }
    function zoom(step) {
      if (level === 0) { cx = W * 0.5; cy = H * 0.36; }   /* the first step centres on Europe and the Atlantic */
      level = Math.min(LEVELS.length - 1, Math.max(0, level + step));
      draw();
      /* A button that has just disabled itself drops focus; hand it to the other one. */
      if (zoomIn.disabled) zoomOut.focus(); else if (zoomOut.disabled) zoomIn.focus();
    }
    zoomIn.addEventListener('click', function () { zoom(1); });
    zoomOut.addEventListener('click', function () { zoom(-1); });

    function scale() { return W / LEVELS[level] / svg.getBoundingClientRect().width; }
    svg.addEventListener('pointerdown', function (e) {
      if (!level || e.button) return;
      drag = { x: e.clientX, y: e.clientY, cx: cx, cy: cy, moved: false };
      if (window.PointerTip) window.PointerTip.hide();
      svg.setPointerCapture(e.pointerId);
      host.classList.add('geo-map--dragging');
    });
    svg.addEventListener('pointermove', function (e) {
      if (!drag) return;
      var dx = e.clientX - drag.x, dy = e.clientY - drag.y, k = scale();
      if (Math.abs(dx) + Math.abs(dy) > 4) drag.moved = true;
      if (!drag.moved) return;
      cx = drag.cx - dx * k; cy = drag.cy - dy * k;
      draw();
    });
    svg.addEventListener('pointerup', function (e) {
      if (drag && !drag.moved) {   /* a plain click centres the map there, so moving never needs a drag */
        var r = svg.getBoundingClientRect(), k = scale();
        cx += (e.clientX - r.left - r.width / 2) * k; cy += (e.clientY - r.top - r.height / 2) * k;
        draw();
      }
      end();
    });
    svg.addEventListener('pointercancel', end);
    function end() { drag = null; host.classList.remove('geo-map--dragging'); }
    svg.addEventListener('keydown', function (e) {
      var move = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key];
      if (!move || !level) return;
      e.preventDefault();
      cx += move[0] * W / LEVELS[level] / 8; cy += move[1] * H / LEVELS[level] / 8;
      draw();
    });
    if (window.PointerTip) window.PointerTip.attach(svg, function (t) { return !drag && t.dataset && t.dataset.tip; });
    draw();
  }
  window.GeoMap = { render: render };
})();
