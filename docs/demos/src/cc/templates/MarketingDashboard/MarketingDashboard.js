/* Marketing Dashboard (Control Centre) — renders the cards from marketing-dashboard-data.js.
 * Chart colours are read from the tokens and redrawn when the theme changes. */
(function () {
  'use strict';
  var page = document.querySelector('.cc-marketing');
  if (!page || typeof MD === 'undefined') return;

  var NUM = new Intl.NumberFormat('en-GB');
  var REDUCED = matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* Fixed series order, checked for colour-blind separation in light and dark (2026-12-17). */
  var SERIES = ['lagoon', 'purple', 'orange-radix', 'violet-radix', 'pink'];
  function tok(n) { return getComputedStyle(document.documentElement).getPropertyValue(n).trim(); }
  function seriesVar(i) { return 'var(--ao-accent-' + SERIES[i] + '-solid)'; }
  function series(i) { return tok('--ao-accent-' + SERIES[i] + '-solid'); }
  function $(s) { return page.querySelector(s); }
  function each(s, fn) { page.querySelectorAll(s).forEach(fn); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function icon(n) { return '<i data-lucide="' + n + '" aria-hidden="true"></i>'; }
  function icons() { if (window.lucide) window.lucide.createIcons(); }
  function signed(n) { return (n >= 0 ? '+' : '−') + Math.abs(n) + '%'; }

  /* ── Full width: the cards go flush, as Live Dashboard ── */
  var shell = document.querySelector('.cc-control');
  function mirror(mode) { page.classList.toggle('cc-live--full', mode === 'full'); }
  document.addEventListener('cc:width', function (e) { mirror(e.detail.mode); });
  mirror(shell ? shell.getAttribute('data-cc-width') : 'standard');

  /* ── Static parts ── */
  function badge(d, good) {
    return '<span class="badge badge--sm badge--' + (good ? 'success' : 'danger') + '">' +
      icon(d >= 0 ? 'arrow-up' : 'arrow-down') + signed(d) + '</span>';
  }
  function legend(rows, unit) {
    return rows.map(function (r, i) {
      return '<li><span class="cc-marketing-swatch" style="--mk-colour:' + seriesVar(i) + '"></span>' + esc(r.label) + ' <strong>' + r.value + unit + '</strong></li>';
    }).join('');
  }
  function moved(pair, text) {
    return '<span class="cc-marketing-trend-value ' + (pair[1] ? 'cc-marketing-up' : 'cc-marketing-down') + '">' + icon(pair[1] ? 'arrow-up' : 'arrow-down') +
      '<span class="cc-live__visually-hidden">' + (pair[1] ? 'Up, ' : 'Down, ') + '</span>' + text + '</span>';
  }
  function share(v, pct) { return NUM.format(v) + ' <span class="cc-marketing__share">(' + pct.toFixed(2) + '%)</span>'; }

  $('[data-metrics]').innerHTML = MD.metrics.map(function (m) {
    return '<div class="metric-strip__item"><dt class="metric-strip__label">' + esc(m.label) + '</dt>' +
      '<dd class="metric-strip__figure"><span class="metric-strip__value">' + m.value + '</span>' + badge(m.delta, m.good) + '</dd>' +
      '<dd class="metric-strip__versus">' + m.versus + '</dd></div>';
  }).join('');

  $('[data-trends]').innerHTML = MD.trends.map(function (t) {
    return '<div class="cc-marketing__trend"><div class="cc-marketing__trend-head"><div class="metric-strip__item">' +
      '<h3 class="metric-strip__label">' + t.label + '</h3><p class="metric-strip__figure"><span class="metric-strip__value">' + t.value + '</span></p></div>' +
      badge(t.delta, t.good) + '</div><div class="cc-marketing__trend-canvas"><canvas role="img" data-chart="' + t.key + '" aria-label="' +
      esc(t.label + ' over the month: ' + t.data.map(function (v, i) { return MD.trendLabels[i] + ' ' + t.prefix + v + t.suffix; }).join(', ')) + '"></canvas></div></div>';
  }).join('');

  $('[data-devices]').innerHTML = MD.devices.map(function (d, i) {
    return '<li class="split-bar__part" style="--split-bar-share:' + d.share + ';--split-bar-colour:' + seriesVar(i) + '">' +
      '<span class="split-bar__label">' + icon(d.icon) + d.label + '</span><span class="split-bar__value">' + d.share + '%</span>' +
      '<span class="split-bar__note">' + d.visits + ' visits</span><span class="split-bar__segment" aria-hidden="true"></span></li>';
  }).join('');

  $('[data-performance]').innerHTML = MD.performance.map(function (p) {
    return '<div class="stat-grid__item"><dd class="stat-grid__change' + (p.good ? '' : ' stat-grid__change--bad') + '">' + signed(p.delta) +
      icon(p.delta >= 0 ? 'arrow-up' : 'arrow-down') + '</dd><dd class="stat-grid__value">' + p.value + '</dd><dt class="stat-grid__label">' + p.label + '</dt></div>';
  }).join('');

  $('[data-legend="targets"]').innerHTML = legend(MD.targets, '%');
  $('[data-legend="traffic"]').innerHTML = legend(MD.traffic, '%');
  $('[data-legend="os"]').innerHTML = legend(MD.os, '%');

  $('[data-countries]').innerHTML = MD.countries.filter(function (c) { return c.name; }).map(function (c) {
    return '<tr><td>' + c.name + '</td><td class="cc-live__num">' + moved(c.visitors, NUM.format(c.visitors[0])) + '</td><td class="cc-live__num">' +
      moved(c.customers, NUM.format(c.customers[0])) + '</td><td class="cc-live__num">' + moved(c.rate, c.rate[0].toFixed(2) + '%') + '</td></tr>';
  }).join('');

  $('[data-pages]').innerHTML = MD.pages.map(function (p) {
    return '<tr><td class="cc-marketing__path">' + esc(p[0]).replace(/(.)\//g, '$1/<wbr>') + '</td><td class="cc-live__num">' + share(p[1], p[2]) + '</td><td class="cc-live__num">' + share(p[3], p[4]) +
      '</td><td class="cc-live__num">' + p[5] + '</td><td class="cc-live__num">' + share(p[6], p[7]) + '</td><td class="cc-live__num">' + p[8].toFixed(2) + '%</td></tr>';
  }).join('');

  /* ── Heatmap and world map ── */
  Heatmap.render($('[data-heatmap]'), {
    rowHeading: 'Day', columns: MD.hours,
    rows: MD.heat.map(function (r) { return { label: r[0], values: r[1] }; }),
    format: function (v, day, hour) { return day + ' ' + hour + ' · ' + NUM.format(v) + ' users'; }
  });
  var visitors = {};
  MD.countries.forEach(function (c) { visitors[c.code] = c.visitors[0]; });
  GeoMap.render($('[data-map]'), { data: visitors, format: function (v) { return NUM.format(v) + ' visitors'; }, empty: 'no sessions' });

  /* ── The trend charts' figures as a table ── */
  $('[data-trend-rows]').innerHTML = MD.trendLabels.map(function (d, i) {
    return '<tr><td>' + d + '</td>' + MD.trends.map(function (t) { return '<td class="cc-live__num">' + t.prefix + t.data[i] + t.suffix + '</td>'; }).join('') + '</tr>';
  }).join('');

  /* ── Charts ── */
  var charts = {};
  function tooltip(label) {
    return { backgroundColor: tok('--ao-surface-invert'), titleColor: tok('--ao-text-invert'), bodyColor: tok('--ao-text-invert'),
      padding: 10, cornerRadius: 6, boxPadding: 4, usePointStyle: true, callbacks: { label: label } };
  }
  function make(key, config, quiet) {
    if (charts[key]) charts[key].destroy();
    config.options = Object.assign({ responsive: true, maintainAspectRatio: false, animation: REDUCED || quiet ? false : { duration: 400 } }, config.options);
    charts[key] = new Chart($('[data-chart="' + key + '"]'), config);
  }
  function round(key, rows, unit, options, quiet) {
    make(key, {
      type: 'doughnut',
      data: { labels: rows.map(function (r) { return r.label; }), datasets: [{ data: rows.map(function (r) { return r.value; }),
        backgroundColor: rows.map(function (r, i) { return series(i); }), borderColor: tok('--ao-surface-primary'), borderWidth: 2 }] },
      options: Object.assign({ plugins: { legend: { display: false }, tooltip: tooltip(function (c) { return ' ' + c.label + ': ' + c.formattedValue + unit; }) } }, options)
    }, quiet);
  }

  function drawTrends(quiet) {
    var colour = series(0);
    MD.trends.forEach(function (t) {
      make(t.key, {
        type: 'line',
        data: { labels: MD.trendLabels, datasets: [{ data: t.data, borderColor: colour, borderWidth: 2, fill: true, cubicInterpolationMode: 'monotone',
          pointRadius: 0, pointHoverRadius: 5, pointHoverBackgroundColor: colour, pointHoverBorderColor: tok('--ao-surface-primary'), pointHoverBorderWidth: 2,
          backgroundColor: function (ctx) {
            var a = ctx.chart.chartArea; if (!a) return colour + '20';
            var g = ctx.chart.ctx.createLinearGradient(0, a.top, 0, a.bottom);
            g.addColorStop(0, colour + '40'); g.addColorStop(1, colour + '00'); return g;
          } }] },
        options: {
          layout: { padding: { top: 6 } }, interaction: { mode: 'index', intersect: false },
          plugins: { legend: { display: false }, tooltip: tooltip(function (c) { return ' ' + t.label + ': ' + t.prefix + c.formattedValue + t.suffix; }) },
          scales: { y: { display: false, grace: '15%' }, x: { grid: { display: false }, border: { display: false },
            ticks: { color: tok('--ao-text-contrast'), maxRotation: 0,
              callback: function (v, i) { return i === 0 || i === 3 || i === 6 ? MD.trendLabels[i] : ''; },
              autoSkip: false, align: 'inner' } } }
        }
      }, quiet);
    });
  }

  function drawTargets(quiet) {
    var track = tok('--ao-surface-secondary');
    make('targets', {
      type: 'doughnut',
      data: { labels: ['Reached', 'To go'], datasets: MD.targets.map(function (t, i) {
        return { label: t.label, data: [t.value, 100 - t.value], backgroundColor: [series(i), track], borderColor: tok('--ao-surface-primary'), borderWidth: 3 };
      }) },
      options: { cutout: '45%', plugins: { legend: { display: false }, tooltip: Object.assign(
        tooltip(function (c) { return ' ' + c.dataset.label + ': ' + c.dataset.data[0] + '% of target'; }),
        { filter: function (c) { return c.dataIndex === 0; } }) } }
    }, quiet);
  }

  /* Referrers: the device checkboxes filter the ring and the table. None ticked means all. */
  function drawReferrers(quiet) {
    var on = []; each('[data-device]', function (c) { if (c.checked) on.push(+c.value); });
    var rows = MD.referrers.map(function (r) {
      var part = on.length ? on.reduce(function (s, i) { return s + r.split[i]; }, 0) : 1;
      return { label: r.label, value: +(r.visitors * part).toFixed(1), views: +(r.views * part).toFixed(1) };
    });
    var total = rows.reduce(function (s, r) { return s + r.value; }, 0);
    $('[data-referrer-total]').textContent = total.toFixed(1) + 'k';
    $('[data-legend="referrers"]').innerHTML = legend(rows.map(function (r) { return { label: r.label, value: Math.round(r.value / total * 100) }; }), '%');
    $('[data-referrers]').innerHTML = rows.map(function (r, i) {
      return '<tr><td><span class="cc-marketing-table__name"><span class="cc-marketing-swatch" style="--mk-colour:' + seriesVar(i) + '"></span>' + r.label + '</span></td>' +
        '<td class="cc-live__num">' + r.views.toFixed(1) + 'k</td><td class="cc-live__num">' + r.value.toFixed(1) + 'k</td></tr>';
    }).join('');
    if (window.Chart) round('referrers', rows, 'k visitors', { cutout: '78%' }, quiet);
  }
  each('[data-device]', function (c) { c.addEventListener('change', function () { drawReferrers(false); }); });

  function drawAll(quiet) {
    drawReferrers(quiet);
    if (!window.Chart) return;
    Chart.defaults.font.family = 'Inter, sans-serif'; Chart.defaults.font.size = 12;
    drawTrends(quiet); drawTargets(quiet);
    round('traffic', MD.traffic, '%', { cutout: 0 }, quiet);
    round('os', MD.os, '%', { cutout: '62%', rotation: -90, circumference: 180 }, quiet);
  }
  drawAll(false);
  new MutationObserver(function () { drawAll(true); }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });

  /* ── Period pickers. TODO(backend:MarketingDashboard) marketing-period: the label changes, the
     figures do not → refetch the card for the chosen period. ── */
  var DAY = new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'short' });
  each('.cc-marketing-period', function (root) {
    var label = root.querySelector('[data-period-label]'), dates = root.querySelectorAll('input[type="date"]');
    root.addEventListener('click', function (e) {
      var item = e.target.closest('[data-period]');
      if (!item) return;
      label.textContent = item.dataset.period;
      dates.forEach(function (d) { d.value = ''; });
      root.querySelectorAll('[data-period]').forEach(function (i) {
        i.classList.toggle('dropdown-item--selected', i === item); i.setAttribute('aria-checked', i === item);
      });
    });
    dates.forEach(function (d) {
      d.addEventListener('change', function () {
        dates[1].min = dates[0].value; dates[0].max = dates[1].value;
        if (!dates[0].value || !dates[1].value || dates[0].value > dates[1].value) return;
        label.textContent = DAY.format(new Date(dates[0].value)) + ' – ' + DAY.format(new Date(dates[1].value));
        root.querySelectorAll('[data-period]').forEach(function (i) { i.classList.remove('dropdown-item--selected'); i.setAttribute('aria-checked', 'false'); });
      });
    });
  });

  /* ── Info tips: Escape closes, leaving re-arms ── */
  each('.cc-marketing-tip', function (t) {
    t.addEventListener('keydown', function (e) { if (e.key === 'Escape') t.classList.add('cc-marketing-tip--closed'); });
    ['pointerleave', 'focusout'].forEach(function (n) { t.addEventListener(n, function () { t.classList.remove('cc-marketing-tip--closed'); }); });
  });

  /* ── Ask Affino AI: open the assistant with the question ready to send ── */
  page.addEventListener('click', function (e) {
    var ask = e.target.closest('[data-ask]');
    if (ask) {
      e.stopPropagation();
      var panel = document.getElementById('ai-assistant');
      if (panel.classList.contains('ai-assistant--hidden')) document.querySelector('[data-cc-ai-toggle]').click();
      var box = panel.querySelector('.msg-input__textarea');
      if (ask.dataset.ask) { box.value = ask.dataset.ask; box.dispatchEvent(new Event('input', { bubbles: true })); }
      box.focus();
      return;
    }
    if (e.target.closest('a[href="#"]')) e.preventDefault();  /* TODO(backend:MarketingDashboard) marketing-reports: link each to its report */

    var dl = e.target.closest('[data-download]');
    if (!dl) return;
    var rows = dl.dataset.download === 'pages'
      ? [['Page', 'Pageviews', 'Pageviews %', 'Unique pageviews', 'Unique pageviews %', 'Avg. time on page', 'Entrances', 'Entrances %', 'Bounce rate %']].concat(MD.pages)
      : [['Source', 'Share %']].concat(MD.traffic.map(function (t) { return [t.label, t.value]; }));
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([rows.map(function (r) { return r.join(','); }).join('\n')], { type: 'text/csv' }));
    a.download = dl.dataset.download + '.csv'; a.click(); URL.revokeObjectURL(a.href);
  });

  icons();
})();
