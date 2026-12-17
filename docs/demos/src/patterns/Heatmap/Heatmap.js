/* Heatmap: draws the grid into `.heatmap` (Heatmap.css). Needs src/utils/pointer-tip.js.
 *   Heatmap.render(host, {
 *     rowHeading: 'Day', columns: ['08:00', ...], rows: [{ label: 'Mon', values: [412, ...] }, ...],
 *     format: function (value, row, column) { return 'Mon 08:00 · 412 users'; }   // pointer tip
 *   })
 * Shades run from the lowest value to the highest. The host takes role="table" and its own label. */
(function () {
  'use strict';
  if (window.Heatmap) return;
  var NUM = new Intl.NumberFormat('en-GB');
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function render(host, o) {
    var all = o.rows.reduce(function (a, r) { return a.concat(r.values); }, []);
    var min = Math.min.apply(null, all), span = Math.max.apply(null, all) - min || 1;
    var format = o.format || function (v, r, c) { return r + ' ' + c + ' · ' + NUM.format(v); };
    host.setAttribute('role', 'table');
    host.style.setProperty('--heatmap-columns', o.columns.length);
    host.innerHTML = o.rows.map(function (r) {
      return '<div class="heatmap__row" role="row"><span class="heatmap__day" role="rowheader">' + esc(r.label) + '</span>' + r.values.map(function (v, i) {
        return '<span class="heatmap__cell" role="cell" data-tip="' + esc(format(v, r.label, o.columns[i])) + '" style="--heatmap-level:' +
          ((v - min) / span).toFixed(3) + '"><span class="heatmap__value">' + NUM.format(v) + '</span></span>';
      }).join('') + '</div>';
    }).join('') + '<div class="heatmap__row heatmap__row--head" role="row"><span class="heatmap__day" role="columnheader"><span class="heatmap__value">' +
      esc(o.rowHeading || '') + '</span></span>' + o.columns.map(function (c) { return '<span class="heatmap__hour" role="columnheader">' + esc(c) + '</span>'; }).join('') + '</div>';
    if (!host.dataset.heatmapTip && window.PointerTip) {
      host.dataset.heatmapTip = '1';
      window.PointerTip.attach(host, function (t) { var c = t.closest && t.closest('.heatmap__cell'); return c && c.dataset.tip; });
    }
  }
  window.Heatmap = { render: render };
})();
