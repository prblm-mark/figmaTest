/* Control Centre rail tooltips (designer, 2026-12-09).
 *
 * Icon-only buttons in the two rails get a hover tooltip naming them:
 *   - the left rail (main menu: Control, CRM, Analysis, Favourites …)  `.cc-sidebar__btn`
 *   - the right rail (utility / ActionsMenu: AI Assistant, Info …)     `.actions-menu__btn`
 * The text is the button's own `aria-label` (or `data-tooltip` if a button sets one), so the
 * tooltip never says something different from what a screen reader hears. It is decorative for
 * assistive tech: `aria-hidden`, because the label is already on the button.
 *
 * TIMING
 *   - 1s hover delay before the first tooltip (designer, 2026-12-09 — 500ms felt too eager, 2s too slow):
 *     it only appears when the pointer genuinely rests on a button.
 *   - Once one is showing, moving to another rail button shows its tooltip at once, until the
 *     pointer has been off the rails for 300ms ("warm" state), so reading down a rail is quick.
 *   - Keyboard focus (`:focus-visible`) shows it after the same delay.
 *   - Hidden on pointer leave, click, Escape, scroll, and while the button's own popover is open
 *     (`aria-expanded="true"`) — the popover already names it. The same goes for a main-menu
 *     button whose panel is showing, docked or as the hover flyout (2026-12-09): the tip sat on
 *     top of the flyout's first row.
 *
 * LOOK: the design system's Tooltip component (src/components/Tooltip), with the arrow pointing at
 * the button — Arrow=Left beside the left rail, Arrow=Right beside the right rail. One tooltip node
 * is reused, fixed to the viewport so no rail or panel `overflow` can clip it. Its offset from the
 * button and its stacking live in ControlScreen.css (`.cc-rail-tip`). Tooltip.css is linked by this
 * script if the page does not already load it.
 *
 * Mouse and keyboard only — touch has no hover, and a tap opens the button's own panel. */
(function () {
  var SHOW_DELAY = 1000;  // ms before the first tooltip
  var WARM_FOR = 300;     // ms the rails stay "warm" after the pointer leaves
  var SELECTOR = '.cc-sidebar__btn, .actions-menu__btn';

  var tip, textEl, showTimer, coolTimer, current = null, warm = false;

  function ensureTooltipCss() {
    var has = Array.prototype.some.call(document.styleSheets, function (s) {
      return s.href && /\/Tooltip\/Tooltip\.css/.test(s.href);
    });
    if (has) return;
    var script = document.querySelector('script[src*="rail-tooltips.js"]');
    if (!script) return;
    var link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = new URL('../../../components/Tooltip/Tooltip.css', script.src).href;
    document.head.appendChild(link);
  }

  function build() {
    tip = document.createElement('div');
    tip.className = 'tooltip cc-rail-tip';
    tip.setAttribute('aria-hidden', 'true');
    tip.hidden = true;
    textEl = document.createElement('span');
    textEl.className = 'tooltip__text';
    tip.appendChild(textEl);
    document.body.appendChild(tip);
  }

  function labelOf(btn) {
    return btn.getAttribute('data-tooltip') || btn.getAttribute('aria-label') || '';
  }

  function panelOpen(btn) {
    var target = btn.getAttribute('data-cc-target');
    if (!target) return false;
    return Array.prototype.some.call(
      document.querySelectorAll('.cc-menu[data-cc-panel="' + target + '"]:not([hidden])'),
      function (m) { return m.getBoundingClientRect().width > 0; }
    );
  }

  function show(btn) {
    var text = labelOf(btn);
    if (!text || btn.getAttribute('aria-expanded') === 'true' || panelOpen(btn)) return;
    var r = btn.getBoundingClientRect();
    if (!r.width) return;                                     // hidden rail (mobile copy)
    var right = !!btn.closest('.actions-menu');               // utility rail → tip to the LEFT
    textEl.textContent = text;
    tip.classList.toggle('tooltip--arrow-left', !right);
    tip.classList.toggle('tooltip--arrow-right', right);
    tip.classList.toggle('cc-rail-tip--start', right);
    tip.style.top = (r.top + r.height / 2) + 'px';
    if (right) {
      tip.style.left = '';
      tip.style.right = (document.documentElement.clientWidth - r.left) + 'px';
    } else {
      tip.style.right = '';
      tip.style.left = r.right + 'px';
    }
    tip.hidden = false;
    current = btn;
    warm = true;
  }

  function hide() {
    clearTimeout(showTimer);
    if (tip) tip.hidden = true;
    current = null;
  }

  function schedule(btn) {
    clearTimeout(showTimer);
    clearTimeout(coolTimer);
    if (warm) { show(btn); return; }
    showTimer = setTimeout(function () { show(btn); }, SHOW_DELAY);
  }

  function cool() {
    clearTimeout(coolTimer);
    coolTimer = setTimeout(function () { warm = false; }, WARM_FOR);
  }

  function init() {
    ensureTooltipCss();
    build();

    document.addEventListener('pointerover', function (e) {
      if (e.pointerType && e.pointerType !== 'mouse') return;
      var btn = e.target.closest && e.target.closest(SELECTOR);
      if (!btn || btn === current) return;
      schedule(btn);
    });
    document.addEventListener('pointerout', function (e) {
      var btn = e.target.closest && e.target.closest(SELECTOR);
      if (!btn || (e.relatedTarget && btn.contains(e.relatedTarget))) return;
      hide();
      cool();
    });
    document.addEventListener('focusin', function (e) {
      var btn = e.target.closest && e.target.closest(SELECTOR);
      if (btn && btn.matches(':focus-visible')) schedule(btn);
    });
    document.addEventListener('focusout', function (e) {
      if (e.target.closest && e.target.closest(SELECTOR)) { hide(); cool(); }
    });
    document.addEventListener('pointerdown', hide, true);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') hide(); });
    window.addEventListener('scroll', hide, true);
    window.addEventListener('resize', hide);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
