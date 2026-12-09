# Menu — Figma Notes (Control Centre)

**Figma:** [`node 4061:16921`](https://www.figma.com/design/ETKqleZdpertwFEo40YB5n/Affino-CC-Hybrid--Design-System?node-id=4061-16921) — "Menu" pattern set, CC Hybrid file.
**Tier:** Pattern
**Files:** `Menu.css`, `Menu.html`, `Menu.figma.ts`, `Menu.figma-notes.md`
**Composes:** the `MainMenuItem` component.

## Variant matrix (8 variants, verified per-variant)

| Type | State | Node | Search? | Layout |
|---|---|---|---|---|
| Control | Default | 4061:17610 | ✓ | MainMenuItem × 10 (CRM, Content, Marketing, …, Custom) |
| Control | Selected | 4061:16922 | ✓ | Same + Content expanded with 8 sub-items |
| Control | Scrolled | 4061:16969 | ✗ | No brand/search; Content expanded (5 sub-items visible) |
| Analysis | Default | 4061:18194 | ✗ | MainMenuItem × 8 (Dashboards, CRM, Content, …, System) |
| Analysis | Selected | 4061:18311 | ✗ | Same + Dashboards expanded with 5 sub-items |
| Favourites | Selected | 4061:18403 | ✓ "Search Favourites" | 3 trash-icon rows (Analysis Dashboard / Articles / CRM) |
| CRM | Default | 4061:17731 | ✓ "Search CRM" | 6 plus-icon menu buttons + Recent (5 contacts) + "show more" |
| CRM | Expanded | 4061:18053 | ✓ "Search CRM" | Same + 3 more recents (8 total) + "show less" |

Type controls layout; State controls which item is selected/expanded and whether the search/brand chrome is visible.

## CSS classes

| Element | Class |
|---|---|
| Panel container | `<nav class="cc-menu">` (`align-items: center` so children centre horizontally) |
| CRM layout modifier | `.cc-menu--crm` (10px gap + padding instead of 12) |
| Affino wordmark strip | `.cc-menu__brand` — 167 × 72 cell, centred horizontally by the panel's `align-items: center`. CSS `mask` paints the wordmark in `--cc-mainmenu-icon`, vertically centred inside the taller 72 slot. |
| Search input | `<label class="cc-menu__search">` containing search icon + input |
| Items list | `<ul class="cc-menu__items">` |
| Submenu list (under an expanded item) | `<ul class="cc-menu__submenu">` |
| Submenu item | `<li class="cc-menu__submenu-item">` |
| Submenu item trailing icon | `<button class="cc-menu__submenu-item__action">` (e.g. pin, trash) |
| Pinned submenu item | `.cc-menu__submenu-item--pinned` (floats to top via `order:-1`; action stays visible + pin icon filled) |
| CRM type — groups wrapper | `.cc-menu__crm-groups` |
| CRM type — group | `.cc-menu__crm-group` |
| CRM type — menu button (text + plus icon) | `<button class="cc-menu__crm-btn">` |
| CRM type — Recent heading | `<p class="cc-menu__recent-heading">` (bold + white) |
| CRM type — Recent item | `<button class="cc-menu__recent-item">` (label + right-pointing chevron) |
| CRM type — show more/less toggle | `<button class="cc-menu__show-toggle">` |

## Token mapping

| Property | Token |
|---|---|
| Panel bg | `--cc-mainmenu-secondary-bg` |
| Submenu item font size | `--ao-font-fixed-2xs` (13) — **was `--ao-font-fixed-xs` (14) from Figma; designer, 2026-09-25** |
| Panel width | `--ao-size-4` (240) — **narrowed from Figma's `--ao-size-5` (280) by the designer, 2026-09-25**; Figma wants updating |
| Panel padding | `--ao-spacing-4` (12 — Control/Analysis/Favourites); `10px` (CRM only) |
| Panel gap | `--ao-spacing-3` (8 — Control/Analysis/Favourites); `10px` (CRM only) |
| Items gap | `--ao-spacing-1` (4) |
| Search field bg | `--ao-surface-minimal` (user override; was `--ao-surface-primary`) |
| Search field border | `--ao-border-secondary`; `:focus-within` → `--ao-border-brand` + double box-shadow ring (`--ao-surface-brand-soft`), mirroring the Input component (the nested input has `outline:none`, so the wrapper carries the focus indicator) |
| Search field height / padding | 40 / `--ao-spacing-5` horizontal |
| Search placeholder | `--ao-text-contrast` |
| Search input line-height | `--ao-leading-md` (Figma text style `body/xs`); set explicitly since base.css gives form controls `font: inherit` (TASK-493539) |
| Search input typed | `--ao-text-primary` |
| Submenu padding | `--ao-spacing-3` `--ao-spacing-4` (8 / 12) |
| Submenu item gap | `--ao-spacing-2` (6) |
| Submenu item colour | `--ao-text-invert-secondary` |
| Submenu action icon (pin / trash) | rest: `--ao-icon-invert-secondary`, opacity 0 → 0.7 on row hover → 1 + `--cc-mainmenu-icon` on icon hover |
| Pinned action icon | always-visible (opacity 1); colour stays `--ao-icon-invert-secondary` at rest, promotes to `--cc-mainmenu-icon` on hover (shared action `:hover` rule); `svg { fill: currentColor }` overrides Lucide's `fill="none"` so the pin reads solid |
| CRM `crm-btn` width | 100% (fills its `crm-group` parent) |
| CRM `crm-btn` icon size | `--ao-icon-size-md` (20) |
| CRM `crm-btn` icon colour | rest: `--ao-icon-invert-secondary`, hover: `--cc-mainmenu-icon` (label hover: `--ao-text-invert`) |
| CRM `crm-btn` line-height | `normal` (Figma `leading: normal`, node 4061:17843); set explicitly for the same reason |
| CRM `crm-btn` height | `min-height: --ao-spacing-8` (40) + block padding `--ao-spacing-3` (8) — **deliberate divergence from Figma** (designer, 2026-12-09): matches the MainMenuItem rows of the Control/Analysis panels. Figma draws 6px block padding. Inline padding unchanged (`--ao-spacing-3`) |
| CRM `crm-btn` icon | Lucide `plus` — **divergence from Figma's square-plus** (designer, 2026-12-09) |
| CRM quick-add group gap | `0` — **divergence from Figma's 4px** (designer, 2026-12-09); rows sit flush. The Recent group keeps `--ao-spacing-1` |
| CRM Recent heading colour | `--ao-text-invert` (white, bold) |
| CRM Recent item colour | rest: `--ao-text-invert-secondary`, hover: `--ao-text-invert` |
| CRM Recent chevron colour | rest: `--ao-icon-invert-secondary`, hover (on row): `--cc-mainmenu-icon` |
| CRM Recent chevron rotation | `rotate(-90deg)` so chevron-down points right |
| CRM `show-toggle` font | `--ao-font-fixed-xxs` (12) |
| CRM `show-toggle` colours | label rest: `--ao-text-invert-secondary`, hover: `--ao-text-invert`; icon rest: `--ao-icon-invert-secondary`, hover: `--cc-mainmenu-icon` |

**Duotone rule (applies to all Types):** every icon inside the Menu panel uses `--ao-icon-invert-secondary` at rest and promotes to `--cc-mainmenu-icon` on its hover/active state; every label uses `--ao-text-invert-secondary` at rest and promotes to `--ao-text-invert` on hover. This matches the MainMenuItem and Sidebar contrast convention so the navy chrome reads as a single coherent system.

The MainMenuItem rows inside `.cc-menu__items` (Control / Analysis) compose the `.cc-main-menu-item` component documented separately.

## Notes / Outstanding

- **Pin interaction** is wired in the SidebarMenu pattern (`sidebar-menu.js` → `initSubmenuPins`), not in this demo. At runtime a pin button is injected into every nav sub-item (rows that already own an action — the Favourites trash rows — are skipped); clicking it toggles `.cc-menu__submenu-item--pinned`, which floats the row to the top (`order:-1`) and fills the icon. Pinned state is in-memory only — flagged `TODO(backend:ControlScreen) [submenu-pins]`. The Menu demo shows one statically-pinned row ("Article Archive Profiles") to illustrate the visual; the demo itself loads no JS.
- **Scrolled state** in v1 is just the layout: no brand / no search. Hooking a real scroll-shadow that appears when the items list actually scrolls is a follow-up (no JS yet).
- **CRM-only tokens** like the 10px gap/padding don't exist in the token system as `--ao-spacing-*` values. Hardcoded with comments per the project convention for one-off optical values inside CSS.
- The Type=Analysis variant omits the search input per Figma. If the consuming app needs search there, treat it as an override.
