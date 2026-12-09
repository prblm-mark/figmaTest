/* CC SidebarMenu interactivity
 * ---------------------------------------------------------------
 * Wires up every `.cc-sidebar-menu` composite on the page. Pure DOM,
 * no framework. Idempotent: a `data-cc-init` flag prevents double-binding
 * if the script is loaded twice.
 *
 * Behaviours:
 *   1. Rail button click  → swap visible Menu panel (data-cc-target → data-cc-panel)
 *   2. Rail keyboard nav  → arrow keys / Home / End across the toolbar
 *   3. Mobile Ellipsis    → toggle [data-cc-rail-extra] siblings (expanded rail)
 *   4. MainMenuItem click → toggle submenu (single-open within its <ul>)
 *   5. Search input       → live-filter rows inside the current panel
 *   6. CRM show-toggle    → reveal/hide [data-cc-recent-extra] items
 *   8. Submenu pin       → pin a sub-item to the top of its list (filled
 *      pin icon = pinned; `order:-1` floats it up). In-memory only.
 *   9. Full width ON (rail toggle) → close every open panel (cc:width event)
 *   7. Desktop hover-flyout → hover a rail target on Desktop shows the
 *      matching menu as a floating overlay; suppressed when the target
 *      panel is already docked-active. 150ms grace on mouse-leave so the
 *      mouse can travel from the rail button into the flyout.
 *
 * Scrolled state is handled purely in CSS — brand + search sit above the
 * scrolling items list and the expanded MainMenuItem is `position: sticky`
 * so it pins to the top of the scroll area while submenu rows scroll under.
 */
(function () {
  'use strict';

  function ready(fn) {
    if (document.readyState !== 'loading') fn();
    else document.addEventListener('DOMContentLoaded', fn);
  }

  ready(function () {
    renderMenuData();
    document.querySelectorAll('.cc-sidebar-menu').forEach(initComposite);
  });

  /* 9. Full width closes the menu (designer, 2026-10-02) ──────────
     Switching full width ON from the rail toggle closes any open panel,
     docked or floating, in every composite on the page. That is the same end
     state as clicking the active rail button again. Only on the toggle
     (`trigger: 'toggle'`, control-width.js), not on a page that loads in
     full width, and switching back to standard re-opens nothing. CC-wide,
     because every CC screen loads both scripts. */
  document.addEventListener('cc:width', function (e) {
    if (!e.detail || e.detail.mode !== 'full' || e.detail.trigger !== 'toggle') return;
    document.querySelectorAll('.cc-sidebar-menu').forEach(closeMenu);
  });

  function closeMenu(root) {
    root.querySelectorAll('.cc-sidebar__btn[data-cc-target]').forEach(function (b) {
      b.classList.remove('cc-sidebar__btn--active');
      b.removeAttribute('aria-current');
    });
    root.querySelectorAll('.cc-menu[data-cc-panel]').forEach(function (panel) {
      panel.hidden = true;
      panel.setAttribute('aria-hidden', 'true');
      panel.classList.remove('cc-menu--floating');
    });
  }

  /* 0. Real menu data → the Control and Analysis panels ─────────────
     When sidebar-menu-data.js is loaded (it declares CC_SIDEBAR_MENU), its
     modules replace the hand-written groups in every Control panel and its
     analysis groups replace the Analysis panels — desktop and mobile copies
     alike. Runs BEFORE initComposite, because the behaviours below bind to
     the items that exist when they run (toggles, search, pins).

     Sections are flattened without headings (the SidebarMenu design has no
     heading row) and each group's items are then sorted A–Z (2026-12-09). Markup is exactly the hand-written
     markup's, so no style or behaviour changes. A page that does not load
     the data keeps its own markup. */
  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  /* Nested items are listed A–Z (designer, 2026-12-09), whatever order the data's
     sections give them in. Pinned items still move to the top (initSubmenuPins). */
  function byName(a, b) {
    return String(a.name).localeCompare(String(b.name), 'en', { sensitivity: 'base', numeric: true });
  }

  function groupHtml(name, icon, items) {
    items = items.slice().sort(byName);
    return '<li>' +
      '<button class="cc-main-menu-item" aria-expanded="false">' +
        '<span class="cc-main-menu-item__icon"><i data-lucide="' + esc(icon) + '"></i></span>' +
        '<span class="cc-main-menu-item__label">' + esc(name) + '</span>' +
        '<span class="cc-main-menu-item__chevron"><i data-lucide="chevron-down"></i></span>' +
      '</button>' +
      '<ul class="cc-menu__submenu" hidden>' +
        items.map(function (it) {
          // Placeholder items (the demo Analysis menu) have no link.
          var link = it.link ? ' data-control-link="' + esc(it.link) + '"' : '';
          return '<li class="cc-menu__submenu-item"' + link + '>' +
            '<span class="cc-menu__submenu-item-label">' + esc(it.name) + '</span></li>';
        }).join('') +
      '</ul></li>';
  }

  function renderMenuData() {
    var data = window.CC_SIDEBAR_MENU;
    if (!data) return;
    var control = (data.modules || []).map(function (m) {
      var items = [];
      (m.sections || []).forEach(function (s) { items = items.concat(s.items || []); });
      return groupHtml(m.name, m.icon, items);
    }).join('');
    var analysis = (data.analysis || []).map(function (g) {
      return groupHtml(g.name, g.icon, g.items || []);
    }).join('');
    document.querySelectorAll('.cc-menu[data-cc-panel="control"] > .cc-menu__items')
      .forEach(function (ul) { ul.innerHTML = control; });
    if (analysis) {
      document.querySelectorAll('.cc-menu[data-cc-panel="analysis"] > .cc-menu__items')
        .forEach(function (ul) { ul.innerHTML = analysis; });
    }
    renderCrmPanel(data.crm);
  }

  /* CRM rail panel: quick-add buttons + Recent records (demo placeholder data,
     2026-12-09 — see the data file). Same markup as the Menu pattern's expanded
     state, so search and styles apply unchanged. Every CRM panel on the page,
     desktop and mobile, gets the same content. Display only. */
  function renderCrmPanel(crm) {
    if (!crm) return;
    var btns = (crm.quickAdd || []).map(function (name) {
      return '<button class="cc-menu__crm-btn" type="button"><span class="cc-menu__crm-btn__label">' + esc(name) + '</span>' +
        '<span class="cc-menu__crm-btn__icon"><i data-lucide="square-plus"></i></span></button>';
    }).join('');
    var recent = (crm.recent || []).map(function (label) {
      return '<button class="cc-menu__recent-item" type="button"><span class="cc-menu__recent-item__label">' + esc(label) + '</span>' +
        '<span class="cc-menu__recent-item__chevron"><i data-lucide="chevron-down"></i></span></button>';
    }).join('');
    var html = '<div class="cc-menu__crm-group">' + btns + '</div>' +
      (recent ? '<div class="cc-menu__crm-group"><p class="cc-menu__recent-heading">Recent</p>' + recent + '</div>' : '');
    document.querySelectorAll('.cc-menu--crm .cc-menu__crm-groups')
      .forEach(function (el) { el.innerHTML = html; });
  }

  function initComposite(root) {
    if (root.dataset.ccInit === 'true') return;
    root.dataset.ccInit = 'true';

    initRailNav(root);
    initRailKeyboard(root);
    initMobileExpand(root);
    initMainMenuItems(root);
    initSearch(root);
    initShowToggle(root);
    initSubmenuPins(root);
    initHoverFlyout(root);
  }

  /* 1. Rail button click → swap panel ──────────────────────────── */
  function initRailNav(root) {
    const rail = root.querySelector('.cc-sidebar');
    if (!rail) return;
    const buttons = rail.querySelectorAll('.cc-sidebar__btn[data-cc-target]');
    buttons.forEach((btn) => {
      btn.addEventListener('click', () => activateTarget(root, btn));
    });
  }

  function activateTarget(root, btn) {
    const target = btn.dataset.ccTarget;
    if (!target) return;

    // Toggle off if the clicked button is already active → close the panel.
    const isAlreadyActive = btn.classList.contains('cc-sidebar__btn--active');

    // Update rail active state.
    root.querySelectorAll('.cc-sidebar__btn[data-cc-target]').forEach((b) => {
      const isActive = !isAlreadyActive && b === btn;
      b.classList.toggle('cc-sidebar__btn--active', isActive);
      if (isActive) b.setAttribute('aria-current', 'true');
      else b.removeAttribute('aria-current');
    });

    // Show matching panel (or hide all when toggling off). Clicking always
    // transitions to docked mode — clear any floating-flyout class.
    root.querySelectorAll('.cc-menu[data-cc-panel]').forEach((panel) => {
      const isMatch = !isAlreadyActive && panel.dataset.ccPanel === target;
      panel.hidden = !isMatch;
      panel.setAttribute('aria-hidden', String(!isMatch));
      panel.classList.remove('cc-menu--floating');
    });
  }

  /* 2. Rail keyboard nav ───────────────────────────────────────── */
  function initRailKeyboard(root) {
    const rail = root.querySelector('.cc-sidebar');
    if (!rail) return;

    rail.addEventListener('keydown', (e) => {
      const focusables = Array.from(
        rail.querySelectorAll('.cc-sidebar__btn:not([hidden])')
      );
      if (focusables.length === 0) return;
      const current = focusables.indexOf(document.activeElement);
      if (current === -1) return;

      let next = -1;
      switch (e.key) {
        case 'ArrowDown':
        case 'ArrowRight':
          next = (current + 1) % focusables.length;
          break;
        case 'ArrowUp':
        case 'ArrowLeft':
          next = (current - 1 + focusables.length) % focusables.length;
          break;
        case 'Home':
          next = 0;
          break;
        case 'End':
          next = focusables.length - 1;
          break;
        default:
          return;
      }
      e.preventDefault();
      focusables[next].focus();
    });
  }

  /* 3. Mobile Ellipsis → expanded rail ─────────────────────────── */
  function initMobileExpand(root) {
    const toggle = root.querySelector('[data-cc-toggle-extras]');
    if (!toggle) return;
    const extras = root.querySelectorAll('[data-cc-rail-extra]');
    if (extras.length === 0) return;

    // Start collapsed.
    const setExpanded = (expanded) => {
      toggle.setAttribute('aria-expanded', String(expanded));
      toggle.classList.toggle('cc-sidebar__btn--active', expanded);
      extras.forEach((btn) => {
        btn.hidden = !expanded;
      });
    };
    setExpanded(false);

    toggle.addEventListener('click', () => {
      const isExpanded = toggle.getAttribute('aria-expanded') === 'true';
      setExpanded(!isExpanded);
    });
  }

  /* 4. MainMenuItem click → expand/collapse submenu ────────────── */
  function initMainMenuItems(root) {
    root.querySelectorAll('.cc-main-menu-item').forEach((btn) => {
      btn.addEventListener('click', () => toggleMainMenuItem(btn));
    });
  }

  function toggleMainMenuItem(btn) {
    const li = btn.parentElement;
    if (!li) return;
    const submenu = li.querySelector(':scope > .cc-menu__submenu');
    // No submenu → toggle selected state. Clicking another item deselects
    // the previous; clicking the same item again deselects it (nothing selected).
    if (!submenu) {
      const wasSelected = btn.classList.contains('cc-main-menu-item--selected');
      const list = li.parentElement;
      if (list) {
        list
          .querySelectorAll(':scope > li > .cc-main-menu-item')
          .forEach((sib) => sib.classList.remove('cc-main-menu-item--selected'));
      }
      if (!wasSelected) btn.classList.add('cc-main-menu-item--selected');
      return;
    }
    const wasExpanded = btn.getAttribute('aria-expanded') === 'true';

    // Single-open accordion: collapse siblings in the same list.
    const list = li.parentElement;
    if (list) {
      list
        .querySelectorAll(':scope > li > .cc-main-menu-item[aria-expanded="true"]')
        .forEach((sib) => {
          if (sib !== btn) {
            sib.setAttribute('aria-expanded', 'false');
            sib.classList.remove('cc-main-menu-item--expanded');
            const sibSubmenu = sib.parentElement?.querySelector(
              ':scope > .cc-menu__submenu'
            );
            if (sibSubmenu) sibSubmenu.hidden = true;
          }
        });
    }

    btn.setAttribute('aria-expanded', String(!wasExpanded));
    btn.classList.toggle('cc-main-menu-item--expanded', !wasExpanded);
    submenu.hidden = wasExpanded;

    // When opening, smooth-scroll the new parent to the top of the items
    // list so it becomes the sticky header (rather than snapping into place
    // when sticky kicks in).
    if (!wasExpanded) {
      const itemsList = li.closest('.cc-menu__items');
      if (itemsList) {
        const liRect = li.getBoundingClientRect();
        const listRect = itemsList.getBoundingClientRect();
        const target = itemsList.scrollTop + (liRect.top - listRect.top);
        itemsList.scrollTo({ top: target, behavior: 'smooth' });
      }
    }
  }

  /* 5. Search input → filter visible rows ──────────────────────── */
  function initSearch(root) {
    root.querySelectorAll('.cc-menu__search-input').forEach((input) => {
      const panel = input.closest('.cc-menu');
      if (!panel) return;
      input.addEventListener('input', () => filterPanel(panel, input.value));
    });
  }

  /* Nested items are searched too (2026-12-09). A group stays visible when its
     own label matches (all its items shown) OR when any nested item matches —
     then only the matching items show and the group is expanded to reveal them,
     so "articles" finds Content > Articles. Before, each row was tested on its
     own label alone, which hid the Content row and with it the match inside.

     The open/closed state each group had before the search began is saved on
     the button and put back when the query is cleared, so a search does not
     leave the accordion rearranged. */
  function labelText(row) {
    const labelEl = row.querySelector(
      '.cc-main-menu-item__label,' +
        ' .cc-menu__submenu-item-label,' +
        ' .cc-menu__crm-btn__label,' +
        ' .cc-menu__recent-item__label'
    );
    return ((labelEl ? labelEl.textContent : row.textContent) || '').toLowerCase();
  }

  function setGroupOpen(btn, submenu, open) {
    btn.setAttribute('aria-expanded', String(open));
    btn.classList.toggle('cc-main-menu-item--expanded', open);
    submenu.hidden = !open;
  }

  function filterPanel(panel, query) {
    const q = query.trim().toLowerCase();

    // Top-level rows, with their nested items.
    panel.querySelectorAll('.cc-menu__items > li').forEach((li) => {
      const btn = li.querySelector(':scope > .cc-main-menu-item');
      const submenu = li.querySelector(':scope > .cc-menu__submenu');
      const children = submenu ? submenu.querySelectorAll(':scope > li') : [];

      if (btn && submenu && q && !('ccSearchWasOpen' in btn.dataset)) {
        btn.dataset.ccSearchWasOpen = btn.getAttribute('aria-expanded') === 'true' ? 'true' : 'false';
      }

      if (!q) {
        li.hidden = false;
        children.forEach((c) => { c.hidden = false; });
        if (btn && submenu && 'ccSearchWasOpen' in btn.dataset) {
          setGroupOpen(btn, submenu, btn.dataset.ccSearchWasOpen === 'true');
          delete btn.dataset.ccSearchWasOpen;
        }
        return;
      }

      const selfMatch = labelText(li.querySelector(':scope > .cc-main-menu-item') || li).includes(q);
      let childMatches = 0;
      children.forEach((c) => {
        const hit = selfMatch || labelText(c).includes(q);
        c.hidden = !hit;
        if (hit && !selfMatch) childMatches++;
      });

      li.hidden = !selfMatch && childMatches === 0;
      if (btn && submenu) {
        // Reveal nested matches; a group matched by its own name keeps its pre-search state.
        if (childMatches > 0) setGroupOpen(btn, submenu, true);
        else setGroupOpen(btn, submenu, btn.dataset.ccSearchWasOpen === 'true');
      }
    });

    // Other searchable rows (CRM buttons, recent items) match on their own label.
    panel.querySelectorAll('.cc-menu__crm-btn, .cc-menu__recent-item').forEach((row) => {
      row.hidden = q ? !labelText(row).includes(q) : false;
    });
  }

  /* 8. Submenu pin → pin a sub-item to the top of its list ─────── */
  function initSubmenuPins(root) {
    // Inject a pin affordance into every nav sub-item that doesn't already
    // carry a trailing action — this skips the Favourites trash rows, which
    // own their own `.cc-menu__submenu-item__action` (a trash button).
    root.querySelectorAll('.cc-menu__submenu-item').forEach((item) => {
      if (item.querySelector('.cc-menu__submenu-item__action')) return;
      const btn = document.createElement('button');
      btn.className = 'cc-menu__submenu-item__action';
      btn.type = 'button';
      btn.setAttribute('aria-label', 'Pin');
      btn.setAttribute('aria-pressed', 'false');
      btn.innerHTML = '<i data-lucide="pin" aria-hidden="true"></i>';
      item.appendChild(btn);
    });
    if (window.lucide) window.lucide.createIcons();

    // TODO(backend:ControlScreen) [submenu-pins]: pinned state is in-memory
    // only — held on the DOM, scoped to a single menu tree (not synced
    // desktop↔mobile) and lost on reload. Persist via a user-prefs API:
    // GET pinned ids on init, POST on pin, DELETE on unpin.
    root.addEventListener('click', (e) => {
      const action = e.target.closest('.cc-menu__submenu-item__action');
      // Ignore the Favourites trash action — it has its own handler.
      if (!action || action.getAttribute('aria-label') === 'Remove from favourites') return;
      const item = action.closest('.cc-menu__submenu-item');
      if (!item) return;
      const pinned = item.classList.toggle('cc-menu__submenu-item--pinned');
      action.setAttribute('aria-pressed', String(pinned));
      action.setAttribute('aria-label', pinned ? 'Unpin' : 'Pin');
    });
  }

  /* 6. CRM show more / show less toggle ────────────────────────── */
  function initShowToggle(root) {
    root.querySelectorAll('[data-cc-show-toggle]').forEach((btn) => {
      const group = btn.closest('.cc-menu__crm-group');
      if (!group) return;
      const extras = group.querySelectorAll('[data-cc-recent-extra]');
      const iconCollapsed = btn.querySelector('[data-cc-icon-collapsed]');
      const iconExpanded = btn.querySelector('[data-cc-icon-expanded]');
      const label = btn.querySelector('[data-cc-toggle-label]');

      const setExpanded = (expanded) => {
        btn.dataset.ccShowToggle = expanded ? 'expanded' : 'collapsed';
        extras.forEach((item) => {
          item.hidden = !expanded;
        });
        if (iconCollapsed) iconCollapsed.hidden = expanded;
        if (iconExpanded) iconExpanded.hidden = !expanded;
        if (label) label.textContent = expanded ? 'show less' : 'show more';
      };
      setExpanded(false);
      btn.addEventListener('click', () => {
        const expanded = btn.dataset.ccShowToggle === 'expanded';
        setExpanded(!expanded);
      });
    });
  }

  /* 7. Desktop hover-flyout ─────────────────────────────────────
   * Hovering a rail button on Desktop shows the matching menu as a
   * floating overlay (`.cc-menu--floating`). The flyout is suppressed
   * when the hovered target is already docked-active. A 150ms grace
   * timer on mouse-leave lets the mouse travel from the rail button
   * into the flyout without dismissing.
   *
   * Same DOM nodes are used for both docked and floating modes — the
   * `.cc-menu--floating` class toggles the visual treatment. Clicking
   * a rail button strips the class (see activateTarget) so a hover
   * preview cleanly transitions into a docked panel. */
  function initHoverFlyout(root) {
    // Desktop only — mobile rails ignore hover.
    const rail = root.querySelector('.cc-sidebar:not(.cc-sidebar--mobile)');
    if (!rail) return;

    const buttons = rail.querySelectorAll('.cc-sidebar__btn[data-cc-target]');
    const panels = root.querySelectorAll('.cc-menu[data-cc-panel]');
    if (buttons.length === 0 || panels.length === 0) return;

    let hideTimer = null;
    let floatingPanel = null;

    const cancelHide = () => {
      if (hideTimer) {
        clearTimeout(hideTimer);
        hideTimer = null;
      }
    };

    const dismissFlyout = () => {
      if (floatingPanel && floatingPanel.classList.contains('cc-menu--floating')) {
        floatingPanel.classList.remove('cc-menu--floating');
        floatingPanel.hidden = true;
        floatingPanel.setAttribute('aria-hidden', 'true');
      }
      floatingPanel = null;
    };

    const scheduleHide = () => {
      cancelHide();
      hideTimer = setTimeout(dismissFlyout, 150);
    };

    const showFlyout = (target) => {
      cancelHide();
      // Suppress when this target is already docked-active.
      const activeBtn = root.querySelector('.cc-sidebar__btn--active[data-cc-target]');
      if (activeBtn && activeBtn.dataset.ccTarget === target) {
        dismissFlyout();
        return;
      }
      const panel = root.querySelector(`.cc-menu[data-cc-panel="${target}"]`);
      if (!panel) return;
      // If this panel is the current floating one, keep as-is.
      if (panel === floatingPanel) return;
      // Hide any previous floating panel before showing the new one.
      dismissFlyout();
      panel.classList.add('cc-menu--floating');
      panel.hidden = false;
      panel.setAttribute('aria-hidden', 'false');
      floatingPanel = panel;
    };

    buttons.forEach((btn) => {
      btn.addEventListener('mouseenter', () => showFlyout(btn.dataset.ccTarget));
      btn.addEventListener('mouseleave', scheduleHide);
    });

    // Keep the flyout open while the cursor is over it; dismiss on leave.
    panels.forEach((panel) => {
      panel.addEventListener('mouseenter', () => {
        if (panel.classList.contains('cc-menu--floating')) cancelHide();
      });
      panel.addEventListener('mouseleave', () => {
        if (panel.classList.contains('cc-menu--floating')) scheduleHide();
      });
    });
  }
})();
