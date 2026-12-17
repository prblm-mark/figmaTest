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

  /* ── Card order and hiding (designer, 2026-12-17; code-first, after the record sidebar's FactPanels) ──
   * The cards in the two columns can be dragged by their heads into either column. Overview and
   * Top pages stay full width and move as whole rows, above or below the two columns (which move
   * as one block) and each other (designer, 2026-12-17). Controls in a head never start a drag.
   * Keyboard: the head is focusable; ↑ / ↓ move the card in its column, ← / → to the other column;
   * on a full-width card ↑ / ↓ move it one row.
   * Pointer devices only, as the sidebar; a saved order still applies on touch.
   * Every card, the full-width two included, has Hide card in its actions menu (the ellipsis
   * Website traffic already had; the others get one). The header kebab lists the hidden cards to
   * show one at a time, and Reset layout puts the default order back and shows them all.
   * TODO(backend:MarketingDashboard) marketing-card-order: order and hidden cards live in localStorage
   *   for the demo → save per user { dashboard: 'marketing', full: [cardId | 'columns'…],
   *   columns: [[cardId…], [cardId…]], hidden: [cardId…] } and render with it server-side. Unknown / new cards keep their default
   *   column and show. */
  var layout = $('.cc-marketing__layout');
  var cols = layout ? Array.prototype.slice.call(layout.querySelectorAll(':scope > .cc-marketing__col')) : [];
  if (cols.length) {
    var ORDER_KEY = 'cc-marketing-dashboard-order';
    var HIDDEN_KEY = 'cc-marketing-dashboard-hidden';
    var CARD = ':scope > .cc-live__card';
    var CONTROLS = 'button, a, input, select, textarea, label, .dropdown, .cc-marketing-tip';
    var slice = function (l) { return Array.prototype.slice.call(l); };
    var cardsIn = function (col) { return slice(col.querySelectorAll(CARD)); };
    var shownIn = function (col) { return cardsIn(col).filter(function (c) { return !c.hidden; }); };
    var idOf = function (c) { return c.getAttribute('aria-labelledby'); };
    var titleOf = function (c) { var h = document.getElementById(idOf(c)); return h ? h.textContent : 'Card'; };
    var defaults = cols.map(function (col) { return cardsIn(col).map(idOf); });
    var byId = {};
    cols.forEach(function (col) { cardsIn(col).forEach(function (c) { byId[idOf(c)] = c; }); });
    // Every card that can be hidden: the column cards plus the full-width Overview and Top pages.
    var fulls = slice(layout.querySelectorAll(':scope > [aria-labelledby]'));
    var allCards = fulls.concat(Object.keys(byId).map(function (id) { return byId[id]; }));
    var fullById = function (id) { return fulls.filter(function (f) { return idOf(f) === id; })[0]; };

    /* Rows of the layout: each full-width card, and 'columns' for the two columns as one block. */
    var COLS = 'columns';
    var fullOrder = function () {
      var out = [];
      slice(layout.children).forEach(function (el) {
        if (el === cols[0]) out.push(COLS);
        else if (fulls.indexOf(el) >= 0) out.push(idOf(el));
      });
      return out;
    };
    var defaultFull = fullOrder();
    var applyFull = function (order) {
      var rows = order.filter(function (t, i) { return (t === COLS || fullById(t)) && order.indexOf(t) === i; });
      defaultFull.forEach(function (t) { if (rows.indexOf(t) < 0) rows.push(t); });
      rows.forEach(function (t) {
        if (t === COLS) cols.forEach(function (c) { layout.appendChild(c); });
        else layout.appendChild(fullById(t));
      });
    };

    var apply = function (order) {
      var placed = {};
      order.forEach(function (ids, i) {
        if (!cols[i] || !Array.isArray(ids)) return;
        ids.forEach(function (id) { if (byId[id] && !placed[id]) { cols[i].appendChild(byId[id]); placed[id] = true; } });
      });
      defaults.forEach(function (ids, i) { ids.forEach(function (id) { if (!placed[id]) cols[i].appendChild(byId[id]); }); });
    };
    var store = function (key, value) {
      try { if (value === null) localStorage.removeItem(key); else localStorage.setItem(key, JSON.stringify(value)); } catch (err) { /* demo only */ }
    };
    var read = function (key) {
      try { return JSON.parse(localStorage.getItem(key) || 'null'); } catch (err) { return null; }
    };
    /* The columns end level only in the default layout, where the right column's ring and half ring
       grow to fill. Once cards move or hide, the gap can be a whole card tall and a growing chart
       balloons to fill it, so a changed layout lets each column end at its own height. */
    /* The header kebab lists each hidden card, in page order, so one can come back on its own. */
    var hiddenBox = document.querySelector('[data-hidden-cards]');
    var hiddenList = hiddenBox && hiddenBox.querySelector('[data-hidden-list]');
    var renderHidden = function () {
      if (!hiddenList) return;
      var hidden = slice(page.querySelectorAll('[aria-labelledby]')).filter(function (c) { return allCards.indexOf(c) >= 0 && c.hidden; });
      hiddenList.innerHTML = hidden.map(function (c) {
        var t = esc(titleOf(c));
        return '<li role="none"><button type="button" class="dropdown-item dropdown-item--sm" role="menuitem" data-card-show="' + esc(idOf(c)) +
          '" aria-label="Show ' + t + '">' + icon('eye') + '<span data-text="' + t + '">' + t + '</span></button></li>';
      }).join('');
      hiddenBox.hidden = !hidden.length;
      icons();
    };
    var sync = function () {
      renderHidden();
      var moved = JSON.stringify(cols.map(function (col) { return cardsIn(col).map(idOf); })) !== JSON.stringify(defaults) ||
        JSON.stringify(fullOrder()) !== JSON.stringify(defaultFull);
      var hidden = allCards.some(function (c) { return c.hidden; });
      layout.classList.toggle('cc-marketing__layout--custom', moved || hidden);
    };
    var saveOrder = function () { store(ORDER_KEY, { full: fullOrder(), columns: cols.map(function (col) { return cardsIn(col).map(idOf); }) }); sync(); };
    var saveHidden = function () {
      var ids = allCards.filter(function (c) { return c.hidden; }).map(idOf);
      store(HIDDEN_KEY, ids.length ? ids : null);
      sync();
    };
    var saved = read(ORDER_KEY);
    if (Array.isArray(saved)) apply(saved);  // the first form: columns only
    else if (saved && typeof saved === 'object') {
      if (Array.isArray(saved.columns)) apply(saved.columns);
      if (Array.isArray(saved.full)) applyFull(saved.full);
    }
    var savedHidden = read(HIDDEN_KEY);
    if (Array.isArray(savedHidden)) allCards.forEach(function (c) { if (savedHidden.indexOf(idOf(c)) >= 0) c.hidden = true; });
    sync();

    var announce = document.createElement('span');
    announce.className = 'cc-live__visually-hidden';
    announce.setAttribute('aria-live', 'polite');
    layout.appendChild(announce);
    var colName = function (col) { return cols.length === 2 ? (cols.indexOf(col) ? 'right column' : 'left column') : 'column ' + (cols.indexOf(col) + 1); };
    var say = function (card) {
      var col = card.parentNode;
      announce.textContent = titleOf(card) + ', position ' + (shownIn(col).indexOf(card) + 1) + ' of ' + shownIn(col).length + ', ' + colName(col);
    };

    /* Hide card: added to the card's own actions menu, or a menu made for it in the same form
       (Dropdown.js is a module, so it initialises these after this script has run). */
    allCards.forEach(function (card) {
      var title = titleOf(card);
      var item = '<li role="none"><button type="button" class="dropdown-item" role="menuitem" data-card-hide>' + icon('eye-off') +
        '<span data-text="Hide card">Hide card</span></button></li>';
      var trigger = card.querySelector(':scope > .cc-live__card-head .dropdown__trigger[aria-haspopup="menu"]');
      if (trigger) { trigger.parentNode.querySelector('.dropdown__list').insertAdjacentHTML('beforeend', item); return; }
      var menu = '<div class="dropdown cc-marketing-menu"><button type="button" class="btn btn--tertiary btn--sm btn--icon dropdown__trigger" aria-haspopup="menu" aria-expanded="false" aria-label="' +
        esc(title) + ' actions">' + icon('ellipsis') + '</button><div class="dropdown__panel" role="menu" aria-label="' + esc(title) +
        ' actions"><ul class="dropdown__list">' + item + '</ul></div></div>';
      var actions = card.querySelector(':scope > .datatables__toolbar .datatables__actions');
      if (actions) { actions.insertAdjacentHTML('beforeend', menu); return; }
      var head = card.querySelector(':scope > .cc-live__card-head');
      if (!head) return;
      // The head spreads its children apart, so a period button and the menu share one group.
      var period = head.querySelector(':scope > .cc-marketing-period');
      var group = document.createElement('div');
      group.className = 'cc-marketing__head-actions';
      if (period) group.appendChild(period);
      group.insertAdjacentHTML('beforeend', menu);
      head.appendChild(group);
    });
    var kebab = document.querySelector('.cc-header .cc-header__kebab');
    page.addEventListener('click', function (e) {
      var hide = e.target.closest('[data-card-hide]');
      if (!hide) return;
      var card = allCards.filter(function (c) { return c.contains(hide); })[0];
      if (!card) return;
      card.hidden = true;
      saveHidden();
      announce.textContent = titleOf(card) + ' hidden. Reset layout, in More actions, shows it again.';
      if (kebab) kebab.focus();
    });

    if (hiddenList) hiddenList.addEventListener('click', function (e) {
      var btn = e.target.closest('[data-card-show]');
      if (!btn) return;
      var card = allCards.filter(function (c) { return idOf(c) === btn.getAttribute('data-card-show'); })[0];
      if (!card) return;
      card.hidden = false;
      saveHidden();
      announce.textContent = titleOf(card) + ' shown';
      card.scrollIntoView({ block: 'nearest', behavior: REDUCED ? 'auto' : 'smooth' });
      var grip = card.querySelector('[data-card-grip]');
      if (grip) grip.focus({ preventScroll: true });
    });

    document.querySelector('[data-marketing-reset]').addEventListener('click', function () {
      apply(defaults);
      applyFull(defaultFull);
      allCards.forEach(function (c) { c.hidden = false; });
      store(ORDER_KEY, null);
      store(HIDDEN_KEY, null);
      sync();
      announce.textContent = 'Layout reset, every card shown';
    });

    if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
      allCards.forEach(function (card) {
        var head = card.querySelector(':scope > .cc-live__card-head, :scope > .datatables__toolbar');
        card.classList.add('cc-marketing__card--sortable');
        if (!head) return;
        head.setAttribute('tabindex', '0');
        head.setAttribute('data-card-grip', '');
        head.title = 'Drag to reorder, or press the arrow keys';
      });

      var dragging = null;
      // Only a press on the head itself (not a control in it) makes the card draggable.
      layout.addEventListener('mousedown', function (e) {
        var g = e.target.closest('[data-card-grip]');
        if (g && !e.target.closest(CONTROLS)) g.parentNode.setAttribute('draggable', 'true');
      });
      document.addEventListener('mouseup', function () {
        if (!dragging) allCards.forEach(function (c) { c.removeAttribute('draggable'); });
      });
      layout.addEventListener('dragstart', function (e) {
        dragging = e.target.closest && e.target.closest('.cc-marketing__card--sortable[draggable]');
        if (!dragging) return;
        e.dataTransfer.effectAllowed = 'move';
        e.dataTransfer.setData('text/plain', idOf(dragging));
        dragging.classList.add('cc-marketing__card--dragging');
      });
      layout.addEventListener('dragover', function (e) {
        if (!dragging) return;
        if (fulls.indexOf(dragging) >= 0) { e.preventDefault(); placeFull(e.clientY); return; }
        var col = e.target.closest('.cc-marketing__col');
        if (!col || col.parentNode !== layout) return;
        e.preventDefault();
        var over = e.target.closest('.cc-marketing__col > .cc-live__card');
        if (over === dragging) return;
        if (over) {
          var r = over.getBoundingClientRect();
          col.insertBefore(dragging, e.clientY > r.top + r.height / 2 ? over.nextSibling : over);
          return;
        }
        // Over a gap, or the empty end of a column: go before the first card whose middle is below.
        var next = shownIn(col).filter(function (c) {
          var b = c.getBoundingClientRect();
          return c !== dragging && e.clientY < b.top + b.height / 2;
        })[0];
        if (next) { if (dragging.nextElementSibling !== next) col.insertBefore(dragging, next); }
        else if (col.lastElementChild !== dragging) col.appendChild(dragging);
      });
      /* A full-width card goes before the first other row whose middle is below the pointer. The
         columns block is measured top of the higher column to bottom of the lower. */
      var placeFull = function (y) {
        var rows = fullOrder().filter(function (t) { return t !== idOf(dragging) && (t === COLS || !fullById(t).hidden); });
        var next = rows.filter(function (t) {
          var top, bottom;
          if (t === COLS) {
            var rs = cols.map(function (c) { return c.getBoundingClientRect(); });
            top = Math.min.apply(null, rs.map(function (r) { return r.top; }));
            bottom = Math.max.apply(null, rs.map(function (r) { return r.bottom; }));
          } else { var b = fullById(t).getBoundingClientRect(); top = b.top; bottom = b.bottom; }
          return y < (top + bottom) / 2;
        })[0];
        var order = fullOrder(), now = order.indexOf(idOf(dragging));
        if (next) {
          if (order[now + 1] !== next) layout.insertBefore(dragging, next === COLS ? cols[0] : fullById(next));
        } else if (now !== order.length - 1) layout.appendChild(dragging);
      };
      layout.addEventListener('drop', function (e) { if (dragging) e.preventDefault(); });
      /* Scroll while dragging. Browsers only auto-scroll the window, and here the page box
         (.cc-control__page) is the scroller, so near its top or bottom edge it scrolls itself, faster
         the nearer the pointer. dragover keeps firing as it scrolls, so the card keeps finding its
         place; above the page box (over the header) counts as the top edge. */
      var EDGE = 0.15;    // the outer 15% of the page box, top and bottom
      var MAX_STEP = 28;  // px per frame at the very edge
      var pointerY = null, frame = 0;
      var autoScroll = function () {
        frame = 0;
        if (!dragging || pointerY === null) return;
        var r = page.getBoundingClientRect(), zone = r.height * EDGE, step = 0;
        if (pointerY < r.top + zone) step = -Math.min(1, (r.top + zone - pointerY) / zone);
        else if (pointerY > r.bottom - zone) step = Math.min(1, (pointerY - (r.bottom - zone)) / zone);
        if (!step) return;
        page.scrollTop += Math.round(step * MAX_STEP) || step;
        frame = requestAnimationFrame(autoScroll);
      };
      document.addEventListener('dragover', function (e) {
        if (!dragging) return;
        pointerY = e.clientY;
        if (!frame) frame = requestAnimationFrame(autoScroll);
      });
      layout.addEventListener('dragend', function () {
        pointerY = null;
        if (frame) { cancelAnimationFrame(frame); frame = 0; }
        if (!dragging) return;
        dragging.classList.remove('cc-marketing__card--dragging');
        dragging.removeAttribute('draggable');
        dragging = null;
        saveOrder();
      });
      // Keys step over hidden cards, so every press visibly moves the card.
      layout.addEventListener('keydown', function (e) {
        var g = e.target.matches && e.target.matches('[data-card-grip]') ? e.target : null;
        if (!g || ['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].indexOf(e.key) < 0) return;
        var card = g.parentNode;
        if (fulls.indexOf(card) >= 0) {
          if (e.key !== 'ArrowUp' && e.key !== 'ArrowDown') return;
          var rows = fullOrder().filter(function (t) { return t === COLS || !fullById(t).hidden; });
          var k = rows.indexOf(idOf(card)), to = rows[k + (e.key === 'ArrowUp' ? -1 : 1)];
          if (!to) return;
          if (e.key === 'ArrowUp') layout.insertBefore(card, to === COLS ? cols[0] : fullById(to));
          else layout.insertBefore(card, (to === COLS ? cols[cols.length - 1] : fullById(to)).nextSibling);
          e.preventDefault();
          g.focus();
          announce.textContent = titleOf(card) + ', row ' + (k + (e.key === 'ArrowUp' ? 0 : 2)) + ' of ' + rows.length;
          saveOrder();
          return;
        }
        var col = card.parentNode, list = shownIn(col), i = list.indexOf(card), c = cols.indexOf(col);
        if (e.key === 'ArrowUp' && i > 0) col.insertBefore(card, list[i - 1]);
        else if (e.key === 'ArrowDown' && i < list.length - 1) col.insertBefore(card, list[i + 1].nextSibling);
        else if ((e.key === 'ArrowLeft' && c > 0) || (e.key === 'ArrowRight' && c < cols.length - 1)) {
          var to = cols[c + (e.key === 'ArrowLeft' ? -1 : 1)], there = shownIn(to);
          to.insertBefore(card, there[Math.min(i, there.length)] || null);
        } else return;
        e.preventDefault();
        g.focus();
        say(card);
        saveOrder();
      });
    }
  }

  icons();
})();
