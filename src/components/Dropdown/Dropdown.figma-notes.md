# Dropdown — Figma Notes

## Figma Node

- **File:** `Lus07xi8pPXLN87sQIyrEt` (Affino AI Design System)
- **Component set / container:** `2553:3676`
- **Tier:** `Component` → built into `src/components/Dropdown/`
- URL: https://www.figma.com/design/Lus07xi8pPXLN87sQIyrEt/Affino-AI---Design-System?node-id=2553-3676

## Variant matrix (8 variants)

| Node ID | Type | Notes | Built |
|---|---|---|---|
| 2553:3674 | Basic | Plain item list, "Settings" highlighted as selected | ✅ |
| 2553:3675 | With Header | Profile block (avatar / name / email) + items + divider + sign-out | ✅ |
| 2553:3673 | Actions | Items with leading icons + divider + Delete CTA (alert button) | ✅ |
| 2553:3671 | Checkbox | Checkbox items (composes existing Checkbox component) | ✅ |
| 2553:3672 | Search | Search input + filterable item list | ✅ |
| 2955:6653 | Filter views | "Saved views" label + **sm** DropdownItems (selected row uses trailing tick, no grey bg) + divider + a full-width **tertiary sm Button** "+ New view" (instance `2955:6668`). A non-selected row reveals a "…" trigger on hover that toggles a floating copy/delete mini action-menu (Figma frame `2959:7765`; current "ChatMenu" = `2959:7744` — **labelled** rows; superseded the hidden icon-only `2959:7726`). | ✅ (added 2026-06-16; per-row actions 2026-06-16; labelled rows 2026-06-22) |
| 2699:1976 | User menu | ThemeToggle + Icon Navigation Toggle + DropdownItems + Sign Out (Warning type) | ✅ (added 2026-05-27) |
| 2705:2491 | User Menu Icon Nav | Same as User menu, but Icon Navigation toggled ON reveals Hide Labels row | ✅ (added 2026-05-27 — same `.dropdown--user-menu` markup, JS reveals the hidden row when the linked Toggle becomes active) |

**Sign Out composition note:** in both User menu variants, the Sign Out item is a
**Default Warning DropdownItem** (visually identical to Default Default at rest, but
hovers to the destructive red treatment). Detect this in design context by the icon's
inner node ID — `I<instance>;2699:2156` references the Warning-variant icon, vs
`I<instance>;2699:2138` for the Default-variant icon. Apply `.dropdown-item--warning`.

## CSS Class Mapping

| Figma element | CSS class | Notes |
|---|---|---|
| Container (root) | `.dropdown` | `position: relative` so the panel can absolutely-position underneath the trigger |
| Trigger button | `.btn .btn--secondary .dropdown__trigger` | Reuses Button. `.dropdown__trigger` only adds chevron-rotate-on-open |
| Panel | `.dropdown__panel` | Absolute, white-on-secondary-border, `--ao-shadow-md`. Display toggled by `.dropdown.is-open` |
| Panel — Search variant | `.dropdown__panel .dropdown__panel--search` | Adds vertical gap between search input and list |
| Panel — Actions variant | `.dropdown__panel .dropdown__panel--actions` | Adds vertical gap between item list and Delete CTA |
| Panel — Checkbox variant | `.dropdown__panel .dropdown__panel--checkbox` | Different padding (16px x, 12px y) per Figma |
| Panel — Filter views variant | `.dropdown__panel .dropdown__panel--filter-views` | `min-width: var(--ao-size-3)` (192px); `width: max-content; max-width: max(--ao-size-3, 100%)` — the trigger's width, never under 192. Scoped override: rows hover to `--ao-surface-minimal` (vs the default DropdownItem `--ao-surface-secondary`). **View names are one line with an ellipsis** (designer, 2026-12-09; they used to wrap): the label span becomes a shrinkable block, and rows without the tick reserve its column (`--ao-icon-size-sm` + `--ao-spacing-3`) so a name never runs under the hover "…" trigger. |
| Filter views — section label | `.dropdown__label` | "Saved views" — `--ao-font-body` / `--ao-font-fluid-xxs` (12px) / `--ao-text-contrast`, padding `2px 12px 4px` (`--ao-spacing-0-5` / `-4` / `-1`) |
| Filter views — item group (top) | `.dropdown__list--filter-views-top` | `padding-bottom: var(--ao-spacing-3)`. Rows are `.dropdown-item--sm`; selected row carries `.dropdown-item__check` (no grey bg) |
| Filter views — footer | `.dropdown__filter-views-footer` | `padding-top: var(--ao-spacing-3)`. Holds the "New view" CTA — a `.btn .btn--tertiary .btn--sm` forced full-width + left-aligned (`justify-content: flex-start`) with a leading `plus` icon. Scoped overrides: horizontal padding `--ao-spacing-3` (8px, vs btn--sm's 12px), text + icon `--ao-text-contrast`, weight `--ao-font-medium`. |
| Filter views — view row (with actions) | `.dropdown__view` (`<li>`, `position: relative`) | Wraps a non-selected view's `.dropdown-item--sm` plus its `.dropdown-item__more` trigger and `.dropdown__row-menu`. |
| Filter views — "…" trigger | `.dropdown-item__more` | Absolute, right `--ao-spacing-4`, `--ao-icon-contrast`, `opacity:0` → `1` on `.dropdown__view:hover` or `[aria-expanded="true"]`. **Touch (`@media (hover: none)`): always visible** — hover never fires on touch, so the menu would otherwise be unreachable. Lucide `ellipsis` (Figma `Icon/16px/Ellipsis`). |
| Filter views — row action menu | `.dropdown__row-menu` | Floating card right of the row (`left: calc(100% - var(--ao-spacing-4))`, `z-index:11`): `--ao-surface-primary` + `--ao-border-secondary` + `--ao-radius-md` + `--ao-spacing-3` (8px) padding + `--ao-shadow-sm`. Vertical (`flex-direction: column; align-items: flex-start`) stack of two **labelled** rows — `.btn--tertiary .btn--sm` forced full-width + left-aligned (`copy` "Copy" + `trash-2` "Delete"). Scoped overrides: left padding `--ao-spacing-3` (8px, vs btn--sm's 12px), text `--ao-text-primary`, weight `--ao-font-medium`, icon `--ao-icon-contrast`. Toggled via `hidden`. |
| List | `.dropdown__list` | Flex column. `--header` modifier adds 4px gap (used in With Header) |
| Item (action / link) | `.dropdown-item` | Extracted to **DropdownItem** component on 2026-05-27 — see `src/components/DropdownItem/`. Has Default and Warning Types, with State=Hover. The legacy `.dropdown__item` class still works via a back-compat alias in `Dropdown.css` (deprecated — prefer `.dropdown-item`). |
| User menu — toggle list wrapper | `.dropdown__toggle-list` | Used only by `.dropdown--user-menu`. Vertical flex stack for Toggle rows. Padding `8px / 6px`. |
| User menu — single toggle row | `.dropdown__toggle-row` | Flex row, gap 12px, py 1px. Holds a `.toggle` and a `.toggle__label`. |
| User menu — reveal-on-active row | `.dropdown__toggle-row.dropdown__toggle-row--reveal` | Hidden by default. `data-reveal-by="<toggle-id>"` links it to a source `.toggle`. When that toggle becomes `.toggle--active`, the JS hook adds `.is-revealed` to show this row. Used for Hide Labels under Icon Navigation. |
| Divider | `.dropdown__divider` | 1px line, `--ao-surface-secondary` |
| Profile block | `.dropdown__profile` | Avatar + name + email — used only by With Header. Always rendered with `--ao-surface-secondary` bg |
| Avatar image | `.dropdown__profile-avatar` | 40px, `--ao-radius-full`, `object-fit: cover` |
| Name | `.dropdown__profile-name` | 14px semibold |
| Email | `.dropdown__profile-email` | 12px regular, `--ao-text-contrast` |
| Search wrapper | `.dropdown__search` | 40px tall, primary bg, secondary border |
| Search input | `.dropdown__search-input` | Native input, no border (parent provides it) |
| Delete CTA | `.btn .btn--alert` | Reuses Button; CSS sets `width: 100%` when inside `.dropdown__panel` |

## Token Mapping

| Figma variable | CSS variable | Role |
|---|---|---|
| `surface/primary` | `--ao-surface-primary` | Panel background (was `--ao-surface-elevated-1` — corrected 2026-05-27 per Figma) |
| `surface/primary` | `--ao-surface-primary` | Trigger bg, search input bg |
| `surface/secondary` | `--ao-surface-secondary` | Selected/hover item bg, profile bg, divider colour |
| `surface/brand` | `--ao-surface-brand` | Checked-checkbox bg (via Checkbox component) |
| `surface/error` | `--ao-surface-error` | Delete button bg (via Button --alert) |
| `border/secondary` | `--ao-border-secondary` | Panel border, trigger border, checkbox border, search border |
| `border/brand` | `--ao-border-brand` | Search input focus border |
| `text/primary` | `--ao-text-primary` | All item text, profile name |
| `text/contrast` | `--ao-text-contrast` | Profile email, search placeholder |
| `btn/primary-text` | `--ao-btn-primary-text` | Delete button text (white) |
| `icon/primary` | `--ao-icon-primary` | Item leading icons |
| `icon/contrast` | `--ao-icon-contrast` | Search input leading icon |
| `radius/md` (8px) | `--ao-radius-md` | Panel, items, profile, trigger |
| `radius/full` | `--ao-radius-full` | Profile avatar |
| `spacing/1` (4px) | `--ao-spacing-1` | With Header list gap |
| `spacing/2` (6px) | `--ao-spacing-2` | Item icon-to-label gap |
| `spacing/3` (8px) | `--ao-spacing-3` | Item py, profile gap, search gap |
| `spacing/4` (12px) | `--ao-spacing-4` | Panel padding, item px |
| `spacing/5` (16px) | `--ao-spacing-5` | Checkbox panel px |
| `spacing/8` (40px) | `--ao-spacing-8` | Trigger height, profile avatar size, search height, default item min-height |
| `font/title` | `--ao-font-title` | All text |
| `font/fixed-xs` (14px) | `--ao-font-fixed-xs` | Trigger label, item text |
| `font/fixed-xxs` (12px) | `--ao-font-fixed-xxs` | Profile email |
| `font/regular/medium/semibold` | `--ao-font-regular/medium/semibold` | Item / selected item / trigger weights |
| `leading/xs` (16px) | `--ao-leading-xs` | Profile name |
| `leading/md` (24px) | `--ao-leading-md` | Item text |

## Token Gaps

- **Drop shadow.** Figma applies `0 4px 6px rgba(0,0,0,0.08)` to the panel. The closest existing token is `--ao-shadow-md` (`0 2px 10px rgba(0,0,0,0.1)`). The token reference in `docs/tokens-reference.md` describes shadow-md as covering "tooltips, inputs, **menus**" so it is the semantically correct choice for this dropdown menu. The visual delta is small (slightly larger blur, slightly higher opacity in shadow-md). Flag to the designer if a dedicated `--ao-shadow-popover` token is preferred.
- **2px gap on the Search variant's list** (Figma `gap-[2px]`). Collapsed to `0` in the build — matches the Basic variant's flush-row pattern, and 2px has no `--ao-spacing-*` equivalent.
- **Filter-views row action menu shadow.** Figma `0 2px 1.5px rgba(0,0,0,0.1)` on the floating "ChatMenu" card → mapped to `--ao-shadow-sm` (nearest token). Small visual delta only.

No raw hex / arbitrary colour values used.

## Interactivity (Dropdown.js)

Auto-binds on `DOMContentLoaded` to every `.dropdown` on the page.

| Behaviour | Implementation |
|---|---|
| Open / close | Trigger click toggles `.is-open` on the root and flips `aria-expanded` |
| Item click closes | Default — clicking `.dropdown__item` or `.btn--alert` closes the panel |
| Stay-open (Checkbox) | Set `data-dropdown="stay-open"` on the root |
| Click outside closes | Document-level click handler |
| Escape closes | Returns focus to the trigger |
| Search filter | When a `.dropdown__search-input` exists, typing case-insensitive-substring-filters the list items |
| Row action menu (Filter views) | `initRowActions()` — clicking a row's `.dropdown-item__more` ("…") toggles its `.dropdown__row-menu` (copy / delete); clicking elsewhere in the panel or another trigger closes open menus. Copy/Delete are mock (`TODO(backend:SavedViews)`). |

## Notes

- **Trigger reuses Button.** The trigger is `.btn .btn--secondary .dropdown__trigger`. The Dropdown-specific class only adds chevron rotation; all sizing / padding / typography come from Button.
- **Selected item state — three valid signals:** the CSS treats `.dropdown__item--selected`, `[aria-selected="true"]`, and `[aria-current="page"]` identically. Use whichever fits the consumer's semantics best (`aria-current` for navigation menus, `aria-selected` for option pickers, the modifier class for static demos).
- **Checkbox variant composes the existing Checkbox component.** No checkbox markup is duplicated — the same `.checkbox / .checkbox__input / .checkbox__indicator / .checkbox__label / .checkbox__label-text` classes are used. Dropdown only adds `padding: var(--ao-spacing-3) 0` to each row via a scoped rule.
- **Profile avatar** uses a plain `<img class="dropdown__profile-avatar">` rather than the Avatar component — Avatar is sized at 24/32/40/56/80px and clips with a circle. The dropdown profile shows only a 40px circular image (no checkmark, no notification dot, no portrait wrapping), so an `<img>` is sufficient and lighter.
- **Search variant 2px item gap** was collapsed to 0 in the build — see Token Gaps.
- **Sign out item** in With Header is a standard `.dropdown__item` — same 8px py, 12px px, and `--ao-radius-md` as every other row. (Earlier Figma revisions had this row at 6px py + radius-sm; the current design unifies it.)

## Dependencies

- `Button` (`src/components/Button/`) — `.btn .btn--secondary` for the trigger; `.btn .btn--alert` for the Delete CTA in the Actions variant.
- `Checkbox` (`src/components/Checkbox/`) — used by the Checkbox variant.
- `DropdownItem` (`src/components/DropdownItem/`) — every row; the **Filter views** variant uses the `.dropdown-item--sm` size and the `.dropdown-item__check` trailing tick.
- Lucide icons via CDN — `chevron-down`, `user`, `settings`, `help-circle`, `log-out`, `pencil`, `copy`, `archive`, `trash-2`, `search`, `check`, `plus`, `ellipsis`.
