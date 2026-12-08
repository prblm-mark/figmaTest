/* Control Centre text size — every CC screen (tried on ControlScreen, rolled out 2026-12-08).
 *
 * The rail's Text size popover holds a FontSizeSlider (1 = S, 2 = M default, 3 = L, 4 = XL).
 * Moving it sets `data-cc-text-size="s|m|l|xl"` on <html>.
 *
 * TEXT ONLY (designer, 2026-12-08 — a first try scaled the whole UI like zoom, which is not how
 * live Affino behaves). Only the font-size tokens (`--ao-font-fixed-*`, `--ao-font-fluid-*`) and
 * the line-height tokens (`--ao-leading-*`, so taller text is not clipped) grow; spacing, sizes,
 * radii and icons stay put.
 *
 * How, without copying a single token value: on load this walks the page's stylesheets, finds
 * every rule that declares one of those tokens (tokens.css, tokens-mobile.css inside its @media,
 * tokens-minimised.css on [data-layout="minimised"] …), and writes a scaled mirror of each rule
 * into one generated <style>:
 *
 *   :root { --ao-font-fixed-sm: 1rem }
 *   → html[data-cc-text-size="l"] body { --ao-font-fixed-sm: calc(1rem * 1.125) }
 *
 * Rules that match <html> itself are mirrored onto <body>, NOT <html>: base.css sets
 * `html { font-size: var(--ao-font-fixed-sm) }`, so scaling the token on <html> would change the
 * rem — and with it every spacing token, which is exactly the zoom behaviour this replaces.
 * Unitless values (`--ao-leading-none: 1`) are left alone.
 *
 * The choice is saved in localStorage `cc-text-size` (a per-viewer convenience). Load this file
 * in <head>: the attribute is set before first paint, the mirror rules once the stylesheets
 * have loaded.
 *
 *   window.ccTextSize.apply('s' | 'm' | 'l' | 'xl')  → returns the size applied
 *   window.ccTextSize.stored()                       → the saved size, or null
 *
 * Loaded from <head> by every CC screen whose actions rail carries the Text size slider (CC
 * templates and the CC prototypes, including
 * ControlRecordScreen/_generate.mjs). Lives beside control-width.js, like the other shell-wide
 * switches. The saved size follows the viewer from screen to screen. */
(function () {
  var SIZES = ['s', 'm', 'l', 'xl'];       // slider value 1..4 → index 0..3
  var SCALE = { s: 0.875, l: 1.125, xl: 1.25 };   // M is 1 — no rules needed
  var DEFAULT = 'm';
  var KEY = 'cc-text-size';
  var TOKEN = /^--ao-(font-fixed|font-fluid|leading)-/;
  var syncing = false;

  function stored() {
    try {
      var v = window.localStorage.getItem(KEY);
      return SIZES.indexOf(v) !== -1 ? v : null;
    } catch (e) { return null; }
  }

  /* ---- Scaled mirror of the text tokens -------------------------------------------------- */

  // One mirrored rule per size, for a plain style rule that declares text tokens.
  function mirror(rule) {
    var decls = [];
    for (var i = 0; i < rule.style.length; i++) {
      var prop = rule.style[i];
      if (!TOKEN.test(prop)) continue;
      var value = rule.style.getPropertyValue(prop).trim();
      if (!/[a-z%]/i.test(value)) continue;          // unitless (leading-none: 1) — leave it
      decls.push([prop, value]);
    }
    if (!decls.length) return '';

    // Selectors that hit <html> scope to <body> instead, so the rem never moves.
    var selectors = rule.selectorText.split(',').map(function (s) { return s.trim(); });
    var out = '';
    Object.keys(SCALE).forEach(function (size) {
      var prefix = 'html[data-cc-text-size="' + size + '"]';
      var sel = selectors.map(function (s) {
        var hitsRoot = false;
        try { hitsRoot = document.documentElement.matches(s); } catch (e) { /* odd selector */ }
        return hitsRoot ? prefix + ' body' : prefix + ' ' + s;
      }).join(', ');
      out += sel + ' {' + decls.map(function (d) {
        return d[0] + ': calc(' + d[1] + ' * ' + SCALE[size] + ');';
      }).join(' ') + '}\n';
    });
    return out;
  }

  function walk(rules) {
    var css = '';
    for (var i = 0; i < rules.length; i++) {
      var r = rules[i];
      if (r.type === CSSRule.STYLE_RULE) {
        css += mirror(r);
      } else if (r.type === CSSRule.MEDIA_RULE) {
        var inner = walk(r.cssRules);
        if (inner) css += '@media ' + r.media.mediaText + ' {\n' + inner + '}\n';
      } else if (r.type === CSSRule.IMPORT_RULE && r.styleSheet) {
        css += readSheet(r.styleSheet);
      }
    }
    return css;
  }

  function readSheet(sheet) {
    try { return walk(sheet.cssRules); } catch (e) { return ''; }   // cross-origin (CDN) sheets
  }

  function buildMirror() {
    var el = document.getElementById('cc-text-size-rules');
    // base.css sets the page's default text on <html>, which stays unscaled to hold the rem.
    // Repeat it on <body>, where the scaled tokens live, so text that just inherits grows too.
    var css = 'html[data-cc-text-size] body { font-size: var(--ao-font-fixed-sm); line-height: var(--ao-leading-md); }\n';
    Array.prototype.forEach.call(document.styleSheets, function (sheet) {
      if (sheet.ownerNode === el) return;
      css += readSheet(sheet);
    });
    if (!el) {
      el = document.createElement('style');
      el.id = 'cc-text-size-rules';
      document.head.appendChild(el);
    }
    el.textContent = css;
  }

  /* ---- State ------------------------------------------------------------------------------ */

  function syncSliders(size) {
    var value = String(SIZES.indexOf(size) + 1);
    document.querySelectorAll('.font-size-slider__input').forEach(function (input) {
      if (input.value !== value) {
        input.value = value;
        // FontSizeSlider.js repaints the filled track on `input`; `syncing` stops our own
        // listener re-applying from this synthetic event.
        syncing = true;
        input.dispatchEvent(new Event('input', { bubbles: true }));
        syncing = false;
      }
      input.setAttribute('aria-valuetext', size.toUpperCase());
    });
  }

  function apply(name) {
    var size = SIZES.indexOf(name) !== -1 ? name : DEFAULT;
    document.documentElement.setAttribute('data-cc-text-size', size);
    try { window.localStorage.setItem(KEY, size); } catch (e) { /* storage may be off */ }
    syncSliders(size);
    return size;
  }

  // Attribute before first paint (this file is loaded in <head>).
  document.documentElement.setAttribute('data-cc-text-size', stored() || DEFAULT);

  // TODO(backend:ControlScreen) [text-size]: size is saved in localStorage only → save the choice per user on the server and render the shell with it.
  document.addEventListener('input', function (e) {
    var input = e.target.closest && e.target.closest('.font-size-slider__input');
    if (!input || syncing) return;
    var size = SIZES[Number(input.value) - 1];
    if (size) apply(size);
  });

  document.addEventListener('DOMContentLoaded', function () {
    buildMirror();
    syncSliders(document.documentElement.getAttribute('data-cc-text-size') || DEFAULT);
  });
  // Late stylesheets (anything not loaded by DOMContentLoaded) — rebuild once more.
  window.addEventListener('load', buildMirror);

  window.ccTextSize = { apply: apply, stored: stored, rebuild: buildMirror };
})();
